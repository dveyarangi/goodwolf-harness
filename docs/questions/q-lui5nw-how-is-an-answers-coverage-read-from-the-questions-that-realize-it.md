# q-lui5nw How is an answer's coverage read from the questions that realize it?

- **record of** what happened
- **part of** q-5wbvz6
- **state** closed:decided
- **owner** [01-0040.0010 an-answers-coverage-is-read-from-the-questions-that-realize-it](../tickets/done/01-0040.0010-an-answers-coverage-is-read-from-the-questions-that-realize-it.md)
- **answer** [the product mechanism](../../.agents/mechanisms/product/product.md), the trace link in [the questions skill](../../.agents/skills/questions/SKILL.md), built by [01-0040.0010 an-answers-coverage-is-read-from-the-questions-that-realize-it](../tickets/done/01-0040.0010-an-answers-coverage-is-read-from-the-questions-that-realize-it.md) — the user, 2026-10-13
- **lean** minted as [01-0040.0010 an-answers-coverage-is-read-from-the-questions-that-realize-it](../tickets/done/01-0040.0010-an-answers-coverage-is-read-from-the-questions-that-realize-it.md), 2026-10-13; answered by its RFC
- **opened** 2026-10-13T12:44:49Z
- **struck** 0, last 2026-10-12T23:58Z

## Decisions

1. **A trace link names its answer by id and name** *(the user, 2026-10-13)*: `A7 "<the answer's
   name>"`, the name its row's bold lead word for word, as a ticket is named by id and slug — a bare
   id says nothing to a reader without the whole document. The id is what coverage matches; a name
   that no longer matches its row is drift, reported by the product check. → [the product format](../../.agents/skills/product/PRODUCT-FORMAT.md),
   [the questions skill](../../.agents/skills/questions/SKILL.md)
2. **Only open and decided questions realize** *(settled at the plan, 2026-10-13, reversible since
   coverage is never stored)*: deferred counts as open; a question closed pruned, moot, merged or
   superseded built nothing and realizes nothing. → [product.py](../../.agents/scripts/gw/product.py)
