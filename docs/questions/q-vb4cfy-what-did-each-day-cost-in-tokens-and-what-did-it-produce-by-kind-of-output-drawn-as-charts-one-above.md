# q-vb4cfy What did each day cost in tokens, and what did it produce, by kind of output - drawn as charts one above the other?

- **record of** what it intends to become
- **part of** q-pkpo3l
- **state** open
- **rung** development: a product slice
- **asks** the person, 2026-12-04
- **opened** 2026-12-04T17:15:09Z
- **struck** 0, last 2026-12-04T17:15Z

## Where it stands

Two rows of charts by day on one time axis: above, the tokens each day spent; below, what it
produced, by kind of output *(the person, 2026-12-04: «давай сделаем графики, по дням, сколько
токенов мы расходовали, а под ним графики сколько мы создали, по типам аутпутов»)*. Agreed with
the person, 2026-12-04, in three answers — «б, б, б», «Both as recommended», «All as
recommended» — and «а, и game-delta»:

1. **The trees**, a column each: this one; fimonitor; DriftSense's `agents` with the three product
   repositories it writes to, `admin`, `static_frontend_farmer` and `wrf_coordinator` *(its keeper,
   the 🐺 Harness session)*; frost_map with `forecast_collector`, which is frost_map's *(the person,
   2026-11-27)*; meteoscape; game-delta. A repository's worktrees count to it. The 2026-10-11
   decision that cost is measured on product work stands, this tree drawn beside it.
2. **The token**: units at the API's price ratios, as the measure of 2026-11-25 counts them — a
   cache read 0.1, a cache write 1.25 or 2, an output token 5 — each day's bar split by what woke the
   turn: the person, another session, subagents, a subagent returning, a compaction.
3. **The output**: commits stacked by kind, each column in its own tree's words — the loop step
   where the tree names its commits so, the Conventional Commits type in fimonitor and game-delta;
   beside them thin lines, where a tree keeps them, for questions opened and closed, tickets minted
   and done, and entry-contract versions.
4. **Prefixes outside L8's list**, mapped to its steps: RULE, RULE-FAILURE(S), REGISTER, ENTRY,
   LOCAL, MECHANISM, SKILL, HARNESS, PRODUCT to ALIGN; RFC, SPEC, IMPACT to PLAN; TICKETS to TICKET;
   CODE, CI, CICD, SCRIPTS to IMPLEMENT; RESEARCH, EVIDENCE, AUDIT, ACP to DISCOVER; DOCS, README,
   GLOSSARY, ARCHITECTURE, EDGE, SCRUB, CHORE to MAINTAIN; QUESTIONS, QUEUE, SESSION(S), CLOSE,
   ORDER to a grey band of the store's own writes, no step.
5. **Where they live**: a script beside the measure of 2026-11-25 under `docs/research/` draws an
   HTML page outside the repository, shown to the person and redrawn on their asking; the
   repository holds the script and no project's figures. The harness
   ships no such tool: the weekly measure is built in a private repository of its own, by
   [01-0010.0168 the-harness-measures-what-it-costs-and-saves](../tickets/01-0010.0168-the-harness-measures-what-it-costs-and-saves.md)
   ([q-pkpo3l what-does-the-harness-cost-and-save](q-pkpo3l-what-does-the-harness-cost-and-save-counted-rather-than-guessed.md),
   decision 2).
6. **The span**: from 2026-09-05, the first day of both the transcripts and git, a bar per day and
   a seven-day moving average over it. The transcripts since lost, a redraw finds Claude Code's tokens from
   2026-12-22 only; git reads back whole.

Accepted, the person, 2026-12-04: «Accept, build it». Built:
[daily.py](../research/measures-2026-12-04/daily.py) and
[chart.py](../research/measures-2026-12-04/chart.py), 6f1f77ae; the week of 2026-11-17 agrees with
the measure of 2026-11-25 within one per cent.

Found in the first drawing: Claude Code's transcripts of fimonitor begin 2026-11-21, of game-delta
2026-11-21, of DriftSense's `agents` 2026-11-25, while their commits run from September. Codex keeps
644 sessions of its own since June — this tree 105, frost_map 69, meteoscape 26, fimonitor 12,
game-delta 7, none of DriftSense's `agents` — read with their working folder and token counts. A
record's line counts a store's migration as a day's openings: a spike there is a move, not work.

