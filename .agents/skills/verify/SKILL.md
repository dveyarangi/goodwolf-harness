---
name: verify
description: >-
  Use after an implementation pass, or to verify a landed slice before close.
  Whole verification of landed work: ticket, RFC, governing docs, and the
  project's verification set.
---

Mechanism: delivery

Compare the work to its ticket, RFC if any, governing docs, and every check
in the project's [verification set](#the-verification-set). Find where the work
went wrong or weird because the docs underspecify or contradict, and look for
architectural or responsibility leakage.

## Installed from other mechanisms

<installed by="edge">
**E4** When the landed work changes an edge — a promise in its Contract or Invariants, an invariant's
validator, or a check of its Extending — the same commit writes its record under `docs/edge/`. A
promise the landing makes true loses its `⚠ pending` mark, and the record leaves
`Normative (tentative)` when no mark is left; a landing that breaks a promise no decision changed
is a finding, never written into the record. The Roadmap entry of the ticket that landed is
removed. An extension observed live in this work has what was seen written in its conformance, dated,
not only in the ticket or the session record.
</installed>

<installed by="practice">
**T15** Checking named validators: a promise about something that already exists — a recipient's tree, a stored record — is asserted
only by a fixture built the way that thing came to be: one the code under test made cannot hold a
shape that code now refuses, or lack a file that code now ships.

**T16** Docstrings say what their own unit does. Apply `/improve-comments` to comments in scope and check
that TODO tags still describe something pending.

**T17** Read the pointers in the slice's code: each names, word for word, a heading or a bold lead that
the record it points into holds. One that does not is a finding.
</installed>

## The verification set

The project's verification set is its typechecker, its tests and every other command required
of landed work, named in the local block below. A failed check is unfinished work.
Discovery reporting success with zero tests is not verification; the run must show a positive
count. A clean run means nothing was caught, never that the tree obeys. A run during
`/implement` is not this pass.

<installed by="mechanism-shape">
**R7** A project's own answers and overrides are authored in one file beside the entry file,
`local.rules.md`, in the rules-file format, and reach a file only as the local block — the
installed block whose owner is `local` — which the installer writes after every mechanism's block
there, so the project's answer is what a reader meets after core's rule. An override names the rule it
overrides. A local change to a rule is written in the local file, never into a skill or the entry
file, and re-installed. The local block is the project's,
not core's, and a redeploy preserves it.
</installed>

<installed by="local">
**L3** The verification set: the checks always; the tests too when the work changed a file that is not
markdown, the question store's own writes aside.

```
uv run --offline --no-project python .agents/scripts/gw/mechanisms.py --check
uv run --offline --no-project python .agents/scripts/gw/inject_rules.py --check
uv run --offline --no-project python .agents/scripts/gw/tickets.py --check
uv run --offline --no-project python .agents/scripts/gw/edges.py --check
uv run --offline --no-project python .agents/scripts/gw/maintain.py --check
uv run --offline --no-project python .agents/scripts/gw/questions.py --check
uv run --offline --no-project python .agents/scripts/gw/sessions.py --check
uv run --offline --no-project python .agents/scripts/gw/product.py --check
uv run --offline --no-project python .agents/scripts/gw/personal.py --check
```

```
uv run --offline --no-project python -m unittest discover -s .agents/scripts/gw/test -p "test_*.py"
```
</installed>

## Check and repair

- <straw-dog question="q-ggpx2r">Cross-check documents against each other and against code, in both directions.</straw-dog>
  Ask whether the implementation contract could be reconstructed from the architecture
  alone; a load-bearing decision visible only in code is a documentation finding.
- Code that contradicts an accepted decision is a code finding.
- Check named validators still exist and still assert the promise they were named for.
  A missing or drifted validator is a finding, as is an unguarded normative promise.
- Sweep the question store, `docs/questions/`, for entries in scope: close each the landed work
  answered or made moot, per the questions skill's [*Closing*](../questions/SKILL.md#closing).
- A missing, ambiguous or contradictory rule, a new foundational decision, or work beyond the
  authorization goes to [/align](../align/SKILL.md). Pause that change; independently authorized
  work continues.

<straw-dog question="q-ktwi2e">
- Read the landed work against the open questions, per the entry file's *Straw dogs*: run
  `straw_dogs.py --guess` over the files the slice touched and judge its candidates.
</straw-dog>

Discrepancies:

- Below the dial of what it mends, make the repair and verify it.
- Otherwise take it to `/align`, and do not amend until that returns.
- Do not rewrite a governing rule, weaken a validator or relax acceptance
  criteria to make a violation disappear.

Apply `/plan` rules that help this review. Where its plan would be judged, the landed work is
too, by the same passes counted apart, in the ticket, or in the question's evidence where there is
none. Do not start a whole-tree maintenance pass; `/maintain` owns that.
