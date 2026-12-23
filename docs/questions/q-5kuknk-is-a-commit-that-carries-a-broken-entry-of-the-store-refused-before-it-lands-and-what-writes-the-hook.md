# q-5kuknk Is a commit that carries a broken entry of the store refused before it lands, and what writes the hook that refuses it?

- **record of** what it intends to become
- **part of** q-qlox7i
- **state** open
- **rung** development: load-bearing, self-improvement: the method
- **asks** the person, 2026-12-09
- **opened** 2026-12-09T17:37:42Z
- **struck** 0, last 2026-12-09T17:37Z

## Where it stands

In fimonitor a commit carried a question with no line naming its evidence file; `questions.py
--check` failed for every session in the shared tree until it was mended. fimonitor sent up,
through Хранитель (2026-12-09), a check before a commit that touches `docs/questions/`, refusing it
while the store's check fails — judging only the entries the commit carries, so that another
session's uncommitted entry refuses nobody's commit.

What stands now: the `pre-push` hook, written by `harness.py --links`, checks each commit a push
sends in a copy of its own, and refuses a push that carries a broken entry; nothing checks a commit
as it lands. This clone's `pre-commit` is written by hand, on trial, and calls
`.agents/scripts/gw/pre_commit.sh` only for a commit that names no paths (S5 a commit holds one
session's work); no install writes a `pre-commit` in a recipient.

The options:

1. **Build it** — `questions.py` checks the entries a commit carries, from the paths Git hands the
   hook; `pre_commit.sh` calls it for every commit; `harness.py --links` writes the `pre-commit`
   hook beside `pre-push` in every tree (Хранитель's install), and this clone's hand-written hook
   calls it for every commit, on the person's word. A few seconds on a commit that touches the store.
2. **Leave it to the push** — a broken entry is refused before it leaves the tree; inside the
   shared tree it breaks the check for every session until mended, as in fimonitor.

Recommended: 1. In a tree where sessions share the working copy, a broken commit is everyone's
break at once; the push comes too late for them. A recipient's clone with no `pre-commit` in the
same weeks shows what a commit unchecked as it lands costs there (evidence: *A clone with no
hook — 2026-12-23*); that clone's hook is now written by hand, so an install that writes it meets
one there.

Next: the person chooses; on 1, the store's side built test-first, the hook's install sent to
Хранитель. Waits on the person.

Evidence: [q-5kuknk](evidence/q-5kuknk.md)
