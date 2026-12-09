# q-453b5j Do the tests catch the regressions their names promise?

- **record of** what happened
- **part of** q-fjlob4
- **state** closed:decided
- **owner** [01-0011.0090 a-test-catches-what-its-name-promises](../tickets/done/01-0011.0090-a-test-catches-what-its-name-promises.md)
- **answer** [01-0011.0090 a-test-catches-what-its-name-promises](../tickets/done/01-0011.0090-a-test-catches-what-its-name-promises.md) — Практика, verified by a fresh judge, 2026-12-09
- **realizes** A18 "Guards on the checks", A23 "Tests that catch what they promise"
- **rung** development: a feature, self-improvement: a script
- **opened** 2026-10-03T11:36:20Z
- **struck** 3, last 2026-12-09T01:11Z

## Where it stands

Answered. The audit of 2026-09-27 found three things: tests that pass with the line they guard
deleted, script branches no test reaches, and a suite that had only ever run on Windows.
[01-0011.0090 a-test-catches-what-its-name-promises](../tickets/done/01-0011.0090-a-test-catches-what-its-name-promises.md)
closed all three on 2026-12-09, by
[its plan](../rfc/done/01-0011.0090-a-test-catches-what-its-name-promises.md):

- every weak test and every untested branch on its list has a test proven by its mutation in a
  copy, or is skipped with its reason;
- four tests that assumed their platform were mended, so the suite of 1513 tests runs green on
  Windows and on Linux, as root and as a plain user;
- a fresh judge passed it, retrying eight mutations.

Holding the suite there on every push is
[01-0011.0130 the-suite-runs-on-every-push](../tickets/01-0011.0130-the-suite-runs-on-every-push.md)'s,
split off on the person's word, 2026-12-09, answering
[q-y7bchl how-does-cores-test-suite-run-on-every-push-on-windows-and-on-linux-and-who-keeps-the-run](q-y7bchl-how-does-cores-test-suite-run-on-every-push-on-windows-and-on-linux-and-who-keeps-the-run.md);
a Windows that allows symlinks is first run there.

Settled beneath it:

- the test holding the hook to exiting clean,
  [q-35acwk](q-35acwk-which-test-holds-the-hook-to-exiting-clean-whatever-its-input.md)
  *(the user, 2026-11-25)*;
- the test base's guard on the live store,
  [q-fv755c](q-fv755c-how-does-the-test-bases-guard-on-the-live-question-store-tell-a-tests-own-write-from-a-session-working.md)
  *(the user, 2026-10-12)*.

Open beneath it: why two tests of the installer's real path once failed in a full run, each
passing alone,
[q-wfwma6](q-wfwma6-what-made-two-tests-of-the-installers-real-path-fail-once-in-a-full-run-each-passing-alone.md).

Evidence: [q-453b5j](evidence/q-453b5j.md)
