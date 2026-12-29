# Each skill owns its own responsibility

- **record of** what it intends to become
- **Status:** Partial (2026-12-27: `.0010` and `.0020` done, `.0030` In progress; hierarchy, scope and the mechanisms' declaration precede the rest)
- **Type:** HITL
- **Minted:** 2026-09-06
- **Depends on:** [01-0014 scope-reads-the-same-everywhere](./01-0014-scope-reads-the-same-everywhere.md) (settled
  vocabulary for what a responsibility covers),
  [01-0011.0100 the-open-questions-are-kept-by-a-mechanism](./01-0011.0100-the-open-questions-are-kept-by-a-mechanism.md)
  (the store the coherence refactors onto, and the branch slice that carries the three lines `/impact`
  is to end with, which `.0080` folded into on 2026-09-28),
  [01-0017 every-skill-and-document-has-named-producers-and-consumers](./01-0017-every-skill-and-document-has-named-producers-and-consumers.md) (the mechanisms declared, so what one
  asks of a skill can arrive installed) *(the user, 2026-09-27)*
- **Blocks:** [01-0018 rules-reach-the-occasion-they-are-for](./01-0018-rules-reach-the-occasion-they-are-for.md)
- **Answers:** [q-gbt7cy does-each-skill-state-only-what-it-owns](../questions/q-gbt7cy-does-each-skill-state-only-what-it-owns.md)
- **Outcome:** Every skill states only what it owns; what an installed mechanism asks of it arrives
  installed, and it names another skill only while that skill is on its way to a mechanism; a rule
  appears once, in the skill responsible for it; contradictions between skills are resolved rather
  than coexisting.

## Parent

[AGENTS.md](../../AGENTS.md) and [the glossary](../../.agents/glossary.md), which already
says a mechanism is maintained whole but does not say which skill owns which rule.

## Impact

**2026-09-06.** `/align` is 137 lines over 15 sections; `/impact` is 54. At least four of `/align`'s
sections are another skill's work: "Check whether it was already decided" and "Cross-reference with
code" are `/impact`'s enumerated checks; "Challenge against the Edge records" is `/edge`'s and
`/maintain`'s; "Record resolutions in the owning ticket inline" is `/ticket`'s and
`TICKET-FORMAT`'s. Two more are arguable rather than obvious: "Update glossary.md inline" and
"Update architecture.md inline". Verdict: proceed. The pass touches every installed skill, so it
runs after the vocabulary tickets and before reachability.

## Why this exists

**2026-09-06, user:** `/align` is very noisy — instead of specifying the entire flow methodology
directly it should link to the skills that cover those responsibilities, and the responsibilities
should be well defined. `/impact` can host the whole section about investigating what exists.

**Measured 2026-09-07, during [01-0011.0010 mechanism-declared](./done/01-0011.0010-mechanism-declared.md)'s align.**
The stall assumed an election between several appliers. There are **three skills touching
repair-and-report and only two restating it**: `/verify` (which states and links it) and `/maintain`
(the same), while `/implement` names only the `repair` switch and points at `AGENTS.md`, which is
correct as it stands. `/ticket`, `TICKET-FORMAT` and `/impact` use *repair* in the mover's sense —
repairing citations — and are not appliers at all. With injection available, one home and one
installed copy replaces the election; the home is this ticket's to name, and the evidence now
points at `/verify`, whose pass is *what to do with a discrepancy against an explicit rule* and
which the process (removed 2026-11-22, eadd0b64) already routes discrepancies to.

The same restatement happens elsewhere: `/verify` restates repair-and-report that
[the entry file's Autonomy section](../../AGENTS.md#autonomy) now owns; `/maintain` restates archive eligibility that
`TICKET-FORMAT` owns; `/plan` and `/ticket` both carry slicing rules. Restatement is how two sites
drift apart without either being edited.

**2026-09-06, `/maintain` — observed drift.** The queue's `Current stage` line asserted "entry
contract at v2" and told the next session to check its first line said v2, while
[AGENTS.md](../../AGENTS.md), which owns the entry contract and its version, was already at v3. Both
the restatement and the bump landed in `0538387`, so the copy was wrong from the commit that made
it: no edit drifted them apart, the second home was never true. Repaired by deleting the assertion
and pointing at the owner; the resume instruction keeps its function without naming a version. This
is the class of defect this ticket exists for, caught in a record rather than a skill.

This ticket also hosts the canonical accounts that
[01-0012 hierarchy-coherent](./done/01-0012-hierarchy-coherent.md) and [01-0014 scope-reads-the-same-everywhere](./01-0014-scope-reads-the-same-everywhere.md) deliberately
left unhosted.

## What to build

- A stated responsibility for each installed skill: what it owns, what it delegates, and to whom.
- Restated methodology replaced by links. A skill keeps a rule only if it owns it.
- Contradictions between skills surfaced and resolved, not annotated.
- Repair-and-report moves into the skill. **2026-09-06, user:** the `/maintain` bullet that links
  out to the process (removed 2026-11-22, eadd0b64) should carry the rule itself instead. It
  lived in `docs/process.md`, linked from `/verify`, `/implement` and `/maintain`, while the pacer's
  temporary block (removed 2026-11-22, eadd0b64) said step rules move into their skills as those
  skills install; its home is now [the entry file's *Autonomy*](../../AGENTS.md#autonomy). What this pass still owes is the consequence, not the decision: three skills apply
  the rule, so moving it into one of them either duplicates it or makes that skill its owner and the
  others its callers.
- The investigation responsibility consolidated into `/impact`, per the user's example.
- **Names of installed mechanisms' skills** *(the user, 2026-09-27; the mechanism shape's R8)*. A
  skill still on its way to a mechanism may be named; once it is installed, what it asks of others
  reaches them as installed blocks. Found by hand the day R8 landed, outside installed blocks:
  `/align`, `/plan` and `/review-architecture` name `/ticket`; `/edge`, `/mechanism`, `/ticket` and
  `/verify` name `/maintain`; `/spec` names both. Each becomes a block from the `ticket` or
  `maintain` rules file, or goes.

## Decisions this ticket's align owns

- ~~Whether responsibility is owned per skill, per mechanism, or per rule. `docs/process.md`
  defines a mechanism as spanning several skills, so "one skill owns one rule" may not hold.~~
  **The premise died 2026-09-07.** [The glossary](../glossary.md) now says a mechanism has
  **exactly one instruction file**, and the `process.md` sentence this rested on is deleted by
  [01-0011.0010 mechanism-declared](./done/01-0011.0010-mechanism-declared.md). Responsibility is owned **per mechanism**,
  and a mechanism's one instruction file is where its rules are read; rules it needs in skills it
  does not own arrive by injection, which is [01-0011.0020 rules-one-home](./done/01-0011.0020-rules-one-home.md)'s. The
  question that remains is not the unit but the elected owner in each contested case.
- ~~Whether `docs/process.md` survives this pass as a rule home or becomes policy-only — its
  `<temporary>` block already promises the sequence to [01-0020 each-turn-knows-its-next-step](./done/01-0020-each-turn-knows-its-next-step.md).~~
  **Settled 2026-11-22:** the page is removed ([q-p4mcme, decision 2](../questions/q-p4mcme-how-does-each-turn-know-its-next-step-and-each-session-where-to-resume.md#decisions)),
  and the order of work is `/pathfinder`'s.
- Whether "update the glossary/architecture inline" is `/align`'s or `/maintain`'s.
- **Which mechanism is responsible for straw dogs** *(raised 2026-09-08 at
  [01-0011.0070 straw-dogs-marked-and-found](./done/01-0011.0070-straw-dogs-marked-and-found.md)'s align, the user)*. The duty to
  wrap one is the entry file's, a meta-rule; the enumerator that lists and retires them is the
  maintenance mechanism's part; the review that marks them at landing is `/verify`'s own
  sentence, written as a straw dog bound to q-ktwi2e "Which mechanism is responsible for the
  straw dogs?", which this pass answers. Nothing owns the concept end to end, and
  three mechanisms each hold a piece. The elected owner is this pass's to settle; `/verify`'s
  wrapper retires with the answer.
- ~~A live instance to settle: on 2026-09-06 `/verify`'s skill body lost its opening line — "`/verify`
  is the verification of landed work, not only documentation or shape review" — while
  the process (removed 2026-11-22, eadd0b64) still said it. The skill and its governing document now
  differ in emphasis, and nothing decided that. Whichever way it resolves, one of them stops
  saying it.~~
  **Settled 2026-11-22:** the page that still said it is removed
  ([q-p4mcme, decision 2](../questions/q-p4mcme-how-does-each-turn-know-its-next-step-and-each-session-where-to-resume.md#decisions)).

## Already landed

**2026-09-06:** `/align` now states that decomposing work during an align belongs to `/ticket`,
which calls `/impact`, and that the chain's output is presented as a suggestion without minting.
Landed early at the user's direction; the rest of `/align`'s de-noising is this ticket's.

**2026-09-07, the user:** the docstring-and-TODO rule moved out of `/maintain` and into `/verify`.
Both skills carried a comment-grooming instruction pointing at `/improve-comments`; `/maintain`'s
was the fuller one and `/verify`'s a thinner restatement of it. The fuller text now sits in
`/verify` alone and `/maintain`'s bullet is gone — one home, no link left behind, which is this
ticket's rule applied by hand to one case.

It is worth recording **why this one was cheap and the outstanding ones are not.** Nothing else
cited either bullet, so the move elected an owner without leaving callers. Repair-and-report is
the opposite case and is still open: three skills touch it, two restate it, and moving it needs
either duplication or an elected owner with the others as callers. That is the consequence this
ticket still owes, and one hand-move does not discharge it. Once
[01-0011.0020 rules-one-home](./done/01-0011.0020-rules-one-home.md)'s injector exists, a move like this one is an install
rather than an edit, and the drift a hand-move can introduce stops being possible.

## Acceptance criteria

- [ ] Every installed skill states what it owns and what it delegates.
- [ ] No rule appears in full in two skills; the check is mechanical enough to rerun.
- [ ] `/align` carries no methodology it does not own, and links instead.
- [ ] Repair-and-report has one home, cited by everything that applies it.
- [ ] No skill's own text names the skill of an installed mechanism.
- [ ] The canonical accounts deferred by 01-0012 and 01-0014 have hosts.
- [ ] `/verify` has been run on this ticket against its ticket, RFC, and governing docs.

## Out of scope

Whether a rule *arrives* where it is needed — [01-0018 rules-reach-the-occasion-they-are-for](./01-0018-rules-reach-the-occasion-they-are-for.md).
Installing any skill.
