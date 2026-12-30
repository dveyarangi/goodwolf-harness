# Mechanism: mechanism-shape
"""A host's hook under the interpreter: every mechanism's hook line, then the store's hook.

    python .agents/scripts/gw/hook.py <host>    (the host's payload on standard input)

`hook.sh` finds the interpreter and hands it here. Every message waits for this, so one process
runs it all: each line is its script's own `main`, called with the payload on standard input, as
its command line would have it. What the lines print is handed to the store's hook as `GW_NOTICE`,
which prints it in the host's own form.
"""

from __future__ import annotations

import importlib
import io
import json
import os
import sys
from datetime import datetime
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
# Where each host reads the skills by a link; one that reads them in place has none.
LINKS = {"claude-code": ".claude/skills", "cursor": ".cursor/skills"}


def main(argv: list[str], root: Path) -> int:
    host, payload = argv[0], sys.stdin.buffer.read()
    lines = _at_a_start(root, host, payload) if _starts(payload) else []
    # The harness mechanism's line decides by the payload whether the event asks it anything.
    lines.append(_said("entry_notice", payload, ["--hook", host], root))
    lines.append(_local_time())
    os.environ["GW_NOTICE"] = "\n".join(line for line in lines if line)
    sys.stdin = _reading(payload)
    return importlib.import_module("questions").main(["--hook", host], root) or 0


def _at_a_start(root: Path, host: str, payload: bytes) -> list[str]:
    """What a session's start alone is told: installed blocks out of step with their rules files
    and settings; a list of closed files the host is not set to hold; and, in a worktree that
    lacks its host's link to the skills — a new one has none, the links being outside every
    commit — the link step's line, the step making them."""
    lines = [
        _said("inject_rules", payload, ["--check", "--line"], root),
        # TODO q-j2ryiq: this line looks for the list's former name until an update can say once what it asks.
        _said("before_tool", payload, ["--line", host], root),
    ]
    link = LINKS.get(host)
    if link and (root / ".agents/skills").is_dir() and not os.path.lexists(root / link):
        lines.append(_said("harness", payload, [".", "--links", "--line"]))
    return lines


def _starts(payload: bytes) -> bool:
    """Whether the event is a session's start; a payload that cannot be read is the store's hook
    to answer."""
    try:
        return str(json.loads(payload)["hook_event_name"]).lower() == "sessionstart"
    except (ValueError, KeyError, TypeError):
        return False


def _said(script: str, payload: bytes, *call: object) -> str:
    """What a mechanism's script prints when called; nothing where the tree lacks it or it fails,
    since a line that cannot be told may not hold back the person's message."""
    if not (SCRIPTS / f"{script}.py").is_file():
        return ""
    out = io.TextIOWrapper(io.BytesIO(), encoding="utf-8", newline="\n")
    streams = sys.stdin, sys.stdout, sys.stderr
    sys.stdin, sys.stdout, sys.stderr = _reading(payload), out, io.StringIO()
    try:
        importlib.import_module(script).main(*call)
        out.flush()
        return out.buffer.getvalue().decode("utf-8").strip("\r\n")
    except (Exception, SystemExit):  # noqa: BLE001 — the boundary between one mechanism's line and the next
        return ""
    finally:
        sys.stdin, sys.stdout, sys.stderr = streams


def _reading(payload: bytes) -> io.TextIOWrapper:
    return io.TextIOWrapper(io.BytesIO(payload), encoding="utf-8")


def _local_time() -> str:
    """Last, at every event: the model has no clock between its commands, and neither a person's
    message nor another session's carries one."""
    now = datetime.now().astimezone()
    offset = f"{now:%z}"
    return f"local time: {now:%Y-%m-%d %H:%M:%S} {offset[:3]}:{offset[3:5]}"


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:], SCRIPTS.parents[2]))
