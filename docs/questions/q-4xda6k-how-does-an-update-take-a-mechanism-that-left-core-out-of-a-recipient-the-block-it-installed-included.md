# q-4xda6k How does an update take a mechanism that left core out of a recipient, the block it installed included?

- **record of** what it intends to become
- **part of** q-t5vmk3
- **state** open
- **rung** development: a product slice, self-improvement: a rule
- **opened** 2026-11-16T15:06:15Z
- **struck** 0, last 2026-11-16T15:06Z

## Where it stands

Where a later ref no longer ships a mechanism that has a rules file — removed from core, or
declared `local` after it shipped — an update deletes the mechanism's files in a recipient and
leaves the block it installed in a core skill. The comparison takes that block for the recipient's
own, since its rules file stood in the tree and the new ref does not ship it; the gates then fail,
the ref's on the skill that differs and the injector's on a block nothing owns, with no refusal and
the tree already written (evidence: *What was found — 2026-11-16*). It is older than
[01-0010.0260 a-projects-own-mechanism-is-told-from-a-shipped-one](../tickets/done/01-0010.0260-a-projects-own-mechanism-is-told-from-a-shipped-one.md),
whose judge found it.

Agreed: nothing yet. Meanwhile the mechanism format says a mechanism is declared `local` before it
first ships, never after, and the harness doc names the defect under *Not yet at the shape*; both
are straw dogs bound to this question.

Proposed, as ways seen, none chosen: tell such a block by the earlier ref having shipped its rules
file, and take it out with the files; or refuse the update and say which block to retract first.

Open: which way. A neighbour,
[q-qzeuf3](q-qzeuf3-what-does-removing-one-mechanism-take-out-of-a-tree-and-what-does-the-removing.md),
asks what removing one mechanism takes out of a tree.

Next: the person chooses the way, a decision at the rung of a product slice; nothing is built until
then.

Evidence: [q-4xda6k](evidence/q-4xda6k.md)
