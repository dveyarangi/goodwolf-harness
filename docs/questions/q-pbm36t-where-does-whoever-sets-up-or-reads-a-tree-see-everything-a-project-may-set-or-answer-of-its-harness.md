# q-pbm36t Where does whoever sets up or reads a tree see everything a project may set or answer of its harness, each with its home and whether it is set?

- **record of** what it intends to become
- **part of** q-veooj7
- **state** open
- **rung** development: a product slice, self-improvement: the method
- **asks** the person, 2026-12-22
- **opened** 2026-12-22T22:18:23Z
- **struck** 0, last 2026-12-22T22:18Z

## Where it stands

The person, 2026-12-23: «we need to define the harness configuration edge explicitly - some doc, even
if derived one, should specifly which and how all harness parameters are defined», and asked who
would read it that is not served now, and how it could be scanned or derived.

What stands: the edge has its record, [docs/edge/settings.md](../edge/settings.md), and its derived
table, `inject_rules.py --settings`, rendered on request and never committed (R4 render an index on
request). The table holds what a mechanism declares as a setting: `debug`, and since
2026-12-30 the mechanism shape's `instruction-trial` and `look`.
`judge` did not join it: when a judge is needed is an archetype's value, held by `passes.py` and,
where the person changes it, by a row in the local rules beside the dial
([q-jmphl2 how-does-passes-py-learn-which-archetype-is-calling](q-jmphl2-how-does-passes-py-learn-which-archetype-is-calling-and-in-what-form-does-it-read-that-archetypes.md),
decision 1, 2026-12-25). The harness skill answers "how is the harness set up here" with that table.

What core asks of a project outside it, found by two readings of the skills, the mechanisms' docs and
the scripts on 2026-12-23 — Практика's six rows, then Хранитель's three under them, which the first
reading had passed — this tree's answer beside each:

| asked | home of the answer | unanswered |
|---|---|---|
| the dial of each ladder | L2 the dials | the lowest rung |
| the way of working with git | L2 the dials | not stated |
| the verification set | L3 the verification set | not stated |
| the commit convention | L8 a commit is named by the step that made it | the tooling's, the history's, Conventional Commits |
| the files closed to agents | `local.secrets.txt` | none closed |
| the repository core comes from | the harness skill's `Repository:` line, edited by a fork | core's own |
| the voice a reply speaks in, asked by the entry file's *Two readers* | L9 the voice | none given |
| the limit on work in hand, asked by the recall skill's *What the person hears* | L12 the cap on work in hand | not stated |
| the project's facts, asked by the harness skill's *After the first install* | L1 what this repository is | not stated |

The repository line is core's own text: a fork changes it by editing core, and no project answers
it. The files closed to agents are answered in a file of their own, outside the local rules file.

Who is not served:

