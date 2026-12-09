# q-3g2wsy How does an update turn a recipient's switches into its dial?

- **record of** what it intends to become
- **part of** q-t5vmk3
- **state** open
- **owner** [01-0010.0210 a-recipients-switches-become-its-dial](../tickets/01-0010.0210-a-recipients-switches-become-its-dial.md)
- **rung** development: a feature, self-improvement: a rule
- **lean** minted as 01-0010.0210; five recipients carry a switches line; waits on the dial's form
- **asks** the person, 2026-12-09
- **opened** 2026-10-14T22:13:46Z
- **struck** 1, last 2026-12-09T01:24Z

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

Planned, not built:
[the RFC](../rfc/01-0010.0210-a-recipients-switches-become-its-dial.md) of
[01-0010.0210 a-recipients-switches-become-its-dial](../tickets/01-0010.0210-a-recipients-switches-become-its-dial.md),
judged by five fresh passes to nothing blocking (evidence: *The third to fifth passes*).
- The update reads a tree's switches and adds one note to its report proposing the dial they
  translate to. It writes nothing.
- What has no translation, and every local rule naming a switch, is put to the person with the
  note.
- The person writes the dial, and the agent re-installs the local block.

The person's word on the five: «ну так эти старые проекты надо просто обновить» *(the person,
2026-12-09 18:20 +02:00, to Философ)*. Their updates are Хранитель's, under `AGENTS.md` L13, and
were sent there; each takes its dial line from decision 1's table, and Хранитель is running them.

Next: the person decides before anything is built.
- **Whether the script is needed.** Once the five are updated by hand, no tree holds a switch, and
  a new install never gets one. (a) Close 01-0010.0210 with the five updates, the table used by
  hand as for goodwolf-harness and frost_map, and build nothing; or (b) build the plan below.
  Recommended: (a), as the shape with the fewest parts. Taking (a) leaves the plan's rewordings
  and its hand-off moot.
- **The plan as a whole.** It includes rewording the ticket: the update proposes rather than
  writes, its type becomes HITL, criterion 2 has the person write the dial, and the recipients
  become those of 2026-12-09. Accepting it also confirms that Хранитель handed the build of
  `harness.py` to Философ, which L13 makes no provision for, or returns the build to Хранитель.

## Decisions

1. A recipient's switches translate to the dial by this table: `push=auto` becomes "Push each
   commit as it lands."; `push=ask` becomes "A push waits until the person lets it in.";
   `next-cycle=ask` and `breakdown=ask` become `development=a feature`; `commit` and
   `repair=report` become nothing; `debug=on|off` becomes a settings row; `self-improvement=a rule`
   is added; anything else, and every local rule naming a switch, is put to the person *(the
   person, 2026-12-09 18:24 +02:00, to Хранитель, «да, D1 и D2 (a)»)*. Not: a dial chosen afresh
   per tree.
2. research-harness's `repair=ask` is dropped, as
   [q-xmk75m](q-xmk75m-which-of-the-agents-acts-need-the-persons-yes-and-which-does-it-do-on-its-own.md)
   decision 6, *Repair is no rung*, holds *(the person, 2026-12-09 18:24 +02:00, to Хранитель,
   «да, D1 и D2 (a)»)*. Not: a local rule that shows a repair before it is made.

Evidence: [q-3g2wsy](evidence/q-3g2wsy.md)
