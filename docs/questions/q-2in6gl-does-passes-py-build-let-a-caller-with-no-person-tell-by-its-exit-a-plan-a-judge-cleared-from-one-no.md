# q-2in6gl Does passes.py --build let a caller with no person tell, by its exit, a plan a judge cleared from one no judge read?

- **record of** what it intends to become
- **part of** q-kjd6ej
- **state** open
- **rung** self-improvement: the method
- **asks** the person, 2026-12-22
- **opened** 2026-12-22T15:06:50Z
- **struck** 0, last 2026-12-22T15:06Z

## Where it stands

DriftSense's person decided, 2026-12-22, that a program with no person may act on a plan as the
account of how its code should behave once the plan is ready and cleared by judges; relayed by the
keeper the same day. `passes.py <rfc> --build` exits 0 both for a plan whose last clear pass covers
it as it stands and for one no judge read: since no record shows whether the work called for a
judge, the second is built on the builder's word, and only the printed sentence differs. A caller
with no person can tell them apart only by reading those words or the section.

Proposed: `--build --judged`, which refuses, exit 1, a plan no judge read, and is otherwise
`--build`; the plain call, which `/implement` uses, is unchanged. About five lines, a test, and a
sentence each in the docstring and in the delivery mechanism's doc. Not doing it leaves such a
caller to read the section's last line itself.

Next: the person's word.
