# q-crvu5f What carries the shared place every session reads at each step?

- **record of** what it intends to become
- **part of** q-2gw24v
- **state** open
- **rung** development: load-bearing, self-improvement: the method
- **lean** the person, 2026-11-22, q-4jh6qr item 1: decisions 1 to 3 withdrawn, superseded by q-7ebz2f's 1, 10 and 17; closes superseded once those land in the architecture with 01-0010.0250.0110's stage 0
- **opened** 2026-10-25T20:49:23Z
- **struck** 0, last 2026-10-25T20:49Z

## Decisions

1. **Two machines per project, a local mode first** *(the user, 2026-10-25)*: sessions of one
   project will run on two machines; the place starts in a local mode and grows into the
   networked one. *Withdrawn 2026-11-22, superseded by
   [q-7ebz2f](q-7ebz2f-how-do-sessions-on-separate-branches-share-one-question-store-and-one-registry-of-sessions.md#decisions)'s
   decisions 1, 10 and 17.*
2. **Not a folder outside the tree, not SQLite, not a server** *(the user, 2026-10-25)*: neither
   of the first two fits; a server is too heavy. *Withdrawn 2026-11-22, superseded by
   [q-7ebz2f](q-7ebz2f-how-do-sessions-on-separate-branches-share-one-question-store-and-one-registry-of-sessions.md#decisions)'s
   decisions 1, 10 and 17.*
3. **A git ref carries it, to begin with** *(the user, 2026-10-25)*: the place is a namespace of
   refs outside `refs/heads/` — in the local mode read and written through the clone's Git
   directory, which its worktrees share; between clones and machines carried by a push and a
   fetch of that namespace. Taken to start with; the networked mode is thought over further later.
   *Withdrawn 2026-11-22, superseded by
   [q-7ebz2f](q-7ebz2f-how-do-sessions-on-separate-branches-share-one-question-store-and-one-registry-of-sessions.md#decisions)'s
   decisions 1, 10 and 17.*
4. **In the branch-per-session mode the coordinator's server carries the place** *(the user,
   2026-10-26, through q-7ebz2f decision 4; for every session since its decision 17;
   superseded by its decision 30, the rows in `gw.sqlite` by q-pl3fwk)*: positions,
   messages and the questions'
   changes go through it; decision 2's *a server is too heavy* is withdrawn for that mode, and the
   git ref of decision 3 is not needed there. The first mode kept the rows' folder in the shared
   checkout, until q-7ebz2f decision 17 left one way for every session, itself
   superseded by that entry's decision 30.

— 2026-11-09: decisions 4, 17 and 30 of q-7ebz2f, cited above, are no longer in its
list, derived anew that day; its decisions 1 and 10 now stand
([q-7ebz2f](q-7ebz2f-how-do-sessions-on-separate-branches-share-one-question-store-and-one-registry-of-sessions.md#decisions)):
a tree has one holder of the truth, a server; one mode; the rows live in the server's `gw.sqlite`.

Evidence: [q-crvu5f](evidence/q-crvu5f.md)
