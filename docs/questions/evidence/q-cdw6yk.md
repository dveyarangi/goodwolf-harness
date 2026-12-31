# Evidence of q-cdw6yk

- **record of** what happened

## As it stood before the form — 2026-11-15

The user, 2026-11-15: "еще одна задача - правда уже не разрезания, а скила - это чтобы агенты
знали в каких случаях кому писать. запусти ка под-сессию, и либо спроси Оркестратор игры, либо
сам проверь когда агенты писали друг-другу по делу, а когда зря, чтобы мы смогли из этого
вывести правила".

What stands today: core's rules on a neighbour's work say when a session is told without asking
and say nothing of which messages are waste; game-delta wrote a rule of its own after a day's
messages were counted, its local rule "What one session sends another", 2026-11-11. The
evidence is gathered first, by a session started for it: which messages between sessions
changed what their receiver did, and which did not. It is written to
`docs/research/` and the rules are derived from it with the person.

## The evidence — 2026-11-16

[Messages between sessions — which were worth sending](../../research/inter-session-messages-2026-11-15.md):
1,011 messages read, 897 of them game-delta's, each judged by what its receiver did next; 98
cases there where a message was needed and not sent; game-delta's orchestrator asked once and
answered; eleven candidate rules, each with what it stands on. The keeper checked that the
commits and the report it names exist in game-delta; the counts were not derived again.

What it shows, as the keeper reads it:

- Four in five messages were useful, before game-delta's own rule and after it. The rule ended
  acknowledgements and halved duplicates; the share of waste did not move, because a new waste
  grew — a claim sent unchecked and stale on arrival.
- The larger loss is the message that was not sent: uncommitted work left in a file another
  session works in is the largest group, and it happens before any commit.
- A hand-off along a declared order, a break reported to its owner with the commit and the test,
  and a question were useful almost every time. A question needs no rule.
- Part of what the sessions wrote to each other is shared state — a hold while a suite runs, who
  touched a file, master red — which a record every session reads would carry once.

The candidates fall in three piles, the keeper's sorting and no decision: rules about a
message itself, which can be written now; shared state that belongs in a record or a hook and
goes to the align of the cut and to the store's server; and rules that need the roles' record
to say who the receiver is.

## Three gaps the person found in the landed rule — 2026-11-16

The user, 2026-11-16, of S10 an hour after it landed: "что такое 'session that has ended'? у нас
иногда ролевые сессии могут спать днями, это тоже их закроет? может надо убедиться что майнтайн и
никто другой не вытирает ролевую сессию (только когда она на самом деле изменилась или закрылась
из-за изменения ролей?) и еще как мы избедим ненужной болтовни? надо указать когда не писать
тоже, наверное?" — and: "и еще не хватает что писать пользователю".

What the code says of the first. A row reads *ended* in two cases the row does not tell apart:
the session concluded, or nothing was seen of it for three hours, when another session's wake
writes its row so (`sessions.py`, `SILENT_AFTER`); a row ended for seven days is removed
(`GONE_AFTER`), and a session that returns after that is registered anew, its position and what
it held gone. So a session that holds a role and sleeps an afternoon reads *ended*, and S10's
"never to a session that has ended" would have a neighbour keep from it what it must act on;
asleep a week, its row is wiped. The count's waste was mail to a session that had *concluded*;
the rule took the row's word for it, and the trial told its readers that *ended* means not
running, so it could not catch this.

Of the second: the rule names two things not to send, an acknowledgement and a status nobody
waits on. The count's largest reason a message was not worth sending is neither — what the
receiver could read from git or a record without the sender, 37 of 182 — and a broadcast that
changes nothing for its receiver is a fourth, 12.

Of the third: the rule says nothing of what a session tells its person about a message it sent
or received. In the count every receiver retold a broadcast rule to its person; in this session
each note from a neighbour was retold to the person at length.

Put to the person, not landed: S10 reworded on all three; and, told to the session that holds
the rows, that a row whose session holds a role is neither ended by silence nor removed.

The user, the same day, of the rule's rewording: "по правилу сообщений, нужно закрыть круг и
симметрию. если спросившая сессия попросила ответ - надо отвечать. если не попросила, но выглядит
так что она ждет работы или решения адресата - надо отвечать. если же нет, то пустую конфирмацию
не надо. спросившая сессия же должна говорить нужна ли ей конфирмация или ждет ли она
результатов работы." The rule as landed spoke of the sender alone. A fourth gap, taken into the
rewording: the sender says what it waits for; the receiver answers what asks for an answer and
what waits on its work or decision unsaid, and sends nothing to the rest.

