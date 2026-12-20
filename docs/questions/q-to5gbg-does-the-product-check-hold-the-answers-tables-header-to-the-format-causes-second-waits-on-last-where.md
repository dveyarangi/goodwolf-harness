# q-to5gbg Does the product check hold the answers table's header to the format - causes second, waits on last - where it now reads the columns by position alone?

- **record of** what it intends to become
- **part of** q-5wbvz6
- **state** open
- **rung** development: a feature
- **asks** the person, 2026-12-20
- **opened** 2026-12-20T04:12:36Z
- **struck** 0, last 2026-12-20T04:12Z

## Where it stands

`product.py` reads the answers table by position and matches no word of its header: the first
column is the answer, the second is skipped as causes, the last is *waits on*, and what stands
between the second and the last is checked as a pain or goal column. Found by the maintenance pass
of 2026-12-20, in its [sweep](../mechanisms/sweep-2026-12-20-224b86b9b9.md), as the format's
silence on the causes column's place; the format says it since that day.

What the check does with a header that departs, tried on documents in memory by one who wrote
neither the check nor the format, 2026-12-20:

- no causes column: passes, and the pain column standing second is read as causes, its header held
  to nothing; an unbuilt answer serving only that pain is listed nowhere by `--tickets`, read from
  the code and not run;
- causes anywhere but second: fails, with a note that names *causes* as no pain or goal and says
  nothing of the order;
- causes after *waits on*: the causes cell is also read as *waits on*, and the answer counts as
  undecided.

Proposed, and shown to the person before it is built: the check fails a header whose first cell is
not *answer*, whose second is not *causes* or whose last is not *waits on*, the note naming the
cell and what the format puts there. One row more in the mechanism doc's list of what is broken,
one test for each departure. Weighed beside it: nothing more than the format's line, which leaves
the one silent case, a table written without causes, to the writer's reading of the format.
