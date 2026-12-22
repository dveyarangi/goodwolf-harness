# q-to5gbg Does the product check hold the answers table's header to the format - causes second, waits on last - where it now reads the columns by position alone?

- **record of** what happened
- **part of** q-5wbvz6
- **state** closed:decided
- **answer** [.agents/mechanisms/product/product.md](../../.agents/mechanisms/product/product.md) — the user, 2026-12-23
- **rung** development: a feature
- **opened** 2026-12-20T04:12:36Z
- **struck** 1, last 2026-12-22T22:50Z

## Where it stands

Until 2026-12-23 `product.py` read the answers table by position and matched no word of its
header: the first column was the answer, the second was skipped as causes, the last was *waits
on*, and what stood between the second and the last was checked as a pain or goal column. Found by the maintenance pass
of 2026-12-20, in its [sweep](../mechanisms/sweep-2026-12-20-224b86b9b9.md), as the format's
silence on the causes column's place; the format says it since that day.

What the check did then with a header that departs, tried on documents in memory by one who wrote
neither the check nor the format, 2026-12-20:

- no causes column: passes, and the pain column standing second is read as causes, its header held
  to nothing; an unbuilt answer serving only that pain is listed nowhere by `--tickets`, read from
  the code and not run;
- causes anywhere but second: fails, with a note that names *causes* as no pain or goal and says
  nothing of the order;
- causes after *waits on*: the causes cell is also read as *waits on*, and the answer counts as
  undecided.

Proposed, and shown to the person before it was built: the check fails a header whose first cell
is not *answer*, whose second is not *causes* or whose last is not *waits on*, the note naming the
cell and what the format puts there. Weighed beside it: nothing more than the format's line, which
leaves the one silent case, a table written without causes, to the writer's reading of the format.

**Decided** by the person, 2026-12-23: «Да, пусть проверка отказывает».

**Built**, 2026-12-23, in `product.py`, its tests and the mechanism doc's list of what fails. Each of
the three fixed columns headed by another word fails with a note on the header's line that names
the column, the word found and the word the format puts there; a column that is absent is said to
be absent. Capitals are let be: what is guarded is a column out of its place. Under a header that
departs nothing read through its columns is said — the pain and goal columns, what a row waits on,
a decided answer nothing realizes, a purpose question no row names — since each would be said of
cells read as what they are not; they are said once the header is in its form. The three
departures tried on 2026-12-20 each fail now, with one note for a causes column missing or out of
its place and two for one standing after *waits on*.

Judged by one who built none of it and was not told what the builder thought: pass with findings.
Mended from them: the two findings of what is missing were still drawn from the misread cells;
the comment and the doc said less than the code did; one branch and the breadth of what waits had
no test. Left as they are, and true: a table with no header row is refused three times over, its
first line's cells quoted as headers; a header word in emphasis, or in another language, is
refused, the format showing it plain; `--coverage` and `--tickets` still read by position, and
under a departing header show what the check has by then refused. No product document on this
machine starts failing: of 53 read, 51 are in the form, and the two that are not are October
copies of core's own in an update's staging folder.
