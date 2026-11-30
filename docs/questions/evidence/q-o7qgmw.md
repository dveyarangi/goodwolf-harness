# Evidence of q-o7qgmw

- **record of** what happened

## As it stood before the form — 2026-10-11

Measured 2026-10-11, 704 tests (618 the day before): the five checks take about 6 s together, the
tests about 200 s run serially in one process. Sixteen tests that drive real git and Python
processes, nearly all in `test_harness`, take 48 s; the rest average about 0.25 s, mostly a
fresh tree per test. The live-store guard costs about 10 s of it. Over five minutes came from load
beside it: three to four sessions running at once, the CPU at 100 %, a bare `git --version` taking
450 ms; and the guard failing when another session writes the store mid-run, which forces a second
run.

**Decided: the tests run by what changed** *(the user, 2026-10-11)* — the checks always, the tests
too when the work changed a file that is not markdown, the question store's own writes aside: the
tests read no markdown of the tree, only code and the hosts' hook files. Landed in L3 of the local
rules file. Still open: running the test modules side by side, the longest about 100 s, and a guard
that catches the test's own write and not a neighbour's.
