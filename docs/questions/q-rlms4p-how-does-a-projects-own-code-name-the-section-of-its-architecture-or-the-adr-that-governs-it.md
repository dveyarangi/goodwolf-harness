# q-rlms4p How does a project's own code name the section of its architecture or the ADR that governs it?

- **record of** what happened
- **part of** q-c7t3i3
- **state** closed:decided
- **owner** [01-0011.0110.0055 a-projects-code-names-what-governs-it](../tickets/done/01-0011.0110.0055-a-projects-code-names-what-governs-it.md)
- **answer** [/implement](../../.agents/skills/implement/SKILL.md) and [/verify](../../.agents/skills/verify/SKILL.md), tried in frost_map by [01-0011.0110.0055 a-projects-code-names-what-governs-it](../tickets/done/01-0011.0110.0055-a-projects-code-names-what-governs-it.md) — the user, 2026-10-13
- **lean** 2026-10-13: the trial ran — every pointer frost_map's code carries resolves, and the rule left eight guesses, its wording's amendment the user's; then /verify
- **opened** 2026-10-11T20:50:50Z
- **struck** 1, last 2026-10-13T07:50Z

## Decisions

1. **A pointer names the rule as its doc names it** *(the user, 2026-10-12)*: a heading or the bold
   lead of a paragraph, word for word, never a date or a line number; a rule a pointer needs that
   has no such name gets one in its doc. frost_map's code holds 13 such pointers today, written
   loosely — *the Station page* names no heading or lead, *2026-09-17* names a date — and two of
   them resolve. → [/implement](../../.agents/skills/implement/SKILL.md)
2. **A pointer sits in the comment it supports** *(the user, 2026-10-12)*: at the end of the phrase
   it backs, as `(<path from the tree's root>: "<the rule's name>")`, as many to a file as the
   comment needs — never one line per file, since a component follows several rules and frost_map
   already points phrase by phrase. The pointer stands whole on one line, the comment wrapped before
   it and never inside it, so one pattern finds every pointer in any language; two of frost_map's
   13 are wrapped today *(the user, 2026-10-12, at the plan)*. → [/implement](../../.agents/skills/implement/SKILL.md)
3. **Whatever holds the pointers holds that each resolves; whether code carries one is the writer's
   judgement** *(the user, 2026-10-12; who holds them is decision 5's)*: a rule reaching `/implement` says *where the code you write follows a
   rule that a load-bearing record of the project states — its architecture or an ADR — name the
   rule in the comment beside that code*, a rule with no name getting one in its record first; no
   file is required to carry a pointer, since only the writer sees whether code follows a rule, and
   a pointer on every file would be a label for show. → [/implement](../../.agents/skills/implement/SKILL.md)
4. **The rule and the pointer's form are written by hand in `/implement`** *(the user, 2026-10-12)*,
   wrapped as a straw dog bound to q-jbv3d6, what `/implement` owns — the skill belongs to no
   mechanism, so nothing installs into it yet; the maintain mechanism and the mechanism shape were
   weighed and not taken. → [/implement](../../.agents/skills/implement/SKILL.md)
5. **The check waits for `/implement`'s mechanism** *(the user, 2026-10-12)*: every core script must
   name a mechanism whose parts list it, and `/implement` has none, so no script can hold the
   pointers yet; until then `/verify` reads the pointers in a slice's code by eye, a sentence in
   `/verify`'s own body bound to q-jbv3d6 too — not beside the rule in `/implement`, since an
   agent running `/verify` reads its own skill *(the user, 2026-10-12, at the plan)* — and the tested criterion — a pointer that does not resolve is
   reported — moves to the work that makes `/implement` a mechanism. → [/verify](../../.agents/skills/verify/SKILL.md)
9. **The trial amends the rule by one word** *(the user, 2026-10-13)*: *name the rule* becomes
   *name each such rule*, the one place the trial stopped; its other guesses the rule already answers. → [/implement](../../.agents/skills/implement/SKILL.md)

Evidence: [q-rlms4p](evidence/q-rlms4p.md)
