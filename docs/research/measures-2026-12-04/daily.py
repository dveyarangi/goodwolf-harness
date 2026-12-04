"""What each day cost in tokens and what it produced, per tree: daily.py <out dir> [--since YYYY-MM-DD]

Reads Claude Code's transcripts under ~/.claude/projects, Codex's sessions under ~/.codex/sessions,
and each tree's git history, and writes
<out dir>/daily.json, which chart.py draws. Agreed at q-vb4cfy daily-cost-and-output-charts.

Tokens are units at the API's price ratios, as the measure of 2026-11-25 counts them: fresh input
1, a cache read 0.1, a five-minute cache write 1.25, a one-hour one 2, an output token 5. A request
is charged to what last woke its session; a subagent's own requests are counted apart. A Codex
session, a band of its own, is weighed at OpenAI's ratios: uncached input 1, cached 0.1, output 8;
it is placed by its working folder. Days are local dates.
"""

from __future__ import annotations

import collections
import datetime as dt
import json
import re
import subprocess
import sys
from compression import zstd
from pathlib import Path

PROJECTS = Path.home() / ".claude" / "projects"
CODEX = Path.home() / ".codex" / "sessions"

# Each tree: the host's transcript folders it owns (a folder's worktrees share its prefix), the
# repositories whose commits are its work, and the words its commits are named in.
TREES = {
    "goodwolf harness": (["D--Dev-AI-agents"], [r"D:\Dev\AI\agents"], "steps"),
    "fimonitor": (["D--Dev-AI-fimonitor"], [r"D:\Dev\AI\fimonitor"], "conventional"),
    "DriftSense agents": (
        ["D--Dev-DriftSense-workspace-agents"],
        [r"D:\Dev\DriftSense\workspace\agents", r"D:\Dev\DriftSense\workspace\admin",
         r"D:\Dev\DriftSense\workspace\static_frontend_farmer", r"D:\Dev\DriftSense\workspace\wrf_coordinator"],
        "steps",
    ),
    "frost_map": (
        ["D--Dev-DriftSense-workspace-frost-map"],
        [r"D:\Dev\DriftSense\workspace\frost_map", r"D:\Dev\DriftSense\workspace\forecast_collector"],
        "steps",
    ),
    "meteoscape": (["D--Dev-AI-meteoscape"], [r"D:\Dev\AI\meteoscape"], "steps"),
    "game-delta": (["D--Dev-workspaces-games-workspace-game-delta"],
                   [r"D:\Dev\workspaces\games_workspace\game-delta"], "conventional"),
}

STEPS = ("ALIGN", "TICKET", "PLAN", "IMPLEMENT", "VERIFY", "MAINTAIN", "DISCOVER", "RECALL",
         "CONCLUDE", "FIX", "EQUIP", "DREAM")
STORE = "store's own writes"
# Prefixes outside L8's list, mapped as the person agreed, 2026-12-04.
MAPPED = {
    **dict.fromkeys(("RULE", "RULE-FAILURE", "RULE-FAILURES", "REGISTER", "ENTRY", "LOCAL", "MECHANISM",
                     "SKILL", "HARNESS", "PRODUCT"), "ALIGN"),
    **dict.fromkeys(("RFC", "SPEC", "IMPACT"), "PLAN"),
    "TICKETS": "TICKET",
    **dict.fromkeys(("CODE", "CI", "CICD", "SCRIPTS"), "IMPLEMENT"),
    **dict.fromkeys(("RESEARCH", "EVIDENCE", "AUDIT", "ACP"), "DISCOVER"),
    **dict.fromkeys(("DOCS", "README", "GLOSSARY", "ARCHITECTURE", "EDGE", "SCRUB", "CHORE"), "MAINTAIN"),
    **dict.fromkeys(("QUESTIONS", "QUEUE", "SESSION", "SESSIONS", "CLOSE", "ORDER"), STORE),
}
CONVENTIONAL = ("feat", "fix", "docs", "refactor", "perf", "test", "chore", "revert")
WAKES = ("person", "another session", "subagents", "own subagent back", "compaction", "codex")
_PREFIX = re.compile(r"^([A-Za-z][A-Za-z_-]*)(?:\([^)]*\))?!?:")


def _local_day(stamp: str) -> str:
    return dt.datetime.fromisoformat(stamp.replace("Z", "+00:00")).astimezone().date().isoformat()


