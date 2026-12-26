# delivery — the ring a unit of work goes through: planned against what governs it, done, and verified against its criteria, whatever the work is

- **instruction** `.agents/skills/plan/SKILL.md` — planning: the unit's plan, validated against its governing decisions before anything is built
- **instruction** `.agents/skills/implement/SKILL.md` — doing the agreed work
- **instruction** `.agents/skills/verify/SKILL.md` — verifying: the landed work against its unit, its plan, its governing decisions and the project's checks
- **state** installed
- **record of** what must always hold
- **owner** core

## How it works

A unit of agreed work goes round three steps: it is planned, it is done, it is verified. Planning
reads what governs the unit and has every choice that shapes more than the unit itself settled, one
at or above the dial by the person; doing writes the work to that plan; verifying compares what
landed with the unit's criteria, the plan and the decisions that govern it, and runs the project's
checks. Planning repeats until no load-bearing doubt is left, doing and verifying repeat until the
checks pass, and a discrepancy no step may settle alone goes to the person. Work closes with its
commit once verification passes.

**A judge reads what calls for one, and a breaker stops it** *(the user, 2026-12-15)*. A judge who
looks always finds: with no condition and no limit a plan grew with every pass and stood no nearer to
being built. So what starts one is what the work decides, only a broken decision, invariant or
unproven criterion, or a choice at or above the dial that no word of the person decides *(the user,
2026-12-25)*, sends the work back, and as many such passes as the caller's limit, or a finding that
returns, say that the plan lacks a decision, which no pass can supply: it is the person's. The
breaker is a script's, since the agent in the loop is the one it stops. Where landed work has no unit of its own, several
share a question's evidence, so there a clear pass closes its work and the next is counted from it.

**What started the agent sets the limit, and whether all its work is judged** *(the user, 2026-12-25)*:
with no person at its turns, nobody else sees a plan before it is built or a loop that does not end. A
program says what it is once, in the environment it starts its agent with; nothing said is a session
with its operator. The values are the person's: the decided ones stand in `passes.py`, and a row in the
project's local rules, beside the dial, stands over them. Every answer prints the values it used, so a
program that forgot to say is seen.

**Any edit to a cleared plan has it judged again** *(the user, 2026-12-16, «Yes, any edit»)*: a plan is
edited by the session that builds it, between the judge and the code. The script does not tell a
harmless edit from a real one; it forgives the `done/` a closed ticket's or plan's move adds to a link,
a checkout's line ends and a blank end, which nobody wrote.
Not: forgiving what looks harmless, since each such guess hid a real change.

**A decision made elsewhere is named, and refuses nothing.** Before a plan is built the script names
what was decided since it was cleared, or last written, under any question the plan or its ticket
links. A plan was once built against a decision on its own shape, made under a question its ticket
linked and did not answer. A link does not say that the plan rests on it, so whoever builds reads.

What the script cannot see: whose word a recorded decision was, an agent whose starter did not say what
it is, or that set the variable itself, a judge started without it, landed work that called for one and
had none, or such a plan of a session or a scheduled pass, passes rewritten by hand in its own form or
taken out whole, what was edited or decided between the judge's reading and its clear line, and a decision the plan rests on
that stands under a question neither it nor its ticket links, or waits in a question's `## Decisions`
list. Nor does it see the
ticket or a governing doc edited since the pass, an answer marked suspect, or landed work changed after its own clear pass.

**The steps are general.** A unit may be code, a document, a rule of the method or anything else
with an outcome and criteria; a step's own text holds for any of them. How a project
writes its tests, its code and its comments, and documents its architecture, is its practice — a
mechanism of its own that reaches the steps as installed text, so a project changes how it builds
without editing a step *(the user, 2026-11-16)*.

**What the ring uses and does not own.** Slicing work into units opens the ring, and it and the
unit's record are the ticket mechanism's. Bringing a decision to the person, tracing a change's
reach and holding the tree in agreement serve the ring and more than it; they are not this
mechanism's, nor practice, and the practice may reach them too *(the user, 2026-11-16)*. The plan is
this mechanism's record, one per unit and named by it; the paired close that ends it is the ticket
mechanism's.

<straw-dog question="q-hrfk7l">
**The ring's order, the ladder and the homes of decisions** stand in the entry file, authored
there by hand: the delivery ring and where it returns for a decision, development's ladder, and
where a load-bearing decision lands. They are this mechanism's text and move into its rules file.
</straw-dog>

**Who decided.**

| what | decided by |
|---|---|
| the ring's form and its practice are two mechanisms; the steps serve work that is not code | the user, 2026-11-16, revising the one mechanism of 2026-10-25 |
| the name, delivery | the user, 2026-11-16 |
| when a judge starts, what blocks, the breaker held by a script | the user, 2026-12-15; the third blocking kind, 2026-12-25 |
| the breaker's limit and when a judge is needed, by what started the agent; the person alone changes them | the user, 2026-12-25 |
| `/align`, `/maintain` and `/impact` are neither its own nor practice, and the practice may reach them | the user, 2026-11-16 |

## Moments

