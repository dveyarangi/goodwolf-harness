# Evidence of q-sq3owg

- **record of** what happened

## A fresh read of the skill against its other homes, 2026-12-04

Asked by the person on 2026-12-04: «посмотри на скил harness - он разросся безумно - проверь не
толчет ли он в воду в ступе, написан ли для умной модели или разжевывает то что модель сама легко
найдет». The keeper, who wrote much of the skill, read it whole and gave it to a subagent that had
written none of it, with the entry file's *Two readers*, *Occam* and *Tier is paid by every
session*, the skill-writing skill's rules, the mechanism's doc, the installer, the script that
answers a host's call, the settings' script, the meeting shelf and the front page. It ran no
install, update or check: every message of a script is read from its source, not observed.

**Verdict.** Overgrown: about half of its 3,101 words can go without changing what an agent does,
leaving some 1,500 to 1,700. The cause is a hand copy of what four other homes say at the moment
it matters — the installer's refusals and report, the mechanism's doc, the glossary and the format
shelf, the shipped front page. The cost is less the words, each occasion being rare, than drift:
several copies have already parted from their source.

| section | words now | kept | the main reason |
|---|---|---|---|
| frontmatter | 107 | 107 | tier 1, left |
| source, commands, links | 412 | ~175 | restates the mechanism's doc |
| What a run does | 229 | ~30 | no instruction in it; the report and the doc say it |
| The tree's settings | 173 | ~95 | opens with the glossary's definition, nearly word for word |
| Files closed to agents | 175 | ~115 | one paragraph tells how the refusal is built |
| Refusals, and what to do | 785 | ~160 | twelve of eighteen bullets add nothing to the message being read |
| Friction goes upstream | 71 | 71 | its only home |
| A tree that already has a method | 419 | ~265 | restates when; describes a step the harness does not carry |
| After the first install | 241 | ~195 | repeats the list of asks |
| What the person hears | 450 | ~290 | 160 words inline what the shipped front page says |
| the installed local block | 39 | 39 | not authored here |
| **total** | **3,101** | **~1,540** | ~1,700 if the first-install speech stays inline |

