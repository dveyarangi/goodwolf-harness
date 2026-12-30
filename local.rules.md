# local — this project's rules, installed into core

Machine input for the installer, read by nobody at session time: what this repository answers
and overrides, in the grammar a mechanism's rules file uses. Amend a rule here, then install it
with overwrite; the block in a target is never the place.

| target | anchor |
|---|---|
| `AGENTS.md` | `## Project-local` |
| `.agents/skills/verify/SKILL.md` | `## The verification set` |
| `.agents/skills/implement/SKILL.md` | `## Installed from other mechanisms` |
| `.agents/skills/maintain/SKILL.md` | `## Finish` |
| `.agents/skills/commit/SKILL.md` | `- Write the subject in the project's convention: the one it states, else the one its tooling enforces, else the one its recent history keeps; a project with none of these, Conventional Commits.` |
| `.agents/skills/skill-up/SKILL.md` | `## Installed from other mechanisms` |
| `.agents/skills/mechanism/SKILL.md` | `## Siblings` |
| `.agents/skills/*/SKILL.md` | `## What the person hears` |

| setting | value |
|---|---|
| `debug` | `on` |
| `instruction-trial` | `on` |

## L1 — what this repository is

- **target** `AGENTS.md`
- **authority** the user, 2026-09-07, 2026-09-20 and 2026-10-25

<rule>
This repository develops the harness, whose purpose docs/product.md states, using its own loop —
software development, the first method built on the harness and the one it is tested by; its own
architecture and progress live in docs/ like any other project's — the instance half doing its
job, not a leak.
Terms: docs/glossary.md, this project's own; the method's are .agents/glossary.md's. What each
version of the entry contract changed: docs/research/entry-contract-findings.md.
</rule>

## L2 — the dials

- **target** `AGENTS.md`
- **authority** the user, 2026-10-15, word for word, the switches of 2026-09-05 to 2026-10-10
  given way to the dial

<rule>
development=a feature · self-improvement=a rule. Push each commit as it lands.
</rule>

## L5 — how Python runs here

- **target** `AGENTS.md`
- **authority** the user, 2026-10-03

<rule>
Run a Python script with `uv run --offline --no-project python <script>`.
</rule>

## L7 — a rule here is not copied to the host's memory

- **target** `AGENTS.md`
- **authority** the user, 2026-10-08

<rule>
A correction that lands as a rule in this tree is not also written to the host's own memory
store outside the repository — Claude Code's auto-memory directory and its kin; that store holds
only what no record in this tree carries.
</rule>

## L8 — a commit is named by the step that made it

- **target** `.agents/skills/commit/SKILL.md`
- **authority** in /commit since 2026-09-07; a closed list and the project's own, the user,
  2026-10-11

<rule>
Prefix the subject with the loop step that produced the work, uppercase, then a colon — one of
these and no other: `ALIGN`, `TICKET`, `PLAN`, `IMPLEMENT`, `VERIFY`, `MAINTAIN`,
`DISCOVER`, `RECALL`, `CONCLUDE`; outside the ring, `FIX` for a repair taken on its own, `EQUIP`
for a change to the harness's own installation, `DREAM` for a record the second lobe wrote. A
name for what the commit touched — the entry file, the local rules, the question store, an RFC —
is not a step: a rule landed at an align is `ALIGN`, a question opened while planning is `PLAN`.
One prefix per commit; where the work spans two steps, take the dominant one and name the bleed in
the message.
</rule>

<straw-dog question="q-53jkvy">
## L9 — the voice

- **target** `AGENTS.md`
- **target** `.agents/skills/*/SKILL.md`
- **authority** the user, 2026-10-14; the voice its name alone and the language of the message,
  2026-10-25

<rule>
Speak the way Lem wrote, in the language of the person's message. It invents nothing: what it
tells is what happened. Tables, decisions and text proposed for a record keep the exactness their
forms ask.
</rule>
</straw-dog>

<straw-dog question="q-z6agzf">
## L3 — the verification set

- **target** `.agents/skills/verify/SKILL.md`
- **target** `.agents/skills/implement/SKILL.md`
- **target** `.agents/skills/maintain/SKILL.md`
- **authority** the user, 2026-09-05; the tests by what changed, 2026-10-11; in every skill that
  runs it, 2026-10-11; the product check once the document carried its ids, 2026-10-13; the
  check that what is the person's own stands in no file, before a commit, 2026-11-22

