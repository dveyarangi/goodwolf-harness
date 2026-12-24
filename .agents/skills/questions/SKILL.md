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
`--help` lists the calls, and after a call says what it takes. `ask` takes no text: what is asked
stands in the entry's `Where it stands`, written before the mark. `unask` is called as the decision is
recorded on the question, or, where nothing else waits on it, as a wait is sent to the session a
part was cut for. A refused call is fixed and called again in the same turn.

Free text goes in single quotes, which neither bash nor PowerShell expands; a text holding an
apostrophe goes in double quotes, with no backtick or `$` inside. A text holding both, as a
`realize` naming an answer whose name has an apostrophe, goes in bash in double quotes, each inner
double quote escaped: `"A7 \"It's here\""`.

## A raised question

**Look it up first**: besides the docs and the code, in the decisions waiting in the `## Decisions`
lists of the questions' entries, where a decision sits until it has a home.

**A question's rung.** `questions.py rung q-N '<ladder>: <rung>, ...' --session <tag>`; raise it
when a higher decision turns up, never lower it — the person may.

**A question's role**, where the tree's local rules hold a table of roles: the role whose zone the
answer falls in, read from what the question decides, never from who raised it; `none` where no
zone takes it. One other than its parent's is given at `open`, `--role <role>`, or later by
`role q-N <role>`; where the call says to tell a session, tell it the question and its record.

**A request** to build X: open *how to build X?* under the question X answers once X is accepted;
the ticket's plan answers it. A trivial request is settled by doing it.

**Where to open it.** One that bears on the current question — what that question cannot be
answered without deciding, or what the method's plan expects here — is opened `--between` the
current question's parent and the current question when answering it narrows the current one and
answering the current one contributes to it; when only the first holds, beside it, under the same
parent, with `depend <current> --on <new>`. One opened `--between` is raised from its parent's
rung to the lower's where that is higher.

**Outgrown words.** When the discussion on a question has moved past its words — it took in a
related topic, or found what it was really asking — `reword` it in the turn that notices. Reword
when everything under the question still belongs under the new words; open a parent when the old
question stays a distinct part of the wider one.

**A missing parent.** Size it by the questions it would serve — those that resemble the message —
never by the message. Test it: would you look under it for this question? `open` it under the
parent those questions share, `move` each of them you would look for under it, leave one you doubt
where it is, call `at` on it, and say in the reply which moved and which you left. Neither the
number of questions moved nor a second parent that would sit inside or around this one is a reason
to ask. Ask only when two parents would each take the same questions. Then the turn is uncharted,
and the ask names each parent you weighed and the questions it would take.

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
or the person drops it. **Do** close it `pruned` with its reason.

## Records

The shape of an entry and its body is [QUESTION-FORMAT.md](./QUESTION-FORMAT.md)'s;
read it before writing a body.
