# Evidence of q-b6pwxy

- **record of** what happened

## Carried from [q-uo7kbk](../q-uo7kbk-how-is-a-landed-amendment-noticed-when-a-later-rewrite-silently-undoes-it.md) — 2026-11-25

It asked how a landed amendment is noticed when a later rewrite silently undoes it: nothing tells a
rewording that preserved an amendment from one that undid it, and a recorded failure replayed against the
current rule would. From the register's reading of 2026-10-09 ([inventory](../../research/harness-answers-inventory-2026-10-09.md), section F, B76),
entries quoting rule text since reworded, by the numbers the register then bore: 22, *never a rule's id*,
gone at v49; 16, the hook line, replaced; 14, a straw dog, rebound. Whether 22 has regressed was to be judged.
Merged here on the user's word, 2026-11-25: "принимаю решения по вопросам".

## What 01-0019.0050 found on planning — 2026-12-09

Read on taking up [01-0019.0050 an-amendment-runs-on-the-skills-it-touches](../../tickets/01-0019.0050-an-amendment-runs-on-the-skills-it-touches.md)
for planning, before anything was written:

- `docs/cases` holds 218 cases. None names a skill, and none is marked as a keep case, a near-miss
  or a bias case. 217 are fix cases extracted from the rule-failure register by
  [01-0019.0090 historical-failures-carry-source-grounded-cases](../../tickets/done/01-0019.0090-historical-failures-carry-source-grounded-cases.md).
  The tree holds no keep case at all.
- `.agents/scripts/gw/amendment.py` runs one case in the combined form, both instruction versions
  inside the case. One case of the 218 has that form. Under [q-j5s7gp](../q-j5s7gp-how-is-a-recorded-rule-failure-replayed-as-a-test-against-the-amended-rule.md)
  decision 12 the instruction versions belong to the experiment, not the case. The script's TODO
  says the split is not built, and [01-0019.0040 a-noticed-failure-leaves-a-case](../../tickets/01-0019.0040-a-noticed-failure-leaves-a-case.md)
  is the slice that carries it. 01-0019.0050 names no dependency on it.
- The targets are readable: the mechanisms' rules files name 74 `target` lines between them, so
  the skills an installed rule lands in can be read today.

So the subset can be read, but there is nothing in it to run. Two choices shape the slice and are
not settled by the accepted shape:
- what a keep case is, and how a case names the skills it belongs to;
- what "the standing text unchanged" covers for reuse: the whole staged text, or the part a case
  loads.