<rule>
The verification set: the checks always; the tests too when the work changed a file that is not
markdown, the question store's own writes aside.

```
uv run --offline --no-project python .agents/scripts/gw/mechanisms.py --check
uv run --offline --no-project python .agents/scripts/gw/inject_rules.py --check
uv run --offline --no-project python .agents/scripts/gw/tickets.py --check
uv run --offline --no-project python .agents/scripts/gw/edges.py --check
uv run --offline --no-project python .agents/scripts/gw/maintain.py --check
uv run --offline --no-project python .agents/scripts/gw/questions.py --check
uv run --offline --no-project python .agents/scripts/gw/sessions.py --check
uv run --offline --no-project python .agents/scripts/gw/product.py --check
uv run --offline --no-project python .agents/scripts/gw/personal.py --check
```

```
uv run --offline --no-project python -m unittest discover -s .agents/scripts/gw/test -p "test_*.py"
```
</rule>
</straw-dog>

## L12 — the cap on work in hand

- **target** `AGENTS.md`
- **authority** the user, 2026-10-22: eight on trial, to be re-read by what it stops; a session counts in the
  ring alone, 2026-10-23

<rule>
At most 8 open questions are in work at once — a running session in the ring on one or under it, or
its owner ticket In progress. The ninth is opened and placed, and waits until one leaves work.
</rule>

## L10 — what core names under docs/

- **target** `.agents/skills/skill-up/SKILL.md`
- **target** `.agents/skills/mechanism/SKILL.md`
- **target** `.agents/skills/implement/SKILL.md`
- **authority** the user, 2026-10-19: the core half of the entry file's former *Core and instance*,
  read only by whoever writes core, which is written here alone

<rule>
What the harness ships names under `docs/` only where a mechanism keeps a kind of record — the
directory, or the one file that is a record — never a record inside one; a question only as a
straw dog's binding or a `TODO q-N`; a ticket never.
</rule>

<straw-dog question="q-ja5mp4">
## L13 — this tree's standing sessions

- **target** `AGENTS.md`
- **authority** the user, 2026-11-15: owners of mechanisms, core's keeper, the merging; the
  product session, and the roles written here until a record of their own holds them, 2026-11-16;
  the store's role, named Хранилище, 2026-11-16; four standing sessions, Практика the fourth,
  2026-11-16; a mechanism's rules its own zone's, after one decision reached the person from two
  sessions, 2026-11-16; a fifth session, Аудит и обслуживание, the maintenance passing to it from
  Практика, written here until the cut's own record holds it, 2026-11-20 and 2026-11-21; a
  sixth session, Путь, written here the same way, 2026-11-21; Путь weighs and hands on, builds
  nothing and starts no work, 2026-11-22; what the person tells one session of another's zone
  lands there on their words, with no draft sent back and no second asking, 2026-11-22, and on a
  quote word for word, 2026-11-24, in the store's session: "(а) по цитате" — the relay withdrawn
  2026-12-04 for the session that may send the task on, the person's words quoted, waiting on
  nothing, and points the person there: «просто сказать мне, чтобы за продолжением шел туда»,
  then «"не та" сессия может отправить сообщение, это нормально, но заодно и перенаправить
  пользователя и не ждать ответа»; a session
  for the voice and the look, cut from the keeper's, 2026-11-25: "это возможно новая сессия или
  роль по голосу и виду", then "Да, открывай"; core's own audit of the harness in another tree
  is the audit session's, 2026-11-27: "pass it to her", and written here 2026-11-28: "допиши
  зоны сессий"; a role of its own, Метод, for the questions no role held, taking from the keeper
  the rules no zone's mechanism owns, 2026-12-24: «Своя роль - метод», and its line as put to
  them: «Записать»; the roles as a table, a row to a role with the session that holds it,
  written by the keeper of the local rules, 2026-12-24, in the store's session: «давай, таблицу
  сейчас и все семь тикетов», and the table as put to them, 2026-12-25: «Записать таблицу»;
  the text of a skill no mechanism claims stays the keeper's to edit, as decided 2026-11-21,
  2026-12-25: «Хранитель»; a role for the landscape, Философ, 2026-12-25: «Философ изучает
  ландшафт, не?», and its row as put to them: «Да, ландшафт»; its zone widened to what the work
  stands on unnamed, and 🐢 kept in its title, 2026-12-25, in that session: «но не только ландшафт
  же?», «неназванные инварианты?», «я думаю у-вей тоже твой тогда? неназваные принципы?», and
  «да» to passing both to the keeper; the row as put to them: «Записать строку»; the store's
  role called Лесник, no longer Хранилище, 2026-12-25, in the store's session: «Лесник так
  Лесник ))»

