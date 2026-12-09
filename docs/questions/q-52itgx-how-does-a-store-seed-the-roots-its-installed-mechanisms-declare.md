# q-52itgx How does a store seed the roots its installed mechanisms declare?

- **record of** what it intends to become
- **part of** q-5wbvz6
- **state** open
- **owner** [01-0040.0060 seeded-roots-come-from-their-mechanisms](../tickets/01-0040.0060-seeded-roots-come-from-their-mechanisms.md)
- **rung** development: load-bearing, self-improvement: a script
- **lean** minted as [01-0040.0060 seeded-roots-come-from-their-mechanisms](../tickets/01-0040.0060-seeded-roots-come-from-their-mechanisms.md), 2026-10-13; its plan answers it
- **asks** the person, 2026-12-09
- **opened** 2026-10-14T00:28:55Z
- **struck** 1, last 2026-12-09T01:18Z

## Where it stands

An empty store is seeded with three roots whose words its own shelf holds, though a root's words
belong to the mechanism that owns it.

Agreed: the store only seeds, into an empty store, the roots the installed mechanisms declare; until
each mechanism declares its own, the shelf keeps all three words, its sentence of ownership a straw
dog *(the user, 2026-10-13,
[q-5wbvz6](q-5wbvz6-what-is-a-projects-product-document-to-the-method-and-which-of-the-methods-mechanisms-keeps-it-and-the.md)
decision 9)*. `product.py` carries a `TODO` bound here for the same.

[01-0040.0060 seeded-roots-come-from-their-mechanisms](../tickets/01-0040.0060-seeded-roots-come-from-their-mechanisms.md),
Ready since 2026-11-20, answers it: a mechanism declares the root it owns in its own words; the seed
writes the declared roots and takes the rest from the shelf, in the shelf's order; the harness
doc's *Relies on* row that names who words the roots moves to the new source; a store holding any
entry has no root reseeded, reworded or removed. The one concrete declaration so far is the
product mechanism's *What is this project for?*.

Planned, 2026-12-09: [the ticket's plan](../rfc/01-0040.0060-seeded-roots-come-from-their-mechanisms.md),
judged twice by a fresh reader, nothing blocking after the second pass. Its one load-bearing
choice, the person's — where a mechanism declares its root:

- **(A) Recommended — in the mechanism's own arrival shelf**: the product shelf gains a `root`
  block with the purpose root's words; the store's shelf keeps the order, its purpose line naming
  that shelf (`from .agents/skills/product/PRODUCT-ARRIVAL.md`), the other two keeping their
  words. An arrival shelf is already what a mechanism puts into a fresh tree; the doc stays the
  instruction's why; the store owns both blocks' grammar.
- **(B) — in the mechanism's doc, as a header part** (`- **root** …`), the store's shelf naming
  the slug: the doc becomes machine input for words a session meets, and every mechanism doc may
  carry a new part.
- Not a constant in the mechanism's script: the store would import `product.py`, which imports it.

Under either, a named declaration that is missing is refused as a damaged tree, never read as a
mechanism not installed, since a store seeded short cannot be reseeded.

Next: on the person's choice, the build — its second stage in one commit with the install's ship
check in `harness.py`, which waits on the session holding that file releasing it, and the product
shelf's wordings asked of the Продукт session.

Evidence: [q-52itgx](evidence/q-52itgx.md)
