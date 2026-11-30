# q-v4b76u Does a landing by fast-forward carry other sessions' uncommitted lines over in one step, refused only where a line of theirs is one it changes?

- **record of** what it intends to become
- **part of** q-qlox7i
- **state** open
- **rung** development: load-bearing, self-improvement: the method
- **lean** 2026-11-29: a recipient's clause, sent up as its person asked; nothing decided - no branch is landed by merge in this tree yet
- **opened** 2026-11-28T22:18:12Z
- **struck** 0, last 2026-11-28T22:18Z

## Where it stands

Git refuses a fast-forward over any file that holds an uncommitted change, so in a tree several
sessions share, one session's single uncommitted line in a file a branch touches stops the landing,
and each stop costs a round of messages between sessions.

Agreed: nothing of the shape. Only that it is core's work, though this tree lands nothing by merge
*(the user, 2026-11-29: «бро, серьезно? оно же пользуется нами»)*.

Proposed, by game-delta's orchestrator, 2026-11-29 — a clause that tree landed for itself and its
person asked to pass to core: a branch lands by `git merge --ff-only --autostash`, the other
sessions' uncommitted lines set aside and put back in the one command; before it, the overlap is
checked by lines, not files, and the landing refused only where a line of theirs is one it changes.
The sender's cautions: what a shared index held staged comes back unstaged, and a putting-back that
fails leaves those lines in the stash, out of the tree (evidence: *As it stood before the form —
2026-11-30*).

Open: whether core takes it at all — the step moves another session's uncommitted lines, which the
session mechanism's rule of a commit and the maintain mechanism's rule of drift leave to their
writer; and how it stands beside its siblings under
[q-qlox7i](q-qlox7i-how-do-sessions-working-in-one-shared-tree-keep-from-breaking-what-another-has-in-progress.md),
chiefly the gate of
[q-hl5hs3](q-hl5hs3-how-does-a-commit-in-a-tree-several-sessions-share-hold-only-the-lines-its-own-session-wrote.md),
the only thing that would know whose lines are whose.

Next: the one align of q-qlox7i's four parts with the person, which this question waits on; nothing
is put to the person here before it.

Evidence: [q-v4b76u](evidence/q-v4b76u.md)
