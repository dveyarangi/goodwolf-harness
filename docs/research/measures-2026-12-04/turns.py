"""The person's turns on every host, and the reworks in each repository's history.

Agreed at q-vb4cfy daily-cost-and-output-charts. A turn of the person's is a message of theirs: in
Claude Code a turn they woke, not another session or a subagent; in Codex a task it started; in
Cursor a message they wrote in a chat, whose agent steps are counted beside it. A rework is a line a
commit removed or replaced that a commit had written in the thirty days before, outside a straw dog
and a TODO line, outside question bodies and session rows, in no commit of the store's own writes.
"""

from __future__ import annotations

import collections
import glob
import json
import os
import re
import sqlite3
import subprocess
from datetime import date
from pathlib import Path
from urllib.parse import unquote

from compression import zstd

import daily

CURSOR = Path(os.environ.get("APPDATA", "")) / "Cursor" / "User"
REWORK_DAYS = 30
_NOT_REWORK = re.compile(r"^docs/(questions|sessions)/")


def _norm(path: str) -> str:
    return path.replace("\\", "/").lower().rstrip("/")


def _owner(folder: str, repos: list[str]) -> bool:
    """Whether a host's working folder is one of a tree's repositories, or a workspace file for one."""
    folder = _norm(folder)
    if folder.endswith(".code-workspace"):
        folder = folder[: -len(".code-workspace")]
    return any(folder == _norm(r) or folder.startswith(_norm(r) + "/") for r in repos)


def claude_turns(folders: list[str], since: str) -> dict[str, int]:
    days: collections.Counter = collections.Counter()
    for folder in daily.PROJECTS.iterdir():
        if not any(folder.name.startswith(p) for p in folders):
            continue
        for path in folder.glob("*.jsonl"):
            with open(path, encoding="utf-8", errors="replace") as lines:
                for line in lines:
                    if '"type":"user"' not in line:
                        continue
                    try:
                        entry = json.loads(line)
                    except ValueError:
                        continue
                    if daily._wake(entry) == "person" and entry.get("timestamp"):
                        day = daily._local_day(entry["timestamp"])
                        if day >= since:
                            days[day] += 1
    return dict(days)


def codex_turns(since: str) -> dict[str, dict[str, int]]:
    """Tasks each Codex session started, by its working folder and day."""
    found: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for path in daily.CODEX.rglob("*.jsonl*"):
        raw = path.read_bytes()
        if path.suffix == ".zst":
            raw = zstd.decompress(raw)
        cwd = ""
        for line in raw.decode("utf-8", errors="replace").split("\n"):
            if '"session_meta"' in line and not cwd:
                try:
                    cwd = json.loads(line)["payload"].get("cwd", "")
                except (ValueError, KeyError, AttributeError):
                    pass
            elif '"task_started"' in line:
                try:
                    day = daily._local_day(json.loads(line)["timestamp"])
                except (ValueError, KeyError):
                    continue
                if day >= since:
                    found[cwd][day] += 1
    return {cwd: dict(days) for cwd, days in found.items()}


