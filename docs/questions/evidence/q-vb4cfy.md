# Evidence of q-vb4cfy

- **record of** what happened

## Why this tree's yield fell, September to December 2026

Read by the keeper, 2026-12-04, from Claude Code's transcripts of this tree (its folder and its
worktrees', Codex left out) and its git history, with
[daily.py](../../research/measures-2026-12-04/daily.py)'s readings. Units at the API's price ratios;
December is its first four days.

| month | units | requests | sessions | context a request | units a request | output share | criteria met | requests a criterion |
|---|---|---|---|---|---|---|---|---|
| 2026-09 | 294 M | 7,038 | 89 | 272 k | 41.8 k | 10.5 % | 208 | 34 |
| 2026-10 | 958 M | 24,133 | 130 | 240 k | 39.7 k | 8.7 % | 315 | 77 |
| 2026-11 | 469 M | 12,227 | 46 | 212 k | 38.3 k | 13.2 % | 68 | 180 |
| 2026-12 | 116 M | 3,305 | 17 | 205 k | 35.2 k | 12.0 % | 11 | 300 |

What woke the turns, as a share of the month's units:

| month | the person | another session | subagents | a subagent returning | a compaction |
|---|---|---|---|---|---|
| 2026-09 | 88 % | — | 8 % | 4 % | — |
| 2026-10 | 73 % | 4 % | 20 % | 2 % | 0 % |
| 2026-11 | 36 % | 24 % | 29 % | 7 % | 4 % |
| 2026-12 | 32 % | 34 % | 23 % | 7 % | 5 % |

What the commits were, and what the records show:

| month | commits | ALIGN | MAINTAIN | IMPLEMENT | tickets minted | tickets done | entry-contract versions |
|---|---|---|---|---|---|---|---|
| 2026-09 | 209 | 15 % | 12 % | 15 % | — | 27 | 15 |
| 2026-10 | 1,242 | 32 % | 8 % | 11 % | 130 | 61 | 115 |
| 2026-11 | 717 | 47 % | 34 % | 6 % | 27 | 17 | 11 |
| 2026-12 | 208 | 54 % | 36 % | 8 % | 1 | 1 | 13 |

What every session reads at its start grew: the entry file from 2.7 KB on 2026-09-05 to 9.9 KB on
2026-10-01, 23.6 KB on 2026-11-01 and 27.5 KB on 2026-12-04; the skills from 10 KB in 2 to 131 KB in
25 on 2026-11-01, and 106 KB in 26 on 2026-12-04.

Read: a request costs about what it did — its units and its context fell slightly. What rose is the
requests a criterion takes, nine-fold; and in the same months the work turned from tickets to the
method's own rules and records — ALIGN and MAINTAIN from 27 % of the commits to 90 %, tickets minted
from 130 in October to 27 and then 1 — and the turns another session woke rose from none to a third
of the units. A criterion counts ticketed delivery; work that lands as a rule, a question or a
record's repair meets none.

Not measured: the units spent on ticketed work alone, apart from the method's — which would need
each session's turns tied to the ticket or question it was on.

## With the harness and without it, per turn of the person's, 2026-12-04

Read by the keeper from Cursor's chat store, Codex's sessions, Claude Code's transcripts and git,
with [daily.py](../../research/measures-2026-12-04/daily.py) and
[turns.py](../../research/measures-2026-12-04/turns.py). A turn of the person's is a message of
theirs in Cursor, a task Codex started, or a turn they woke in Claude Code. Replaying each
repository's history line by line gave back HEAD exactly in 180 files sampled across three
repositories.

| tree | period | person's turns | of them Cursor | commits a turn | changed lines a turn | of them code | reworks a turn | rework share |
|---|---|---|---|---|---|---|---|---|
| DriftSense's `agents` with `admin`, `static_frontend_farmer`, `wrf_coordinator` | without, 2025-12-01 – 2026-09-26 | 6,614 | 6,614 | 0.07 | 19 | 17 | 0.9 | 5 % |
| the same | with, 2026-09-27 – 2026-12-04 | 1,767 | 619 | 0.49 | 53 | 34 | 2.4 | 5 % |
| frost_map with `forecast_collector` | without, to 2026-09-08 | 1,347 | 1,311 | 0.12 | 51 | 30 | 3.7 | 7 % |
| the same | with, 2026-09-09 – 2026-12-04 | 2,495 | 51 | 0.10 | 39 | 24 | 3.8 | 10 % |
| meteoscape | with, from 2026-10-14 | 19 | 0 | — | — | — | — | — |

