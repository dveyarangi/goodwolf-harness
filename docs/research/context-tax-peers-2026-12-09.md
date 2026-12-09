# Context tax of peer harnesses, measured again, 2026-12-09

**Kind:** evidence — a dated measurement. What a session pays in context before the person's
first message under Claude Code, for this harness and seven peers, fresh and once in use; it
measures again the session-start table of
[context-tax-peers-2026-10-11](context-tax-peers-2026-10-11.md), whose per-step section it does
not redo.

**Why again.** The person doubted the October figures, 2026-12-09. Two faults were known: tokens
were characters ÷ 4, and the peers were counted only before their first use, what they write into a
project later left out.

**Method.** No real tokenizer was reachable — no API key, the headless CLI's sign-in expired — so
tokens are a calibrated estimate: characters ÷ 3.3, fitted on Claude Code's own `/context` count in
this tree the same day (8.8K tokens for 29,089 characters of memory files), beside the ÷ 4 of
October. The ratio was fitted on this harness's text and is applied to the peers' on assumption.
*Descriptions* are `name: description` from each skill's, command's and subagent's frontmatter; a
skill marked `disable-model-invocation: true` is not in context, per Claude Code's skills
documentation. Peers were shallow-cloned at their default branch and read; no peer's installer or
code was run. This harness was installed by its own installer into an empty repository at
4d5cacf7, its hooks run there with a synthetic payload; *in use* is this tree. *Adds once in use*
is what a tool writes into the project later, measured from its shipped template as a floor or a
worked example, never a real project's. Gathered by a delegated agent; its report named the file each cell rests on, in the clones, and
was not kept in the tree.

Each cell: tokens at ÷ 3.3 / at ÷ 4.

| tool | at install | descriptions | session-start hook | **before 1st message, fresh** | adds once in use | **before 1st message, in use** | per message | source |
|---|---|---|---|---|---|---|---|---|
| **this harness** | 6,976 / 5,755 (`AGENTS.md`) | 1,889 / 1,558 (26 skills) | 348 / 287 | **9,212 / 7,600** | +8,498 / +7,011 (its own rules and local rules grown, the wake) | **17,710 / 14,611** | 123 / 102 unchanged; 3,540 / 2,920 when the window moves | this tree, 4d5cacf7 |
| **GSD Core** | 0 | 4,270 / 3,522 (73 skills, 36 agents) | 0 | **4,270 / 3,522** | ≥ 544 / 449 (generated `.claude/CLAUDE.md`, floor; project-sized) | **≥ 4,814 / 3,971** | 0 | open-gsd/gsd-core 4ca72e7, 1.24.0 |
| **BMAD-METHOD** | 0 | 2,690 / 2,219 (core tools and method) | 0 | **2,690 / 2,219** | ≈ 454 / 374 (context block, worked example) | **≈ 3,143 / 2,593** | 0 | bmad-code-org/BMAD-METHOD 5b9138e, 7.2.1 |
| **superpowers** | 0 | 806 / 665 (15 skills) | 1,032 / 851 | **1,838 / 1,516** | 0 | **1,838 / 1,516** | 0 | obra/superpowers 22f0b46, 7.0.2 |
| **spec-kit** | 0 | 351 / 290 (9 skills) | 0 | **351 / 290** | 0 by default | **351 / 290** | 0 | github/spec-kit 8a8c831 |
| **beads** | 869 / 717 (CLAUDE.md section) | 0 | 1,848 / 1,525 (`bd prime`) | **2,718 / 2,242** | stored memories, unbounded, not sized | **≥ 2,718 / 2,242** | 0 | gastownhall/beads b9fabb2, 1.3.4 |
| **Matt Pocock's skills** | 0 | 692 / 571 (11 of 27 listed) | 0 | **692 / 571** | 101 / 84 (setup block) | **793 / 654** | 0 | mattpocock/skills 1fffdf0, plugin 1.3.2 |
| **OpenSpec** | 0 | 653 / 538 (core profile, 7 skills) | 0 | **653 / 538** | 0 | **653 / 538** | 0 | Fission-AI/OpenSpec 4c2da48, 2.3.0 |

## Reading it

- Fresh, this harness starts at about 9,200 tokens; the peers at 350–4,300, GSD the largest on its
  subagent roster. Three quarters of the harness's start is the entry file.
- In use the gap does not close: the peers add little before the first message — a project-sized
  generated file in GSD, memories that grow without a cap in beads — while this tree's own start
  is about 17,700, its entry file and the wake.
- It is still the only one of the eight that injects on every message.
- What the context buys is measured nowhere here, for any of the eight; nor what each step reads,
  where October found this harness mid-pack over a whole ring.
- Claude Code's own system prompt and tools, the same for all eight, weigh more than any of them.

## What October got wrong

Besides the two faults above: this harness's own session-start hook was left out of its total,
while superpowers' and beads' were counted in theirs; its descriptions were undercounted, 2,458
characters where its own commit holds 4,808 by this method; skills not listed to the model were
counted for Pocock's; an `AGENTS.md` block was counted as loaded under Claude Code, which reads it
only through an `@AGENTS.md` import. Its direction holds: the harness starts heavier, and the gap
has grown since, its entry file from 16,812 characters to 23,009 fresh and 28,638 in this tree.

Moved since October: beads to gastownhall/beads; GSD's default branch is `next`.
