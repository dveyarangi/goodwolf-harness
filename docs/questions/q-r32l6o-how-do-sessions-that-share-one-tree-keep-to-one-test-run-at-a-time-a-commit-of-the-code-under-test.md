# q-r32l6o How do sessions that share one tree keep to one test run at a time, a commit of the code under test waiting on the run?

- **record of** what it intends to become
- **part of** q-qlox7i
- **state** open
- **rung** development: load-bearing, self-improvement: the method
- **lean** 2026-11-29: a recipient's lock, sent up as its person asked; nothing decided - it meets q-zx7kjv and the closed answer that the harness locks nothing
- **opened** 2026-11-28T22:03:06Z
- **struck** 0, last 2026-11-28T22:03Z

## Where it stands

Sessions that share one working folder run tests over each other and commit code under test while a
suite runs. A recipient tree, game-delta, built a lock for it, and its person asks core to take it:
«если локальное, надо ядру сказать чтобы добавило», as that tree's orchestrator relayed it on
2026-11-29, not read at its source.

**What it is there** (evidence: *As it stood before the form*): the tree's test runner writes a
lock in the clone's common Git folder, one per host session and one for a whole suite, naming its
process, session, head and start, taken by a write that refuses an existing file; a lock whose
process is gone is stale. A session's second run is refused, and while a suite's lock is live the
pre-commit refuses an agent's commit on the main branch that stages the code under test. It is not
committed there, waiting on a live suite run.

**Agreed**: nothing in core.

**What bears on it.** [q-3fds32](q-3fds32-how-do-sessions-running-at-once-in-one-tree-keep-from-overwriting-each-others-writes.md),
closed, has the harness lock nothing, each session in a worktree of its own; a tree whose sessions
share one folder, as game-delta's and this one's do, stands outside that premise.
[q-zx7kjv](q-zx7kjv-in-a-tree-several-sessions-share-how-is-every-change-an-agent-makes-to-a-shared-file-committed-in-the.md)
pulls against it: a commit in the turn that made a change, against a commit that waits on a suite.
Whether a hold during a run goes by message or by shared state is
[q-cdw6yk](q-cdw6yk-when-does-a-session-write-to-another-session-and-to-which.md)'s.

**Open**: the lock fails open when its runner is killed outright; the runner and a suite's paths are
the project's own, so a version in core would have the project name both; and how it meets a commit
in the same turn.

Next: one align with the person over the four parts of
[q-qlox7i](q-qlox7i-how-do-sessions-working-in-one-shared-tree-keep-from-breaking-what-another-has-in-progress.md),
this among them; it waits on the person.

Evidence: [q-r32l6o](evidence/q-r32l6o.md)
