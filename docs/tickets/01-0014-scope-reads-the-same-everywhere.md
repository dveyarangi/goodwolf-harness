# Scope reads the same everywhere

- **record of** what it intends to become
- **Status:** Planned (the questions mechanism precedes)
- **Type:** HITL
- **Minted:** 2026-09-06
- **Depends on:** [01-0011.0100 the-open-questions-are-kept-by-a-mechanism](./01-0011.0100-the-open-questions-are-kept-by-a-mechanism.md)
  (the structure scope is a subtree of, if its align confirms that; height, half of what scope
  was stated against, is depth in it — [01-0012 hierarchy-coherent](./done/01-0012-hierarchy-coherent.md), closed)
- **Answers:** [q-frdx34 what-is-scope-in-one-account-the-whole-harness-points-at](../questions/q-frdx34-what-is-scope-in-one-account-the-whole-harness-points-at.md)
- **Outcome:** Scope — the extent of what a pass, a ticket or a document covers — has one account,
  and every scope statement across the harness either is that account or points at it.

## Parent

[AGENTS.md](../../AGENTS.md) and the process, its page removed 2026-11-22, the home of
each of its parts named in [q-p4mcme](../questions/q-p4mcme-how-does-each-turn-know-its-next-step-and-each-session-where-to-resume.md). Sibling of
[01-0012 hierarchy-coherent](./done/01-0012-hierarchy-coherent.md), on the same argument for staying out of
[01-0010 a-shared-harness-improves-without-losing-project-conventions](./01-0010-a-shared-harness-improves-without-losing-project-conventions.md).

## Impact

**2026-09-06.** 37 scope statements across 12 files; heaviest in `maintain/SKILL.md` (11),
`docs/process.md` (5), `TICKET-FORMAT.md` (4). Eight files overlap
[01-0012 hierarchy-coherent](./done/01-0012-hierarchy-coherent.md)'s set. Verdict: proceed, strictly after 01-0012.
Amending 01-0012's prose at a shared site is this ticket's completion, not a reopened decision.

## Why this exists

Scope is asserted everywhere and defined nowhere. `/maintain` requires a declared scope and says a
scope "is the work and its dependencies, not a list of filenames". `/impact` calls its version
blast radius. `/ticket` has `Out of scope`.
`AGENTS.md` says `/impact` determines "the scope and load-bearingness of the shape". The glossary
defines neither scope nor blast radius.

Whether these are one concept at different resolutions or several concepts sharing a word is
exactly what nobody has had to answer, and a pass that cannot say what its scope was cannot report
coverage honestly.

## What to build

- One account of scope, with the glossary carrying the term, and its relation to blast radius,
  declared scope and out-of-scope made explicit — same concept or distinct ones.
- Every existing scope statement reconciled against it, dispositioned as pointer, correction, or
  deliberate keep with a reason.
- The relationship to height stated. Height became depth in a structure of open questions at
  [01-0012 hierarchy-coherent](./done/01-0012-hierarchy-coherent.md)'s close, 2026-09-28, kept by
  [01-0011.0100 the-open-questions-are-kept-by-a-mechanism](./01-0011.0100-the-open-questions-are-kept-by-a-mechanism.md); the candidate this
  ticket's align tests first is that a pass's scope is a subtree of that structure, which would
  reduce this account to it.

## Decisions this ticket's align owns

- Whether blast radius, declared scope and change scope are one concept. If they are, one term wins
  and the glossary's *Avoid* list carries the rest.
- What a scope must name to be declarable — `/maintain` already asserts "the work and its
  dependencies", which is a rule with no home.
- Hosting of the operational rules is deferred to
  [01-0016 each-skill-owns-its-own-responsibility](./01-0016-each-skill-owns-its-own-responsibility.md), as in 01-0012.

## Acceptance criteria

- [ ] Scope is defined once, in the glossary, with its relation to blast radius stated.
- [ ] All 37 statements read and dispositioned; the count is reported.
- [ ] No two sites make contradictory claims about what a scope is or what declaring one requires.
- [ ] 01-0012's shared sites are re-read after this pass and still agree.
- [ ] `/verify` has been run on this ticket against its ticket, RFC, and governing docs.

## Out of scope

Hierarchy, responsibility and reachability. Installing any skill.
