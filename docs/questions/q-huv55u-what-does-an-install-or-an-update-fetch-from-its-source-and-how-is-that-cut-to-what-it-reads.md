# q-huv55u What does an install or an update fetch from its source, and how is that cut to what it reads?

- **record of** what happened
- **part of** q-t5vmk3
- **state** closed:decided
- **role** Аудит и обслуживание
- **answer** [harness.evidence](../mechanisms/harness.evidence.md) — the user gave the work, 2026-12-30
- **rung** development: a product slice, self-improvement: a rule
- **opened** 2026-12-30T10:36:53Z
- **struck** 0, last 2026-12-30T10:36Z

## Where it stands

The user, 2026-12-30, gave the work to the role Аудит и обслуживание, and it is built in
`harness.py`: the clone leaves file contents out, what ships is fetched in one trip — core, the
entry file, the host's stub, the license and the front page together — and the incoming installer
is lent the same clone, while the source's real address is still what the tree records.

Measured from GitHub: 56.9 MB, fetched twice in an install, before; 3.7 MB once after, the same 134
files. One fetch took 11 s before and 9 s after. An incoming installer older than this change does
not know the loan and clones for itself, as before. A source that cannot leave contents out sends
them all, as before.

A whole install from GitHub into an empty tree, both installers new, run at `6c51294a`: one clone,
every gate passed, 35 s on a loaded machine. What was tried and refuted on the way is in the harness's evidence
([harness.evidence.md](../mechanisms/harness.evidence.md)).
