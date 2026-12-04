# q-2gw24v How do running sessions reach each other beyond one working directory?

- **record of** what it intends to become
- **part of** q-zxnc6y
- **state** open
- **owner** [01-0010 a-shared-harness-improves-without-losing-project-conventions](../tickets/01-0010-a-shared-harness-improves-without-losing-project-conventions.md)
- **realizes** A41 "Sessions collaborate"
- **rung** development: load-bearing, self-improvement: the method
- **lean** the user, 2026-10-25: only ways that carry over to a network; one shared place every session reads each step by a fast script, for its messages and the others positions; 2026-10-30: messages between sessions to be thought over — a table in the coordinator database proposed
- **opened** 2026-10-14T21:54:55Z

## Where it stands

Sessions see each other through the rows' folder in one working tree, so sessions in another
directory, clone or machine do not. The question is how running sessions reach each other — their
positions and their messages — beyond that.

Agreed *(the user, 2026-10-25)*, decisions 1 to 3, landed in
[session.md](../../.agents/mechanisms/session/session.md), *Only what a network carries*: only
ways that carry over to a network; one shared place every session reads at every step by a fast
mechanical script, for its own messages and the others' positions; the rows' folder, the commits
and a host's own messages stand in meanwhile, each unreliable.

What carries the place is decided at
[q-7ebz2f](q-7ebz2f-how-do-sessions-on-separate-branches-share-one-question-store-and-one-registry-of-sessions.md)
*(the user, 2026-11-09)*: a tree's one server holds the rows in its `gw.sqlite` (its decisions 1
and 10), and until it runs the scripts write and a session holds the server's role (its 17).
Building it is
[01-0010.0250 every-session-shares-one-store-through-the-coordinator](../tickets/01-0010.0250-every-session-shares-one-store-through-the-coordinator.md),
Partial, the rows' move
[01-0010.0250.0090 the-rows-live-in-a-database](../tickets/01-0010.0250.0090-the-rows-live-in-a-database.md)
still Planned; how another machine meets the server is
[q-56s4ar](q-56s4ar-how-does-a-machine-meet-the-trees-one-server.md).

Proposed, not decided: messages between sessions as a table in that database (2026-10-30).

Open: how messages between sessions are carried and read, left here by
[q-pl3fwk](q-pl3fwk-do-the-sessions-rows-stay-tracked-in-git-once-a-coordinator-can-hold-them.md)
decision 2. Letters to a role are agreed elsewhere to be written through the server
([q-mvd4pi](q-mvd4pi-how-does-a-session-take-on-a-standing-role-learn-it-and-hand-it-on-so-the-role-outlives-any-one-chat.md)
decisions 7, 9 and 11, the user, 2026-11-25), and dropping them is proposed there, waiting on the
person.

Next: the messages thought over once the rows live in the database; nothing waits on the person now.

## Decisions

1. **Only ways that carry over to a network.** The method uses only ways for sessions to reach
   each other that pass easily into a networked form, where sessions run on different machines;
   whatever works only because they share one working tree is temporary *(the user, 2026-10-25)*.
   → [session.md](../../.agents/mechanisms/session/session.md), *Sessions see each other*.
2. **The shape: one shared place, read every step.** Sessions reach each other through one shared
   place every session checks at every step, quickly, by a mechanical script; through it each gets
   its own messages and the positions of the others *(the user, 2026-10-25)*. Where it lives and
   what carries it is this question's.
3. **Today's stand-ins, each unreliable.** The rows' folder in the working tree, the commits in git,
   and a host's own messages from one session to another stand in for that place until it exists;
   none is relied on *(the user, 2026-10-25)*. So is writing into another session's question body
   to reach it.

Evidence: [q-2gw24v](evidence/q-2gw24v.md)