def _wake(entry: dict) -> str | None:
    """What a user entry in a session's transcript is: the same reading as cost.py's."""
    content = entry.get("message", {}).get("content")
    if isinstance(content, list):
        if any(isinstance(b, dict) and b.get("type") == "tool_result" for b in content):
            return None
        text = " ".join(b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text")
    else:
        text = content if isinstance(content, str) else ""
    if not text.strip():
        return None
    if entry.get("isMeta") and "cross-session" not in text:
        return None
    if "session is being continued" in text[:300] or entry.get("isCompactSummary"):
        return "compaction"
    if "cross-session-message" in text or "side-sessions-event" in text:
        return "another session"
    if "<task-notification" in text:
        return "own subagent back"
    if text.lstrip().startswith("<local-command"):
        return None
    return "person"


def tokens(folders: list[str], since: str) -> dict[str, dict[str, float]]:
    days: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    seen: set[str] = set()
    files = [f for folder in PROJECTS.iterdir() if any(folder.name.startswith(p) for p in folders)
             for f in folder.rglob("*.jsonl")]
    for path in files:
        sub = "subagents" in path.parts
        wake = "subagents" if sub else "person"
        with open(path, encoding="utf-8", errors="replace") as lines:
            for line in lines:
                if '"usage"' not in line and '"type":"user"' not in line:
                    continue
                try:
                    entry = json.loads(line)
                except ValueError:
                    continue
                stamp = entry.get("timestamp") or ""
                if entry.get("type") == "user" and not sub:
                    woke = _wake(entry)
                    if woke:
                        wake = woke
                    continue
                if entry.get("type") != "assistant" or not stamp:
                    continue
                message = entry.get("message") or {}
                usage = message.get("usage")
                key = message.get("id")
                if not usage or key in seen:
                    continue
                seen.add(key)
                day = _local_day(stamp)
                if day < since:
                    continue
                written = usage.get("cache_creation") or {}
                hour = written.get("ephemeral_1h_input_tokens", 0) or 0
                five = written.get("ephemeral_5m_input_tokens", 0) or 0
                if hour + five == 0:
                    five = usage.get("cache_creation_input_tokens", 0) or 0
                units = ((usage.get("input_tokens", 0) or 0) + 0.1 * (usage.get("cache_read_input_tokens", 0) or 0)
                         + 2 * hour + 1.25 * five + 5 * (usage.get("output_tokens", 0) or 0))
                days[day][wake] += units
    return {day: dict(kinds) for day, kinds in days.items()}


def codex(since: str) -> dict[str, dict[str, float]]:
    """Each Codex session's spend by day, keyed by the working folder it names: the rise of its
    running total between token counts, or the last request's own where the total starts again."""
    folders: dict[str, dict[str, float]] = {}
    for path in CODEX.rglob("*.jsonl*"):
        raw = path.read_bytes()
        if path.suffix == ".zst":
            raw = zstd.decompress(raw)
        cwd, before = "", None
        days = folders
        for line in raw.decode("utf-8", errors="replace").split("\n"):
            if '"session_meta"' in line and not cwd:
                try:
                    cwd = json.loads(line)["payload"].get("cwd", "")
                except (ValueError, KeyError, AttributeError):
                    pass
                continue
            if '"token_count"' not in line:
                continue
            try:
                entry = json.loads(line)
                info = entry["payload"]["info"] or {}
            except (ValueError, KeyError, TypeError):
                continue
            total, last = info.get("total_token_usage"), info.get("last_token_usage")
            if not total:
                continue
            if before and total.get("input_tokens", 0) >= before.get("input_tokens", 0):
                spent = {k: total.get(k, 0) - before.get(k, 0) for k in total}
            else:
                spent = last or total
            before = total
            day = _local_day(entry.get("timestamp") or "")
            if day < since:
                continue
            cached = spent.get("cached_input_tokens", 0)
            units = spent.get("input_tokens", 0) - cached + 0.1 * cached + 8 * spent.get("output_tokens", 0)
            if units > 0:
                days.setdefault(cwd.lower().rstrip("\\"), collections.Counter())[day] += units
    return folders


def _git(repo: str, *args: str) -> str:
    done = subprocess.run(["git", "-C", repo, "-c", "core.quotepath=off", *args], capture_output=True,
                          encoding="utf-8", errors="replace")
    return done.stdout if done.returncode == 0 else ""


def kind_of(subject: str, words: str) -> str:
    match = _PREFIX.match(subject)
    if not match:
        return "other"
    prefix = match.group(1)
    if words == "conventional":
        prefix = prefix.lower()
        return prefix if prefix in CONVENTIONAL else "other"
    prefix = prefix.upper()
    if prefix in STEPS:
        return prefix
    return MAPPED.get(prefix, "other")


def commits(repos: list[str], words: str, since: str) -> dict[str, dict[str, int]]:
    days: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for repo in repos:
        for line in _git(repo, "log", "--no-merges", f"--since={since}", "--date=format-local:%Y-%m-%d",
                         "--format=%ad\x1f%s").splitlines():
            day, _, subject = line.partition("\x1f")
            if day >= since:
                days[day][kind_of(subject, words)] += 1
    return {day: dict(kinds) for day, kinds in days.items()}


RECORDS = {
    "questions opened": re.compile(r"^\+- \*\*opened\*\*"),
    "questions closed": re.compile(r"^\+- \*\*state\*\* closed"),
    "tickets minted": re.compile(r"^\+- \*\*Minted:\*\*"),
    "tickets done": re.compile(r"^\+- \*\*Status:\*\* Done"),
    "entry-contract versions": re.compile(r"^\+Entry contract: v\d+"),
    "criteria met": re.compile(r"^\+\s*- \[[xX]\]"),
}


def records(repos: list[str], since: str) -> dict[str, dict[str, int]]:
    """Lines each day's commits added that open or close a question, mint or finish a ticket, or
    bump the entry contract; a record moved whole is a rename, and adds none of them."""
    days: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for repo in repos:
        day = ""
        for line in _git(repo, "log", "--no-merges", f"--since={since}", "-M", "-p", "--unified=0",
                         "--date=format-local:%Y-%m-%d", "--format=\x1e%ad", "--", "docs/questions",
                         "docs/tickets", "AGENTS.md").split("\n"):  # splitlines() would split at \x1e
            if line.startswith("\x1e"):
                day = line[1:]
                continue
            if not line.startswith("+") or day < since:
                continue
            for name, pattern in RECORDS.items():
                if pattern.match(line):
                    days[day][name] += 1
    return {day: dict(kinds) for day, kinds in days.items()}


# What the sessions did not write: recorded API inputs, archives, images, data, and code taken from
# elsewhere - a minified or bundled file, a source map, a vendored folder, or a file one commit
# changed by more than 5,000 lines, which no session writes by hand.
_NOT_WRITTEN = re.compile(
    r"^docs/cases/|(^|/)(node_modules|vendor|third_party|dist|build)/|\.min\.(js|css)$|bundle[^/]*\.js$|"
    r"\.(json|jsonl|zip|zst|gz|png|jpe?g|gif|webp|ico|svg|pdf|lock|ttf|otf|woff2?|mp3|wav|ogg|glb|gltf|bin|exe|"
    r"dll|map|csv|tsv|dbf|shp|shx|prj|cpg|qgz|eml|geojson|parquet|nc|grib2?)$", re.IGNORECASE)
LARGEST_CHANGE = 5_000
_METHOD = re.compile(r"^(\.agents/.*\.md|AGENTS\.md|CLAUDE\.md|local\.rules\.md)$")
BANDS = ("method", "records", "code")


def _band(path: str) -> str | None:
    if _NOT_WRITTEN.search(path):
        return None
    if _METHOD.match(path):
        return "method"
    return "records" if path.endswith(".md") else "code"


_RENAMED = re.compile(r"\{[^{}]* => ([^{}]*)\}")


def _new_path(path: str) -> str:
    """The path a renamed file has after the commit, from git's `a/{b => c}/d` or `b => c`."""
    path = _RENAMED.sub(lambda m: m.group(1), path)
    return path.split(" => ")[-1].replace("//", "/")


def churn(repos: list[str], words: str, since: str) -> dict[str, dict[str, int]]:
    """The lines each day's commits added and removed in what the sessions wrote, by band: a
    rewrite counts as much as a new line. A rename counts only what changed in it, and a commit of
    the store's own writes, a script's, counts nothing."""
    days: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for repo in repos:
        day, counted = "", False
        out = _git(repo, "log", "--no-merges", f"--since={since}", "-M", "--numstat",
                   "--date=format-local:%Y-%m-%d", "--format=\x1e%ad\x1f%s")
        for line in out.split("\n"):
            if line.startswith("\x1e"):
                day, _, subject = line[1:].partition("\x1f")
                counted = day >= since and kind_of(subject, words) != STORE
                continue
            parts = line.split("\t")
            if not counted or len(parts) != 3 or not parts[0].isdigit() or not parts[1].isdigit():
                continue
            band = _band(_new_path(parts[2]))
            if band and int(parts[0]) + int(parts[1]) <= LARGEST_CHANGE:
                days[day][band] += int(parts[0]) + int(parts[1])
    return {day: dict(bands) for day, bands in days.items()}


EARLIEST = "2025-12-01"
METHOD_TREE = "goodwolf harness"  # the tree whose output is the method: its rules and skills count as output
# The day the harness reached a tree that was worked before it, in Cursor, Codex or Claude Code.
HARNESS_SINCE = {"DriftSense agents": "2026-09-27", "frost_map": "2026-09-09", "meteoscape": "2026-10-14"}


def _compare(name: str, tree: dict, cut: str, until: str) -> list[dict]:
    """A tree's work before the harness reached it and after, per turn of the person's."""
    rows = []
    for period, first, last in (("before", EARLIEST, (dt.date.fromisoformat(cut) - dt.timedelta(days=1)).isoformat()),
                                ("after", cut, until)):
        inside = lambda days: [v for d, v in days.items() if first <= d <= last]
        turns_by = collections.Counter()
        for counts in inside(tree["turns"]):
            turns_by.update(counts)
        person = turns_by["claude"] + turns_by["codex"] + turns_by["cursor"]
        commits_n = sum(sum(c.values()) for c in inside(tree["commits"]))
        changed = sum(sum(c.values()) for c in inside(tree["churn"]))
        reworked = sum(sum(k.values()) for k in inside(tree["rework"]))
        reworked_code = sum(k.get("code", 0) for k in inside(tree["rework"]))
        units = sum(sum(c.values()) for c in inside(tree["tokens"]))
        rows.append({"tree": name, "period": period, "from": first, "to": last, "turns": person,
                     "claude": turns_by["claude"], "codex": turns_by["codex"], "cursor": turns_by["cursor"],
                     "cursor steps": turns_by["cursor steps"], "cursor tokens in": turns_by["cursor tokens in"],
                     "cursor tokens out": turns_by["cursor tokens out"], "commits": commits_n,
                     "changed": changed, "reworked": reworked, "reworked code": reworked_code, "units": units})
    return rows


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__.splitlines()[0], file=sys.stderr)
        return 2
    out = Path(argv[0])
    since = argv[argv.index("--since") + 1] if "--since" in argv else "2026-09-05"
    out.mkdir(parents=True, exist_ok=True)
    data = {"since": since, "until": dt.date.today().isoformat(), "wakes": WAKES, "trees": {}, "compare": []}
    import turns  # the person's turns and the reworks; it reads this module, so it is loaded here
    print("reading Codex", file=sys.stderr)
    by_folder = codex(EARLIEST)
    codex_turns = turns.codex_turns(EARLIEST)
    print("reading Cursor", file=sys.stderr)
    cursor_turns = turns.cursor_turns(EARLIEST)
    samples: list[dict] = []
    for name, (folders, repos, words) in TREES.items():
        print(f"reading {name}", file=sys.stderr)
        spent = tokens(folders, EARLIEST)
        for folder, days in by_folder.items():
            if any(folder == r.lower() or folder.startswith(r.lower() + "\\") for r in repos):
                for day, units in days.items():
                    spent.setdefault(day, {})["codex"] = spent.get(day, {}).get("codex", 0) + units
        reworked: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        for repo in repos:
            for day, kinds in turns.rework(repo, words, EARLIEST, method=name == METHOD_TREE, samples=samples).items():
                reworked[day].update(kinds)
        tree = data["trees"][name] = {
            "words": words,
            "tokens": spent,
            "commits": commits(repos, words, EARLIEST),
            "records": records(repos, EARLIEST),
            "churn": churn(repos, words, EARLIEST),
            "rework": {d: dict(k) for d, k in reworked.items()},
            "turns": turns.host_turns(name, EARLIEST, codex_turns, cursor_turns),
        }
        if name in HARNESS_SINCE:
            data["compare"] += _compare(name, tree, HARNESS_SINCE[name], data["until"])
    (out / "reworks.json").write_text(json.dumps(samples, indent=1, ensure_ascii=False), encoding="utf-8")
    (out / "daily.json").write_text(json.dumps(data, indent=1, sort_keys=True), encoding="utf-8")
    print(out / "daily.json")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
