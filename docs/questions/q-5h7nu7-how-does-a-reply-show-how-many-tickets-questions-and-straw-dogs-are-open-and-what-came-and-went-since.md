# q-5h7nu7 How does a reply show how many tickets, questions and straw dogs are open, and what came and went since the last turn?

- **record of** what happened
- **part of** q-6kx3m2
- **state** closed:decided
- **owner** [01-0011.0110.0020.0010 a-reply-counts-what-is-open](../tickets/done/01-0011.0110.0020.0010-a-reply-counts-what-is-open.md)
- **answer** [the questions mechanism](../../.agents/mechanisms/questions/questions.md) — the window ends with the counters, the reply copies them after the commits; the user, 2026-10-12
- **opened** 2026-10-12T06:12:01Z
- **struck** 0, last 2026-10-12T06:11Z

## Decisions

- A row of three counters, each with its icon: `🎫` open tickets, `❓` open questions, `🐕` straw
  dogs, each written `<total> (+<came>/−<went>)`, came and went counted by name, not by the
  difference of totals *(the user, 2026-10-12)*. → [the questions mechanism](../../.agents/mechanisms/questions/questions.md)
- The base is the tree, every session's moves included, if that does not slow the turn *(the
  user, 2026-10-12)*. Measured the same day: a separate listing of the straw dogs takes about
  1.2–1.6 s of work on a loaded machine, the store and the tickets almost nothing. → [the questions mechanism](../../.agents/mechanisms/questions/questions.md)
- The window's hook counts, not the agent *(the user, 2026-10-12)*. → [the questions mechanism](../../.agents/mechanisms/questions/questions.md)
- The row stands above the head table, after the commits *(the user, 2026-10-12)*. → [the entry file](../../AGENTS.md)
  — overturned by [q-u3466q how-many-tokens-does-the-replys-form-cost](q-u3466q-how-many-tokens-does-the-replys-form-cost-the-rules-every-session-reads-and-what-each-reply-prints-and.md)
  decision 4, 2026-12-04, as to the head table: it went with its rows; the row still follows the
  commits, as debugging's D3 · a reply shows its machinery gives it
- The hook counts at the turn's start: the row shows what moved since this session's previous
  window, the previous turn's own work and its neighbours' included; this turn's own moves show
  in the next reply *(the user, 2026-10-12, over a call at the turn's end costing 1–2 s)*. → [the questions mechanism](../../.agents/mechanisms/questions/questions.md)

Evidence: [q-5h7nu7](evidence/q-5h7nu7.md)
