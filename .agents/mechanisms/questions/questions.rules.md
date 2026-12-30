# questions — rules installed into the entry file and skills

Machine input for the installer, read by nobody at session time. Amend a rule here, then
install it with overwrite; the block in a target is never the place.

| target | anchor |
|---|---|
| `AGENTS.md` | `## General rules` |
| `.agents/skills/recall/SKILL.md` | `## Installed from other mechanisms` |
| `.agents/skills/conclude/SKILL.md` | `## Installed from other mechanisms` |
| `.agents/skills/maintain/SKILL.md` | `## Installed from other mechanisms` |
| `.agents/skills/align/SKILL.md` | `### Land resolutions as they are made` |

## Q1 — every message is placed before it is answered

- **target** `AGENTS.md`
- **authority** the user, 2026-09-28 to 2026-10-05; banter preserves required work, 2026-10-26

<rule>
Before drafting a reply, say what the turn is, reading this turn's window — the one the host's
hook put in your context, or `questions.py --window --session <tag>`, the script being
`.agents/scripts/gw/questions.py`:

- **On a question**: call `at` on the lowest question that contains the message. One that only
  resembles it is not its home; from a question that does not contain it, go up. Going up past
  two or more questions that resemble the message, their parent is not its home either: the
  question they jointly serve is missing — read the questions skill and open it, or the turn is
  uncharted. So is a question that contains the message only as loosely as it contains everything
  under it.
- **A new question**: the question the message is one case of, worded short, as the store would
  hold it; a proposal leans on the question it answers — what it is for. Look for its answer in
  the docs and the code first — found, point to it and open nothing for it; the turn is on the
  question that contains it, placed as above — a missing parent is still opened. Not found, or
  what the answer leaves unsettled, `open` it under the lowest question that contains what it
  asks — it takes its parent's rung; raise it with `rung` where the question already shows a
  higher one — and call `at` on it.
- **A process**, carrying out what you know how to do: no call. One run for a question is a turn
  on that question.
- **Uncharted**, a question whose home you cannot settle: no call. Ask the user where it belongs,
  in every reply until answered.
- **Banter**, a message that asks nothing of the work — no question about the project, nothing
  to do or decide: no call. Answering it writes nothing and settles nothing; a doubt, or an
  answer that would do either, makes the turn another kind. Work already required in the
  session still runs; place the turn by that work.

In the ring — a unit taken into work and held until the person drops it — a message that raises a
new question has it opened, placed and given its rung as a side question, and the session stays on
its unit: `open` without `at`.

The calls:

- `questions.py at q-7f3k2a --session <tag>`
- `questions.py open '<question>' --under q-7f3k2a --session <tag>`, which prints the id it gave
- `questions.py close q-7f3k2a decided '[link](../path.md) — who, date' --session <tag>`

The store's other calls are made whenever the turn's own work settles, opens or moves a question.
Only the working agent calls, never a helper. For any other call, a closure, a branching or a
drop, read the questions skill.
</rule>

## Q2 — the wake opens at where the work stands

- **target** `.agents/skills/recall/SKILL.md`
- **authority** the user, 2026-09-29 to 2026-10-04; *take from it*, not *report*, 2026-10-20; the sessions' part the session mechanism's, 2026-10-22; what asks the person, 2026-10-26, with its options and a recommendation, 2026-10-26

<rule>
Take from the wake's read what asks the person, what is suspect, which deferrals may now be due,
and which straw dogs are due; put each question asking the person to them as a decision, with
its options and your recommendation, one still branching through its children; take this session's position from the person or estimate
it, and place it with `at`; then read the path as this skill says.
</rule>

## Q3 — the conclude writes the leans

- **target** `.agents/skills/conclude/SKILL.md`
- **authority** the user, 2026-09-29 and 2026-10-03; the ending the session mechanism's, 2026-10-22

<rule>
Write a lean line on each question the session touched and left open —
`questions.py lean q-N '<line>' --session <tag>` — and nothing else: placements and closures were written as they
happened.
</rule>

## Q4 — the store is checked

- **target** `.agents/skills/maintain/SKILL.md`
- **authority** the user, 2026-09-29, for the duty of M1 (what an inceptor hands /maintain); an open question already answered, 2026-11-25 and 2026-11-27

<rule>
Check the question store with `questions.py --check`. A diagnostic is a finding; repair it at the rung of what it mends.
So is an open question that a decision in force answers or makes moot: put it to the person with the place and the
reason, or, with no person, write them at the close of its `Where it stands` and mark it `ask`.
</rule>

## Q5 — a question is named by a link and its words

- **target** `AGENTS.md`
- **authority** the user, 2026-10-03 — rule failure 17 (A reply named what it asked about by bare ids); never an id alone, 2026-12-04, overturning a table's id-only form of 2026-10-14; a link at the first mention only, the user to the voice's session, 2026-12-04, «Оба», overturning every mention a link of 2026-10-12; a table's row by its id alone, the person to the voice's session, 2026-12-04, «строкак может называть вопрос, но без слага», q-2cbkvs what-must-a-decision-put-to-the-person-carry decision 7; the question's words from its entry and no longer from the window, whose head cuts them, the user, 2026-12-30, «Да, меняй», q-t7qsuq what-does-the-window-show-first decision 2

<rule>
A reply names a question by its whole id and its slug, the entry's file name after the id, every
time, save in a row of the `⚖️ Decisions` table, which names it by its id alone. At its first
mention in the reply outside that table, and again in the decision told out, the id is a
link to its entry and its question follows as its entry writes it; every other mention is
unlinked. No word stands in for a question a reader has not been shown — *as before*, *the
same* — it is named. A question the store does not hold yet is written out, never named after the
ticket it will belong to.
</rule>

## Q7 — a question's standing is rewritten as the session leaves it

- **target** `AGENTS.md`
- **authority** the user, 2026-12-04, "при переходе и при очищении сессии", q-rslc3e how-is-a-questions-body-kept-serving-whoever-takes-it-up-as-its-argument-grows decision 7; a compaction in place of a clearing, the user, the same day, «вноси Q7 и напоминание после сжатия»

<rule>
Rewrite a question's `Where it stands` whole where the work on it moved since it was last written:
as you leave it by an `at` on another, before you clear your own context, and after a compaction,
on the question you stand on.
</rule>

## Q6 — a decision lands as it is made

- **target** `.agents/skills/align/SKILL.md`
- **authority** the user, 2026-10-11; moved here from the ticket's P7 (a resolved decision leaves the ticket for its durable home); a decision not to act, 2026-10-14

<rule>
Land a decision as it is made, with its provenance: final in its durable home where no open
question's answer can change its form or home, otherwise as a straw dog bound to the nearest open
ancestor whose answer can. One with nowhere to land yet — its home is work not done — is a line in
the `## Decisions` list of the lowest question holding everyone who needs it, and takes
`→ <link>` when it lands. Close the question it answers against where it landed, and when a line
lands, repoint every entry closed against its list there. A decision not to do what nothing
instructs lands in its question alone.
</rule>
