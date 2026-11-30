# q-gus5k2 How is each area's knowledge kept apart, so a session holds its own area's context and the boundary stays clean?

- **record of** what it intends to become
- **part of** q-jz3mlm
- **state** open
- **rung** development: load-bearing, self-improvement: the method
- **opened** 2026-11-15T00:53:18Z
- **struck** 2, last 2026-11-16T13:19Z

## Where it stands

Sessions are split into roles so that each holds its own area's context and clutters no one
else's; that wants a clean boundary between areas and something that keeps it (the user,
2026-11-15).

Agreed: the architecture is cut where its load-bearing seams pass, and the roles follow the cut —
by the domain, never by who writes (the user, 2026-11-15, decision 1); the cut is rebuilt reliably,
not held (decision 2). A role is given paths, never part of a file; a file several roles write is
allowed while marked a straw dog in each of their maps, the person told what follows (the user,
2026-11-15, decision 3). A session editing a file in another role's path is told whose it is and
the edit recorded, never refused (the user, 2026-11-16, decision 4). A role's map holds paths, and
a mechanism where there is one; questions leave the map (the user, 2026-11-16, decision 5).

Built as the slices of
[01-0090 standing-sessions-each-answer-for-an-area](../tickets/01-0090-standing-sessions-each-answer-for-an-area.md):
the cut read against the work, Ready; each role in a mechanism of its own and the crossing told,
Planned. Decision 4's record of who touched a file waits on the store's server.

Open: the user's wish that a session see only the common installed rules and its own role's, not
another role's skills — a role-scoped entry file is one way, none weighed yet (evidence: *Each role
sees its own installed rules — the user, 2026-11-21*).

Next: the ways to scope what a session is shown are weighed and put to the person; that choice
waits on the person.

## Decisions

1. **The architecture is cut where its load-bearing seams pass, and the roles follow the cut** —
   the user, 2026-11-15, asked whether an architecture is cut by what it describes or by who
   writes it: "режем по тому, где проходят load-bearing швы )) или не знаю как тебе сказать - если
   есть напрашивающийся модуль - инкапсулируем его? вот по этому принципу. чтобы можно было писать
   в основном свое в свои файлы, и только чуть чуть в общие. это зависит от домена, а не от того
   кто пишет." A module that suggests itself is encapsulated; a session writes mostly in its own
   module's files and a little in the shared ones; the cut depends on the domain, never on who
   writes. A role owns whole modules, so re-cutting the roles moves no text. *Seam* is
   [the method's glossary](../../.agents/glossary.md)'s word, and *load-bearing seam* its
   proposed definition, which this decision stands on.
2. **The cut is rebuilt reliably, not held** →
   [q-jz3mlm](q-jz3mlm-how-does-a-project-cut-its-work-into-standing-sessions-and-how-does-the-cut-change-as-the-project-grows.md),
   decision 1: the roles recorded where they are seen, the attribution of instructions and zones
   visible to all and kept true, a zone shifted by the harness.
3. **A role is given paths, and a file several roles write is allowed while it is marked** — the
   user, 2026-11-15, asked whether a role is given paths alone or parts of files too: "роли
   приписываются пути. но давай не будем делать это жестким - если система не доконца
   мигрировала, это ок файлу принадлежать нескольким ролям, если это эксплицитно указано как
   собака, и пользователю сказано о последствиях. т.е конечная идеальная форма - свои файлы
   роли. вероятная частая - файлы меняют несколько ролей, до миграции." A role is given paths,
   never a part of a file. The form the cut is moved towards is every file one role's; a file
   that several roles write stands in each of their maps as a straw dog, said so in the record,
   with the person told what follows from it. That state is expected to be common until a tree's
   files have been moved apart.
4. **A session editing a file in another role's path is told, and the edit is recorded; it is not
   refused** — the user, 2026-11-16: "Б", of three ways put to them. At the moment of the edit the
   harness tells the session whose path it is; who touched the file is written where its owner
   sees it; a crossing repeated on one path is ground to propose shifting the zone or marking the
   file shared. Refusing was set aside as making the cut rigid, against decision 2. An
   instruction alone was set aside on the evidence: under such a rule in game-delta the largest
   group of messages that were needed and never sent gathered — uncommitted work left in a file
   another session works in, before any commit
   ([the count](../research/inter-session-messages-2026-11-15.md), "Where a message was
   missing"). It is built in parts: saying it at the edit needs a host's hook on file edits, and
   falls back to the commit where a host has none; the record of who touched a file waits on the
   store's server; counting the crossings is the pack's.
5. **A role's map holds paths, and a mechanism where there is one** — the user, 2026-11-16, asked
   whether decision 3 narrows the accepted map of "paths, mechanisms, questions" to paths alone:
   "пути и механизм, если он есть. но не факт что он есть )) надо сделать чтобы был всегда, даже
   если это просто скил - но всегда с описанием документа механизма, как минимум, даже если без
   скриптов". A mechanism named in a map stands for the paths its declaration lists as its
   parts, read by the script and written nowhere a second time. Questions leave the map: who
   stands on a question and who holds it is the store's and the rows' to say. That every skill
   has a mechanism, with its doc at the least, is recorded where the skills' ownership is asked
   — [q-gbt7cy](q-gbt7cy-does-each-skill-state-only-what-it-owns.md), decision 1.

Evidence: [q-gus5k2](evidence/q-gus5k2.md)
