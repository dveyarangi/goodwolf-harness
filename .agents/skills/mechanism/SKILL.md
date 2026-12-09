---
name: mechanism
description: >-
  Method is mechanism work: use before changing how the work is done here — a
  skill, a check, a record, the loop itself — before building or amending a
  mechanism, and before changing a rule inside an `<installed>` block, whose
  home is its mechanism's rules file. Not for what the project produces.
---

Mechanism: mechanism-shape

# Build and amend mechanisms

A rule carrying a name and date is that person's to amend.

## Is it a mechanism

Test: does other work rely on this as a source of instruction or behavior *about how
to work*? Then it is a mechanism and owes a declaration. What the project produces is not one,
however much depends on it.

**A level is kept by the level below** *(the user, 2026-12-02)*. A mechanism serves the work
beneath it — the project's work, or another mechanism's — and is kept only while that work gets
better by it. Name at inception what would show that; when nothing does, retire it.

A skill that acts on no record of the mechanism is not its own *(the user, 2026-10-10)*.

## Three homes, and the chain

| home | holds | reaches a session |
|---|---|---|
| `AGENTS.md` | meta-principles, and a mechanism's rules only as installed blocks | at start, every session |
| `.agents/skills/<name>/` | the act, and every rule read *in the work it governs* | when the skill is invoked |
| `.agents/mechanisms/<slug>/` | why the instruction is what it is: parts, moments, and the mechanism's rules in their single home | when installing, amending or debugging |

What a skill's act needs — a call, a refusal and what to do at it, a script's name — is
instruction and stays in the skill; the doc takes only what informs.

> The doc is the instruction's *why*. The evidence is the doc's *why*.
> *(the user, 2026-09-06)*

A skill's `EVIDENCE.md` predating its declaration is an unsorted mixture: doc material to the
doc, the doc's own why to the evidence.

The directory, the doc's sections, the kinds of a moment's absent instruction, a mechanism's
outputs and what a script parses are [MECHANISM-FORMAT.md](./MECHANISM-FORMAT.md)'s; restate none
of it here.

## Moments

Every moment carries an instruction or a stated kind of absence, with a clause saying why. The
verdict is per moment, never per mechanism.

## Rules, injection and retraction

A rule lives in one file, `<slug>.rules.md` in the mechanism's own directory, and reaches anyone
only as a block the core installer writes into its targets — one generic installer, never a
per-mechanism one. Author a rule in the skill's body when only that skill's act reads it. Put a
rule that two occasions read in the rules file and install it everywhere it is read, the owner's
own skill included *(the user, 2026-09-20)*.

The installer is `inject_rules.py`: `<slug> --install`, with `--overwrite` when the source has
moved; `<slug> --retract`; `--check` over the tree, in the verification set. An install also takes
the source's block out of a file it no longer names. A block that differs from its rules file is
refused: a hand-edited block is drift, never a second opinion — carry its change to the rules file
before `--overwrite` replaces it. Grammar and block form:
[MECHANISM-FORMAT.md](./MECHANISM-FORMAT.md#the-rules-file).

**A sentence about another mechanism is that mechanism's** *(the user, 2026-09-07)*: what shapes
how mechanisms are built around it is a rule in its rules file, installed here, never authored
here.

## Mechanical by construction

A mechanism is designed from inception for mechanical derivation, checking and repair: its
identity, governing sources, dependencies and record contracts are explicit enough for a script
to enumerate what a change affects. Anything that can be maintained mechanically is; a missing
script is written as part of the repair; archived records are not exempt *(the user,
2026-09-05)*.

## What it produces

**Everything a mechanism produces is read by someone, or the doc says why nobody does**
*(the user, 2026-09-07)* — what it emits as well as what it ships.

## Records

A mechanism with records declares what a record is in a format file beside its instruction file,
or in the skill itself where the format is small; never in the doc *(the user, 2026-09-07)*.

<installed by="mechanism-shape">
**R1** Check a record-bearing mechanism's records with its maintainer script — format never
content, live rows only. Where the script is missing, write it: that is the maintenance.

**R4** Render an index on request; never commit one beside its records. A file listing what other
files each say for themselves is an index, whatever it is called — an allowlist, a register,
a manifest — and each entry belongs at its authored home, wrapped there if provisional.

**R5** Before writing a rule into AGENTS.md, find the mechanism whose work it governs. Land a
mechanism's rule in AGENTS.md only as an installed block from its rules file. While the
mechanism is undeclared, write the rule by hand and wrap it as a straw dog bound to the question
of what the mechanism owns, as you write it.

**R6** A skill is an instruction file of exactly one mechanism and opens its body with
`Mechanism: <slug>`. Every skill is owned: one no mechanism names yet opens it with `Mechanism:`
then `not yet`, wrapped as a straw dog bound to the question of what the skill owns. A script,
test or hook a mechanism owns opens with `Mechanism: <slug>` in a comment of its language —
after `#`, `//`, `--` or `;` — after a shebang where there is one. Write the line as you add
the file; no list holds it.

**R8** Name no skill of a mechanism whose state is `installed` in another skill's own text: what it asks
of that skill reaches it as an installed block from its rules file.
</installed>

## Incept

1. **`/align` first**, on what the mechanism is: its moments, its
   authority, its record shape, its index, the tier of each part, what retires it.
2. Write the doc to [MECHANISM-FORMAT.md](./MECHANISM-FORMAT.md), naming the parts it
   owns and the parts it relies on with their owners, and its own owner — `local` unless it
   is core's to ship; and its rules file, installed before `mechanisms.py --check` reads the doc.
3. **Write the check before the thing it checks**, watching every diagnostic fail in
   both polarities.
4. **Run it over what already exists** and record the count of prior violations — or
   state that there was no prior corpus, rather than a manufactured zero.
5. **Name what would show it working, graded by someone who did not build it.**
   Pre-register it so a later session can answer without asking what was meant.

**Absence is not clearance**: a clean run means nothing was caught, never that the tree
obeys.

<installed by="maintain">
**M1** Name what `/maintain` must do for this mechanism — a maintainer script to run, records to
re-check when its surfaces move — as rules in its rules file targeting `/maintain`. Nothing is
written into `/maintain` by hand.
</installed>

## Amend and retire

Editing a skill that is an instruction file is amending its mechanism — run the steps
still live, aligning again when the shape itself moves. Amend a rule in its rules file, then
install it with overwrite; the block in a target is never the place.

Retiring runs `--retract` first, then removes the mechanism's parts and its directory, its
own trigger among them. `--retract` cannot remove the always-on mechanism: it is the tool that
retracts the others and owns the shared parts no uninstall may remove.

## Siblings

- [`/skill-up`](../skill-up/SKILL.md) writes a skill's text; this governs the system it
  belongs to. Both apply when a skill is an instruction file.

<installed by="local">
**L10** What the harness ships names under `docs/` only where a mechanism keeps a kind of record — the
directory, or the one file that is a record — never a record inside one; a question only as a
straw dog's binding or a `TODO q-N`; a ticket never.
</installed>
