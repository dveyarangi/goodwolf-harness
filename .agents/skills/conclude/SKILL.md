---
name: conclude
description: >-
  Use when a session ends, or the user asks to conclude the current chat, or tells a session that
  holds a role to drop it.
---

Mechanism: session

Before anything else: a session that holds a role is not concluded. Say that the person ends it
by telling it to drop its role and to conclude, and stop — nothing below runs. Told by the
person to drop its role, run `sessions.py --drop-name --session <tag>`, and go on below only if
the person also asked it to conclude.

Go over the session once more for what it left undone — a step a reply promised and did not take,
a decision not landed in its home, a change of its own not committed, drift met and left
unrepaired, a message held for another session — and finish or name each.

Write one session record under `docs/sessions/`, named `NNNN-<YYYYMMDD>-<name>.md`, its number
the next after the highest there and its name a few words of what the session did — tier 2, kept
by design: the account of what happened, for a reader who has the tree and not the transcript, by
its decisions rather than its commits. It opens with
`- **record of** what happened`, the line after its title, and holds:

- Each decision with what chose it: the alternatives weighed, what refuted them, and the
  correction that turned the answer, in the user's words where the wording carried the point. The
  decision's home holds the result and who decided it; the reasoning stays here unless an
  evidence file or an ADR took it.
- <straw-dog question="q-mvd4pi">General principles the session derived that have no home yet, each
  named as such.</straw-dog>
- What was done, linked where another record holds it.
- What was refuted or went wrong, and what it taught.
- The open questions the session touched, each with where it stands and what it waits on.
- <straw-dog question="q-mvd4pi">What continues, and the first step of the next session.</straw-dog>

The session's other record is its row, `docs/sessions/rows/<tag>`, one line that `sessions.py`
alone writes: `<tag> running|ended <YYYY-MM-DDTHH:MMZ> <q-id>|- [<q-id>,… up to four] [holds <q-id> | taken <q-id> by <tag>] [as <name>]`,
tier 1 through the window and the wake. It is gone when it bears no name, reads ended and is seven
days old or more; a row bearing a name is never ended by its silence nor removed.

Write the leans the installed rule below asks for, then commit and push the session's work with
them, as the project's local file says, before its row is ended; the ended row goes with the next
commit that carries the rows.

Where the host lets a session rename itself, prefix this session's name there with `(closed) `
before the row is ended.

## Installed from other mechanisms

<installed by="questions">
**Q3** Write a lean line on each question the session touched and left open —
`questions.py lean q-N '<line>' --session <tag>` — and nothing else: placements and closures were written as they
happened.
</installed>

<installed by="session">
**S2** As the conclude's last act, run `sessions.py --end --session <tag>`.
</installed>
