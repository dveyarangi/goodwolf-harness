---
name: align
description: Use whenever the work needs the person's decision — opening the delivery ring, a load-bearing shape aligned on its question before it is ticketed, governing docs that contradict at planning, a decision verification or maintenance surfaces — and to stress-test a plan against the project's language and documented decisions.
---

<straw-dog question="q-vui7jm">Mechanism: not yet</straw-dog>

<what-to-do>

Once the work is said, pass a **necessity gate** before exploring design: name the present customer, the observable problem, and why existing behaviour cannot satisfy it. An accepted requirement or ADR passes by citation. Weak evidence means narrow, postpone, or eliminate. The gate fires late too: a mechanism whose name will not settle is evidence it should not exist. [/impact](../impact/SKILL.md) traces consequences once the need holds.

Problem before machinery: read back the concrete failures and my own earlier words from the records, the question and every open question under it first, before any design question. A new term is a decision, not a convenience; when I do not follow, go more concrete.

Interview me relentlessly until we reach a shared understanding. Walk down each branch of the design tree, resolving dependencies between decisions one-by-one, each question with your recommended answer.

Ask the questions one at a time, waiting for my answer before continuing. Do not use the platform's question format; output plain md.

If a *fact* can be found by exploring the doc corpus or codebase, look it up rather than asking me. The *decisions*, though, are mine - put each one to me and wait for my answer.

<straw-dog question="q-mro2st">
Decomposing the work during an align is [/ticket](../ticket/SKILL.md)'s, and it calls
[/impact](../impact/SKILL.md) on the draft split. Run that chain and present what it returns as a
suggestion; do not mint. A breakdown reached by unaided grouping is not that chain's output,
however ticket-shaped it looks.
</straw-dog>

Do not enact the plan before I confirm we have reached a shared understanding: the question's `Where it stands` holds the whole, and I have accepted it.


</what-to-do>

<supporting-info>

<straw-dog question="q-ggpx2r">
## Good architecture

Identify the load-bearing assumption behind the proposed shape and the cheapest real example that could prove it wrong. Check it when practical, preferably against external reality rather than our own documents and tests. If falsified, realign. If unverified and load-bearing, preserve the uncertainty explicitly.
</straw-dog>

## During the session

<straw-dog question="q-pdmw3a">
### Challenge against the glossary

When the user uses a term that conflicts with `docs/glossary.md`, call it out immediately. Before *you* propose a name, check the glossary yourself: its _Avoid_ lists are reservations, not suggestions, and where every synonym for a concept is avoided, the project has chosen its word — work within it.
</straw-dog>

<straw-dog question="q-ggpx2r">
### Check whether it was already decided

Before treating a question as open, search where decisions land — the question store, the ADRs, the architecture, a mechanism's doc — and cite the deciding record. An accepted decision the code drifted from is answered by implementing it, not by a fresh trade-off.
</straw-dog>

### Challenge against the Edge records

<installed by="edge">
**E3** When the plan touches an edge — where the system meets those who consume it or extend it — check
that edge's record under `docs/edge/`. A contradiction with its Contract or Invariants is either a
plan bug or a deliberate contract change, and a contract change is named **breaking or
compatible** out loud before proceeding. As decisions land, write them into the record in the
shape of `.agents/skills/edge/EDGE-FORMAT.md`: a contract change in `Contract` and `Invariants`,
marked `⚠ pending — <ticket>` until its ticket lands and the record set `Normative (tentative)`
while any is pending, a promise without a validator marked **⚠ unguarded**; newly surfaced
edge-scoped concerns as pointers in `Concerns`; staging shifts in `Roadmap`.
</installed>

### Lead with the decisive fact

When recommending between alternatives, lead with the fact that settles it — a reader count, an import direction, an existing invariant, what a test actually asserts. With no decisive fact, explore more before asking.

### Name the shared assumption

When posing an A-or-B fork, state the assumption both branches share. "The premise is wrong" is a first-class outcome, not a detour; a fork that keeps resisting resolution usually signals it.

### Sharpen fuzzy language

When the user uses vague or overloaded terms, propose a precise canonical term.

### Discuss concrete scenarios

Stress-test domain relationships with invented scenarios that probe edge cases and the boundaries between concepts.

### Cross-reference with code

When the user states how something works, check whether the code agrees, and surface a contradiction.

<straw-dog question="q-pdmw3a">
### Update glossary.md inline

When a term is resolved, write it into `docs/glossary.md` at once, in [GLOSSARY-FORMAT.md](./GLOSSARY-FORMAT.md). The glossary holds terms and nothing else — no implementation details, spec or decisions.
</straw-dog>

<straw-dog question="q-ggpx2r">
### Update architecture.md inline

When the project's high-level architecture changes, update `docs/architecture.md` in [ARCH-FORMAT.md](./ARCH-FORMAT.md). Guide the user toward deep modules with simple boundaries.
</straw-dog>


### Land resolutions as they are made

<installed by="mechanism-shape">
**R5** Before writing a rule into AGENTS.md, find the mechanism whose work it governs. Land a
mechanism's rule in AGENTS.md only as an installed block from its rules file. While the
mechanism is undeclared, write the rule by hand and wrap it as a straw dog bound to the question
of what the mechanism owns, as you write it.
</installed>

<installed by="ticket">
**P7** Rewrite the ticket in place to what the align's landed decisions make true.

**P10** Open an align by saying what its work is: what it builds and the problem it answers, each of its
terms explained, before the necessity gate or any question.

**P11** Sweep the question's entry, and the ticket where there is one, for internal consistency at the end:
an early line may still assert what a later resolution changed.
</installed>

<installed by="questions">
**Q6** Land a decision as it is made, with its provenance: final in its durable home where no open
question's answer can change its form or home, otherwise as a straw dog bound to the nearest open
ancestor whose answer can. One with nowhere to land yet — its home is work not done — is a line in
the `## Decisions` list of the lowest question holding everyone who needs it, and takes
`→ <link>` when it lands. Close the question it answers against where it landed, and when a line
lands, repoint every entry closed against its list there. A decision not to do what nothing
instructs lands in its question alone.
</installed>

<installed by="product">
**U2** When a question under *What is this project for?* is decided with something to build, do three
things in one step:

1. With `/product`, write the answer into the document: a row that waits on this question has
   its *waits on* cell emptied; otherwise a new row takes the next number.
2. Close the question against that row.
3. Open the question of how to build it in the *How is this project built?* branch, under the
   question it belongs to, and give it its trace link with `questions.py realize`, naming the
   row's number and name.

A decision that changes, replaces or retires an answer is written by `/product` the same way.
</installed>

<straw-dog question="q-ggpx2r">
### Offer ADRs sparingly

Offer an ADR only when all three conditions of [ADR-FORMAT.md](./ADR-FORMAT.md)'s *When to offer an ADR* hold.
</straw-dog>

</supporting-info>
