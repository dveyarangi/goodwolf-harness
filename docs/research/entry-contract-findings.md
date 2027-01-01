# Entry contract evidence

Evidence and evolution record for the entry contract — the versioned instructions every host
supplies at session start, announced verbatim by the session's first reply. The contract itself is
[AGENTS.md](../../AGENTS.md); this record holds what changed at each version and why, so a session
announcing a version can find out what it announced.

The version covers the **core** part only: the announce line, the general rules, the loop, the
autonomy dial and its ladders (the switch roster until v92), and the `<straw-dog>` convention — `<temporary>` until v5.
The local block's values change without a bump.

**A recipient's line is not a version.** Since 2026-09-21 the harness mechanism stamps a
recipient's announce line `<repository>@<ref>, <date>` — the tag where the commit has one, the
short commit otherwise — so a recipient announces which core it holds and the check reads it
back. The hand-bumped version is the origin's, whose entry file cannot carry its own commit, and
this record keeps recording what each bump changed.

## v162 — 2027-01-02

**A reply says its question and its decisions' heading once.** *A reply speaks the method* no longer
asks which question the work is on: Q5 · a question is named by a link and its words, the questions
mechanism's, puts it at the reply's head. The table of waits loses its title, `⚖️ Decisions`, v36's,
which stood under the same heading since v144: of 192 replies with decisions since 2026-12-25, 128
carried both. Both texts grew shorter. q-u3466q how-many-tokens-does-the-replys-form-cost decisions 5
and 6, q-2cbkvs what-must-a-decision-put-to-the-person-carry decision 9, the person, 2027-01-02:
«надо укорачивать правила а не удлинять»; to the texts shown: «Вноси оба».

## v161 — 2026-12-28

**The dial has two states** — below it the agent settles and acts on its own; at or above it the
agent recommends and the person decides. The middle state, *at the dial it settles, and shows the
person before acting*, leaves with its line, and with it the line for above the dial and its glyph
💬, which stood nowhere else. The middle state did not say whether its showing waited for an
answer, the rest of the text already read *at or above the dial* as one, and all three occurrences
of the register's entry on a rule landed before the person's word fell at it. **Breaking** for a
tree that relied on show-and-go: its dial now means the person's word, and a rung it wants acted on
unasked is reached only by setting the dial above it. q-zwxe3l
does-a-decision-at-the-dial-wait-for-the-word-of-the-person, decisions 1 and 2, the person,
2026-12-28: «на пороге - рекоммендует, решаю я»; «так может уберем в принципе среднюю отдельную
строку?», and to the two lines shown: «Записать».

## v160 — 2026-12-28

**The judge's rule keeps its name and a pointer** — *The builder does not judge* is its name and
«Use `/judge` when needed»; who needs a judge, who the judge is, what it is given, how a rule's
behaviour is tried and the builder closing on the verdict leave the entry file for a skill, `judge`,
which no mechanism claims yet, and the skill gains the value for a program's agent, whose work
always has a judge. The line had been added to three times since v115 and every session paid for
all of it. q-7rmmpw how-is-produced-work-gone-over-again, decision 3, the person, 2026-12-28: «нет,
это перегруз. кому нужен судья и как его запускать надо положить в навык. в ентри файле оставить
основное правило, момент и указание на навык»; the line is in the person's own words, to a draft
that kept the first sentence: «зачем повтор одного и тогоже».

## v159 — 2026-12-23

**The rung chooses what a reply shows whole** — in *A paragraph shows what it stands on*, a text
whose decision stands at or above its ladder's dial is shown whole, one below it or landed as the
person saw it proposed by its header alone, with its commit; the list of kinds always shown and
the landed repeat go, the paragraph a line shorter. A landed block repeated the proposal the
person had just checked, and a question's change was shown whole beside it. q-bwmpw6
which-text-written-in-a-turn-does-a-reply-show-whole, the person, 2026-12-23, to the Голос
session: «да, решает ступень, и надо убрать повтор». The repeat it removes was v70's, below — the
user, 2026-10-11, rule failure *36. Landed changes were retold in prose, and instructions framed
as other text*; v70's other half, an instruction is any text an agent acts by, stands.

## v158 — 2026-12-16

