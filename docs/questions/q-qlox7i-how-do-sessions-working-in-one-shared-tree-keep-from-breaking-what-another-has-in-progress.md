# q-qlox7i How do sessions working in one shared tree keep from breaking what another has in progress?

- **record of** what it intends to become
- **part of** q-zxnc6y
- **state** open
- **rung** development: load-bearing, self-improvement: the method
- **lean** 2026-11-29: the parent q-zx7kjv and q-r32l6o jointly serve, one align; they pull against each other, a commit in the turn against a commit waiting on a suite
- **opened** 2026-11-28T22:06:07Z
- **struck** 0, last 2026-11-28T22:06Z

## Where it stands

Two tasks sent up on 2026-11-28 and 2026-11-29, one align with the person:
[q-zx7kjv](q-zx7kjv-in-a-tree-several-sessions-share-how-is-every-change-an-agent-makes-to-a-shared-file-committed-in-the.md), this tree's person: every change an agent makes to a shared file is
committed in the turn that made it, the dials left as they stand; and [q-r32l6o](q-r32l6o-how-do-sessions-that-share-one-tree-keep-to-one-test-run-at-a-time-a-commit-of-the-code-under-test.md),
game-delta's person: one test run at a time in a tree, and a commit of the code under test waits on the
run. They pull against each other: a commit in the same turn, a commit that waits on a suite. Both stand
on one tree shared by every standing session, which game-delta's person decided for that tree on
2026-11-29; [q-3fds32](q-3fds32-how-do-sessions-running-at-once-in-one-tree-keep-from-overwriting-each-others-writes.md), closed on "the harness locks nothing", stood on a worktree per
session. A third, sent up from game-delta on 2026-11-29: [q-v4b76u](q-v4b76u-does-a-landing-by-fast-forward-carry-other-sessions-uncommitted-lines-over-in-one-step-refused-only.md), a branch landed on the shared
tree by fast-forward, other sessions' uncommitted lines set aside and put back in one step; the step moves
lines S5 and M2 leave to their writer. All three are core's work: the person, 2026-11-29, of the third read as
no concern of this tree's, "бро, серьезно? оно же пользуется нами" and "и это механизм появившийся из наших
попыток сделать мультиагентную работу". A fourth, sent up from game-delta on 2026-11-29: [q-hl5hs3](q-hl5hs3-how-does-a-commit-in-a-tree-several-sessions-share-hold-only-the-lines-its-own-session-wrote.md),
a commit refused where it adds or removes a line none of its session's calls did; the three above each speak
of another session's lines, and this gate is the only thing that knows which those are. Core holds S5 and
`pre_commit.sh` alone: a commit's paths, never whose lines are whose. Nothing decided.
