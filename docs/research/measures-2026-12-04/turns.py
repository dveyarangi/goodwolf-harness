"""The person's turns on every host, and the reworks in each repository's history.

Agreed at q-vb4cfy daily-cost-and-output-charts. A turn of the person's is a message of theirs: in
Claude Code a turn they woke, not another session or a subagent; in Codex a task it started; in
Cursor a message they wrote in a chat, whose agent steps are counted beside it. A rework is a change
to what the project already delivered - a code file, a research document, a decision record's
section, and in the tree that builds the method a rule or a skill - counted as units, never lines;
outside straw dogs and TODO lines, question bodies and session rows, and the store's own commits.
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
_NOT_REWORK = re.compile(r"^docs/(questions/(?!evidence/)|sessions/)")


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


def _depth(lines: list[tuple[str, str]], upto: int, tag: str) -> int:
    depth = 0
    for _, text in lines[:upto]:
        depth += text.count(f"<{tag}") - text.count(f"</{tag}>")
    return depth


KINDS = ("code", "research", "decisions", "rules", "skills")
_RESEARCH = re.compile(r"^docs/(research|evidence|questions/evidence)/")
_DECISIONS = re.compile(r"^docs/(architecture|adr/|glossary\.md|product\.md)")
_RULES = re.compile(r"^(AGENTS\.md|local\.rules\.md|\.agents/mechanisms/[^/]+/[^/]+\.rules\.md)$")
_MECHANISM_DOC = re.compile(r"^\.agents/mechanisms/[^/]+/[^/]+\.md$")
_SKILL = re.compile(r"^\.agents/skills/([^/]+)/")
_SECTION = re.compile(r"^(#{1,4} |- \*\*[^*]+\*\*|\*\*[^*]+\*\*)")
_RULE_HEADING = re.compile(r"^## ")


def _section(lines: list[tuple[str, str]], at: int, heading: re.Pattern = _SECTION) -> str:
    """The heading, or the bold lead of a paragraph or list item, the line at `at` stands under."""
    for _, text in reversed(lines[:at + 1]):
        if heading.match(text):
            return text[:80]
    return ""


def unit_of(path: str, lines: list[tuple[str, str]], at: int, method: bool) -> tuple[str, str] | None:
    """The kind and the unit of the project's output a line belongs to, or None where the line is
    no output: a record of the work, a copy core installed, a block another mechanism installed.
    Rules and skills count only in the tree that builds the method; elsewhere they are core's copy."""
    if _RESEARCH.match(path):
        return "research", path
    if path.startswith(".agents/") or path in ("AGENTS.md", "CLAUDE.md", "local.rules.md"):
        if not method or _depth(lines, at, "installed") > 0:
            return None
        if _RULES.match(path):
            if path.endswith(".rules.md"):
                return "rules", f"{path} · {_section(lines, at, _RULE_HEADING)}"
            return ("rules", f"{path} · {_section(lines, at)}") if "Entry contract: v" not in lines[at][1] else None
        skill = _SKILL.match(path)
        if skill:
            return "skills", skill.group(1)
        if _MECHANISM_DOC.match(path):
            return "decisions", f"{path} · {_section(lines, at)}"
        return ("code", path) if daily._band(path) == "code" else None
    if _DECISIONS.match(path):
        return "decisions", f"{path} · {_section(lines, at)}"
    return ("code", path) if daily._band(path) == "code" else None


def rework(repo: str, words: str, since: str, replayed: dict | None = None, method: bool = False,
           samples: list | None = None) -> dict[str, dict[str, int]]:
    """Units of output reworked by day and kind, replaying the repository's mainline from its first
    commit, each line carrying the day it was written. A unit - a code file, a research document, a
    section of a decision record, a rule, a skill - is reworked on a day a commit removes or replaces
    a line of it written on an earlier day, outside a straw dog and a TODO line; a unit counts once
    a day. A removed line the same commit writes again anywhere - a move, a line ending rewritten - or
    that a line the commit adds to the same file contains - the line grown - is no rework. Each
    reworked unit is appended to `samples` with its commit, for reading."""
    days: dict[str, dict[str, set]] = collections.defaultdict(lambda: collections.defaultdict(set))
    files: dict[str, list[tuple[str, str]]] = {}
    process = subprocess.Popen(
        ["git", "-C", repo, "-c", "core.quotepath=off", "log", "--reverse", "--first-parent", "-m", "-p", "-U0", "-M",
         "--no-color", "--no-ext-diff", "--date=format-local:%Y-%m-%d", "--format=\x1e%ad\x1f%h\x1f%s"],
        stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    day, commit, counted = "", "", False
    old = new = None
    renamed_from = renamed_to = None
    hunk_at = removed_from = 0
    lines: list[tuple[str, str]] | None = None
    pending: list[tuple[str, str, str, str]] = []  # kind, unit, the removed text, path
    added: set[str] = set()
    added_in: dict[str, list[str]] = collections.defaultdict(list)

    def settle() -> None:
        """Count the commit's removals that it did not write again or grow."""
        for kind, unit, text, path in pending:
            if text in added or (len(text) >= 3 and any(text in a for a in added_in[path])):
                continue
            if unit not in days[day][kind]:
                days[day][kind].add(unit)
                if samples is not None:
                    samples.append({"day": day, "kind": kind, "unit": unit, "repo": repo, "commit": commit, "path": path})
        pending.clear()
        added.clear()
        added_in.clear()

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
            settle()
            day, commit, subject = line[1:].split("\x1f", 2)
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
                born, text = lines[removed_from]
                if counts(path) and "TODO" not in text and born and born < day and \
                        (".md" not in (path or "") or (_depth(lines, removed_from, "straw-dog") <= 0 and "<straw-dog" not in text)):
                    unit = unit_of(path, lines, removed_from, method)
                    if unit:
                        pending.append((unit[0], unit[1], " ".join(text.split()), path))
                lines.pop(removed_from)
        elif line[0] == "+":
            lines.insert(hunk_at, (day, line[1:]))
            if counted:
                norm = " ".join(line[1:].split())
                added.add(norm)
                added_in[path].append(norm)
            hunk_at += 1
            removed_from = hunk_at
    close_block()
    settle()
    process.wait()
    if replayed is not None:
        replayed.update(files)
    return {d: {k: len(units) for k, units in kinds.items()} for d, kinds in days.items()}
