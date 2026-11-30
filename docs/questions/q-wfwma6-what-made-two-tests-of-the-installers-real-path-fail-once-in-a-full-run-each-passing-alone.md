# q-wfwma6 What made two tests of the installer's real path fail once in a full run, each passing alone?

- **record of** what it intends to become
- **part of** q-453b5j
- **state** open
- **rung** development: a feature, self-improvement: a script
- **opened** 2026-11-30T07:50:36Z
- **struck** 0, last 2026-11-30T07:50Z

## Where it stands

A full run of the suite on 2026-11-30, at a0aebf0f, ended with one failure and one error out of
1332, both in tests that start real processes:

- `TheRealPath.test_an_install_arrives_a_check_names_an_edit_and_an_update_replaces_it` — the
  install's status 1, its report's gates empty;
- `TheSourceARecipientHolds.test_a_recipients_own_script_checks_with_no_from_and_refuses_once_its_skill_lost_the_line`
  — the recipient's own check printed nothing that reads as JSON.

Each passed when run alone, twice, by two readers. The next full run, with mended code of
another unit in the tree, passed: 1353 tests.

What is known: the failing run's own commit changed markdown alone; another session's commit
landed in the tree during it, and its uncommitted script changes stood there; a judge's test runs
went on beside it. What that does not show: five commits landed during the passing run too, so a
commit landing mid-run is not shown to be the cause. Two crash dumps of the shell's own tools,
`grep.exe.stackdump` and `sh.exe.stackdump`, lie untracked at the root, older than the run.

Open: whether the two tests read the origin's working tree or its head while they run, and
whether a process the suite starts can fail under load without the test saying why. Nothing is
decided and nothing waits on the person; the next step is to read what the two tests take from
the origin while it changes under them.

## Decisions
