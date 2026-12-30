# q-wdgdg7 How long does the hook hold each message, and what of that can go?

- **record of** what it intends to become
- **part of** q-pkpo3l
- **state** open
- **role** Хранитель
- **rung** development: a product slice
- **opened** 2026-12-30T10:37:03Z
- **struck** 0, last 2026-12-30T10:37Z

## Where it stands

Opened 2026-12-30 from an outside audit, its claims read against the code by the role Философ.
Nothing is decided and nothing built.

Read of `hook.sh`'s prompt branch, the hook not run for the count: `interpreter` runs both of its
`git rev-parse` before its loop reads the first, though `recorded` reads the same with no process;
`entry_notice.py --hook` and `questions.py --hook` are two Python starts; the payload's temporary
file has no `trap`. Counted: 12 processes on a plain message. Measured on one machine with nine
sessions running: a Python start 1.3–1.7 s, a `git rev-parse` 0.5–0.9 s.

Next: the hook timed as it runs, then what of it can go. What is built of it is the person's to
decide.
