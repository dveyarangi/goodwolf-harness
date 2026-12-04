# q-4seese Do the questions live on a branch of their own, seen at docs/q?

- **record of** what it intends to become
- **part of** q-7ebz2f
- **state** open
- **owner** [01-0010.0250.0110 the-questions-live-on-a-branch-of-their-own](../tickets/01-0010.0250.0110-the-questions-live-on-a-branch-of-their-own.md)
- **rung** development: load-bearing, self-improvement: the method
- **opened** 2026-11-09T07:51:30Z
- **struck** 1, last 2026-11-16T21:09Z

## Where it stands

Sessions in worktrees and on branches of their own must all see one tree of questions; while the
questions are files on `main` beside the code, every branch carries a copy that drifts. This
question asks whether they live on a branch of their own, read in every worktree at `docs/q/`.

Agreed, as the slice
[01-0010.0250.0110 the-questions-live-on-a-branch-of-their-own](../tickets/01-0010.0250.0110-the-questions-live-on-a-branch-of-their-own.md)
carries of
[q-7ebz2f](q-7ebz2f-how-do-sessions-on-separate-branches-share-one-question-store-and-one-registry-of-sessions.md)'s
shape, accepted by the user 2026-11-09:
- The questions are files on a branch of the project's own repository sharing no history with
  `main`, checked out once in the clone's common Git directory, committed by Git's plumbing with
  the session's tag and the machine's hash; no code branch and no pull request carries one
  (decision 2).
- `docs/q/` in every worktree is a symbolic link to that checkout, or a junction where Windows
  refuses one *(the user, 2026-11-17)*, at a path no commit has held, which no script walks into;
  its files stay writable until
  [.0070](../tickets/01-0010.0250.0070-a-body-is-edited-on-its-fingerprint.md), a hand change
  committed by the next write as by an unknown hand *(the user, 2026-11-18)* (decision 3).
- Each write is checked before its commit and the branch pushed after it; CI reads the fetched
  store branch; a record's move repairs the links it breaks through the store's writer; until the
  server runs, the scripts write and one session holds the server's role *(the user, 2026-11-16)*
  (decisions 13, 17, 18, 19).
- The sessions' rows are read and written in the main working tree from every worktree *(the
  user, 2026-11-20, [q-k5r3qw](q-k5r3qw-where-does-a-session-whose-hook-and-shell-stand-in-two-trees-of-one-clone-find-its-row-and-the-store.md))*.

Open: nothing of its own; the ticket's criteria are the answer, checked when it closes, the
migration of the person's other trees among them.

Next: the ticket's implementation on its plan, validated again 2026-11-24, after
[01-0090.0020 the-cut-is-read-against-the-work](../tickets/01-0090.0020-the-cut-is-read-against-the-work.md) by the person's order;
nothing waits on the person.
