# q-2imbl7 Does a message to another session meet the messages shelf at the moment it is sent?

- **record of** what it intends to become
- **part of** q-c5x3mh
- **state** open
- **rung** development: load-bearing, self-improvement: the method
- **opened** 2026-12-04T13:54:16Z
- **struck** 0, last 2026-12-04T13:54Z

## Where it stands

The messages shelf, `.agents/skills/recall/MESSAGES.md`, says what a message to another session
carries; the session mechanism's S10 says when one is written. Nothing brings the shelf to the
moment of sending: it reaches that moment by the agent's attention alone, and on 2026-12-04 the
Хранилище session sent messages without opening it. A host's call before a tool stands at that
moment.

Shown on Claude Code in the desktop app (evidence, *The probe, 2026-12-04*): the call fires on
both send tools, `SendMessage` and `mcp__ccd_session_mgmt__send_message`, and a send through
`SendMessage` to a `local_` id runs the other inside it, so both fire; a refusal stops the send
before it leaves, and its reason reaches the agent as the tool's error; context given without a
refusal reaches the agent only with the tool's result, after the message is gone. A change to the
host's settings is read at the next call, with no restart.

So only a refusal brings the shelf before the message leaves, and each refusal costs the message
written twice. Proposed, not agreed: refuse a message whose last line does not say what its sender
waits for — `Waits: an answer`, `the result of work` or `nothing`, the shelf's *Say what you wait
for* given a form a script reads — with the shelf's checklist as the reason; any other passes.

Open: whether the trigger is that missing line, or the first send of each turn; the line's form,
which the shelf would then own; the `before-send` branch in `hook.sh`, the mechanism-shape's,
which the Хранитель session keeps, and the script it calls, the session mechanism's; whether the
other hosts have a call before a tool that sees a send.

Next: the person's word on the trigger, then the Хранитель session's on the branch.

Evidence: [q-2imbl7](evidence/q-2imbl7.md)
