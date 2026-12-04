# q-lp4oec Does an answer link into a branch not yet merged name the branch?

- **record of** what it intends to become
- **part of** q-7ebz2f
- **state** open
- **owner** [01-0010.0250.0040 a-question-closes-against-work-not-yet-on-main](../tickets/01-0010.0250.0040-a-question-closes-against-work-not-yet-on-main.md)
- **rung** development: load-bearing, self-improvement: the method
- **opened** 2026-10-30T00:07:00Z
- **struck** 0, last 2026-10-29T22:04Z

## Where it stands

A question can close against a doc that only a session's branch holds, its answer link leading
nowhere on `main` until that branch merges, and nowhere for good if the branch is dropped. This
question asks whether such a link names the branch.

Agreed, as the slice
[01-0010.0250.0040 a-question-closes-against-work-not-yet-on-main](../tickets/01-0010.0250.0040-a-question-closes-against-work-not-yet-on-main.md)
carries of
[q-7ebz2f](q-7ebz2f-how-do-sessions-on-separate-branches-share-one-question-store-and-one-registry-of-sessions.md)'s
shape, accepted by the user 2026-11-09 (decision 13):
- The server records the branch a close came from. Its check, run before each commit and on
  request, finds the linked doc on that branch, names the branch while it stands, says nothing once
  it is merged, and gives a diagnostic once the branch is gone with the doc never on `main`.
- A ticket minted on a branch and assigned as a question's owner passes the ticket check.

Out of it: when a branch counts as abandoned, and who tells the person,
[q-5keo3z](q-5keo3z-when-is-a-branch-abandoned-and-who-notices-it-and-puts-it-to-the-person.md).

Open: nothing of its own; the ticket's criteria are the answer, checked when it closes.

Next: waits on the server's check,
[01-0010.0250.0030 a-session-in-a-worktree-opens-a-question-through-the-coordinator](../tickets/01-0010.0250.0030-a-session-in-a-worktree-opens-a-question-through-the-coordinator.md);
nothing waits on the person before then.
