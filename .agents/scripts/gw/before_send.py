# Mechanism: session
"""What a host's call before a send to another session is answered with: a refusal, where the
message does not end with its wait line.

    python .agents/scripts/gw/before_send.py --hook <host>    (the host's payload on standard input)

A message to another session ends with the line that says what its sender waits for, in the form
the messages shelf gives, `.agents/skills/recall/MESSAGES.md`. A send whose message lacks it is
answered with the host's own form of a refusal, its reason the line's form and the shelf whole,
so the shelf reaches the agent at the moment of sending; any other call is answered with nothing.
A send that carries no message, a subscription alone, passes, and so does one that stays inside the
session: to a subagent of its own, or from one to the main conversation.

The script exits clean whenever it has decided. A payload it cannot read fails, and a usage it does
not know is an error; what the wrapper does with either is its own.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

USAGE = "usage: before_send.py --hook <host>"
SHELF = ".agents/skills/recall/MESSAGES.md"
WAITS = ("an answer", "the result of work", "nothing")
# The tools that send to another session, by the names Claude Code gives them; a send through the
# first to a session runs the second inside it, and both are answered alike.
SENDS = ("SendMessage", "mcp__ccd_session_mgmt__send_message")
_LINE = re.compile(r"^Waits: (" + "|".join(re.escape(wait) for wait in WAITS) + r")\.?$")
# A line the host appends after the sender's text, with all that follows it: Claude Code's desktop
# app adds its notice to the inner send of a session that has handled another's artifact content.
HOST_TAILS = ("<artifact-content-authored-by-others/>",)
# The name a subagent gives the conversation that started it.
MAIN = "main"


def main(argv: list[str], root: Path | None = None) -> int:
    """Answers one call: the refusal on standard output, or nothing."""
    if len(argv) != 2 or argv[0] != "--hook" or argv[1] not in _REFUSALS:
        print(USAGE, file=sys.stderr)
        return 2
    try:
        call = json.loads(_payload())
        tool, tool_input = call["tool_name"], call.get("tool_input") or {}
    except (ValueError, KeyError, TypeError, AttributeError):
        print("before_send: the host's payload could not be read", file=sys.stderr)
        return 1
    if tool not in SENDS or not isinstance(tool_input, dict):
        return 0
    message = tool_input.get("message")
    if not isinstance(message, str) or not message.strip() or waits(message):
        return 0
    if within(tool_input.get("to"), call.get("transcript_path")):
        return 0
    print(_REFUSALS[argv[1]](_reason(root or Path.cwd())))
    return 0


def _payload() -> str:
    """The host's payload, read as UTF-8 whatever the console's code page: a message in another
    script would not decode under it."""
    buffer = getattr(sys.stdin, "buffer", None)
    return buffer.read().decode("utf-8", "replace") if buffer else sys.stdin.read()


def waits(message: str) -> bool:
    """Whether the sender's last line that holds anything is its wait line, read above a tail the
    host appended."""
    lines = [line.strip() for line in message.replace("\r", "").split("\n")]
    for at, line in enumerate(lines):
        if line in HOST_TAILS:
            lines = lines[:at]
            break
    lines = [line for line in lines if line]
    return bool(lines) and bool(_LINE.match(lines[-1]))


def within(recipient: object, transcript: object) -> bool:
    """Whether a send stays inside the session. A subagent is known by the file Claude Code keeps of
    it beside the session's transcript, never by how its name looks: a session may be addressed by
    its title, which can be anything."""
    if recipient == MAIN:
        return True
    if not isinstance(recipient, str) or not recipient.isalnum() or not isinstance(transcript, str):
        return False
    path = Path(transcript)
    subagents = path.parent if path.parent.name == "subagents" else path.with_suffix("") / "subagents"
    return (subagents / f"agent-{recipient}.jsonl").is_file()


def _reason(root: Path) -> str:
    form = ", ".join(f"`Waits: {wait}`" for wait in WAITS)
    said = (
        "Not sent: a message to another session ends with the line that says what you wait for, "
        f"one of {form}. Read the messages shelf, {SHELF}, then write the message again."
    )
    try:
        shelf = (root / SHELF).read_bytes().decode("utf-8", "replace").replace("\r", "")
    except OSError:
        return said
    return said + "\n\n" + shelf.strip()


def _claude_code(reason: str) -> str:
    return json.dumps(
        {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                "permissionDecisionReason": reason}},
    )


_REFUSALS = {"claude-code": _claude_code}


if __name__ == "__main__":
    # A Windows console or pipe defaults to a code page that holds few characters: a title or a
    # document in another script, printed as-is, would end the run with nothing shown.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
