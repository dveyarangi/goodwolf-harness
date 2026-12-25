# q-jmphl2 How does passes.py learn which archetype is calling, and in what form does it read that archetype's values: the breaker's limit and when a judge is needed?

- **record of** what it intends to become
- **part of** q-kjd6ej
- **state** open
- **owner** [01-0130 a-plan-is-judged-by-what-started-its-builder](../tickets/01-0130-a-plan-is-judged-by-what-started-its-builder.md)
- **rung** self-improvement: the method
- **opened** 2026-12-24T22:44:53Z
- **struck** 0, last 2026-12-24T22:44Z

## Where it stands

The person decided on 2026-12-25 the values an archetype carries
([q-p4sdnv](q-p4sdnv-what-is-an-agent-role-and-which-mechanism-keeps-roles.md) decision 6), and that
`passes.py` learns them now (decision 1 here). The work is
[01-0130 a-plan-is-judged-by-what-started-its-builder](../tickets/01-0130-a-plan-is-judged-by-what-started-its-builder.md).

**The shape agreed.**

- A program sets `GW_ARCHETYPE` in the environment it starts its agent with; the names are `session`,
  `schedule`, `program`, the role Метод's. Unset reads as a session with its operator; any other name is
  refused.
- `passes.py` holds decision 6's values. A row in the project's local rules, beside the dial, stands over
  them, and the person alone writes it: `program: breaker=1 · judge=always`.
- `judge=always` has `--build` refuse a plan no judge cleared. `breaker` is the count of blocking passes
  that trips it; a kin finding trips it at once for every archetype.
- Every answer names the archetype it read and its values, an unset variable being the laxest.

**Who calls it.** Sessions with their operator, today. A pass on a schedule plans nothing and starts no
judge. A program's agent that builds an agreed plan calls `--build` first, whoever wrote the plan
([q-2in6gl](q-2in6gl-does-passes-py-build-let-a-caller-with-no-person-tell-by-its-exit-a-plan-a-judge-cleared-from-one-no.md)
does-passes-py-build-let-a-caller-with-no-person-tell-by-its-exit's case).

An agent needs no text of its own for this: it runs the script, and the script says its values. So a
tree whose values are the decided ones needs no row.

Next: the ticket's plan, judged, then built.

## Decisions

1. `passes.py` learns now which archetype calls it: the program that starts an agent says so in the
   environment, the values stand in the local rules beside the dial, and a program's agent is refused a
   plan no judge cleared — the user, 2026-12-25, asked whether to build it now, the variable, the rows and
   the refusal told: «Строить сейчас». Not: waiting for the first such program; nor a flag on the call or
   the session's row, where the agent's own word holds it.

Evidence: [q-jmphl2](evidence/q-jmphl2.md)
