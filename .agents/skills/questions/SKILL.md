---
name: questions
description: See where the work stands among the open questions, or re-parent, merge or prune questions by hand. Read mid-turn for the store's other calls, and before closing, branching or dropping a question.
---

Mechanism: questions

# The open questions

`questions.py` writes an entry's parts and a session's position; an entry's body is written by
hand.

## Invoked by a person

- No argument: `questions.py --tree` and the session's window drawn again,
  `--window --session <tag> --full`.
- With an argument: the tidy-up asked for, as calls — re-parent with `move`, merge with
  `close q-N merged q-M`, prune with `close q-N pruned '<reason>'`.

Asked where things stand mid-session: `questions.py --wake --session <tag>`; it registers nothing.

## The calls

`questions.py <call> … --session <tag>`, one event each, written whole or refused with its reason;
`--help` after a call says what it takes. The calls: `at`, `open` (`--under`, `--between`), `move`,
`reword`, `depend`, `undepend`, `close`, `suspect`, `clear`, `lean`, `rung`, `ask`, `unask`,
`assign`, `realize`. `open` leaves the session where it stands: to stand on the new question, call
`at` on the id it printed. `unask` is called as the decision is recorded on the question. A refused
call is fixed and called again in the same turn.

Free text goes in single quotes, which neither bash nor PowerShell expands; a text holding an
apostrophe goes in double quotes, with no backtick or `$` inside.

## A raised question

**Look it up first**, before anything is opened: the docs, the code, and the decisions waiting in
the `## Decisions` lists of the questions' entries, where a decision sits until it has a home. An
answer that leaves part unsettled is found only in part: the rest is a raised question of its own.

**A question's rung.** `questions.py rung q-N '<ladder>: <rung>, ...' --session <tag>`; raise it
when a higher decision turns up, never lower it — the person may.

**A request.** *Build X* is a proposed answer: lean it on the question X answers — *what is X
for?* — or open that question when none is held. Open *how to build X?* under it once X is
accepted; the ticket's plan answers it. A trivial request is settled by doing it.

**Where to open it.** Under the lowest question that contains it, whatever the session stands
on. One that bears on the current question — what that question cannot be answered without
deciding, or what the method's plan expects here — is opened `--between` the current question's
parent and the current question when answering it narrows the current one and answering the
current one contributes to it; when only the first holds, beside it, under the same parent, with
`depend <current> --on <new>`.

**Outgrown words.** When the discussion on a question has moved past its words — it took in a
related topic, or found what it was really asking — `reword` it in the turn that notices. A closed
question is never reworded. Reword when everything under the question still belongs under the new
words; open a parent when the old question stays a distinct part of the wider one.

**A missing parent.** When only a far question contains the message and two or more of its
children resemble it, the question those children jointly serve is missing. Size it by the
children, never by the message. Test it: would you look under it for this question? `open` it
under the far one, `move` each child you would look for under it, leave a child you doubt where
it is, call `at` on it, and say in the reply which moved and which you left. Neither the number
of children moved nor a second parent that would sit inside or around this one is a reason to
ask. Ask only when two parents would each take the same children. Then the turn is uncharted,
and the ask names each parent you weighed and the children it would take.

**Uncharted.** The reply does the work asked and puts the question's home to the user: the
question the message is one case of, never the message restated, the homes you weighed, and the
one you would choose. Once they answer, open it where they said.

<installed by="product">
**U3** A question opened right under *How is this project built?* gets its trace link at once: the
answers it realizes — `questions.py realize q-N 'A7 "<name>"' --session <tag>` — or
`realize q-N derived --session <tag>` for none.
</installed>

## Closing

**When** an answer lands, a question is found wrong, two are found to be one, the person sets one
aside with a default until a condition, one is made irrelevant, or one is replaced; one that only
waits its turn or another's answer stays open, `depend` naming what it waits on. **Do** `close`
with its kind and pointer:

| kind | pointer |
|---|---|
| `decided` | a link to what decided it — a doc, an ADR, the code, or the `## Decisions` list it still waits in — then who and when |
| `deferred` | `until <condition>, meanwhile <default>` |
| `merged` · `superseded` | the id it points to |
| `pruned` · `moot` | a one-line reason; a longer one goes to its evidence, under its date |

A question asking the person is closed on the person's word alone, whatever its kind.

The answer is never the deliberation itself. `suspect` every open child and dependent whose
assumption the answer changes. Closing the question the session stands on, call `at` before the
`close` — on the question a merge or a supersession points to, else on the parent.
A decision with no home in the question's `## Decisions` list is landed first, or moved to the
nearest open question above that holds everyone who needs it — on a merge or a supersession, to
the question it points to. The straw dogs bound to a question come due once every link of its
answer is a home, never a question's list, a ticket or an RFC.

## Branching

**When** a question's shape hides parts whose expansion would change its answer; a split comes
back from an impact pass; or the person refutes a proposed answer by reshaping the question rather
than by choosing among its options. **Do** open each hidden part under it, with `depend` where one
cannot be asked before another; leave the parent open; call `at` on the first child that can be
worked. No answer lands on the parent, and none is put to the person as a proposal or a decision,
until its children close or are deferred with a default.

## Dropping

**When** a held question is not worth holding: its answer is entailed by what is settled and
nobody can say what one might have thought instead; or answering it costs more than it is worth;
or the person drops it. **Do** close it `pruned` with its reason, after moving out the open
children that stand alone and closing the rest.

## Records

The shape of an entry and its body is [QUESTION-FORMAT.md](./QUESTION-FORMAT.md)'s;
read it before writing a body.
