# Question format

This shelf owns the shape of the store's records: an entry and its body.

## An entry

One file in `docs/questions/`, named `<id>-<slug>.md`, the slug made by the script from the
question's words as it was opened — so phrase a question short — and kept for good: a reword
changes the title alone. Tier 2: read by the script, and by a person through the questions skill.
It stays where it is, closed or not, and is never deleted.

```md
# q-7f3k2a Which package manager do we use?

- **record of** what happened
- **part of** q-m4x2pq
- **depends on** q-c3vn5h, q-r2zt6k
- **state** closed:decided, suspect
- **role** Storage
- **owner** [01-0090.0030 the-outcome-it-names](../tickets/01-0090.0030-the-outcome-it-names.md)
- **answer** [the ADR](../adr/0009-the-decision-it-records.md) — the user, 2026-09-28
- **realizes** A7 "The question store"
- **rung** development: load-bearing
- **lean** the flat directory, for insertion cost
- **opened** 2026-09-27T08:14:03Z
- **struck** 2, last 2026-10-02T19:40Z

## Where it stands

…
```

**The parts** are the script's to write, never a hand's. Every part but **state** is optional, and
a closed entry carries its **answer**. **realizes** is the trace link, kept as written and never
resolved; a question without one carries its nearest ancestor's. **role** is the role that answers
for the question, one the tree's table of roles names, written only where it differs from the
parent's; `none` where the parent has a role and the question has none. **rung** is the question's
highest rung on each ladder it touches, `<ladder>: <rung>`, comma-separated, each ladder once; the
rungs' names and order are each ladder's. <straw-dog question="q-wraf5s">**asks** is `the person, <date>`</straw-dog>: an open question
waiting on the person's decision, shown by every wake until it is answered or its wait is
sent at a cut where nothing else waits on it (S12 a part cut for a session takes what the others carry for it); a close refuses while it
stands, save a merge or a supersession, which carries it to its open target. **opened** is the
second the question was opened; siblings stand in its order. The state is `open` or
`closed:<kind>`, with `, suspect` after it at most.

**The id never changes**: `q-` and six characters of lowercase base32, a letter and a digit among
them, given when the question opens. Its place is its **part of** alone.

## The body

It follows the parts after one blank line, written by hand with the edit tools; the script keeps it
as it found it. A line in it shaped like a part is not one. It stands in two files. The entry holds,
in this order, and nothing else:

- `## Where it stands` — the question as it stands, for a reader arriving cold: the problem, the
  shape agreed so far, told from what is only proposed, what is open, and last the next step and
  what waits on the person. Rewritten whole whenever a decision lands; it holds no history. A
  question a ticket answers — the one its `Answers` names — carries it; a child the same ticket
  owns needs none: the answered question's `Where it stands` holds it.
- `## Decisions` — a decision with nowhere to land yet is an item, `- ` or `N. `, and takes
  `→ <link>` to its home when it lands. A decision that refused an alternative names it and why,
  after `Not:`. Prose between the items and a fenced block hold no decision.
- Last, where it has evidence, the line `Evidence: [<id>](evidence/<id>.md)`.

`docs/questions/evidence/<id>.md` holds the dated evidence — the case, a discovery's material, an
impact, an argument — each under its own heading with its date, appended and never rewritten. It
opens with `# Evidence of <id>` and `- **record of** what happened`. One section is a
script's: `passes.py` writes and reads `## Judge's passes`, where landed work has no ticket: its
lines are dated, its heading is not, and `tickets.py --check` refuses a line in a pass's form anywhere
else in the file. What the entry says on the strength of a piece names its heading.

