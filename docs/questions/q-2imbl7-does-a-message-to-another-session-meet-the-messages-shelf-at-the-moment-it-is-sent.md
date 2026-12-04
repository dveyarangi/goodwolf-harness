# q-2imbl7 Does a message to another session meet the messages shelf at the moment it is sent?

- **record of** what happened
- **part of** q-c5x3mh
- **state** closed:decided
- **answer** [MESSAGES.md](../../.agents/skills/recall/MESSAGES.md) — the person, 2026-12-04
- **rung** development: load-bearing, self-improvement: the method
- **opened** 2026-12-04T13:54:16Z
- **struck** 0, last 2026-12-04T13:54Z

## Where it stands

A message to another session meets the messages shelf at the moment it is sent, where the host's
call before a send is wired. It ends with its wait line — `Waits: an answer`, `Waits: the result
of work` or `Waits: nothing` — and a send without it is refused by the session mechanism's
`.agents/scripts/gw/before_send.py`, the reason the line's form and the shelf whole; the line is
read above the notice the desktop app appends to a send from a session that has handled another's
artifact content. The hooks' wrapper calls it and lets the send pass where it fails. Checked live
in the desktop app (evidence, *The live check, 2026-12-04*). A host with no call before a send is
held by the shelf alone, and the receiver's reading of a forgotten wait, the person's scheme held
at q-nqfpz2.

## Decisions

1. A message to another session is refused at the host's call before a send where its last line
   is not its wait line, `Waits: an answer`, `Waits: the result of work` or `Waits: nothing`; the
   reason carries the shelf — the person, 2026-12-04, «Missing Waits line». Not: refusing the first
   send of each turn, which costs every turn a message written twice.
   → [MESSAGES.md](../../.agents/skills/recall/MESSAGES.md)

Evidence: [q-2imbl7](evidence/q-2imbl7.md)
