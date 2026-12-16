# product — rules installed into skills

Machine input for the installer, read by nobody at session time. Amend a rule here, then
install it with overwrite; the block in a target is never the place.

| target | anchor |
|---|---|
| `.agents/skills/maintain/SKILL.md` | `## Installed from other mechanisms` |
| `.agents/skills/align/SKILL.md` | `### Land resolutions as they are made` |
| `.agents/skills/questions/SKILL.md` | `## A raised question` |
| `AGENTS.md` | `## General rules` |

## U1 — the product document is checked by its maintainer

- **target** `.agents/skills/maintain/SKILL.md`
- **authority** the user, 2026-10-13, 2026-12-14 and 2026-12-16

<rule>
Check the product document with `product.py --check` — form, never content. A diagnostic is a
finding; its repair takes the rung of what it decides, as any change to the document does.
</rule>

## U2 — a decided purpose question is allocated in one step

- **target** `.agents/skills/align/SKILL.md`
- **authority** the user, 2026-10-13 and 2026-10-14

<rule>
When a question under *What is this project for?* is decided with something to build, do three
things in one step:

1. With `/product`, write the answer into the document: a row that waits on this question has
   its *waits on* cell emptied; otherwise a new row takes the next number.
2. Close the question against that row.
3. Open the question of how to build it in the *How is this project built?* branch, under the
   question it belongs to, and give it its trace link with `questions.py realize`, naming the
   row's number and name.

A decision that changes, replaces or retires an answer is written by `/product` the same way.
</rule>

## U3 — a question opened right under the structure root says what it realizes

- **target** `.agents/skills/questions/SKILL.md`
- **authority** the user, 2026-10-13

<rule>
A question opened right under *How is this project built?* gets its trace link at once: the
answers it realizes — `questions.py realize q-N 'A7 "<name>"' --session <tag>` — or
`realize q-N derived --session <tag>` for none.
</rule>

## U4 — a change to the product document takes the rung of what it decides

- **target** `AGENTS.md`
- **authority** the user, 2026-12-14 and 2026-12-16

<rule>
A change to the product document, by `/product` or by any other step, takes the rung of what it
decides. Where it changes the meaning of whom the project serves, a pain, a goal, a cause or an
answer, and the person has not decided that, it is put to them as a draft. What they have decided
is written in their words and reported; so is what changes no such meaning — a broken link, a
duplicate id, a name, a stale statement about the work.
</rule>
