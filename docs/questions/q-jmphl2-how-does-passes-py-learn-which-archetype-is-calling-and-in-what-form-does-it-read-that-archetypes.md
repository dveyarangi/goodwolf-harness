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
changes a value, in the local rules beside the dial. None of it reaches an agent or the script yet:
`/plan` says the third pass to every reader, and `passes.py` holds `LIMIT = 3` for every caller.

**Two readers, two ways** (read 2026-12-25):

- *The agent* reads the values as text, in the entry file's local block, and learns which row is its own
  from whoever starts it: a session is told nothing and takes the first; a pass on a schedule by its
  task's words, "a pass with no person"; a program's agent by the prompt its program writes.
- *The script* sees neither. It is run in the agent's own shell and takes no session, so what reaches it
  is the environment the starter gave the process, or the agent's own word on the call.

**Who calls it.** Sessions with their operator, today. A pass on a schedule does not: its section of the
maintenance skill plans nothing and starts no judge. A program's agent that builds an agreed plan calls
`passes.py --build` before building, whoever wrote the plan, and a plan no judge read exits 0 there
(q-2in6gl does-passes-py-build-let-a-caller-with-no-person-tell-by-its-exit-a-plan-a-judge-cleared-from-one).
So the value that bites first is the judge's, not the count.

**Put to the person**: build it now, or wait for the first such program.

- *Now*, recommended: one variable in the environment, `GW_ARCHETYPE`, set by the program as it starts
  its agent and read by one function; unset reads as a session with its operator; a value the local rules
  do not name is refused; `passes.py` prints, with every answer, the archetype it read and the limit, an
  unset variable being the laxest. A flag on the call, or the session's row, holds a program's agent by
  its own word where its starter could hold it.
- *Later*: no work now; until then a program tells an unjudged plan by the sentence `--build` prints.

**The line**, beside the dial in the local rules, a row for each archetype —

    session: breaker=3 · judge=load-bearing
    schedule: breaker=1 · judge=load-bearing
    program: breaker=1 · judge=always

— the word before the colon being the variable's value. A tree with no such rows reads the values of
decision 6. `judge=always` has `--build` refuse a plan no judge cleared; `breaker` replaces `LIMIT`. The
names are the role Метод's, given 2026-12-25; the rows are the keeper's to write.

Next: the person's answer; then a ticket for `passes.py`, its tests and the delivery texts.
