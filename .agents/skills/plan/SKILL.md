---
name: plan
description: >-
  Use to plan or repeatedly validate a ticket's implementation RFC against
  its governing docs and code before implementation. Use when a ticket
  needs an RFC, or an existing RFC needs another validation pass.
---

Mechanism: delivery

- Read the governing documentation in depth — architecture.md, ADRs and the
  question store — following its links to every decision relevant to the task.
  Name the documented boundaries, contracts and ownership involved, and whether
  the implementation challenges them.

- Before the plan removes a check, a test or a rule that names the decision it
  keeps, read that decision: the plan says what the decision was for and what
  serves that after the removal, or the removal goes to `/align`.

- An RFC implements a ticket. If the task at hand has no ticket, mint it
  through [/ticket](../ticket/SKILL.md) first. If the ticket is too coarse to
  yield a single unambiguous RFC, stop planning and decompose it through
  `/ticket`; then plan the first child.

- Run [/impact](../impact/SKILL.md) on the planned change. Record it in
  the question's evidence.

- The main goal of planning is to find inconsistencies between the work and
  the pre-planned architecture. Do not stick to an architectural decision
  blindly, nor work around it: take each inconsistency, and any implementation
  challenge, to [/align](../align/SKILL.md) to resolve with the user — in code
  or in the architecture docs. <straw-dog question="q-ggpx2r">Architecture must
  lead code shape even if code disagrees.</straw-dog>

- Do not select an implementation shape because that is how it is usually
  done, or because it came first.

- A hidden edge the plan names — a race, a migration step, a special case — that a
  choice of name, place or form brings with it reopens that choice before anything
  is built around it.

- Use existing vocabulary: reuse and reduce its nouns, verbs and adjectives,
  and invent none the user has not discussed or approved. Adding shape the
  documentation does not support goes to `/align`.

- Make the RFC determinate where a choice shapes observable behavior, a
  boundary or interface, ownership, failure semantics, compatibility,
  migration, or another non-local constraint. State the shaping fact with a
  reference to its durable owner; never rely on session context. Leave
  reversible implementation-local choices to `/implement` unless they become
  load-bearing.

- The RFC (original or amended) must not describe load-bearing architecture
  absent from the architecture docs — land the decision in the docs first
  (`/align` when needed), then reference it from the RFC. What fails the entry
  file's load-bearing counter-test belongs in code and its comments, however
  closely an architecture sentence already describes it. Write each sentence
  landed there as its invariant and its pointer: the reasons stay with the
  decision that holds them, and what a mechanism or a script owns stays there.

- Describe the implementation stages. Map out scope-specific limitations,
  follow-ups and related out-of-scope concerns.

- Each choice the RFC takes names the line of the governing question's accepted
  `Where it stands` it keeps; a choice that keeps none, or crosses one, goes to
  `/align` before it is planned.

- Repeated invocations are validation passes over the same RFC. Re-read
  the ticket, RFC, durable docs, and relevant code; challenge the plan against
  new evidence and amend it in place.

- On each pass, explain the architecture to yourself simply, as if teaching
  it, and look for what evades a simple explanation.

- Validate the RFC adversarially on every pass:
  - Probe each boundary and stage with counterexamples, including empty, partial,
    faulting, and raced outcomes where relevant.
  - Separate sourced facts and existing invariants from assumptions; verify
    facts in code or authoritative sources and surface load-bearing assumptions
    for `/align`.
  - Reject pseudocode or prescribed structure that introduces undocumented
    architecture or freezes a reversible local choice.
  - Check that every new promise names how it will be validated, and that
    the stages collectively prove the ticket's acceptance criteria.

- Validate until no load-bearing ambiguity, contradiction, or unverified
  assumption remains. <straw-dog question="q-jmphl2">Then a judge reads the RFC where the work takes a
  load-bearing decision or could break one, by the entry file's test on what the
  work decides, never by its question's rung; other work goes to `/implement`
  unjudged.</straw-dog>

- A judge's finding blocks only where it breaks a load-bearing decision or an
  invariant, leaves a criterion of the ticket unproven, or takes a choice at or
  above the dial that no word of the person decides; the rest are notes, and
  reopen nothing. Brief the judge with this and the earlier passes. Mend what
  blocks and have it judged again. Write each of the judge's passes into the RFC
  with `passes.py` (`--help` names its calls), a clear one once its notes are
  taken: any edit after it has the plan judged again.

- <straw-dog question="q-jmphl2">**The breaker** trips on the third blocking pass, or sooner on a blocking
  finding the judge calls kin to an earlier one.</straw-dog> Tripped, start no other judge:
  the plan lacks a decision, and `/align` takes it to the person. Only the
  person's decision, written with `passes.py` as the next line, resets it, and
  passes are counted and compared from there. Run `passes.py <rfc>` before each
  judge; it refuses while the breaker is tripped.

- Record the plan as an RFC; its name and home are installed below.

- RFC header: H1 is the ticket's title plus ` — implementation plan`; then
  `- **record of** what it intends to become`; then `**Authored:** YYYY-MM-DD`,
  and `**Last amended:** YYYY-MM-DD` once a later pass changes the plan; then
  one line stating what it implements, linking the ticket.

## Installed from other mechanisms

<installed by="ticket">
**P6** Name the RFC by the owning ticket's basename, under `docs/rfc/`, with no serial of its own; it
moves to `docs/rfc/done/` with the ticket.
</installed>

<installed by="session">
**S7** At the step's start, hold the unit by the question its work answers, `sessions.py --hold <q-id>
--session <tag>`; a unit this session held is let go by it: say which, and that it is nobody's
now. A refusal naming another running session stops the step: say whose the unit is, and do
nothing on it. A refusal saying the question is no unit leaves the step to go on, holding
nothing.
</installed>

<installed by="practice">
**T1** Present main code shapes - especially ones that represent documented boundaries. Present code
flows.

**T2** Allocate the implementation stages according to `/tdd` rules. Look at stages to make sure each of
them keeps the tests green; in case that would take too much temporary effort, allow red, note
about test status and compact reason for it.

**T18** Leave reversible implementation-local choices to `/tdd` as well as to `/implement`, unless they
become load-bearing.

**T3** On every adversarial validation pass over the RFC, make every planned test prove the intended
behavior and failure reason, not merely that the path succeeds or raises.

**T4** Do not expose public methods or create flows that are not in architecture.

**T5** If planned code includes a temporary solution that is dissolved by future development, add RFC
instruction to append TODO comment to code that flags this. Otherwise code changes can start
relying or considering the temporal code, which can be hard to disentangle later.

**T6** Overall, always consider future development and potential code reuse when selecting code shapes.

**T7** Cover migrations, compatibility, rollout, failure handling, and observability when relevant.

**T8** DO NOT CHANGE THE CODE!
</installed>