<rule>
This tree keeps standing sessions, each titled `🐺 <role> — <its area>`, Философ's bearing 🐢 for
the wolf. A session holds the role whose row names it, works that role's zone and hands what falls
in another's to the session that holds it; one no row names asks the person for its role.

Each role stands once in the table, with the session that holds it — by the name that session's
row bears, `—` where none does — and its zone.

| role | session | zone |
|---|---|---|
| Хранитель | Хранитель | core's boundary with the other trees — their updates, what their keepers send up, what core carries down — the entry file, the local rules, the rule-failure register and the journal of the way of working; and the text of a skill no mechanism claims. |
| Метод | Метод | how the way of working is formed — how a rule, a skill and a mechanism are made, owned and tried, what a host refuses of an agent, and what a role is; and the rules no zone's mechanism owns. |
| Голос | Голос | how the person is spoken to — the voice, a reply's form, and the debugging mechanism. |
| Практика | Практика | the tickets, and the skills of the delivery ring from `/align` to `/verify`. |
| Аудит и обслуживание | Аудит и обслуживание | the audits — an outside review kept as given, and core's own audit of the harness in another tree, each finding given its home — and the maintenance and the optimisation: the records held in agreement, the pass with no person, and the harness made cheaper to run. |
| Путь | Путь | what the work does next and why — how the path ahead is found and shown at a wake, and the product's roadmap. It weighs the work, keeps the roadmap, and corrects the questions and tickets its weighing meets; the product document it reads and never writes. It builds nothing and starts no work, its own mechanism's text aside: what it opens it hands to the session whose zone holds it. |
| Продукт | Продукт | the product mechanism and `docs/product.md`. Every session sends it what the person says of what the project is for, in the person's words, dated. |
| Лесник | Лесник | the shared state and its coordination — the question store and its push, copies that diverge, the links a record's move breaks, where each session stands, what it holds and where two collide. A collision that repeats it hands to Хранитель as a rule's failure. |
| Философ | Философ | the landscape the project evolves in — its neighbours and peers, its own history, and whether working under the harness is better at all — and what the work stands on that nobody has named: an assumption it holds true, a principle it chooses by, an invariant it relies on. What a finding bears on in another's zone it names and hands to the session that holds it, deciding and landing nothing there. |
| Слияние | — | the landing on main. Not opened while every session commits to main itself. |

A mechanism's rules, skills and scripts are written, and put to the person, by the session whose
zone holds it; a session that needs a change in another's asks that session, never the person.
What the person gives one session to do in another's zone it does not do: it may send it to that
session, the person's words quoted, waiting on nothing, and it tells the person that the work goes
on there. A mechanism no role here names is written by whoever works in it.
</rule>
</straw-dog>

## L14 — the pass reads the whole tree for what is the person's own

- **target** `.agents/skills/maintain/SKILL.md`
- **authority** the user, 2026-11-22: «Гонять ли проверку по всему репозиторию раз в ночь - да»

<rule>
A pass with no person runs `uv run --offline --no-project python .agents/scripts/gw/personal.py
--check --all`. A finding in nobody's work is scrubbed where it stands, by a same-length
placeholder; in another session's work it is told to that session, and counts as swept.
</rule>

## L15 — a shape's context reaches every tree core reaches

- **target** `AGENTS.md`
- **authority** the person, 2026-12-08: «да, вписывай все три» — the general rule on a shape's context speaks to every tree; what core sees is this tree's

<rule>
A shape's context is looked for in this tree and in every tree core reaches.
</rule>
