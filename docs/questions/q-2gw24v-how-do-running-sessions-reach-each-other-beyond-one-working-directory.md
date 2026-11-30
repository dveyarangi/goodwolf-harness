# q-2gw24v How do running sessions reach each other beyond one working directory?

- **record of** what it intends to become
- **part of** q-zxnc6y
- **state** open
- **owner** [01-0010](../tickets/01-0010-a-shared-harness-improves-without-losing-project-conventions.md)
- **realizes** A41 "Sessions collaborate"
- **rung** development: load-bearing, self-improvement: the method
- **lean** the user, 2026-10-25: only ways that carry over to a network; one shared place every session reads each step by a fast script, for its messages and the others positions; 2026-10-30: messages between sessions to be thought over — a table in the coordinator database proposed
- **opened** 2026-10-14T21:54:55Z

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
