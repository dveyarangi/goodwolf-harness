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