- the person who asks what they can set: shown the declared settings and none of the nine answers above;
- the agent that fills the local file after a first install: it works from a list in the harness
  skill's prose, and nothing says which answer is missing
  ([q-z6aomq](q-z6aomq-what-tells-a-session-that-it-woke-in-a-tree-whose-first-install-was-never-closed-core-in-place-the.md)
  is the wake's side of it);
- a recipient taking an update: the updater's report names no new setting
  ([q-j2ryiq](q-j2ryiq-how-does-a-recipient-learn-what-a-harness-change-asks-of-it-before-taking-it.md)).

The agent at its work is not among them: the answer reaches it as text installed where it is read.

Proposed, by Практика, decided by nobody: no new document. The mechanism that asks declares what it
asks in its rules file, as it declares a setting; an answer that is free text is declared without a
list of values, and the local rule that gives it names what it answers. The same call then renders
every row, with the answer's home, or that it is unanswered and what holds meanwhile. A scan finds
only what is declared: something core asks in prose alone stays unseen, which is why the first list
is a reading — and the second reading's three rows are that said twice.

The form, drafted by Хранитель on 2026-12-23, decided by nobody and tried on nothing:

- **One table.** What a mechanism asks stands in its settings table. A row whose `values` cell is
  the word *text* is an open answer, chosen from no list; its `default` cell says in words what
  holds while the project has not answered.
- **The answer names what it answers.** A rule section of the local file carries
  `- **answers** <setting>`. An answer to a name nobody declares, or to a setting with a list of
  values, is refused; so are two sections answering one name.
- **The same call renders it.** `inject_rules.py --settings` shows an open row with the answering
  rule's id and title in the tree's cell, or *unanswered*. An unanswered row is shown and is no
  diagnostic: the local file an install seeds refuses nothing
  ([q-dvsn25 does-a-first-install-arrive-while-two-mechanisms-rely-on-the-local-file](q-dvsn25-does-a-first-install-arrive-while-two-mechanisms-rely-on-the-local-file-it-has-not-written-yet.md),
  the user, 2026-12-06).
- **A default is a rule that leaves.** A core rule conditioned on the row standing unanswered,
  `- **when** <setting>=unanswered`, is installed until the project answers and absent after, by
  the grammar conditions already have. That is how a default a project may replace would ship
  ([q-7gxrgs how-does-core-ship-a-default-answer-a-project-may-replace](q-7gxrgs-how-does-core-ship-a-default-answer-a-project-may-replace-the-voice-the-commit-convention-how-is-it.md)),
  the replaced default leaving and not standing beside, as its decision of 2026-10-26 asks.

What it costs: one kind of row and one line in the format shelf's rules-file grammar, their reading
and rendering in the installer, the settings edge's contract, and the harness skill's paragraph on
the first install, which would read the table in place of its list. What it would not reach yet:
the dials, whose ladders no mechanism declares
([q-ggpx2r what-does-the-practice-mechanism-own](q-ggpx2r-what-does-the-practice-mechanism-own.md),
[q-clk3dr is-harness-self-amendment-its-own-mechanism](q-clk3dr-is-harness-self-amendment-its-own-mechanism.md)),
the commit convention ([q-yiygh6 what-does-commit-own](q-yiygh6-what-does-commit-own.md)) and the
voice
([q-53jkvy is-the-voice-a-reply-speaks-in-its-own-mechanism](q-53jkvy-is-the-voice-a-reply-speaks-in-its-own-mechanism-owning-how-everything-the-person-hears-is-said-apart.md));
the verification set is delivery's to declare, the way of working with git and the facts the
session's and the harness's, the limit on work in hand pathfinder's.

The other ways, each with what it costs: a committed document listing every parameter, a second home
for each fact that drifts from the first, against R4 render an index on request; or nothing new,
the list staying in the harness skill's prose and the three readers unserved.

Two faults the reading met in the settings read, mended 2026-12-23 with their cases in
`test_inject_rules.py`: a value set in a local file holding no rule section was written, reported
and not read; a local file whose rules refuse gave every setting its default with no word of it,
and the run re-rendered the mechanisms' blocks at the defaults before it refused. The values are
now read from the local file's preamble whatever its sections hold, and a values table that cannot
be read refuses the run before anything is written.

Three more, mended on 2026-12-23, a script's fix each — two its judge named, the third found by
the maintenance pass in its sweep through a05ac097: `--set` wrote its row and then refused where
another row of the values table, or a condition, named a setting no mechanism declares; the run
over every source wrote an earlier mechanism's block before a later source's condition refused,
both against the settings edge's *refused and writes nothing*; and the refusals of the settings
read carried no source before their colon, so the update's message built from them read broken.
Now the run refuses what the settings or a condition refuse before its first source is written,
`--set` before its row is, and each such refusal opens with the source it is mended in. A
source's other faults — a rules file that does not read, a local override of nothing — stay its
own, and the sources before it land. Judged by one that did not write it: pass. Left, small, and
as it was before the mend in other orders: where the rules file of the mechanism declaring a
setting does not read, the refusal names the condition or the local row that leans on the
declaration, not that file; the check lists both.

Open: whether an answer whose home is a file of its own — the files closed to agents — is a row;
who declares the dials and the verification set
([q-z6agzf where-does-a-projects-verification-set-live](q-z6agzf-where-does-a-projects-verification-set-live-and-what-shape-does-it-take.md)).

The person, 2026-12-23, to Практика, a thought put as a question and no decision: «возможно
настройки надо удалить из локальных правил, разделяя некоторые из них по типам сессий, и выделить
в отдельный хранилище, который в распределенной форме харнесса будет управляться визуально, что
думаешь?» What it meets here, as Хранитель reads it, decided by nobody:

- **The values in a store of their own.** The declaration and the one table stand either way;
  only the home of a listed value moves, and an answer in prose stays a local rule. Both faults
  mended today came of the values sharing a file with the rules, their read hanging on the rules'
  parse; the mend cut that tie inside the one file. Nobody reads or writes a value but through
  `--settings` and `--set`, so the home can move later with no reader changed, at the cost of the
  installer's read and write, the format shelf, the edge's contract and a move in every tree that
  holds core.
- **Split by who works, never by where**, as the person said it in two steps, 2026-12-23, to
  Практика. First: «насчет разделения - я имею в виду например тот же judge - для /plan у нас одни
  правила, для /verify или проверки инструкций - другие», an autonomous session carrying its own
  settings of autonomy beside it, and «страница настроек в таком виде показывает как настроена или
  какие разрешения есть у каждого игрока в коллаборации». Then: «игроки это еще и сессии других
  операторов», «список что ты вывел это архетипы а не инстансы и они должны быть упорядоченнее»,
  «в идеале, не judge-plan а judge как часть настроек архетипа».
  - *One setting, one name.* `judge` is one setting, and no place of work has a setting of its
    own. Its value is held by an archetype of player; an instance — who, on which machine, in
    whose session — sets nothing and is only shown.
  - *The form has no place for it.* A setting acts by text installed into files every session of
    the tree reads, so an archetype's value can reach only what a script, a hook or the wake reads
    for that archetype. What differs between players today is mostly a permission and stands in
    prose or outside the tree: which session alone pushes, which builds and which verifies, what a
    program with no person may mend, read and write — in a local rule of roles, in a host's
    scheduled task, in the command a program is started with. A row for a permission would say
    what holds it, text or a program.
    Decided since: each slice — what one kind of session gets of the harness — is an installation
    of its own, its entry file written by the installer *(the user, 2027-01-02,
    [q-5jy2c3 what-is-a-method](q-5jy2c3-what-is-a-method-a-root-question-with-the-ring-that-works-it-and-the-records-it-keeps-and-what-is-a.md#decisions)
    decision 8)*; nothing of it is built, and what it changes of this reading is not weighed.
  - What an archetype is, and its values with their home — the local rules beside the dial — are
    settled in
    [q-p4sdnv what-is-an-agent-role-and-which-mechanism-keeps-roles](q-p4sdnv-what-is-an-agent-role-and-which-mechanism-keeps-roles.md),
    decisions 5 and 6 (the person, 2026-12-25); whether the values later leave that file, and how
    the table shows them, is this question's.
- **The voice is no listed setting for now**: «Лема ползунком пока не будем» (the person,
  2026-12-23, to Практика). It stays a local rule.
- **Managed by sight.** A page over the store, writing by the same call and never a second home;
  the page is
  [q-pcnqd5 how-does-the-person-see-the-whole-state-of-the-work-at-a-glance](q-pcnqd5-how-does-the-person-see-the-whole-state-of-the-work-at-a-glance-the-questions-as-a-graph-the-records.md)'s,
  what a server writes
  [q-cn7gef which-kinds-of-record-are-written-through-the-server](q-cn7gef-which-kinds-of-record-are-written-through-the-server-and-which-travel-with-the-code.md)'s,
  and it meets the product document's G3 the agent is the interface.

Next: asks the person — whether the settings table takes open answers in this form, a committed
document is kept, or nothing is built; and whether the values leave the local rules file for a
store of their own now, or when a page or an archetype's own values are built over them. On the
first, Хранитель drafts the format shelf's text and the edge's contract and puts them to the
person before anything is written. The archetypes' values have their home, the local rules beside
the dial, by q-p4sdnv what-is-an-agent-role-and-which-mechanism-keeps-roles, decision 6, and their
form by q-jmphl2 how-does-passes-py-learn-which-archetype-is-calling, decision 1: `passes.py` holds
the decided values and reads from `GW_ARCHETYPE` what started the agent; a row there,
`program: breaker=1 · judge=always`, stands over them, and a tree whose values are the decided
ones carries none.

The settings table shows the archetypes' values, and the edge's promise of every setting in the
one table stands *(decision 1)*. Not built: `inject_rules.py --settings` shows the declared settings alone, and
the values `passes.py` holds, with a row of the local rules over them, are in no table. The
table's form is the format shelf's and its script the mechanism-shape mechanism's, both in Метод's
zone, and the values' declaring is delivery's, in Практика's: the build is handed to Метод with
the person's words, the split with Практика Метод's to agree. The edge's record names it under *Concerns* until it is built.

## Decisions

1. The settings table shows the archetypes' values, and the promise of every setting the tree has
   in one table stands — the user, 2026-12-27, asked which side gives way, the edge's record
   promising every setting in the table while the archetypes' values stand in none: «Таблица их
   показывает. Обещание остаётся». Not: the record excepting them as it does the dial, the table
   staying as built.