| moment | instructed by | kind, and why |
|---|---|---|
| planning a unit of work against its governing decisions | `.agents/skills/plan/SKILL.md` | |
| validating a plan again before it is built | `.agents/skills/plan/SKILL.md` | |
| starting a judge, recording its pass, or taking a tripped breaker where its archetype's stop goes | `.agents/skills/plan/SKILL.md`, `.agents/skills/verify/SKILL.md` | |
| saying what starts an agent, or setting its archetype's values | `.agents/scripts/gw/passes.py` | |
| asking whether a plan may be built as it stands | `.agents/skills/implement/SKILL.md` | |
| doing the agreed work | `.agents/skills/implement/SKILL.md` | |
| verifying landed work against its criteria, its plan and the checks | `.agents/skills/verify/SKILL.md` | |
| mending a discrepancy, or taking it to the person | `.agents/skills/verify/SKILL.md` | |
| committing the work once verification has passed | — | embedded — authored by hand in the entry file, `AGENTS.md` |
| slicing work into units, and keeping the unit's record | — | elsewhere — the unit and its shape are the ticket mechanism's, `.agents/skills/ticket/SKILL.md` |
| closing a plan with its unit | — | elsewhere — the paired close is the ticket mechanism's, run by the maintenance pass, `.agents/skills/maintain/SKILL.md` |
| reading the ring's order, the ladder and where a decision lands | — | embedded — authored by hand in the entry file, `AGENTS.md` |
| installing this mechanism into a tree, with the rest of core | `.agents/scripts/gw/harness.py` | |
| removing this mechanism from a tree | — | <straw-dog question="q-qzeuf3">not yet</straw-dog> |

## Install adds, uninstall removes

| part | where |
|---|---|
| planning | `.agents/skills/plan/SKILL.md` |
| doing | `.agents/skills/implement/SKILL.md` |
| verifying | `.agents/skills/verify/SKILL.md` |
| the judge's passes and their breaker | `.agents/scripts/gw/passes.py` |
| its tests | `.agents/scripts/gw/test/test_passes.py` |
| this doc | `.agents/mechanisms/delivery/delivery.md` |

## Relies on, and does not own

| part | where | owner |
|---|---|---|
| the unit's record | `.agents/skills/ticket/TICKET-FORMAT.md` | `ticket` |
| the check that reads the judge's passes and the archetypes' rows of `local.rules.md` with the tickets | `.agents/scripts/gw/tickets.py` | `ticket` |
| the questions decided since a plan was judged | `.agents/scripts/gw/questions.py` | `questions` |
| <straw-dog question="q-ktwi2e">the straw dogs' listing, run at verification</straw-dog> | `.agents/scripts/gw/straw_dogs.py` | `maintain` |
| citation reader | `.agents/scripts/gw/docs_corpus.py` | `mechanism-shape`, the one that cannot leave |
| test harness | `.agents/scripts/gw/test/repository.py` | `mechanism-shape` |
| the project's checks, in its local block, and its row of an archetype's values, beside the dial | `local.rules.md` | the project |
| the method's vocabulary | `.agents/glossary.md` | nobody removable |

## What it produces, and who reads it

- **The plan** — *what it intends to become, what happened once closed* — read by doing for what
  to build, by verifying for what was meant, and by every later validation pass over it; closed
  with its unit by the maintenance pass.
- **The impact of the planned change** — *its format's* — in the question's evidence, read by
  whoever takes the question or the plan up.
- **The verified criteria** — *its format's* — the unit's boxes checked with their dates, read by
  the maintenance pass for whether the unit is finished.
- **The judge's passes** — *what happened* — dated lines in the plan, or for landed work in the unit's
  record or its question's evidence; read by the next judge for what was found before, by `passes.py`
  for whether another may start and whether the plan may be built, and by the ticket check for their
  form while the record that holds them is live. They are read when a judge is started or a plan is
  built, and leave with that record; their form is `passes.py`'s.

Nothing else. The work itself is the project's, not a record of this mechanism.

## Not yet at the shape

<straw-dog question="q-ggpx2r">**The steps still say *code* where they mean the work** — `/implement`'s
description, *architecture must lead code shape* in `/plan`, *documents against code* in
`/verify`. Each holds for any unit read so; a word for the work that is not code is not
settled.</straw-dog>

<straw-dog question="q-hrfk7l">**Its text is in the entry file**, authored by hand; it has no rules
file yet.</straw-dog>

<straw-dog question="q-oehis2">**The plan's record is declared in part**: its header in planning's
own text, its name and close in the ticket mechanism's, its tier nowhere.</straw-dog>

## What retires this

Nothing in this tree: a unit of work is planned, done and verified however the method is cut. A
project with a ring of its own retires it there by removing it, not by amending it.

## What would show it working, graded by someone who did not build it

1. **A fresh agent, given this doc alone**, says what delivery is for and that its steps serve work
   that is not code. Run at its declaration.
2. **The session that declares the practice** grades the line between them: could every rule of
   practice leave the steps without a step's own text changing what it says? A step that had to be
   reworded to let a practice rule out is this doc having drawn the line wrong.
3. **Whoever decides at a tripped breaker** says whether the plan did lack a decision, or the judge
   called kin what was not; and a plan built wrong is read for a clear pass that missed it.
