# Was the skill an act needs in the session's context — the second reading, 2026-12-30

- **record of** what happened

The reading [q-b4um7c](../../questions/q-b4um7c-do-sessions-load-the-skill-their-act-needs-counted-from-the-hosts-transcripts-before-and-after-a-change.md)
"Do sessions load the skill their act needs, counted from the hosts transcripts before and after a
change to the method?" asks for after the change, sent to the session Метод by the person
*(2026-12-30, through the session Хранитель: "передавай методу про замер")*. Evidence, not a
decision. Read by the script of [the first reading](../skill-use-2026-11-25/REPORT.md),
[skill_use.py](../skill-use-2026-11-25/skill_use.py), unchanged, over Claude Code's transcripts of
this tree in 15 seconds, calling no model; every row stands in [rows.csv](rows.csv). What is
counted, and the five states, are the first reading's.

## What could be read

- **Six days, 2026-12-25 to 2026-12-30.** The transcripts' folder holds 77 files where the first
  reading found 310, none changed before 2026-12-24. Seven of them open with the host's note that
  the chat's log was deleted on 2026-12-23 and rebuilt on 2026-12-24 from what the app still held
  — "Command outputs are missing, a tool call is shown by its name alone, and the times are not
  the real ones". A skill's load cannot be seen in a rebuilt stretch, so no row before 2026-12-25
  is stood on: 361 of the 553 rows in the file, the 284 dated before 2026-11-25 among them.
- **The first reading cannot be taken again**: its transcripts are gone, and its
  [rows](../skill-use-2026-11-25/rows.csv) are what remains of them.
- **The change in between.** The roles of this tree's standing sessions stand as a table from
  2026-12-25 (L13, commit 11a4e2ab), nine sessions working by it. The sessions did not become
  short: each role is one long conversation, compacted many times.

## The reading: 2026-12-25 to 2026-12-30

192 rows in 15 transcripts.

| act | skill | rows | invoked in the turn | invoked earlier, no compaction between | carried across a compaction | its file read, not invoked | neither |
|---|---|---|---|---|---|---|---|
| an instruction file edited | `/skill-up` | 2 | 0 (0 %) | 0 (0 %) | 2 (100 %) | 0 (0 %) | 0 (0 %) |
| a rule's frame drawn in a reply | `/skill-up` | 34 | 1 (3 %) | 1 (3 %) | 24 (71 %) | 6 (18 %) | 2 (6 %) |
| a commit made | `/commit` | 116 | 3 (3 %) | 0 (0 %) | 64 (55 %) | 4 (3 %) | 45 (39 %) |
| the product document edited | `/product` | 1 | 0 (0 %) | 0 (0 %) | 0 (0 %) | 0 (0 %) | 1 (100 %) |

No ticket, plan or edge record was written new by the host's tools in the six days.

Beside the first reading's lines from 2026-11-01:

| | first, 2026-11-01 to 11-24 | second, 2026-12-25 to 12-30 |
|---|---|---|
| a rule written or proposed, rows | 84 | 36 |
| — the skill not invoked: its file read, or neither | 2 (2 %) | 8 (22 %) |
| — a load carried across a compaction | 38 (45 %) | 26 (72 %) |
| a commit made, rows | 257 | 116 |
| — `/commit` not invoked: its file read, or neither | 226 (88 %) | 49 (42 %) |
| — a load carried across a compaction | 0 (0 %) | 64 (55 %) |

- **All eight rule rows without the skill are one session's — Метод's, the one that took this
  reading.** It never invoked `/skill-up`: it printed the skill's file through the shell and
  drew six frames after that; two more it drew after a compaction had taken the printed file out
  of its context. The host carries an invoked skill across a compaction and a printed
  file not at all.
- **In every other session the skill was in context**, 28 rows, 26 of them as a load carried
  across a compaction: ten compactions old or more in 17 rows of 2 transcripts, four to nine in 5
  of 2, two or three in 2 of 2, one in 2 of 2. A carried load is the skill's text put back whole by
  the host after the summary: in the taker's own log `/commit` and `/recall` return at their
  files' length after each of ten compactions. What is old in it is the invocation, not the text;
  the host's documentation gives it a budget, the most recently invoked skills first, so one
  invoked long ago among many may be dropped — and is then counted here as absent, not carried.
  The first reading named this load — "the skill in context, read long before" — as what the
  keeper's two slips happened under.
- **A commit** is made with `/commit` in context more than half the time where it was one time in
  eight, all of it carried; the 45 rows with neither are 4 standing sessions' and 2 short ones'.
- **Instruction files written through the shell**, found by a pattern's guess and kept out of the
  tables as in the first reading: 39 rows, 30 with the skill invoked or carried, 4 with its file
  read and 3 with neither in Метод's session, 2 with neither in the nightly pass's. Edits by the
  host's tools fell from 26 rows to 2; the shell is now how an instruction file is written, and
  the script sees that only by guess.

## Checked once, by its taker

Not judged by another reader. The taker checked the nine frames the script first gave as drawn
with the skill absent, each against its transcript: all nine are frames; seven stand in rebuilt
stretches of 2026-12-22 to 12-24 and were taken out with the cut at 2026-12-25; two are the
taker's own. The first cut, from 2026-11-25, had read 9 of 50 frames as drawn without the skill —
refuted by that check.

## What it does not say

- What the first reading does not say: whether a rule written with the skill in context came out
  well; anything of Cursor or Codex; anything a helper did.
- Whether short sessions would change the count: the cut made roles, not short sessions.
- Anything of a frame headed otherwise than `Proposed rule`.
- More than six days and fifteen transcripts can carry: one session makes the whole of the
  difference.
