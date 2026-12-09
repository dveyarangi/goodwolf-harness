# q-453b5j Do the tests catch the regressions their names promise?

- **record of** what it intends to become
- **part of** q-fjlob4
- **state** open
- **owner** [01-0011.0090 a-test-catches-what-its-name-promises](../tickets/01-0011.0090-a-test-catches-what-its-name-promises.md)
- **realizes** A18 "Guards on the checks", A23 "Tests that catch what they promise"
- **rung** development: a feature, self-improvement: a script
- **asks** the person, 2026-12-09
- **opened** 2026-10-03T11:36:20Z
- **struck** 3, last 2026-12-09T01:11Z

## Where it stands

The audit of 2026-09-27 found three things: tests that pass with the line they guard deleted,
script branches no test reaches, and a suite that had only ever run on Windows.
[01-0011.0090 a-test-catches-what-its-name-promises](../tickets/01-0011.0090-a-test-catches-what-its-name-promises.md)
answers it, and is in progress. Its plan is
[the RFC](../rfc/01-0011.0090-a-test-catches-what-its-name-promises.md).

Written, and waiting uncommitted (2026-12-09):

- 252 lines added and 41 removed, across seven test files.
- Every weak test and every untested branch on the ticket's list is covered, or skipped with its
  reason in the RFC.
- Each test was proven by mutation in a copy of the scripts, and three judge passes confirmed it.
- The tests were written before the ruling that this question's plan is shown to the person
  first, so nothing of them is committed.

The suite on Linux in a container ran 1502 tests. Every test written here passed. Four tests
already in the suite fail. The code shows each cause, and each is a test assuming its platform:

- two fail only as root, on read-only files;
- one is a link test whose patch does not reach a child process;
- one is a personal test that reads a Windows home as a Linux path.

The plan mends all four in the tests.

Waiting on the person (2026-12-09), the plan's decision 4: where the suite's CI run lives, and
who keeps it. The judge passes kept finding the CI half of criterion 3 incomplete, and the passes
stopped on that. The run is a file of the project's pipeline, shaped by two open load-bearing
questions:

- [q-t3p7na](q-t3p7na-is-a-projects-environment-its-toolchain-its-checks-its-pipeline-a-mechanism-of-the-method-and-what-does.md)
  asks what owns a project's toolchain, its checks and its pipeline.
- [q-z6agzf](q-z6agzf-where-does-a-projects-verification-set-live-and-what-shape-does-it-take.md)
  asks where the verification set lives.

The options:

- **Recommended: split the CI half into a ticket of its own**, under q-t3p7na. This ticket would
  then close on the strengthened and new tests and on the Linux runs.
- **Build this tree's own workflow now**, carrying a straw dog on q-t3p7na for its copy of L3.
- **Add a job to core's workflow**, which another zone keeps and which every recipient runs.

On the person's word on the plan: the tests are committed, the four Linux failures are mended in
the tests, the suite is run again on Linux, and `/verify` closes what the decision leaves here.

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
