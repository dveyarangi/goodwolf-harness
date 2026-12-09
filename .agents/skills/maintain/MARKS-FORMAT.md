# Marks format

This shelf owns the format of the maintain mechanism's two records: the marks,
`docs/mechanisms/maintenance.md`, a heading, a line pointing here, and two tables, written only by
`maintain.py --mark`; and a sweep's findings file, [below](#a-sweeps-findings-file).

| mechanism | level | fingerprint | date | outcome |
|---|---|---|---|---|

| mechanism | level | file | fingerprint |
|---|---|---|---|

- The first table: one row per mechanism per level; `level` is `parts` — the doc against the
  parts the mechanism owns — or `output` — its records against its doc, rules file and skill,
  and its doc and skill against the mechanism shape's, the shape's outputs read one mechanism at
  a time in that mechanism's row. `fingerprint` is 64 lowercase hex, of everything the level was
  checked against, and alone decides whether the level is current; `date` is `YYYY-MM-DD`;
  `outcome` is `amended` — the record, to a landed decision — `repaired` — the thing, to the
  record — or `nothing to change`.
- One row of the first table is the tree's, not a mechanism's: `*` at the level `decisions`, its
  `fingerprint` the full lowercase hex of the commit a pass with no person last swept the decisions
  through, written only by `--mark '*' decisions <outcome> <commit> --findings <file>`. It is kept by every mark,
  sorted after every mechanism, has no files in the second table, and in a recipient is the
  recipient's own. `*` takes no other level, and no mechanism takes `decisions`.
- The second table: one row per file a level was checked against, with that file's fingerprint,
  so a level falling due names the files that moved, were added or went. A first-table row with no
  files was written before a mark kept them: it reads, and when due names none.
- A row whose mechanism is no longer declared is dropped at the next mark, with its files. Rows are
  sorted by mechanism, then level, then file.
- Read by `--check` at every pass; a malformed row of either table, or a file kept for a level with
  no row, fails the check and refuses every mark until it is repaired.
- In a recipient the mechanisms that came with core are maintained where core is made: the check
  leaves them out and a mark refuses them.

## A sweep's findings file

What a pass with no person met and what became of each finding, without which the sweep is not
marked: a record of what happened, one per sweep, written after the commit it sweeps through and
committed with the pass's changes before the mark. By convention, which the mark does not check,
it stands in `docs/mechanisms/`, named `sweep-<YYYY-MM-DD>-<the commit swept through, its first
ten hex>.md`.

```
# Sweep through <the commit swept through, its full hex>

- <what was found, against which decision, and where>
  <more of it, each line indented two spaces>
  **outcome** repaired
- <what was found>
  **outcome** told — <whom>
- <what was found>
  **outcome** no drift — <why>
```

- The heading names the commit `--landed` read through, the one the mark is given.
- A finding is an item opening `- ` at the line's start, its other lines indented two spaces;
  blank lines may stand between findings, nothing else. A subagent writes into the file each
  finding it meets, with no outcome where it acted on none; the pass adds what became of each.
- Each finding holds one outcome line, `**outcome**` and one of `repaired`, `told — <whom>`,
  `asked — <which question>` or `no drift — <why>`; `repaired` may go on ` — <more>`.
- A file holding no finding is a sweep that met none.
- `--mark '*' decisions` refuses, writing nothing, where the `--findings` flag or the file is
  missing, or the file lies outside the tree, is not committed as it stands, already stood in the
  commit swept through, or is not UTF-8 — a byte-order mark is read; and, naming each line, where
  it is out of this form, its heading names another commit, or a finding holds no outcome, two, one
  that is not one of the four, or `told`, `asked` or `no drift` with nothing after it. The check
  holds only a finding written into the file; one left out it cannot see.
