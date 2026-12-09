# q-3g2wsy How does an update turn a recipient's switches into its dial?

- **record of** what happened
- **part of** q-t5vmk3
- **state** closed:decided
- **owner** [01-0010.0210 a-recipients-switches-become-its-dial](../tickets/done/01-0010.0210-a-recipients-switches-become-its-dial.md)
- **answer** [its Decisions](q-3g2wsy-how-does-an-update-turn-a-recipients-switches-into-its-dial.md#decisions) — the person, 2026-12-09
- **rung** development: a feature, self-improvement: a rule
- **lean** minted as 01-0010.0210; five recipients carry a switches line; waits on the dial's form
- **opened** 2026-10-14T22:13:46Z
- **struck** 2, last 2026-12-09T16:27Z

## Where it stands

The autonomy dial replaced the old switches: `commit`, `push`, `next-cycle`, `breakdown`, `repair`
and their kin. An update preserves a recipient's local block, so nothing migrates them, and no
script reads a switch.

Five trees still hold switches on 2026-12-09: research-harness, studies, ai-game-1, wind-2016 and
xuanxue-workshop. xuanxue-workshop holds its own `step` switch, and three of its local rules name
a switch. goodwolf-harness and frost_map were translated earlier, on the person's words. meteoscape
removed the harness (evidence: *Impact of planning 01-0010.0210*, *A second judge's pass*).
studies and wind-2016 still run the core of the switches, so theirs are live. The other three run
the ladder with no dial line, so their dial stands at its lowest rung, *code*, against their
switches (evidence: *Which core each recipient runs*).

Agreed: autonomy is a dial on a ladder, and development's ladder runs code, a feature,
load-bearing, a product slice, the whole product *(the user, 2026-10-14,
[q-xmk75m](q-xmk75m-which-of-the-agents-acts-need-the-persons-yes-and-which-does-it-do-on-its-own.md)
decisions 1 and 2)*. The agent never writes its dial (decision 13, *the dial stays a local rule*).
The dial's form is built in core:
[01-0020.0010 the-agent-asks-at-its-dial](../tickets/done/01-0020.0010-the-agent-asks-at-its-dial.md).

Planned, and not to be built (decision 3):
[the RFC](../rfc/done/01-0010.0210-a-recipients-switches-become-its-dial.md) of
[01-0010.0210 a-recipients-switches-become-its-dial](../tickets/done/01-0010.0210-a-recipients-switches-become-its-dial.md),
judged by five fresh passes to nothing blocking (evidence: *The third to fifth passes*).
- The update reads a tree's switches and adds one note to its report proposing the dial they
  translate to. It writes nothing.
- What has no translation, and every local rule naming a switch, is put to the person with the
  note.
- The person writes the dial, and the agent re-installs the local block.

The person's word on the five: «ну так эти старые проекты надо просто обновить» *(the person,
2026-12-09 18:20 +02:00, to Философ)*. Their updates are Хранитель's, under `AGENTS.md` L13, and
were sent there; each takes its dial line from decision 1's table, and Хранитель is running them.

All five were updated by 2026-12-09 19:40, each dial line from decision 1's table, and no local file
holds a switch: research-harness a19d848, no remote, `repair=ask` dropped; studies 28591be, its
verification set kept as committed, on the person's word; ai-game-1 and wind-2016 with no commit,
their harness untracked as it stood; xuanxue-workshop 371c279, its `step=ask` and the rules naming a
switch reworded with the person's approval. 01-0010.0210 is verified and done.

Its three decisions landed in the harness mechanism's doc, written by Хранитель, b3bf0bae; the
question is answered.

## Decisions

1. A recipient's switches translate to the dial by this table: `push=auto` becomes "Push each
   commit as it lands."; `push=ask` becomes "A push waits until the person lets it in.";
   `next-cycle=ask` and `breakdown=ask` become `development=a feature`; `commit` and
   `repair=report` become nothing; `debug=on|off` becomes a settings row; `self-improvement=a rule`
   is added; anything else, and every local rule naming a switch, is put to the person *(the
   person, 2026-12-09 18:24 +02:00, to Хранитель, «да, D1 и D2 (a)»)*. Not: a dial chosen afresh
   per tree. → [harness, *How it works*](../../.agents/mechanisms/harness/harness.md#how-it-works)
2. research-harness's `repair=ask` is dropped, as
   [q-xmk75m](q-xmk75m-which-of-the-agents-acts-need-the-persons-yes-and-which-does-it-do-on-its-own.md)
   decision 6, *Repair is no rung*, holds *(the person, 2026-12-09 18:24 +02:00, to Хранитель,
   «да, D1 и D2 (a)»)*. Not: a local rule that shows a repair before it is made. → [harness, *How it works*](../../.agents/mechanisms/harness/harness.md#how-it-works)
3. No script reads a switch: the five recipients are updated by hand, each dial line taken from
   decision 1's table, and 01-0010.0210 closes with them *(the person, 2026-12-09 18:27 +02:00, to Философ, «Да, без скрипта»)*. No tree holds a switch after them,
   and a new install never gets one. Not: the RFC's `switches_translated` and its note in the
   update's report. → [harness, *How it works*](../../.agents/mechanisms/harness/harness.md#how-it-works)

Evidence: [q-3g2wsy](evidence/q-3g2wsy.md)
