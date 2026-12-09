# Evidence of q-3g2wsy

- **record of** what happened

## Impact of planning 01-0010.0210 — 2026-12-09

Read on planning [01-0010.0210 a-recipients-switches-become-its-dial](../../tickets/done/01-0010.0210-a-recipients-switches-become-its-dial.md);
the plan is [its RFC](../../rfc/done/01-0010.0210-a-recipients-switches-become-its-dial.md).

- **Recipients.** Four trees held a switches line, not five: meteoscape's harness was removed on
  2026-10-15, 2d994da, and its line was the same as studies'. goodwolf-harness was translated on
  the person's word on 2026-10-15, 9f1dba68, and frost_map at its update of 2026-11-30, 0c58a6f.
  research-harness and studies still hold one. No other tree under D:\Dev\AI or
  D:\Dev\DriftSense\workspace carries a switches line.
- **What changes.** In `.agents/scripts/gw/harness.py`: one pure function, and one step of
  `--update` that only adds to the report's `notes`; tests in `test_harness.py`. No file of a
  recipient is written by the script.
- **What crosses.** q-xmk75m which-of-the-agents-acts-need-the-persons-yes decision 13 says the
  agent never writes its dial. The ticket's text, that the update "writes the dial", stands
  against it and is reworded with the plan. `Report.pending` already means elevated-prompt
  commands, so the plan does not use it.
- **What else must move.** The harness skill and the harness mechanism's doc must say what the
  agent does with a dial note. Without that the note has no reader. Both are Хранитель's zone.
- **Blast radius.** Local to the update of a tree that still holds a switches line: two trees
  today, none once they are translated. Not load-bearing: the step is a migration, marked for
  removal.
- **A first judge's pass**, a fresh subagent on the first draft, found three blocking faults: the
  `pending` channel, a note with no reader, and criterion 2 left uncovered under the
  dial-writing rule. It also found nine smaller ones. The RFC was amended for all twelve the same
  day.

## A second judge's pass — 2026-12-09

A fresh subagent read the amended RFC and found four blocking faults:
- The recipients had been searched only under D:\Dev\AI and D:\Dev\DriftSense\workspace. Under
  D:\Dev\workspaces three more trees hold switches: ai-game-1, wind-2016 and xuanxue-workshop.
  The impact above is wrong on this.
- xuanxue-workshop splits its switches across two sections, L3 and L7 `debug=on`, as
  goodwolf-harness's former file did.
- xuanxue-workshop's local rules L14, L15 and L17 name a switch: `next-cycle checkpoint`,
  `step=ask`, `the project's push switch`. The RFC had said nothing reads a switch.
- The RFC did not say who writes `harness.py`, which is Хранитель's under L13. Хранитель had
  handed the build to Философ by message the same night, under the person's word for the night
  *(the person, 2026-12-09T01:06Z, to Хранитель, «в общем я иду спать. пусть остальные сессии двигают работу, сообщают тебе и ты тащи дальше - подбирай задания, если есть освободившиеся, закрывай вопросы и тикеты - если только не упрутся во что-то что требует моего решения - ты будешь судьей.»)*.

A search of every `local.rules.md` under D:\Dev to six levels then found five live recipients:
research-harness, studies, ai-game-1, wind-2016 and xuanxue-workshop. The rest were copies an
update had left in `.local`. The RFC was rewritten for one translation per file, rules naming a
switch put to the person, and the five recipients. The question's self-improvement rung was raised
from a script to a rule, since stage 3 changes a skill.

## The third to fifth passes — 2026-12-09

- **The third pass**, a fresh subagent, found the four earlier faults resolved, and confirmed the
  five recipients by its own search. It found one new blocking fault. The check for another
  session's uncommitted work ran before stage 2, but stage 1 already writes `test_harness.py`,
  which held 92 such lines that night. The check was moved before stage 1, and the build waits
  until those lines are committed.
- **The fourth pass**, on the diff alone, found that fault resolved and one new one. The plan had
  the agent write the dial once the person approved it word for word. The harness skill says
  *where it is the person's, write nothing: name the row … for them to change*, and q-xmk75m
  which-of-the-agents-acts-need-the-persons-yes decision 13 says the agent never writes its dial.
  The same point had moved under every pass. It was settled in the plan by the simplest reading
  the rules already give: the person writes the dial.
- **The fifth pass**, on that diff, found nothing blocking.

The five passes cost 130,973, 150,919, 122,326, 77,520 and 77,811 tokens, 559,549 in all. The
plan grew from two recipients to five.

## Which core each recipient runs — 2026-12-09

Asked why other projects have another dial, each recipient's `AGENTS.md` was read on 2026-12-09:

- studies and wind-2016 run an entry file older than the dial. Its *Autonomy* is the switches
  table, so their switches are live and their rules agree with each other.
- research-harness, ai-game-1 and xuanxue-workshop run an entry file with development's ladder.
  Their local block holds the switches and no dial line. An unset dial is at the lowest rung,
  so in these three the dial stands at *code*, below this tree's *a feature*, while their switches
  say `commit=auto`, `push=auto` and the like. Nothing says which wins.