def cursor_turns(since: str) -> dict[str, dict[str, dict[str, int]]]:
    """The person's messages and the agent's steps in each Cursor chat, by its folder and day."""
    folders = {}
    for spec in glob.glob(str(CURSOR / "workspaceStorage" / "*" / "workspace.json")):
        try:
            meta = json.loads(Path(spec).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        folders[Path(spec).parent.name] = unquote((meta.get("folder") or meta.get("workspace") or "").replace("file:///", ""))
    db = CURSOR / "globalStorage" / "state.vscdb"
    if not db.is_file():
        return {}
    con = sqlite3.connect(f"file:{db.as_posix()}?mode=ro&immutable=1", uri=True)
    chats = {cid: folders.get(ws, "") for cid, ws in con.execute("select composerId, workspaceId from composerHeaders")}
    found: dict[str, dict[str, collections.Counter]] = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
    for key, value in con.execute("select key, value from cursorDiskKV where key like 'bubbleId:%'"):
        try:
            bubble = json.loads(value)
        except (ValueError, TypeError):
            continue
        stamp = bubble.get("createdAt") or ""
        if not stamp:
            continue
        day = daily._local_day(stamp)
        if day < since:
            continue
        folder = chats.get(key.split(":")[1], "")
        found[folder][day]["turns" if bubble.get("type") == 1 else "steps"] += 1
        spent = bubble.get("tokenCount") or {}
        found[folder][day]["tokens in"] += spent.get("inputTokens", 0) or 0
        found[folder][day]["tokens out"] += spent.get("outputTokens", 0) or 0
    con.close()
    return {f: {d: dict(c) for d, c in days.items()} for f, days in found.items()}


def host_turns(name: str, since: str, codex: dict, cursor: dict) -> dict[str, dict[str, int]]:
    """A tree's turns by day: the person's in Claude Code and Codex, and Cursor's turns and steps."""
    folders, repos, _ = daily.TREES[name]
    days: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for day, n in claude_turns(folders, since).items():
        days[day]["claude"] += n
    for cwd, found in codex.items():
        if _owner(cwd, repos):
            for day, n in found.items():
                days[day]["codex"] += n
    for folder, found in cursor.items():
        if _owner(folder, repos):
            for day, counts in found.items():
                days[day]["cursor"] += counts.get("turns", 0)
                days[day]["cursor steps"] += counts.get("steps", 0)
                days[day]["cursor tokens in"] += counts.get("tokens in", 0)
                days[day]["cursor tokens out"] += counts.get("tokens out", 0)
    return {day: dict(c) for day, c in days.items()}


def _straw_depth(lines: list[tuple[str, str]], upto: int) -> int:
    depth = 0
    for _, text in lines[:upto]:
        depth += text.count("<straw-dog") - text.count("</straw-dog>")
    return depth


def rework(repo: str, words: str, since: str, replayed: dict | None = None) -> dict[str, int]:
    """Lines reworked by day, replaying the repository's mainline from its first commit, each line
    carrying the day it was written."""
    days: collections.Counter = collections.Counter()
    files: dict[str, list[tuple[str, str]]] = {}
    process = subprocess.Popen(
        ["git", "-C", repo, "-c", "core.quotepath=off", "log", "--reverse", "--first-parent", "-m", "-p", "-U0", "-M",
         "--no-color", "--no-ext-diff", "--date=format-local:%Y-%m-%d", "--format=\x1e%ad\x1f%s"],
        stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    day, counted = "", False
    old = new = None
    renamed_from = renamed_to = None
    hunk_at = removed_from = 0
    lines: list[tuple[str, str]] | None = None

    def counts(path: str | None) -> bool:
        return bool(path) and counted and day >= since and not _NOT_REWORK.match(path) and daily._band(path) is not None

    def close_block() -> None:
        nonlocal renamed_from, renamed_to, old, new, lines
        if renamed_from and renamed_to and renamed_from in files and lines is None:
            files[renamed_to] = files.pop(renamed_from)
        renamed_from = renamed_to = old = new = None
        lines = None

    assert process.stdout is not None
    for raw in process.stdout:
        line = raw.decode("utf-8", errors="replace").rstrip("\n").rstrip("\r")
        if line.startswith("\x1e"):
            close_block()
            day, _, subject = line[1:].partition("\x1f")
            counted = daily.kind_of(subject, words) != daily.STORE
            continue
        if line.startswith("diff --git "):
            close_block()
            continue
        if line.startswith("rename from "):
            renamed_from = line[len("rename from "):]
            continue
        if line.startswith("rename to "):
            renamed_to = line[len("rename to "):]
            continue
        if line.startswith("--- "):
            old = None if line == "--- /dev/null" else line[6:]
            continue
        if line.startswith("+++ "):
            new = None if line == "+++ /dev/null" else line[6:]
            source = renamed_from or old
            if source and source in files:
                lines = files.pop(source)
            else:
                lines = []
            if new:
                files[new] = lines
            continue
        if line.startswith("@@ ") and lines is not None:
            spec = line.split(" ")
            # The lines before this hunk already stand as the new file has them, so its place is read
            # in the new file's numbering: the line after which nothing new stands, or its first new one.
            n = spec[2][1:].split(",")
            n_start, n_count = int(n[0]), int(n[1]) if len(n) > 1 else 1
            hunk_at = removed_from = n_start if n_count == 0 else n_start - 1
            continue
        if lines is None or not line or line.startswith("\\"):
            continue
        path = new or old
        if line[0] == "-":
            if removed_from < len(lines):
                born, text = lines.pop(removed_from)
                if counts(path) and "TODO" not in text and born and \
                        (date.fromisoformat(day) - date.fromisoformat(born)).days <= REWORK_DAYS and \
                        (".md" not in (path or "") or _straw_depth(lines, removed_from) <= 0):
                    days[day] += 1
        elif line[0] == "+":
            lines.insert(hunk_at, (day, line[1:]))
            hunk_at += 1
            removed_from = hunk_at
    close_block()
    process.wait()
    if replayed is not None:
        replayed.update(files)
    return dict(days)
