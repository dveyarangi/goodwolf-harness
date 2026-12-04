# q-icoiq7 Is a body edited through a call on its fingerprint?

- **record of** what it intends to become
- **part of** q-7ebz2f
- **state** open
- **owner** [01-0010.0250.0070 a-body-is-edited-on-its-fingerprint](../tickets/01-0010.0250.0070-a-body-is-edited-on-its-fingerprint.md)
- **rung** development: load-bearing, self-improvement: the method
- **opened** 2026-11-09T07:51:19Z
- **struck** 0, last 2026-10-29T22:04Z

## Where it stands

Two sessions may change one question's body at once, and a plain file edit lets the second
overwrite the first unseen. This question asks whether a body is changed only through a call on
the fingerprint of the version it began from.

Agreed, as the slice
[01-0010.0250.0070 a-body-is-edited-on-its-fingerprint](../tickets/01-0010.0250.0070-a-body-is-edited-on-its-fingerprint.md)
carries of
[q-7ebz2f](q-7ebz2f-how-do-sessions-on-separate-branches-share-one-question-store-and-one-registry-of-sessions.md)'s
shape, accepted by the user 2026-11-09 (decision 5):
- A session takes the body with its version's fingerprint, edits it in a scratch file by ordinary
  means, and gives it back. The server takes it while the body is still that version; otherwise
  it refuses, returning three versions — the one begun from, the other's, this one's — for the
  session to bring together.
- The files at `docs/q/` become read-only. The person's edit, the flag lifted, is taken on the
  version the server last wrote, by the same rule. Until this slice they stay writable, a hand
  change committed by the next write as by an unknown hand *(the user, 2026-11-18)*.
- The skills that write a body say how. A question's header stays written by the store's events.

Out of it: other machines,
[q-56s4ar](q-56s4ar-how-does-a-machine-meet-the-trees-one-server.md).

Open: nothing of its own; the ticket's criteria are the answer, checked when it closes.

Next: waits on the server,
[01-0010.0250.0030 a-session-in-a-worktree-opens-a-question-through-the-coordinator](../tickets/01-0010.0250.0030-a-session-in-a-worktree-opens-a-question-through-the-coordinator.md);
nothing waits on the person before then.
