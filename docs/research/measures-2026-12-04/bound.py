"""Each request's units bound to the question its session stood on, and through the question's owner
to a ticket: bound.py <out dir> [--since YYYY-MM-DD]

A session's position is read from its own transcript: the line the host's hook puts in its context
each turn, `current: q-…` or `… at q-…`, and a `questions.py at q-…` it ran since. A subagent's
requests are charged to where the session that started it stood at that moment. A scheduled pass
with no person is a position of its own. Agreed at q-vb4cfy daily-cost-and-output-charts.
"""

from __future__ import annotations

import bisect
import collections
import json
import re
import sys
from pathlib import Path

import daily

_CURRENT = re.compile(r"^current: (q-[a-z0-9]{6})", re.MULTILINE)
_UNCHANGED = re.compile(r"window unchanged since your last one: [^\n;]*? at (q-[a-z0-9]{6})")
_AT_CALL = re.compile(r"questions\.py\"? at (q-[a-z0-9]{6})")
_OWNER = re.compile(r"^- \*\*owner\*\* \[([^\]]+)\]\(([^)]+)\)", re.MULTILINE)
_STATE = re.compile(r"^- \*\*state\*\* (\S+)", re.MULTILINE)
SCHEDULED, UNPLACED = "scheduled pass", "unplaced"


def _hook_text(entry: dict) -> str:
    attachment = entry.get("attachment") or {}
    if attachment.get("type") != "hook_additional_context":
        return ""
    content = attachment.get("content")
    return "\n".join(content) if isinstance(content, list) else str(content or "")


def _calls(entry: dict) -> str:
    content = (entry.get("message") or {}).get("content")
    if not isinstance(content, list):
        return ""
    return "\n".join(json.dumps(b.get("input", {})) for b in content
                     if isinstance(b, dict) and b.get("type") == "tool_use")


def _units(usage: dict) -> float:
    written = usage.get("cache_creation") or {}
    hour = written.get("ephemeral_1h_input_tokens", 0) or 0
    five = written.get("ephemeral_5m_input_tokens", 0) or 0
    if hour + five == 0:
        five = usage.get("cache_creation_input_tokens", 0) or 0
    return ((usage.get("input_tokens", 0) or 0) + 0.1 * (usage.get("cache_read_input_tokens", 0) or 0)
            + 2 * hour + 1.25 * five + 5 * (usage.get("output_tokens", 0) or 0))


def bind(folders: list[str], since: str) -> dict[str, dict[str, float]]:
    """Units by the position they were spent at, and by day."""
    spent: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    seen: set[str] = set()
    timelines: dict[str, list[tuple[str, str]]] = {}
    files = [f for folder in daily.PROJECTS.iterdir() if any(folder.name.startswith(p) for p in folders)
             for f in folder.rglob("*.jsonl")]
    mains = [f for f in files if "subagents" not in f.parts]
    subs = [f for f in files if "subagents" in f.parts]
    for path in mains:
        where, timeline, first_user = UNPLACED, [], True
        with open(path, encoding="utf-8", errors="replace") as lines:
            for line in lines:
                try:
                    entry = json.loads(line)
                except ValueError:
                    continue
                stamp = entry.get("timestamp") or ""
                if entry.get("type") == "user" and first_user and not entry.get("isMeta"):
                    content = (entry.get("message") or {}).get("content")
                    text = content if isinstance(content, str) else ""
                    if isinstance(content, list):
                        text = " ".join(b.get("text", "") for b in content if isinstance(b, dict))
                    if text.strip():
                        first_user = False
                        if text.lstrip().startswith("<scheduled-task"):
                            where = SCHEDULED
                if where != SCHEDULED:
                    hook = _hook_text(entry)
                    found = _CURRENT.findall(hook) or _UNCHANGED.findall(hook)
                    if entry.get("type") == "assistant":
                        found = _AT_CALL.findall(_calls(entry)) or found
                    if found:
                        where = found[-1]
                        timeline.append((stamp, where))
                message = entry.get("message") or {}
                usage = message.get("usage")
                if entry.get("type") != "assistant" or not usage or message.get("id") in seen:
                    continue
                seen.add(message.get("id"))
                if stamp and daily._local_day(stamp) >= since:
                    spent[where][daily._local_day(stamp)] += _units(usage)
        timelines[path.stem] = [(SCHEDULED, SCHEDULED)] if where == SCHEDULED and not timeline else timeline
    for path in subs:
        timeline = timelines.get(path.parent.parent.name, [])
        stamps = [s for s, _ in timeline]
        with open(path, encoding="utf-8", errors="replace") as lines:
            for line in lines:
                if '"usage"' not in line:
                    continue
                try:
                    entry = json.loads(line)
                except ValueError:
                    continue
                message = entry.get("message") or {}
                usage = message.get("usage")
                stamp = entry.get("timestamp") or ""
                if entry.get("type") != "assistant" or not usage or message.get("id") in seen or not stamp:
                    continue
                seen.add(message.get("id"))
                day = daily._local_day(stamp)
                if day < since:
                    continue
                if timeline and timeline[0][0] == SCHEDULED:
                    where = SCHEDULED
                else:
                    at = bisect.bisect_right(stamps, stamp) - 1
                    where = timeline[at][1] if at >= 0 else UNPLACED
                spent[where][day] += _units(usage)
    return {where: dict(days) for where, days in spent.items()}


def owners(repos: list[str]) -> dict[str, dict]:
    """Each question's entry in the tree's repositories: its state and the ticket that owns it, with
    that ticket's criteria met and open as they stand now."""
    found: dict[str, dict] = {}
    for repo in repos:
        store = Path(repo) / "docs" / "questions"
        if not store.is_dir():
            continue
        for entry in store.glob("q-*.md"):
            text = entry.read_text(encoding="utf-8", errors="replace")
            qid = entry.name[:8]
            owner = _OWNER.search(text)
            state = _STATE.search(text)
            row = {"slug": entry.stem[9:60], "state": state.group(1) if state else "?", "ticket": None}
            if owner:
                ticket = (entry.parent / owner.group(2)).resolve()
                body = ticket.read_text(encoding="utf-8", errors="replace") if ticket.is_file() else ""
                row["ticket"] = owner.group(1)
                row["met"] = len(re.findall(r"^\s*- \[[xX]\]", body, re.MULTILINE))
                row["open"] = len(re.findall(r"^\s*- \[ \]", body, re.MULTILINE))
                row["done"] = "/done/" in ticket.as_posix()
            found[qid] = row
    return found


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__.splitlines()[0], file=sys.stderr)
        return 2
    out = Path(argv[0])
    since = argv[argv.index("--since") + 1] if "--since" in argv else "2026-09-05"
    result = {}
    for name, (folders, repos, _) in daily.TREES.items():
        print(f"binding {name}", file=sys.stderr)
        result[name] = {"spent": bind(folders, since), "questions": owners(repos)}
    out.mkdir(parents=True, exist_ok=True)
    (out / "bound.json").write_text(json.dumps(result, indent=1, sort_keys=True, ensure_ascii=False), encoding="utf-8")
    print(out / "bound.json")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
