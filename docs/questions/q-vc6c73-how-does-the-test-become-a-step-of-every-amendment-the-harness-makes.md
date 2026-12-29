# q-vc6c73 How does the test become a step of every amendment the harness makes?

- **record of** what it intends to become
- **part of** q-7f4anv
- **state** open
- **owner** [01-0019.0070 every-amendment-is-tested-before-it-lands](../tickets/01-0019.0070-every-amendment-is-tested-before-it-lands.md)
- **rung** self-improvement: the method
- **lean** 2026-10-24: minted as its slice of 01-0019, Planned
- **asks** the person, 2026-12-28
- **opened** 2026-10-26T15:07:48Z
- **struck** 2, last 2026-12-29T23:43Z

## Where it stands

An amendment to an instruction can be tested before it lands — the tracer did it once — but nothing
makes the test a step that every amendment passes.

Agreed: the test is a step of self-improvement between proposing an amendment and landing it, owned
by the mechanism shape, with no mechanism of its own *(the user, 2026-10-25,
[q-tt733j](q-tt733j-how-does-the-harness-amend-its-own-rules-by-stated-meta-rules.md#decisions)
decision 1)*; what the test is — its two layers, its cases, modes, runs, verdicts and author — was
accepted whole in
[q-7f4anv](q-7f4anv-how-is-an-amendment-to-an-instruction-tested-before-it-lands-against-which-cases-chosen-how-run-with-no.md)
*(the user, 2026-10-21)*. Built: the tracer,
[01-0019.0020 one-amendment-is-tested-end-to-end](../tickets/done/01-0019.0020-one-amendment-is-tested-end-to-end.md), done 2026-10-26.

Proposed only, by
[01-0019.0070 every-amendment-is-tested-before-it-lands](../tickets/01-0019.0070-every-amendment-is-tested-before-it-lands.md),
Planned: `/skill-up` and `/mechanism` carry an installed rule that an amendment passes its test
before it lands, the next amendment through either seen tested by someone who did not make it; the
cases and the runs declared as records, the case folder a door declared rather than held by the
leak check by hand. The ticket still has a self-amendment mechanism declared to own them; under
decision 1 that declaration is the mechanism shape's.

Until the bench makes that step, an instruction is tried by hand, on one fresh subagent that reads what a
session would (decision 1): whenever the person says so, and for every change to an instruction while the
tree's setting `trial` is on. An agent may judge a change too slight for it, and that judgement skips
nothing until the person has seen it; corrected terminology and the mending of a small, unambiguous
disagreement are the exception. Why every change, in the person's words: the models do not yet write rules
well, and a couple of wrong words may not look important and still change what an agent does.

It takes the place of the line *a rule's behaviour is tried on a fresh subagent that reads only what a session
would*, in the entry file from v117 and in `/judge` since v160, which named no moment and was read as
several subagents for a one-line change; the person handed that line to the role Метод *(2026-12-28, as
Хранитель quotes it)*. Refused: trying load-bearing changes alone, recommended here on 2026-12-28 — it let an
agent's own judgement of weight skip the trial unseen.

Waits on the person, 2026-12-30: whether `trial` is on in this tree. It is off until they say, the default.
On, each change to an instruction costs one subagent, and one more for each mending the trial asks for;
off, a rule is tried when they ask. Recommended: on.

Open: which amendments take the corpus audit, the test's other layer — every one, or only some. It is this
question's, what the auditor reads being
[q-gn6qmj how-is-the-corpus-audit-run-against-a-change](q-gn6qmj-how-is-the-corpus-audit-run-against-a-change-and-checked-by-planted-contradictions-and-a-run-on-the.md)'s
*(the person, 2026-12-30, as Аудит и обслуживание quotes it: «что читает аудитор - это один, когда он работает
это другой»)*. As planned an audit is 7 model calls, 6 of them over the whole corpus, about 200 kB each, if
the person takes the whole corpus ([its RFC](../rfc/01-0019.0030-the-audit-is-checked-against-planted-contradictions.md)).
Whichever amendments are left out, decision 1 bears on
it: an agent's judgement of weight alone skips no check unseen. It is put
to the person once the audit is built and what it catches is measured, not before.

Open too: the plan, with no RFC yet.

Next: the ticket waits on
[01-0019.0040 a-noticed-failure-leaves-a-case](../tickets/01-0019.0040-a-noticed-failure-leaves-a-case.md) and
[01-0019.0050 an-amendment-runs-on-the-skills-it-touches](../tickets/01-0019.0050-an-amendment-runs-on-the-skills-it-touches.md), both Ready
since 2026-11-20; its rule lands on the word of the person.

## Decisions

1. **An instruction is tried on a fresh reader when the tree's setting for it is on, or when the person says
   so; an agent's judgement that a change is too slight skips no trial without the person's look** *(the
   person, 2026-12-30: «правила стоит проверять, когда включена настройка проверки правил», «пара
   неправильных слов может не выглядеть важной, но менять поведение», «возможно за исключением мелких
   правок терминологии или починки други мелких однозначных расхождений»; then: «когда включена настройка
   проверки правил или когда я так сказал. суждение о "важности" нужно, но оно не дожно приводить к
   пропусканию проверки без моего взгляда»)* → R9 *a changed instruction is tried on a fresh reader* and R10
   *every changed instruction is tried*, in
   [mechanism-shape.rules.md](../../.agents/mechanisms/mechanism-shape/mechanism-shape.rules.md).
