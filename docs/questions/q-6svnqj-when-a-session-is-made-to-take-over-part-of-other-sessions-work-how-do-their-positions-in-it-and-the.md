# q-6svnqj When a session is made to take over part of other sessions' work, how do their positions in it and the waits under it move to it?

- **record of** what it intends to become
- **part of** q-mvd4pi
- **state** open
- **realizes** derived
- **rung** development: a feature, self-improvement: a rule
- **opened** 2026-12-07T23:59:27Z
- **struck** 0, last 2026-12-07T23:59Z

## Where it stands

A session made to take over part of other sessions' work — in fimonitor, a new zone and its
session — finds that part's questions still the others' positions, and their waits still in the
others' tables. S9 moves a held unit by `sessions.py --take`, and nothing moves a position or the
waits under it.

What the store already does: a wait leaves a session's table once another running session holds
its question or one above it, or stands nearer it. So the new session's own `at` or hold on the
part's root takes the waits under it into its table. What it lacks: the others are not told to
step off, nothing reports who stands inside the part, and until 2026-12-08 two sessions standing
one inside the other each took the wait from the other, and it reached neither table — mended in
the script the same day.

Proposed, not agreed, beside S9: the session made to take a part holds its question, or stands
on it, at once; `sessions.py` reports every running session standing inside it, and each is told
to step off to the question above. Not proposed: a zone in core, which has none — a question
subtree is the part.

Next: the shape put to the person.

Evidence: [q-6svnqj](evidence/q-6svnqj.md)
