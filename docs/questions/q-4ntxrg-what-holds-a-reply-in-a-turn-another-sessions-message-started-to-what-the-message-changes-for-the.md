# q-4ntxrg What holds a reply, in a turn another session's message started, to what the message changes for the person?

- **record of** what it intends to become
- **part of** q-cdw6yk
- **state** open
- **role** Лесник
- **rung** development: load-bearing, self-improvement: the method
- **opened** 2026-12-29T23:25:06Z
- **struck** 0, last 2026-12-29T23:25Z

## Where it stands

**The problem.** S10 what-one-session-writes-to-another has the person told of a message only what it changes
for them. It was loaded and did not hold: a landing the person had decided was retold to them in four
paragraphs, 2026-12-30, the second strike of the register's entry *A message nobody waited on was sent, and its
receiver retold it to the person — 2026-11-22* ([rule failures](../rule-failures.md)). It is no single slip: of
175 replies this tree's sessions gave since 2026-12-23 in turns another session's message started, 142 ran past 600
characters, the median 1,224 (evidence: *How long such replies run*).

**Decided and built** (decision 1): in a turn another session's message started, the hook that brings the window
adds one line before it, `PEER_LINE` of `.agents/scripts/gw/questions.py`:

> another session's message started this turn: tell the person only what it changes for them, in one line where that is nothing

The hook knows such a turn by how its message opens, the two openings the host's transcripts hold; the person's own
message quoting one is not taken for it. Only Claude Code lets one session write to another here; elsewhere S10
alone holds. S10's sentence stays.

**Open.** Whether the host hands its hook the message with that opening: only the transcript was read, so the first
message to arrive after the landing shows it. Whether the line holds: the count is run again once some fifty such
turns have passed, and a sample of the replies read, since length alone does not tell a retelling; no change takes
the line out.

**Next.** Лесник looks for the line at the next message another session sends it, then counts again. Nothing waits
on the person.

## Decisions

1. The line is added — the user, 2026-12-30, shown its text, its cost and the choice of refusing it, and advised to add
   it: «Да, добавь». Proposed by Хранитель on the second strike of the register's entry.
   → `.agents/scripts/gw/questions.py`

Evidence: [q-4ntxrg](evidence/q-4ntxrg.md)
