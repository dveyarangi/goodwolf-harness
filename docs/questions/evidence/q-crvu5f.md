# Evidence of q-crvu5f

- **record of** what happened

## As it stood before the form — 2026-11-24

The place q-2gw24v decided on — one, read by a fast script at every step, for a
session's messages and the others' positions, by ways a network carries — needs a substrate.
What goes into it is q-7ebz2f's, which waits on this one.

— 2026-11-24: q-7ebz2f waits on it no longer. The substrate is settled there, by its decisions 1,
10 and 17 as its list, derived anew, stands today, and decisions 1 to 3 below are withdrawn *(the
person, 2026-11-22,
[q-4jh6qr](../q-4jh6qr-what-do-the-store-decisions-derived-anew-on-2026-11-09-leave-unsaid-of-the-earlier-decisions-they-meet.md)
item 1)*; this entry closes superseded once those land in the architecture.

## What bounds it, 2026-10-25

- **Every step**: the hook runs at every message within a 30-second timeout; the window must not
  wait on a network to be drawn, and a failing prompt hook can hold back the person's message.
- **Python's standard library** is what core may require (objection 20 of
  [meeting-run4-objections.md](../../research/meeting-run4-objections.md)); `sqlite3`, `urllib` and
  `http.server` are in it.
- **Measured on this machine**: `git ls-remote origin` to GitHub, 870–905 ms a call; the
  interpreter's start and one exclusive file create, about 525 ms, nearly all of it the start.
- **The cases**: xuanxue-cabinet's worktrees and sibling clones, and live-spec's lanes, are each
  on one machine; no recipient yet runs sessions of one project on two machines.
- **An id given once**: reserving an id needs an atomic act — an exclusive create, a transaction,
  or a compare-and-swap such as git's refusal of a push that is not a fast-forward.
- **A git ref, measured in a scratch repository** on this machine: a ref outside `refs/heads/`,
  written in one worktree, is read at once in another, both sharing the clone's Git directory;
  `git update-ref <ref> <new> <old>` refuses when the ref no longer holds `<old>`, so a second
  worktree's reservation of the same ref failed; from Python a `for-each-ref` takes about 87 ms
  and a batched read about 77 ms. Between clones and machines a ref travels only by a push and a
  fetch of its namespace, which git does not fetch by default.
- **Which script holds the place's contract** bears on it: the direction is decided in
  q-hpwq4t — the session sits on the store, which imports nothing of it — and the cut
  deferred while the store, the session and maintain install as one package, the code staying as
  it is ([session.md](../../../.agents/mechanisms/session/session.md), *Delivery*; the user,
  2026-10-26). The rows' code is free to change meanwhile; the place's reads and writes go behind
  the session script, the side the cut will leave them on.
