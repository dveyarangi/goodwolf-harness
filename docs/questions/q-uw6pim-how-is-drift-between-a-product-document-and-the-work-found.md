# q-uw6pim How is drift between a product document and the work found?

- **record of** what happened
- **part of** q-5wbvz6
- **state** closed:decided
- **owner** [01-0040.0020 drift-between-the-document-and-the-work-is-found](../tickets/done/01-0040.0020-drift-between-the-document-and-the-work-is-found.md)
- **answer** [the product mechanism](../../.agents/mechanisms/product/product.md) and [product.py](../../.agents/scripts/gw/product.py), built by [01-0040.0020 drift-between-the-document-and-the-work-is-found](../tickets/done/01-0040.0020-drift-between-the-document-and-the-work-is-found.md) — the user, 2026-10-13
- **lean** minted as [01-0040.0020 drift-between-the-document-and-the-work-is-found](../tickets/done/01-0040.0020-drift-between-the-document-and-the-work-is-found.md), 2026-10-13; answered by its RFC
- **opened** 2026-10-13T12:44:50Z
- **struck** 1, last 2026-10-13T13:02Z

## Decisions

1. **The roots are found by their seeded words** *(the user, 2026-10-13)*: every tree that took
   the method carries the three seeded roots, and this tree takes them too, under
   [q-2ydspq](q-2ydspq-how-does-this-trees-store-take-the-three-seeded-roots.md);
   so no record names a purpose root, and the check reads the purpose root and the structure root
   by their words. → [the product mechanism](../../.agents/mechanisms/product/product.md)
2. **A link is asked of every open question under the structure root** *(the user, 2026-10-13)*:
   one with none, and no statement that it is derived, is an orphan; a closed question is history
   and is not asked. → [the product mechanism](../../.agents/mechanisms/product/product.md)
3. **What is broken fails the check; what is missing is reported** *(the user, 2026-10-13)*: a
   link naming no answer, a link quoting a name its answer no longer has, a row bound outside the
   purpose root, and an undecided row with no binding are diagnostics; an orphan, an unrealized
   answer and a purpose question no row names are findings, which never fail it. The check joins
   the verification set once this tree's document carries its ids. → [the product mechanism](../../.agents/mechanisms/product/product.md),
   [product.py](../../.agents/scripts/gw/product.py)