The user, 2026-11-16, of the session mechanism's block in the entry file: "правила сессий
устанавливающиеся в agents.md какие-то огромные. они для умной модели?" Measured the same hour:
the block is 51 lines and 3,516 characters, the largest any mechanism installs there, and S10
alone 26 lines — written twice that day, each trial answering an ambiguity with more words. It
is paid by every session at every turn, and its detail is wanted at one occasion, writing to
another session. Put to the person, not done: the entry file keeps the rule's few lines, and what
a message carries on each occasion moves to where it is read at that occasion.

Of the point left open at decision 2 — whether a role's sleeping session is written only what
will still hold when it wakes — the session that holds the rows answered from what it saw,
2026-11-16: in the desktop app a message wakes the session it is sent to; its sends to an idle
session came back delivered, the turn started. A session in another permission mode holds a
message for its person's approval, and a remote or cloud session reports nothing. So where
sessions run in the desktop app a sleeper reads a message at once, and the clause would bear
only on the routes that hold a message. Not added to the rule.

The user, the same day, of where the block's detail goes: "всю необходимую в моменте инструкцию
должна нести agents.md, но сжато и с ссылками". So the detail does not leave for a skill a
session must remember to open: the entry file carries the whole instruction a session needs at
the moment, compressed, and links what it compresses.

## The person, 2026-11-21: should messages be grouped

The user, to the keeper, after a day of that session's messages: "а вот мы посылаем сообщения
каждый раз, действительно, а не стоит как-то группировать". Not a decision; a question on S10's
"one message per occasion".

What the keeper's own day shows, counted from its chat, 2026-11-20 to 2026-11-21: 17 messages
sent — six to the store's session, five to game-delta's keeper, three to the audit's, two to the
practice's, one to the product's. Fourteen of them waited for nothing: a change landed, a
decision recorded, a finding given its home. Each started a turn in its receiver. Within one
turn there was never more than one message to a receiver; the seventeen are seventeen occasions,
as the rule asks.

What the count of 2026-11-15 already said
([inter-session-messages-2026-11-15.md](../../research/inter-session-messages-2026-11-15.md)): the
surveyed sessions' common complaint was rules and news arriving one by one, several a day; one
batched message per session saying what changed for it was among the messages worth sending; the
sessions asked for batching, and it was "the sessions' ask, not yet his". game-delta's own L10
says one message to each receiver, never one per piece of news, where S10 says one per occasion
([q-t5vmk3](../q-t5vmk3-how-does-core-reach-a-recipient-tree-and-leave-it-working-at-a-first-install-and-at-each-update.md),
*A case, 2026-11-21*).

**Decided** *(the user, 2026-11-21: "Да, группировать")*, of the keeper's proposal as put to
them: what is urgent goes at once — a question, a break made in what the receiver runs, a
collision on one file, what the receiver would go wrong without now; the rest is held and goes
as one message to a receiver, when that receiver is written anyway or when silence would start
to cost it. The rule's text is the session mechanism's, written and put to the person by the
session that holds the store; until it lands S10 stands as written. *(2026-11-24: it landed the
same day, b14e1956.)*

## What the harness shows is not written — 2026-12-30

Brought by the role Хранитель, the register's entry
[*A message nobody waited on was sent, and its receiver retold it to the person — 2026-11-22*](../../rule-failures.md),
struck a third time: a task list that landed a row of the entry file closed on telling the row's
session. The person: «зачем в плане хода сказать аудиту про апдейт? разве мы не построили механизм
который автоматически оповещает об изменениях в начале его следующего хода?», then «недостаточно. надо
чтобы этого никто не делал».

**What the messages show.** Counted over this tree's transcripts: 290 messages with a wait line, 228
closing on `Waits: nothing`, 211 of those distinct. Forty drawn at random and read by their openings,
by the builder: one told a session only that its row of the entry file had landed, three or four more
gave the receiver nothing to do, and the rest gave it something — a finding in its zone, a correction, an
answer it had asked for. So a refusal of every message that waits for nothing, the register's first
proposal, would stop seven to nine useful messages for each idle one; not proposed.

**The first draft, and why it was cut.** It kept S10 whole and added a list of what is never written,
three paragraphs to the shelf and a second half to the wait line: S10 from 1,154 characters to 1,281,
the shelf from 2,358 to 2,963. With the rule and the shelf open, today's text and the draft chose alike
in eight cases: the shelf stops the message once it is read. With the rule alone, as a session has it
while it plans, one reader of today's text planned to tell Audit its row had landed, holding it as *the
person's settled decision in its area*; one reader of the draft planned none. The person, 2026-12-31:
«а что за добавки и раздутие?», then «подумай как добиться того же, уменьшив правило общения. и
проверь что what the harness shows it by itself агенты вообще знают».

