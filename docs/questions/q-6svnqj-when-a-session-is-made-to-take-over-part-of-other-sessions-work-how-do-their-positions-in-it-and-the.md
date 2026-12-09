# q-6svnqj When a session is made to take over part of other sessions' work, how do the decisions they carry for it, and their positions in it, move to it?

- **record of** what happened
- **part of** q-mvd4pi
- **state** closed:decided
- **answer** [S12, a part cut for a session takes what the others carry for it](../../.agents/mechanisms/session/session.rules.md) — the user, 2026-12-09
- **realizes** derived
- **rung** development: a feature, self-improvement: a rule
- **opened** 2026-12-07T23:59:27Z
- **struck** 0, last 2026-12-07T23:59Z

## Where it stands

A session made to take over part of other sessions' work — in fimonitor, a new zone and its
session — found the decisions that part needs still in the others' decisions tables, and that
part's questions still their positions; the decisions were the problem, the positions only part of
it (the user, 2026-12-08). The store already moves the marks inside the part once the new session
stands on its question; what stayed were decisions about the part marked outside it.

Landed: S12, a part cut for a session takes what the others carry for it — the part's session
stands on its question at once; the one cutting reads `sessions.py --cut <q-id>`, every running
session's position, unit and marked waits, those inside the part named so, and tells each session
standing or holding inside it, or carrying a wait outside it that decides something of it, which;
a session told moves its position out, lets go its unit there, and sends each such wait to the
part's session, which writes it into a question of the part and marks it there. S9 amended: a
decision on a question two running sessions stand on is both sessions'. Tried on a fresh reader and
reworded on what it could not tell: who stands the part's session on its question, what `--cut`
lists, where a session told steps off to.

Not decided here: a role for the part's session in a tree's table of roles, which is that tree's
local rules'; a session told that disputes that a wait is the part's, which asks the one cutting
as any question.

## Decisions

1. **A decision moves by what it decides, not by where it is marked** — the one cutting reads every
   running session's waits, `sessions.py --cut` listing them; each session carrying one that falls
   in the part sends it to the part's session, which marks it there; a part is a question and what
   stands under it, no zone in core. The user, 2026-12-09 → [S12](../../.agents/mechanisms/session/session.rules.md)
2. **A mark on a question two running sessions stand on is both sessions'** — S9 amended, the
   store's window kept as it shows it. The user, 2026-12-09 → [S9](../../.agents/mechanisms/session/session.rules.md)

Evidence: [q-6svnqj](evidence/q-6svnqj.md)
