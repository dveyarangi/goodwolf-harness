# q-hl5hs3 How does a commit in a tree several sessions share hold only the lines its own session wrote?

- **record of** what it intends to become
- **part of** q-qlox7i
- **state** open
- **rung** development: load-bearing, self-improvement: the method
- **lean** 2026-11-29: a recipient's whole gate on a commit, sent up as its person asked, core's own feedback; nothing decided - core knows a commit's paths and not whose lines are whose
- **asks** the person, 2026-12-21
- **opened** 2026-11-28T23:02:19Z
- **struck** 1, last 2026-12-22T04:19Z

## Where it stands

In a tree several sessions share, a commit should hold only the lines its own session wrote. Core
knows a commit's paths — S5 and `pre_commit.sh`, which refuses a commit naming none — and never
whose lines are whose; `pre_commit.sh` sees no path, so a directory or a glob named passes too.

It has failed four times (the register's *A commit took another session's uncommitted lines in a
file both had written — 2026-12-06*): twice a file both sessions had written, committed whole by
`git commit -- <file>`, once here and once in fimonitor; and on 2026-12-20 in fimonitor a whole
folder of entries staged in place of one file, taking four lines from four entries the session
never edited (evidence: *Struck a second time — 2026-12-20*); and on 2026-12-30 in another recipient
a folder named in the commit itself, `git commit -- <folder>/`, taking seven files of other
sessions and leaving out the session's own new file (evidence: *A directory named in a commit took
seven files — 2026-12-30*). Struck more than once, the entry takes a mechanical amendment by the
register's rule, so a rewording of S5 answers it no longer.

The forms, by what each holds:
- **A line no call of the session wrote is refused at its commit** — game-delta's gate, held as
  core's feedback *(the person, 2026-11-29, at [q-qlox7i](q-qlox7i-how-do-sessions-working-in-one-shared-tree-keep-from-breaking-what-another-has-in-progress.md))*: lines each edit added and removed kept per
  session and path, checked before an agent's commit. It holds all three cases. Its cost: a hook
  after every edit, which core wires nowhere today, and the five holes its builder names —
  declarations take whole paths, credit keyed by a line's text, lines a shell wrote unrecorded,
  binary files and modes unseen, a suite that hung (evidence: *As it stood before the form —
  2026-11-28*).
- **A file already changed at the session's first edit is refused a whole commit** — fimonitor's
  first proposal. It holds the two cases of a shared file, not the folder: those four files were
  never edited.
- **A directory or a glob among a commit's or a staging's paths is refused**, by the host's call
  before a tool, which core already wires for secrets (`before_tool.py`). It holds the folder
  alone, at the cost of reading each shell command for `git add` and `git commit`, and of refusing
  much of what agents do now: 490 of 919 commits that named paths here in a month named one by a
  glob, a variable or a list, most a glob anchored on one record's id (evidence: *The look at the
  hook's trial — 2026-12-23*). Not yet weighed with the person; the agent's reading, 2026-12-21.
  Narrowed to a path that is a directory on the disk, `.` included, it would leave the globs,
  variables and lists alone and still hold both folders — a recipient keeper's reading, 2026-12-30,
  not measured: how many of the 919 named a directory is not counted.

Six commits in that month named paths read from what the index or the work tree held — `git diff
--cached --name-only` and its kin; a refused commit made again was one — and so took another
session's staged files past the hook; no form above but the line gate holds that case.

S5 could not be obeyed for a file git does not know yet — `git commit -- <new>` fails on its
pathspec; it now adds a new file in the commit's own command, and was written shorter (decision 1).
That stands apart from the forms above and holds whichever is built.

Open: whether core builds the line gate, or the two narrower checks together, which hold the three
cases seen and not a file named whole that another wrote in after this session's first edit. The
three questions beside it under [q-qlox7i](q-qlox7i-how-do-sessions-working-in-one-shared-tree-keep-from-breaking-what-another-has-in-progress.md) each lean on knowing whose lines are whose.

Next: [q-qlox7i](q-qlox7i-how-do-sessions-working-in-one-shared-tree-keep-from-breaking-what-another-has-in-progress.md)'s one align with the person on its four parts, this question's forms among them; it
waits on the person.

## Decisions

1. S5 names each path, a new file added in the same command, `git add -- <new> &&`, and drops
   "stage nothing ahead of the commit" with the reasons a capable model needs no telling — the
   person, 2026-12-23, «давай сжатый». Not: the exception alone added to the rule as it stood,
   two lines longer.
   → [the session mechanism's rules file, S5](../../.agents/mechanisms/session/session.rules.md)

Evidence: [q-hl5hs3](evidence/q-hl5hs3.md)