Codex joins the token charts, a band of its own weighed at OpenAI's ratios — uncached input 1,
cached 0.1, output 8 *(the person, 2026-12-04, «Add Codex»)*. It adds 105 million units to this
tree, 81 to frost_map, 5.5 to fimonitor, 2.2 to game-delta. fimonitor's and game-delta's commits
begin in November and DriftSense's `agents`'s on 2026-11-24, so their charts now start where their
work does.

Asked next *(the person, 2026-12-04: «надо как-то нормализовать токены по количеству аутпута, чтобы
увидеть тренд. и параллельно показать размер репо»)*: tokens per unit of output, for the trend; and
the repository's size beside it. Read so far: a day's size is `git ls-tree -l` at its last commit, a
quarter of a second; this tree is 120 MB, of which 92 MB is `docs/cases`' recorded API inputs and
9 MB one zip — matter no session reads.

The size is of the content the sessions wrote, not of the whole *(the person, 2026-12-04: «размер
сгенерированного контента, не всего»)*: the method's text, the records and the code, and not the
recorded API inputs, archives, images or data files.

Agreed *(the person, 2026-12-04, «All as recommended»)*: a token is divided by the growth of that
content — a seven-day window's units over the kilobytes it added, no point where the window added
under a kilobyte; the size drawn in three bands, the method's markdown (`.agents/`, the entry file,
the local rules), the other markdown as records, the other text as code. A card reads down: tokens a
day, units per kilobyte, the size, the commits, the records.

Built the same day. Not counted as written, beyond the agreed: code taken from elsewhere — a
minified or bundled file, a source map, a vendored folder, any one file over 400 KB — and data
formats (csv, dbf, geojson and kin); DriftSense's `admin` still carries vendored scripts under
400 KB, which only its first day's size carries.

Redrawn as the person asked, 2026-12-04: «нужна дельта размера, и отношение этой дельты к токенам,
а не абсолютный размер», then «на каждый день, а не неделю». The absolute size and the seven-day
price leave the card; in their place each day's growth of the written content, by band, below zero
where it shrank, and that growth in kilobytes over the same day's units in millions, no bar on a
day under a million units.

Measured again by the size of the change, not the growth *(the person, 2026-12-04: «так надо
мерять не прирост а размер изменения, через коммиты, не?»)*: the lines each day's commits added
and removed in the written content, a rename counting only what changed in it, a commit of the
store's own writes counting nothing, a file one commit changed by over 5,000 lines left out as no
session's hand; and those lines over the day's units in millions. Read first: this tree's monthly
median fell from 226 lines a million units in September to 134 in October, 82 in November and 74
in December's first four days.

Asked next *(the person, 2026-12-04: «надо мерять еще и по фичерам, сколько фичеров на токены, не?
или как нам понять эффективность?»)*: output counted in features. Read so far: ticked acceptance
criteria, a `- [x]` a commit adds under `docs/tickets`, stand in every tree since September — this
tree 602, frost_map 195, game-delta 177, DriftSense's `agents` 152, fimonitor 90 — while tickets
marked Done are 106, 18, 31, 0 and 14: DriftSense keeps delivery on its Notion board.

Agreed *(the person, 2026-12-04, «Yes, as recommended»)* and built: a feature is counted as a
ticked acceptance criterion; drawn as a curve of criteria met so far against units spent so far,
whose slope is the yield, and as criteria a hundred million units over a thirty-day window. Read
first, a month at a time: this tree met 208 criteria in September at 70 a hundred million units,
315 in October at 30, 68 in November at 14, 11 in December's first four days at 9.5; game-delta
18.8 in November, fimonitor 28.5, DriftSense's `agents` 24.2. A criterion is not a fixed size of
work, and this tree's September tickets were its smallest. The slope is a reading of ticketed delivery,
not of efficiency, which is a share of the spend and never output per token (the person, 2026-12-25,
[q-pkpo3l](q-pkpo3l-what-does-the-harness-cost-and-save-counted-rather-than-guessed.md) what-does-the-harness-cost-and-save, decision 1, The efficiency of work is the share of the spend).

Why it fell, read on the person's «Yes, dig in» (evidence: *Why this tree's yield fell*): a request
costs about what it did; the requests a criterion takes rose nine-fold, as the work turned from
tickets to the method's own rules and records — ALIGN and MAINTAIN from 27 % of the commits to
90 %, tickets minted from 130 in October to 1 in December — and the turns another session woke rose
to a third of the units. The fall measures what the tree worked on more than what a piece of work
costs. Not measured yet: the units spent on ticketed work alone.

