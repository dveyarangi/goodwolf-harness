# q-2imbl7 Does a message to another session meet the messages shelf at the moment it is sent?

- **record of** what it intends to become
- **part of** q-c5x3mh
- **state** open
- **rung** development: load-bearing, self-improvement: the method
- **opened** 2026-12-04T13:54:16Z
- **struck** 0, last 2026-12-04T13:54Z

## Where it stands

The messages shelf, `.agents/skills/recall/MESSAGES.md`, says what a message to another session
carries; the session mechanism's S10 says when one is written, and reaches the moment of sending
by the agent's attention alone. A host's call before a tool stands at that moment: on Claude Code
in the desktop app it fires on both send tools, a refusal stops the send and its reason reaches
the agent, and context given without a refusal arrives only after the message is gone (evidence,
*The probe, 2026-12-04*). So the shelf reaches the moment only through a refusal.

Agreed (decision 1): a message whose last line is not its wait line — `Waits: an answer`,
`Waits: the result of work` or `Waits: nothing` — is refused, the reason carrying the line's form
and the shelf whole. The shelf gives the line its form; the session mechanism's
`.agents/scripts/gw/before_send.py --hook claude-code` decides, the host's payload on standard
input, a refusal printed in the host's form with exit 0, an unreadable payload exit 1. The line
fits the person's scheme held at q-nqfpz2, which reads a forgotten wait where no hook holds it
(evidence, *The keeper's answer, 2026-12-04*).

The `before-send` branch in `hook.sh` stands, the Хранитель session's (dcfdccdb): it passes on
what the script prints, and lets the send pass where the script fails or no interpreter is
recorded.

Open: the wiring in the host's settings, which the Хранитель session has put to the person in its
own session; whether the other hosts have a call before a tool that sees a send.

Next: once wired, a live send without the line, refused in the desktop app, closes the question.

## Decisions

1. A message to another session is refused at the host's call before a send where its last line
   is not its wait line, `Waits: an answer`, `Waits: the result of work` or `Waits: nothing`; the
   reason carries the shelf — the person, 2026-12-04, «Missing Waits line». Not: refusing the first
   send of each turn, which costs every turn a message written twice.
   → [MESSAGES.md](../../.agents/skills/recall/MESSAGES.md)

Evidence: [q-2imbl7](evidence/q-2imbl7.md)
