# q-o7qgmw How long may the verification set take, and what keeps it within that?

- **record of** what it intends to become
- **part of** q-z6agzf
- **state** open
- **rung** development: a feature, self-improvement: a rule
- **lean** the tests by what changed, landed in L3 2026-10-11: checks always, tests when a non-markdown file changed; open: test modules side by side, a guard blind to neighbours
- **opened** 2026-10-11T00:17:35Z
- **struck** 0, last 2026-10-11T00:17Z

## Where it stands

The verification set runs before work lands, and its tests take long enough to cost a session:
measured with 704 tests, the checks took about 6 s and the tests about 200 s serially, sixteen
tests driving real git and Python processes taking 48 s of it; over five minutes came from load
beside it — several sessions at once — and from the live-store guard failing when another session
wrote the store mid-run (evidence: *As it stood before the form — 2026-10-11*).

Agreed: the tests run by what changed — the checks always, the tests too when the work changed a
file that is not markdown, the question store's own writes aside (the user, 2026-10-11), landed in
L3 of the local rules.

Open: running the test modules side by side, the longest about 100 s; a guard that catches a test's
own write to the store and not a neighbour session's; and how long the set may take at all — no
bound is set. The measure is older than the set, which holds nine checks where it held five.

Next: the two open points taken up when the set's time next costs a session, measured afresh
first; nothing waits on the person.

Evidence: [q-o7qgmw](evidence/q-o7qgmw.md)
