# Rules reach the occasion they are for

- **record of** what it intends to become
- **Status:** Partial (2026-12-27: `.0010` done; responsibility precedes the rest)
- **Type:** HITL
- **Minted:** 2026-09-06
- **Depends on:** [01-0016 each-skill-owns-its-own-responsibility](./01-0016-each-skill-owns-its-own-responsibility.md)
  (a rule must be correctly owned before its arrival can be checked)
- **Related:** [01-0010.0120 what-each-host-says-without-being-asked](./01-0010.0120-what-each-host-says-without-being-asked.md) — **surfaced 2026-09-07:**
  this ticket's *where it cannot be, the gap is named* assumes an answer about what the hosts can
  deliver that nobody has established. That ticket establishes it; this one decides what to do
  with the gaps that remain.
- **Answers:** [q-c5x3mh does-each-rule-reach-the-occasion-it-is-for](../questions/q-c5x3mh-does-each-rule-reach-the-occasion-it-is-for.md)
- **Outcome:** A rule or skill that applies at an occasion is actually in front of the agent at that
  occasion, and where it cannot be, the gap is named rather than assumed away.

## Parent

[AGENTS.md](../../AGENTS.md). Sibling of [01-0012 hierarchy-coherent](./done/01-0012-hierarchy-coherent.md),
[01-0014 scope-reads-the-same-everywhere](./01-0014-scope-reads-the-same-everywhere.md) and [01-0016 each-skill-owns-its-own-responsibility](./01-0016-each-skill-owns-its-own-responsibility.md), the
fourth rule refactor. All four now run after
[the mechanism shape](../spec/01-0011-mechanism-shape.md).

## Impact

**2026-09-06.** Assessed with the other three in one pass. Touches the entry file, every installed
skill's cross-references, and the glossary's existing Tier 1 / Tier 2 / Delivery evidence / Rule
slice entries, which are vocabulary already waiting for this ticket. Verdict: proceed, last of the
four — arrival cannot be checked before ownership is settled.

## Why this exists

Correct ownership does not produce arrival, and this project has an observed instance.

**2026-09-06, evidence:** the rule that decomposition runs `/ticket` → `/impact` is unambiguous and
correctly owned — it is [`/ticket` §3.1](../../.agents/skills/ticket/SKILL.md). During an `/align`
in this repository the agent produced a ticket-shaped breakdown by unaided grouping and skipped the
chain entirely. Nothing was wrong with where the rule lived. Nothing pointed at it from where the
agent was standing.

That is the whole subject: a rule can be well written, well owned, and never reach the occasion.

**2026-09-28, a placement to watch.** P10 — an align on a ticket opens by saying what the ticket
is — is installed into `/align` at the ticket mechanism's one anchor there, *Record resolutions
in the owning ticket inline*, near the end of a long skill, while the occasion it governs is the
opening, beside *Begin every alignment with a necessity gate*. The installer places one block per
mechanism per target, so moving it means moving P7 with it. Rule failures 3 and 4 were both
rules sitting in the wrong place; if P10 fails to fire, its placement is the first suspect, and
this ticket owns the answer. **Observed 2026-10-02:** it fired — an align on
[01-0011.0100 the-open-questions-are-kept-by-a-mechanism](./01-0011.0100-the-open-questions-are-kept-by-a-mechanism.md) opened with what the
ticket is, before the necessity gate. P11, installed beside it the same day, governs the end of an
align, where the block sits.

**2026-09-09, a second instance, and this one was manufactured while tidying.** Two edits in one
session removed the queue's path from tier 1: `/recall`'s pointer block went, because the layout it
named is shared rather than local, and the entry file's opening block lost the same pointer for the
same reason. Both edits were right by the rule they applied. The queue is still declared in core —
in [`TICKET-FORMAT`](../../.agents/skills/ticket/TICKET-FORMAT.md)'s queue section, which is itself
inside a straw dog bound to q-cao36l, the question [01-0011.0040 the-ticket-list-is-rendered-never-copied](./done/01-0011.0040-the-ticket-list-is-rendered-never-copied.md)
answers — but a waking
session now meets it nowhere, and wake still lands on `/align` by the pacer's straw dog rather than
on the `/recall` installed the same day.

