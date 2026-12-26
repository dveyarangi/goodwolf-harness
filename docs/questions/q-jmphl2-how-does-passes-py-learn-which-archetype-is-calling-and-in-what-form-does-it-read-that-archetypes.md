# q-jmphl2 How does passes.py learn which archetype is calling, and in what form does it read that archetype's values: the breaker's limit and when a judge is needed?

- **record of** what happened
- **part of** q-kjd6ej
- **state** closed:decided
- **owner** [01-0130 a-plan-is-judged-by-what-started-its-builder](../tickets/done/01-0130-a-plan-is-judged-by-what-started-its-builder.md)
- **answer** [delivery](../../.agents/mechanisms/delivery/delivery.md) — the user, 2026-12-25
- **rung** self-improvement: the method
- **opened** 2026-12-24T22:44:53Z
- **struck** 0, last 2026-12-24T22:44Z

## Where it stands

Built, 2026-12-25, as [01-0130 a-plan-is-judged-by-what-started-its-builder](../tickets/done/01-0130-a-plan-is-judged-by-what-started-its-builder.md):

- A program sets `GW_ARCHETYPE` in the environment it starts its agent with: `session`, `schedule` or
  `program`, the role Метод's names. Unset reads as a session with its operator; any other name is refused.
- `passes.py` holds the values of [q-p4sdnv](q-p4sdnv-what-is-an-agent-role-and-which-mechanism-keeps-roles.md)
  decision 6. A row in the project's local rules, beside the dial, stands over them, and the person alone
  writes it: `program: breaker=1 · judge=always`. A tree whose values are the decided ones needs none.
- `judge=always` has `--build` refuse a plan no judge cleared; `breaker` is the count of blocking passes
  that trips it. Every answer names the archetype read and its values.

What it stands on is delivery's doc, *What started the agent sets the limit*. No program sets the variable
yet: DriftSense's is its keeper's to be told of.

## Decisions

1. `passes.py` learns now which archetype calls it: the program that starts an agent says so in the
   environment, the values stand in the local rules beside the dial, and a program's agent is refused a
   plan no judge cleared — the user, 2026-12-25, asked whether to build it now, the variable, the rows and
   the refusal told: «Строить сейчас». Not: waiting for the first such program; nor a flag on the call or
   the session's row, where the agent's own word holds it.
   → [delivery.md](../../.agents/mechanisms/delivery/delivery.md), *What started the agent sets the limit, and
   whether all its work is judged*.

Evidence: [q-jmphl2](evidence/q-jmphl2.md)
