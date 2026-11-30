# q-qlox7i How do sessions working in one shared tree keep from breaking what another has in progress?

- **record of** what it intends to become
- **part of** q-zxnc6y
- **state** open
- **rung** development: load-bearing, self-improvement: the method
- **lean** 2026-11-29: four parts, one align - the other three stand on q-hl5hs3, the gate on whose lines a commit holds; q-zx7kjv and q-r32l6o pull against each other, a commit in the turn against a commit waiting on a suite
- **opened** 2026-11-28T22:06:07Z
- **struck** 0, last 2026-11-28T22:06Z

## Where it stands

Sessions working in one shared tree break what another has in progress: a commit takes another
session's lines, a test runs on code another is changing, a landing moves lines that are not its
own. Core holds S5 and `pre_commit.sh` alone — a commit's paths, never whose lines are whose — and
its answer that the harness locks nothing
([q-3fds32](q-3fds32-how-do-sessions-running-at-once-in-one-tree-keep-from-overwriting-each-others-writes.md))
stood on a worktree per session. The question is how sessions sharing one tree keep from it.

Agreed: all four parts below are core's work, the landing by merge included though this tree lands
nothing by merge *(the person, 2026-11-29)* (evidence: *The four parts as recorded, and the
person's word on them — 2026-11-29*). One tree shared by every standing session is game-delta's
person's decision for that tree, 2026-11-29.

The four, nothing decided in any:

- [q-zx7kjv](q-zx7kjv-in-a-tree-several-sessions-share-how-is-every-change-an-agent-makes-to-a-shared-file-committed-in-the.md):
  every change an agent makes to a shared file committed in its turn, the dials left as they stand;
  this tree's person's task.
- [q-r32l6o](q-r32l6o-how-do-sessions-that-share-one-tree-keep-to-one-test-run-at-a-time-a-commit-of-the-code-under-test.md):
  one test run at a time, a commit of the code under test waiting on the run; from game-delta. It
  pulls against the first.
- [q-v4b76u](q-v4b76u-does-a-landing-by-fast-forward-carry-other-sessions-uncommitted-lines-over-in-one-step-refused-only.md):
  a landing by fast-forward that sets other sessions' uncommitted lines aside and puts them back in
  one step, moving lines S5 and M2 leave to their writer; from game-delta.
- [q-hl5hs3](q-hl5hs3-how-does-a-commit-in-a-tree-several-sessions-share-hold-only-the-lines-its-own-session-wrote.md):
  a commit refused where it adds or removes a line none of its session's calls did; from
  game-delta. The other three speak of another session's lines, and only this gate knows which
  they are.

Proposed: one align over the four, q-hl5hs3 the ground the others stand on (the lean, 2026-11-29).
The architecture's and the product document's sayings that the host keeps sessions' writes apart
are straw dogs its answers rewrite.

Open: all four parts.

Next: the align with the person, starting at q-hl5hs3; every decision in it waits on the person.

Evidence: [q-qlox7i](evidence/q-qlox7i.md)
