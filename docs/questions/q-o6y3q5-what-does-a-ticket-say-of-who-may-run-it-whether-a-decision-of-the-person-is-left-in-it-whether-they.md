# q-o6y3q5 What does a ticket say of who may run it: whether a decision of the person is left in it, whether they released it to an agent with no person, and how it comes back to them?

- **record of** what it intends to become
- **part of** q-ggpx2r
- **state** open
- **role** Практика
- **rung** development: load-bearing, self-improvement: the method
- **asks** the person, 2027-01-01
- **opened** 2027-01-01T20:49:49Z
- **struck** 0, last 2027-01-01T20:49Z

## Where it stands

A ticket's `Type` is `HITL` or `AFK`, and the ticket format reads `AFK` as *merges unattended*. The
person reads it otherwise *(2027-01-01, said to the keeper at the align on
[q-5jy2c3 what-is-a-method-a-root-question-with-the-ring-that-works-it-and-the-records-it-keeps-and-what-is-a](q-5jy2c3-what-is-a-method-a-root-question-with-the-ring-that-works-it-and-the-records-it-keeps-and-what-is-a.md);
whole in its evidence, *The person on the abstraction — 2027-01-01*)*:

> тикеты в интерактивном методе все же я запускаю в ручную, AFK лишь указывает что в нем не осталось
> решений для меня. во вторых, автономный софтверный метод все равно будет иметь дело с HITL тикетами -
> методы не разнесены на разные проекты и смотрят в один пул. автономный софтвер метод должен будет
> уметь выбирать правильные тикеты - текущий АФК это набросок и держит тикеты которые я пока не готов
> передать автомату - и уметь эскалировать задачи в HITL.

Found in the tree that day: the glossary defines a HITL ticket and no AFK one; `/ticket` prefers `AFK`
where possible; `tickets.py` checks that `Type` is one of the two, and no script chooses a ticket by
it; of the live tickets 16 are `AFK` and 66 `HITL`; nothing in a ticket says the person has released
it.

So one field is asked two things — whether a decision of the person's is left in the ticket, and
whether an agent with no person may take it — and the person's words part them.

Proposed, not decided:

1. The format reads `AFK` as the person does: no decision of the person's is left in it. Who starts
   it, the line does not say.
2. A release is a mark of its own, a field written on the person's word alone, with who and the
   day; absent, the ticket is the person's to start. Not a third value of `Type`: a released ticket
   is still `AFK`, and one word for both loses which was meant. An agent with no person takes only a
   ticket that is `Ready`, `AFK` and released.
3. Coming back: an agent that meets a decision in a released ticket stops, turns its `Type` to
   `HITL` with the day and what is to be decided, and the release falls with it. The mark stands in
   the ticket itself: the store may be out of such an agent's reach *(the person, the same day:
   «автономные методы совсем необязательно будут вообще иметь доступ к вопросам или их созданию»)*.
   The cases of escalation the person wants worked apart *(«случаи эскалации (и их надо проработать
   отдельно)»)*; this says only where the mark stands.

Open: the three above, the person's; what reads the release — the agent's own choice of a ticket,
or a script that lists what it may take; whether a release names one automaton or any.

Next: the person hears the three and says.