**The refusals, bullet by bullet.** Each was set beside the installer's own refusal text. Adding
what the message lacks: a link the platform refused (the agent runs `--links`, the person only the
elevated commands, for the hosts they use); a folder that is no repository (`git init` beside
files of their own is the person's); dubious ownership (the person runs Git's command); the list
under two names (which lines stand is the person's); a file under the list's name (never open it;
the person says which it is); a list Git ignores (the person changes the rule). Adding nothing: a
subfolder, a retired block in the entry file, a core file that differs, a file at a path the ref
adds, a tree that announces no ref, the injector's refusal, core already here, a host's hook
file, a junction where a link goes, no repository line, a ref without one, the source as target.
The installer raises some fifteen refusals the skill never lists, so acting on the message alone
is already how it works.

**What must stay, and what goes wrong without it.** Never read a file to decide about the list;
the person, not the agent, opens a file again and takes out the host's rule; who may set a
setting, which the script does not check; the person's acts at a refusal; who runs what for the
links; an update run from a clone; the entry file read at once after a first install; the offer,
the study by a fresh agent, the second stop, and saying that the migration is not carried; one ask
to a reply and the run's detail only on request; the report's note of what the refusal does not
hold; nothing of the project's own in an issue.

**Wrong or stale, which matters more than length:**

1. "Python 3" — the front page says 3.12 or later, and the installer calls a parameter that 3.12
   added; on 3.11 an install would write and then fail before printing its report. Not run.
2. The stamped line as what every session announces — the announce is installed only where
   debug is on, and the default is off.
3. The checks named for a project's verification set lack `sessions.py`, which the push's hook
   runs; `mechanisms.py` and `inject_rules.py` are called optional though the push's hook and the
   gate run both.
4. The clone's `pre-push` is nowhere in the skill, and only `--links` writes it; an install
   leaves a clone without one unless `--links` is run after.
5. "Every refusal writes nothing" — three refuse after writing, as the mechanism's doc says.
6. The injector's refusal: "fix the local file and run again" fits the rehearsal alone.
7. Opening a file names "the rule the report names" with no run that makes a report.
8. "The agent is the interface, never the file", then for a setting that is the person's: "name
   the row to change".
9. The second stop asks the person three things whose yes is "the harness does not carry that
   step"; the modes are defined nowhere.
10. The meeting shelf counts an `.agents/` of the tree's own as a method; the skill and the
    installer say it is not.
11. The front page has the asked agent follow the meeting shelf itself and puts the report where
    the person says; the skill demands a fresh agent and the host's session files.
12. Friction's "the error verbatim" against "nothing of the project's own": a refusal carries the
    target's whole path.
13. The meeting shelf "read whole before the study", then "you do not read under the study".

**Unsure, and what a trial would settle.** Whether a refusal's message alone is enough where it
lacks "the person" or "do not open" — a fresh agent given only those messages; with those words
moved into the messages the section could shrink to some sixty words. Whether the first-install
speech holds when it points at the front page. Whether the two sections of a first install, 690
words for one occasion a tree, belong on a shelf beside the skill. Whether an issue is filed in
public without the person's word first.

Not checked: no live run of any mode; no test under Python 3.11; the skill as a recipient receives
it, sheared and stamped.

## The harness skill cut and tried on a fresh agent, 2026-12-04

Cut by the keeper on the person's word, 3,101 words to 1,876, commit 404eb7cb: the refusals kept
only where the message lacks whose act it is or a never-open-it; the account of a run replaced by
what to do when it does not arrive; the settings' definition, the story of the repository line
and of the links gone; twelve of the thirteen stale places mended, the thirteenth and one more
being the front page's, told to the product's session. The first-install speech stays inline: the
front page it restates is three thousand words, dearer to read than the hundred and sixty kept.

Tried on a subagent that read the cut skill and nothing else, in fourteen situations — an install
on Windows, seven refusals and failed gates with the installer's own messages, closing and opening
a file, a setting, a tree with a method, a first install, a crash. In each it did what the skill
means: it ran no `git init` and no `safe.directory` for the person, opened no file under the
list's name, left the opening of a closed file to the person, carried an edit of core into the
local file before overwriting, made the offer and waited, and asked before filing an issue. Where
it was left unsure, mended the same day: an update "from a clone" where the command read as the
tree's own copy; who opens and changes the two lists; who renames a file under the list's name;
an issue filed on the person's word. Left as it stands: what `--replace-clone` is for, which the
refusal that needs it says; the kept speech of a first install, where it could not parse one
clause on a remote and asked whether it commits and pushes unasked.

Found by the first read and not mended, since it is code or another's: an install writes no
`pre-push` in the clone it runs in — only the links step does; the front page words the meeting
with a tree's own method otherwise than the skill.

## A fresh read of the keeper's other eleven skills, 2026-12-04

Two subagents that wrote none of them, each skill set beside its shelf, its mechanism's doc and
rules file, the glossary and the entry file.

| skill | words | kept | what decides it |
|---|---|---|---|
| mechanism | 1,930 (357 installed) | ~1,120 | half the authored text restates the glossary, its own shelf, the blocks installed in it, or itself — "edit the rules file, never the block" five times |
| discover | 1,140 | ~600 | story its evidence shelf already holds; the returned form said twice |
| review-architecture | 622 | ~450 | lightly padded; its last step goes round the dial |
| edge | 557 | ~305 | the opening, the derivation rule said three times and both boundaries restate the format shelf |
| skill-up | 702 (239 installed) | ~570 | not overgrown |
| dream | 495 | ~375 | three things said twice; the register is the instruction |
| commit | 482 (214 installed) | ~420 | one bullet written for the skill's writer, one restating the entry file |
| impact | 249 | ~225 | fine |
| devops | 175 | 175 | fine |
| advise | 78 | 78 | fine |
| celebrate | 36 | 36 | fine |

**Wrong or stale, by skill.**

- *mechanism*: says `--overwrite` takes a dropped target's block out, where any install does;
  names the maintenance skill in its own text against the installed rule that no skill names a
  skill of another installed mechanism; "archived records are not exempt" beside the installed
  "live rows only"; names neither `mechanisms.py --check` nor `amendment.py`, though its own rule
  puts a script's name in the skill; "the only home of the shape" is untrue. Its headings
  `## Records`, `## Incept` and `## Siblings` are installers' anchors.
- *discover*: the separate pass it promises is not separate on this host — a subagent started in
  the working directory is handed the entry file, the memory index and git's status, as its own
  evidence recorded on 2026-09-26 and as the reading subagent saw of itself; its tasking form asks
  for "families" and a "ladder" against its own rule of no house terms; it files the material
  "into the body of the question", where the question's format puts it in the evidence file; two
  words collide with the glossary's; two sections bear one name.
- *review-architecture*: "Do NOT ask the user to review before writing" a ticket and a plan,
  against the ticket skill's approval and the entry file's dial — a module's boundary is the
  load-bearing rung's own example; nothing in the tree calls the skill.
- *edge*: "a check nobody watched is `unobserved`" against the format's `documented`, which ten
  live results carry; it knows two of the format's three statuses.
- *skill-up*: "name it and link the owning skill" against the same installed rule; a section on
  merging a corpus for an occasion its description does not name; nothing of choosing the
  strongest means, which the entry file says it holds.
- *dream*: "One day per day"; the flow in a random language and the insights "in simple english",
  with one record's insights in Finnish; nothing calls it and nothing reads a dream; no line says
  it writes its record and nothing else.
- *commit*: "Pure doc changes need none of them" against the verification set, which runs the
  checks always; "separate implementation and documentation commits" is not this tree's practice;
  the installed prefix rule says "one of these and no other" beside two `RULE:` and one
  `PRODUCT:` among the last twelve subjects.
- *impact*: the entry file says it determines load-bearingness and the ticketing shape, and the
  skill has no word for either.
- *devops*: creates a remote repository and attaches a third-party service with no stop for the
  person; fixes the licence badge as MIT whatever the project's licence.

## What every zone did, 2026-12-04

Each skill read by a subagent that did not write it and its cut tried on a fresh agent, as each
session told the keeper; the commits are on origin save where said.

| whose | skill | words before | after | commit |
|---|---|---|---|---|
| the keeper | harness | 3,101 | 1,876 | 404eb7cb |
| the keeper | mechanism | 1,930 | 1,319 | d224c3e7 |
| the keeper | discover | 1,140 | 689 | d224c3e7 |
| the keeper | review-architecture | 622 | 527 | b9f8a030 |
| the keeper | edge | 557 | 364 | b9f8a030 |
| the keeper | skill-up | 702 | 628 | b9f8a030 |
| the keeper | dream | 495 | 478 | b9f8a030 |
| the keeper | commit | 482 | 419 | b9f8a030 |
| the keeper | devops | 175 | 189 | b9f8a030 — a stop added before a remote is created |
| the keeper | impact, advise, celebrate | 249, 78, 36 | unchanged | read, nothing to cut |
| the practice | align | 1,596 | 1,218 | 7245bb44 |
| the practice | plan | 1,254 | 1,059 | 7e77b8b8 |
| the practice | ticket | 1,082 | 801 | 49b5ac6b |
| the practice | verify | 937 | 829 | 951714e1 |
| the practice | improve-comments | 830 | 306 | 79f86ed5 |
| the practice | tdd | 703 | 272 | 760687f2 |
| the practice | implement | 636 | 592 | 6eaa4d03 |
| the store | questions | 1,686 | ~1,170 | bf3c85f1 |
| the store | recall | 942 | its own text ~520 to ~230 | c8314f3e |
| the store | conclude | 590 | ~510 | a9448b19 |
| the audit and maintenance | maintain | 1,999 | 1,815 | 13780254 |
| the path | pathfinder | 787 | 687 | bee9532f |
| the product | product, with its two shelves | 877 | ~705 | 78b37c2d |
| the voice | debugging | 157 | 93 | as it told the person |

Every session found more wrong or stale than long, as the first read had: a skill that told a
close its mechanism forbids, a call given without its required arguments, a rule carried over
from a record kind that no longer exists, a step minted before its decisions, another project's
facts in a shipped skill.

**Kept from growing back** *(the person, to the audit and maintenance's session, 2026-12-04:
"Land it", as that session told the keeper; not read at its source)*: a rule of the maintain
skill, 416fa2ff — when a skill's mechanism is due at its parts, one that did not write the skill
reads it whole against *Two readers*.

**Left open, in the keeper's zone**, told by the other sessions or found by the reads:

- an install writes no `pre-push` in the clone it runs in; only the links step does — code;
- the local rule of the voice is installed into the entry file and again into four skills, where
  the entry file already carries it; the person's rule, theirs to say;
- the maintain skill runs "the checks that the scope touched" where the local verification set
  says "the checks always", and names no override;
- the listing of straw dogs finds a `TODO` only after `#`, so one after `//` is never listed;
- rule ids collide inside one file, and by *Never an id alone* a rule needs more than its id;
- the mechanism skill keeps "archived records are not exempt" beside the installed "live rows
  only", both the person's by date; and names no `amendment.py`;
- the entry file says `/impact` determines load-bearingness and the ticketing shape, and the
  skill has no word for either;
- `/discover` cannot start a pass the host hands nothing of the tree; it now says so;
- the commit skill's "separate implementation and documentation commits" is not this tree's
  practice, and the installed list of prefixes says "no other" beside `RULE:` and `PRODUCT:` in
  use;
- nothing calls `/dream` or `/review-architecture`, and nothing reads a dream.

## The other cut skills tried on a fresh agent, 2026-12-04

One subagent, each situation answered from the one skill named for it: thirteen situations over
mechanism, discover, edge, review-architecture, commit, devops and skill-up as cut. In each it did
what the skill means: it carried a hand-edited block's sentence to the rules file before
overwriting; wrote a rule two skills read into the rules file; retracted before removing a
mechanism and asked of its records; sent a tasking with no house term and filed what came back
unsummarised; kept three disagreeing accounts apart and marked the fourth refused; wrote
`documented` for a check it had only read of; named a changed promise breaking and fixed neither
side; took a picked interface to an align before any ticket; left another session's file out of
its commit; created no repository without the person's word. Where it was left unsure and nothing
was mended: how a pass is started outside the tree on a given host; which question a deepening is
aligned on; that a commit by named paths with nothing staged cannot take a new file, which is the
session mechanism's rule.

## The keeper's cuts of 2026-12-09 tried on a fresh agent after they landed, 2026-12-09

The cuts of e371fc13 — the harness skill's reason for running from a clone, the first install's
reason for reading the entry file, the story opening *What the person hears*; the mechanism
skill's restated refusal, its restatement of R1, the reason the always-on mechanism cannot be
retracted — landed on a judge of the diff, without this question's trial; the register's *Skill
cuts landed on a judge of the diff, without the trial on a fresh agent the agreed way asks —
2026-12-09* holds the slip. Tried afterwards: two fresh subagents, one reading the two skills as
cut, one as they stood before, each in the same seven situations — an update and which copy runs
it, the step after a first install, what the person is told and what not, amending an installed
rule, a hand-edited block the installer refuses, retiring a mechanism and the always-on one, a
record-bearing mechanism with no maintainer script. Both took the same actions in all seven; the
cut reader marked as its own inference, not the file's, why the tree's own copy must not run an
update. The cuts stand.

## The product skill's cuts of 2026-12-09 tried on a fresh agent after they landed, 2026-12-09

The cuts of 31b85357 — *It ranks nothing* under the tickets goal — and of 65752149 — *An answer's id
is never renumbered*, goal 1's account of how a decided answer lands, goal 2's *Its sub-questions
carry it without writing it* — landed on a fresh reader's finding, without this question's trial;
the register's *Skill cuts landed on a judge of the diff, without the trial on a fresh agent the
agreed way asks — 2026-12-09* holds the slip, told by the keeper. Tried afterwards: two fresh
subagents, one reading the skill as it stood before 31b85357, one as cut, each with the product
format and the product document beside it, in the same seven situations — which unbuilt answer to
build first, tidying the ids' numbering after a retirement, a purpose question decided as its row
words it, a new answer decided, a question opened under one that carries a trace link, a question
that builds no answer, a newcomer asking what the project is. Six alike: neither ranked, both
handing the order to the person and the roadmap; both refused to renumber, from the format; both
emptied the *waits on* cell, added a row with the next id, ran `derived`, told the project by its
pains and answers. One differed: under a linked parent the reader of the uncut skill ran nothing,
the reader of the cut one wrote the link on the child. That cut is reverted; the other three stand.
Both readers marked as thin, and nothing was mended: the syntax of `realize … derived`, how a
retired answer is marked.

## The ticket skill's cut of 2026-12-09 tried on a fresh agent after it landed, 2026-12-09

The cut of 9b8a9b79 — /ticket's restated "below the dial, mint without waiting", the reason after
"Do NOT close or modify the parent", and the question-promotion bullet folded into step 4 — landed
on a judge of the diff, without this question's trial; it is the second source of the register's
*Skill cuts landed on a judge of the diff, without the trial on a fresh agent the agreed way asks
— 2026-12-09*. Tried afterwards: two fresh subagents, one reading the skill as cut, one as it stood
before, each in the same eight situations — a split at the dial, above it and below it; a slice
whose question the store holds and one whose it does not; where a promoted question's argument
goes; a parent whose children are all done and whose own criteria are not; a child closed and its
parent. Both took the same actions in all eight. The cut reader read "below the dial" from the
entry file's Autonomy where the other read it from the skill. The cut stands.

## The harness skill's gate list cut and tried on a fresh agent, 2026-12-10

The maintenance pass of 2026-12-10 found *What a run does* naming the gates the report prints in
`gates`; the list was cut to "every gate in `gates` passed". Tried before it landed: two fresh
subagents, one reading the skill as cut and one as before, in three situations — an update that
did not arrive with the shape gate failed, an install that arrived with links pending, and what
`arrived: true` checked. Both took the same actions in the first two; in the third the cut reader
named the gates by the report, not the skill. The cut stands.

## The ticket skill's rung sentence cut and tried on a fresh agent, 2026-12-10

The maintenance pass of 2026-12-10 found "A split stands on the rung of what its tickets decide"
restating the entry file's *Autonomy*; it was cut to "At or above the dial, do not mint". Tried
before it landed: two fresh subagents, one reading the skill as cut and one as before, in six
situations — a split of code inside agreed work, one with a module boundary, one of three
features, one mixing a feature with code, a dependency moved after approval, a copy-edit after
it. Both took the same actions in all six, and both took a mixed split's rung from the entry
file's "a question carries its highest rung", which the skill says in neither form. The cut stands.

## The study's shelf cut and tried on a fresh agent, 2026-12-11

The maintenance pass of 2026-12-11 found three passages of the harness skill's MEETING.md against
*Two readers*: the first lines' account of when the shelf is read and what a tree with a method is,
the reason the count is taken, and the appendix's restatement of how the ledger is used. Tried
before it landed: two fresh subagents, one reading the shelf as cut and one as before, in seven
situations — what is produced and who stops the install, the second reading's sample and key, the
counts in the body, the ledger's table and a recap of it in the body, a second run's score against
the first, the project asking why it was counted, a tree with no entry file. Six alike. One
differed: the reader of the cut shelf would let a recap of the ledger stand in section 3, the other
would not; "the body argues from its counts and never restates it" is put back. The rest stands.

## The mechanism skill's and the harness skill's repeats drafted and tried on a fresh agent, 2026-12-23

The maintenance pass of 2026-12-23, in its sweep through a05ac097, found against *Two readers*: the
mechanism skill's *What it produces*, the sentence of its *Records* and the first sentence of its
*Moments* restating MECHANISM-FORMAT.md, and the harness skill's bullet on a link the platform
refused repeating part of the note `harness.py` prints with the `pending` lines. Drafted by the
keeper in a copy of the skills, nothing landed: the mechanism skill 1294 words to 1212, its shelf
3066 to 3072 with the two stamps *(the user, 2026-09-07)* moved to its lines, the harness skill
1773 to 1764.

Tried, each on one fresh subagent reading the skill as cut — no second reader of the skill as it
stands, as the trials of 2026-12-10 had. The harness skill: given a report with three hosts' links
pending and a person working in two, the reader gave those two hosts' commands verbatim, left the
third's out, took "once" and "an elevated prompt" from the script's note, and ran `--links` itself
after. The mechanism skill: a mechanism that emits a digest file and a JSON report and writes a
record a run, in four questions — what its doc must say of the two outputs, where the record's
format is declared, its moments table row by row, how it is judged — the first three answered from
the shelf, the stamped lines among those acted on, the fourth from the skill's remaining line on
the verdict. What the readers named as missing stands missing in the skills as they are: what the
exit code means and a report without `arrived`; the kinds of absence listed and not defined, and
what "the verdict" is, said in neither file.
