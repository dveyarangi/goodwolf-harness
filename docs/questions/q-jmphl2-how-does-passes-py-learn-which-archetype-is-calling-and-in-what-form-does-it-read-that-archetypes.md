# q-jmphl2 How does passes.py learn which archetype is calling, and in what form does it read that archetype's values: the breaker's limit and when a judge is needed?

- **record of** what it intends to become
- **part of** q-kjd6ej
- **state** open
- **rung** self-improvement: the method
- **asks** the person, 2026-12-25
- **opened** 2026-12-24T22:44:53Z
- **struck** 0, last 2026-12-24T22:44Z

## Where it stands

The person decided on 2026-12-25 the values an archetype carries
([q-p4sdnv](q-p4sdnv-what-is-an-agent-role-and-which-mechanism-keeps-roles.md) decision 6): three blocking
passes trip the breaker for a session with its operator, one for a pass on a schedule and for a program's
agent; a judge is needed as before for the first two, always for a program's agent; the person alone
changes a value, in the local rules beside the dial. `passes.py` holds `LIMIT = 3` for every caller, and
the delivery texts say when a judge is called without naming an archetype.

**What a call can know of its caller** (read 2026-12-25). `passes.py` is run by the agent in its own
shell and takes no session. Nothing in the tree tells one archetype from another: a session's row holds
its position, its units and a standing role, and the row of a pass on a schedule differs from an
operator's session only in having no role. Two things reach a call from outside it:

- the environment its starter gave the process — a program that starts its agent sets it, and the agent
  changes it only by writing so in its own command;
- the agent's own word, on the call. On this host the scheduler gives its pass a prompt, a model and an
  effort and no environment, so a pass on a schedule is told by its own word alone, as its skill's
  section has it say. Whether a host's hook is shown a scheduled start apart from an operator's is not
  read.

So an archetype is told reliably from a call only where a program starts the agent; for a pass on a
schedule a text holds it. What a host refuses of an agent is the role Метод's, and is told there.

**Put to the person**, the three ways:

1. *One variable in the environment*, `GW_ARCHETYPE`, read by one function: a program sets it as it
   starts its agent; a pass on a schedule sets it on its own calls, as the maintenance skill's section
   for it says; unset reads as a session with its operator; a value the local rules do not name is
   refused. The store's rights, which also come from the archetype, can read the same function.
   Recommended: one reading serves both starters, and the stronger hold is used where a host gives it.
2. *A flag on the call*, `--as`: seen in every command, but a program's agent is then held by its own
   word too, where its starter could have held it.
3. *The session's row carries it*, written as the session starts: one place for every script, but
   `passes.py` must then take a session, something must write the row, and for a pass on a schedule it
   is the same word said earlier. The row is the store's, and the heaviest of the three.

**The line**, whichever way is taken: one row for each archetype beside the dial in the local rules,
its settings as the dial writes its own, `name=value` joined by ` · ` —

    session: breaker=3 · judge=load-bearing
    schedule: breaker=1 · judge=load-bearing
    program: breaker=1 · judge=always

— the word before the colon being the value the call gives. A tree with no such rows reads the values
of decision 6. `judge=always` has `passes.py --build` refuse a plan no judge cleared, which is the
setting of
q-2in6gl does-passes-py-build-let-a-caller-with-no-person-tell-by-its-exit-a-plan-a-judge-cleared-from-one;
`breaker` replaces `LIMIT`. The short names are the role Метод's, given 2026-12-25: each says what
starts the player, `pass` being already a judge's pass in `passes.py` and `agent` what every one of
them is. The rows in the local rules are the keeper's to write.

Unset reads as the laxest archetype, so a program or a pass on a schedule that forgets the variable
gets three passes and no forced judge, unseen (the role Метод's point). `passes.py` therefore prints,
with every answer, the archetype it read and the limit with it.

Next: the person chooses the way; then a ticket for `passes.py`, its tests and the delivery texts, the
third blocking kind it waited on having landed 2026-12-25, decision 1 of
q-udtp6h does-a-plan-show-before-it-is-built-which-of-its-choices-at-or-above-the-dial-no-word-of-the-person.