Bound, on the person's «и давай делать привязку ходов к тикетам или вопросам», by
[bound.py](../research/measures-2026-12-04/bound.py): each request to the question its session
stood on — the hook's position line, or a `questions.py at` the session ran — and through the
question's owner to a ticket; a subagent's to where its session stood, a scheduled pass apart.
Positions stand in the transcripts from November in this tree, DriftSense's `agents` and fimonitor;
frost_map's and game-delta's mostly go unplaced. Read first: since November this tree's scheduled
passes with no person took 11 % of its units, as much as its largest question; in December, fimonitor's
7 million units were the person's own three sessions on other matters, its scheduled passes 5 %.

Asked next, 2026-12-04: Cursor's logs, which hold DriftSense's work and forecast_collector's
(«а, еще же куча работы над driftsense-проектами лежит в логак курсора», «как и forecast
collector»); and the count of reworks, leaving out what straw dogs and TODOs mark («еще важная
метрика - количество переделок (не включая помеченные псами и TODO»).

Cursor as the work without the harness *(the person, 2026-12-04: «по курсору можно проверить или
сравнить работу без харнеса»)*. Read: Cursor keeps 1,173 chats, each with its folder, and the
person's turns and the agent's steps by day; it counted tokens only to 2026-01. The same
repositories were worked there before the harness reached them and here after:
`static_frontend_farmer` December 2025 to April 2026, `wrf_coordinator` February to July,
`forecast_collector` June to September, meteoscape June to August, `admin` October and November —
the harness reaching DriftSense's `agents` 2026-09-27, frost_map 2026-09-09, meteoscape 2026-10-14;
Claude Code's transcripts of DriftSense's `agents` begin 2026-11-24, and its `admin` was worked in
Cursor in October and November with the harness already installed beside it.

Agreed *(the person, 2026-12-04, «All as recommended»)*: with and without the harness are compared
on the person's turn — a message of theirs in Cursor or Codex, a turn they woke here — by the
commits, the changed lines and the reworks a turn of theirs yields in the same repositories before
the harness reached them and after; tokens only beside it, for `static_frontend_farmer`, the one
place both sides counted them. The comparison stands under the cards, and Cursor's turns and steps
join each tree's card as a chart of their own, never turned into units. A rework was first counted
as a line a commit removed or replaced that a commit had written in the thirty days before —
overturned below: a rework is counted on a unit of output.

The rework so counted is not what the person meant *(the person, 2026-12-04: «переделки это не
меняющийся код - это вторично и не разделить - а изменившиеся архитектурные решения», then «нам
надо смотреть переделки или изменения в отдаче проекта - исследования, код и правила и скиллы (в
харнессе)»)*: a rework is a change to what the project already delivered — a research finding, the
code, a rule or a skill — not a line removed. Read for it: no tree records a changed decision as
such — four questions closed superseded in this tree, none elsewhere, no ADR superseded anywhere;
the architecture documents, edited every month before the harness, stand almost still after it,
the decisions having moved into question bodies; the product repositories of DriftSense kept no
architecture before it. Cursor keeps the person's own messages, 14.5 thousand, 350 characters on
average, in which a decision overturned can be read on both sides alike.

Agreed *(the person, 2026-12-04, «By units, as recommended»)* and built: a rework is counted on a
unit of output — a code file, a research document, a decision record's section, and in this tree a
rule or a skill — on a day a commit removes what it had said or done before that day; a unit once a
day; the comparison counts reworked units a turn of the person's. Judged on two samples of forty by
subagents reading the diffs (evidence: *Reworks counted as units of output*): about a third of what
the script counts is a changed decision or a defect fixed, the rest rewording, moves, growth and
mechanical edits, which leaving out exact rewrites and grown lines did not cure. Taken at the judged
shares, changed decisions a turn come out about equal with the harness and without it.

Judged again on a hundred a side *(the person, 2026-12-05, «Larger samples»; evidence: *A hundred
reworks a side, judged*)*: a changed decision or a defect fixed comes once in about twenty of the
person's turns in DriftSense with the harness and without it alike; in frost_map once in ten
without it and once in sixteen with it, the intervals meeting at their ends. Work redone before a
commit does not show, and before the harness a commit came once in eight to fourteen turns.

The comparison is of the same repositories before the harness reached them and after, not of the
same tasks done with it and without it, which is how the product's answer A38 *The method measured
against none* would have it measured
([q-6ezmbo](q-6ezmbo-does-working-under-the-harness-deliver-software-better-than-working-without-it-measured-on-the-same.md)).

Next: whether this comparison bears on A38, or stands apart as a reading of this machine's history,
waits on the person; then the redraw's cadence and the rework read by month after the harness.

Evidence: [q-vb4cfy](evidence/q-vb4cfy.md)
