# q-r32l6o How do sessions that share one tree keep to one test run at a time, a commit of the code under test waiting on the run?

- **record of** what it intends to become
- **part of** q-qlox7i
- **state** open
- **rung** development: load-bearing, self-improvement: the method
- **lean** 2026-11-29: a recipient's lock, sent up as its person asked; nothing decided - it meets q-zx7kjv and the closed answer that the harness locks nothing
- **opened** 2026-11-28T22:03:06Z
- **struck** 0, last 2026-11-28T22:03Z

Sent up by the orchestrator of game-delta, 2026-11-29, as a lock that tree built for itself and
its person asks core to take. The person's words stand here as that session gave them, not read
at their source: «если локальное, надо ядру сказать чтобы добавило».

**What it does there.** The tree's test runner writes a lock in the clone's common git folder,
one per host session and one for a whole suite; a lock names its process, its session, the head
it runs at and when it began, and one whose process is gone is stale. It is taken by a write that
refuses an existing file, so two runs started at once cannot both take it. A session's second
run is refused. While a suite's lock is live, the tree's pre-commit refuses an agent's commit on
its main branch that stages the code under test: commits wait for the suite's report. A suite
run from an archived copy names the clone and the commit it stands for.

**How it stands there.** In the tree's own gates, its runner and a test file of twelve cases; not
committed, waiting on a live suite run. On its first day it held its builder's own commit while
another session's suite ran.

**What the sender left open.** A runner killed outright leaves what it started orphaned and its
lock stale, so the lock fails open. The runner and the paths a suite holds are the project's
own: a version in core would have the project name both.

**What bears on it here.**

- That tree's person decided the same day that every standing session works in the one shared
  tree, with no worktree of its own; the lock and the rule that a commit holds one session's
  work carry more weight for it.
- [q-zx7kjv](q-zx7kjv-in-a-tree-several-sessions-share-how-is-every-change-an-agent-makes-to-a-shared-file-committed-in-the.md),
  open beside this one: a change to a shared file committed in the turn that made it. A commit
  that waits on a suite and a commit in the same turn pull against each other.
- [q-cdw6yk](q-cdw6yk-when-does-a-session-write-to-another-session-and-to-which.md), open: a
  hold while a suite runs is named there among what sessions told each other by message and
  which belongs in shared state.
- [q-3fds32](q-3fds32-how-do-sessions-running-at-once-in-one-tree-keep-from-overwriting-each-others-writes.md),
  closed: the harness locks nothing, locks being the host's and each session in a worktree of
  its own. A tree whose sessions share one folder stands outside that answer's premise.
- This tree's own suite runs about forty minutes and its sessions share one folder too.

Nothing is decided and nothing built in core. Handed to the session that keeps the shared state.