**A judge reads only load-bearing work** — *The builder does not judge* asks for a judge where the
work takes a load-bearing decision or could break one, ten words more; a rule's behaviour is still
tried on a fresh subagent. The line asked for a judge with no exception, and would have contradicted
the trigger `/plan` and `/verify` took the same day (26b6ca4f). Tried on four fresh readers,
[q-7rmmpw's evidence](../questions/evidence/q-7rmmpw.md), *The builder does not judge narrowed*;
q-7rmmpw how-is-produced-work-gone-over-again decision 2, the person, 2026-12-15, to the Практика
session: «agreed».

## v157 — 2026-12-08

**The shape's context asks who consumes a shape** — *The shape's context* asks who consumes it and
what each consumer asks of it, and a closed list of names is tried on every consumer's use of it and
says what its cut loses. Its last sentence, "Look in this tree and in every tree core reaches", left
the general rule for local rule L15 of this tree: the person, refusing the first draft, «это правило
должно быть у клиента, а для него нерелевантно что там у нас ядро видит. правило должно быть про
всех». The register's "A list of names was proposed before its consumers were known — 2026-12-06",
from fimonitor.

**A decision's rung is not read from who asks for it** — *Autonomy*: a rung is read from what is
decided, never from the record that holds it, who asks for it or whose work it falls in. In
fimonitor a session took a peer's "shape it" as the work's rung and settled a load-bearing shape
itself, and handed a choice the person would see on screen to the zone that draws it; fimonitor's
register, "A peer's request lowered a question's rung — 2026-12-08". The person: «да, вписывай все
три».

## v156 — 2026-12-04

**A question's Where it stands is rewritten where the work on it moved** — Q7, installed from the
questions rules file (55d0eab0): rewritten whole as the session leaves a question by an `at`,
before it clears its own context, and after a compaction. q-rslc3e
how-is-a-questions-body-kept-serving-whoever-takes-it-up-as-its-argument-grows decision 7; the
person, the same day: «вноси Q7 и напоминание после сжатия».

**Q5 names a decisions-table row's question by its id alone** — Q5 a question is named by a link
and its words takes the exception v154 made, its first linked mention counted outside that table
(a61743c5). q-2cbkvs what-must-a-decision-put-to-the-person-carry decision 7; the person, to the
Голос session: «строкак может называть вопрос, но без слага».

Both landed by the Хранилище session; the bump is the Хранитель session's, the entry file's.

## v155 — 2026-12-04

**Never an id alone admits the exceptions another rule names** — it read "A rule that lets an id
stand alone yields to this one"; it now reads "save where a rule names an exception", the
exception said at the rule that makes it, as v154's decisions-table row does. The person, the
same day, to the Голос session: «Never an id alone за исключением исключений. так и напиши, а не
указывай в общем правиле конкретное исключение», then «понял, вноси»; landed by the
Хранитель session, the entry file's.

## v154 — 2026-12-04

**A row of the decisions table opens with its question's id** — the turn-end hook reads which
question waits from the id a row names; a row that named none let its wait be taken off. The
row's line beside the id says what it is, standing for the slug. The person, the same day, to the
Голос session: «строкак может называть вопрос, но без слага»; «понял, вноси». Recorded in
q-2cbkvs what-must-a-decision-put-to-the-person-carry, decision 7.

## v153 — 2026-12-04

**D3 named by its heading** — the sentence on a reply in a turn another session's message started
cited D3 by its id alone; it now reads "over D3 — a reply shows its machinery", as the entry file's
Never an id alone asks. The maintenance pass with no person found it, the Хранитель session
relayed it.

## v152 — 2026-12-04

**The wrong session may still send it on** — L13 of v151 corrected: the session given another
zone's task may send it to that session, the person's words quoted, waiting on nothing, and points
the person there. The person, the same day: «"не та" сессия может отправить сообщение, это
нормально, но заодно и перенаправить пользователя и не ждать ответа».

## v151 — 2026-12-04

**A task given to the wrong session is pointed home, not carried** — the local rules' L13: what
the person gives one session to do in another's zone, that session tells the person whose zone it
is and that the work goes on there. Gone: the quote relayed to the holder, its landing with no
showing, and its report back through the first session to the person. The person, of a session
that wrote another «Tell me what you land and I will tell the person»: «а надо чтобы если я даю
сессии не ее задачу, просто сказать мне, чтобы за продолжением шел туда», and, shown the text,
"Yes, land it" — [q-nqfpz2 what-do-the-standing-sessions-messages-to-one-another-cost-in-tokens-and-what-of-it-can-go](../questions/q-nqfpz2-what-do-the-standing-sessions-messages-to-one-another-cost-in-tokens-and-what-of-it-can-go.md).
Not tried on a fresh reader.

## v150 — 2026-12-04

**The rows are the ⚖️ table itself** — v149's rows, read as a table of their own, were drawn above
the ⚖️ heading, where the turn-end hook does not read: it starts at the first line opening with
⚖️ (`questions.py`, `_named_under_the_table`). The rows now stand in the `| ⚖️ Decisions |` table
that opens the frame, above the decision told out. The same quote and decision as v149; the
voice's session's correction, sent after v149 had landed.

## v149 — 2026-12-04

**A row under ⚖️ is one plain line** — in *A paragraph shows what it stands on*, a row of the
table above the next decision says what is to be decided, and no longer what it is about, where it
comes from and whose it is. The person, to the audit's session, sent on through the voice's:
«бля, Голос все переусложнил. идея была - главное - раскрывать следующее решение, второе - чуть
понятнее расписывать те что есть. а эта таблица вообще ломает рамку решений и вероятно и ее хук»
— [q-2cbkvs what-must-a-decision-put-to-the-person-carry](../questions/q-2cbkvs-what-must-a-decision-put-to-the-person-carry-so-that-it-can-be-decided-from-the-reply-alone.md),
decision 6. The wording is the voice's session's. Not tried on a fresh reader.

## v148 — 2026-12-04

**A rule is named by its id and its name where it is cited** — *Never an id alone* gains a
sentence for what has no slug: a rule by its id and the heading of its section in its rules
file, a decision or an answer by its number and the words that open it. The person, of the two
ways put to them — the installer writing the name into every block, some hundred and thirty
words more in the entry file, or the name given only where a rule is cited: "Только при ссылке".
The installed blocks stand as they are. Not tried on a fresh reader.

## v147 — 2026-12-04

**The head table leaves the reply's form** — in *A paragraph shows what it stands on*, two
paragraphs gone whole: the one-cell table of the turn's store calls, with its rows for the
question the turn ends on, one opened, one closed, a process, an ask and banter; and the row a
step of the delivery ring added to it. *A reply speaks the method* already has the reply say in
words which question the work is on and the method's step. Measured by the voice's session at
4.7% of recent replies, in its question of what the reply's form costs. The person, to that
session, of the two cuts put to them — a question linked at its first mention only, and the head
table gone with its rule: "Оба" — read at its source by the keeper and landed on the quote.
The link's half is the questions mechanism's, landed by the store's session; the head table's
rows in the debugging mechanism's rule were taken out by the voice's.

## v146 — 2026-12-04

**The sessions' table leaves the reply's form** — in *A paragraph shows what it stands on*, the
sentence that named the 🪢 table as the session mechanism's rule is gone, and a reply in a turn
another session's message started stands over the debugging mechanism's rule alone. The person,
to the voice's session, while the cost of the reply's form was being counted: "шапку 🪢 можно
думаю убрать уже, как и связанное с ней правила. агенты вроде работают нормально, не путаются.
шапка была нужна чтобы агенты видели друг друга, а я их" — read at its source by the keeper and
landed on the quote. The table's own rule is the session mechanism's, taken out by the store's
session; until that lands the entry file still carries it as an installed block.

## v145 — 2026-12-04

**Never an id alone** — a general rule, after *Two readers*: nothing is named by its number or
its id alone, anywhere, at least its slug standing with it every time; a rule that lets an id
stand alone yields. The person, to the path's session, whose replies had named the product
document's pains, causes and answers by their numbers until the person did not know their own
roadmap's row: "НИКОГДА НИГДЕ ВО ВСЕМ ХАРНЕССЕ - в скиллах, текстах которые ты мне показываешь,
в сообщениям другим агентам или где либо еще, никакие элементы не должны называться просто по их
номерам или id, всегда как минимум со слагом" — read at its source by the keeper and landed on
the quote with no showing first, as the local rules have it of a word carried between zones.
It stands over three installed rules until their sessions amend them: the ticket mechanism's
leave for a later mention by the whole id alone, the questions mechanism's for a table that
names a question by its id alone, and the session mechanism's table of sessions, each by its id
alone. Left open by the quote and put to the person: what stands with the id of a thing that
has no slug — a rule, a decision, an answer of the product document — and who sweeps the text
already written. Not tried on a fresh reader.

## v144 — 2026-12-02

**What waits on the person closes the reply, the next told out and the rest as rows that say
themselves** — in *A paragraph shows what it stands on*, the paragraph of the ⚖️ table written
anew: the waits are those marked on the session's question and the questions under it, a wait
marked as it arises; the next is told out once under the heading, with what was found, each
option's cost and the recommendation, up to three related ones together; the rest stand above it
as rows saying what each is about, where it comes from and whose it is. Gone with it: the next
step standing among the rows, *nothing said of why it waits*, and the carry of a wait from reply
to reply, whose straw dog retires. The words on reading the marks from the store are a straw dog
until the window shows them. Decided on the voice's question of what a decision put to the
person must carry, its decisions 1 to 5; the person, to that session, on the text shown whole:
"Оба да" — read at its source by the keeper before landing. Drafted there through `/skill-up`;
not tried on a fresh reader.

## v143 — 2026-11-25

**The decisions table is shown where such a turn changed it** — v142's sentence gains "save the ⚖️
table where the turn changed what waits on the user". The person, the same day, on reading v142:
"а, если ответ меняет список решений - показываем рамку решений, наверное? или всегда ее
показываем?"; put as changed-only, always being the reprinting v142 removed, and accepted: "Да,
вноси". Drafted through `/skill-up`; not tried on a fresh reader, the sentence it joins having
been tried the same day and the clause landing as the person read it.

## v142 — 2026-11-25

**A reply to another session's message carries no table and no frame** — in *A paragraph shows
what it stands on*, standing over S4's table of sessions and D3's of commits; text such a turn
wrote is shown under its header in the next reply to the person. The person's words, to the
store's session and sent on to the keeper word for word, read at their source: "надо передать кому
надо что в ответе на сообщения других сессий не надо заново печатать шапку и решения и вообще все
рамки". Landed on the quote with no showing first, as the rule of roles has it. Tried on a fresh
reader before it landed: it dropped every table and the landed rule's frame in such a turn and
showed the rule in the next reply to the person; a turn its own helper's return started kept the
whole form, the sentence naming another session's message alone. Left by the text to judgement:
the marks a paragraph ends with, which the reader kept.

## v141 — 2026-11-24

**A promise made in a reply is the straw dog's signal too** — in *Straw dogs*: *not yet*, *until*
and their kin are the signal "in your own text, or in a reply about it". The person's thought,
sent up from a production tree on 2026-11-24, where a session told them stopgap rules would go
once core carried its own and wrote it nowhere; their word to the keeper the same day:
"добваляй правило обещаний". The first draft added a second sentence of thirty words, written
without `/skill-up`, and was refused for its size; read through the skill it became three words,
", a reply included,". Tried on a fresh reader before it landed: those three caught the case and
also fired on a reply's passing "for now" that concerns nothing written, so the words became "or
in a reply about it" — six.

## v140 — 2026-11-21

**A finding that a thing cannot be done is told with its ground and an offer** — beside *The
builder does not judge*, in its straw dog: a finding of the agent's own that a thing cannot be
done or read is told with what it rests on and an offer of `/discover`, and the person decides
whether it runs. From a recipient's case of 2026-11-17, the runner of an experiment telling the
person a thing could not be read where a second derivation in the same data read it, the
register's entry on the builder trying its own rule. Two heavier forms were refused by the person
— every result of an experiment read by a subagent, as too sweeping; a subagent reading every
such finding before the person hears it, as a setting that lessens the person's agency, off until
a mechanism owns it — and a first text placed in `/discover` itself, since the occasion comes
with no skill open *(the user, 2026-11-17 and 2026-11-21)*. Tried on a fresh reader given the
entry file alone, three situations: two findings that a thing cannot be done, one resting on a
single derivation and one on the tool's own stated limit, and one finding that a thing works. It
gave the ground and the offer in both of the first, ran nothing, and made no offer in the third.
The offer is the same whether the ground is weak or firm; what differs is the ground as told.

## v139 — 2026-11-21

**Messages between sessions are grouped** — S10 no longer asks one message per occasion. A
question, a break made in what the receiver runs, uncommitted work in a file it works in or a
commit that took its uncommitted lines, and what it would go wrong without now go at once; the
rest — a step of an agreed order done, the person's settled decision in its area, a change
landed that it carries further — is held and goes as one message to that session, when it is
written anyway, when holding it longer would cost it, or before the sender falls quiet. The
person's decision *(the user, 2026-11-21)*, after the keeper's day was counted: seventeen
messages, fourteen of them waiting for nothing, each starting a turn in its receiver, with never
two to one receiver in a turn — the count of 2026-11-15 had already shown sessions asking for
news in one batch. Written by the session that holds the store and tried by it on a fresh reader
across eight events of a working day; the reader's one gap, the sender falling quiet, went into
the text. Recorded on the question of when a session writes to another.

## v138 — 2026-11-17

**The principle on the reader names both readers** — *A capable reader* becomes *Two readers*.
What an agent reads — an instruction, a record, a message to another session — is written for a
capable model, as before; what the person reads — a reply, and whatever is put to them to decide
— is written in the project's voice, which its local rules give. The person's amendment *(the
user, 2026-11-17)*, after a text put to them for acceptance was told in the records' voice and
they asked twice what they were to accept: the register's entry on a long session's replies
leaving the voice, struck a second time. Core still holds no voice: the sentence names where a
project gives it, and the person said the same day that the voice stays in the local rules.
Not tried on a fresh reader: the failure is a long session's, which a fresh reader does not
reproduce.

## v137 — 2026-11-17

**The rule on messages compressed, its detail on a shelf** — S10 in the entry file is eight lines
where it was twenty-six: what is written and when, to whom, what is answered, what is not sent,
what the person is told, and a link to the shelf that says what each message carries. The session
mechanism's block had become the largest any mechanism installs, and the person asked whether it
was written for a capable model: the entry file is to carry the whole instruction a session needs
at the moment, compressed, with links *(the user, 2026-11-16)*. Tried on two fresh readers free to
open the shelf, over the twenty situations of the two earlier trials, and judged against the
readers of the full text: the same outcome in all twenty; both opened the shelf at the first
message they had to write. Three things the judge put back into the paragraph, each decided
before a shelf is thought of — *before your turn ends*, *at once*, *or your decision* — and the
object of *check a claim* restored.

## v136 — 2026-11-16

**A rule closes its loop** — a new principle among the general rules: where a rule has one party
produce what another relies on — a record and its reader, a hand-off and its taker, a question
and its answer — it says what each does, or names the rule that tells the other. The rule on
messages had told the sender what to write and nothing of what the receiver owes, and the person
supplied the other half by hand; asked for as a root principle, and widened by them from an
exchange of messages to any producer and consumer *(the user, 2026-11-16)*. A straw dog while
it is open which rules about rules the mechanism shape takes from the entry file.

## v135 — 2026-11-16

**The rule on messages closes its circle** — S10 reworded the day it landed, on four gaps the
person found. *Never to a session that has ended* took a row's word, and a row reads ended after
three hours of silence: a session that holds a role is written to asleep, any other only while
its row reads running. What is not written gains what the receiver reads from git or a record
without the sender and news that changes nothing for it — the count's first and fourth reasons a
message was not worth sending. The sender says what it waits for, and the receiver answers what
asks for an answer and what waits on its work or decision unsaid, and sends nothing to the rest.
And a session tells its person of a message only what it changes for them. Tried on a fresh
reader over ten further situations and judged by another: right in all ten, three rewordings
taken where the words permitted a second reader otherwise *(the user, 2026-11-16)*.

## v134 — 2026-11-16

**What one session writes to another** — the session mechanism's S10 joins the general rules: a
question, and what the receiver must act on or would go wrong without — uncommitted work in a file
it works in, a break made in what it runs, a step of an agreed order done, the person's decision
in its area once settled — to the id its row gives and never to an ended session; a claim checked
before it is sent, a guess sent as a question, one message per occasion, no acknowledgement and no
status nobody waits on. Written from
[a count of 1,011 messages between sessions](inter-session-messages-2026-11-15.md), each judged by
what its receiver did next, and of 98 that were needed and never sent, in a recipient with nine
standing sessions and in this tree. Tried on a fresh reader beside one that had only S9 and the
commit rule, over ten situations drawn from the count, and judged by a third: five situations
improved, none worsened, five rewordings taken. Shared state — a hold while a suite runs, a
broken main — is left out as a record every session reads, never a message to each, and a change
to a contract others read is left out untried *(the user, 2026-11-16)*.

## v133 — 2026-11-09

**Every occurrence names its host and model** — *Self-improvement*'s keeping of the register gains
that each occurrence, the first and every strike, names the host, the model and the time it
happened under, as its source recorded them, in one line under a `**Source**` label, linked to its
case where it has one; `rule_failures.py --check` checks the form. The user asked that the model
behind each violation be recorded, and chose the single line over a separate attribution paragraph
*(the user, 2026-11-09)*. That the check runs by hand until it joins the verification set is a
straw dog bound to q-0037.0012.0011.

## v132 — 2026-10-29

**A drift repair's subagent carries the bounds** — M2 gains *by a subagent briefed with the same
bounds* and *a file another session has changed and not committed is that session's work*: a
subagent sent to seek the same drift across the mechanisms' docs, its brief naming no limit of whose
work a file was, wrote over a paragraph another session had changed and not committed *(the user,
2026-10-29)*. The scheduled pass's section of `/maintain`, G1 and G2, carried the same two bounds
and was tried five times that day on a clone; M2 itself was not tried apart.

## v131 — 2026-10-27

**Local usefulness does not authorize bypass** — the user added, word for word, a general
meta-principle: "A locally plausible or useful action does not authorize bypassing an applicable
harness directive." The addition followed work that extended commit-refusal behavior without
presenting the choice, omitted required displays of instruction changes, and published code whose
referenced governing section remained uncommitted. That work was reverted. The autonomy dial
remains in force; this addition introduces no approval stop at every phase of the delivery ring.

A fresh reader given only the amended entry file rejected a helpful, reversible shortcut that
would omit a required presentation or checkpoint despite passing tests, and found no requirement
for permission at every ring phase. This single reading does not establish reliable compliance
in a long session or provide mechanical enforcement.

## v130 — 2026-10-26

**Banter preserves required work** — Q1 limits the absence of writes and decisions to answering
the message itself; work already required in the session still runs and determines the turn.
A first greeting led an agent to read part of `/recall` and omit its result; the person accepted
this clarification at the boundary between the message and the session's obligations. Reinstalled
from the questions mechanism *(the user, 2026-10-26)*.

Three fresh reader replays used snapshots of the entry file, the same `/recall` and the first
greeting's wake and git evidence: one with v129, one with v130, both at the final reply after the
reads. Both supplied work state and a recommendation; v129 marked the turn banter, v130 a
process. A third reader under v130, with `/recall` already completed and no required work left,
answered an ordinary thank-you as banter. The original omission was not reproduced; these runs
do not establish a change in its frequency or verify every claim in the readers' project reports.

**Live counterexample, 2026-10-26.** The next fresh Codex chat announced v130 and read `/recall`,
but ended under `banter` with only the count in work and the absence of a chosen task. The person
brought the reply; an independent reader checked its tool trace. The recommendation was omitted
again. The clarification did not prevent this recurrence; the three earlier replays had not
tested the autonomous path from the first greeting to completion.

## v129 — 2026-10-25

**A neighbour's decision is left to it** — S9 gains that a decision on another running session's
question or unit, read from what it decides, is that session's to put to the person, though its
message brings it, and enters no table of this session's replies: rule failure 55, struck by a
session that tabled the written queue's fate when the session on that question told it of a
drift; reinstalled from the session mechanism *(the user, 2026-10-25)*.

## v128 — 2026-10-25

**A change is shown before and after** — the proposed-text form gains that a change to text
already written shows the old passage under *Before* and the new under *After*, and every header
the lines removed and added in the file, `−N +M`; for now in the entry file's reply form, bound
with it to the voice mechanism's question *(the user, 2026-10-25)*.

## v127 — 2026-10-25

**An amendment takes the strongest form that will hold** — Self-improvement's first rule no longer
assumes a missed rule was worded wrong: the amendment is a check, a hook or a gate where one can
hold the rule, a rewording where none can, and an entry struck a second time takes a mechanical
amendment. The evaluating agent in xuanxue-cabinet set the register against the project's rule
*an error is fixed with its cause and a mechanism* and found the register's answer the weaker; of
37 landed amendments about 13 were mechanical *(the user, 2026-10-25)*.

## v126 — 2026-10-25

**Drift met at the dial, repaired** — the reply form loses *a record out of agreement … under
`| 🍂 Drift |`*, which M2 replaced; and three rules stop reading the written queue as the order of
the work, after q-0037.0019's decision 7: Q2 reads the path, P12 reads the live tickets before
minting, `/ticket` lets the person set a ticket aside rather than queue it *(the user, 2026-10-25)*.

## v125 — 2026-10-25

**Found drift is sought everywhere** — M2 gains *and the same drift is then sought wherever it can
stand*: the agent found one rule still reading the withdrawn queue and missed four more until
another session showed them *(the user, 2026-10-25)*.

## v124 — 2026-10-25

**A register entry carries no number** — *Keeping the register* gains that an entry is headed by
what failed and its date, with no number, and is cited by that heading. Occasion: five numbers of
the rule-failure register given twice in four days by sessions running at once, each pair met as
drift and renumbered by hand; older entries keep their numbers *(the user, 2026-10-25)*.

## v123 — 2026-10-25

**Drift is repaired where met** — the maintenance mechanism's M2 installed under *General rules*
and into `/recall`: drift, a record silent on which side wins among it, is repaired where met by a
subagent, below the dial, in one's own work or nobody's; in another session's work it is told to
that session; at or above the dial it is a decision marked 🍂. `/recall` loses *report drift rather
than fixing it*. Occasion: q-0037.0010.0009.0007, the front page promising repair where a session
meets it while the rules forbade it or let it be listed *(the user, 2026-10-25)*.

## v122 — 2026-10-25

**A thing is said by what it is** — *A reply speaks the method* gains *it says what a thing is,
never an id in its place*, in the speech rule that stands whatever `debug` is, not in debugging's
keep-it-out rule, which stands only at `off`. Occasion: rule failure 81, a reply in a record's row
ids, struck the same day by a reply in the debugging rules' ids *(the user, 2026-10-25)*.

## v121 — 2026-10-25

**What debug shows is installed, not read** — the reply form's `debug=on` parts leave the entry
file for the debugging mechanism as a pair swapped by the `debug` setting: D2 at `off`, a reply
keeping its machinery out — taking *A reply speaks the method*'s *not told* and *names no script*
sentences; D3 at `on`, the 💡 🕯️ 無 marks, the footnotes, 🐛, the 🪶 commits table opening the
reply after the 🪢 table, and the ⚙️ row. The commit paragraph, the ⚙️ sentence and *Debug or not*
go; L4 goes from the local block. The frames stay plain, the autonomy dial's. Occasion:
01-0016.0020; rule failure 72's amendment lands in D3 *(the user, 2026-10-25)*.

## v120 — 2026-10-25

**A neighbour is told** — S9 gains that what a session finds or opens in the subtree of the
question another running session stands on, or in the unit it holds, it tells that session
without asking, and writes nothing into its question or records. Occasion: the pathfinder and the
product session working one matter unknowing; decision 13 of q-0037.0017.0006, discussed and
accepted *(the user, 2026-10-25)*.

## v119 — 2026-10-25

**A takeover lets the taker's own unit go** — the session mechanism's S9, installed among the general
rules, gains that the person's word to take a unit over also lets go any unit the taking session
held, the reply saying which and that it is nobody's now; S7 in `/plan` and `/implement` the same
for a hold at a step's start. Occasion: a cold case that held its own unit and asked again,
decisions 14 and 15 of q-0037.0017.0006 *(the user, 2026-10-25)*.

## v118 — 2026-10-25

**A proposed rule is drafted, whole** — the 🧩 frame's *written through `/skill-up`* reads
*drafted through `/skill-up` before the frame is drawn*, and the blockquote holds the whole text,
never a placeholder or a pointer standing for it. Occasion: rule failure 76, two rules shown at an
align without the skill, one of them a placeholder *(the user, 2026-10-25)*.

## v117 — 2026-10-25

**The builder is not the case either** — *The builder does not judge* gains that the builder does
not stand as the case a thing is tried on, and that a rule's behaviour is tried on a fresh
subagent reading only what a session would. Occasion: rule failure 74, the stop before another
session's unit tried by the session that wrote it *(the user, 2026-10-25)*.

## v116 — 2026-10-25

**The green stage is the session's own** — v114's sentence gains *the session's own*: read at a
wake, *a green stage* covered gone sessions' uncommitted work, and a live read announced it would
commit it. Occasion: rule failure 80, registered as a second 73 *(the user, 2026-10-25)*.

## v115 — 2026-10-25

**Another session's work; the builder does not judge** — the general rules gain two principles:
the agent's default to do as much as it can itself is named, and work another session holds is
not done without the person's word; whoever built a thing does not judge it, the judge a subagent
the builder starts, briefed with what is judged and its evidence and never the builder's
conclusion, bound as a straw dog to q-0037.0015. Beside them the session mechanism's S9, the stop
before a unit another running session holds, read off the window. Occasion: rule failure 64, a
close taken from the session that worked it, and the align on how sessions hand work to each
other, q-0037.0017.0006 *(the user, 2026-10-23 to 2026-10-25)*.

## v114 — 2026-10-25

**A green stage commits; a failed criterion is what waits** — Autonomy gains one sentence after
*Work closes with its commit*: a green stage of work in progress is committed as it stands, and
what a failed criterion puts to the person is that criterion, never the commit. Occasion: rule
failure 71, a commit below every dial put to the person *(the user, 2026-10-25)*.

## v113 — 2026-10-25

**The voice is the project's, named once** — core loses every phrase that described how a reply
sounds: *A capable reader* keeps to instructions and records, and *in their words* and *in the
person's words* leave *A reply speaks the method*. The voice is L9 of the local file, its name and
the language of the person's message, installed in the entry file and under every skill's
`What the person hears`; a description had narrowed it wrongly *(the user, 2026-10-25)*.

## v112 — 2026-10-25

**Whether a side question stops the work is the agent's judgement** — v111's sentence loses *does
not stop the work*: where the work a side question was raised in goes on, what its answer will
change is wrapped as its straw dog as it is written. The person: *why so categorical — drop it;
that leaves the agent free to judge the question's weight and its bearing on the task at hand*
*(the user, 2026-10-25)*.

## v111 — 2026-10-25

**A side question does not stop the work** — the straw-dog section gains one sentence: the work a
side question was raised in goes on, and what its answer will change is wrapped as its straw dog
as it is written. Occasion: on 01-0016.0030, the voice, a question on core's defaults was opened
beside the work, and the agent put to the person whether to build now or wait for it. The person:
*when a side question is opened we can go on with the current one, marking as straw dogs what will
change when it lands*; the agent's draft limited it to the ring, and the person: *not only in the
ring — everywhere; drop the filter* *(the user, 2026-10-25)*.

## v110 — 2026-10-23

**The announce line is debugging's** — the head's straw dog, *under `debug=on`, open your first
reply of every session with the `Entry contract:` line above, verbatim*, left the hand-written
head for the debugging mechanism's rules file, declared that day with one rule, D1, conditioned
`when debug=on`, and comes back as an installed block under the general rules while the tree's
local file sets `debug` to `on`; the session mechanism's S4, the 🪢 table, carries the same
condition and loses its *Under `debug=on`* clause. The first text a tree carries by its settings
rather than by a switch a session reads — 01-0010.0220 *(the user, 2026-10-23)*.

## v109 — 2026-10-23

**In the ring a new question is a side question** — Q1 gains one clause after the five kinds of
turn: in the ring, a unit taken into work and held until the person drops it, a message that raises
a new question has it opened, placed and given its rung as a side question, and the session stays
on its unit, `open` without `at`. Occasion: q-0037.0019's decision 6 — the cadence is two session
states and three boundaries core holds whatever the method, the session's start, the person's
word, a unit's close; an idea said mid-ring enters no work, and in conversation captures the
session only by the person's returning, which `struck` shows. The local cap L12 reworded with it: a
session counts as work in the ring alone *(the user, 2026-10-23)*.

## v108 — 2026-10-23

**The recall rule is the session mechanism's** — *run `/recall` first in every conversation; a
conversation the host resumes under a new id is the same conversation* left its straw dog at the
head of the file, bound to the pacer's question since v9, for the session mechanism's rules file,
and came back as the installed block S6 under the general rules: a session is a chat from its
recall to its conclude, so where a session starts is the session's to say.

## v107 — 2026-10-22

**A new question takes its parent's rung** — Q1's *A new question* reads *give it its parent's rung,
raised where the question already shows a higher one* where v106 read *give it its rung*. Occasion:
the pathfinder's align asked whether a rung can be known at an open at all; the store answered —
of 155 child–parent pairs with rungs, the child stands higher in 7 on development and 4 on
self-improvement, same or lower in the rest — so the parent's rung is the estimate, over-stating
in half the cases in the safe direction, the person lowering. The questions skill's *A question's
rung* reworded with it (q-0037.0019, decision 5; the user, 2026-10-22).

## v106 — 2026-10-22

**A new question is opened short, by what it asks** — Q1's *A new question*: the question is worded
short, a proposal leans on the question it answers — what it is for —, and `open` goes under the
lowest question that contains what it asks, gives it its rung, and calls `at`. Occasion: rule
failure 59, repeating 57 — a question opened forty-four words long, as a *how to build* under the
mechanism it named, by three tier-2 rules a plain `open` never reads *(the user, 2026-10-22)*.

## v105 — 2026-10-22

**The skills row** — under `debug=on`, a turn that read a skill's instructions closes the head table
with `| ⚙️ <each such skill, as /name, in the order read> |`; a turn that read none has no row. The
user asked to see every skill a reply used, and chose the gear *(the user, 2026-10-22)*. The agent
reports the list itself; nothing checks it until the debugging mechanism exists (q-0037.0009.0021).

## v104 — 2026-10-22

**A wait is carried while the session stands on its question** — the ⚖️ clause of *A paragraph
shows what it stands on* says when a row leaves the table: carried in every reply while the session
stands on the question it belongs to; once the session has moved to another question subtree it
leaves, provided it is written where its question keeps it. Occasion: rule failure 55 — a decision
abandoned twelve days earlier was carried as waiting in six replies from the queue's line, and the
rule said what the table holds and never whose waiting counts. A first wording dropped every
record's standing claim; the user: *not that simple — some waits must keep being carried*. Wrapped
as a straw dog bound to q-0037.0013.0005.0007, which decisions a reply carries being that
question's *(the user, 2026-10-22)*.

## v103 — 2026-10-22

**The 🪢 table is the session mechanism's** — its two sentences left the reply-layout paragraph
for the session mechanism's rules file and came back as the installed block S4 under the general
rules, the paragraph keeping a pointer; the session mechanism declared the same day by
[01-0050](../tickets/done/01-0050-a-session-is-kept-by-a-mechanism-of-its-own.md).

## v102 — 2026-10-20

**The debug marker** — under `debug=on`, an item shown for debugging alone and carrying no glyph of
its own opens with 🐛; the stop's parenthesis becomes `(🐛 <ladder>=<rung>)`, so ✋ is the one stop
icon in both modes and 🛠️ leaves the contract. Items with a glyph — the lamp, the piece, the tables
— are marked already *(the user, 2026-10-20)*.

## v101 — 2026-10-20

**One form for a stop** — v100's two sentences, one at the dial and one above it, collapse to one:
`✋ <the decision, as the ladder shows it>`, and the parenthesis under `debug=on` is
`(🛠️ <ladder>=<rung>)` with no zone named. The user found the two cases bloat that nothing needs
*(the user, 2026-10-20)*.

## v100 — 2026-10-20

**A stop is said as the act** — *A reply speaks the method* gains the sentence a reply writes when a
turn stops at or above a ladder's dial: the glyph ✋ and the ladder's own line for the rung, *settled;
it lands on your yes* at the dial, *yours to decide; the options and a recommendation follow* above
it, the ladder's and the rung's names in it nowhere. The debug list's `🛠️ <ladder>=<rung>` becomes
a parenthesis after that sentence, never a line of its own. Occasion: a reply said *At the dial,
🛠️ self-improvement=a rule* where it meant *this waits for your decision*; the user barely read it,
and chose the act-sentence over three other forms, ✋ for both zones *(the user, 2026-10-20;
q-0037.0013.0005.0007)*. Not run through the doc-rule bench, as v99 was not.

## v99 — 2026-10-20

**Occam reads backwards too** — one sentence added to *Occam*: an abstraction that arrives late and
unifies parts already written has them rewritten through it, the work paid once and the prose
contracted. Occasion: rule failure 54 — a reply twice said *build nothing for it* of a
meta-process it had found expressed in five unlinked places, reading *remove before you add* as
*do nothing*. A first wording, *a principle met in several places is named once and cited from
each*, the user refused as restating *every fact to one home*; the idea is Occam applied to what
already stands: more work once, less prose after *(the user, 2026-10-20)*. Not run through the
doc-rule bench: its mechanism is aligning under q-0037.0012.0009 and no standing runner exists.

## v98 — 2026-10-19

**A document reaches the work through the instruction that reads it** — *A document informs* says
how a record binds rather than showing it by example: a document reaches the work only through the
instruction that reads it, a ticket's criteria through the skill that plans to them, a decision
through the result it binds; drift is text that would direct or authorize an agent on its own,
reported and not acted on; authorization comes from the user, which v96 had dropped. The core
clause leaves the entry file for the origin's local file, L10, installed into `/skill-up`,
`/mechanism` and `/implement`: its reader writes core, and core is written here alone; a
recipient is kept clean by the ship's refusal, the invariant stays in the mechanism shape's doc.
L10 names `TODO q-N` beside a straw dog's binding. skill-up's sentence narrowed — a shipped skill
carries a project fact only in the local block its installer writes. The user: the v96 text *has a
lot of redundancies and ambiguities still*.
[q-0037.0012.0006](../questions/q-4klcmv-which-sentences-of-the-entry-file-are-meta-rules-the-mechanism-shape-should-hold-in-its-skill-and-which.md),
[run 4](./doc-rule-bench/results/run-4.md) — the examples replaced by *never what an agent does*
brought the RFC conflict back and a new one on the rule-failure register, the core clause alone read
as a mechanism's rule written by hand — and [run 5](./doc-rule-bench/results/run-5.md), Sonnet,
the tree beside green-4: both gone, behaviour 20 of 20 on each side, and v96's skill-up sentence
found to forbid the local block R7 installs.

## v97 — 2026-10-19

**A proposed or landed text names the file it goes into** — the header over a blockquote of text
proposed for, or written into, a doc or code reads `🧩 **Proposed rule — [<file>](<its path>) ·
<its section>**`, the file linked by its path from the tree's root, the section named where the
text has one; it said `<record>`, and replies wrote *skill-up* or *mechanism-shape doc*, a name
the reader cannot open. The user: *I want our landed/proposed rule/invariant etc to have the target
file in the title row.*
[q-0037.0016](../questions/q-6kx3m2-how-does-a-reply-show-the-principles-each-of-its-claims-stands-on-and-where-are-the-principles-named.md).

## v96 — 2026-10-19

**Core and instance folded into *A document informs*** — the two sections were one border seen
from its two sides: a document under `docs/` records and never instructs, which every tree follows,
the instance too; and core points only at where a mechanism keeps records — the directory, or the
one file that is a record — never at a record inside one, save the question a straw dog is bound
to, and names no ticket. Some 245 words to some 85. skill-up's *Project-local divergence*, whose
appendix pointing at the project's documentation contradicted the old section, is cut to *a skill
the harness ships carries no project fact; a project's own skill cites the project's documentation
for what it holds*. The invariant — core works the same over any `docs/` whose records keep their
declared shapes — went to the mechanism shape's doc, and the leak check now names the merged rule.
Raised by a coherence audit in another project; the user: the instance should follow the rule too,
*no instructions in docs*.
[q-0037.0012.0006](../questions/q-4klcmv-which-sentences-of-the-entry-file-are-meta-rules-the-mechanism-shape-should-hold-in-its-skill-and-which.md),
[the bench](./doc-rule-bench/results/run-3.md): four behaviour cases held on both sides; the
skill-up conflict five of five audits to none; a first compression brought three conflicts, each
where a clause had been cut on the claim that a check held it, and the clauses came back.

## v95 — 2026-10-18

**The commits table under `debug=on` alone** — `| 🪶 Commits |`, shown on every turn that committed
since v71, now stands only where the machinery is shown, beside the counters line, said as its own sentence — *a commit is machinery: with debug off, a reply shows no commit table and no commit's hash*; a clause folded into the table's sentence was read as covering the counters line alone. On the speech
bench the reader took it for the work's record in most replies that committed; the user: *commits
is told as the table in the debug mode*.
[q-0037.0010.0012.0001](../questions/q-4xhel7-how-does-a-rule-tell-the-work-an-agent-does-unseen-from-what-it-says-to-the-person-about-that-work-and.md),
[the second slice's results](./speech-bench/results/install-and-maintain.md).

**Every debug text a straw dog** — the announce line and *A reply speaks the method*'s *Under
`debug=on` the machinery is shown as well* wrapped, bound to
[q-0037.0009.0021](../questions/q-l36vii-which-mechanism-owns-how-a-reply-is-laid-out-for-its-reader-debugging-or-interaction-and-what-does-it.md)
beside the reply form's block already there; the user: debug's final shape is *physically
installing/uninstalling - or swapping - debug blocks*.

## v94 — 2026-10-18

**A reply tells the method's step, never the work's course** — *A reply speaks the method* names
*the method's step as the person would name it* where it said *the step*, and adds that what the
work read, ran or wrote, and what it will read next, is not told, a skill's `What the person hears`
saying what more the person hears at its occasion. A session's first reply under `/recall` retold
the wake and announced its next read; the user: *the whole first sentence can be replaced with
"good morning, recalling what we have"*. Rule failure 51's third strike, the first outside
`/harness`;
[q-0037.0010.0012.0001](../questions/q-4xhel7-how-does-a-rule-tell-the-work-an-agent-does-unseen-from-what-it-says-to-the-person-about-that-work-and.md),
graded on [the speech bench](./speech-bench/).

## v93 — 2026-10-15

**The announce line under `debug=on` alone** — the first reply of a session opens with the
`Entry contract:` line only when `debug=on`. A live install into an empty folder opened two replies
with `goodwolf-harness@8ba4f00, 2026-10-15` before saying anything to the person; the user: *why is
that, we hid it, didn't we?* The line is evidence of delivery for whoever develops the harness, and
noise to a person meeting it; `debug=on` is where the machinery is shown.

## v92 — 2026-10-15

**The switches give way to the dial** — *Autonomy* states a dial on a method's ladder: below it the
agent acts, at it it shows first, above it the person decides; a question stops while its highest
rung is at or above the dial; mending is on the rung of what is mended; work closes with its
commit and a push follows the project's way with git; an unset dial is at the lowest rung, and the
agent never writes its own. Development's and self-improvement's ladders stand beside it as straw
dogs bound to their mechanisms' questions. The *Human checkpoints* line and the reply's `🛠️` read
the dial. The user, 2026-10-14 and 2026-10-15, on
[q-0037.0013.0005](../questions/q-xmk75m-which-of-the-agents-acts-need-the-persons-yes-and-which-does-it-do-on-its-own.md),
decisions 1–13: the switches contradicted each other at an install — the installing agent had to
say where it stops while only `/conclude` could speak of a push. Landed by
[01-0020.0010](../tickets/done/01-0020.0010-the-agent-asks-at-its-dial.md).

## v91 — 2026-10-15

**The spec is retired into its question** — the loop sends a load-bearing shape to an align on its
question until its `Where it stands` is accepted, where it sent it to `/spec`; the checkpoint *spec
accepted* reads *a question's `Where it stands` accepted*; `/impact`'s ticketing shape names an
align on the question for load-bearing work. Both routes are wrapped as straw dogs bound to
q-0037.0010.0002.0005, the path being development's. The user, 2026-10-15, on
[q-0037.0009.0017](../questions/q-hzwok3-what-does-spec-own.md): *the filling of the
high-level questions is the spec, isn't it?* Landed by
[01-0016.0010](../tickets/done/01-0016.0010-a-question-is-its-works-working-document.md).

## v90 — 2026-10-14

**A table's id-only form wins over Q5's words** — the 🪢 header names each session's question by
its linked id alone, and Q5's first mention carries the question's words save where a table's form
names it by id. The first 🪢 table under v89 wrote each question's words beside its id; the user:
*unreadable — in the table the question's id as a clickable link is enough.*

## v89 — 2026-10-14

**The 🪢 table stands whenever another session runs** — its header alone, with no collision
under it, is a table. A `/recall` under `debug=on`, seven sessions running and no collision found,
read *a table only where it has one* as dropping 🪢 whole; the neighbours went to prose under
wordings of the reply's own, without ids. The user: *why did you not show the neighbours block?*
[Rule failure 35](../rule-failures.md), struck.

## v88 — 2026-10-13

**No word stands in for a question** — Q5 adds that a question the reader has not been shown is
named, never stood for by *as before* or *the same*. A table proposing trace links for 48 answers
wrote bare ids and *как было*; the user: *I cannot judge your proposals — questions without links
or slugs.* [Rule failure 17](../rule-failures.md), struck a fifth time.

## v87 — 2026-10-13

**No rule changed; the straw dogs' bindings follow the new roots.** The question store took the
three seeded roots, and every question under the nineteen moved roots took a new id; the entry
file's straw dogs are bound to the same questions under their new ids. A session announcing v86
reads the same rules.

## v86 — 2026-10-13

**The counters line is its numbers** — the window's counters line is copied character for
character, never words standing for it. A reply headed its counters cell *🎫 / ❓ / 🐕 как в окне*;
the user: *получил … вместо чисел.* [Rule failure 43](../rule-failures.md).

## v85 — 2026-10-12

**Every mention of a question or a ticket is a link** — Q5 and P9 drop *later mentions may be the
id alone*: each mention, a table's cell included, is its whole id linked to its record; the first
still carries the question's words or the ticket's slug. The user, after a reply that put bare
ids under ⚖️: *I have no idea what these numbers are* — then: *let's add a rule to ALWAYS show
question and ticket numbers as links to them.* [Rule failure 17](../rule-failures.md), struck a
third time.

## v84 — 2026-10-12

**What `debug=on` shows moves** — the head table of the turn's questions is drawn always; the 🪢
table and the window's counters line only under `debug=on`. The user: *is debug=on only for the
questions? I don't think that's right — if anything, debug=on for the tangles and our new line.*

## v83 — 2026-10-12

**The tangle's header names every session's question** — on one line, each id linked to its entry,
this session's included, `—` for one with no position; the collisions are the rows under it. The
user, of a 🪢 table whose rows each held a session's tag and its question's words: *this is a mess
— just put the questions' ids, linked to their files, for all current sessions, in the first line,
one line; any other text in further lines.*

**The counters stand after the commits** — the window's line of open tickets, questions and straw
dogs with what came and went, copied as it stands, a one-cell table before the head table. It
lands with [01-0011.0110.0020.0010 a-reply-counts-what-is-open](../tickets/done/01-0011.0110.0020.0010-a-reply-counts-what-is-open.md),
the window printing it from this version on.

## v82 — 2026-10-11

**The tangle first** — the reply opens with 🪢, then 🪶 Commits, then the head table. The user, of
v81's commits-then-tangle: *the tangle above the commits.*

## v81 — 2026-10-11

**The tangle stands at the top** — the 🪢 table moves above the head table, after the commits.
The user: *the tangle should be at the top too.*

## v80 — 2026-10-11

**A shape's context runs past this tree** — *The shape's context* gains *Look in this tree and in
every tree core reaches*. A session planning the mark back deferred a rule for a project's own code
on *every file of this tree's code is core*, while eight recipients on the same machine hold their
own code under their own architecture; the user: *what does no recipient mean? we have plenty of
recipients.* Rule failure 34, struck.

## v79 — 2026-10-11

**The commits stand in a table of their own, first** — `| 🪶 Commits |` opens the reply above the
head table, a row each. v78 had put the commits as rows inside the head table; the user: *why are
the commits and the questions one table?*

## v78 — 2026-10-11

**The turn's commits head the reply** — v71's closing `| 🪶 Commits |` table moves into the head
table, above every other row, a row each: ``| 🪶 `<short hash>` <the subject's head> |``. The user:
*the list of commits goes to the top header, above the questions.*

## v77 — 2026-10-11

**A reply speaks the method.** One paragraph before the reply's form, a straw dog bound to
q-0037.0010.0012: a reply says which question the work is on, the step, what is decided, what is next,
where it stops and what it needs from the person; it names no script, call, check, report,
record's internals or hook, and never retells a report; under `debug=on` the machinery is shown as
well. From two first installs the same day that reported gates and scripts to a person meeting
the harness: the line between the method a person works by and the machinery beneath it runs
inside a skill, whose instructions keep every call they need, so it is drawn in what the reply
says. `debug` thereby gains a second meaning, the machinery shown; whether the lamps and tables
stay under it is q-0037.0016's. The user, 2026-10-11.

## v76 — 2026-10-11

**Generalize or ask** replaces v75's *ask about the class*: where there is a load-bearing reason to
think the work will need a shape generalized, the agent generalizes if the effort and the output
are small, and otherwise asks the person; a seam is preserved either way. v75 asked every time and
named a second case as a sign, the old trigger back in; the user: *still wrong*, and gave the rule
nearly as it stands. The user's *operator* is written *the person*, the entry file's word.

## v75 — 2026-10-11

**Ask about the class** replaces *one shape is not a class*: where there is reason to think the
work will need a shape generalized, the agent asks the person before writing it narrow; a seam is
preserved either way. The old principle — generalize only when a second shape forces it — kept
rules written to the one case in view, and the person caught the class each time: v72's next step
hung on one switch and reached by v74, P9 reaching questions only by a second rule. The user: *I
do not like this principle, it fails us time after time*; of a draft keeping *do not generalize on
your own* and adding a proposal: *no — the opposite: when there are reasons to think
generalization will be needed, ask the user.* `/plan`'s copy of the old principle goes with it.

## v74 — 2026-10-11

**Any next step the reply stops before is a decision** — v72's sentence leaves the next-cycle row
for the ⚖️ rule: the next step the reply stops before stands among the decisions, with nothing
said of why it waits. A reply closing a plan's validation pass wrote *the next step — /implement
by the RFC's three stages* in prose; /plan to /implement is no switch's, so v72 did not reach it.
The user: *why is the next step not in the decisions box?* Rule failure 39.

## v73 — 2026-10-11

**Proposed or Landed, never both** — a framed text's header reads `Proposed` until the text is
written and `Landed` after, the word replaced, not added. Under v70's *shows it again under
`Landed`*, replies wrote a bare *Landed* over blocks still headed *Proposed*, or *Proposed … ·
Landed*; the user: *either landed or proposed — how can it be both?* Rule failure 38.

## v72 — 2026-10-11

**The next step is asked, not explained** — under `next-cycle=ask` the reply puts the next step as
a ⚖️ row and says nothing of why it waits. A reply had closed on *any choice is the next cycle, and
it waits for a nod: 🛠️ next-cycle=ask*, with a lamp on the switch's line; the user: *the agent
still justifies the next step — we do not need that, just the next step as a decision if ask.*

## v71 — 2026-10-11

**The turn's commits close the reply** — a reply whose turn made commits ends with `| 🪶 Commits |`,
a row each: the short hash and the subject's head. The user: *add the list of the step's commits,
with icons too*; of a draft giving each step's prefix an icon of its own: *only 🪶*.

## v70 — 2026-10-11

**A landed text is shown again in the reply reporting it, and an instruction is any text an agent
acts by.** `Landed once written` named the header's state, not the reply that carries it: a
proposal shown mid-turn, before the edit Self-improvement asks it to precede, read as the showing
done, and the report retold the change in prose. And `Proposed rule` for *an instruction* read
narrowly: a skill's paragraph and a line of the loop were framed ✏️. Rule failure 36; the user,
2026-10-11.

## v69 — 2026-10-11

**The loop's human checkpoints defer to the switches** — breakdown, commit, push and the next cycle
are checkpoints as their switches under Autonomy set them; every decision at /align and an
accepted spec stay the person's always. The line listed all six unconditionally, against the
switch table, and an installing agent asked by rule failure 34 quoted it among the lines that say
*ask*. The user, 2026-10-11.

## v68 — 2026-10-11

**The shape's two lines leave the entry file** — *method is mechanism work* and *an installed
block is not yours* become `/mechanism`'s description, the second turned into a use case. The
first restated that description at the same tier; the second is guarded by
`inject_rules.py --check`, which reports a hand-edited block as drifted. The align had them
installed from the shape's rules file; at the plan that met *a mechanism has one place in a
target*, and the reading above. Landed by
[01-0011.0110.0060](../tickets/done/01-0011.0110.0060-the-mechanism-shape-holds-its-meta-rules-in-its-skill.md);
the user, 2026-10-11.

## v67 — 2026-10-11

**A slip is counted** — Self-improvement registers a slip no rule covers too, described broadly
enough to recognise its repeat; one proposes no rule. A `questions.py --wake` run without
`--session` to read a straw dog registered a second session, and was first left unwritten because
no rule was broken; the user: *did you write the slip down, so you know later whether it is the
only one?* [Rule failure 33](../rule-failures.md); the register's header says the same.

## v66 — 2026-10-11

**A switch shows as a setting** — a switch a reply names is written `🛠️ <switch>=<value>`. The
user, of a decision row ending *(next-cycle=ask)*: *I want a settings icon before it*; `⚙️`,
already the process row's glyph, gave way to the user's pick, the hammer and wrench.

## v65 — 2026-10-11

**A decision lands as it is made** — the entry file's sentence on where a decision forms moves from
the owning ticket to the body of the question it answers, landing at once, as a straw dog while an
open question's answer can still change it. The rule itself is the questions mechanism's Q6,
installed in `/align`; the ticket keeps P7 as rewriting itself to what landed. Landed by
[01-0011.0110.0040.0020](../tickets/done/01-0011.0110.0040.0020-a-decision-lives-in-the-question-until-it-lands.md);
the user, 2026-10-11. Written as v63 while another session landed v64 over it; renumbered at the
landing, so no v63 was ever announced.

## v64 — 2026-10-11

**Weight follows the work** — a general rule, a straw dog bound to q-0037.0013.0003: a change costs what
it weighs. The `commit` switch's `auto` drops its gloss naming the whole verification set, which
outweighed Occam and sent a two-value switch flip through the full set. Rule failure 32; the user,
2026-10-11.

## v62 — 2026-10-11

**All of the reply's layout is the one straw dog** — the head table leaves Q1, which keeps
placing the turn and the calls, and joins the block bound to q-0037.0009.0021, written with this tree's
emoji; L6, the local override that gave the table its emoji, is retired into it. The user: *all
of the layout goes under the dog.*

## v61 — 2026-10-11

**⚖️ holds only what waits** — the Decisions table never carries a decision already taken, the
agent's own included: the reply reports it as taken, and the user overturns it by saying so. A
plan's closing reply had put a choice the agent had already made under ⚖️, asking to confirm it;
[rule failure 31](../rule-failures.md). **The reply's layout is one straw dog** — the lamps, the
framed texts, the footnotes, the three tables and the 🔁 row, bound until now to q-0037.0016 and q-0037.0013,
are one block bound to q-0037.0009.0021, the question of which mechanism owns a reply's layout,
debugging or interaction *(the user: not sure yet which)*.

## v60 — 2026-10-11

**A completed step shows** — a turn that completes a step of the delivery ring adds a 🔁 row to the
head table: the ticket with its slug, and each step the turn completed. The user: *if a turn closes
a step of the pipeline, say which steps are done*; of the draft that drew the whole ring with the
closed step in bold: *no — one ring only, and only what this turn closed.*

## v59 — 2026-10-11

**Occam says what need not exist** — *Occam* gains *say what need not exist: a rule, mechanism,
record or step — the person's proposal or yours — that the work would not miss, said before it is
built.* A reality check on the tree: 552 commits in 26 days, about 548k words of markdown against
17k lines of Python that mostly checks it, record-keeping commits outnumbering implementation
nearly four to one; the agent named its own part — it turns each intuition into a rule, an id and
a mechanism, and rarely says that one need not exist. The user: *let us add this rule to Occam —
say what need not exist.* It bears on
[q-0037.0012.0005](../questions/q-s6ngtr-what-keeps-the-rules-from-only-growing-when-every-amendment-adds-text-and-none-removes-any.md),
which it does not close: it asks before a part is built, and removes nothing already built.

## v58 — 2026-10-10

**Verified means `/verify` passed** — the `commit` switch's `auto` now reads *commit when `/verify`
has passed on the work — its verification set, and the work read against what governs it*. A
session declaring the edge mechanism committed twice on a green verification set alone, and read
afterwards the work held two rules contradicting each other on which side wins; the user: *did you
check it is good?* *Verified* named no pass. Rule failure 30.

## v57 — 2026-10-10

**The tangle shows who first** — under 🪢, the sessions running beside this one come first, a row
each with the question it stands on, then each collision in bold, naming the sessions it
involves. The user: *show the list of sessions and what each is doing, and only then, with the
icon, the problems it causes*; a separate sessions table above the 🪢 one, tried first, was
refused — *keep the tangle with its icon in the common header*.

## v56 — 2026-10-10

**The frame names the statement, not the record** — proposed or landed text is headed by what it
is: `🧩` a rule, `⚓` an invariant, `✏️` any other change to a doc or code. Until now the frame
followed the record's kind, so a rule landing in the entry file — a record of *what must always
hold* — took the anchor meant for invariants. The user: *a new rule shows with the anchor, like an
invariant; it should be the puzzle, and changes to docs or code get an icon of their own*; the
pencil, the user's pick. Shown always for a rule, an invariant or a load-bearing doc, elsewhere
where the reply shows it *(the user)*.

## v55 — 2026-10-10

**No empty table** — the reply's ⚖️, 🍂 and 🪢 tables appear only where they have a row. A session
read *debug or not, a row each* as *each table, always*, and closed a reply with a 🪢 table holding
a dash; the user: *why an empty tangle?* Rule failure 29.

## v54 — 2026-10-10

**A ticket's slug in every reply** — P9's first mention is counted per reply and per record, a
table's cell included, and the id is written whole. A session had linked each ticket with its slug
once and then, in later replies' decision rows, named them `.0040.0010` and `01-0011.0040`; the
user: *I have no idea what these numbers are — did we lose that rule?* Rule failure 17, struck.

## v53 — 2026-10-10

**The candle** — a paragraph following a principle that stands in a document takes `🕯️` in the
lamp's form, linked to its line: a light not wired into the harness. The user: catch such a
principle, *but not as 無* — instructions must not lie in documents, and one there lies at the
third tier, out of a skill's reach; *in effect a harness error*. No table of its own: *used just
as the lamp is*. [q-0037.0016.0002](../questions/q-chx6mh-how-does-a-reply-mark-a-principle-it-acts-on-from-a-document-where-no-skill-brings-it-into-reach.md)
holds what the class was found to cover.

## v52 — 2026-10-10

**🪢 names a claim beside work** — another session standing where this one works is a tangle, and
a row that is both a record's disagreement and a collision goes under 🪢. The recall had filed
stale session rows standing on q-0037.0016 as drift, and the next turn amended q-0037.0016's rule unflagged;
[rule failure 27](../rule-failures.md).

## v51 — 2026-10-10

**The lamp links to its principle's text** — the name after `💡` is a link to the line where the
principle stands at its home. The user, reading a lamp that named the queue's ordering paragraph:
*after the lamp a live link to the verbatim is needed* — and whether the principle was core's was
not answerable from its name. The link's path answers it: `AGENTS.md` or `.agents/` is core,
`docs/` or the local file is the project's.

## v50 — 2026-10-09

***Never a rule's id* back on the lamp** — v49 dropped it as carried by *named as its home names
it*; the user: *bring it back, otherwise the ids show.* A guard a failure put into a rule is not
implied by the words around it: the reader filled that placeholder with an id before, and the
words alone did not stop it.

## v49 — 2026-10-09

**The rest of *A paragraph shows what it stands on*, rewritten for a capable reader** — the lamp,
the proposal and landed blockquotes and the footnote, each one bullet; *never a rule's id*, *the
line outside it* and *what this session read takes none* dropped as carried by *named as its home
names it*, *under* and *from outside this session*. No change of meaning. The user: *tighten the
rest of the rule.*

## v48 — 2026-10-09

**The three tables, rewritten for a capable reader** — one sentence naming what goes under each
of ⚖️, 🍂 and 🪢; the parties listed and the session example dropped, *party* and *colliding*
carrying them. No change of meaning. The user: *rewrite the rule for a capable model.*

## v47 — 2026-10-09

**The conflict table is 🪢 Tangle** — ⚔️, 🪢 and ⚡ were set side by side on the same row; the user
chose 🪢, and kept ⚡ for urgency, which no rule marks yet.

## v46 — 2026-10-09

**Desync widens to conflict, under ⚔️** — the table v45 made for sessions out of sync takes any
conflict met and not resolved: one party's work, a session's, an agent's or a person's, colliding
with another's. The user: *not ⚔️? The header need not be desync; it can be any conflict.*

## v45 — 2026-10-09

**Desync gets its own table** — interference between sessions met and not repaired, a write of
one taken, overwritten or committed under another, goes to `| 🔀 Desync |`, not to `| 🍂 Drift |`,
which keeps a record out of agreement with what it is of. Occasion: a conclude reported a parallel
session's commit carrying this session's records as drift; the user: *this is not drift, it is
desync; it needs its own icon and header.*

## v44 — 2026-10-09

**Text just written carries its 🧩 too** — text written in this session into a record of the
kind *what it intends to become* or *what must always hold* is quoted under `🧩 **Landed change —
<record>**` or `⚓ **Landed invariant — <record>**`, as a proposal is under its own line.
Occasion: [rule failure 24](../rule-failures.md).

## v43 — 2026-10-09

**/recall runs once per conversation, not per host id** — a conversation the host resumes under a
new id is the same conversation, its context holding the recall it ran; the questions hook names
the session it continues. Occasion: [rule failure 23](../rule-failures.md).

## v42 — 2026-10-08

**The lamp names a principle in words** — `(💡 *<principle's name>*)`, its name as its home
writes it, never a rule's id. Occasion: [rule failure 22](../rule-failures.md), Codex's
`(💡 L14)`.

## v41 — 2026-10-08

**No reply but the conclude's speaks of the push** — the `push` switch's `ask` now says the push
is /conclude's alone: no other reply asks, mentions or counts what waits on it. Occasion:
[rule failure 21](../rule-failures.md).

## v40 — 2026-10-08

**The box becomes 無** — a paragraph following a principle the list lacks ends with
`(無 *<that principle, worded>*)`, the glyph *mu*, nothing, in place of `⬜`. The user,
2026-10-08. And the local block gains L7: a correction landed as a rule here is not also written
to the host's memory store — [rule failure 20](../rule-failures.md).

## v39 — 2026-10-08

**Drift gets its table; a proposed change, its blockquote** — drift met and not repaired goes,
debug or not, to a table headed `| 🍂 Drift |`, beside the decisions' ⚖️; text proposed for a
governing record sits in a blockquote, its 🧩 or ⚓ line outside it. Occasion: the user, after a
`/recall` that reported its drift as a plain list: *let's give drift an icon too* — the leaves —
and *the paragraph proposed as a change goes in a blockquote, the heading stays outside.*

## v38 — 2026-10-08

**The push is the conclude's** — `push=ask` now means the push is put to the user once, at
`/conclude`, and the conclude skill settles the session's unpushed commits after its ended row.
Occasion: the user, after a session that re-asked the push in every reply: *instead of filtering
it out of the table, make it conclude's responsibility.*

## v37 — 2026-10-08

**The piece heads a candidate; the footing is a footnote** — text proposed for a governing
record is a paragraph of its own under a line `🧩 Proposed change — <record>` or
`⚓ Proposed invariant — <record>`; the inline piece goes; each footing is a markdown footnote,
its marker in prose, and only for a source outside the session; the paragraph is rewritten to
three bullets and a line. Occasion: the user, over the align replies under v36. Still a straw dog
bound to q-0037.0016.

## v36 — 2026-10-08

**The decisions table has a header** — `| ⚖️ Decisions |` heads it and carries the glyph alone;
each row is the decision and its options. Occasion: the user, on the first reply after v35 was
pushed. Still a straw dog bound to q-0037.0016.

## v35 — 2026-10-08

**The marks leave the text's way** — the lamp and the piece close a claiming paragraph, in
parentheses as its last sentence; the piece names the kind beside its classification,
`🧩 *<classification>: <kind>*`; the box, `⬜ *<that principle, worded>*`, appears only where the
reasoning follows a principle the list lacks, and a paragraph with no principle at work carries
nothing; the anchors gather into one blockquote at the reply's end, a line per footing naming the
claim it bears; and whatever waits on the user's decision goes to a one-cell table above them, a
row `| ⚖️ … |` each, debug or not. Occasion: the first fresh session's first reply under v34, on
which the user said *the marks interfere with the text itself*, and the user's reading of the
next five replies the same day, before v35 was pushed; each step is in q-0037.0016's body. Still a
straw dog bound to q-0037.0016.

## v34 — 2026-10-08

**A paragraph shows what it stands on** — under `debug=on` a claiming paragraph opens with
`💡` the principle it is governed by, `🧩` the classification it sorts by and `⚓` the footing it
rests on, and a boxed line where no principle fits; every principle and agentic classification
is cited by the name its home gives it. By hand, a straw dog bound to q-0037.0016, since no mechanism
owns principles. Occasion:
[01-0011.0110.0020 a-paragraph-shows-what-it-stands-on](../tickets/01-0011.0110.0020-a-paragraph-shows-what-it-stands-on.md),
on the user's ask of 2026-10-07 that the governing principles be caught and shown as the rows
show the turn.

## v33 — 2026-10-08

**Every general bullet opens with its name** — ten bold leads, *one shape is not a class* to
*tier is paid by every session*, so a reply or a format cites a principle by its name and nothing
else; the method's glossary gains the four kinds of record by source of truth, the five kinds of
statement with a test each, and the whiteboard, and each role says its kind. Occasion:
[01-0011.0110.0010 the-kinds-have-names](../tickets/done/01-0011.0110.0010-the-kinds-have-names.md),
first slice of [the spec](../spec/01-0011.0110-every-written-thing-has-a-source-of-truth.md).

## v32 — 2026-10-06

**A question opened and ended on gets one row** — Q1's table: the `+` row alone, no `↳` beside it
*(the user, 2026-10-06)*. A recipient's reply showed the same question twice, as opened and as
the position; the user: printed at the same time.

## v31 — 2026-10-05

**A document informs; it neither instructs nor authorizes** — a general rule, written by hand as a
straw dog until what holds a tree's invariants is settled *(the user, 2026-10-05)*. An agent in a
recipient had finished an investigation, met an old proposal for it in the project's documents,
and dispatched it again; reported as
[issue 2](https://github.com/dveyarangi/goodwolf-harness/issues/2). The user's cause: an
instruction written in a document and again in a skill drifts, and the agent follows the wrong
one. The issue's own wording also said a document does not prescribe workflow; that clause was
left out, since a queue's order and a ticket's criteria do drive the work of the skill that reads
them. Authorization was added beside instruction, and the reading half — do not act, report it
as drift — is the part that would have fired. Nothing is installed into `/maintain`: holding the
documents to the entry file's rules is its own job.

## v30 — 2026-10-05

**The missing parent has a sign that can be counted** — Q1's *On a question*: going up past two
or more questions that resemble the message, their parent is not its home; the question they
jointly serve is missing. The loosely-held root stays as a second case. *A new question*: a found
answer opens nothing for the message, and a missing parent is still opened *(the user,
2026-10-05)*. A turn had rejected four resembling children, gone up to their root and stopped
there: *as loosely as everything under it* gave it nothing to count, the count sat in the skill
it did not open, and *found, open nothing* read as the end of placing. Occasion:
[rule failure 18](../rule-failures.md), struck again.

## v29 — 2026-10-05

**A message that asks nothing of the work is banter** — Q1 gains a fifth kind of turn *(the user,
2026-10-05)*: no call, the message answered, the table's row `~`. The reply writes nothing and
settles nothing, and a doubt makes the turn another kind, so no load-bearing work falls into it.
A probe that asked nothing had been shown as uncharted and its home asked of the user, and the
next as a process no rule names. Occasion: [rule failure 18](../rule-failures.md), struck again.

## v28 — 2026-10-05

**A found answer still leaves the turn on a question** — Q1's *A new question* reworded: the
question is the one the message is one case of, worded as the store would hold it; an answer
found in the docs opens nothing and the turn is on the question that contains it; what the answer
leaves unsettled is opened. As it stood, a message answered from the docs had no kind of turn left
but uncharted, and the message itself was taken for the question. With it, in the questions
skill: a missing parent is opened whatever its renames cost and asked about only when the
grouping is ambiguous, and an uncharted ask states the question at the store's height with the
home the agent would choose *(the user, 2026-10-05)*.

## v27 — 2026-10-05

**Going up stops short of a root that holds everything** — Q1's *On a question* gains a sentence:
a question that contains the message only as loosely as it contains everything under it is not
its home either; the parent is missing, and the turn reads the questions skill and opens it, or is
uncharted. The missing-parent rule was in the skill, which Q1 sent a turn to only for a closure, a
branching or a drop, so a turn that went up and met a far root placed itself there. Occasion:
[rule failure 18](../rule-failures.md), struck the same day.

## v26 — 2026-10-05

**A turn says what it is** — Q1 reworded: a turn is on a question, opens one, is a process, or is
uncharted. A message is placed on the lowest question that contains it, never on one that only
resembles it; a process makes no call; an uncharted question is put to the user until its home is
settled. The table gains `+` for a question opened in the turn, `▶` for a process and `?` for an
ask. *A message that lands nowhere makes no call* is gone: it had no word for what the reply then
shows. Occasion: [01-0011.0100.0040 the-turn-is-steered-from-the-store](../tickets/done/01-0011.0100.0040-the-turn-is-steered-from-the-store.md),
decisions 1 to 8, and [rule failure 18](../rule-failures.md).

## v25 — 2026-10-04

**A straw dog is bound to the question it waits on** — the `<straw-dog>` convention binds by
`question="q-N"` and a `TODO` names `q-N`; `until` and `ticket` are gone, the duty reads *find the
question, or open one*, and a straw dog is followed until it is due rather than until a condition is
judged met. *Core and instance* names a particular record only in a straw dog's binding, a
question, and no ticket anywhere. The entry file's own straw dogs were rebound in the same version.
Occasion: [01-0011.0100.0030 a-straw-dog-is-bound-to-the-question-it-waits-on](../tickets/done/01-0011.0100.0030-a-straw-dog-is-bound-to-the-question-it-waits-on.md),
decisions 1 to 9.

## v24 — 2026-10-03

**A question is named by its id and its words** — Q5, installed beside Q1: the first time a reply
names a question it writes the question with its id, and a question the store does not hold yet is
written out, never named after the ticket it will belong to. Occasion:
[rule failure 17](../rule-failures.md#17-a-reply-named-what-it-asked-about-by-bare-ids--2026-10-03).

## v23 — 2026-10-03

**The debug table holds the turn's path** — Q1's display sentence, on the user's word: one row
per question the turn stood on, in order — `↳` on the one it ends on, `✓` with its kind and
answer on one closed in it, the question alone on one it left open. A move mid-turn had no form
and was written as a loose line beside the box; a row per event with a direction arrow was
proposed and refused for the user's row per question
([decision 25](../tickets/01-0011.0100-the-open-questions-are-kept-by-a-mechanism.md#decisions-landed-at-this-tickets-align),
amended).

## v22 — 2026-10-03

**The debug header is a one-cell table** — Q1's display sentence, on the user's word: the
question the message landed on is shown as `| ↳ **q-N** · <question> |` over `|---|`, boxed with
the id bold and no lead word. A plain line read as part of the reply's prose; a box drawn in
characters and a `Headline:` lead were tried and refused
([decision 25](../tickets/01-0011.0100-the-open-questions-are-kept-by-a-mechanism.md#decisions-landed-at-this-tickets-align),
amended).

## v21 — 2026-10-03

**Under `debug=on` the reply shows the question, not the call** — Q1's display sentence, on the
user's word: the reply opens with the question the message landed on, its id and its question as
the window writes it, and names each move from one question to another where it happens. The
call's command line, a bare id and a session tag, told a person nothing; `at` now prints the
line to show ([decision 25](../tickets/01-0011.0100-the-open-questions-are-kept-by-a-mechanism.md#decisions-landed-at-this-tickets-align),
amended).

## v20 — 2026-10-03

**A raised question is looked up before it is held** — Q1's newcomer sentence replaced by the
lookup, installed by
[01-0011.0100.0012](../tickets/done/01-0011.0100.0012-a-raised-question-is-looked-up-before-it-is-held.md):
*before opening a question, look for its answer in the docs and the code: found, point to it and
open nothing; not found, open it*, agreed verbatim. Its occasion is placing a message, where Q1 is
the only text read
([decision 47](../tickets/01-0011.0100-the-open-questions-are-kept-by-a-mechanism.md#decisions-landed-at-this-tickets-align));
the skill alone would not be read when a question is raised. Decision 32's placement test — open
what the current question cannot be answered without — leaves tier 1 for the questions skill's
*A raised question*, and *a message that lands nowhere makes no call* stays.

## v19 — 2026-10-03

**The agent calls a subcommand per event** — Q1's examples, installed by
[01-0011.0100.0011](../tickets/done/01-0011.0100.0011-the-agent-calls-a-subcommand-per-event.md):
`questions.py at q-N`, `open`, `close` and the rest, each with `--session`, in place of a line in a
grammar of its own. The line was the interface while a hook was to read it from the reply; no hook
did, the agent called the script itself, and the grammar refused a lean holding `; ` at the align
that dropped it ([decision 56](../tickets/01-0011.0100-the-open-questions-are-kept-by-a-mechanism.md#decisions-landed-at-this-tickets-align)).
Q1 now names the script's path, never its interpreter *(the user)*: a session ran `python`, which
the machine lacked, then searched for the script; the interpreter is the machine's, and a project
names its own in the local block.

**What a script already does stays out of a rule** — *write for a capable model* gains it among
what stays out, from [rule failure 7](../rule-failures.md)'s strike of 2026-10-03: a skill line
written beside its script took the script's cutting rule, which the agent could not act on.

## v18 — 2026-10-02

**Every message is placed in the question store before it is answered** — the questions
mechanism's Q1, installed into the general rules by
[01-0011.0100.0010](../tickets/done/01-0011.0100.0010-the-store-and-questions-writes-it.md). Before
drafting, the agent reads the window — delivered by the host's hook in Claude Code and Codex, run
by the agent in Cursor — and declares where the message lands through `questions.py`. Kept short
for a capable model: the act, the moment, four example lines, since the declared line is parsed
strictly and cannot be guessed, and a pointer to the questions skill for the rest
([decisions 44 and 45](../tickets/01-0011.0100-the-open-questions-are-kept-by-a-mechanism.md#decisions-landed-at-this-tickets-align)).

**`debug` is named by its use alone.** A sentence defining it beside the switches was drafted and
removed the same day *(the user, 2026-10-02)*: Q1 says what `debug=on` shows, and the project sets
it in its local block.

## v17 — 2026-09-27

**Two core changes**, both from an outside review that installed the harness into a fresh tree and
read which skill reads each switch:

- **A switch the project has not set is `ask`.** A fresh install carries the switch roster and no
  local block until `local.rules.md` is written, so its first session had no commit behaviour at
  all. The same pass took `/commit`'s own blanket ban out — it contradicted `commit=auto` — and
  made it defer to the `commit` and `push` switches.
- **`/dream` left the loop's helpers.** Optional and experimental, it was paid for at tier 1 by
  every session, against the tiering rule; its own description carries its occasion.

Three more the same day, from rules the user moved out of the agent's private memory, since a rule
kept there does not travel with the harness:

- **Write for a capable model**, as a general rule. *Problem before machinery* came with it and
  went to `/align`, whose opening is its only occasion.
- **The tiering rule** names use cases only, never a skill's method —
  [rule failure 13](../rule-failures.md).

The Self-improvement bullet was reworded, and now asks that the amendment land in the same pass;
that section is outside what a version covers.

## v16 — 2026-09-21

**One core change:** the ticket mechanism's P9, the first block a mechanism installs into the
general rules — *name a ticket by a link to its record; one that has no record yet, by a slug
and its state word*. Decided by the user at
[01-0010.0150](../tickets/01-0010.0150-harness-meets-a-tree-with-a-method.md)'s `/plan`, after
a reply had named two tickets by ids like `.0145` before either existed. Tier 1 because the
occasion — naming a ticket in a reply — is every session's; installed from
`ticket.rules.md` rather than written by hand, so the tiering rule's owner and the injector both
see it.

## v15 — 2026-09-21

**One core change:** the tiering rule, in the general rules, wrapped on
[01-0018](../tickets/01-0018-rules-reach-the-occasion-they-are-for.md) under R5 until that ticket declares the
mechanism that owns it — *a skill's description is its tier-1 surface: name there every occasion
the skill serves, with the context that makes it fire, and nothing else; write every rule at the
tier its occasion reads, and no higher: what sits at tier 1 is paid for by every session*.
Decided by the user the evening [01-0010.0130](../tickets/done/01-0010.0130-harness-installs-into-another-tree.md)
closed, on three questions answered no from the tree: no maintenance pass holds skills to
`/skill-up`'s rules, `/skill-up` did not know the description is the whole of a skill's tier-1
presence, and the tier definitions had no owner. It is a meta-rule about how rules are written,
which is what the entry file holds, and every occasion that writes a rule reads it there.

## v14 — 2026-09-20

**One core change:** a general rule — *clarity and simplicity first, Occam's razor: take the shape
with the fewest parts that does the job, and remove before you add*. Decided by the user at
[01-0010.0130](../tickets/done/01-0010.0130-harness-installs-into-another-tree.md)'s second align, on
the question of whether an install needs releases and a record file; the answer to both was the
principle, so it went to tier 1 rather than into one mechanism's rules.

## v13 — 2026-09-20

**Three core changes, one occasion:** [01-0010.0110](../tickets/done/01-0010.0110-project-facets-injected.md)'s
implementation. *Project-local* is the first section of this file made of installed blocks alone:
the shape's R7, describing the local rules file instead of a tag an author writes — one file beside
the entry file, installed last as the local block, an override naming the rule it overrides, and
the rule that a local change to a rule is written there — and after it the project's own block.
*(Written by hand first; the user had it injected the same day.)* *Core and instance*
names the local block where it named the tag. *Autonomy* points at the local block under
*Project-local*, where the switches now sit as an installed rule. This project's own four blocks
left the file for `local.rules.md` the same day, which the version does not cover. Decided by the
user at the joint align of 2026-09-10 → 11, accepted on the install spec 2026-09-14.

## v1 — 2026-09-05

The first entry file. Announce line, the two-ring loop, the autonomy switch roster, and
`<temporary until="condition">` as an expiring statement followed until visibly met. Written in
[01-0010.0020](../tickets/done/01-0010.0020-live-alignment-across-hosts.md); the session that produced it
is [0002](../sessions/0002-20260905-the-harness-gets-a-home-and-an-entry.md).

## v2 — 2026-09-06

**One core change:** every `<temporary>` block also names the ticket whose work meets its condition,
as a path from the repository root; an unbound block is reported rather than followed silently.
Decided by the user, recorded in
[01-0010.0020](../tickets/done/01-0010.0020-live-alignment-across-hosts.md#what-this-ticket-does-not-decide).
The three blocks then live were bound the same day.

## v12 — 2026-09-20

**Two core changes, one occasion.** *Core and instance* now says how core names a ticket —
*only in a straw dog's binding, never in a link, never as a bare id in prose* — and the
straw-dog rule says what a body is: *written to stand on its own, it is what a recipient receives
once the wrapper is stripped, so it reads whole without the condition and names no ticket*.
Decided by the user at [01-0011.0050](../tickets/done/01-0011.0050-shape-checked.md)'s align and
twice re-stated at [01-0010.0140](../tickets/done/01-0010.0140-core-stands-alone.md)'s `/implement`:
first when six closed tickets had been written as bare ids, then when the repair put the ids
back inside the wrappers — *consider what remains when the rule is migrated to another project
without the ticket referenced; it should still make sense as it is*. The occasion is
[rule failure 6](../rule-failures.md#6-the-binding-form-lived-on-two-tickets-and-six-closed-tickets-got-a-bare-id--2026-09-20):
the rule had lived on two tickets and nowhere core reads. Same pass: the verification-set block
and `/verify`'s sentence about it are wrapped on
[01-0010.0110](../tickets/done/01-0010.0110-project-facets-injected.md), which converts the block.

## v11 — 2026-09-20

**Two core changes, one occasion:** [01-0010.0140](../tickets/done/01-0010.0140-core-stands-alone.md)'s
implementation. The `repair` switch gains its four conditions as a paragraph under the table —
the policy that `docs/process.md` had held since 2026-09-05, now in the file core reads — and
*Core and instance* names *a ticket's own file* in words where it had illustrated with a ticket's
path, which the new leak check would otherwise flag in the entry file itself. This project's
four verification commands join the file inside a `<project-local>` block, which the version
does not cover.

## v10 — 2026-09-20

**One core change:** the straw-dog rule gains a second occasion. It read *wrap anything a live
ticket will change, as you write it*; it now adds *or, for text already written, in the pass that
mints the ticket or decides that it will change it*. The occasion is
[rule failure 3](../rule-failures.md#3-the-straw-dog-rule-sat-at-tier-1-and-three-straw-dogs-went-unwrapped--2026-09-14)'s
second strike: sixteen bare links from core into `docs/` were counted as violations at
[01-0010.0140](../tickets/done/01-0010.0140-core-stands-alone.md)'s align on 2026-09-20 and left
unwrapped, because the rule binds to writing and nobody was writing them — they were written
before the ticket existed and became provisional the day it was minted. Wrapped at the ticket's
`/plan` the same day, with the amendment. **Same pass, one word:** *Core and instance* said
*places* for what core may name under `docs/`; the user chose the install spec's word, and the
method glossary now defines **painted door**, with *place* and *path convention* under *Avoid*.

## v9 — 2026-09-20

**One core change:** the announce sentence now also says *start every session by running
`/recall`, whatever the first message says*. Decided by the user on 2026-09-20 at
[01-0020](../tickets/done/01-0020-each-turn-knows-its-next-step.md)'s align, and the first of the pacer's core rules to land in
the entry file. The occasion is
[rule failure 4](../rule-failures.md#4-the-wake-rule-sat-in-a-diagram-and-a-greeting-was-answered-with-a-greeting--2026-09-20):
the loop diagram had said *wake with `/recall`* since v1, and on 2026-09-15 a session opened with
"good evening" was answered with a greeting. The sentence sits beside the announce line rather
than in the loop section because it is the one line every session provably reads first — the
announce line is the evidence — and it opens with the verb, as
[failure 3](../rule-failures.md#3-the-straw-dog-rule-sat-at-tier-1-and-three-straw-dogs-went-unwrapped--2026-09-14)'s
amendment taught. The diagram's *wake with `/recall`* stays as the picture of the same rule. The
user refused a carve-out for a first message that names a skill or a task; how that sits with
*one turn, one step* is the pacer's chaining question, still open on the ticket.

## v8 — 2026-09-09

**Three core changes, from an `/align` the user opened on a contradiction I had reported in v7's
own pass.** v7 was never announced by a session; both versions land in one uncommitted change, and
they are kept apart because v8's decisions were taken after v7's were written and would otherwise
be back-dated into them.

**The load-bearing section names real homes.** `Core docs and ADRs are the home for` became
`A project's architecture, ADRs and glossary`. The word was the defect: [the
glossary](../../.agents/glossary.md) reserves **Core** for the accepted shared method at its
canonical source — `.agents/` — so the section, read against this project's own vocabulary,
instructed the reader to put architecture into core. It worked: during the align I recommended a
new `.agents/architecture.md` and argued for it twice before the user refuted it, on the ground
that core is what is useful at runtime while architecture is for construction, and a recipient
needs the harness's output rather than the record of its building. That layering is now
[ADR-0001](../adr/0001-agents-is-runtime-docs-is-construction.md), written because two exchanges
were spent on a decision nothing recorded.

A sentence follows the list: **a decision forms in its owning ticket and lands in one of these when
it is ready; a decision about a mechanism lands in that mechanism's doc, and what was refuted in its
evidence.** The user's rule — *tickets can carry decisions until they are ready, then the
architecture should move to stable docs*. **P7** already fires at `/align` and says *land a resolved
decision in its durable home*; it never named the homes, and the measured cost of that gap was
`mechanism-shape`'s doc asserting rules whose why had stayed in the instruction file. Repaired in
the same session's `/maintain`.

**`<project-local>` gains a multiplicity rule**, nine words: *one block per local fact, beside the
rule it answers.* Written because I collapsed blocks into one per document three times in one
session and produced a justification each time only after the merge — the tag is a marker on a
statement, not a region of a file. It was first recorded as a note about my own habit and moved
here on the user's correction: a rule every agent in this tree needs, and one that must travel, is
not a private memory.

**The opening block sheds four shared statements** — the queue's path, *decisions live in the owning
ticket* (now stated properly in core above), and `docs/process.md`. Each is harness layout, which
*Core and instance* already says is not a reference and needs no block. Three stay: self-hosting;
the contract-change record; and **the glossary split, which is local** — no estate has
`.agents/glossary.md`, so the two-glossary arrangement is this project's answer to a collision only
this project has, its domain being the method.

**ADRs were not removed, and the reason is worth keeping.** The align opened with my recommendation
to delete `docs/adr/` and its four references as an unexercised convention, on the evidence that
this project had written none in twelve sessions. The user refused: the harness redeploys into
estates that already run on them. Meteoscape holds 7 ADRs, Forecast Collector 5, and
`docs/concerns.md` — which I had called a painted door with five transactors — exists in all four
audited estates, 1264 lines of it in Meteoscape. Both of my errors that day were the same error in
opposite directions: this project's emptiness assumed to generalise, and this project's structure
assumed to generalise. Neither took ten seconds to check. What survives is narrower and is
[01-0017](../tickets/01-0017-every-skill-and-document-has-named-producers-and-consumers.md)'s: nothing distinguishes a convention an instance
has not populated from a reference that is simply broken.

**A cost, recorded rather than repaired.** Removing the queue's path here and `/recall`'s pointer
block in the same session left a waking session meeting the queue nowhere at tier 1. Each removal
was correct by `/maintain`'s E1; the sum was not. On
[01-0018](../tickets/01-0018-rules-reach-the-occasion-they-are-for.md) as its second observed instance, and the
first anyone manufactured while tidying.

## v7 — 2026-09-09

**Four core changes, all from the user reading the file straight through.**

The title became `Entry contract`. It had been `Session entry`, which names the occasion rather
than the thing; the announce line on line 3, the glossary term, this record, and every downstream
mention already said *entry contract*, so the title was the only holdout. The announce instruction
now names that line — `the Entry contract: line above` — instead of pointing at "the line above",
which was a positional reference in the one rule whose whole job is being unambiguous evidence.

`<project-local>` got its own section. It had none: the marker was used twice in the file and
explained only in passing inside **Core and instance**. Two rules, one of them reaching tier 1
for the first time — a block is carried *only* for a fact that would differ in another project,
which had lived since 2026-09-06 in
[01-0010](../tickets/01-0010-a-shared-harness-improves-without-losing-project-conventions.md#resolutions-and-constraints)'s
resolutions and nowhere a session would meet it. It was applied by hand to `/recall` in this same
pass, from the ticket, which is what showed it had no reachable home. The section was drafted at 90
words and cut to 40 on the user's *write for a capable model*: the glossary's definition, the
forcing example, the sentence saying what the rule implies, and finally the pointer to `/skill-up`
all came out. `/skill-up` already carries that as a rule — *a skill is instruction, not story* —
so the padding was a violation rather than a style choice.

**Core and instance** lost its self-hosting paragraph as prose and kept it as a block. My first
attempt merged it into the file's opening `<project-local>` block, on the reasoning that *develops
the harness using its own loop* already said it. The user asked what had forced that, and nothing
had: the two are different facts. One is how work is done here; the other is a reading instruction
for the core/instance rule, and its reader is someone inside that section. It went back there as
its own block. The reference rule left as a paragraph and came back as a clause in the exemption
sentence: 45 words became 26, and the forcing case it named went to the new section.

The word *sidecar* left the entry file. The glossary reserves against it for **Evidence** —
*sidecar describes a file's position, never its contents* — and the removed paragraph used it
twice, so the one file every session reads was teaching the noun the glossary forbids.

**Reported in the same pass and not changed, because each needs a decision:** `Core docs and ADRs
are the home for` names a home this project has never created while the file's own block routes
decisions to tickets; and this record's statement of what a version covers — the announce line,
general rules, loop, switch roster, straw-dog convention — does not name **Core and instance**,
either load-bearing section, or **Helpers**, so four sections of the contract sit outside the
scope the version claims to cover.

## v6 — 2026-09-09

**One core change:** a straw dog is wrapped at its authored home, never where the harness installs
or derives it; what lands there takes the content and not the tag. The wording went through the
user twice: *wrap what is authored* named the act and left the reader to infer the thing, and its
first draft called an installed block a *copy*, which the glossary reserves against for exactly
that noun. The section was also cut from 152
words to 114 at the user's instruction in the same pass — the reasoning left the entry file for
this record, since a tier-1 rule pays its cost every session. Decided by the user at
[01-0011.0025](../tickets/done/01-0011.0025-archive-duty-reaches-maintain.md)'s `/maintain`, from
a concrete miss in that same pass. P8 was minted as an expiring rule, and its marking was put in
the mechanism's doc rather than on the rule, on my wrong claim that a rules file could not hold
the tag. Two probes settled it: the installer parses a wrapped section and renders a byte-identical
block, and the listing finds a straw dog written in a rules file. The rule now has one wrapper at
its authored home instead of a note two files away. The refusal that enforces it is
`inject_rules.py`'s — a `<straw-dog>` inside a rule body, which would be copied into every target
and then blanked by the listing, is refused — and the grammar is the format shelf's.

## v5 — 2026-09-08

**One core change, in two parts.** The `<temporary>` convention is renamed to `<straw-dog>`,
attributes unchanged, after the user named the concept: a thing made to serve until the real one
arrives and then be discarded. And the section that described the convention now instructs the
writer — wrap it when you write it, anywhere, and in code as a `TODO` naming the ticket — with one
line drawn against wrapping everything: what has no named successor is a claim. Decided by the
user at [01-0011.0070](../tickets/done/01-0011.0070-straw-dogs-marked-and-found.md)'s align; the
evidence was four unwrapped expiries the injector's verify found the day before.

## v4 — 2026-09-08

**One core change:** a general rule that an `<installed>` block in a file is not that file's to
edit — change the rule in the rules file of the mechanism named on the block, and re-install.
It replaces a rule the mechanism shape would otherwise have installed into two skills, and the
per-block notice Life's injector writes, with one sentence every session reads. Decided by the
user at [01-0011.0020](../tickets/done/01-0011.0020-rules-one-home.md)'s align.

## v3 — 2026-09-06

Several core changes, landed together after the user added a body of general rules and the agent
reviewed them. Deciding tickets vary by change and are named below.

- **General rules section added.** "Do not generalize from one shape" promoted from `/plan` and
  `/implement` to the entry file. Two shape-exploration dispositions added — what the shape is one
  of, and how it is built. "Recency for evidence, longevity for principles" added.
- **`shape` defined at Tier 1**, held between an idea and a thing, pointing at
  [the glossary](../glossary.md). Being a shape says nothing about being load-bearing — an
  implementation method is a shape too. → [01-0012](../tickets/done/01-0012-hierarchy-coherent.md).
- **"Document load-bearing, code&comment the rest"** added: constitution, structure and
  load-bearing decisions belong in core docs, with a bad/better example.
- **"What makes a thing load-bearing"** added: a multi-factor test and a counter-test.
  → [01-0012](../tickets/done/01-0012-hierarchy-coherent.md).
- **Loop line:** `/spec` named as a return path for load-bearing shapes. Helper descriptions moved
  into a `Helpers` subsection, and `/dream` moved there from the loop paragraph.
- **Temporary statements:** the condition reads "the ticket is done, or the condition is fulfilled".
  The sentences describing what `/maintain` does with the blocks — enumerate in scope, report
  unbound expiries, remove the ones whose condition holds — moved into
  [the skill](../../.agents/skills/maintain/SKILL.md), landed by
  [01-0010.0070](../tickets/done/01-0010.0070-install-maintain.md).
- **Installed list:** `/maintain` and `/discover` added; a line names what the file mentions but does
  not install — `/recall`, `/conclude`, `/dream`, `/edge`. `/discover`'s standing is
  [01-0010.0090](../tickets/done/01-0010.0090-install-discover.md)'s.

**Not a bump:** typo repairs, the counter-test's polarity fix, and the section heading change from
"'Load-bearing' quantified" to "What makes a thing load-bearing" — corrections to statements whose
intent did not change.

## Open about this mechanism

- Nothing checks that a session's announced version matches the file. The announce line is the
  contract's [delivery evidence](../glossary.md), and it is currently self-reported.
- Where this record belongs is provisional. It follows
  [one evidence record per mechanism](../../.agents/skills/mechanism/SKILL.md#three-homes-and-the-chain), but a version
  delta is closer to an operational record than to a lesson.
  [01-0016](../tickets/01-0016-each-skill-owns-its-own-responsibility.md) owns the placement.
