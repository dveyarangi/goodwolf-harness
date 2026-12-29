---
name: skill-up
description: >-
  Aid agent skill creation or modification. Use when creating a new skill or changing an existing one.
  Use whenever writing any agent instructions, whether to a file or directly in a reply.
---

<straw-dog question="q-mzn7ek">Mechanism: not yet</straw-dog>

Writing rules:

- A skill is instruction, not story. Be precise and concise. Prefer umbrella terms to enumeration, unless it can be read wrong in the skill's context.
- State everything in definitive form — no evolution logic, no decision explanations.
- Write a filter, a fixed form or a must only where it always holds; where judgement decides, leave it to the model rather than overfit the instruction.

Before writing, browse the existing skill set and match its structure and vibe — frontmatter shape, file layout, linking style, tone, altitude.

Verify the new or changed skill against the set:

- It does not overlap an existing skill, unless the overlap is intentional — then name it and link the owning skill.
- It does not contradict any existing skill.

A fact the set already states in one skill is referenced from there, not restated.

Weigh the whole skill on every change: say what the change removes before what it adds, and compare the body's size before and after. A body that has only grown is read whole for what restates another home, what a script already does for the reader, and what is a record's format, which goes to a format file beside it.

The frontmatter description names the skill's moments, as the entry file's *Tier is paid by every session* has it; the body holds what to do at them and never restates when. Capturing skill intent and usage is critical — /align when in tiniest doubt.

## Project-local divergence

A skill the harness ships carries a project fact only in the local block its installer writes; its body and appendices carry none. A project's own skill cites the project's documentation for what it holds.

## Merging a reference corpus

When asked to merge the skill corpus, ask which corpus to merge from.
Port body changes, fixing defects as you port; leave every appendix file and installed block as it stands. A skill present in only one corpus is either local by intent or not yet ported — ask which.

## Installed from other mechanisms

<installed by="mechanism-shape">
**R5** Before writing a rule into AGENTS.md, find the mechanism whose work it governs. Land a
mechanism's rule in AGENTS.md only as an installed block from its rules file. While the
mechanism is undeclared, write the rule by hand and wrap it as a straw dog bound to the question
of what the mechanism owns, as you write it.

**R6** A skill is an instruction file of exactly one mechanism and opens its body with
`Mechanism: <slug>`. Every skill is owned: one no mechanism names yet opens it with `Mechanism:`
then `not yet`, wrapped as a straw dog bound to the question of what the skill owns. A script,
test or hook a mechanism owns opens with `Mechanism: <slug>` in a comment of its language —
after `#`, `//`, `--` or `;` — after a shebang where there is one. Write the line as you add
the file; no list holds it.

**R8** Name no skill of a mechanism whose state is `installed` in another skill's own text: what it asks
of that skill reaches it as an installed block from its rules file.

**R9** Try a new or changed instruction when the person says to: one fresh subagent for all the pass
changed, given what a session would read there and nothing of what you meant, answers situations
the changes bear on — where they should act, where they should not, and, for a cut, what the
removed words served. Where it acts against what is meant, mend the text and try the whole again
on another.
</installed>

<installed by="local">
**L10** What the harness ships names under `docs/` only where a mechanism keeps a kind of record — the
directory, or the one file that is a record — never a record inside one; a question only as a
straw dog's binding or a `TODO q-N`; a ticket never.
</installed>
