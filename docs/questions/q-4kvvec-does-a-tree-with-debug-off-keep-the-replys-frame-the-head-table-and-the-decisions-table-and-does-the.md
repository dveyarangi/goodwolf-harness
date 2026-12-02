# q-4kvvec Does a tree with debug off keep the reply's frame - the head table and the decisions table - and does the rule that keeps machinery out say so?

- **record of** what happened
- **part of** q-53jkvy
- **state** closed:decided
- **answer** [debugging.rules.md](../../.agents/mechanisms/debugging/debugging.rules.md) D2 — the person, 2026-12-02
- **rung** self-improvement: the method
- **opened** 2026-11-26T23:36:43Z
- **struck** 1, last 2026-12-02T01:07Z

## Where it stands

In DriftSense, with `debug` switched off, replies dropped the head table and the ⚖️ table along with
the debugging marks, though neither rule is conditioned on `debug` (evidence: *As it stood before
the form*).

Agreed: D2 says nothing of the tables. The sentence that said the question table and the decisions
table stand was taken out the day it landed: a trial showed the tables kept without it (evidence:
*A trial under debug off*), and it overturned unsaid the decision of 2026-09-29 that the question
line hides with `debug` off (decision 2; the person, 2026-12-02). The 🪢 and 🪶 tables are
debugging's and go with it. The question table stands in both modes for now: hiding it takes a
condition only an installed rule can carry, while its passage is still hand-written in the entry
file; it takes `when debug=on` when the passage moves into its mechanism's rules, where the
condition shortens what a tree with `debug` off reads (decision 3; the person, 2026-12-02).

Open: what made DriftSense drop the tables.

Next: nothing waits on the person.

## Decisions

1. With `debug` off, the question table and the decisions table stand, and D2 says so; the 🪢 and 🪶
   tables are debugging's: the person's "Да, вноси", to the sentence narrowed by their "he tables
   that head it - список tangle и commit это как раз дебаг" *(the person, 2026-12-02, to the Голос
   session)* → [debugging.rules.md](../../.agents/mechanisms/debugging/debugging.rules.md). Not:
   "the tables that head it", which took in the two debugging tables. Withdrawn by decision 2.

2. The sentence is taken out of D2, not being needed: the person's "про таблицы - убирай фразу
   конечно, раз не нужна" *(the person, 2026-12-02, to the Голос session)*, decision 1's sentence
   overturning unsaid the 2026-09-29 decision recorded in ticket 01-0011.0100 →
   [debugging.rules.md](../../.agents/mechanisms/debugging/debugging.rules.md).
3. The question table hides with `debug` off only where that shortens the rules: the person's
   "насчет вопроса в шапке- только если это сократит правила а не увеличит" *(the person,
   2026-12-02, to the Голос session)*; it stands in both modes until its passage moves into its
   mechanism's rules file, and is conditioned there. Not: a condition added to the entry file's
   hand-written passage, which no installer can carry.

Evidence: [q-4kvvec](evidence/q-4kvvec.md)
