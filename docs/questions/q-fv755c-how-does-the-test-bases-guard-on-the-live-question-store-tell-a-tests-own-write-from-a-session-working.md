# q-fv755c How does the test base's guard on the live question store tell a test's own write from a session working in the tree at the same time?

- **record of** what happened
- **part of** q-453b5j
- **state** closed:decided
- **answer** [the test base's test](../../.agents/scripts/gw/test/test_repository.py) — a script given no root does not run, the guard on the live store and marks gone; the user, 2026-10-12
- **opened** 2026-10-11T21:46:59Z
- **struck** 0, last 2026-10-11T21:45Z

## Decisions

1. **A script given no root does not run** *(the user, 2026-10-12)*: the root a script works in is a
   required argument of its `main()`, passed explicitly by its command line from the tree it sits
   in, so a test that forgets its tree fails at the call; the test base's guard comparing the live
   store and marks before and after each case goes, its one hazard removed at the source.
   → [the test base's test](../../.agents/scripts/gw/test/test_repository.py), *A script given no
   root*, holding every script's `main()` to a root with no default.

Evidence: [q-fv755c](evidence/q-fv755c.md)
