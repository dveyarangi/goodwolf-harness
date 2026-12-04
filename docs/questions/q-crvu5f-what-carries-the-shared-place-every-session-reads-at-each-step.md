# q-crvu5f What carries the shared place every session reads at each step?

- **record of** what it intends to become
- **part of** q-2gw24v
- **state** open
- **rung** development: load-bearing, self-improvement: the method
- **lean** the person, 2026-11-22, q-4jh6qr item 1: decisions 1 to 3 withdrawn, superseded by q-7ebz2f's 1, 10 and 17; closes superseded once those land in the architecture with 01-0010.0250.0110's stage 0
- **opened** 2026-10-25T20:49:23Z
- **struck** 0, last 2026-10-25T20:49Z

## Where it stands

Every session reads one shared place at each step — the others' positions, its own messages —
and something has to carry it.

Agreed: a tree has one holder of the truth, a server, through which every write, every id, the
rows, the window and the web page go, in one mode for every session; the rows live in the server's
`gw.sqlite`; one machine is built first *([q-7ebz2f](q-7ebz2f-how-do-sessions-on-separate-branches-share-one-question-store-and-one-registry-of-sessions.md) decisions 1, 10 and 16, the user,
2026-10-26 and 2026-11-09)*. This entry's decisions 1 to 3 — two machines with a local mode first,
neither a folder outside the tree nor SQLite nor a server, a git ref — are withdrawn, superseded by
those *(the person, 2026-11-22, [q-4jh6qr](q-4jh6qr-what-do-the-store-decisions-derived-anew-on-2026-11-09-leave-unsaid-of-the-earlier-decisions-they-meet.md) item 1)*; decision 4 cites decisions of
[q-7ebz2f](q-7ebz2f-how-do-sessions-on-separate-branches-share-one-question-store-and-one-registry-of-sessions.md) no longer in its list. What bounds any carrier was measured on 2026-10-25
(evidence: *What bounds it, 2026-10-25*).

Not built: the server, the rows' database and the questions' branch are open slices of
[01-0010.0250 every-session-shares-one-store-through-the-coordinator](../tickets/01-0010.0250-every-session-shares-one-store-through-the-coordinator.md);
the rows stand as files under `docs/sessions/rows/` meanwhile.

Nothing is open here; what remains is [q-7ebz2f](q-7ebz2f-how-do-sessions-on-separate-branches-share-one-question-store-and-one-registry-of-sessions.md)'s.

Next: this entry closes superseded once those decisions land in the architecture with
[01-0010.0250.0110 the-questions-live-on-a-branch-of-their-own](../tickets/01-0010.0250.0110-the-questions-live-on-a-branch-of-their-own.md)'s
stage 0; nothing waits on the person.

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