Tokens on both sides only for DriftSense: Cursor's counts to 2026-01 come to about 32 thousand a
turn, as Cursor counted them; Claude Code's units after come to 549 thousand a turn. The two hosts
count differently — Cursor's input is not split into cache reads and writes — and are not set side
by side as a ratio.

Read: in DriftSense a turn of the person's yields twice the code it did without the harness, and as
much rework in share; in frost_map a turn yields a fifth less code and its rework share rose from
7 % to 10 %. A harness commits each step, so commits a turn are no measure across the two. The
periods differ in the project's stage, the host and the model, which the table does not separate.
meteoscape after the harness holds nineteen turns, too few to read.

## Reworks counted as units of output, and how much of the count is real, 2026-12-04

Counted by [turns.py](../../research/measures-2026-12-04/turns.py) on the person's choice of units:
a code file, a research document, a decision record's section, and in this tree a rule or a skill,
reworked on a day a commit removes a line of it written on an earlier day — not a line the same
commit writes again anywhere, nor one a line it adds to the same file contains.

| tree | period | person's turns | reworked units | a turn | of them code files | a turn |
|---|---|---|---|---|---|---|
| DriftSense's `agents` with its three | without | 6,614 | 811 | 0.12 | 798 | 0.12 |
| the same | with | 1,767 | 143 | 0.08 | 111 | 0.06 |
| frost_map with `forecast_collector` | without | 1,347 | 266 | 0.20 | 201 | 0.15 |
| the same | with | 2,495 | 298 | 0.12 | 196 | 0.08 |

Judged by two subagents, each from the diffs alone, on forty reworks drawn at random — ten of this
tree's rules and skills, eight of its decisions and research, eleven of product work without the
harness, eleven with it — the first sample before the commit's rewrites and grown lines were left
out, the second after:

| group | first: changed in substance or a defect fixed | second: the same |
|---|---|---|
| this tree's rules and skills | 2 of 10 | 3 of 10 |
| this tree's decisions and research | 3 of 8 | 3 of 8 |
| product, without the harness | 5 of 11 | 3 of 11 |
| product, with the harness | 7 of 11 | 4 of 11 |
| all | 17 of 40 | 13 of 40 |

The rest, by the judges: rewording, reflowing and moving with the meaning kept; growth that rewraps
the line it extends; links and ids repointed after a migration; markup only; files regenerated; one
commit's rewrite counted once per section. Leaving out the exact rewrites and the grown lines cut
the count by about a tenth in the product trees and two fifths in this tree's October, and did not
raise the real share: what remains is told from a changed decision only by reading it.

Read: a script counts about three reworks for every one that changed what was delivered. Taken at
the judged shares, the changed decisions a turn of the person's are about the same with the harness
as without it, in both trees; twenty-two judged reworks a side leave that wide.

## A hundred reworks a side, judged, 2026-12-05

On the person's «Larger samples»: a hundred reworks drawn at random from each side of the
comparison in DriftSense's `agents` with its three and in frost_map with `forecast_collector`,
shuffled into four batches of a hundred, each read from its diffs by a subagent of its own. A changed
decision or behaviour, or a defect fixed, counts as real; the interval is Wilson's at 95 %, of the
share alone.

| tree | period | judged | changed | defect fixed | same substance | growth | mechanical | real | reworked units a turn | real a turn |
|---|---|---|---|---|---|---|---|---|---|---|
| DriftSense's `agents` with its three | without | 100 | 30 | 10 | 29 | 14 | 17 | 40 % (31–50) | 0.123 | 0.049 (0.038–0.061) |
| the same | with | 100 | 46 | 11 | 10 | 21 | 12 | 57 % (47–66) | 0.081 | 0.046 (0.038–0.054) |
| frost_map with `forecast_collector` | without | 100 | 40 | 8 | 21 | 25 | 6 | 48 % (38–58) | 0.197 | 0.095 (0.076–0.114) |
| the same | with | 100 | 47 | 7 | 17 | 18 | 11 | 54 % (44–63) | 0.119 | 0.064 (0.053–0.076) |

One judge classed its hundred in bulk, with a phrase a class for its reasons; leaving its batch out
moves no share by more than three points. The judges read long diffs by their first hunks; one
commit's rewrite of a record is counted once per section it touches; and before the harness a
commit came once in fourteen turns in DriftSense and once in eight in frost_map, so work redone
before it was committed does not show on that side.

Read: a changed decision comes about once in twenty of the person's turns in DriftSense with the
harness and without it alike; in frost_map once in ten without it and once in sixteen with it, the
two intervals meeting at their ends. With the harness, more of what the script counts is real — a
commit a step leaves less to tidy into one.
