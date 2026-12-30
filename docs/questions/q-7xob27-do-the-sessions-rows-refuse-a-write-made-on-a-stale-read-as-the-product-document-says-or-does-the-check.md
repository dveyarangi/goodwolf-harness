# q-7xob27 Do the sessions' rows refuse a write made on a stale read, as the product document says, or does the check show two sessions that took one unit?

- **record of** what it intends to become
- **part of** q-zxnc6y
- **state** open
- **role** Лесник
- **rung** development: load-bearing, self-improvement: the method
- **lean** 2026-12-30: a hold and a name read the rows again after their write and give way where another running session has the same; nothing else is built, no double hold having been seen
- **opened** 2026-12-30T10:36:55Z
- **struck** 0, last 2026-12-30T10:36Z

## Where it stands

The product document says of A42 *no session overwrites another* that the question store and the
sessions' rows refuse a write made on a stale read. The store does: a call reads each entry again
before it writes and refuses one that moved. The rows do not. `write_row` in
[sessions.py](../../.agents/scripts/gw/sessions.py) replaces a row whatever it holds by then, and
`hold` and `take_name` read every row, then write their own, so two sessions can take one unit, or
one name, in the same moment. Found by an outside audit and checked in the code by the session
Философ, then here, 2026-12-30.

What stands instead: nothing is locked *(the user, 2026-10-11)*, each session has a file of its own,
and `sessions.py --check` shows a unit held by two as a finding and a name on two rows as a fault. No
double hold is on record, and the race was reproduced by nobody.

Two ways:

1. A hold and a name read the rows once more after their write, and one that finds another running
   session with the same takes its own back and is refused. Both may give way at once, which costs a
   second call and never leaves two holders. A few lines and their tests; the recommendation.
2. The rows stay as they are, and A42 says of them what they do: replaced whole, a double hold shown
   by the check.

Open: which of the two; A42's words, which the session Продукт keeps, follow it.