What makes it this ticket's rather than a repair: **correctness at the statement level subtracted
reachability, and nothing noticed.** Each edit removed a restatement, which is `/maintain`'s H1,
replace a restatement with a pointer, working exactly as written; the sum removed the only tier-1 copy. A rule for *what belongs at Tier 1
versus Tier 2* — already this ticket's third build item — has to answer whether a shared fact may be
restated at tier 1 precisely because it is needed there, which H1 currently reads as a duplicate.

## What to build

- An account of reachability: what it means for a rule or skill to reach an occasion, and what
  counts as evidence that it did. The glossary's **Delivery evidence** entry already insists this is
  distinct from a file existing.
- Which skill names which, and at what point in its body. The absorbed question from the earlier
  draft: every skill that operates on shapes should name [/impact](../../.agents/skills/impact/SKILL.md)
  and [/discover](../../.agents/skills/discover/SKILL.md) — investigate whether that is one rule in
  the entry file or a pointer in each skill, and land whichever the investigation says.
- What belongs at Tier 1 versus Tier 2, stated as a rule rather than per-case judgement. **First
  rule landed 2026-09-21, the user, under R5** — hand-written in [AGENTS.md](../../AGENTS.md)'s
  general rules and wrapped on this ticket: *a skill's description is its tier-1 surface: name
  there every occasion the skill serves, with the context that makes it fire, and nothing else;
  write every rule at the tier its occasion reads, and no higher: what sits at tier 1 is paid for
  by every session*. Entry contract v15. This ticket's declaration owes it a rules file and an
  owner, and then installs it where rules are written — `/skill-up`, `/mechanism` at incept,
  `/align` where a decision lands — or keeps it at tier 1 alone if every such occasion reads the
  entry file anyway; which is this align's.
- Known unreachable rules recorded as such, with owners.
- **Handed 2026-09-21, from the user's three questions after `.0130` closed**, each answered no
  from the tree: `/maintain` names no `/skill-up` pass, so no maintenance holds skill bodies to
  `/skill-up`'s rules or descriptions to the tiering rule — a moment and a sentence for
  `/maintain`, to land with the rule's owner or at any `/maintain` pass; `/skill-up` did not say
  the description is tier-1 space until the rule above; and the tier definitions were glossary
  entries with no owner, which this ticket now is.

## Decisions this ticket's align owns

- Whether reachability is enforced mechanically — a check that every named chain is pointed at from
  its calling site — or remains a maintained convention.
- What Tier 1 is allowed to cost. Every rule promoted to the entry file is paid for on every turn in
  every project, which is the constraint that stops "put it at Tier 1" being the answer to
  everything.
- Whether host discovery evidence, which the install tickets each collect separately, belongs here
  as one mechanism.

## Acceptance criteria

- [ ] Reachability is defined once, in the glossary, with what counts as evidence of arrival.
- [ ] Every skill-to-skill chain the harness relies on is pointed at from the site that must run it;
  the inventory is reported, including the chains that are not.
- [ ] The `/ticket` → `/impact` chain is reachable from inside `/align`, demonstrated on real work.
- [ ] A stated rule decides Tier 1 versus Tier 2 placement.
- [ ] `/verify` has been run on this ticket against its ticket, RFC, and governing docs.

## Out of scope

Hierarchy, scope and responsibility. The session-resumption rules, once the pacer's, which are the
session mechanism's and the question store's even though they are also Tier 1
([q-p4mcme, decision 1](../questions/q-p4mcme-how-does-each-turn-know-its-next-step-and-each-session-where-to-resume.md#decisions)).