**What agents know of it.** Nothing. The entry file, the skills and the shelf nowhere say that a
running session is shown a changed entry file: the words stand only in the harness mechanism's doc, the
hosts' records and the script, `entry_notice.py`. Two fresh agents asked from their loaded
instructions alone both said it is not stated and guessed; one read today's S10 as pointing the other
way, a message. A session learns it by being shown it: of this tree's thirty newest transcripts, nine
hold a notice. So the rule states the fact in place of a phrase that leans on it. It holds on the three
hosts the harness reaches (`docs/edge/hosts.md`).

**What the rule need not carry.** A cut, and a wait for the part cut, stand in S12; a unit taken over,
in S9; what each message carries, whom it goes to and the check against git, on the shelf, which a send
without its wait line is answered with whole. An acknowledgement, a status and an unsettled part all
fail one test, *what it must act on and would not learn without you*, and need no names of their own.

**The trial of the short rule**, on paper, each reader fresh. With the rule alone and eight planning
cases — a role's row landed, a stale quote in another's skill, an unsettled draft, a flag another waits
for, a decision settled, uncommitted lines beside another's, a message that waits for nothing, a cut —
two readers planned every message that was due and none that was not, the row's among them. With the
shelf open, a third chose rightly in the eight cases of the first trial. They stumbled on *at once*
read as a closed list and on *one message* read as one for everybody; both mended, and a fourth reader
of the text below, the rule alone, answered all eight as the first two had. No reader has had the rule
in a live turn.

**Not proposed.** A wait line that names what is the receiver's to do, `Waits: nothing; yours: …`, the
send refused without it: a change of the script and its tests for what the rule now holds by itself.
The shelf asks for it in five words instead, which answers DriftSense's line of 2026-12-14 too. A
strike after the landing brings the refusal back.

**Landed 2026-12-31, on the person's word, «Да, вноси» — S10**, 613 characters for the 1,154 before

```
Write to another session only a question, or what it must act on and would not learn without you: a
hook shows every running session, at its next turn, each changed passage of the entry file. At once
where it would go wrong meanwhile, as by a break you made in what it runs, your uncommitted work in
a file it works in, or a commit that took its uncommitted lines; the rest in one message to it
before you fall quiet. Answer only what asks for an answer or waits on you. Tell the person of a
message only what it changes for them. Before writing one, read the messages shelf,
`.agents/skills/recall/MESSAGES.md`.
```

**Landed with it — the shelf, `.agents/skills/recall/MESSAGES.md`**, 1,996 characters for the 2,358 before: *Receiving*,
*What is not written* and *What the person is told* go, S10 saying each

```
# Messages between sessions

Tier 2: read when writing to another session, or answering one. This shelf owns what a message
carries; the entry file's rule says when one is written.

## Whom

Write to the id the session's row gives. The row of a session that holds a role bears its own name
and reads running while the session sleeps, so it is written to asleep. A session whose row reads
ended, named or not, is not written to: read what it left, then take the matter to the person.

## What is written, and what each carries

- **Your uncommitted work in a file it works in, or a commit that took its uncommitted lines** —
  the file, the lines, when they will be committed or, once a commit took them, where they stand.
- **A break you made in what it runs or lands** — the commit, the failing check, when the mend
  lands.
- **A step of an agreed order done** — the commits, what the person approved and what not, what
  the next step waits on.
- **A change landed that it carries further** — the commits, what in its work they change, and
  what it takes up from them.
- **A cut** — the part's question, the session it is cut for, and what in the part the receiver
  stands on, holds or carries a wait for. Sent at once.
- **A wait you carry for a part cut for it** — what is to be decided, its options, its record. Sent
  at once.
- **A settled decision of the person it must carry out** — their words, dated, and where they are
  recorded if they are; passed as what was said, never as leave to act: what needs the person's
  leave the receiver takes from the person.

## Before sending

Check a claim about another's lines or a commit against git; what neither git nor the record
settles goes as a question. A message carrying several pieces lists each with its record. A
correction replaces the one it corrects and says so. Say what the receiver does on it. End with
what you wait for, a line of its own: `Waits: an answer`, `Waits: the result of work` or
`Waits: nothing`.
```
