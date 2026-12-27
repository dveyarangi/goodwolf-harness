# The harness changes its own rules by stated meta-rules, not by judgement each time

- **record of** what it intends to become
- **Status:** Partial (2026-12-27: `.0020`, `.0080` and `.0090` done; self-improvement being the mechanism shape's, q-tt733j decision 1, the move is to be planned)
- **Type:** HITL
- **Minted:** 2026-09-14
- **Related:** [`/mechanism`](../../.agents/skills/mechanism/SKILL.md) holds this responsibility
  today and [`/skill-up`](../../.agents/skills/skill-up/SKILL.md) is its neighbour;
  [01-0017.0010 terms-defined-before-they-land](./01-0017.0010-terms-defined-before-they-land.md) — the first registered failure
  proposes an amendment to `/align` that should land with that ticket's rewrites, not ahead of them
- **Answers:** [q-tt733j how-does-the-harness-amend-its-own-rules-by-stated-meta-rules](../questions/q-tt733j-how-does-the-harness-amend-its-own-rules-by-stated-meta-rules.md)
- **Outcome:** Amending the harness's own rules follows stated meta-rules — how a failure is
  registered, when a rule is reworded, what counts as evidence that it did not work — instead of a
  judgement made afresh each time, owned by the mechanism shape under
  [q-tt733j](../questions/q-tt733j-how-does-the-harness-amend-its-own-rules-by-stated-meta-rules.md#decisions)
  decision 1, the user, 2026-10-25.

## Parent

[Harness architecture](../architecture.md), which owns the agreed maintenance boundaries. This has
no parent spec: it was raised at the 2026-09-10 dev-method align as a set of meta-rules wanted
around a rule the entry file had just gained, and it is minted early on the user's direction that
fast minting for later alignment is what this project should encourage.

## Why it is minted before it can be decided

This section records the position at minting. Ownership was subsequently settled by
[q-tt733j](../questions/q-tt733j-how-does-the-harness-amend-its-own-rules-by-stated-meta-rules.md#decisions)
decision 1, the user, 2026-10-25: self-improvement belongs to the mechanism shape.

The entry file now carries a standing rule — *a rule present that did not fire was phrased wrong;
register the failure and propose the rewording.* The register is
[`docs/rule-failures.md`](../rule-failures.md), and it has one entry.

What is wanted around that rule is **a set of explicit meta-rules governing harness
self-amendment** *(the user, 2026-09-10)*. Whether they need a mechanism of their own is
deliberately unresolved: the case for separation is that the occasion (*a rule failed to fire*) and
the record belong to neither `/mechanism` nor `/skill-up`; the case against is that one wish is one
shape, and this project's first general rule refuses to generalise from one. **The decision waits on
accumulated strikes rather than on argument** — which is why this ticket exists now and is not being
worked now.

**Deliberately not adopted: deletion** *(the user, 2026-09-10)*. An early proposal made a rule with
repeated registered failures a deletion candidate. Removing is destructive, and an unaligned
deletion rule is a loaded weapon pointed at rules still wanted. Occurrences are counted and evidence
is collected; what to do with a rule that keeps failing is decided when there is something to decide
it on. A ticket that adopted deletion at minting would be doing the thing this project keeps
catching itself at.

## What to build

The mechanism shape owns this work under
[q-tt733j](../questions/q-tt733j-how-does-the-harness-amend-its-own-rules-by-stated-meta-rules.md#decisions)
decision 1, the user, 2026-10-25. What is known to be in scope:

- **The meta-rules themselves** — what registration requires, who may reword a rule and on what
  evidence, and what distinguishes a rule that was disobeyed from one that could not fire.
- **How an amendment is tested** — decided at
  [q-7f4anv](../questions/q-7f4anv-how-is-an-amendment-to-an-instruction-tested-before-it-lands-against-which-cases-chosen-how-run-with-no.md#where-it-stands), its *Where it stands* accepted 2026-10-21:
  two layers, cases drawn along one chain from a noticed failure and from the source chats of
  recorded ones
  ([q-j5s7gp](../questions/q-j5s7gp-how-is-a-recorded-rule-failure-replayed-as-a-test-against-the-amended-rule.md#decisions)),
  three modes, blind judges, four verdicts and none for a case its executor cannot run, runs staged
  through a host adapter. Its first form was the user's of 2026-09-26 — a new
  session under the amended ruleset given the failing request word for word, a control under the
  old one, the `claude` CLI headless. For the first slice the user selected Codex on 2026-10-26;
  its adapter is specified in the [first slice's RFC](../rfc/done/01-0019.0020-one-amendment-is-tested-end-to-end.md#host-choice).
  Built by the slices
  [01-0019.0020 one-amendment-is-tested-end-to-end](./done/01-0019.0020-one-amendment-is-tested-end-to-end.md) to
  [01-0019.0070 every-amendment-is-tested-before-it-lands](./01-0019.0070-every-amendment-is-tested-before-it-lands.md).
- **The register's shape**: `rule-failures.md`'s format is declared in the entry file's
  [*Self-improvement*](../../AGENTS.md#self-improvement), *Keeping the register*, and checked by
  `.agents/scripts/gw/rule_failures.py --check`.
- **Ownership**, settled by
  [q-tt733j](../questions/q-tt733j-how-does-the-harness-amend-its-own-rules-by-stated-meta-rules.md#decisions)
  decision 1, the user, 2026-10-25: self-improvement is the mechanism shape's, not a separate mechanism.
- **One strike is not evidence.** Whatever this ticket concludes, it concludes from a register with
  more than one entry, or it concludes that the register was not worth keeping.

## Acceptance criteria — provisional, firmed at the align

- [ ] The meta-rules governing self-amendment are stated in a durable home, with their provenance.
- [ ] Ownership follows
      [q-tt733j](../questions/q-tt733j-how-does-the-harness-amend-its-own-rules-by-stated-meta-rules.md#decisions)
      decision 1, the user, 2026-10-25: self-improvement belongs to the mechanism shape.
- [ ] The register has a declared format, or is retired with its reason.
- [ ] Every entry in the register has a disposition: amendment made, amendment refused with a
      reason, or struck as repeated.
- [ ] `/verify` has been run on this ticket against its ticket, RFC, and governing docs.

## Out of scope

Deleting a rule on accumulated failures, refused at minting. The glossary mechanism and the
dev-method mechanism, which are [01-0017 every-skill-and-document-has-named-producers-and-consumers](./01-0017-every-skill-and-document-has-named-producers-and-consumers.md)'s children. Group install
targets — [q-2bhjm6](../questions/q-2bhjm6-how-does-a-group-install-target-resolve-to-a-file-and-an-anchor-in-each-member.md).
