# q-d4gf2u Does every write of a question go through a server raised on demand?

- **record of** what it intends to become
- **part of** q-7ebz2f
- **state** open
- **owner** [01-0010.0250.0030 a-session-in-a-worktree-opens-a-question-through-the-coordinator](../tickets/01-0010.0250.0030-a-session-in-a-worktree-opens-a-question-through-the-coordinator.md)
- **rung** development: load-bearing, self-improvement: the method
- **lean** 2026-11-22, the agent's wording agreed to by the person, after q-7ebz2f decision 2: the questions live on a branch of their own and the scripts commit in the store's own checkout, never in the main one, so a detached head there does not stop them; before it the user, 2026-10-30: no commit for now on a detached head and the window says so
- **opened** 2026-10-30T00:06:59Z
- **struck** 0, last 2026-10-29T22:04Z

## Where it stands

Sessions in the main checkout and in worktrees write questions at the same time, and each must see
the same tree at every step. This question asks whether every write goes through one server, raised
by the first call that finds none.

Agreed, as the slice
[01-0010.0250.0030 a-session-in-a-worktree-opens-a-question-through-the-coordinator](../tickets/01-0010.0250.0030-a-session-in-a-worktree-opens-a-question-through-the-coordinator.md)
carries of
[q-7ebz2f](q-7ebz2f-how-do-sessions-on-separate-branches-share-one-question-store-and-one-registry-of-sessions.md)'s
shape, accepted by the user 2026-11-09, on one machine (decisions 5, 9, 11, 12):
- The first call that finds no server starts one as a process of its own — its address, lock and
  log in the clone's common Git directory, one however many calls race — which stops when nobody
  has called for a while. It runs the main checkout's scripts and restarts when they change.
- Every write of a question goes through it: the entries it touches are checked, a bad one refused
  plainly, and the write committed by plumbing before the answer; the push follows. The window is
  drawn through it, and it makes a worktree's `docs/q/` link where none is.
- Where no process can be kept, `questions.py` runs the server's code in the session's own.
- The scripts commit in the store's own checkout, never in the main one, so a detached head there
  stops nothing (the agent's wording, agreed by the person 2026-11-22, in place of the user's
  2026-10-30 refusal to commit on a detached head).

Out of it: other machines and the temporary server,
[q-56s4ar](q-56s4ar-how-does-a-machine-meet-the-trees-one-server.md); bodies, .0070; the rows,
.0090.

Open: nothing of its own; the ticket's criteria are the answer, checked when it closes. The
architecture's *it locks nothing*, a straw dog on this question, is rewritten then.

Next: waits on
[01-0010.0250.0110 the-questions-live-on-a-branch-of-their-own](../tickets/01-0010.0250.0110-the-questions-live-on-a-branch-of-their-own.md);
the ticket's RFC predates the re-cut and is amended at its next `/plan`. Nothing waits on the
person before then.
