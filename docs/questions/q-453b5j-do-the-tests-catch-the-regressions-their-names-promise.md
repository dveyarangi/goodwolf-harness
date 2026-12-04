# q-453b5j Do the tests catch the regressions their names promise?

- **record of** what it intends to become
- **part of** q-fjlob4
- **state** open
- **owner** [01-0011.0090 a-test-catches-what-its-name-promises](../tickets/01-0011.0090-a-test-catches-what-its-name-promises.md)
- **realizes** A18 "Guards on the checks", A23 "Tests that catch what they promise"
- **rung** development: a feature, self-improvement: a script
- **opened** 2026-10-03T11:36:20Z
- **struck** 2, last 2026-10-11T22:13Z

## Where it stands

The audit of 2026-09-27 found tests that pass with the line they guard deleted, script branches
no test reaches, and a suite that had only ever run on Windows.
[01-0011.0090 a-test-catches-what-its-name-promises](../tickets/01-0011.0090-a-test-catches-what-its-name-promises.md),
Ready, minted on the user's approval of 2026-09-27, answers it: each weak test it lists —
in `test_inject_rules`, `test_tickets`, `test_straw_dogs`, `move_doc`'s and `test_harness` — is
strengthened until deleting its line fails it; each untested branch it lists in `harness.py`,
`inject_rules.py`, `mechanisms.py`, `tickets.py` and `straw_dogs.py` gets one test; the suite
passes on Linux as a plain user and as root, held there by a CI run on every push, on Windows and
Linux. The pruning it waited on,
[01-0011.0080 a-test-pays-only-for-what-it-proves](../tickets/done/01-0011.0080-a-test-pays-only-for-what-it-proves.md),
is done.

Settled beneath it: the test holding the hook to exiting clean,
[q-35acwk](q-35acwk-which-test-holds-the-hook-to-exiting-clean-whatever-its-input.md) *(the
user, 2026-11-25)*, and the test base's guard on the live store,
[q-fv755c](q-fv755c-how-does-the-test-bases-guard-on-the-live-question-store-tell-a-tests-own-write-from-a-session-working.md)
*(the user, 2026-10-12)*.

Not built: the strengthened tests, the new ones and the CI run — the tree holds no workflow; the
two Linux fixes of 2026-09-27 have never run on Linux.

Open beneath it: why two tests of the installer's real path failed once in a full run, each passing
alone,
[q-wfwma6](q-wfwma6-what-made-two-tests-of-the-installers-real-path-fail-once-in-a-full-run-each-passing-alone.md).

Next: the ticket taken into work and planned; its rung, a feature, is at the dial, so the plan is
shown to the person before it is built, and nothing waits on the person until then.
