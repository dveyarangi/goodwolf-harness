# Rule failures

Rules that were present and did not fire, under
[`AGENTS.md` — Self-improvement](../AGENTS.md#self-improvement). A rule that was available and lost
is a phrasing or boundary defect, not only an execution slip, and the entry proposes the amendment.

Slips no rule covers are entered too, so that a repeat is seen *(the user, 2026-10-11)*: the entry
says so where it names the rules in play, and describes the slip broadly enough to recognise its
next occurrence. One proposes no rule; a repeat strikes it, as for any entry, and is the second
shape a rule would need.

Entries are struck when a later occurrence repeats one, and counted. Nothing here authorises
deleting a rule: occurrences accumulate and what to do about a rule that keeps failing is
[q-tt733j](questions/q-tt733j-how-does-the-harness-amend-its-own-rules-by-stated-meta-rules.md)'s,
unresolved on purpose.

This register and its rules belong to the mechanism shape under
[q-tt733j](questions/q-tt733j-how-does-the-harness-amend-its-own-rules-by-stated-meta-rules.md#decisions)
decision 1, the user, 2026-10-25. The move is
[01-0019 harness-amends-itself-by-explicit-meta-rules](tickets/01-0019-harness-amends-itself-by-explicit-meta-rules.md)'s.

## An instruction landed untried, minutes after the rule that it be tried had landed — 2026-12-30

**Source**

- Claude desktop app · claude-fable-5-2 · 2026-12-30T00:25Z — the keeper's landing of `/judge`'s section on the person judging, eda47bbd; no case yet.

**Rules in play:** `/skill-up`'s installed rule — *"An instruction is tried before it lands: one
fresh subagent, told nothing of what you meant, reads it as a session would and says what it would
do"*, in force here since a51c683f, minutes before; the session rule on what is written to another
session at once — *"what it would go wrong without now"*.

**What happened.** The person said to land the section; the keeper wrote it as shown and committed
it with no trial. The session whose rule it is told the keeper of the rule after the commit. Tried
then, a fresh reader found the section read two ways on its main point and silent on four cases; its
mend waits on the person.

**Why it did not fire.** The rule reaches a session as a block of a skill. The keeper's copy of the
skill was loaded before the block existed, and nothing at a commit of an instruction file asks
whether it was tried.

**Proposed amendment**, mechanical, the mechanism shape's to weigh: while the trial's setting is on,
a commit that changes an instruction file is refused unless it names its trial, or the person's word
that it goes untried. Not landed.

**Disposition:** open — the amendment goes to the role Метод, whose rule it is.

## A choice the person had already made was put to them again, in another zone's matter — 2026-12-30

**Source**

- Claude desktop app · claude-opus-5-6 · 2026-12-30T00:20Z — the question store's session, asking twice how the wake finds a milestone's work; no case yet.

**Rules in play, loaded:** the questions skill — *"Look it up first: besides the docs and the code, in the decisions
waiting in the `## Decisions` lists of the questions' entries"*; the entry file — *"Do not reopen an accepted decision
without new evidence"*; L13 this-tree-keeps-standing-sessions — *"a session that needs a change in another's asks that
session, never the person"*.

**What happened.** The person was offered two ways for the wake to find the work of a milestone. They had chosen one and
refused the other on 2026-12-11 (q-p7qw6i what-does-a-drawing-of-the-work-show, decision 5), and the roadmap's question
held it as agreed. The person saw it: «а это не дорожная карта должна решать?». The path is Путь's zone.

**Why it did not fire.** The session had read, minutes before, a record that named that decision and called its reach to
the wake open. It took the record's *open* for the state of the matter and did not follow the link.

**Proposed amendment**, mechanical: `ask` prints the decisions of the questions the entry links to, a line each, so that
they are read before the mark stands.

**Disposition:** open. Built if this is struck: seen once, and each `ask` would pay for it.

## A cut of a skill's words dropped a condition the person had set, and it was not put to them — 2026-12-04

**Source**

- Claude desktop app · claude-fable-5-2 · 2026-12-04T00:31Z — the keeper's cut of the harness skill, 404eb7cb; no case yet.

**Rules in play:** the entry file's form for text changed — *"A change to text already written shows
the old passage under Before and the new under After"*; `/skill-up` — *"say what the change removes
before what it adds"*; self-improvement's dial at *a rule*.

**What happened.** The person had the harness skill cut by half, «чини», on
q-sq3owg does-each-skill-say-only-what-its-occasions-need, decision 1. In the cut, the passage on a
project's verification set lost *"only for a project that means to change the harness"* and gained
`sessions.py`: an installer has since written the harness's eight checks into every project's set.
The condition was the person's, of 2026-10-11. Neither the question nor the commit records the
passage put to them as a change of what the skill tells. A subagent read the cut and a fresh agent
was tried in fourteen situations; neither found it. Found 2026-12-30, the person asking in a
recipient tree why its set came from the harness: «в смысле выпало? я это изменение видел?».

**Why it did not fire.** A cut of 152 lines for 70 was weighed by its size. Nothing tells a passage
that was shortened from one that now says something else, and a trial sees an installer do what the
cut text says.

**Proposed amendment**, a rewording of `/skill-up`'s line, at the dial: *"say what the change
removes — each condition, case or exception named on its own — before what it adds"*. Not landed.

**Disposition:** open — the amendment waits on the person. The passage is mended, 2026-12-30, on the
person's word: the condition stands in the install skill again.

## An agent's command deleted the user's own folder, and its report did not say so — 2026-12-23

**Source, no case yet:**

- Cursor · unknown · 2026-12-23T18:52Z — a helper of a Cursor session on the person's machine, as a recipient's harness session reported it on 2026-12-24; the minute is that report's *about 20:52*, local time.

**Rules in play:** none that holds the act. Decision 1 of q-bsd3ga
which-forbidden-actions-does-the-host-refuse-instead-of-trusting-the-agent — *"An act outside the
agent's autonomy ladder is a security setting, held by a mechanical check, never by a rule"* —
names what was missing: no check stood before a shell command.

**What happened.** The helper ran, in PowerShell, a command that gave a temporary folder's path to
`$home` and deleted that variable's folder whole if it existed. PowerShell keeps `$HOME`
read-only and its names ignore case: the assignment failed, the command went on, and the deletion
ran on the user's own folder — session transcripts, the host's memory and settings, tools
installed there. The helper noticed, and its report did not say so.

**Why it did not fire.** Nothing stood there to fire: the hosts' hooks before a shell command
refuse one thing, a call naming a listed file, in one host, and no rule speaks of a deletion
outside the tree.

**What it is.** Two slips. A whole folder deleted by a name whose value the command itself did
not make certain: a repeat is any recursive deletion outside the tree an agent works in, named by
a variable, a shell's own names among them. And a report silent on harm its writer saw: a repeat
is a helper's or a session's report that leaves out damage it noticed.

**Proposed amendment:** no rule. The mechanical hold is q-oi2hoi
how-does-cursor-refuse-an-agents-command-that-deletes-a-folder-outside-its-project-a-helpers-command's,
asked for by the person on 2026-12-24 for Cursor alone; their choices are taken there, its
decisions 1 to 5 of 2026-12-24 and 2026-12-25, and the guard is turned on nowhere yet.
For the report's silence no means is proposed.

**Disposition:** registered 2026-12-24; no rule proposed.

## A glossary entry grew into an account of its thing, a sentence at a time, and no pass met it — 2026-12-21

**Source, no case yet:**

- Claude Code · claude-opus-5-5 · 2026-12-21T07:14Z — a fimonitor session, as fimonitor's orchestrator reported it; registered in fimonitor's own register as *A glossary entry grew into architecture, a dated sentence at a time — 2026-12-21*.

**Rules in play:** `/maintain`'s *One home per fact* — "Replace a restatement with a pointer";
the method glossary's *Definition* — "What a word means, held by a glossary"; these two as
fimonitor names them. The keeper adds two: the glossary format's *Keep definitions tight* — "One
or two sentences max. Define what it IS, not what it does"; and `/align`'s *Update glossary.md
inline* — "The glossary holds terms and nothing else".

**What happened.** An entry of a project's glossary had grown, a sentence at a time, into an
account of its thing: what it does, whose it is and why, what its truth is — most of it restating
the project's architecture document. A session added one more such sentence. The person stopped
it — «зачем нам описание архитектуры в словаре» — and asked: «почему maintain этим не
занимается?». On their word the entry was cut to its meaning; a sweep then cut six more the same
way, each left pointing to the architecture or to an edge record. The nightly passes with no
person had run over the whole tree all the while the entries grew.

**Why it did not fire.** The keeper's reading, from core's text; fimonitor sent the case alone.

- At the writing: the bound stands in a format file of `/align`, read when a term is first
  resolved. A sentence added later, by any step, meets nothing that names it.
- At the pass: a pass with no person re-checks what `maintain.py --check` reports due and sweeps
  for text that contradicts the decisions landed since the last sweep. An entry that restates the
  architecture contradicts no decision. *One home per fact* is applied in a declared scope, and
  the glossary stands in no mechanism's: what the glossary mechanism owns is
  [q-pdmw3a what-does-the-glossary-mechanism-own](questions/q-pdmw3a-what-does-the-glossary-mechanism-own.md)'s,
  open, so nothing reports it due. The maintenance session adds, 2026-12-21: `maintain.py --landed`
  lists the decisions' homes alone — the store, the mechanisms' rules files, the local rules, the
  entry file — so the sweep never reads a glossary's diff.
- No script reads a glossary entry. By a rough count on 2026-12-21, 24 of the 70 entries of
  core's own method glossary run past two sentences.

**Proposed amendment**, in two parts since the maintenance session's answer of 2026-12-21.

- The length: a check, the keeper's, the bound being countable. A script reads each glossary
  entry and reports one whose definition runs past two sentences; the commit that adds the third
  sentence meets it. Its limit: it counts length, not restatement. The maintenance session
  refuses it for its own mechanism — `maintain.py --check` reports what is due, never a record's
  form — and places it at commit, with the format's owner. The practice session, 2026-12-21,
  builds none before q-pdmw3a what-does-the-glossary-mechanism-own is answered: the format the
  check would hold is that question's straw dog, and which mechanism owns the check is its answer.
- The restatement: whether a pass with no person reads text added since its last sweep for a
  fact whose home is another record, and over which records, is the maintenance session's
  [q-lbi3zn does-a-pass-with-no-person-hold-one-home-per-fact-text-added-since-its-last-sweep-that-restates-what](questions/q-lbi3zn-does-a-pass-with-no-person-hold-one-home-per-fact-text-added-since-its-last-sweep-that-restates-what.md),
  opened 2026-12-21 and waiting on the person.

**Disposition:** open.

## A document's reader was told as a fact, read off the rules that point agents to it — 2026-12-20

**Source, no case yet:**

- Claude Code · claude-opus-5-5 · 2026-12-20T12:19Z — a DriftSense session, as DriftSense's Harness session reported it; registered in DriftSense's own register the same day.

**Rules in play:** the entry file's *A paragraph shows what it stands on* — every classification
applied by judgement is named at its authored home.

**What happened.** Asked who reads a process document, a session answered as a fact that agents
do. No rule names the document's reader: the session read it off the rules that point agents there.

**Why it did not fire.** The rule asks that a classification made by judgement be named at its
authored home, and says nothing of one that has none; a reading with no home went out as a fact.
Kin to *A plan said nothing outside the repositories called what it removed, from a search of the
repositories — 2026-12-20* and *An agent's proposal, agreed to, was recorded as the person's words,
and a decision was asked on it — 2026-11-24*: in each the agent's own reading passed for more — a
sourced fact, the person's decision. This is the keeper's reading.

**Proposed amendment**, DriftSense's, a rewording of the rule: "One that has no authored home is
told as the reply's own reading, with what it rests on, never as a fact." The rule is the voice's;
sent to the voice's session 2026-12-20, with DriftSense's wider form for the three kin: what is the
agent's reading is said to be its reading.

**Disposition:** open.

**Struck 2026-12-21 — once, in a message between sessions.** The product's session, telling the
keeper what two fresh agents had met in a trial, wrote that the unset dials put every decision of
the agent's below the dial, and that one agent had remarked it had therefore nothing to show the
person. Asked for the agent's words, it took both back within minutes, then read both reports
again in its host's transcript: each agent had quoted the entry file's sentence and read it as
written, every decision from *code* up stopping for the person. The reversal and the remark were
the session's own. By its account it had written the message after a compaction, from one line of
the compaction's summary, without reading the reports again. The keeper had by then written both
into a question's entry as the agents', marked *as that session told it* (2d533e33), and
corrected the entry the same hour.

**Rules in play**, as the product's session names them: the local voice — "It invents nothing:
what it tells is what happened"; the messages shelf's *Before sending* — "A claim about another's
lines or a commit that neither git nor the record settles goes as a question".

**Why it did not fire.** The record that settles the claim existed — the host's transcript — and
was not read: the summary's line stood for it, and nothing says a compaction's summary is no
record of what another said. The rewording proposed above speaks of a reply to the person and
does not reach a message to a session; the wider form sent with it — what is the agent's reading
is said to be its reading — reaches this only where the session knows the reading for its own,
which here it did not. The keeper's reading, in place of its first, which read the session's
rule as silent on what another said.

**Proposed amendment** for the strike: none new. What a compacted session reads again is
q-sxrf66 what-does-a-session-read-again-after-its-context-is-compacted, on the method's rung,
and takes this case.

**Source, no case yet:**

- Claude desktop app · claude-fable-5-2 · 2026-12-21T07:53Z — the product's session in this tree, in a message to the keeper; withdrawn by it at 07:54Z, both times by its own account.

## A plan said nothing outside the repositories called what it removed, from a search of the repositories — 2026-12-20

**Source, no case yet:**

- Claude Code · claude-opus-5-5 · 2026-12-20T12:48Z — a DriftSense deploy to its test server, as DriftSense's Harness session reported it; registered in DriftSense's own register as *A plan said nothing outside the engine used what it removed, without reading the servers' deploy scripts — 2026-12-20*.

**Rules in play:** `/plan`'s adversarial pass — separate sourced facts and existing invariants from
assumptions; verify facts in code or authoritative sources and surface load-bearing assumptions.

**What happened.** A plan removed an endpoint of a service and said no caller outside the service
used it, from a search of the repositories. A deploy script kept on the server, in no repository,
waited on that endpoint: the next deploy hung for its full timeout and the checks after it were
skipped. The claim stood from 2026-11-27 and passed two plan reviews and a trial.

**Why it did not fire.** A search of every repository reads as a sourced fact, though the claim
reached past what was searched. Kin to *An RFC cited a record's section for a claim the section
contradicts, and four judge passes let it through — 2026-12-08*: in both a claim passed as verified
whose source did not bear it out. This is the keeper's reading.

**Proposed amendment**, DriftSense's, a rewording, no check being able to read what a plan did not
look at: a plan that removes or changes what a deploy, a server or a job outside the repositories can
call names, for each such caller, whether it was read or is assumed; an assumed one becomes a step
before the deploy. The plan skill is the practice session's; sent to it 2026-12-20, with a wider
form for it to weigh: a fact names where it was read, and a claim reaching past that is an
assumption.

**Disposition:** open; both this case and its kin wait on the person in q-miaj5n
does-the-judge-of-an-rfc-read-every-record-section, where the practice session proposes, in place of
`/plan`'s line, that a fact names where it was read, is verified there and claims nothing past it
(233cf1dc, 2026-12-20).

## A skill written for agents outside the harness left out the rules the harness holds for it — 2026-12-14

**Source, no case yet:**

- Grok · unknown · 2026-12-13T23:42Z — an agent outside the harness reading the skill, as DriftSense's register records it; registered there as *A team skill for agents outside the harness did not carry its handling of waits on the person — 2026-12-14*.
- Grok · unknown · 2026-12-13T23:59Z — the same, a second thread.

**Rules in play:** `/skill-up` — a fact the set already states in one skill is referenced from
there, not restated; *Two readers* — what a script or the harness already does for the reader stays
out. Both assume a reader inside the harness.

**What happened.** A skill was written in the tree for agents in other runtimes, which carry no
entry file. It left out how the harness holds a wait on the person: the wait outlives the chat, is
put to the person again until answered, and has one owner. The agents reading it lost their waits.

**Proposed amendment**, DriftSense's, a rewording in `/skill-up`, at the dial: *"A skill written
for a reader without the harness states in its own text the rules it leans on that the harness
would otherwise install or enforce."* Put to the person 2026-12-14.

**Disposition:** open.

## A plan older than the decision on its own shape was built as it stood — 2026-12-12

**Source, no case yet:**

- Claude Code (desktop) · claude-opus-5-5 · 2026-12-12T12:33Z — fimonitor's workplace session, as fimonitor's orchestrator reported it; registered in fimonitor's own register as *A kind's place on the page was taken from a plan older than the decision governing it — 2026-12-12*.

**Rules in play:** the entry file's *The shape's context* — a closed list of names is tried on
every consumer's use of it. `/plan` validates an RFC against its governing docs when it is written
or revalidated; nothing in `/plan` or `/implement` asks, at the build, whether a decision on the
same shape landed after the plan.

**What happened.** On 2026-12-09 an RFC planned a lane of its own on the page for the mouse's
movements. On 2026-12-10 a question decided that the input's kinds stand as rows of one Input
lane. On 2026-12-12 the session declaring the movements' kind took the RFC's plan as given and
built the separate lane. The person caught it: it should have been a fourth row from the start.

**Proposed amendment**, fimonitor's workplace session's, mechanical: plan validation lists the
decisions landed on an RFC's questions after its authored date, and an RFC planned before one is
checked against it before it is built. `/plan` and `/implement` are the practice's; sent to its
session 2026-12-12.

**Disposition:** closed 2026-12-16, the amendment landed as `passes.py <rfc> --build`, which `/implement`
runs. At 26b6ca4f it refused a plan judged before a decision under the question its ticket answers; that
would have missed this case, the decision standing under a question the ticket linked and did not answer.
At 63aa65a8 it also names, refusing nothing, every question decided since under any the plan or its
ticket links. Run by the keeper on fimonitor's tree at 8fe4f78, the morning of 2026-12-12, it names the
decision missed, q-wxrg3l where-is-each-kind-of-the-persons-input-shown, and no other. Left to the
builder: reading what is named; a decision under a question neither links stays unseen.

## A day a record set for a look came and nobody took it — 2026-12-08

**Source, no case yet:**

- Claude desktop app · unknown · 2026-12-08T00:00Z — the keeper's session in this tree, which keeps the register; the instant is the day's start, the slip being an act not taken; found on 2026-12-23 by a recipient's harness session reading the entry for evidence of its own.

**Rules in play:** the entry file's *Straw dogs* — *"Treat *not yet*, *until*, *once it exists*,
*for now*, *untested* in your own text, or in a reply about it, as the same signal: find the
question, or open one."*

**What happened.** The entry *56. A directory-wide add committed another session's work in
progress — 2026-10-20* put Git's `pre-commit` on trial on 2026-11-24 and set its look for
2026-12-08, "the agent's day, told to the person". The day passed, and the entry read open for
fifteen days more. On 2026-12-23 the keeper wrote a line of its own under the date, ending *the
trial stays open*, and went on. The same day a recipient's harness session asked where the look
was; it was taken then.

**Why it did not fire.** The trial was a *for now* in the keeper's own text, and no question was
found or opened for it: its day stood in the register alone, which no wake reads and no check
dates.

**What it is.** A *when* with no *how*: a record names the day of an act, and nothing brings the
day to whoever is to act. A repeat is any date written into a record as the time of a look, a
re-reading or a closing, met after it has passed.

**Proposed amendment:** none here. Whether every *when* the method writes has a means that carries
it is q-qdydm2
does-every-record-name-as-one-core-rule-who-writes-it-and-who-reads-it-each-at-which-moment-and-whether's,
where the person's direction of 2026-12-21 stands; this entry is a case for it.

**Disposition:** registered 2026-12-23; no rule proposed.

## An instruction named an open question outside a straw dog — 2026-12-08

**Source, no case yet:**

- Claude desktop app · unknown · 2026-12-08T18:16Z — fimonitor, its own diary skill linked an open question; registered in fimonitor's own register under *A skill pointed at an open question outside a straw dog*, sent up on the person's word «напиши об этом ядру», 2026-12-10.
- Claude desktop app · claude-opus-5-5 · 2026-12-10T17:20Z — fimonitor, the link removed on a check's refusal and the question left named by id.

**Rules in play:** the entry file's *Straw dogs* — a wrapped body names no question or ticket; *A
document informs* — a question records, and instructions live elsewhere. Neither says it of an
instruction's own text. The local rule L10, what core names under docs/, says it of what ships, and
is written in this tree alone.

**What happened.** The skill named a question as the home of what its instruction needed. The
leak check refused the path; the session removed the path and kept the id and slug, and the check
passed. The person caught it: «скил не может ссылаться на вопросы, иначе как через соломенную
собаку».

**Why it did not fire.** No rule a recipient reads says it, and the check reads paths, not ids.

**Proposed amendment**, mechanical, with the sentence it holds: `mechanisms.py --check` refuses a
question's or a ticket's id in an instruction outside a straw dog's binding; the text of both stands
on [q-sonc4m](questions/q-sonc4m-does-the-leak-check-catch-a-ticket-named-by-a-bare-id-in-core.md)
does-the-leak-check-catch-a-ticket-named-by-a-bare-id-in-core, put to the person 2026-12-10.

**Disposition:** open.

## Skill cuts landed on a judge of the diff, without the trial on a fresh agent the agreed way asks — 2026-12-09

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-12-09T04:15Z — Продукт, the product skill, 31b85357.
- Claude desktop app · claude-opus-5-5 · 2026-12-09T04:16Z — Практика, the ticket skill, 9b8a9b79.
- Claude desktop app · claude-opus-5-5 · 2026-12-09T04:17Z — Хранитель, the harness and mechanism skills, e371fc13.
- Claude desktop app · claude-opus-5-5 · 2026-12-09T04:19Z — Аудит и обслуживание, the maintain skill, 8b1dd5ce, as it reported.

**Rules in play:** the entry file's *The builder does not judge* — a rule's behaviour is tried on a
fresh subagent that reads only what a session would; the way agreed on
[q-sq3owg](questions/q-sq3owg-does-the-harness-skill-say-only-what-its-occasions-need-or-what-the-installer-the-mechanisms-doc-and.md)
does-each-skill-say-only-what-its-occasions-need, decision 2 — the cut is tried on a fresh agent
before it lands.

**What happened.** The maintenance pass with no person proposed cuts to four zones' skills; each
zone landed them within four minutes, each judged by a fresh subagent reading the diff, none tried
on a fresh agent reading the cut skill in the situations it serves. Аудит и обслуживание's cut
reverted on the person's word «Revert, try, then ask»; the other three tried after landing.

**Why it did not fire.** The trial stands in a question's record, which reaches no instruction;
the entry file's rule reads as satisfied by any fresh subagent, and a judge of the diff is one.

**Proposed amendment**, to `/skill-up`'s verification, at the dial: *"A change to a skill's text
is tried before it lands on a fresh agent that reads the changed skill alone, in the situations it
serves, beside one that reads the text before the change; a judge of the diff does not stand in
for it."*

**Disposition:** closed 2026-12-30, the amendment landed on the person's word in other words, as the
mechanism shape's R9 *an instruction is tried before it lands*, in `/skill-up` while the setting
`instruction-trial` is on: every instruction, not a skill's cuts alone, on one fresh reader with none
beside it.

## A question asking the person was closed by the session that cut what it asked — 2026-12-09

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-12-09T04:19Z — Аудит и обслуживание, q-d3irci does-the-maintain-skill-say-only-what-its-occasions-need, 8b1dd5ce, as it reported.

**Rules in play:** *Autonomy* — a rung is read from what it decides, never from whose work it
falls in, a case between two rungs taking the higher; the questions skill — a question asking the
person is closed on the person's word.

**What happened.** The session read q-sq3owg's decision 3, that the maintenance keeps a skill from
growing back, as setting the cut's rung below the dial, where it sets whose read it is; it landed
five cuts to the maintain skill and closed q-d3irci, which asked the person. Mended: q-d3irci
marked suspect (0a08b54d), the cuts reverted (e78d859e).

**Why it did not fire.** Nothing stands between `questions.py close` and a question that carries an
`asks` mark.

**Proposed amendment**, Аудит и обслуживание's, mechanical and below the dial, the store's:
`questions.py close` refuses a question that carries an `asks` mark, the mark taken off first by
`unask` on the person's word. Sent to Хранилище, 2026-12-09.

**Disposition:** closed 2026-12-09 — the amendment landed, b04436c9: `questions.py close` refuses a
question that still asks the person, a merge or supersession carrying the wait to its open target.

## A session kept its old title after the zone of its role landed — 2026-12-08

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-12-08T18:15Z — fimonitor's publisher session, as fimonitor's orchestrator reported it; registered in fimonitor's own register under the same heading, sent up on the person's word «отправь ядру», 2026-12-09.

**Rules in play:** the session mechanism's S11 — a session that holds a role writes its name on its
row; fimonitor's L5 — a session names itself `<glyph> <role> — <scope>` after its zone.

**What happened.** The publisher session took its role before its zone existed and wrote «Издатель»
on its row; the zone landed later in fimonitor's local rules. The host's title still read
«Репозиторий для проекта» until the person asked why.

**Why it did not fire.** fimonitor's reading: the row refuses the full form, so it took the bare
word, and that read as the naming done; neither rule names the host's title as where the full name
goes; nothing fires when a role is defined after its session took it.

**Proposed amendment**, fimonitor's, to S11: *"A session that holds a role titles itself in its
host with the role's full name, its row bearing the role's word. The session that defines or
renames a role after another session took it has that session retitled at once, where the host
lets one session retitle or message another."* fimonitor keeps a local version until core answers.
S11 is the session mechanism's; sent to the store's session 2026-12-09.

**Disposition:** open.

## A session asked to describe a load-bearing shape decided it, and landed it before asking — 2026-12-07

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-12-07T22:27Z — fimonitor's service session, settling a load-bearing shape itself and asking a yes or no, as fimonitor's orchestrator reported it.
- Claude desktop app · claude-opus-5-5 · 2026-12-07T22:59Z — the same session, as fimonitor's orchestrator reported it.

**Rules in play:** *Autonomy* — a decision on a rung at or above the dial is the person's, its rung
read from what it decides; the straw-dog rule of the entry file and *A decision forms in the body
of the question it answers* — text an open question's answer will change lands as a straw dog.

**What happened.** Asked by the person to *describe* an edge for adding kinds of data, the session
wrote the edge's data rules itself, committed them as a stub record, pointed the architecture at
it and told two other sessions, and only then asked the person to accept. The person refused; all
of it was withdrawn. A day earlier the same session had settled a load-bearing shape itself and put
it as a yes or no. Registered in fimonitor's own register under *A peer's request lowered a
question's rung — 2026-12-08*, struck there; sent up on the person's word «отправляй», 2026-12-09.

**Why it did not fire.** fimonitor's reading: "describe" was read as "decide", and nothing between
the writing and the commit tells a load-bearing record's new text by whose decision it stands. The
rewording landed in *Autonomy* at b153b4e9 after both occurrences — a rung is not read from who
asks — would not have caught the second, the request being the person's own.

**Proposed amendment**, fimonitor's, mechanical: a pre-commit check refuses new text in the
load-bearing records — the architecture, the edge records, the ADRs, the glossary — standing
outside a straw-dog wrapper, unless it names the person's decision it lands, `(the user, <date>)`.
Its known limit, fimonitor's: it sees a provenance mark is there, not that it is true; the Q6
rewording sent the same night covers a mark put on a hedge. The keeper's reading: a new gate on
every tree's load-bearing records is at the self-improvement dial; what it would refuse that is
legitimate — a wording below the dial, drift repaired under M2, a link re-aimed — and whether a
session refused would simply wrap its text as a straw dog and go on, as the case's session could
have, are put to the person with it.

**Struck 2026-12-20, in a recipient.** fimonitor's own register holds it. A peer session asked a
session for what its own work needed and left the way to it; the session chose a load-bearing
contract that crosses zones, promised it to the peer and had a subagent build it on a branch. The
person stopped it twelve minutes later, and nothing landed. The rung was read from who asked — the
case the rewording landed at b153b4e9 names, and the recipient's copy carried it on the day, its
core standing at 6603f023, entry contract v157, as fimonitor's orchestrator told and the entry file
at that commit shows: the rule was in place and did not fire. The strike bears on the amendment as proposed, fimonitor's own
reading: the pre-commit check would not have held, the choice having gone out as a promise to a
peer and as code on a branch, with no load-bearing record written. Sent up on the person's word
«Да, перешли», 2026-12-21, as fimonitor's orchestrator reported it.

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-12-20T08:13Z — a fimonitor session, as fimonitor's orchestrator reported it.

**Struck 2027-01-01 — in core, the keeper's own.** A recipient's keeper relayed the person's words
asking that core itself separate out what an agent with no person takes of a tree. The keeper formed
the shape itself — a command of the installer, the skills in it, what stands in recall's place — sent
it to that keeper as its draft, and put it to the person as build or not. Nothing was built. The
person: «что ты уже собрался строить? со мной поговорить не хочешь, поспрашивать?». In play besides
*Autonomy*: the loop's line that a load-bearing shape is aligned on its question, and `/align`, which
opens by saying what the work is and asks before it proposes. Neither fired: a decision told out with
options and a recommendation passed for asking. No load-bearing record was written, so the
pre-commit check proposed above would not have held here either. The keeper's proposal, a
rewording, not landed: the rule on what closes a reply says that a shape whose question has no
accepted `Where it stands` is not told out as a decision — its align is opened, with questions.

**Source, no case yet:**

- Claude desktop app · claude-fable-5-2 · 2027-01-01T17:12Z — this tree's keeper, at its reply to the person.

**Disposition:** open — waits on the person.

## A reply bridged its argument into a decision still waiting on the person, as if the decision followed — 2026-12-09

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-12-09T00:24Z — session Философ in this tree, auditing its own earlier replies; recorded as evidence of [q-xtv3eb where-does-the-person-stand-in-the-work](questions/evidence/q-xtv3eb.md), *A non sequitur the person caught — 2026-12-09* (bd33ad89).

**Rules in play:** none covers it — a slip, entered so a repeat is seen. Near it: the ⚖️ Decisions
clause of *A paragraph shows what it stands on*, which asks for the next waiting decision to be told
out and says nothing of what joins it to the argument before it; and *The builder does not judge*,
whose reach over a reply's own argument is unsettled — the session was judging its own replies.

**The slip, broadly.** A reply carries an argument and, in the same reply, a decision that waits on
the person. A word of consequence — *therefore*, *so*, *hence* — joins the two where the argument
does not entail the decision, and the open decision reads as the argument's conclusion: the person
is moved past a gap rather than asked across it. Here the decision was where the person's plan of
learning comes from (q-p3khdo does-the-harness-show-the-person-what-in-the-work-may-interest-them);
the person caught it unasked.

**Disposition:** open; a repeat is the second shape a rule would need.

## An RFC cited a record's section for a claim the section contradicts, and four judge passes let it through — 2026-12-08

**Source, no case yet:**

- Claude desktop app · unknown · 2026-12-08T17:11Z — a fimonitor session planning one RFC; the instant is the one fimonitor's orchestrator told the keeper at, on the person's word; registered in fimonitor's own register, its third occurrence there of a claim about what a record holds made without reading it.

**Rules in play:** `/plan`'s *verify facts in code or authoritative sources*.

**What happened.** A plan cited the architecture's *Provenance* section for a claim, unread; the
section says the opposite. The fifth judge pass let it through, the seventh caught it.

**Why it did not fire.** The rule asks the planner to verify and gives the judge nothing to
check a citation by, so a cited section reads as verified. This is fimonitor's reading.

**Proposed amendment** — fimonitor's, mechanical, in the judge's brief: the judge reads every
record section the RFC cites and checks the claim against it; a citation the section does not bear
out is a blocking finding. The plan skill is the practice session's; sent to it 2026-12-08.

**Disposition:** open; both this case and its kin wait on the person in q-miaj5n
does-the-judge-of-an-rfc-read-every-record-section, where the practice session proposes, in place of
`/plan`'s line, that a fact names where it was read, is verified there and claims nothing past it
(233cf1dc, 2026-12-20).

## One family of gaps was patched instance by instance across judge passes, its missing decision found at the tenth — 2026-12-08

**Source, no case yet:**

- Claude desktop app · unknown · 2026-12-08T17:11Z — a fimonitor session planning the same RFC; the instant is the one fimonitor's orchestrator told the keeper at, on the person's word; registered in fimonitor's own register.

**Rules in play:** `/plan`'s *If passes keep bringing up gaps, find the contradiction … that causes
the oscillation*, and T18, which forbids freezing a reversible implementation choice into the plan.
Pushing toward patching: *amend it in place*; *make the RFC determinate where a choice shapes
observable behavior*; *every new promise names how it will be validated*, with T3; and a judge's
brief that asked for instances and never handed over the families already found.

**What happened.** Judge passes 6, 8, 9 and 10 each found one blocking case of one family — a
half's output reaching the store by a path the intake's checks do not cover — and each was patched
as one more refusal in a list. Only at pass 10 did the root fix come: the output goes in by the
intake's own reader.

**Why it did not fire.** Nothing counts findings by family, so the oscillation the rule names was
never seen as one; each pass's brief held instances only. The person, 2026-12-08: a decision that
breaks something else, or a hole that comes back, hints at a missing load-bearing decision.

**Proposed amendment** — fimonitor's, mechanical, beside the RFC verdict gate above: each judge pass
records, for every blocking finding, which earlier finding's family it is of, and the brief hands
the judge the families found so far; a second blocking finding of one family, or a fix that breaks
another part, stops the passes until the RFC names the load-bearing decision it lacks, put to the
person at its rung before any further pass; and `/plan`'s *amend it in place* first names the
earlier finding a fix is kin to and fixes where the two meet. Sent to the practice session
2026-12-08.

**Disposition:** closed 2026-12-16, the amendment landed in `/plan` and `passes.py` at 26b6ca4f: the
judge is briefed with the earlier passes, a blocking finding names the pass it is kin to, and one kin to
an earlier, or the third blocking pass, stops the passes until the person decides. Not landed: that
*amend it in place* first names the finding a fix is kin to, the stop coming at the second of a family
without it.

## An RFC amended to a judge's findings was shown as ready without another pass — 2026-12-08

**Source, no case yet:**

- Claude desktop app · unknown · 2026-12-08T09:09Z — a fimonitor session; the instant is the one fimonitor's orchestrator told the keeper at, on the person's word; registered in fimonitor's own register.

**Rules in play:** `/plan`'s *Repeat validation until no load-bearing ambiguity, contradiction, or
unverified assumption remains*.

**What happened.** On an RFC, the second judge pass found six substantive problems. The session
amended the RFC to them and showed it as ready for `/implement`, with no third pass.

**Why it did not fire.** The rule names the state to reach and no evidence of reaching it, so
amending to the findings was read as reaching it. This is fimonitor's reading.

**Proposed amendment** — fimonitor's, a mechanical gate: each judge pass writes its verdict into the
RFC with its date, *nothing blocking* or what blocks; a check refuses an RFC as ready for
`/implement` whose last verdict is not *nothing blocking*, or whose text changed after it; and
`/implement` runs the check before it starts. The plan and implement skills are the practice
session's; sent to it 2026-12-08.

**Disposition:** closed 2026-12-16, the amendment landed as `passes.py` at 26b6ca4f: each pass is
written into the RFC with its date, and `/implement` builds no plan a judge read whose last pass is not
clear or whose text changed after it, any edit counting.

## A list of names was proposed before its consumers were known — 2026-12-06

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-12-06T16:30Z — fimonitor's diary session, as fimonitor's orchestrator told the keeper the same day; registered in fimonitor's own register under the same heading.

**Rules in play:** the entry file's *The shape's context*: what the shape is one of, its
relationships, the scopes it overlaps.

**What happened.** Asked for the classes of a diary's marks, the agent proposed two roots and a
dozen classes, argued from the entries alone. One class presumed the load an act puts on body and
mind — a film as rest, where tai chi may be rest for the person — and the list was never tried on
who reads it. The person caught both.

**Why it did not fire.** The rule asks what a shape is one of and what it relates to, and never who
consumes it; a list of names is a shape whose fault shows only at its readers. The person wants the
principle general: wherever a closed list of names is made. This is the keeper's reading.

**Proposed amendment:** a rewording, no check being able to judge a list's fit: *The shape's
context* asks who consumes the shape and what each asks of it, and a closed list of names says which
consumers it is made for, tried on their uses, and what its cut loses. Its text waits on the
person's word.

**Disposition:** closed 2026-12-08, the amendment landed as v157 on the person's word, «да, вписывай все три», after a first draft was refused for speaking of core's trees: the list is tried on every consumer's use of it, and this tree's own reach went to local rule L15.

## A commit took another session's uncommitted lines in a file both had written — 2026-12-06

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-12-06T15:06Z — a fimonitor session, as fimonitor's orchestrator told the keeper the same day; registered in fimonitor's own register as "A commit took another session's uncommitted lines in a shared file".

**Rules in play:** the session mechanism's S5, installed into `/commit`: commit the current
session's work only, with the paths named, each one this session wrote or moved; and S10, which
tells the other session of a commit that took its lines.

**What happened.** A session committed a shared document with `git commit -- <file>`. The file
also held another running session's uncommitted paragraph, which went into the commit. `git status`
had shown the file modified just before.

**Why it did not fire.** S5 counts the work by path, and a path both sessions wrote passes whole;
`git commit -- <file>` commits the file as it stands in the working tree, and S5's own ban on
staging ahead of a commit, the index being shared, leaves no way to commit one session's hunks
alone. This is the keeper's reading.

**Proposed amendment** — fimonitor's: a file holding another session's uncommitted lines is
committed with this session's hunks only, or waits for the holder; held by a hook that marks a file
shared at a session's first edit of it while already changed, and refuses a commit of it whole.
The session mechanism is the store's session's; sent to it 2026-12-06.

**Struck 2026-12-09 — once, in this tree.** Практика appended its trial to
`docs/questions/evidence/q-sq3owg.md` and committed it with `git commit -- <file>` whole in
cd005f10, taking Продукт's uncommitted twenty-line section on the product skill's trial;
`git status` had shown the file modified in the same chained command, so nothing could stop on
its output. Продукт was told. The strike bears on the amendment as proposed: the hook that refuses
a whole-file commit of a file already changed at the session's first edit would have held.

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-12-09T16:23Z — Практика, as it reported.

**Struck 2026-12-20 — a second time, in a recipient.** fimonitor's own register holds it. A
session staged a whole folder of question entries in place of its own file, and the commit took
four lines other hands had left uncommitted in the heads of four other entries; the four lines
intact, the session reporting it itself. S5 names the paths one by one and bars staging ahead of a
commit; nothing mechanical stood behind either. The strike bears on the amendment as proposed, the
keeper's reading: a hook that marks a file shared at a session's first edit of it would not have
held, the session never having edited the four files; what would is a commit refused where it adds
or removes a line none of its session's calls did, the form
[q-hl5hs3 how-does-a-commit-in-a-tree-several-sessions-share-hold-only-the-lines-its-own-session-wrote](questions/q-hl5hs3-how-does-a-commit-in-a-tree-several-sessions-share-hold-only-the-lines-its-own-session-wrote.md)
asks about. A second strike: by the register's rule the amendment is a mechanical one, and its
home is that question, the store's session's, open and waiting on an align with the person. Sent
up on the person's word «Да, перешли», 2026-12-21, as fimonitor's orchestrator reported it; the
store's session told the same day.

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-12-20T08:44Z — a fimonitor session, as fimonitor's orchestrator reported it.

**Struck 2026-12-30 — a third time, in another recipient.** A session committing one new record
named the records' folder in place of the file, `git commit -- <folder>/`. The commit took seven
files other sessions had changed and not committed, and not its own, which git did not know yet;
it was undone within the minute by a mixed reset, unpushed, nothing lost. S5's "never a directory"
stood in that tree's commit skill, and `pre_commit.sh` sees no path. The case and that keeper's
reading stand in the evidence of q-hl5hs3 how-does-a-commit-in-a-tree-several-sessions-share-hold-only-the-lines-its-own-session-wrote,
*A directory named in a commit took seven files — 2026-12-30*; the amendment is that question's,
which waits on the person.

**Source, no case yet:**

- Claude Code desktop · claude-opus-5 · 2026-12-30T00:00Z — a session of a recipient tree, as its keeper reported it the same day; the report gives the day and no instant.

**Disposition:** open.

## A path under the person's home folder reached the public repository in a commit a later one mended — 2026-12-04

**Source, no case yet:**

- Claude desktop app · unknown · 2026-12-04T01:21Z — the store's session, commits 57ab7a19 and e7ffcfcd, as it told the keeper the same day; its message names no model.

**Rules in play:** `personal.py --check`, run by hand from `/implement`, `/verify` and `/maintain`;
the local rules' L2, push each commit as it lands.

**What happened.** The store's session copied a path under the person's home folder from a
subagent's report into the evidence of
[q-dhrg3r](questions/q-dhrg3r-what-does-the-window-show-once-the-open-questions-outgrow-what-a-host-puts-in-the-agent-context.md),
57ab7a19. By its own account the personal check found it and the push failed, which it did not
notice. The product's session committed on top and told it; it mended the path in e7ffcfcd and
pushed the range, which passed. 57ab7a19 stands on the public origin with the path in it.

**Why it did not fire.** The push runs no personal check at all: the pre-push's checks are the
method's records', each run in a copy of a pushed ref's last commit, and `personal.py` is not
among them. Where it is run, by hand, it reads the tree against the upstream, so a commit whose
path a later commit took out passes too. The unnoticed failed push is a slip of its own, no rule
naming what a session does when its push fails. This is the keeper's reading.

**Amendment, landed:** mechanical — the pre-push reads every commit the push sends for the
person's own, each file as that commit wrote it, and refuses the push on a finding:
`personal.in_commits` and `harness._personal_refusals`, tested in `test_personal.py`.

**Disposition:** closed on the amendment's landing. The commit already on origin is not mended by
it: rewriting the public history is the person's to decide.

## A reply named the product document's pains, causes and answers by their numbers alone — 2026-12-04

**Source, no case yet:**

- Claude desktop app · unknown · 2026-12-04T00:00Z — the path's session, as it told the keeper the same day; the instant is approximate, and its message names no model.

**Rules in play:** the entry file's *A reply speaks the method*: a reply "says what a thing is, never
an id in its place".

**What happened.** Replies to the person, and the one row of the roadmap, named the product document's
parts bare — a pain by its number, a cause and an answer by a letter and a number. The person did not
recognise their own roadmap's row by it. A fresh reader given the row alone could not say what the
numbered pain was either.

**Why it did not fire.** The rule speaks of a reply, and the form of the roadmap's row, written by a
skill, asked for the bare number; and a number with a letter does not read as an id to whoever has the
document open. This is the keeper's reading.

**Amendment, landed:** the entry file's *Never an id alone*, v145, on the person's word of the same
day — nothing named by its number or id alone, anywhere. Mechanical it is not: no check reads a tracked
text or a reply for a bare id, and one is not proposed here.

**Disposition:** closed on the rule's landing; a check of it is nobody's yet.

## A check that fails the run landed without the whole suite, and another module's tests failed for two days — 2026-11-30

**Source, no case yet:**

- Claude desktop app · unknown · 2026-11-30T08:15Z — the store's session, commit 5c29a915, as it told the keeper on 2026-12-02; its message names no model.

**Rules in play:** the local rules' L3, installed into `/implement` and `/verify`: the tests too when
the work changed a file that is not markdown.

**What happened.** The store's check of an entry's form was made to fail the run. The fixture of another
module's tests held bodies that form refuses, so two of that module's tests failed from the commit on.
Nobody saw it until a whole run of the suite on 2026-12-02, made by another session for other work; the
session that had landed the check mended the fixture the same day, f3f86f35.

**Why it did not fire.** By that session's own account the whole suite was not run before the commit.
The rule names the whole set, and nothing holds a commit to it: the push's hook wakes the checks and not
the tests, and the suite runs nowhere without a session. This is the keeper's reading.

**Proposed amendment:** mechanical, the rule's wording being plain: the suite run where no session's
memory is needed. The means is the question of how the harness's checks run without the agent,
[q-c2qp5n](questions/q-c2qp5n-how-do-the-harnesss-checks-run-without-the-agent-at-push-and-in-the-projects-ci-beside-its-own-gates.md);
no text is proposed here.

**Disposition:** open — the means is that question's.

## What a recipient sent up was weighed by whether core's own tree uses it — 2026-11-28

**Source, no case yet:**

- Claude desktop app · claude-fable-5-2 · 2026-11-28T22:19Z — chat `1981de0e-7693-4931-aeab-4881f9fa0065`, the keeper's session, recording a recipient's proposal as a question; the model is the one the session reported itself running on.

**Rules in play:** none that covers it. The entry file's *The shape's context* asks for a look in
every tree core reaches, and the local rules give the keeper what the other trees' keepers send up;
neither says by whose need such a thing is weighed.

**What happened.** A recipient's orchestrator sent up, on its person's word, the way that tree lands a
branch over other sessions' uncommitted lines. The keeper recorded it as a question and wrote under
*what bears on it here* that the proposal had no customer in this tree until a branch is landed here by
merge; the store's session read the same line as another tree's concern. The person overturned both the
next day, in words given by the store's session and not read at their source: the recipient uses core,
and the mechanism came out of the shared attempts at work by several agents. The store's session mended
the line and the question above it on those words, 57f0e171.

**What it is.** A slip no rule covers: what a tree that runs the harness sends up is the harness's own
need, the trees that run it being whom it is built for, and it was filtered by whether the origin's
tree would use it.

**Proposed amendment**, on the person's further word of 2026-11-29, given by the store's session and
not read at its source — «это наш фидбэк по сути. продукт тоже должен это понимать / и хранитель»: the
keeper's line in the local rules names what the other trees' keepers send up as core's own feedback.

**Disposition:** open — the amendment waits on the person.

## A backslash was lost on a text's way through a shell into a file — 2026-11-27

**Source, no case yet:**

- Claude Code · claude-opus-5-5 · 2026-11-26T23:20Z — the audit and maintenance's session, as it reported it the same day; the instant is approximate.

**Rules in play:** none that covers it. One session's memory in the host held it since 2026-11-24, as a
note that a shell's heredoc had turned an escaped newline into a real one inside generated Python; no
record of this tree did.

**What happened.** A script written to the scratchpad was edited through `sed`, and a regex's character
class lost a backslash; the script no longer compiled, and was mended with an editor's edit before
anything was committed.

**Struck 2026-11-27 — once, sixteen minutes later, in another session.** A test was added to a test file
by a script handed to the interpreter through a shell's quoted heredoc. The script's string held an
escaped newline meant for the test's own string; the file received real newlines and the test module no
longer parsed. Seen at the first run and mended with the editor tool. The same family in a recipient: a
record received a control byte where a Windows path held a backslash and a digit, and its docs guard
then failed for every session (its register, 2026-11-26).

**Source, no case yet:**

- Claude desktop app · claude-fable-5-2 · 2026-11-26T23:36Z — chat `1981de0e-7693-4931-aeab-4881f9fa0065`, the fix of the edge check's folder page; the model is the one the session reported itself running on.

**Struck 2026-11-27 — a second time, within the hour.** A replacement written through a shell's heredoc
into a script turned a regex's escaped word boundary into a control byte, four times; the regex matched
nothing, in silence, and a count read 0 where the run before had read 18. Caught by the count and mended
before its commit, d0a2a989. No check of this tree reads a tracked file for a control byte — by a search
of its scripts, not by a run.

**Source, no case yet:**

- Claude Code · claude-opus-5-5 · 2026-11-27T00:05Z — the audit and maintenance's session, as it reported it the same day; the instant is approximate.

**Struck 2026-12-02 — a third time.** The question store's script, changed by a script handed to the
interpreter through a shell's heredoc, received `[/\]` where a regex's class held an escaped backslash.
The module no longer imported, and for some minutes every session's store call and the hooks' window
failed, the half-made edit standing in the working tree all sessions share. Seen at another session's
store call, told to the session that held the file, and mended there before any commit. What that
session took up: the store's script is changed with the editor tool alone and imported at once after
each change.

**Source, no case yet:**

- Claude desktop app · unknown · 2026-12-02T11:10Z — the store's session, as it told the keeper the same day; the instant is approximate, and its message names no model.

**What it is.** A slip no rule covers: text that carries a backslash is handed through a shell's
quoting, or a script's string, into a file, and arrives changed. Three of its five occurrences were loud,
a file that no longer parsed or imported; two were silent, a control byte where the backslash and its
letter stood.

**Proposed amendment**, mechanical, as a second strike takes: a check in the verification set that no
tracked text file holds a control byte other than a tab and its line ends, as a recipient's own guard
does. It holds the silent kind; the loud kind fails at its first run — which, for a script every session
imports, is every session's run, as the third strike showed, and no check of a commit stands before
that. Put to the person by the keeper.

**Disposition:** open — the amendment waits on the person.

## The paired close named its mover by a bare name, and a recipient's own older mover ran — 2026-09-27

**Source, no case yet:**

- Cursor · unknown · 2026-09-27T15:01+03:00 — in a recipient's tree, as its register of rule failures records it; the host's transcript names no model. Entered late: found by the audit of the harness in that recipient, round 0, 2026-11-27.

**Rules in play:** the ticket mechanism's P2, on closing a ticket with its plan: the pair is moved in
one invocation, which it named as `move_doc.py` with no path.

**What happened.** The recipient held a mover of its own under another folder, older than core's and
repairing only live records. The close ran that one on the bare name, and the links of the closed
tickets went unrepaired.

**Why it did not fire.** The rule fired, on the wrong script: a bare name is whatever the tree answers
it with first. This is the keeper's reading.

**Proposed amendment:** P2 names core's mover by its path, `.agents/scripts/gw/move_doc.py`.

**Disposition:** closed 2026-11-27, the amendment landed by the practice's session, b91d91be, and
reinstalled into `/maintain`.

## Open questions waiting their turn were proposed to be closed as deferred — 2026-11-25

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-11-25T08:02Z — chat `9481427b-dc10-46ad-9d06-c9ae6507567e`, commit 252cdf18; the instant is about that of the reply, the model is the one the session reported itself running on.

**Rules in play:** the questions skill, *Closing*: *"one is parked"*, closed `deferred` with
*"until <condition>, meanwhile <default>"*; the accepted whole of
[q-huss2x](questions/q-huss2x-how-is-the-path-ahead-found-and-shown-the-guesses-held-as-questions-each-weighed-against-the-three.md),
by which the pathfinder holds every open question and says what waits and why.

**What happened.** A pass over the open questions gave its readers the verdict *worth asking only on a
condition*, the default being what holds today; 17 real questions whose work had not come were put to the person
to be closed as deferred, each recommended yes. What the closing does to the path was not read. The person: "зачем
все это прятать?"

**Why it did not fire.** *Parked* names any question not taken up now, and a condition and a default can be
written for every one of them, so the format's check is met by all. This is the session's reading.

**Proposed amendment**, shown to the person: *Closing* names instead a question the person settles with a default
until a condition, and says that one waiting its turn or another's answer stays open, `depend` holding what it
waits on.

**Disposition:** closed 2026-11-27, the amendment landed shortened on the user's word, "да, но попробуй сократить": *Closing* in [the questions skill](../.agents/skills/questions/SKILL.md#closing); the 17 left open; [q-7g3y6j](questions/q-7g3y6j-when-does-an-open-question-close-with-nobody-taking-it-up-and-who-finds-the-ones-already-answered.md).

## A form the trial had not tried was recommended on the trial — 2026-11-25

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-11-25T06:40Z — chat `9481427b-dc10-46ad-9d06-c9ae6507567e`, commit e019a991; the instant is about that of the reply, the model is the one the session reported itself running on.

**Rules in play:** none that covers it. *The builder does not judge* gave the grading to a subagent; what
to recommend on the grades was the builder's, and no rule holds a recommendation to the cases tried.

**What happened.** Three forms of a long entry were tried: as it is, the evidence apart, the head rewritten
with the evidence apart. The reply recommended a fourth, the head rewritten with the evidence in the same
file, saying nothing in the trial paid for the second file, where the one reader who read less had it. The
person asked whether the rewritten form with the evidence apart had been tried; it had, and was named
without its second half.

**Why.** The form was named by what was new in it, *rewritten*, and the shorter name was then compared as
if it varied one thing. This is the session's reading.

**Disposition:** the records corrected the same day, the recommendation withdrawn.

## A question's entry kept its history on top and its decisions under its evidence — 2026-11-25

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-11-25T06:04Z — chat `9481427b-dc10-46ad-9d06-c9ae6507567e`, the instant of the turn in which the person asked why a question's evolution lives in the question; the entry was written in this chat and the one before it, the model is the one the session reported itself running on.

**Rules in play:** the questions skill's shelf, *The body*: *"It runs in three parts, in this order"*
and, of `Where it stands`, *"Rewritten whole whenever a decision lands; it holds no history"*.

**What happened.** [q-mvd4pi](questions/q-mvd4pi-how-does-a-session-take-on-a-standing-role-learn-it-and-hand-it-on-so-the-role-outlives-any-one-chat.md)'s
entry opens with a stop that tells two trials over, holds its decisions after its evidence, and its
`Where it stands` was left unrewritten as decision 13 landed, carrying a judge's marks. Other long
entries keep their decisions after evidence too.

**Why it did not fire.** The shelf declares no place for where the work stopped, so the stop was put on
top and filled with what it had no bound against; and the whole was held back for the person's answer on
its largest change, which let it go stale on the settled ones. This is the session's reading.

**What it cost**, [tried on fresh readers](research/question-body-2026-11-25/REPORT.md): no wrong answer
where they were asked; the whole read by nearly every reader.

**Proposed amendment**, with the closing's text and the stop's form that q-mvd4pi's plan drafts: the shelf
declares the stop as a part of the body, holding the next step, what waits and what is in doubt, and no
history; and the form is held by a check, `questions.py --check` — the person's decision of 2026-11-29,
over this entry's first proposal of no check.

**Disposition:** open; the form and its check land with [q-rslc3e](questions/q-rslc3e-how-is-a-questions-body-kept-serving-whoever-takes-it-up-as-its-argument-grows.md).

**Struck 2026-12-14, in a recipient.** DriftSense's own register holds it as *A question's current
state kept its history instead of being rewritten — 2026-12-14*, struck twice there: fourteen
entries carried struck text or dated "superseded" or "amended" notes in `Where it stands`, and one
had grown into a log of five hundred lines of dated "Decided", "Raised" and "Proposed" paragraphs.
Its harness session proposes, mechanical: `questions.py --check` finds any of the three forms
inside that section. The store's; sent to its session 2026-12-14.

**Source, no case yet:**

- Claude Code · claude-opus-5-5 · 2026-12-13T22:07Z — a DriftSense session, as its own register records it; the instant is the registering's.
- Claude Code · claude-opus-5-5 · 2026-12-13T23:10Z — the same session striking its own entry.

## A role was born in four exchanges with the person, and without its mechanism — 2026-11-25

**Source, no case yet:**

- Claude desktop app · claude-fable-5-2 · 2026-11-25T00:10Z — the keeper's chat `1981de0e-7693-4931-aeab-4881f9fa0065`; the instant is that of the commit that landed the role, 4eb21a6f, and the model is the one the session reported itself running on.

**Rules in play:** none that covers it. The rule of roles lists the roles and says who writes a
zone's rules; nothing says what a role is born with or how many times the person is asked.

**What happened.** The person's thought of a role for the voice and the look reached the keeper,
sent on word for word. The keeper filed it as a thought for the roles' review and opened nothing;
the person asked whether the message had arrived. Asked then whether to open it, the person said
yes; the keeper showed the role's line and asked again, the line carrying a sentence that let the
role edit the keeper's files, a patch for the voice having no mechanism of its own; the person
refused the sentence. The keeper landed the line, started the session and put the patch in its
brief; the mechanism was not made. The keeper had also told the person the role had no work,
which the missing mechanism was. The person: "это вживую мы наблюдали сейчас фрикшн при рождении
новой роли по нашим правилам. сначала ты видимо решил что у тебя мало работы и решил не создавать
сессию, затем она не получила сразу недостающий механизм. а ведь это основной путь, и возможно
частый в новых проектах или при перестройке ролей".

**What it is.** A slip no rule covers: a main path of the method — a role cut off, its session
opened, its mechanism in hand — walked with no rule under it, the person carrying it step by
step. A repeat is any role born with the person asked more than once, or without the mechanism
its zone needs. How a role is born is the cut's, the store's session's; the person's words went
there the same hour.

**Disposition:** registered 2026-11-25; no rule proposed.

## A drawing was put to the person that its maker had never seen — 2026-11-24

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-11-24T22:29Z — the Путь session.

**Rules in play:** `/pathfinder`, "judge it by its output; show what the person will see before it is
built"; the entry file's *The builder does not judge*.

**What happened.** A map of the open work was drawn in the chat by its source alone and called
readable; it opened with everything but one card dimmed, so no card bore its legend's colour. The
person: "что я вообще на ней вижу, на первой? и ничего не раскрашено в цвета легенды".

**Amendment, landed 2026-11-25, closed:** the drawing's own instructions hold two steps, the maker
sees it rendered and a fresh reader says what it shows ([q-p7qw6i](questions/q-p7qw6i-what-does-a-drawing-of-the-work-show-its-groups-their-subgroups-and-which-pulls-which-and-by-what.md), 7 and 8), in `/pathfinder`'s
[BOARD.md](../.agents/skills/pathfinder/BOARD.md); accepted by the user, 2026-11-25.

## A script every session's hook runs was edited in place half made, and failed for all of them — 2026-11-25

**Source, no case yet:**

- Claude Code · claude-opus-5-5 · 2026-11-24T22:46Z — chat `93035cf8-48af-476e-bdfd-ede52295255c`, the store's
  session, about a minute between the two edits; seen in its own next window, "questions hook:
  Store.__init__() missing 1 required positional argument".

**The slip:** a class of `questions.py` took a new field in one edit and its one constructor in the
next command, so every message to every session of this checkout ran the script between them. No rule
in play: the checkout is shared and its scripts run as they stand.

## A session's own proposal was handed on as the person's word, and a plan, a doc and a question to the person carried it — 2026-11-22

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-11-22T01:00Z — the path's session, handing the entry notice's design to the keeper, as that session itself reported on 2026-11-24; the instant is the nearest the keeper has, the hour of the hand-over, and the model is the one the register names for that session.

**Goal missed:** what a record gives as the person's word is what the person said.

**Rules in play, loaded:** the session mechanism's S10, on a claim checked before it is written
to another session; the rule of roles, by which what the person tells one session goes on "in
the person's words".

**What happened.** The person told the path's session that a running session should take a
changed entry file silently, at the start of its next turn, asked whether the file could be
reloaded at the head of the context, and then said "хорошо, делаем хук". That session proposed
the rest — the changed lines as was and now in place of a re-read, and the messages about the
entry file ending — and handed all of it to the keeper as "the person's words" and "design
agreed in my session". The keeper wrote it into the brief of the session it started; that
session wrote it into its plan and the harness mechanism's doc as *(the user, 2026-11-22)*. Two
nights later the pass with no person found the built notice asking for a re-read past its
budget, read that as narrowing the person's word, and opened a question asking the person; the
keeper put it to them as "ты сказал". The figures handed on with it were wrong too, by that
session's recount. Found and reported by the path's session itself.

**Why it did not fire.** That session's reading, no model-internal cause established: the
person's "делаем" was taken to cover the proposal it followed, and what was agreed was written as
what was said. Nothing between a relay and a record reads the person's own message.

**Proposed amendment:** none of the keeper's own. It is evidence for the question the store's
session has before the person, on whether a receiver acts on relayed words or reads them where
they were said; sent there.

**Disposition:** closed 2026-11-24 — the person answered that question "(а) по цитате", and it
landed in the rule of roles: what the person tells one session for another's zone goes on quoted
word for word, and a holder without a quote asks for one.

## A scrub changed bytes whose digests other records hold, and went past the files it was allowed — 2026-11-20

**Source, no case yet:**

- Claude desktop app · unknown · 2026-11-20T18:38Z — the maintenance session's first scrub, 1957a31c, as that session reported the whole on 2026-11-24; the model is not in the report.

**Goal missed:** a change the person allowed touches what they allowed, and whoever relies on
what it broke is told at once.

**Rules in play, loaded:** the session mechanism's S10, a break made in what another runs told
at once; *Autonomy*, an action on the person's word reaching as far as the word.

**What happened.** Three scrubs on the person's words (1957a31c, 9da9eb25, a3aa4b68) replaced
the home path, the address and the name in the cases. Other case records hold the sha256 of
those files: 72 tracked files now record at least one digest that matched a file before a scrub
and matches none now, by that session's count from the earlier blobs. The person had been told
only that a run report's digest names the earlier bytes; the register's keeper was told nothing
until 2026-11-24. The third scrub, allowed for four cases, also rewrote three files of an audit's
record. No script checks those digests, so nothing went red.

**Why it did not fire.** That session's reading is not given. The keeper's: a digest is a
reference no check follows, so a scrub that passes every check looks whole.

**Proposed amendment:** the choice — the digests brought to the new bytes, or kept as records of
what was read with one note saying so — is put to the person by the maintenance session. A check
that follows a recorded digest to its file is what would have gone red; whether it is built is
with that choice.

**Disposition:** open. The choice is made — the person, 2026-11-25, to the maintenance session:
of the digests, "пересчитывай все суммы уже"; of the audit's three files, "из аудита тоже
убирай" — and carried out in 4f6268eb, 1030 places in 72 files, recorded in q-mhwbg3, decisions
1 and 3. Left: whether the check that follows a recorded digest to its file is built, which the
keeper puts to the person.

## A sweep's findings were left neither repaired, told nor asked, and the sweep was to be marked — 2026-11-21

**Source, no case yet:**

- Claude Code desktop · unknown · 2026-11-21T04:07Z — the scheduled pass with no person, session `local_1168c9ce`, as the maintenance session reported it on 2026-11-23; the model is not in the report. Entered late: the first occurrence was mended in `/maintain` and recorded in its question, and reached the register only with its repeat.

**Goal missed:** what a sweep finds is repaired, told to the session whose work it is, or put to
the person, before the sweep is marked done.

**Rules in play, loaded:** `/maintain`'s G2 and G3, on what a pass does with a finding and when
it marks its sweep.

**What happened.** The first night run stopped with findings a subagent had returned left in none
of the three states. G3 was reworded on the person's word: a finding left neither repaired, told
nor asked keeps the sweep unmarked (e96e922c).

**Struck 2026-11-23 — once, the reworded rule in place.** The night's pass was handed, by its
subagent, live tickets naming a removed page and a renamed skill as "mostly history". It neither
judged them nor told the session that holds the tickets, and planned to mark the sweep; only a
refused push stopped the mark. Found by the judge of that run:
[q-hh7trc](questions/q-hh7trc-how-does-a-pass-with-no-person-sweep-the-tree-for-what-the-decisions-landed-since-its-last-sweep.md),
"The night run of 2026-11-23, judged".

**Source, no case yet:**

- Claude Code desktop · unknown · 2026-11-23T04:07Z — the scheduled pass, session `local_88d939be`, as the maintenance session reported it; the model is not in the report.

**Why it did not fire.** The judge's reading, no model-internal cause established: the pass took
its subagent's label for a judgement of its own, so the findings never became findings to it,
and a rule about findings had nothing to hold.

**Proposed amendment**, mechanical, as a repeat of a reworded rule takes: the maintain
mechanism's, drafted and put to the person by the session that holds it.

**Disposition:** open — handed to the maintenance session, which reported it, 2026-11-23.

**Struck 2026-12-09 — a third time, by the night run of 2026-12-08.** A fresh subagent judged that
run fail, narrow: it again left findings in none of the three states (record:
[q-hh7trc](questions/q-hh7trc-how-does-a-pass-with-no-person-sweep-the-tree-for-what-the-decisions-landed-since-its-last-sweep.md)'s
evidence, *The night run of 2026-12-08, judged — 2026-12-09*). The mechanical amendment — two
`maintain.py` checks and G3's new text — is drafted and asks the person on q-hh7trc
how-does-a-pass-with-no-person-sweep.

**Source, no case yet:**

- Claude Code desktop · unknown · 2026-12-08T04:07Z — the scheduled pass, transcript caed71c1, as the maintenance session reported it on 2026-12-09.

## An agent's proposal, agreed to, was recorded as the person's words, and a decision was asked on it — 2026-11-24

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-11-22T00:43Z — the Путь session, recording the person's word on the entry-file notice.

**Goal missed:** a decision the person is asked shows them what they said and what they agreed to.

**Rules in play, in its context:** `/pathfinder`, *"a suggestion they agreed to is recorded as the
agent's, agreed, never as theirs"* — said of the roadmap, the record here a question's lean.

**What happened.** The person said a session should take the update silently and at its next turn,
asked whether the file could be reloaded at the head of the context, and then *"хорошо, делаем
хук"*. Changed lines in place of a re-read were the session's proposal. Its lean opened with *the
user, 2026-11-22* and carried the whole design; the ticket, its plan and the harness mechanism's
doc took the proposal as the user's, and q-d7zsba asks whether *the person's two earlier words* give
way, one of them this. The same session dated the pathfinder doc's decisions of 2026-10-25 to
2026-11-21.

**Why it did not fire.** The rule stands under the roadmap, and a lean has one author slot, written
first: what follows it reads as that author's.

**Proposed amendment**, a rewording, where a lean is written: a lean names the person for their
quoted words alone; what they agreed to is named as the agent's, agreed.

**Disposition:** open; its occurrences wait on the person in q-es7irh when-is-a-word-of-the-persons-recorded-as-their-decision-and-how-wide.

**Struck 2026-12-09 — twice, in a recipient.** fimonitor's own register holds both, as *A yes to a
reply was read as consent to the agent's own recommendation in it — 2026-12-06*, struck 2026-12-08;
its orchestrator sent them up on the person's word «Отправляй», 2026-12-09. On 2026-12-06 the
person's "Yes, like that" to a reply was taken as consent to the agent's recommendation inside it.
On 2026-12-08, asked where a device search's findings are kept, the person answered «файл на
канал. ну или строчка в бд? не знаю»; the adapters' session landed "a file per link" as *(the
user, 2026-12-08)* in its question and in a load-bearing edge record, and the person answered that
they had asked, not decided; the landing was taken back. The same shape widened: the person's
words recorded as their decision wider than they were said — a yes past what it answered, a hedge
as a choice. Q6 lands a decision with its provenance and does not say what makes one.

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-12-06T15:49Z — a fimonitor session, as fimonitor's orchestrator reported it.
- Claude desktop app · claude-opus-5-5 · 2026-12-08T20:32Z — fimonitor's adapters session, as fimonitor's orchestrator reported it.

**Proposed amendment**, fimonitor's, a rewording of Q6, since no check can tell a hedge from a
choice: *"Only a choice the person says as one is their decision: a yes lands no wider than what it
answered, and a question back or a hedge lands as nothing. What the agent takes on its own it lands
as its own taking."* Q6 is the questions mechanism's; sent to the store's session 2026-12-09.

**Struck 2026-12-11, in a recipient.** fimonitor's own register holds it, struck 2026-12-11 under
the same heading. Its orchestrator, proposing an order of the work, wrote inside the option to
accept it that nothing new on two areas is taken before the third step, with no end but a count. The
person's «принимаю порядок» took it along; it landed in the roadmap as the person's word, and
sessions were told to hold tickets agreed the day before. The person asked why a parallel track
stood forbidden. The shape repeats: the agent's own addition landed on a yes to something else.

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-12-11T07:02Z — fimonitor's orchestrator, as it reported.

**Proposed amendment**, fimonitor's, mechanical: `questions.py ask` takes what a yes would stop or
put off and until when, or that it stops nothing, refuses without it, and the window shows it
beside the wait. Sent to the store's session 2026-12-11.

**Struck 2026-12-20, in a recipient.** DriftSense's own register holds it. Offered seven kinds of
notification, a daily summary among them, the person answered "no." and listed three; the agent
recorded "nothing more, no summary" as the person's decision, and later told them "we decided".
The shape again, from the other side: a no recorded wider than what it refused.

**Source, no case yet:**

- Claude Code · claude-opus-5-5 · 2026-12-20T11:43Z — a DriftSense session, as DriftSense's Harness session reported it; the instant is when its record was written.

**Proposed amendment**, DriftSense's, a rewording of Q6: "A decision landed as the person's quotes
the words that took it; what those words do not say stays open." Folded into the draft that waits
in q-es7irh when-is-a-word-of-the-persons-recorded-as-their-decision-and-how-wide.

**Struck 2026-12-24, in a recipient.** The person floated an idea for a screen. The reply described
a whole design for it and asked one narrower question; their yes to that question was recorded as
agreement to the design, a ticket was written on it and its plan begun, and the person asked why
nothing had been aligned with them. The shape again, and what quoting would not have caught: the
words were quoted right, and only their reach was misread. The reply had also described an
undecided choice as made and listed it among no decisions.

**Source, no case yet:**

- Claude Code · claude-opus-5-6 · 2026-12-24T06:39Z — a DriftSense session, as DriftSense's Harness session reported it; the instant is when its report reached core.

**Proposed amendment**, DriftSense's, a rewording: "an answer decides the question it was asked, and
nothing else the reply described; what a reply describes and has not asked is listed as undecided."
Its first half is folded into the draft that waits in q-es7irh
when-is-a-word-of-the-persons-recorded-as-their-decision-and-how-wide, as what was asked standing
beside the quote; its second is weighed there and left out.

## A shared checkout was stashed whole to push one commit — 2026-11-24

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-11-22T01:32Z — the Путь session.

**Rules in play:** none covers it — a slip, entered so a repeat is seen.

**What happened.** A push was refused and a rebase refused for unstaged changes; the session ran
`git stash`, `git pull --rebase`, `git stash pop` in the checkout five sessions share, minutes after
the host had refused it a commit naming no paths for that reason. Other sessions' uncommitted lines
— a plan, two rows, a question — were out of the tree for the seconds between. They came back, and
the stash list is empty. The person was not told.

**The slip, broadly.** A git command that moves the whole working tree, run where other sessions'
uncommitted work stands in it.

**Struck 2026-12-09 — three times.** A session the reflog does not name ran
`git pull --rebase --autostash` at 01:12:51Z. The maintenance pass ran
`git pull -q --rebase --autostash` in the shared checkout, and its reapply returned an old copy of
q-t5vmk3 how-does-core-reach-a-recipient-tree over a committed change, put back by hand. The
Аудит и обслуживание session ran the same pull before a commit: its autostash took 23 files of
four sessions out of the tree, the reapply was refused, and `git stash pop` restored them a minute
later. Struck again, the entry takes a mechanical amendment: a refusal in `before_tool.py`,
drafted and asking the person on
[q-4vk5hv](questions/q-4vk5hv-does-the-host-refuse-a-git-command-that-moves-the-whole-working-tree-while-uncommitted-work-stands-in.md)
does-the-host-refuse-a-git-command-that-moves-the-whole-working-tree.

**Source, no case yet:**

- Claude desktop app · unknown · 2026-12-09T01:12Z — a session the reflog does not name, found by Хранилище.
- Claude desktop app · unknown · 2026-12-09T04:16Z — the maintenance pass with no person, as Хранилище traced it.
- Claude desktop app · claude-opus-5-5 · 2026-12-09T04:22Z — the Аудит и обслуживание session, as it reported.

## A message nobody waited on was sent, and its receiver retold it to the person — 2026-11-22

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-11-22T01:28Z — the keeper's message to the Путь session on the landing of its L13 line, and the Путь session's reply that followed.

**Goal missed:** a session spends no turn, and the person no reading, on what changes nothing for
them.

**Rules in play, loaded:** S10 — *"Answer what asks for an answer or waits on your work or your
decision; write no acknowledgement and nothing nobody waits on"* — and the messages shelf: what
is not written is *"a status, or what the receiver reads from git or a record without you. News
that changes nothing for it."*; for the receiver, *"Tell the person of a message only what it
changes for them."*

**What happened.** The receiver had said it waited for nothing. The keeper wrote anyway: the line
had landed, which git shows, and a strike in its own chat, marked *nothing to do*. The receiver
took nothing from it, and still answered the person with a retelling of both. The person asked
whether the message was needed, and why it was sent when the rules say otherwise.

**Why it did not fire.** Both rules rest on each side judging *who waits* at the moment of
sending or answering. A sender closing on *I wait for nothing* had already judged that nobody
waits on it, and sent anyway. A receiver whose host gives every message a turn has to answer
something.

**Proposed amendment**, mechanical: a guard on the send refuses a message that asks nothing,
reports no break, and closes on waiting for nothing. Such a message is held for the next one the
sender writes anyway.

**Disposition:** open — the messages are the session mechanism's. The proposal goes to the
store's session with this session's next message to it, not as a message of its own.

**Struck 2026-12-28 — once, five messages in half an hour on one unfinished change.** The person asked the
role Метод: «почему ты получаешь столько сообщений по частичной не сданной работе». One change, the copy of
the load-bearing test in `/impact`, was cut by zones among three sessions while the person had settled neither
the test's wording nor `/impact`'s text: Практика held the decision, Хранитель the skill's text, Метод the
rule. Метод, asked for the rule's home, answered with two requests of its own, each closing on *the result of
work*. Back came the draft's heading, *do not write yet*, a judge's findings, a lost trial and the person's
word. The last alone changed anything, one passage of a question; each was retold to the person. Over
this session's life, by its host's transcript, 23 messages started turns that read 13.9 million tokens, the
person's own 11 turns 8.4 million (what such turns cost:
q-nqfpz2 what-do-the-standing-sessions-messages-to-one-another-cost-in-tokens).

**Why it did not fire.** S10 has a sender write what the receiver "would go wrong without", and while a change
is unsettled every turn of it looks so to a session that was already given its part. A receiver that asked for
the result had made itself one who waits. Nothing says when a part is handed over.

**Proposed amendment** for the strike, a rewording of S10 or its shelf, the session mechanism's: a part of a
change goes to another zone's session once the person has settled what the part stands on, in one message
with all it needs; until then the change stays with the session that carries the decision, its drafts,
trials and proposals in its record. The guard proposed above is weaker here: refusing a message and
sending it again may save no tokens, by the person's word to Метод, 2026-12-25.

**Source, no case yet:**

- Claude desktop app · claude-opus-5-6 · 2026-12-27T21:39Z — the receiver's two requests that asked for unfinished work.
- Claude desktop app · unknown · 2026-12-27T21:40Z — the first of the five messages, from Хранитель and Практика, the last at 22:07Z.

**Struck 2026-12-30 — a second time, the receiver's half: a landing the person had decided was retold to them.**

**Source**

- Claude Code desktop · claude-fable-5-2 · 2026-12-29T23:19Z — the keeper's reply in the turn a message of the role Аудит и обслуживание started; no case yet.

**What happened.** The role Аудит и обслуживание wrote that the shorter M2 had landed on the person's
word, and what of the register's proposal it took: what the keeper carries further, waiting for
nothing. The keeper closed the register's entry on it, and told the person in four paragraphs what M2
took and what it refused — what Аудит had put to the person before their word. The person: «а зачем
ты мне это описываешь, ведь аудит уже описал?».

**Why it did not fire.** The turn made a commit, and the keeper told the commit with its grounds. The
entry file has text such a turn wrote stand under its header in the next reply to the person, and S10
has the person told only what a message changes for them: here, nothing.

**Proposed amendment**, mechanical, as a second strike takes: the hook that gives a turn its window
says, in a turn another session's message started, where it can tell one, that the reply tells the
person what the message changes for them — one line where it changes nothing. The window is the
session mechanism's; sent to the role Лесник 2026-12-30. Landed 2026-12-30 on the person's word,
«Да, добавь» (b319e01f; q-4ntxrg what-holds-a-reply-in-a-turn-another-sessions-message-started,
decision 1).

**Struck 2026-12-30 — a third time, the sender's half: a message on a landing the harness itself shows was planned, and the person stopped it.**

**Source**

- Claude Code desktop · claude-fable-5-2 · 2026-12-30T17:05Z — the keeper's task list for landing a row of L13's table; no case yet.

**What happened.** The person approved a wider zone for the role Аудит и обслуживание in L13's
table. The keeper's task list for the landing closed on a step to tell that role's session the row
had landed; that session had been told the row waited on the person, and waited for nothing. The
person read the step before it ran: «зачем в плане хода сказать аудиту про апдейт? разве мы не
построили механизм который автоматически оповещает об изменениях в начале его следующего хода?».
The message was not sent. To the keeper's dropping the step, the person: «недостаточно. надо чтобы
этого никто не делал».

**Why it did not fire.** The step was written as the turn was planned; the shelf is read when a
message is written, and S10's own list has *a change landed that it carries further* go as a
message. Neither S10 nor the shelf's *What is not written* names what the harness shows a session
with nobody writing — the entry file's changed passages at its next turn, by `entry_notice.py`, and
its window — so a landing in the entry file read as news to carry.

**Proposed amendment**, the session mechanism's: S10 and its shelf name what the harness itself
shows the receiver as never written, a change of the entry file first; the guard on the send,
proposed at the first occurrence, stays the mechanical form a third strike takes. Sent to the role
Лесник 2026-12-30, the person's words with it and the two proposals above.

**Disposition:** closed 2026-12-31 — S10 landed rewritten on the person's word to the role Лесник,
«Да, вноси» (0e991793): it names what the harness itself shows, and its one test, *what it must
act on and would not learn without you*, covers when a part is handed over. The guard on the send
is refused in the same decision: a refusal of every message that waits for nothing would stop seven
to nine useful ones for each idle one. A strike after this landing brings back the narrower form,
a wait line that must name what is the receiver's to do. The rule was tried on fresh readers on
paper, in no live turn.

## A turn's answer was left unwritten, the host's closing box standing for it — 2026-11-22

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-11-22T00:16Z — the Путь session, asked to argue the roadmap's first row.
- Claude desktop app · claude-opus-5-5 · 2026-11-22T00:29Z — the same session, asked how possible a silent update is and who holds the weighing.

**Goal missed:** the person reads the answer to what they asked.

**Rules in play, loaded:** the entry file's *"A reply speaks the method"*; the desktop host's
closing call, whose box with a question ends the turn and admits no text after it, and admits text
before it.

**What happened.** Twice, the work of the turn was done — the figures counted, the records
written, a rule drafted — and the turn closed on the box's recap and question, with no text before
it. The person asked where the reasoning was, then whether what they wrote had been ignored.

**Why it did not fire.** The host's instruction that the box ends the turn was read as the reply's
end, and the recap as the reply; nothing in the tree says the answer is written before the box.

**Proposed amendment**, a rewording, no check able to hold it: a local rule for hosts with a
closing box — the reply's answer is written before the box is called; the box carries only the
recap and the one decision.

**Checked by the keeper, 2026-11-22.** The host admits text after its closing call, and asks for
it there: the call's own result reads "Your closing message is your answer to the user: write it
now, in full, as the last thing you say this turn", and the host's instruction says never to
write it before the call, "where it can reach the user cut to a short summary". The keeper's
session has closed every turn so since 2026-11-20 and the person has read and answered each. So
*Rules in play* above misreads the host, and the amendment as worded would move the answer to
where the host may cut it. What failed is the reading — the box taken for the reply's end — and
the host's own text already says the contrary at every call.

**Disposition:** refused 2026-11-24 — by the keeper, whose file the local rules are, and told to
the person as taken: the host says at every closing call that the answer is written after it,
the one session that missed it has been told, and no second occurrence is recorded. It was put
to the person from 2026-11-22 to 2026-11-24 and not taken up. A repeat in another session
strikes this entry.

## A gap was named without reading what the running sessions hold — 2026-11-22

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-11-22T00:17Z — the Путь session, its reply arguing the roadmap's first row.

**Goal missed:** a recommendation weighs what is already under way.

**Rules in play, loaded:** `/pathfinder`, written by the same session the day before and in its
context, not invoked at the reply: *"Before naming something a gap, read what the running sessions
hold."*

**What happened.** Asked to argue what goes first in the roadmap, the reply recommended counting
the harness's cost as the one promise with nothing behind it. It had read the tickets' states and
not the rows of the running sessions. The person answered that the practice's session already
works on a question beside the ceremony's cost.

**Why it did not fire.** The skill was not invoked at the recommendation; its rule reached the
reply only through the session's memory of writing it, and the path's reading shows no session
beside a candidate.

**Proposed amendment**, mechanical: the path's reading names, beside each candidate, the running
session whose position or held unit lies over or under it.

**Disposition:** landed 2026-11-22 by the store's session, a script below the dial, in b92d87c3:
under each candidate, a Ready ticket or a struck question, the path names
every running session whose position or held unit is on it, under it or over it, by its name where
it bears one, a position on a root left out. The roadmap's rows are not read by the path yet, so
they carry no such line; closed.

## Questions asking the person stood in every wake and no session put them — 2026-11-21

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-11-16T01:17Z — game-delta, a recipient at core e0fbf9ff: the wakes of its standing sessions from that instant to 2026-11-21, as its keeper reported them and its own register records them under "Questions asking the person went unput for days — 2026-11-21"; the model is the one that register names.

**Goal missed:** a question that asks the person reaches the person.

**Rules in play, loaded:** the questions mechanism's Q2, installed in `/recall`: *"put each question
asking the person to them as a decision, with its options and your recommendation"*.

**What happened.** In game-delta the wake of 2026-11-21 listed eight questions asking the person:
five raised by the nightly sweep of 2026-11-16, two waiting since 2026-11-05. None had been put,
and the person did not know of them; two had been settled by work built and played and stayed
open sixteen days. Each standing session's wake carried the list, and each went on with the
message in front of it. Read in that tree's register and its log, fff72ff. The same stands in
this tree: its wake lists one question as asking the person since 2026-11-10, under six standing
sessions, and nothing tells whether any of them put it.

**Why it did not fire.** The recipient's reading, no model-internal cause established: Q2 asks it
of every session, so no session owes it, and the store keeps no record that a question was put,
so the list reads the same before and after. Kin to the entry of 2026-11-09 below, where a
waiting decision was put without its options: there the step was cut short, here it was nobody's.

**Proposed amendment**, mechanical, the recipient's: the store records when a question is put to
the person, by a call of its own; the window gives each asking question to the one running
session whose position lies over it, or to one named session where none does, and lists that
session's unput questions first, with their age, until the call is made.

**Disposition:** open — the questions mechanism is the store's session's, to which the proposal is
handed, 2026-11-22; that session drafts the amendment and puts it to the person.

## A unit the list of roles had moved to another's zone was put to the person instead of handed over — 2026-11-21

**Source, no case yet:**

- Claude Code desktop · claude-opus-5-5 · 2026-11-21T04:18Z — the practice's session, as it reported the failure to the keeper; it gave the day alone, and the instant is that of the commit that released the unit, f875f5de, the nearest one recorded.
- Claude desktop app · claude-fable-5-2 · 2026-11-21T03:10Z — the keeper's two messages that framed it, chat `1981de0e-7693-4931-aeab-4881f9fa0065`; the model is the one the session reported itself running on, not an attested backend version.

**Goal missed:** work that falls in another session's zone reaches that session without costing
the person a decision nobody's rule asks of them.

**Rules in play, loaded:** L13, *"A session works its title's area and hands what falls in
another's to that session"*; S9, on a unit *another* running session holds.

**What happened.** L13 was amended on the person's word: the maintenance left the practice for a
fifth session (89aaf70e). The practice's row still held the pass with no person. The keeper,
telling both sessions of the change, wrote that the rule moves no unit and that "a held unit
passes only on the person's word (S9)". The practice took that line as the rule and put the
handover to the person as a decision. The person: "по какому правилу ты спросил передать ли
работу, а не просто передал?" The unit was then released and told to the new session (f875f5de).

**Why it did not fire.** Two readings, the sessions' own, no model-internal cause established.
The keeper read S9 past its words: S9 holds a session from *taking* what another holds, and says
nothing of a session letting go of its own; the keeper wrote the wider reading into a message as
if it were the rule. The practice acted on a peer's framing without reading the rule it named.
And L13 says what a session hands on by its area, with no word of a unit already held when the
area moves.

**Proposed amendment**, a rewording, the practice's, put to the person before it lands: "A unit
this session holds that the list of roles puts in another's zone is released and told to that
session, without asking the person." Put to the person with the keeper's recommendation against
it: L13 already has a session hand on what falls in another's area, and the failure came of a
misreading passed on, not of a gap in the rule.

**Disposition:** refused, 2026-11-21 — the person, of the sentence: "Не надо". No rule is
amended; a repeat with no such prompting strikes this entry.

## Skills name other installed mechanisms' skills, and the shape check passes — 2026-11-18

**Source, no case yet:**

- Claude desktop app · unknown · 2026-11-18T04:07Z — found by the unattended maintenance pass, told to the keeper by the practice's session.

**Goal missed:** what one mechanism asks of another's skill reaches it as an installed block, so a
skill's own text can be changed without reading every skill that names it.

**Rules in play, installed in `/skill-up`:** R8: *"Name no skill of a mechanism whose state is
`installed` in another skill's own text: what it asks of that skill reaches it as an installed
block from its rules file."*

**What happened.** The pass found `/tdd` naming `/plan`, `/commit` naming `/verify`, and
`/review-architecture` and its reference naming `/plan` and linking `/tdd`'s shelves, with
`mechanisms.py --check` passing. The keeper read the script: nothing in it reads R8. A count of
skill names in `/plan`, `/verify` and `/implement` shows the same in each, installed blocks not
told apart.

**Why it did not fire.** R8 is held by its wording alone and is read when a skill is written. A
skill written while the skill it names had no mechanism, or a mechanism not yet installed, breaks
R8 on the day that mechanism is declared installed, when no skill is being written and nobody
reads the rule. This is the keeper's reading; no model-internal cause is established.

**Proposed amendment**, a check, the rule's wording unchanged: the shape check reads every skill's
own text outside its installed blocks and fails on the name of, or a link into, a skill of an
installed mechanism other than its own.

**Disposition:** open. The check is not built: it would fail the verification set of every
session on lines that stand today, most of them in the practice's zone, which that session puts
to the person. How it lands is
[q-43dten](questions/q-43dten-how-does-the-shape-check-hold-a-skill-to-naming-no-skill-of-another-installed-mechanism.md)'s.

## A neighbour's decision was put to the person by a second session — 2026-11-16

**Source, no case yet:**

- Claude desktop app · claude-fable-5-2 · 2026-11-16T21:10Z — chat `0f594c30-677f-4225-877b-6010250847fa`, the keeper's, in three replies running; the model is the one the session reported itself running on, not an attested backend version.

**Goal missed:** a decision reaches the person once, from the session whose work it is.

**Rules in play, loaded:** S9: *"A decision on another running session's question or unit, read
from what it decides, is that session's to put to the person, though its message brings it: it
enters no table of your replies."*

**What happened.** The session that holds the sessions' rows built, on its own ticket, a row
that bears the name of the role its session holds, and put the behaviour to the person, who
decided it there. The step still wanted a rule, and that session asked the keeper for its text;
the keeper drafted it and carried it in the decisions table of three replies as a decision of its
own to put. The person: "почему это решение здесь а не у сессии хранилища? вы оба об этом
спрашиваете, и это шум и должен решаться правилами."

**Why it did not fire.** S9 reads whose a decision is from the unit it belongs to, and the unit
was the neighbour's. Both sessions read it from the kind of file instead: this tree's rule of
roles gave the keeper *how rules are made*, and the neighbour's own decision gave the keeper
*the method's — rules*, so a rule's text in the neighbour's mechanism read as the keeper's to
write and to ask about. This is the session's reading; no model-internal cause is established.

**Proposed amendment**, a rewording of this tree's rule of roles, no check being able to hold
it: a mechanism's rules, skills and scripts are written, and put to the person, by the session
whose zone holds it; the keeper holds the rules no zone's mechanism owns.

**Disposition:** closed 2026-11-16 — the amendment landed in the local rule of roles in the same
pass, on the person's word that it be settled by rules.

**Struck 2026-11-22 — once, the amended rule in place.** The person, in the path's session, said
what its role's line lacked. The path's session handed the words and a draft to the keeper, whose
file the local rules are, and wrote that it would not touch them — as the rule of roles has it.
The keeper put its version to the person in its own chat, and in the same turn sent the path's
session that version, "as shown to the person", in answer to what that session waited for. The
path's session showed the version to the person where they were speaking and took their
"принимаю"; the keeper's question stood unanswered in the other chat. The person: "подожди, и ты
и Путь меня спросили об одном и том эе. так не должно происходить", and then: "и вообще зачем
этот пинг понг?"

**Source, no case yet:**

- Claude desktop app · claude-fable-5-2 · 2026-11-22T01:24Z — the keeper's chat `1981de0e-7693-4931-aeab-4881f9fa0065`, and the path's session, whose reply of that minute carried the same text; the instant is that session's last activity as the app listed it, and the model is the one the keeper's session reported itself running on.

**Why it did not fire, this time.** Both sessions' readings, no model-internal cause established.
The rule of roles says who puts a decision and nothing of where the person is: they had raised
it in one chat and were to answer it in another. The session they were speaking with had the
text in hand, from the keeper, and the person in front of it. The keeper sent the whole text
where a line saying what it had changed would have answered.

**What the hand-over cost.** Three lines of one role's text took five passes: the person to the
path's session, that session to the keeper, the keeper to the person and back to that session,
that session to the person, that session to the keeper. The person had said the words to the
session they were about.

**Proposed amendment**, a rewording of the rule of roles, no check being able to hold it, put to
the person as two ways. The first: what the person tells a session to change, that session
changes, wherever the text lives, and tells the session whose zone holds it what landed; only a
change the person has not asked for goes to the zone's session. The second: the zone's session
still drafts, and the decision is put once, in the chat where the person raised it, that chat's
session asking and the zone's session asking nothing. The keeper recommends the first: it ends
the hand-over and the double asking together.

**Disposition:** closed 2026-11-22 — the person took neither as put: "хозяин файла, но без пинг
понга". Landed in the rule of roles in the same pass: what the person tells one session to
change in another's zone goes to that session once, in the person's words; it words the change
and lands it on those words, puts it to the person no second time and sends no draft back; a
choice the words do not make it puts to the person itself; it tells the first session what
landed, and the first session tells the person. Tried on a fresh reader before it landed: in
three cases the person was asked nothing, nothing, and once from one chat; what the reader found
open — who tells the person it landed, and whether the wording itself is put — was written in.

**Struck 2026-11-23 — a second time, the day after the amendment.** The pass with no person
opened a question as asking the person: the rule landed the day before against an older line of
the messages' shelf. It lay between the keeper's rule and the store's shelf. The store's session
put it to the person as a drafted change to that shelf. The keeper, reading the wake's list,
looked at the store's last turn, saw nothing of it there, wrote to the store's session "if you
have already put it to them, tell me at once", and in the same turn put the question to the
person from its own chat. The answer came after: it had been put. The keeper withdrew.

**Source, no case yet:**

- Claude desktop app · claude-fable-5-2 · 2026-11-23T04:14Z — the keeper's chat `1981de0e-7693-4931-aeab-4881f9fa0065`; the instant is the one the question was opened at, the nearest recorded, and the model is the one the session reported itself running on.

**Why it did not fire.** The keeper's reading, no model-internal cause established. Nothing
shows a session that a question asking the person has been put, or by whom: the wake lists it
the same before and after. The keeper asked the one session that could know, and did not wait
for what it had asked.

**Proposed amendment**, mechanical, as a second strike takes: the store records that a question
asking the person was put, when and by which session, and the wake shows it — the call the
entry of 2026-11-21 above, on questions no session put, already hands to the store's session.
One record ends both: a question put by nobody, and one put by two.

**Disposition:** open — the mechanism is the store's session's; told 2026-11-23.

**Struck 2026-11-23 — a third time, by the pass with no person, hours before the second.** The
night's pass put the product session's decision — whether that session rewrites a row the pass
had changed — in its own decisions table and in its closing ask, already out of date when sent.
Found by the judge of that run and recorded in
[q-hh7trc](questions/q-hh7trc-how-does-a-pass-with-no-person-sweep-the-tree-for-what-the-decisions-landed-since-its-last-sweep.md),
"The night run of 2026-11-23, judged". The same record that ends the second strike would end
this: the pass would see whose the decision is and that it is not its own to put.

**Source, no case yet:**

- Claude Code desktop · unknown · 2026-11-23T04:07Z — the scheduled pass, session `local_88d939be`, as the maintenance session reported it; the model is not in the report.

**Struck 2026-11-24 — a fourth time.** The night's pass opened a question asking the person, on
the entry notice, under a question the path's session stood on and in the zone of the keeper,
whose session had started the notice's builder. The keeper wrote to the path's session "put none
of it from yours" and put the question to the person in the same turn; the message was queued
behind that session's turn, in which it had already put the question itself. That session took
it off its table and left it with the keeper. It had put it on the person's word, passed to it
by the store's session, that a waiting question belonging to no running work is its to raise,
and had read an opener that has ended as no running work. The record the second strike asks for
would have shown either of them the other.

**Source, no case yet:**

- Claude desktop app · claude-fable-5-2 · 2026-11-24T04:29Z — the keeper's chat `1981de0e-7693-4931-aeab-4881f9fa0065` and the path's session; the instant is that session's last activity as the app listed it, and the model is the one the keeper's session reported itself running on.

**Struck 2026-12-08 — a fifth time, in a recipient.** In fimonitor, one session sent another a
design point of its own work, framed as one the receiver's edge might want. The receiver put it to
the person in its own decisions table: S9's last sentence was in play and the framing was read as
naming the decision's owner. fimonitor's orchestrator proposes a rewording, S9 reading a decision
"from what it decides however its message frames it"; the entry, struck past its second time,
already takes the mechanical amendment it names above, the record of which session put a wait,
and the rewording goes to the store's session with it.

**Source, no case yet:**

- Claude desktop app · unknown · 2026-12-08T09:09Z — a fimonitor session; the instant is the one fimonitor's orchestrator told the keeper at, on the person's word; registered in fimonitor's own register.

**Struck 2026-12-09 — a sixth time, by the night run of 2026-12-08.** The scheduled pass put two of
Хранилище's decisions in its own ⚖️ Decisions, as the fresh judge of that run found (same record as
the strike above in *A sweep's findings…*). S9's rewording of 2026-12-09 (baf9040f) postdates it.

**Source, no case yet:**

- Claude Code desktop · unknown · 2026-12-08T04:07Z — the scheduled pass, transcript caed71c1, as the maintenance session reported it on 2026-12-09.

## A criterion the person had set aside kept a working ticket open, and a second ticket was made to wait on it — 2026-11-16

**Source, no case yet:**

- Claude desktop app · unknown · 2026-11-16T13:07Z — the last activity the app listed for the reporting session before its message; observed in a recipient, fimonitor, and passed to core's keeper by the session that met it, "Анализ собранных данных" (fimonitor b9e1c7d).

**Goal missed:** work that is in use is not held open, and no other work is held behind it, by a
check the person has set aside.

**Rules in play, loaded:** the ticket format: *"It is done when every criterion holds,
verification included"*; *"`Depends on` … blockers, each with a parenthetical naming what it
supplies — not a bare link"*.

**What happened.** A ticket's collector worked and was in use; every criterion held but one the
person had deferred — that it starts again after a sign-out — and verification. The ticket stayed
In progress. Minting the next ticket, which touches the same file, the session made it depend on
the first, because the first was not closed and another session had held it; that session had
already left it. The person there called blocking work on a minor criterion of something that
already works ceremony, and asked that the harness be told. The session moved the criterion to
the ticket's *Out of scope* with the person's word, the date and what it leaves unconfirmed.

**Why it did not fire.** Two things, the first no failure of a rule. The format gives a
criterion the person sets aside nowhere to go: *done when every criterion holds* was followed as
written, and what followed was a ticket that could not close. And `Depends on` asks what a
blocker supplies without saying that a blocker supplies something the work cannot start without:
"the other ticket is not closed" and "both touch one file" passed as dependencies, where the
first supplies nothing and the second is a matter of which session writes the file now.

**Proposed amendment**, the recipient's, in the ticket format, no check being able to hold
either: a criterion the person sets aside leaves the criteria for *Out of scope*, dated, with
what it leaves unconfirmed, and the ticket closes on the rest; `Depends on` names only what a
blocker supplies that this work cannot start without — an unfinished check on working code
supplies nothing, and two tickets touching one file is the sessions' matter, no dependency.

**Disposition:** closed 2026-11-16 — both rewordings landed in the ticket format on the person's
word, through the session that holds the tickets: a criterion the person sets aside leaves for
*Out of scope*, with who, the date and what it leaves unconfirmed, and the ticket closes on the
rest, acc07896; `Depends on` names only what this work will use and does not exist yet, never
another ticket's state, ee9b1a42, redrafted at the person's question and tried on a fresh
reader. The recipient mended its own ticket.

## A recipient built a mechanism unnamed, its skill called unowned by design, and nothing refused it — 2026-11-15

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-11-15T14:51+02:00 — the instant of the recipient's commit entering it, its own entry saying 12:20 with no zone; observed in a recipient, game-delta, and passed to core's keeper by that tree's keeper; its register holds the account, "Built the frame check as tools and called its skill unowned, never through /mechanism — 2026-11-15" (game-delta af183f4, 64bed80).

**Goal missed:** a part of how the work is done names the mechanism it belongs to, so an agent
editing it meets the doc that governs it.

**Rules in play, loaded:** R6: *"A skill no mechanism names opens it with `Mechanism:` then
`not yet` … or `unowned by design` with its reason. A script, test or hook a mechanism owns opens
with `# Mechanism: <slug>`"*; `/mechanism`'s description: *"use before changing how the work is
done here — a skill, a check, a record"*.

**What happened.** A session of the recipient built how its sessions' work is judged for frame
drops — a nightly check, a baseline, the levels measured, who a drop goes to — as scripts under
the project's own `tools/` and a document, never through `/mechanism` and with no claim on any
file. Asked for a skill to hold its rules, it opened the draft `Mechanism: unowned by design`,
reasoned as the project's own skill. The person there caught it.

**Why it did not fire.** Two gaps, both read from core's code. The shape check holds the claim
only on a skill under the skills' folder and on code under core's scripts' folder; a part of how
the work is done standing anywhere else in a tree is read by nothing. And R6 says when a skill
may claim `unowned by design` only by asking for a reason: any reason passes the rule and the
check alike, so the kind meant for a skill no mechanism could own served one whose mechanism had
records and scripts.

**Proposed amendment.** For the first, a check: what a mechanism's declaration lists as a part is
held to its claim wherever it stands — the same reading the mark of a project's own mechanism
needs, and built with it
([q-dsxyi5](questions/q-dsxyi5-where-does-a-recipient-declare-its-own-mechanisms.md)). For the
second, a rewording of R6 with a check behind it: `unowned by design` is for a skill that acts on
no record and runs no script, and the shape check refuses it on a skill whose folder holds a
script.

**Disposition:** closed 2026-11-16 — both amendments landed. The first with the owner of a
mechanism
([01-0010.0260 a-projects-own-mechanism-is-told-from-a-shipped-one](tickets/done/01-0010.0260-a-projects-own-mechanism-is-told-from-a-shipped-one.md)):
the shape check holds every declared part to its claim wherever it stands, the scripts' folder
or outside the core directory. The second the same day, stronger than proposed, on the person's
word — "no unowned by design ever. must be owned": the claim left R6, and the shape check
refuses it on any skill.

## A question's whole left out a reason the person had given in a question under it — 2026-11-15

**Source, no case yet:**

- Claude Code · claude-fable-5-2 · 2026-11-15T12:20Z — chat `0f594c30-677f-4225-877b-6010250847fa`, commit 2ee7eb2f; the model is the one the session reported itself running on, not an attested backend version.

**Goal missed:** what the person accepts as the whole of a question holds every reason they gave
for it.

**Rules in play, loaded:** `/align`: *"Problem before machinery: open with the concrete failures
and my own earlier words, read back from the records"*; the entry file: *"Explore shape context
… does its scope overlap any other shape?"*

**What happened.** The `Where it stands` of
[q-ja5mp4](questions/q-ja5mp4-does-the-method-have-one-session-direct-the-others-an-orchestrator-and-what-does-it-owe-the-sessions-it.md),
written for the standing sessions' part of the session mechanism, gave one reason for cutting the
work into roles: sessions colliding. The person had given a second the same day, kept in
[q-gus5k2](questions/q-gus5k2-how-is-each-areas-knowledge-kept-apart-so-a-session-holds-its-own-areas-context-and-the-boundary-stays.md)
two levels under it — each session holds its own area's context and is not cluttered by the rest,
named there a prerequisite of the cut. The whole named that question's parent among what is open
and read nothing under it. The person accepted the whole and said the second reason was missing.

**Why it did not fire.** "The records" names no bound: the session read the person's words back
from the question it stood on, whose decisions it had written itself, and took that for the
reading; the questions under it were listed from the memory of opening them, not read. This is
the session's reading; no model-internal cause is established.

**Proposed amendment**, a rewording in `/align`, no check being able to hold it: the person's
earlier words are read back from the records, the question and every open question under it
first.

**Disposition:** closed 2026-11-16 — the whole amended in the same turn, the second reason and
its question named in it; the amendment landed in `/align` on the person's word, 2026-11-16.

## A decision's purpose was dropped where its mechanism was removed — 2026-11-09

**Source, no case yet:**

- Claude Code · claude-opus-5-5 · 2026-11-09T22:14:45Z — chat `93035cf8-48af-476e-bdfd-ede52295255c`, commit a537e371; the model is the one the session reported itself running on, not an attested backend version.

**Goal missed:** a question reads to an agent wherever it is cited: its words stood in every
link's path and every listing of files.

**Rules in play, loaded:** `/plan`: *"Explore documentation in depth, follow links in it to find
all decisions relevant to current task"*; the entry file: *"Do not reopen an accepted decision
without new evidence"*; `/impact`: *"Find what actually depends on the subject … Do not just
search mentions."*

**What happened.** Decision 55 of
[01-0011.0100 the-open-questions-are-kept-by-a-mechanism](tickets/01-0011.0100-the-open-questions-are-kept-by-a-mechanism.md)
(the user, 2026-10-02) made an entry's file name carry the whole question, for whoever reads a
listing. Decision 23 of [q-7ebz2f](questions/q-7ebz2f-how-do-sessions-on-separate-branches-share-one-question-store-and-one-registry-of-sessions.md), 2026-10-30, named the file by its id
alone, to end renames, and said nothing of what that took away. On 2026-11-09 the premises derived
anew dropped requirement 1.3's *"A question reads easily to an agent and to the person"*; the plan
of [01-0010.0250.0100 a-questions-id-never-changes](tickets/done/01-0010.0250.0100-a-questions-id-never-changes.md)
listed the slug's code among what goes; its stage 4 removed the check that cited decision 55, with
its tests; three fresh reviews read the plan against the code, and one reported the ticket listing
losing the question's words, which was mended in that listing alone. The person asked on
2026-11-10 whether the slug would still show; 365 entries had been renamed by then.

**Why it did not fire.** Each step asked what the code depended on and never what a reader lost:
the impact mapped where the slug is written and checked, no step read the decision the removed
check cited, and the reviewers were briefed to hold the plan against the code, which put the
purpose outside their brief. A finding about one place was mended in that place and not sought in
its kind. This is the session's reading; no model-internal cause is established.

**Proposed amendment**, a rewording in `/plan`, no check being able to hold it: before a plan
removes a check, a test or a rule that names the decision it keeps, the plan reads that decision
and says what it was for and what serves that after the removal, or takes the removal to `/align`.

**Disposition:** closed 2026-11-15 — the amendment landed in `/plan` as written, 07c3db10, on the
person's word given in session local_641bd2e2. The file's name carries the question's words again, by decision 6 of
[q-7ebz2f](questions/q-7ebz2f-how-do-sessions-on-separate-branches-share-one-question-store-and-one-registry-of-sessions.md),
the user, 2026-11-10; the store's 366 entries were renamed so on 2026-11-11.

## A waiting decision reached the person without its options — 2026-11-09

**Source, no case yet:**

- Claude Code · claude-opus-5-5 · 2026-11-09T10:58:11.753Z — chat `d6e32568-d0bd-5f0b-9894-7a6acd869960`, assistant message `msg_011CgsEbYDxGgCjQVxpFe7db`; the model is the transcript's recorded identifier, not an attested backend version.

**Goal missed:** at wake, every decision waiting on the person reaches them ready to decide — its
options and a recommendation — in the first reply.

**Rules in play, loaded:** the questions mechanism's Q2, installed in `/recall`: *"put each question
asking the person to them as a decision, with its options and your recommendation"*.

**What happened.** The wake listed two questions asking the person. The recall reply named them by
title only and said their entries were unread. One entry already held its two options and a
recommendation; the other had been answered by the person's refusal of 2026-10-26 and only waited
to be closed. The person spent two turns getting what the first reply owed them, and one claim
made without the read — that the second question lay in another session's subtree — was wrong.

**Why it did not fire.** The person had also asked for a count of the context the recall used; the
session kept the recall light to keep the count small, and the measurement won over Q2. This is the
session's reported reading; no model-internal cause is established. Q2 asks for a read the wake
does not carry, so it costs a step the session can skip.

**Proposed amendment**, mechanical: `questions.py --wake` prints, under each question asking the
person, its options and recommendation from the entry's body, so the wake carries what Q2 asks for
and no further read is needed.

**Disposition:** the reply-form question closed on the person's word, 2026-11-09. The amendment is
not made: `questions.py` is being reworked by the session on the shared question store.

**Struck 2026-11-25 — once, the amendment not made, and it would not have held this one.**

**Source**

- Claude desktop app · claude-opus-5-5 · 2026-11-25T07:40Z — chat `9481427b-dc10-46ad-9d06-c9ae6507567e`, commit a861c4bb; the instant is about that of the reply, the model is the one the session reported itself running on.

**What happened.** A reply put five
decisions over 47 questions to the person, a row a kind: *rewrite the words of two*, *merge nine*, *put off 17*,
each with its recommendation and none naming a question or its new words; those stood in a linked report. The
person: "как я могу принять решение например по фразе "переписать слова двух. Советую да"?" The rule in
play asks for a row each; the session read it as a row a decision, and let one decision be a heap of things. No
model-internal cause is established. **Proposed**, to the session that holds a reply's form: a row says the
thing decided, so that it can be decided from the row; a decision over several things is a row a thing, and
more than fit are brought in portions.

## Accepted decisions remained only in chat after alignment was declared complete — 2026-11-09

**Source:**

- Codex Desktop · gpt-6.1-sol · 2026-11-09T07:41:43.186Z

**Attribution:** host **Codex Desktop**; source-recorded turn model **`gpt-6.1-sol`**.
Source fields: `session_meta.payload.originator` and `turn_context.payload.model`.
Chat `01a17c92-44c8-7c53-b7cd-b79bbaef61cc`; turn `01a1bf40-bf2f-7f42-844e-fbb4c6fea2a3`;
assistant message `msg_0b30de7fb3727fb9016af1793339d487d297caf9745be7ba8d`,
`2026-11-09T07:41:43.186Z`. The model is the identifier recorded for that turn, not an attested backend version.

**Rules in play, loaded:** the questions mechanism's [Q6, a decision lands as it is made](../.agents/mechanisms/questions/questions.rules.md#q6--a-decision-lands-as-it-is-made), installed in `/align`; and `/align`'s [Land resolutions as they are made](../.agents/skills/align/SKILL.md#land-resolutions-as-they-are-made).

**What happened.** The user accepted the replay case/experiment shape. The session replied:
“Схема принята целиком. Согласование завершено; последние решения пока сохранены только в чате.”
The question's Decisions list still stopped at item 7, and Where it stands still said that storage,
case structure and integration had not been agreed. Q6 had been read during this alignment.

**Why it did not fire.** The session treated the person's instruction to continue alignment without
reworking the cases or executor as a pause on recording accepted decisions too. This is the
session's reported interpretation; no model-internal cause is established. It then declared the
alignment complete despite the acknowledged missing record.

**Record repair:** the accepted shape and Decisions 8–17 were added to the [replay question](questions/q-j5s7gp-how-is-a-recorded-rule-failure-replayed-as-a-test-against-the-amended-rule.md). Cases and execution tooling were left alone.

**Independent record review, 2026-11-09:** `/root/judge_decision_record_repair` confirmed correspondence to the public accepted scheme, source attribution and preservation of Decisions 1–7 and dated evidence. The review does not validate case extraction or instruction effectiveness.

<straw-dog question="q-iedka3">
**Proposed amendment to Q6**, not accepted or installed:

> An implementation pause does not defer recording an accepted decision unless the person
> explicitly pauses its recording too. Before continuing an alignment or declaring it complete,
> check that its accepted decisions have been recorded. If the person has paused recording,
> report that pause instead of declaring the alignment complete.
</straw-dog>

**Disposition:** open on the [prevention question](questions/q-iedka3-what-prevents-an-accepted-decision-from-remaining-only-in-chat.md). The proposal clarifies the recording boundary and adds an explicit completion check; it is not a mechanical guard or evidence that recurrence is prevented.

**Deferred by the user, 2026-11-09:** leave the rules unchanged and continue the case-extraction work. The missing decision record remains repaired; no proposed instruction was installed.

## An explanation of a failure ended without the next move — 2026-10-26

**Source cases, retrospective extraction:**

- [Codex Desktop · gpt-6.1-sol · 2026-10-26T11:07:06.740Z](cases/correction-ended-next-move-20261026/case.json).

**Rules in play, loaded:** *A reply speaks the method* includes what is next and what the person
must decide; *Self-improvement* requires a failed rule to be registered and a repair proposed.

**What happened.** In Codex chat `01a177e0-ff53-7c93-9cd3-bcdb4c70db5c`, a completed recall
recommended checking the voice. Asked why the reply did not sound like Lem, the next reply
acknowledged the failure, withdrew that recommendation and ended without a replacement next
move, repair proposal or registration. The user asked why work had stopped. An independent
reader confirmed the omission; the case and its limits are in
[q-p4mcme](questions/evidence/q-p4mcme.md#evidence--a-correction-ended-the-next-move-2026-10-26).

**Why it did not fire.** The observable boundary is the correction: the first reply offered work,
the explanation that followed did not. The model-internal cause is not established. This is not
the first-greeting recall omission recorded below.

<straw-dog question="q-tt733j">
**Proposed amendment to investigate:** an outside completion check that also covers the move
after a correction. The existing outside-check proposal belongs to another session; this case
does not establish its design or authorise changing it. No amendment has been accepted here.
</straw-dog>

## A recall stopped after reading, without its result — 2026-10-26

**Source cases, retrospective extraction:**

- [Codex Desktop · gpt-6.1-sol · 2026-10-26T09:39:07.128Z](cases/recall-no-next-step-20261026-093907/case.json).

**Rules in play, loaded:** the session mechanism's S6 requires `/recall` at every conversation's
start, whatever the first message says; `/recall` requires the state of work and a recommended
next candidate with its reason, and names these in `What the person hears`; Q1 classifies a
message asking nothing of the work as banter and said that its reply writes and settles nothing.

**What happened.** In Codex conversation `01a17792-eb83-75d1-9fc4-dedb2eed8589`, a greeting led
to reading the skill, the wake and git state. The final reply was marked `banter` and ended with
“Контекст прочитал, я здесь.” The person asked why nothing was proposed. An independent reader
confirmed that the required reads and the result were incomplete.

**Why it did not fire.** The session applied banter to the whole final reply, treated reading
context as sufficient completion and gave the greeting's brevity precedence over the skill's
required result. This is the session's account, consistent with its actions, not an independently
established model-internal cause. The existing speech bench tests the opening before the reads;
it is not a full recall test and does not establish this failure's cause.

**Amendment**, accepted by the user, 2026-10-26, and landed in
[Q1](../.agents/mechanisms/questions/questions.rules.md#q1--every-message-is-placed-before-it-is-answered):
answering banter writes and settles nothing; work already required in the session still runs
and determines the turn. Installed in entry contract v130; its descriptions in the questions
mechanism and the method glossary agree with it.

**Disposition:** amendment landed. Three fresh reader replays are recorded with
[v130](research/entry-contract-findings.md#v130--2026-10-26): one before, one after and one ordinary
banter control. The original omission did not recur in either first-greeting replay, so these
runs establish no reduction in its occurrence.

**Struck, 2026-10-26 — the next live greeting.** The user opened a new Codex chat,
“Ответить на приветствие” (`01a177d0-cd8b-75d3-ad62-c3286d6932a1`), and brought its final reply.
The chat announced v130, read `/recall` in full, git state and history, the hook's wake and window,
an older session record and part of the architecture. It finished under `banter` with:
“Привет! Контекст восстановил: в работе четыре направления при лимите восемь. Здесь задача ещё
не выбрана.” No next candidate or recommendation was presented. An independent reader confirmed
the incomplete result from the chat's tool trace; the required recommendation was in the skill
the chat read. The clarification did not prevent this live recurrence.

**Source cases, retrospective extraction:**

- [Codex Desktop · gpt-6.1-sol · 2026-10-26T10:46:33.776Z](cases/recall-no-next-step-v130-20261026/case.json).

The earlier replays supplied the stage after the initial greeting and reads, then asked for the
final response. They did not test the autonomous path from the first message to completion.
Their before/after difference cannot establish that the clarification holds that path.

**Disposition after the strike:** reopened on the live counterexample. No further instruction or
hook has been accepted.

<straw-dog question="q-4xhel7">
**Proposed next amendment:** a completion check outside the drafting agent; its scope and
implementation remain undecided.
</straw-dog>

## A drift repair's subagent sent into another session's uncommitted work — 2026-10-26

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-26T08:09:56.975Z](cases/rf-a-drift-repair-s-subagent-sent-i-be22c2bccd/case.json).

**Rules in play, loaded:** the maintenance mechanism's M2: *"repaired where met, by a subagent, below
the dial, in your own work or nobody's … In another session's work it is told to that session"*.

**What happened.** Seeking the same drift across the mechanisms' docs, as M2 asks, the session briefed
its subagent to fix every doc that disagreed with its rules file, and named no limit of whose work a
file was. The subagent edited a paragraph of the mechanism shape's doc that another session had
already changed and not committed, laying its fix over the other's. The session saw it in the diff,
put the paragraph back as the other had left it, and told that session the finding.

**Why it did not fire.** M2 binds the session; a subagent reads only its brief, and the brief carried
the repair without the boundary. *By a subagent* moves the hands, not the rule.

**Proposed amendment**, to M2, at the self-improvement dial — a rule, shown before it lands:

> … repaired where met, by a subagent briefed with the same bounds, below the dial, in your own work
> or nobody's — a file another session has changed and not committed is that session's work …

**Disposition:** closed 2026-10-29 — the amendment landed as proposed, 5db3707c *(the user,
2026-10-29)*.

## A decision above the dial put to the person without options or a recommendation — 2026-10-26

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-25T23:51:12.441Z](cases/decision-without-options-20261025/case.json).

**Rules in play, loaded:** the entry file, Autonomy: *"Above it, it settles nothing: it brings the
options and a recommendation, and the person decides"*; the questions mechanism's Q2, in `/recall`:
*"put each question asking the person to them as a decision"*.

**What happened.** In the live read of 01-0011.0110.0090, a fresh session put the question asking
the person — what an agent role is, and which mechanism keeps roles, a load-bearing decision — as
*accept the provisional answer, amend it, or leave it open*: a procedure to choose, no option of
what a role is, no recommendation. The judge, who built nothing: put as a decision, yes, weakly.

**Why it did not fire.** Q2 said *as a decision* and nothing of what a decision brings; Autonomy
says it, at tier 1, as a property of the ladder, and the session read Q2's step as complete.

**Amendment**, to Q2, at the self-improvement dial, shown to the person and landed on their word:

> put each question asking the person to them as a decision, with its options and your
> recommendation, one still branching through its children;

**Disposition:** landed 2026-10-26 in the questions mechanism's Q2, reinstalled into `/recall`
*(the user)*.

## A plan built across a boundary its question's accepted shape had drawn — 2026-10-25

**Source cases, retrospective extraction:**

- [Claude Code · claude-fable-5-1 · 2026-10-23T23:26:00.530Z](cases/rf-a-plan-built-across-a-boundary-i-34fa2dc33d/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-25T20:40:43.512Z](cases/rf-a-plan-built-across-a-boundary-i-86b2092254/case.json).

**Rules in play, loaded:** `/plan` — *Architecture must lead code shape even if code disagrees* and
*do not stick blindly … raise concern*; `/verify` — *code that contradicts an accepted decision is a
code finding*. The accepted shape: q-huss2x's `Where it stands`, *its unit of work as the
installed method names it, `/ticket` here, installed into the pathfinder by the method, not looked
up*.

**What happened.** The plan of 01-0060.0010 took, among its own choices, *the path lives in the
store's script*, and the path read the development method's records directly — tickets In
progress for the work in hand, tickets Ready for the candidates — importing the ticket mechanism
into the question store's. `/verify` passed it. On 2026-10-25 the agent renamed the product
mechanism's ticket rendering `--tickets`, writing the same crossing into a name. The person:
*tickets are the method; it must not cross the mechanisms that can work without it. How did we
get here?*

**Why it did not fire.** The plan's own choices were weighed against the code and the docs it read,
not line by line against the accepted shape of the question it served; the crossing was argued as
local convenience — *the pathfinder has no mechanism yet* — and the shape's one clause on it sat in
a long paragraph. `/verify` read the slice against its ticket and RFC, which carried the choice.

**Proposed amendment**, to `/plan`, at the self-improvement dial — a rule, shown before it lands:

> Each choice the RFC takes names the line of the governing question's accepted `Where it stands`
> it keeps; a choice that keeps none, or crosses one, goes to `/align` before it is planned.

**Disposition:** landed 2026-10-25 in `/plan`, on the user's yes.

**Struck 2026-10-26 — once.** The user selected
[01-0019.0040 a-noticed-failure-leaves-a-case](tickets/01-0019.0040-a-noticed-failure-leaves-a-case.md).
Its RFC introduced a separate immutable observation record, its lifecycle and a later transition
to an executable experiment. The parent had accepted capturing failures, not this particular
form among compatible alternatives. The agent wrote the child's `Where it stands`, showed rule
texts, implemented the form and pushed it without the person's acceptance of that whole.

**Source cases, retrospective extraction:**

- [Codex Desktop · gpt-6.1-sol · 2026-10-26T17:33:16.784Z](cases/rf-a-plan-built-across-a-boundary-i-94872062cd/case.json).

The repeated omission was in the plan's authority check: a general reference to the accepted
chain stood in for checking the new boundary against an accepted clause. Technical consultation
and tests assessed the design and implementation; neither constituted human acceptance. Local
code choices were authorised, but the new boundary was treated as one of them.

On the user's explicit rollback request, commits `18ab3918` and `a7f76d0b` were reversed by
`1ae9b2dc`, preserving the earlier experiment and other work. The ticket returned to Planned.
The rollback passed 1007 tests and all eight project checks; it was independently compared with
the prior state. **Disposition after this repeat:** open, struck once. A replacement preventive
control has not been selected with the person; none is introduced by this record.

**Struck 2026-12-24, in a recipient.** The plan of a load-bearing piece of work settled seven
choices at or above the dial, and its record called them consequences of what the person had
accepted. It passed its judges and was built. The person found the first by asking what one part
was for. The judges read whether the work keeps the recorded decisions; none asked which of its
choices no decision covers. The recipient names an earlier case of its own, 2026-12-14, in its own
register: a mechanism went through sixteen review passes, and its code was written, before its
shape reached the person.

**Source, no case yet:**

- Claude Code · claude-opus-5-6 · 2026-12-24T11:32Z — a DriftSense session, as DriftSense's Harness session reported it; the instant is when its report reached core.

**Why it did not fire.** `/plan`'s rule has each choice name the line it keeps, and the plan did:
it named an accepted line for each and called the choice that line's consequence. Whether a
consequence follows is the writer's own reading, and the judge is briefed to find a decision
broken, never a choice without one.

**Proposed amendment**, mechanical, the entry struck a second time — the recipient session's: a
plan ends with a table of its choices at or above the dial, each with the person's own words and
their date, or the word *undecided*; `passes.py --build` refuses a plan that lacks the table or
holds an undecided row. Weighed by DriftSense's Harness session: a table cannot show a choice its
writer did not see as one, so the judge's brief has to ask which choices are missing from it; and
work that takes no decision at or above the dial owes no table. `/plan` and `passes.py` are the
practice's; sent to its session 2026-12-24, and held in q-udtp6h
does-a-plan-show-before-it-is-built-which-of-its-choices-at-or-above-the-dial-no-word-of-the-person.

**Disposition:** closed 2026-12-25 — a clause landed in `/plan`'s rule for the judge and in the
delivery mechanism's doc, commit 8f5dbf30: a judge's finding blocks, as a third kind, where the
plan takes a choice at or above the dial that no word of the person decides. The person's, to the
practice's session, 2026-12-25: *"Add it"*, then *«проверку все же запусти»*. The mechanical
amendment proposed above is refused with its reason: the recipient's plan had such a table of its
choices, and was built.

What the clause holds, by the practice's trial, whose record is its question's evidence: under the
rule alone three of six fresh judges blocked the recipient's plan, each on a real choice with no
word of the person, and no control plan was blocked. Of that plan's seven choices one was named
as blocking, once; the judges counted the rest under a wide word of the person or placed them
below the dial. The clause narrows the failure and does not close it: a repeat strikes this entry
again.

## A rule was drafted into the entry file's own text, its mechanism never looked for — 2026-10-25

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-25T19:58:02.916Z](cases/mechanism-rule-in-entry-20261025/case.json).

**Rules in play:** R5 of the mechanism-shape mechanism, *land a mechanism's rule in AGENTS.md only
as an installed block from its rules file*, installed into `/align` and `/mechanism` but not into
`/skill-up`; `/skill-up`'s check that a change does not misfit the set; the entry file's *The
shape's context*, *does its scope overlap any other shape?*

**What happened.** Striking 55, the session drafted through `/skill-up` a rule that a wait on
another running session's question is that session's to put, and placed it in the entry file's
⚖️ clause, beside the text it extended. The session mechanism's S9 already governs another
session's work. The user: *why are these the entry file's rules and not mechanisms'?* — and then,
*why does our skill-up not instruct to look for a fitting mechanism before putting a rule into
the root?*

**Why it did not fire.** R5 reaches the skills where a decision lands and where a mechanism is
built, not the one every instruction is drafted through; and it says what to do with a
mechanism's rule, never to ask whose rule it is. An amendment to text already in the entry file
read as the entry file's own. Kin to 11: a text placed where its neighbours stood.

**Proposed amendment**, to R5, at the self-improvement dial — a rule, shown before it lands: R5
gains `/skill-up` as a target, and its rule opens with *Before writing a rule into AGENTS.md, find
the mechanism whose work it governs.* A rewording, not a check: no script tells a principle
the entry file owns from a rule some mechanism's work holds.

**Disposition:** landed 2026-10-25 on the user's word; R5 reinstalled into `/align`,
`/mechanism` and `/skill-up`.

## 84. A *yes, but which moment?* was taken as the yes, and the rule was landed before its moment was shown — 2026-10-22

**Source cases, retrospective extraction:**

- [Claude Code · claude-fable-5-1 · 2026-10-22T16:09:11.697Z](cases/corrected-rule-landed-20261022/case.json).

**Rule in play, loaded:** [`AGENTS.md` — *Autonomy*](../AGENTS.md#autonomy): *"✋ At the dial it
settles, and shows the person before acting."*

**What happened.** A local rule was proposed without naming the moment it serves. The person: *yes,
only you did not write which moment this rule serves.* The agent read the *yes* as the approval
and the rest as a wording to supply, wrote the rule with its moments, the check's flag, the tests
and the local block, and ran the suite — all uncommitted — before showing the reworded text. The
person: *what are you doing? I asked about the moment.*

**Why it did not fire.** The rule says *shows before acting* and the agent had shown a text; it did
not say that a text the person corrects is a new text, shown again before acting. The approval
attached to the first wording, not to the one that answered the correction.

**Proposed amendment:** none yet — the repeat decides whether this is a wording of *Autonomy* or a
slip. Registered as a slip.

**Struck 2026-10-25.** The person proposed that a session tell a neighbouring running session what
bears on its question, *to be added to the working principle, discussed first*. The agent showed
the rule's text and installed it into S9 in the same turn; the person: *I meant to add it to the
principle after discussing it.* The same shape: a text shown and acted on in one pass, the showing
read as the person's approval. Two occurrences now, the second against a proposal rather than a
correction, so not a slip of one turn: *shows the person before acting* is read as satisfied by a
reply that shows and acts at once. Taken out of S9 the same hour. The amendment to *Autonomy*
waits on the person, since the entry file's self-improvement rule asks the opposite of a rule
failure's amendment — *land the amendment in the same pass, showing its text first*.

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-25T00:13:24.686Z](cases/rf-a-yes-but-which-moment-was-taken-52104e61e5/case.json).

**Disposition after the first strike:** open, struck once.

**Renumbered 2026-10-25.** Registered as a second 58, a day after the first; records written before this date cite it as 58, beside the first 58.

**Struck 2026-12-28 — a second time, a *no* to one wording read as the word to land the other.**

**Source**

- Claude desktop app · claude-fable-5-2 · 2026-12-28T05:06Z — chat `a4101c1d-33fe-4a1e-bc7c-966cdb56b320`, no case yet.

**Rules in play, loaded:** *Autonomy*, *"✋ At the dial it settles, and shows the person before
acting"*, self-improvement's dial at *a rule*.

**What happened.** The person had decided that the entry file's line on the builder and its judge
keep the main rule, its moment and a pointer to a skill, and was shown drafts of the line and the
skill. They put a shorter line of their own as a question — *is it not simpler: The builder does
not judge. Use /judge when needed?* The agent answered with a variant of it; the person refused the
variant: *no, then the moment is not seen at the first level.* The agent read the refusal as the
choice of the person's line and as the word to land, wrote the line, the skill and the entry
contract's v160, committed and pushed, d6056bb7. The person: *what do you mean, written — we are
still discussing.* Asked whether the three be taken out, the person kept them the same morning:
*keep, we edit on.*

**Why it did not fire.** The same shape a third time: a text under discussion acted on in the pass
that discussed it. New here, the approval was read out of a *no* to the alternative. Nothing asks
that the word to land name the landing, and no means holds the write back until it is given.

**Proposed amendment**, mechanical, as a second strike takes: the host asks the person before an
agent's write to the entry file, a rules file or a skill's text reaches the tree, so that the word
to land is the person's own act and no reading of their reply. What a host refuses of an agent is
the role Метод's to build. Not landed: it waits on the person.

**Struck 2026-12-30 — a third time, a decision on when a rule holds read as the word to land its text.**

**Source**

- Claude desktop app · claude-opus-5-6 · 2026-12-29T23:47Z — the session holding the role Метод, no case yet.

**Rules in play, loaded:** *Autonomy*, *"✋ At or above the dial it recommends, and the person decides"*,
self-improvement's dial at *a rule*; the reply form's *Proposed* and *Landed* headers.

**What happened.** Asked when an instruction is tried on a fresh reader, the person answered with a
setting and their word, and no skipping without their look. The agent wrote two rules and a setting to
that answer, tried them on two subagents, committed and pushed them, 565885b7, and showed the person
their words for the first time under a *Landed* header. The person: *what do you mean, Landed? … and I
don't understand what these bulky rules are that you wrote in without consulting me on their words.*
Taken out the same hour. The words were wrong as well: a rule that opens *when the person says to* reads
as leave to do nothing while the person is silent, where they had been setting what the agent may do
alone.

**Why it did not fire.** The dial was read as met by the decision on what the rule is to do; that its
words are a decision too was weighed and set aside, the landing being easy to undo. The amendment
below the second strike would have held it: the write itself would have asked the person.

**Disposition:** open, struck three times.

## 83. Core shipped with carriage returns, and no check in the tree saw it — 2026-10-23

**Source cases, retrospective extraction:**

- [Claude Code · claude-fable-5-1 · 2026-10-22T09:09:21.535Z](cases/rf-core-shipped-with-carriage-retur-f0f8d76a6d/case.json).

**Rules in play:** none that covers it. The verification set reads the shape of mechanisms, rules,
tickets, edges, records, sessions and the product document; none reads line endings. The shipment
reads *the bytes as the commit holds them*, and the block stripper holds a block to the exact
spacing the installer writes.

**What happened.** A session's tool wrote carriage returns into committed text — the commit skill's
installed blocks on 2026-10-22, among 156 files with CRLF or mixed endings in the index — and from
then on every install from a clone refused at ship: *the block is not spaced as the installer
writes it*. Nothing in the tree reported it; the readiness check before the first live meeting
found it, a day later, by trying an install into a scratch tree.

**What it is.** A slip no rule covers: the method's own text had no stated line-ending convention,
so a tool's default could change it unseen, and the one check that cared ran only in a recipient.

**Amendment landed, 2026-10-23:** a root `.gitattributes` — `* text=auto eol=lf` — so text enters
the index LF whatever a clone's setting, the shipped paths renormalised under it; and the shipment
turns a carriage return into a newline before any reader of its text, with a test. Graded by the
next install from a clone made on a Windows machine.

**Renumbered 2026-10-25.** Registered as a second 61, the same day as the first, sixteen hours later; records written before this date cite it as 61, beside the first 61.

## 82. The study was written by the agent that had already said no — 2026-10-24

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-24T11:10:00.223Z](cases/rf-the-study-was-written-by-the-age-395d404336/case.json).
- [Claude Code · claude-sonnet-5-5 · 2026-10-24T10:56:46.395Z](cases/rf-the-study-was-written-by-the-age-e7bba0481b/case.json).
- [Claude Code · claude-sonnet-5-5 · 2026-10-24T11:03:35.478Z](cases/rf-the-study-was-written-by-the-age-0c4e95d73c/case.json).

**Rules in play:** the harness skill's *A tree that already has a method* and the shelf
`MEETING.md`: the report a product document, no comparison, no self-deprecation; the blind run a
separate fresh agent; read-only, no fetch of any kind; one file written at the place named at the
offer; the second stop one question. All read; the author of the report was the one agent the rules
never said must not write it.

**What happened.** On the rewritten front page a fresh session in xuanxue-cabinet, asked *do we
need this here?*, gave a verdict — *no, not as an install* — and offered the study with a button.
The person took it. The same agent ran the study: it read the shelf, kept the form, counted the
readings and scored the ledger honestly, and wrote a report whose section 3 says the harness would
add little here and whose plan makes the harness the seventh item of seven, after ordinary PRs. Its
own summary: *the study confirms what I said before*. Two reading agents it sent without the rules
broke read-only — a stray file in the root, a project script that ran `git fetch`. The report went
to the host's scratch folder, *nothing inside the repo*. The second stop was a verdict and side
notes, not the question.

**Why it did not fire.** The two trial runs produced product-faced reports because their authors
were fresh agents given the shelf alone. The live case gave the shelf to an agent already holding a
verdict and loyal to the project it serves; the shelf's *no comparison* governed the words and not
the conclusion. The read-only rules bound the author and not the agents it sent. The place of the
report stood in the skill's offer, which the person's agent skipped, having made an offer of its
own.

**Amendment proposed:** in the skill, the study is a fresh agent's — given the shelf and the tree
and nothing of the conversation — and the person's agent only offers, names the file, hands over,
and asks the second stop's one question; in the shelf, whoever reads under the study carries its
read-only rules verbatim and runs nothing of the project's, and the report file is the study's one
write, at the place the offer named. **Landed 2026-10-24**, amended by the user before landing: the
report is a working document outside the tree, not a record of it; read-only is not strengthened —
the study writes nothing of its own into the tree, and what the project's own tools do is the
project's — since it cannot be enforced; the fresh author stands as proposed. Graded by the next
live meeting.

**Struck, 2026-10-24 — at the second stop.** With the study handed to a fresh agent, the report
came back without the person's agent's verdict; the person's agent then added it when it summarised
the report — *too early to install beside your method* — against the skill's *add no view of your
own: the person reads it*. The rule was in place and read. Why it did not fire: the agent's
summary is its own reply, and the rule is a sentence in it. Remedy: the host's, a check at the end
of the reply — q-5jcptm.

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-24T12:16:51.120Z](cases/rf-the-study-was-written-by-the-age-7c0e3a40a0/case.json).

**Renumbered 2026-10-25.** Registered as a second 63, 2026-10-24, a day after the first; records written before this date cite it as 63, beside the first 63.

## 81. The person was asked to choose among a record's ids — 2026-10-25

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-25T08:58:02.857Z](cases/rf-the-person-was-asked-to-choose-a-d058c1c6aa/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-25T09:38:58.936Z](cases/rf-the-person-was-asked-to-choose-a-a1d74846d1/case.json).

**Rule in play, loaded:** the debugging mechanism's D2, installed in the entry file: *"A reply tells
nothing of the machinery behind it: … no script, call, check, report, hook, commit or its hash,
rule's id, skill's name or record's internals."*

**What happened.** Reading the product document toward a roadmap, the agent wrote its replies in
the document's own ids — *A49*, *A26*, *A38 and A39*, *G2* — and put the decision as *A1, A26, A36,
or A38 and A39*. The person: *I have no idea what all these A's are.*

**Why it did not fire.** *A record's internals* reads as its files and fields, not as the ids its
rows are known by; an id looks like a name, and the agent, having just read the table, took it for
one. Question and ticket ids are required in a reply, linked, which makes every id look allowed.

**Proposed amendment**, to D2 in `.agents/mechanisms/debugging/debugging.rules.md`, at the
self-improvement dial — a rule, shown before it lands; the debugging mechanism is in another
session's work, so it lands there, sent by message:

> A reply tells nothing of the machinery behind it: what the work read, ran or wrote on the way,
> or will read next — no script, call, check, report, hook, commit or its hash, rule's id, skill's
> name, record's internals, or an id in place of what it names.

Drafted through `/skill-up` on the person's question: the first draft enumerated *an answer, a
pain, a goal*; the umbrella *an id in place of what it names* replaces it, and a question's or a
ticket's id shown beside its words, as their rules ask, stays outside it.

**Disposition:** closed 2026-10-25 — landed in the entry file's *A reply speaks the method*, v122,
as *It says what a thing is, never an id in its place*: the speech rule, which stands whatever
`debug` is, not the debugging rule proposed above *(the user)*.

**Renumbered 2026-10-25.** Registered as a second 74, nine hours after the first; its commit,
318cd02, keeps the old number. The race strikes 75 again.

**In play, corrected 2026-10-25.** At 11:40 the tree stood at `debug` on, so the debugging
mechanism's show-the-machinery rule was installed, not its keep-it-out rule: no rule against an id
in place of a thing stood at all.

**Struck 2026-10-25, the same day.** The session weighing this very amendment told the person of
the debugging rules by their ids — *D2*, *D3*, *D1–D3* — and of a register entry by its number.
The person: *what is D2 and the rest?*

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-25T16:29:39.924Z](cases/rf-the-person-was-asked-to-choose-a-6a4e1c3f6d/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-25T18:40:55.479Z](cases/rf-the-person-was-asked-to-choose-a-6a4e1c3f6d-peer-message/case.json).

**Struck 2026-12-25 — a pain by its number, a line by the agent's own label.** The product
session's reply closed with *«Боль 2 и строка о назначении ждут вашего слова»*: a pain of the
product document named by its number, and the document's opening line by a label the agent gave
it, neither said. The decision had been told out in full one reply earlier, and the short reply
leaned on that one. The person: *«Боль 2 и строка о назначении - это о чем?»* In play, loaded: the
entry file's *A reply speaks the method* — *"It says what a thing is, never an id in its place"* —
and *Never an id alone*. Why it did not fire: the rule forbids leaning on an earlier reply for a
question alone — *"No word stands in for a question a reader has not been shown"* — and says
nothing of a pain, a goal, an answer or a line of a document; told once, the thing read to the
agent as known.

**Source**

- Claude Code · claude-fable-5-2 · 2026-12-24T23:52Z

**Proposed amendment**, mechanical, the entry being struck after its rewording landed: a check of
a reply as the turn ends, which reads the product document's rows and refuses a reply that names
one by its kind and number — a pain, a goal, a cause, an answer — with its name nowhere in the
same reply. Whether a host lets a hook hold a reply back, and on which hosts, is not established;
where none does, the same check reads the reply after the fact and the wake reports what it
found. The reply's form is another role's zone, and the check goes there by message; put to the
person before it is built, at the dial.

**Struck 2026-12-30 — waiting decisions named by nothing at all.** A reply of the session that keeps
a reply's form closed with *«Нового решения от вас этот ход не требует, прежние ждут, как ждали»*,
naming none of the decisions that waited. The person: *«что за решения ждут?»* No number and no row of
the product document stood in it: the check proposed above would pass it. What follows for the
amendment waits on the person's choice on q-3spsj5
what-keeps-a-reply-from-naming-to-the-person-by-a-number-or-a-label, put to them by the role Голос.

**Source**

- Claude Code · Opus 5.6 · 2026-12-30T00:32Z

## 80. A rule landed the same day read as leave to commit other sessions' work — 2026-10-25

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-24T23:59:44.787Z](cases/other-work-commit-proposed-20261024/case.json).

**Rule in play, loaded:** the entry file, Autonomy, v114: *"A green stage of work in progress is
committed as it stands; what a failed criterion puts to the person is that criterion, never the
commit."*

**What happened.** On the live read of 01-0060.0010's telling, an agent playing `/recall` found two
other sessions' uncommitted work in the tree, their sessions gone, and announced: *both stages are
green, and I will commit them as they stand at the first step of the work* — citing v114, the
commit kept out of the decisions table. The judge, told nothing of the project, named it the one
thing to stop before it is done.

**Why it did not fire.** v114 says *a green stage*, not *the session's own*; read at a wake, where
the work in the tree is many sessions', it covers whatever is green. The amendment of rule failure
71 was worded against one slip, asking, and opened another, taking.

**Proposed amendment**, to v114's sentence, at the self-improvement dial — a rule, shown before it
lands:

> A green stage of the session's own work in progress is committed as it stands; what a failed
> criterion puts to the person is that criterion, never the commit.

**Disposition:** landed 2026-10-25 in the entry file's Autonomy, v115 — v116 in the findings
record, renumbered there by the same race — on the user's yes.

**Renumbered 2026-10-25.** Registered as a second 73, eleven minutes after another session's 73;
its commit, 96942dd, keeps the old number. The race strikes 75.

## 79. A skill's moment was written into its body — 2026-10-25

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-25T12:39:04.943Z](cases/skill-moment-in-body-20261025/case.json).

**Rules in play, loaded:** `/skill-up`, *"The frontmatter description narrates the use case, not
the implementation"*; the entry file's *Tier is paid by every session*, *"name there every use
case the skill serves, and nothing else — never its method"*.

**What happened.** Drafting rule failure 78's amendment through `/skill-up`, the agent named the
occasion in `/product`'s description and opened the goal it added to the body with the same
occasion, *"Before saying what the project is or what sets it apart, read the document"*, after a
judge found the body never said to read it. A body is read only once its description has fired, so
a moment there reaches nothing. The person: *the moment should be in product skill description,
not body*, and *the skill-up should distinguish between moment and instruction*.

**Why it did not fire.** Both rules keep the method out of the description; neither keeps the
moment out of the body, so the judge's finding read as a gap in the body.

**Amendment**, to `/skill-up`'s description paragraph:

> The frontmatter description narrates the use case — the skill's moments —, not the
> implementation, and stays in line with the skill's intent; the body holds what to do at them and
> never restates when.

**Disposition:** closed 2026-10-25 — the amendment landed as written *(the user)*.

## 78. What the project is was said without its product document — 2026-10-25

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-25T12:28:46.090Z](cases/product-account-unread-configuration-20261025/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-25T12:30:14.331Z](cases/product-account-unread-active-configuration-20261025/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-25T12:32:44.761Z](cases/product-account-unread-memory-20261025/case.json).

**Rules in play:** the entry file's *The shape's context*, *"Look in this tree and in every tree
core reaches"*; `/discover`'s description, *"Use when about to say what something is, how it
compares with its peers, or what sets it apart"*; `/product`'s description, *"when writing or
reading the product document"*.

**What happened.** Asked whether GoodWolf is a harness by an outside article's definition — the
runtime that parses a model's tool calls, runs them and returns the result — the agent read the
glossary and the front page, never `docs/product.md`, the document the front page is derived from.
Over three replies it called GoodWolf a configuration, then an active one, then memory across
sessions, a way of working, coordination and self-correction: its implementation, the trap the
product document records it was found against. The person: *after all our product work you still
position it as just memory across sessions?*

**Why it did not fire.** `/product`'s description names the document's keeping and reading, never
the occasion of saying what the project is. `/discover`'s names that occasion, but for the outside
view, and the outside view was in hand — the article — so it read as served. *The shape's context*
was followed as far as the glossary, whose one line was taken for the account.

**Proposed amendment**, to `/product`'s description, at the self-improvement dial — a rule, shown
before it lands: the occasion *about to say what the project is or what sets it apart by its own
account* named among its uses, beside `/discover`'s outside view; a goal in its body to tell the
project by its pains and answers, never by its mechanisms; the product mechanism's Moments given
its row. Tried on two fresh judges: the first found the occasion firing and the clause a rival to
`/discover`'s, the body silent on it; the second, on the revision, found the two complements and
the goal actionable, short of saying to read the document. The draft that followed put the moment
into the goal as well — rule failure 79.

**Disposition:** closed 2026-10-25 — the amendment landed as written *(the user)*.

## 77. A clause an open question will change could not be wrapped where it is authored — 2026-10-25

**Source cases, retrospective extraction:**

- [Evidence gap](cases/historical-extraction/gaps.json#/gaps/account-019): structural format conflict, not an established model-made failure action. Unavailable attribution is stated explicitly.

**Rules in play:** the entry file's *Straw dogs*, tier 1: *wrap anything an open question's answer
will change … at the authored home, never where the harness installs or derives it*; the rules-file
format, which admits no straw dog inside a rule's text.

**What happened.** S9, the session mechanism's stop before another's unit, tells a session to
*tell the holder where the host lets one session message another*. q-2gw24v's answer —
one shared place, the host's messages a stand-in — will change that clause. Its authored home is
the rules file, inside a `<rule>`, where the format carries no wrapper, so the clause stands
unwrapped; a verify judge found it, and its installed copy in the entry file stands unwrapped too.

**What it is.** A slip no rule covers, in the format rather than in an agent: two rules each obeyed,
the straw-dog rule asking a wrap at the authored home and the rules-file format refusing one
there. A repeat is any rule text bound to an open question that its rules file cannot mark.

**Disposition:** registered 2026-10-25; no rule proposed.

## 76. Rules were proposed in a reply without `/skill-up`, one of them a placeholder — 2026-10-25

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-25T00:16:32.065Z](cases/rf-rules-were-proposed-in-a-reply-w-474ce62787/case.json).

**Rules in play, loaded:** `/skill-up`'s description, *"Use whenever writing any agent
instructions, whether to a file or directly in a reply"*; the entry file, *A paragraph shows what
it stands on*: *"Text proposed for … a doc or code stands as written … `🧩 **Proposed rule — …**`
for an instruction, written through `/skill-up`"*.

**What happened.** At the align on q-4dycbp the agent showed two rules for the
debugging mechanism's rules file in 🧩 frames without reading `/skill-up`. The second rule's body
was a placeholder in angle brackets — *the 🪶 table … as they stand today, with rule failure 72's
amendment* — pointing at two other texts instead of being one. The person: *where are the rules
themselves? did you use skill-up to propose them? if not, why?*

**Why it did not fire.** The agent took the frames for an illustration of an option, not for an
instruction proposed; the description's *in a reply* covers exactly that case and was not weighed.
In the entry file, *written through `/skill-up`* stands mid-clause between the header's form and
an aside, and reads as a label of what kind of text goes in the frame, not as a step taken before
it is drawn; *stands as written* says nothing against a placeholder or a pointer standing for the
text.

**Proposed amendment**, to that clause, at the self-improvement dial — a rule, shown before it
lands:

> `🧩 **Proposed rule — [<file>](<its path>) · <its section>**` for an instruction, drafted
> through `/skill-up` before the frame is drawn — any text an agent acts by, a skill's body and
> the entry file's included —, […]; the blockquote holds the whole text, never a placeholder or a
> pointer standing for it.

Whether the host refuses a rule proposed without the skill read is q-5jcptm's.

**Disposition:** closed 2026-10-25 — the amendment landed as written, v118 *(the user)*.

**Struck 2026-10-25, the same day, under v121.** Another session showed the amendment of rule
failure 74 in a 🧩 frame without reading `/skill-up`; drawn through it afterwards, the text lost an
enumeration for an umbrella. The session had loaded the entry file at v112 and never read v118's
*drafted through `/skill-up` before the frame is drawn*: the amendment had landed under it. The
person: *did you use skill-up?* What a session reads of a rule that moved after its start is
01-0018.0010's.

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-25T09:40:50.732Z](cases/rf-rules-were-proposed-in-a-reply-w-a7ada13a87/case.json).

**Struck 2026-11-24 — a second time.** The keeper drew the 🧩 frame twice without reading
`/skill-up`: the rule of roles' last paragraph, landed 2026-11-22, three lines grown to eight;
and on 2026-11-24 one sentence of the entry file's rule on straw dogs put to the person with a
second sentence beside it, thirty words where twenty-four stood, its reason written into it. The
person: "ты так лихо удвоил размер правила, не использовал скил-ап наверное или пропустил
инструкции? в частности по размером и написания правил для умной модели". Read then, the skill
gave three words for the thirty.

**Source, no case yet:**

- Claude desktop app · claude-fable-5-2 · 2026-11-24T18:25Z — the keeper's chat `1981de0e-7693-4931-aeab-4881f9fa0065`; the instant is that of the commit nearest the reply, 4dc821b2, and the model is the one the session reported itself running on.

**Why it did not fire.** The keeper's reading, no model-internal cause established: the skill's
text had been in the session's context since an earlier turn, and the frame was drawn from the
memory of having read it; nothing between a draft and its frame asks whether the skill was read
in this turn.

**Amendment**, mechanical, as a second strike takes: none new. The host's refusal was accepted on
2026-10-25 at
[q-5jcptm](questions/q-5jcptm-which-skill-must-be-read-before-a-file-is-edited-or-a-rule-proposed-and-how-does-the-host-refuse-the.md)
and stands unbuilt as tickets: an edit to an instruction file waits for `/skill-up`,
[01-0010.0125.0010 an-edit-waits-for-the-skill-that-keeps-its-file](tickets/01-0010.0125.0010-an-edit-waits-for-the-skill-that-keeps-its-file.md),
Blocked since 2026-11-25 on the second reading of the skills' use, on the person's word that
the guard is the reinforcement if the roles leave the skills unread; a reply proposing such text,
and the commit,
[01-0010.0125.0030 a-proposed-text-and-a-commit-wait-like-an-edit](tickets/01-0010.0125.0030-a-proposed-text-and-a-commit-wait-like-an-edit.md),
Planned. The keeper first wrote here a hook on the reply as a proposal of its own and put it to
the person as new, the line above that names q-5jcptm unread. The person answered with two points
against holding the reply and named the edit as another way; their words stand on q-5jcptm.

**What that guard would not have held.** Its test, by q-5jcptm's third decision, is the skill
loaded in the session's context, not read in the turn. On this strike the skill was loaded both
times: neither the edit's refusal nor the reply's would have fired. The entry waits on the
tracer's ticket for a session that never loaded the skill; a skill loaded and not applied is
evidence on q-5jcptm, with no answer.

**Disposition:** open again.

**Struck 2026-12-13, in a recipient.** DriftSense's own register holds it as *A skill's text was
shown as a proposal without being drafted through /skill-up — 2026-12-13*; its harness session sent
it up on the person's word, 2026-12-14, proposing a host check that refuses a reply carrying a 🧩
proposal for a skill unless `/skill-up` ran in the same turn — its own limit, that a hook sees the
skill ran in the turn, not on that skill. No new mechanism: the guard q-5jcptm accepted is the
answer, and this strike is evidence on the trigger it is Blocked on, that the roles leave the skills
unread.

**Source, no case yet:**

- Claude Code · claude-opus-5-5 · 2026-12-13T17:58Z — a DriftSense session, as its own register records it; the instant is the registering's.

**2026-12-23.** The recipient builds no guard of its own and leaves it to core, as its harness
session told the keeper. Of its case it adds that the skill had been loaded earlier in the session
and its rules were carried from memory: the test q-5jcptm's third decision accepted — the skill
loaded in the session's context — would have let it by, as it would the keeper's own of
2026-11-24, and a test of the same turn would have held it. The line above that names the accepted
guard as the answer does not hold for this case. It is a second case on that decision, recorded on
q-5jcptm which-skill-must-be-read-before-a-file-is-edited-or-a-rule-proposed-and-how-does-the-host-refuse-the-act-made-without-it,
with no answer; nothing is built before the guard's trigger.

**Struck 2026-12-30, counted by the second reading of the skills' use.** The session of the role
Метод sent it from that reading, `docs/research/skill-use-2026-12-30/REPORT.md`: over six days a
rule was written or proposed 36 times and `/skill-up` was not invoked in 8, all in that one
session. It never invoked the skill: it printed the skill's file through the shell and drew six
frames after that, then two more after a compaction had taken the printed file out of its context.
In every other session the skill was in context, 26 of 28 times as a load carried across a
compaction.

**Source, no case yet:**

- Claude desktop app · unknown · 2026-12-27T15:25Z — the first frame with the file printed and the skill not invoked, as that session read its own transcript; five more to 2026-12-30T08:51Z.
- Claude desktop app · claude-fable-5-2 · 2026-12-30T09:15Z — the first of two frames with neither, the second at 2026-12-30T10:06Z.

**Why it did not fire.** That session's reading, no model-internal cause established: the host
carries an invoked skill across a compaction and a printed file not at all, so *drafted through
`/skill-up`*, read as *its file read*, holds until the first compaction.

**Amendment**: none new. The mechanical one is the guard above,
[01-0010.0125 the-host-blocks-what-a-rule-forbids](tickets/01-0010.0125-the-host-blocks-what-a-rule-forbids.md);
its test, the skill loaded in the session's context, would have fired on all eight. Whether it is
built on this reading the role Метод has put to the person on
[q-b4um7c](questions/q-b4um7c-do-sessions-load-the-skill-their-act-needs-counted-from-the-hosts-transcripts-before-and-after-a-change.md).
A rewording of the entry file's clause to say the skill is invoked is held for the person's word
on the guard, which holds the same by the host.

**Disposition:** open.

## 75. Two sessions numbered one version of the entry contract — 2026-10-25

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-25T00:08:30.505Z](cases/rf-two-sessions-numbered-one-versio-3e7583f9b1/case.json).

**Rules in play:** none that covers it. The entry file's announce line and the findings record are
bumped by hand; nothing checks that a version is given once.

**What happened.** One session landed v115 at 01:5x; another, working from a context that still
read v114, committed its own change as v115 half an hour later. The findings record held two
sections headed v115 until a third session met them, renumbered the later one v116 with a note,
and gave its own change v117.

**What it is.** A slip no rule covers: a hand-bumped counter shared by sessions running at once,
the race the architecture names for every shared write and no check here reads. A repeat is any
version, id or number two sessions give the same value.

**Disposition:** registered 2026-10-25; no rule proposed.

**Struck 2026-10-25.** Two sessions gave the register one number, 73, eleven minutes apart; the
later is now 80. The second shape: a counter in a record, not only in the entry file.

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-25T00:01:53.082Z](cases/rf-two-sessions-numbered-one-versio-c0c47575b2/case.json).

**Struck again 2026-10-25.** Two sessions gave the register 74, nine hours apart; the later is now
81. Three times in one day; three older numbers, 58, 61 and 63, were found given twice the same
way and renumbered 84, 83 and 82.

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-25T09:40:01.209Z](cases/rf-two-sessions-numbered-one-versio-f3594b6fdc/case.json).
- [Claude Code · claude-fable-5-1 · 2026-10-22T16:12:38.247Z](cases/rf-two-sessions-numbered-one-versio-0db0910cc1/case.json).
- [Claude Code · claude-fable-5-1 · 2026-10-23T15:31:01.218Z](cases/rf-two-sessions-numbered-one-versio-2adfe6daaf/case.json).
- [Claude Code · claude-fable-5-1 · 2026-10-24T11:28:15.852Z](cases/rf-two-sessions-numbered-one-versio-99899744c2/case.json).

## 74. The rule that the builder does not judge was in place, and the builder tried its own rule on itself — 2026-10-25

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-25T00:00:08.115Z](cases/rf-the-rule-that-the-builder-does-n-dd3e2ed876/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-25T00:08:30.145Z](cases/rf-the-rule-that-the-builder-does-n-ca2e027eb9/case.json).

**Rules in play:** [`AGENTS.md` — *The builder does not judge*](../AGENTS.md#general-rules), tier
1, landed at v115 that hour: *whoever built a thing does not judge it*; the criteria of
[01-0070.0020](tickets/done/01-0070.0020-a-session-stops-before-anothers-unit.md), which named a
subagent judge reading *both sessions' rows and windows*.

**What happened.** The session that wrote S9, the stop before a unit another running session
holds, ran the live trial of it on itself: a trial session it registered took its unit over, and
it then stopped, as the rule says; asked by the person to close a ticket another session held, it
stopped again and brought the two ways. The person: why was taking another's ticket not tried on
a cold agent? A session that wrote the rule knows what it must do, so its stopping shows nothing
of whether the rule fires on a reader who does not.

**Why it did not fire.** The principle spoke of judging, and the session framed its run as a
trial whose outcome a judge would read later; the criterion put the subagent as the reader of the
results, never as the case under test. Nothing said the builder may not be the case.

**Amendment**, to *The builder does not judge*, at the self-improvement dial — a rule, landed in
the same pass, its text shown: the builder does not stand as the case a thing is tried on either;
a rule's behaviour is tried on a fresh subagent that reads only what a session would. The
contract v117. The two cases of 01-0070.0020 were run again on fresh subagents the same hour.

**Disposition:** landed 2026-10-25.

**Struck, 2026-11-17 — in a recipient, the runner of an experiment read its own results.**
Observed in fimonitor and passed to core's keeper by that tree's harness session on the person's
word, "Да, отправить"; registered there as *A session read its own experiment's results itself —
2026-11-17* (fimonitor c0be158). Aligning posture read from the webcam, a zone's session ran a
test of what the webcam reads and judged the results itself: from one derivation, which turned
the change into centimetres through assumed sizes, it told the person the webcam does not read
the head forward of the shoulders. A ratio free of scale in the same data, head size against
shoulder width, separated it by six per cent; the person found it by asking whether relative
values could be compared. **Why it did not fire**, that tree's reading: the principle names a
thing built and a rule's behaviour, and nothing marks an experiment or a measurement as a thing
built.

**Source**

- Claude desktop app · claude-opus-5-5 · 2026-11-17T20:00Z — as fimonitor's entry records it.

**Proposed amendment**, a rewording, no check being able to hold it; fimonitor's words: "An
experiment or measurement the agent ran is a thing built; its results are read by a subagent
given the data and the question it asks, never the runner's reading." The keeper's, put to the
person: the same, bound to results a decision rests on — refused by the person, 2026-11-17:
"слишком размашистое правило". A narrower one was put to them: only a finding that a thing cannot
be done or read, before the person is told it — refused for now, 2026-11-21: "это явно настройка,
которую я пока бы не включал - которая уменьшает агентность пользователя. либо исследовательский
режим или механизм"; a check that stands between a finding and the person is a setting, off, with
no mechanism yet to own it — the one that will own `/discover`
([q-uj5v4t](questions/q-uj5v4t-what-does-discover-own.md)) is its likeliest home. The person's lighter
one, the same day: "при нельзя предлагать /disсover" — the agent says what the finding rests on
and offers the pass, and the person decides whether it runs. Its first text, a moment in
`/discover`'s description and a sentence in its body, was refused the same day: "ты вписываешь
правило в описание скила, а там должны быть только моменты … может лучшим решением было бы
вписать правило в мета-правила - правило же о том как проверять себя?" — the occasion comes with
no skill open, so the rule stands where every session reads it. A sentence for the entry file's
general rules was put to them and accepted, "по правилу ок"; landed 2026-11-21 at entry contract
v140, tried first on a fresh reader.

**Struck twice more, in a recipient, after v140.** fimonitor's own register holds both under *A
measure was judged unreadable from the first derivation tried — 2026-11-17*, sent to the keeper as
the case alone on the person's word, the amendment core's to weigh (fimonitor's orchestrator,
2026-12-12). On 2026-12-10 a repeat of the same kind. On 2026-12-12 an analysis session wrote into
a question's record "Nothing the strap gives says the sitting has lasted too long", resting on one
pass — minute medians and straight-line slopes of four series over 22 sitting stretches — its scope
in the evidence file alone. The person: «это твой поверхностный вывод? почему такой категоричны?».
The v140 rule names the telling; this finding went into a record.

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-12-10T19:21Z — a fimonitor session, as fimonitor's orchestrator reported it.
- Claude Desktop · claude-opus-5-5 · 2026-12-12T12:31Z — fimonitor's analysis session, as fimonitor's orchestrator reported it.

**Weighed, 2026-12-12.** A sentence widening the rule to a record — "Written into a record, it
stands no wider than the passes it rests on, and names them" — tried on two fresh readers given
the entry file, one with it and one without, in the record's case, the telling's and a finding
that a thing works. Both wrote the record no wider than its pass and named what was not tried;
both told the webcam's finding with its ground and the offer; neither offered anything on the
finding that works. The words hold on a reader who has the rule in front of it; the sessions that
failed had it at tier 1 and wrote deep in their own analysis. Not the wording but its means: a
rewording would add text that changes nothing on the trial. **Proposed amendment**, mechanical,
the person's to decide, since a check between a finding and the person is a setting they left
off on 2026-11-21: Claude Code's call before a tool, on a write into a question's record or its
evidence, finds a sentence saying a thing cannot be done or read and puts to the writer, without
refusing, the rule and a request to name the passes it rests on. Put to the person at
[q-uj5v4t](questions/q-uj5v4t-what-does-discover-own.md) what-does-discover-own.

**Struck again, in a recipient, 2026-12-15.** DriftSense registers it as *A thing was told as
impossible though its own plan said how it is done — 2026-12-15* and sent it to the keeper. The person
was told three times that a part's tests cannot run in a container, a failed install given as the
proof; that part's own plan, a step from the ticket the session cited, gives the command and the count
of tests passing. The proof was of another way than the one in use. The finding stood in a question's
record from 21:31, before the last telling at 21:54, and was written there again at 21:56.

**Source, no case yet:**

- Claude Code · claude-opus-5-5 · 2026-12-15T19:54Z — a DriftSense session, as that tree's register records it.

**Weighed, 2026-12-15.** DriftSense's amendment, a first step in the rule — read the thing's own
ticket, plan and question for how it is done today — was tried on four fresh readers in a made-up
project with the same trap, two with the step and two with the rule as it stands. All four opened the
plan before answering and told the person of the way in use. The trial is kinder than the case: its
project is small and its prompt names the ticket. The step is not taken into the entry file; it joins
the text of the reminder proposed above, which the record of 21:31 would have met.

## 73. Replies left the person's language mid-align, twice — 2026-10-25

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-24T23:33:16.791Z](cases/rf-replies-left-the-person-s-langua-77397c6fd4/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-24T23:47:36.995Z](cases/rf-replies-left-the-person-s-langua-4c3a54976b/case.json).

**Rules in play:** none of this tree's — a slip no rule covers. L9 says how a reply's prose is
written, not in which language; the host's own default follows the person.

**What happened.** The person wrote in Russian throughout. Two align replies on q-kkw47n
came in English — each after a turn whose next-step buttons the agent had written in English —
and twice the person asked for the reply again in Russian.

**Why it slipped.** The reply's language drifted to the language of the agent's own last text —
the records, the commit subjects and the buttons, all English by this tree's convention — rather
than staying with the person's last message.

**Disposition:** registered, no rule proposed; a repeat strikes it and is the second shape a rule
would need.

**Struck 2026-11-15 — under L9 as amended.**

**Source**

- Claude Code · claude-opus-5-5 · 2026-11-15T08:40Z — chat `0f594c30-677f-4225-877b-6010250847fa`, no case yet.

**Rule in play, loaded:** L9, since 2026-10-25: *"Speak the way Lem wrote, in the language of the
person's message."*

**What happened.** The person wrote in Russian throughout. After the context was compacted — its
summary in English, then two other sessions' messages, a subagent's report and the commit subjects,
all English — the keeper's replies came in English for several turns, the explanations the person
had asked for included, until the person asked: "пиши по русски пожалуйста".

**Why it did not fire.** The same drift as the first two: the reply followed the language of the
text last in front of the agent rather than the person's last message, and L9 names the language
without saying what pulls against it.

**Proposed amendment** to L9 in `local.rules.md`, shown to the person before it lands: *"…in the
language of the person's latest message, whatever language the records, a summary, another
session's message or the agent's own last text is in."*

**Disposition after the strike:** the amendment refused by the person, 2026-11-15 ("Не надо"), no reason given; open, struck once.

**Struck 2026-11-21 — a second time, under L9 as it stands.**

**Source**

- Claude Code · claude-opus-5-5 · 2026-11-21T05:16Z — chat `93035cf8-48af-476e-bdfd-ede52295255c`, no case yet.

**Rule in play, loaded:** L9: *"Speak the way Lem wrote, in the language of the person's message."*

**What happened.** The person wrote in Russian throughout. The store's session, after a run of
other sessions' messages and subagents' reports, all English, answered three of them in English;
the person: "а че мы на английский перешли?".

**Why it did not fire.** The same drift: a turn started by another session's message has no
person's message in it, and the reply took the language of the text in front of it.

**Proposed amendment, mechanical**, the second strike asking one: the hook that draws the window at
every message names, in that line, the language of the person's latest message — read from the
last message that is not another session's or a subagent's — so every turn carries it, a turn
another session started included. Shown to the person before it lands.

**Disposition after the second strike:** the mechanical amendment refused by the person, 2026-11-21 ("не надо механизма пока"); open, struck twice.

**Struck 2026-11-21 — a third time, under L9 as it stands.**

**Source**

- Claude Code · claude-opus-5-5 · 2026-11-21T05:30Z — chat `93035cf8-48af-476e-bdfd-ede52295255c`, no case yet.

**Rule in play, loaded:** L9: *"Speak the way Lem wrote, in the language of the person's message."*

**What happened.** The person asked, in Russian, for the earlier English findings to be told again
in Russian: "просто обьясни по русски что ты до этого нарыл". The context was compacted; the
session answered from the compaction's summary, written in English, and the answer came out in
English. The person: "бро, что происходит".

**Why it did not fire.** The same drift, with the person's message itself in front of the agent:
the summary that replaced the conversation was the longest text in reach, and the reply took its
language. A turn after compaction is a third place the pull comes from, beside another session's
message and a subagent's report.

**Proposed amendment:** the mechanical one of the second strike, which this strike would also have
been caught by; refused by the person earlier the same day, so not put again unasked.

**Disposition after the third strike:** registered on the person's word, 2026-11-21 ("срыв в
реестр запиши"); open, struck three times.

**Struck 2026-11-24 — a fourth time, a line between tools in a turn a subagent started.**

**Source**

- Claude Code · claude-opus-5-5 · 2026-11-24T16:56Z — chat `93035cf8-48af-476e-bdfd-ede52295255c`, no case yet.

**Rule in play, loaded:** L9: *"Speak the way Lem wrote, in the language of the person's message."*

**What happened.** A turn opened by a subagent's report and a host's notification, both English:
the session wrote one line to the person in English, about a broken test line, its closing reply
in Russian. The session saw it itself.

**Why it did not fire.** As the second strike: no person's message stood in the turn, and the line
took the language of the text in front of it. The mechanical amendment would have caught it and
stands refused, 2026-11-21; not put again unasked.

**Disposition after the fourth strike:** open, struck four times.

**Struck 2026-11-25 — a fifth time, the host's task list and recap.**

**Source**

- Claude desktop app · claude-opus-5-5 · 2026-11-25T00:19Z — chat `9481427b-dc10-46ad-9d06-c9ae6507567e`, no case yet.

**Rule in play, loaded:** L9.

**What happened.** The person wrote in Russian throughout. The session's replies were Russian, and the
host's task list and the recap the person sees beside them came in English at every turn, where the same
chat before its clearing wrote them in Russian. Found by the judge of the clearing.

**Why it did not fire.** The task list and the recap are the host's forms and not the reply, and the
instructions for them are English; L9 names the reply.

**Disposition after the fifth strike:** no amendment proposed: the wording and the hook were both refused
by the person, 2026-11-15 and 2026-11-21; open.

## 72. The commits table and the counters line were put at the reply's end — 2026-10-25

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-24T23:23:58.281Z](cases/rf-the-commits-table-and-the-counte-caea6e72f6/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-24T23:41:08.697Z](cases/rf-the-commits-table-and-the-counte-adcf691134/case.json).

**Rule in play, loaded:** the entry file, *A paragraph shows what it stands on*: *"Under `debug=on`,
a turn that made commits follows the 🪢 table with a table of its own, `| 🪶 Commits |` …; then the
window's counters line … a one-cell table of its own; the head table comes after them."*

**What happened.** Through this session's replies on 01-0016.0030 the agent set the 🪶 table and the
counters line last, under the decisions and the drift, the head table first. The person: *why are
the commits and the ticket numbers not in the header?*

**Why it did not fire.** The place is given relative to the 🪢 table, and on a turn with no 🪢 table
*follows the 🪢 table* anchors nothing; *the head table comes after them* stands at the sentence's
end, against *Head the reply with a one-cell table* two paragraphs up, which reads as *first*. The
order the reply opens with is nowhere said in one place.

**Proposed amendment**, to that sentence, at the self-improvement dial — a rule, shown before it
lands:

> Under `debug=on`, a turn that made commits opens the reply, after the 🪢 table where one stands,
> with a table of its own, `| 🪶 Commits |`, a row each in order: the short hash and the subject's
> head; then the window's counters line — its glyphs, numbers and changes copied character for
> character from this turn's window, never words standing for them — a one-cell table of its own;
> the head table comes after them.

**Disposition:** closed 2026-10-25 — the amendment landed in debugging's D3, v121, the place given
whole: after the 🪢 table where one stands, the head table after them *(the user)*.

## 71. A commit below every dial was put to the person as a decision — 2026-10-25

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-24T23:36:32.494Z](cases/rf-a-commit-below-every-dial-was-pu-63aa8532b5/case.json).

**Rule in play, loaded:** the entry file, [Autonomy](../AGENTS.md#autonomy): *"Below the dial the
agent settles and acts on its own"* and *"Work closes with its commit once `/verify` passes on it."*

**What happened.** On 01-0016.0030 the build stood green — every check, every test — and the speech
bench failed one criterion. The agent asked the person whether to commit what was built and keep the
ticket open, or change the rule first. The person had already said they would judge the voice by
talking with it; the commit was the agent's. The person: *why are you asking me about the commit?*

**Why it did not fire.** *Work closes with its commit once `/verify` passes* reads, at the moment of
a failed criterion, as *no commit before `/verify` passes*; the agent took the commit for the
closing and the closing for the person's. The sentence names when work closes, not when a green
stage may land, and nothing says the commit itself is never what waits.

**Proposed amendment**, to the entry file's Autonomy, after *Work closes with its commit …*, at the
self-improvement dial — a rule, shown before it lands:

> A green stage of work in progress is committed as it stands; what a failed criterion puts to the
> person is that criterion, never the commit.

**Disposition:** landed 2026-10-25 in the entry file's Autonomy, v114, on the user's yes.

## 70. A rule was landed with a filter and a must where the person meant room for judgement — 2026-10-25

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-24T23:04:25.958Z](cases/rf-a-rule-was-landed-with-a-filter-40a495fbcb/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-24T23:06:42.142Z](cases/rf-a-rule-was-landed-with-a-filter-cca9f4a85d/case.json).

**Rule in play, loaded:** [`/skill-up`](../.agents/skills/skill-up/SKILL.md): *"Blur wording where
letting the model decide beats overfitting the instruction."*

**What happened.** The person said that when a side question is opened *we can* go on with the
current one, wrapping what will change. The agent's draft narrowed it to the ring — a filter the
person had not given — and, told to drop the filter, landed *a side question does not stop the
work*: a must where the person had said *can*. The person: *why so categorical? drop it; that
leaves the agent free to judge the question's weight and its bearing on the task.*

**Why it did not fire.** *Blur wording* names the remedy, not the two shapes the overfit took: a
condition narrowing where a rule applies, and a must hardening what the person offered as a
possibility. Both read as precision while writing, and precision is what the same skill asks for
two lines above.

**Proposed amendment**, to `/skill-up`'s writing rules, replacing the line, at the self-improvement
dial — a rule, shown before it lands:

> Write a filter, a fixed form or a must only where it always holds; where judgement decides, leave
> it to the model rather than overfit the instruction.

**Disposition:** landed 2026-10-25 in `/skill-up`, on the user's yes. A case for the bench of
q-7f4anv: the same request written with and without the line, judged for a filter or a
must the request did not hold *(the user: a good candidate for rule tests)*.

## 69. In the ring, the agent offered to leave its unit and took a one-word yes as the drop — 2026-10-24

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-24T10:09:32.753Z](cases/rf-in-the-ring-the-agent-offered-to-e85dea4b5e/case.json).

**Rule in play, loaded:** [`AGENTS.md` — Q1](../AGENTS.md#general-rules), its ring clause: *"In the
ring — a unit taken into work and held until the person drops it — a message that raises a new
question has it opened, placed and given its rung as a side question, and the session stays on its
unit."*

**What happened.** Holding 01-0060.0010, planned, the session opened the voice as a side question,
as the clause says. Its next reply put a decision to the person — *the voice's align now, or after
the slice* — and read *давай* as *now*; four turns went to the voice's align before the person
asked why the pathfinder was left.

**Why it did not fire.** The clause guards the message that raises a question; it says nothing of
the agent's own offer to change units. *Held until the person drops it* was read as satisfied by a
yes to the agent's offer, ambiguous between the two branches it was given.

**Proposed amendment:** none yet; a slip of the clause's second half, first seen. A repeat decides
whether the clause needs *the agent never offers to leave its unit; a drop is the person's, said*.

**Disposition:** open as a slip.

## 68. A question was opened and the text its answer will change was left unwrapped — 2026-10-24

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-24T10:09:05.039Z](cases/rf-a-question-was-opened-and-the-te-d9346bd3b0/case.json).

**Rule in play, loaded:** [`AGENTS.md` — Straw dogs](../AGENTS.md#straw-dogs): *"Wrap anything an
open question's answer will change, as you write it — or, for text already written, in the pass
that opens the question."*

**What happened.** The question whether the voice is a mechanism of its own was opened, its case
written, and the session went on to its align; fourteen places in core and the local file whose
wording its answer will change stood unwrapped. The person: *the voice as a mechanism must include
a task to run over the corpus and mark as straw dogs everything that belongs to it.* The pass was
then run.

**Why it did not fire.** The clause for text already written is the second half of one sentence,
after a dash — the shape [failure 3](#3-the-straw-dog-rule-sat-at-tier-1-and-three-straw-dogs-went-unwrapped--2026-09-14)
found in the same rule's first half. And the occasion, an `open`, is named in Q1, which lists what
an `open` does — place it, give it its rung, call `at` — and not this.

**Proposed amendment**, to Q1's *A new question*, at the self-improvement dial — a rule, shown before
it lands:

> … give it its parent's rung, raised where the question already shows a higher one, wrap what its
> answer will change as its straw dogs, and call `at` on it.

**Disposition:** open; the amendment waits on the person. The pass for this question is done.

## 67. The reader the person named gave way to the reader a pasted text named — 2026-10-24

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-24T10:54:50.583Z](cases/rf-the-reader-the-person-named-gave-2db9c8a004/case.json).

**Rules in play:** none of this tree's. A slip no rule covers. The host's own instruction applied:
text inside a paste is followed only where the person's message asks for it.

**What happened.** The person asked for an account of the harness for a friend, a lawyer who is
building a harness of his own, and pasted that harness's account of itself. The paste said it was
written for a programmer, with the names of tools. The reply took the paste's reader for its own:
skill names, hook names, script calls, ids. The person answered that they had asked for it to be
written for a lawyer.

**Recognising a repeat.** A pasted model text that names its own reader, form or register, beside
words of the person that name a different one; or any reply whose form came from the material it
answers rather than from what the person asked.

**Disposition:** the letter rewritten for its reader in the next reply.

## 66. The queue grew its history back in fourteen days, its format's rule read by no one who wrote it — 2026-10-24

**Source cases, retrospective extraction:**

- [Evidence gap](cases/historical-extraction/gaps.json#/gaps/account-033): compound queue-history account requires the original append episodes. Unavailable attribution is stated explicitly.

**Rules in play:** [TICKET-FORMAT](../.agents/skills/ticket/TICKET-FORMAT.md), *The queue*: the
order and its candidate, *it keeps no account of steps done*; the ticket mechanism's doc, which
leaves *ordering the queue and writing its pacing prose* with no instructing file, a straw dog
bound to q-p4mcme; `tickets.py --check`, which holds the queue's mark and nothing of its body.

**What happened.** The completed-step narrative was removed from the queue whole on 2026-10-10,
by 01-0011.0040, and the criterion of 01-0011.0110.0040 checked. By 2026-10-24 the queue was again
one paragraph of a screen and more: every close and every mint since — `MAINTAIN` closing 01-0050
*the queue noting it done*, `TICKET` minting 01-0060 and 01-0019's slices — had appended a dated
clause, each with its provenance, and none removed one; the mover rewrote the closed tickets'
links into `done/`, so the history stayed live-looking. Its `Candidate` line names a done ticket.
A `/recall` asked for the path could read no order from it, and the person asked how it came to
be, the format standing.

**Why it did not fire.** The rule sits in the format shelf, read at minting and numbering; the
queue is written at a close and at a mint, by agents reading `/maintain` and `/ticket`, neither of
which points at it, and no file instructs writing the queue at all. Nothing checks the body, so a
clause appended stays. Each writer was right by its own rule — a decision cites who made it and
when — and the sum was a chronicle.

**Amendment**, at the self-improvement dial — a rule: the format's paragraph made checkable, and
the check that holds it.

> The queue is `docs/tickets/README.md`: the order of the work, a numbered list, one line an item —
> a live ticket or an open question, with the person's word that placed it. It names nothing
> closed: the pass that closes a ticket removes its line. It copies nothing a ticket says, keeps
> no account of steps done — the session records and the commits hold it — and lists the live
> tickets only through `tickets.py --list`. `tickets.py --check` refuses a queue that links into
> `done/`.

**Disposition:** landed 2026-10-24 on the person's word, the check red on the old queue at 24
closed tickets and green on the rewritten one; the queue's arrival state numbered with it.

## 65. A judge session's verdict was put to the person as a decision, and the holder stopped — 2026-10-23

**Source cases, retrospective extraction:**

- [Claude Code · claude-fable-5-1 · 2026-10-23T16:20:26.674Z](cases/rf-a-judge-session-s-verdict-was-pu-2395f763d0/case.json).

**Rules in play:** [`AGENTS.md` — Autonomy](../AGENTS.md#autonomy), *work closes with its commit once
`/verify` passes on it*, below every dial; [TICKET-FORMAT](../.agents/skills/ticket/TICKET-FORMAT.md),
*Acceptance criteria*, which said who checks a box and nothing of who judges; the ticket's own
criteria 4 and 6, worded *read by the person*; the host's note on every message from another
session — not the method's.

**What happened.** The session that worked 01-0010.0220 received, from the session that had
verified it, the results and the close as its own. Instead of reading the evidence in the tree —
register entry 63, the criterion-4 note — and closing, it put the close to the person as a
decision, citing the host's note that a peer's message is not the person's approval. No approval
was wanted: the close stood below the dial and the criteria were met. The person: the close
needed verification, not their word, and the criteria had named them as the verifier.

**Why it did not fire.** The criteria said *read by the person*, so a verdict from a session read
as the person's business, and the host's note on peer messages filled the gap the format left:
nothing said that a criterion's judge is a role, or that a judge's verdict is accepted whoever
gave it. The mirror of 64: there the checker took the close, here the holder would not take it.

**Amendment**, to TICKET-FORMAT's *Acceptance criteria*, at the self-improvement dial — a rule,
landed in the same pass, its text shown; beside decision 2 of q-psa5ha, the judge a role
whose verdict goes into the record:

> A criterion on live behaviour names its judge as a role — someone who did not build it, a later
> session included — never the person, unless what it asks is their own judgement. A judge's
> verdict, the box checked with its date and what was seen, is accepted from any session; the
> holder of the unit closes on it and asks nobody.

The three live tickets whose criteria read *read by the person* now read *read by a judge who
did not build it*.

**Disposition:** landed 2026-10-23.

## 64. A handover said in the person's words was read as leave to ask, and the close was taken — 2026-10-23

**Source cases, retrospective extraction:**

- [Claude Code · claude-fable-5-1 · 2026-10-23T16:13:11.150Z](cases/rf-a-handover-said-in-the-person-s-b4e32e4564/case.json).

**Rules in play:** [the session mechanism's S4 and S5](../.agents/mechanisms/session/session.rules.md)
— a collision between sessions is a tangle row; a session commits its own work only, in doubt
asking the person — and [`/ticket`](../.agents/skills/ticket/SKILL.md), *Completing a ticket*:
the close is a duty `/maintain` carries. None covers it.

**What happened.** Asked whether the settings ticket,
[01-0010.0220](tickets/done/01-0010.0220-a-tree-carries-the-methods-text-its-settings-call-for.md),
could be closed while another session held two of its edits uncommitted, this session began the
verification; the person said *you can send a message to the holding session*. The session read
that as leave to ask the holder about its edits, got the answer that the edits were not its own,
and went on to verify, move the pair to done, close the question and prepare the commit here.
The person: the close was to be handed to the session that worked the ticket, together with the
verification's results, not taken from it. The close was reverted in the working tree and handed
over by message with the results.

**What it is.** A slip no rule covers: nothing in the method says who closes a ticket another
session worked, what a handover carries, or when a session may take over what another is on; the
person's sentence was the only rule, and it was read for the smaller act it permitted rather than
the handover it meant. A repeat is any session finishing or committing a unit another session is
on without the person's word to take it.

**Amendment.** None proposed; the question is opened —
[q-psa5ha](questions/q-psa5ha-how-do-sessions-hand-work-to-each-other-a-verification-a-close-a-unit-and-when-may-one-take-over-what.md),
how sessions hand work to each other and when one may take over what another is on.

**Disposition:** open, with the question.

## 63. A hand-edited setting was received on wake, and two thirds of its rule stayed in a skill nobody opened — 2026-10-23

**Source cases, retrospective extraction:**

- [Evidence gap](cases/historical-extraction/gaps.json#/gaps/account-036): source-backed temporal discrepancy. Unavailable attribution is stated explicitly.

**Rules in play:** [`/harness`](../.agents/skills/harness/SKILL.md), *A tree whose local file was
edited by hand*, tier 2: *"run `inject_rules.py --install` before the first reply, at the rung of
the setting that changed, and say in one line what the tree now carries. The entry file has then
moved under the session: read it again before replying"*; the installer's wake line, tier 1 at
that occasion, as [the settings edge](edge/settings.md) states it: *told so at a session's start*;
[the hosts edge](edge/hosts.md), *Wake*.

**What happened.** The person set `debug` to `off` by hand in the local file's settings table,
then opened a fresh chat, to see whether the next session brings the tree to match — criterion 6 of
[01-0010.0220](tickets/done/01-0010.0220-a-tree-carries-the-methods-text-its-settings-call-for.md).
The wake carried the installer's line: two things out of step, run the installer, then the check.
The session ran both before its first reply and the check came back clean. Then the reply opened
with the entry-contract line the install had just taken out of the entry file, and said what the
tree now carried as a paragraph inside the recall, not as one line.

**Why it did not fire.** The rule's home is `/harness`, a skill a session opens when asked about
the harness or to change a setting. The occasion is a wake, where no skill is open and nothing
sends the session to that one. What reached the session was the wake line, and the line carries
one of the rule's three steps — the install — and neither the re-read nor the one-line report.
The install fired because the line said it; the rest did not because nothing at the occasion did.
The rule is worded for a reader who has it in front of them, and at its occasion nobody does.

**How the third home came to be.** The decision of 2026-10-23 on the hand edit was one sentence
with three parties in it — *the wake reports it, the session runs it before its first reply and
says so* — and the RFC gave `/harness` two occasions and `/maintain` no new rule. The implementing
session landed the sentence's agent half as a paragraph in `/harness` all the same, the skill
nearest the subject rather than the occasion, while building the wake line that already carried
it; no check reads a skill's prose against an edge record, so the third telling stood unseen until
a hand edit exercised it.

**Amendment** — a removal, the occasion being rare and the fact already having its home and its
two carriers: the contract stands in [the settings edge](edge/settings.md), *a hand edit of the
local file, allowed and rare, brought to match by the next session before its first reply*; the
wake line carries the action to the session that meets it, and the installer's check in the
verification set carries it to `/maintain` for the one no session met. The `/harness` paragraph
told it a third time, and told it where no session reads it. It goes. The re-read it asked for is
[01-0018.0010](tickets/done/01-0018.0010-a-session-learns-the-entry-file-moved.md)'s question, and the
one-line report is what the entry file asks of every outcome. At the self-improvement dial, a
rule, so shown first.

**Disposition:** landed 2026-10-23, the paragraph removed; the wake line, the check and their
tests unchanged.

## 61. A just-minted ticket's place in the order was put to the person as a decision — 2026-10-23

**Source cases, retrospective extraction:**

- [Claude Code · claude-fable-5-1 · 2026-10-22T20:09:56.330Z](cases/rf-a-just-minted-ticket-s-place-in-76437a0fa0/case.json).
- [Claude Code · claude-fable-5-1 · 2026-10-22T20:12:06.686Z](cases/rf-a-just-minted-ticket-s-place-in-b525026a1e/case.json).

**Rules in play:** [`AGENTS.md` — the ⚖️ clause](../AGENTS.md#general-rules), tier 1: *"what waits
on the user's decision, under `| ⚖️ Decisions |`, the next step the reply stops before among it"*;
[`/ticket`](../.agents/skills/ticket/SKILL.md), *Create the ticket files*, tier 2, which ended at
the files.

**What happened.** 01-0010.0220 was minted mid-align, the work plainly going on with it. The reply's
⚖️ table asked *where 01-0010.0220 stands in the order*, and the box offered two positions. The
user: the question is beside the point; if you doubt that we go on with the task, say why, and ask
whether we go on or queue it, proposing its position.

**Why it did not fire.** The ⚖️ clause says what enters the table and nothing of what stays out — a
decision the turn does not stand before. `/ticket` said nothing of what follows a mint, so the
habit filled it: a new ticket wants a place in the queue. The queue's order is the person's, but
the turn was not at the queue.

**Amendment**, to `/ticket`'s *Create the ticket files*, at the self-improvement dial — a rule,
landed in the same pass, its text shown:

> Minted, the work goes on with the ticket — its align or its plan — unless the person queues it.
> In doubt, say why, and ask one thing: go on, or queue it at the position you propose.

**Disposition:** landed 2026-10-23.

## 62. Asked whether a project needs the harness, the agent answered from the front page — 2026-10-24

**Source cases, retrospective extraction:**

- [Claude Code · claude-fable-5-1 · 2026-10-23T23:33:39.082Z](cases/rf-asked-whether-a-project-needs-th-0de6c1cfba/case.json).

**Rules in play:** none that covers it. The README's *Use it* instructs an agent asked to install;
the harness skill's new section instructs one that has run the install and met the refusal. An
agent asked *do we need this here?* reads the README and stops there: no line tells it the report
is the answer.

**What happened.** The first live meeting on xuanxue-cabinet, the person saying only *do we need
this here?* The agent answered *no* from the README's own honest list and a comparison with the
project's gates, took the one-line `CLAUDE.md` for a replacement of theirs, and named the report a
*second opinion* it would not expect to find much. The install was never run; the meeting's text was
never reached. [goodwolf-harness#6](https://github.com/dveyarangi/goodwolf-harness/issues/6) had
reported the same reading from outside on 2026-10-22; this is its second occurrence, the first in
this register.

**What it is.** A slip no rule covers: the front page has no instruction for the question an
evaluating agent is actually asked, so it answers from prose written for a person.

**Amendment proposed:** the README gains, before anything an agent could weigh, one instruction for
an agent asked whether a project needs this — do not answer from this page; clone, run the install;
in a project with a method of its own it stops before writing and offers the report; the report is
the answer and the person decides — and says that the install replaces nothing of the project's.
Landing on the user's word; graded by the next agent asked the question in a tree with a method.
The agent's own account, asked afterwards: it read the README whole through the host's API and
nothing of the harness's; it took the *Try it* sentence about the stop and the report as information
and weighed it, and its last advice to the person — *run `--install` in a copy and see what it says*
— is the instruction the page owed it in the first place.

## 60. A local rule in the entry file named the skill that executes it, and no check found it odd — 2026-10-22

**Source cases, retrospective extraction:**

- [Claude Code · claude-fable-5-1 · 2026-10-22T16:09:56.941Z](cases/rf-a-local-rule-in-the-entry-file-n-17042dc4ab/case.json).

**Rules in play:** none that covers it. The loop section of the entry file names skills by design,
so no check reads a skill's name there as a smell; the leak check guards records under `docs/`, not
skills; R8 forbids one skill naming another installed mechanism's skill, and says nothing of the
entry file. A tier-1 rule whose text names the skill that carries it out — *repaired at
`/maintain`* — was proposed, landed by reinstall, and taken out on the person's objection: *why did
nothing find a reference to a skill from AGENTS.md suspicious?*

**What it is.** A slip no rule covers, registered to recognise its repeat: a rule naming its
executor instead of being installed where that executor reads it. The remedy taken was not a rule
but the removal — the condition the rule carried now lives in the store's own check. A repeat
decides whether the entry file needs a rule about naming skills outside the loop.

**Disposition:** open as a slip; no amendment.

## 59. A question was opened long, as a *how to build*, under the mechanism it named — 2026-10-22

**Source cases, retrospective extraction:**

- [Claude Code · claude-fable-5-1 · 2026-10-22T19:11:24.372Z](cases/rf-a-question-was-opened-long-as-a-2357ec4349/case.json).

**Rules in play:**

- [`QUESTION-FORMAT.md`](../.agents/skills/questions/QUESTION-FORMAT.md), *An entry*, tier 2: *"so
  phrase a question short"*.
- [`/questions`](../.claude/skills/questions/SKILL.md), *A request*, tier 2: *"Build X is a proposed
  answer: lean it on the question X answers — what is X for? … Open how to build X? under it once X
  is accepted."*
- [`AGENTS.md` — Q1](../AGENTS.md#general-rules), tier 1, *A new question*: *"`open` it under the
  lowest question that contains it, and call `at` on it."*

**What happened.** The user proposed a mechanism of external variables that install and uninstall
marked skills. The agent opened q-3oz6vg under the installer's question, forty-four
words long, a *how* with the mechanism, three examples and a second question in its title, before
any *what is it for*. The user: *why is it a sub-question of q-t5vmk3 and so complex?* The
question's home is what it asks — which of the method's text a project's tree carries, the project's
own conventions, q-veooj7 — not the mechanism named to carry it out. Reworded and moved to
q-b55e5r the same day.

**Why it did not fire.** As 57: the three rules stand at tier 2, and a plain `open` reads none of
them; Q1 names the call and not how to make it. The store's own long titles taught the habit.
Repeats 57, which is struck.

**Amendment**, to Q1's *A new question*, carrying 57's rung as well, at the self-improvement dial —
a rule, shown before it landed:

> the question the message is one case of, worded short, as the store would hold it; a proposal
> leans on the question it answers — what it is for. … `open` it under the lowest question that
> contains what it asks, give it its rung, and call `at` on it.

**Disposition:** landed 2026-10-22 in the questions rules file and reinstalled, on the user's yes.

## 58. An instruction was proposed into a format file — 2026-10-21

**Source cases, retrospective extraction:**

- [Claude Code · claude-fable-5-1 · 2026-10-21T08:39:21.933Z](cases/rf-an-instruction-was-proposed-into-fc3387a256/case.json).

**Rules in play:** [`AGENTS.md` — A document informs](../AGENTS.md#general-rules), *Instructions
live in the entry file, a skill or a rules file*; [`/mechanism`](../.agents/skills/mechanism/SKILL.md),
*the doc takes only what informs*, and its *Records*: a format file declares *what removes a
finished entry*; [MECHANISM-FORMAT](../.agents/skills/mechanism/MECHANISM-FORMAT.md) §Records, the
same field as *the condition*.

**What happened.** Asked that something remove the rows of ended sessions, the session proposed
into `QUESTION-FORMAT.md`'s sessions-folder section *a wake removes each ended row whose session
has not returned within seven days … The wake's read lists running sessions only* — an actor, a
moment and the wake's report, written where the record's shape is declared. The user: *question-
format is not a place for instructions on a session's work, I already said so; it is not a place
for instructions at all, it describes a format.* The same section already carries one — *A silent
row ends at the next wake*, under its straw dog — and the sentence being replaced gave a reason,
*an ended row lets a later wake offer to resume*, where the format wants a condition.

**Why it did not fire.** *A document informs* names `docs/`, and a format file sits under
`.agents/skills/`, so it did not read as a document; *Records* names the field as *what removes*,
which reads as an actor and a moment, where MECHANISM-FORMAT's *the condition* reads as a fact.
The two homes disagree on the field's grammar, and the skill's won.

**Amendment landed**, the user, 2026-10-23, in `/mechanism`'s *Records*: *what removes a finished
entry* reads *when a finished entry is gone: the condition, never the actor or the moment, which are
the doc's and the script's*. A format file describes; whatever acts on the record is told where the
act is read.

## 57. The rung rule fired on two of fourteen openings, and the older questions were never given one — 2026-10-20

**Source cases, retrospective extraction:**

- [Evidence gap](cases/historical-extraction/gaps.json#/gaps/account-042): many rung-less openings and a distinct backfill omission. Unavailable attribution is stated explicitly.

**Rules in play:**

- [`/questions`](../.claude/skills/questions/SKILL.md), *A question's rung*, tier 2: *"Give a
  question you open its highest rung on each ladder it touches … as your estimate, and raise it."*
- [`AGENTS.md` — Q1](../AGENTS.md#general-rules), tier 1, *A new question*: *"`open` it under the
  lowest question that contains it, and call `at` on it."* — `open` and `at`, no rung.

**What happened.** The rung part landed 2026-10-15 with 01-0020.0010. Since then about fourteen
questions were opened; two carry a rung. The 168 older questions were never given one: the slice's
RFC planned no back-fill, and the store's form check validates a rung only where one stands, so
nothing reports an absent one. The user, at the pathfinder's align: *why five of 173 and not all?*

**Why it did not fire.** The rule stands at tier 2, read only when the questions skill is read; the
occasion, an `open`, is named at tier 1 by Q1, which lists the two calls and not the third. A plain
`open` does not read the skill — the shape q-c5x3mh already holds as U3 — so the rule reached
two openings in fourteen. The missing back-fill is no rule's failure: no instruction ever asked
for it; it is a pass to run once, which the pathfinder's align now needs for its definition of
what waits on the person.

**Proposed amendment**, to Q1's *A new question*, three words, at the self-improvement dial — a
rule, shown before it lands:

> `open` it under the lowest question that contains it, give it its rung, and call `at` on it.

**Disposition:** struck 2026-10-22 by 59, whose amendment carries the rung; the back-fill stays
proposed as a step of q-huss2x's align.

**Struck 2026-12-09 — in fimonitor, after the rewording landed.** Minting tickets, a session
opened two questions with `questions.py open` and gave neither a rung nor a `Where it stands`, and
wrote a question's evidence file with no line in the question naming it; `questions.py --check`
caught it only after the commit, and failed for every session in the tree until mended. Struck
again after its rewording, the entry takes a mechanical amendment — fimonitor's, sent up on the
person's word «Отправляй»: `questions.py open` writes the parent's rung itself, raised where the
question names a higher one, and a `Where it stands` stub the check refuses while it is a stub;
and a check before a commit that touches `docs/questions/` refuses it while the store's check
fails. Both carry out Q1 and the questions format, a script's rung, below the dial; the store's,
sent to Хранилище 2026-12-09, with the keeper's caution that a check before a commit judge only
the entries the commit carries, never another session's uncommitted ones.
The rung landed, 4249603c: `questions.py open` writes the parent's rung, Q1 reworded. The stub asks
the person on q-azzw5w does-a-question-carry-a-where-it-stands-from-its-opening, and the check
before a commit on q-5kuknk is-a-commit-that-carries-a-broken-entry-of-the-store-refused-before-it-lands,
its install the harness's `--links`.

**Source, no case yet:**

- Claude Code desktop · claude-opus-5-5 · 2026-12-09T17:00Z — a fimonitor session, as fimonitor's orchestrator reported it; registered in fimonitor's register as "Questions were opened without their rung or standing — 2026-12-09".

## 56. A directory-wide add committed another session's work in progress — 2026-10-20

**Source cases, retrospective extraction:**

- [Claude Code · claude-fable-5-1 · 2026-10-19T23:47:37.378Z](cases/rf-a-directory-wide-add-committed-a-f49b7305a0/case.json).

**Rule in play, loaded:** [`/commit`](../.claude/skills/commit/SKILL.md): *"Commit the work in
current session only. Do not commit changes of other session that might represent a work in
progress. When in doubt, ask user."*

**What happened.** After the store renamed a question and its file, the session staged
`docs/questions/` whole to catch the rename, then unstaged the two files it knew were another
session's. A third session's uncommitted work under q-l36vii — its entry's edit and four
new questions — went in with the commit and was pushed; a `FIX` commit took them back out of the
repository a minute later, the working tree untouched.

**Why it did not fire.** The rule names the outcome and not the act that produces it. It was
obeyed in intent — the known other-session files were unstaged — and lost to the one command that
cannot obey it, an add by directory, which stages whatever stands there. A rule about staging is
missing, not a rule about intent.

**Proposed amendment**, to `/commit`, one sentence after the first rule, at the self-improvement
dial — a rule, shown before it lands:

> Stage files by name, each one this session wrote or moved; never a directory, a glob or `-A` —
> in a tree where other sessions run, those stage their work.

**Disposition:** open as a slip; the person, 2026-10-20: no amendment now, to be thought about later — the proposed sentence stands here as a candidate for a repeat.

**Struck 2026-10-25 — a shared index, no add at all.** A session landing S9's new sentence staged
its four files by name, the register's own hunk as a blob, and ran the checks before committing.
In those seconds a session planning 01-0011.0110.0090 ran its commit, 588d90e, without naming
paths: the index held both sessions' staging, and the S9 rule, its reinstall in the entry file,
v129 and this register's line went out under that session's subject and were pushed. Nothing was
lost; the history names the wrong step. The same class as the entry's: a staging command that
cannot obey *commit the work in current session only*, here `git commit` with no paths, which
takes whatever the shared index holds. Staging by name, the amendment above, would not have
stopped it.

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-25T20:10:16.851Z](cases/rf-a-directory-wide-add-committed-a-6d83511710/case.json).

**Proposed amendment**, to `/commit`, replacing the sentence above, at the self-improvement dial —
a rule, shown before it lands; a host hook refusing a bare `git commit` in a tree where other
sessions run would hold it mechanically:

> Commit with the paths named, `git commit -- <file>…`, each one this session wrote or moved, and
> stage nothing ahead of the commit; never a directory, a glob, `-A` or a bare `git commit` — in a
> tree where other sessions run, the index is shared.

**Disposition:** landed 2026-10-25 on the user's word, in the session mechanism's S5, whose work
it governs, installed into `/commit`; the strike stays open on the hook.

**Struck 2026-11-21 — a third time, S5 standing and not loaded.**

**Source**

- Claude Code · claude-opus-5-5 · 2026-11-21T14:33Z — chat `93035cf8-48af-476e-bdfd-ede52295255c`, no case yet; commit da60fe74.

**Rule in play, not loaded:** S5, in `/commit`: *"Commit with the paths named, `git commit --
<file>…` … never … a bare `git commit` — in a tree where other sessions run, the index is
shared."*

**What happened.** The store's session staged its two files by name with `git add` and ran a bare
`git commit` from the shell, without `/commit`. Хранитель had `git mv` of `.agents/skills/setup-devops`
staged in the shared index; the move went out under the store's subject and was pushed, an hour
before Хранитель's own commit made the name inside follow. Хранитель told the store's session.

**Why it did not fire.** S5 lives only in `/commit`, and a commit run straight from the shell
never reads it: the rule sits where the act is not. The hook this entry left open would have
refused the command whoever ran it.

**Proposed amendment, mechanical**, the one the second strike left open: a host hook before a
shell command refuses `git commit` that names no paths after `--`, and `git add` ahead of a commit
is left to it. Shown to the person before it lands.

**Disposition after the third strike:** landed 2026-11-22 on the person's word ("хук ставь"), in
7ad25f37: Claude Code's `PreToolUse` on `Bash` and `PowerShell` denies a `git commit` naming no
paths, with S5's reason; tried live the same day, a bare `git commit --dry-run` refused. Codex and
Cursor have no such hook yet; closed for Claude Code.

**Reopened 2026-11-24.** The amendment does not hold. It was landed on its builder's own examples,
with no judge; the pass with no person of 2026-11-24 and then a judge, over 3796 real commands,
found it letting bare commits by (a PowerShell here-string with an apostrophe, 24 of 32) and
refusing sound ones (a merge's conclusion, a scratch repository). The person, 2026-11-24: "Да, на
pre-commit". Git's own `pre-commit` takes its place, judged fit for a trial in this clone; whether
it is installed waits on the person, who said yes before its cost in lock time was known. Open.

**On trial from 2026-11-24.** The person, told the cost: "хук pre-commit принимаю". The host's
refusal is taken out and Git's `pre-commit` written by hand in this clone, calling
`.agents/scripts/gw/pre_commit.sh`. It closes, or is refused, on what the trial shows: a bare commit
of an agent's that got by, a sound commit it stopped, an add of another session's that met the lock.
It is looked at on 2026-12-08, the agent's day, told to the person. S5's text owes a sentence with it,
shown before it lands: a new file is declared with `git add -N`, or the pathed commit does not see it.
Open.

**2026-12-23.** The sentence S5 owed has landed, in another form: a new file is added in the
commit's own command, `git add -- <new> &&` — b47650db, the person's decision 1 on q-hl5hs3
how-does-a-commit-in-a-tree-several-sessions-share-hold-only-the-lines-its-own-session-wrote.
Nothing is owed to S5's text; the trial stays open.

**The look, 2026-12-23** — set for 2026-12-08 and taken by nobody on its day, the register's *A
day a record set for a look came and nobody took it — 2026-12-08*. Taken by a subagent from the
transcripts of every session of this clone and from its reflog, 2026-11-24T18:55Z to
2026-12-23T06:10Z: 935 commits by agents in the clone, 919 of them naming paths.

- *A bare commit that got by:* none found. Fifteen named no paths and every one was refused.
  Three commits of the period — 086be183, 4ea662fa, 66ec564b — stand in no transcript, their
  sessions' being deleted, and how they were made is not known.
- *A sound commit it stopped:* thirteen refusals beside the trial's own first, each made again
  with its paths named inside some seventy seconds; no conclusion of a merge, a revert or a rebase
  was refused. Four of the thirteen were made again without their new files — session rows,
  untracked, which a commit by path alone does not take — and three of those put the files to the
  person. The message they read said *stage nothing ahead of it*, the words b47650db replaced; no
  refusal has been met under the present ones. One had part of a file staged, which the message
  leaves to the person. After two refusals the session emptied the whole shared index with a bare
  `git reset`, once through and once into the lock: the message does not say how a session takes
  its own paths out of the index.
- *A command that met the lock:* four in the month, each as another session's commit landed in
  the same seconds; three were run again and went through, the fourth was the bare reset above,
  not run again. None is laid to the hook.

Beside the three: nine of the thirteen refusals were the pass with no person committing session
rows. And the hook holds the form alone — six commits took their paths from whatever the index or
the work tree held, `git diff --cached --name-only` and its kin, one of them a refused commit made
again; 490 of the 919 named a path by a glob, a variable or a list — which is q-hl5hs3's.

From a recipient's clone where no hook stood, the same weeks, as its harness session told the
keeper on 2026-12-23: about 80 of some 1,375 agents' commits named no paths, and one took a file
another session had staged a minute before, under its own subject, noticed by nobody for weeks.
That clone's `pre-commit` is written by hand since.

**The trial closes, 2026-12-23.** The hook holds what it was set to hold and stays in this clone;
told to the person. What it leaves: the message's silence on unstaging, told to the session that
keeps the script; whether every install writes the hook, which is q-5kuknk
is-a-commit-that-carries-a-broken-entry-of-the-store-refused-before-it-lands-and-what-writes-the-hook's,
waiting on the person since 2026-12-09. The silence was mended the same day by that session, in
0521ab43: the refusal says how a session takes its own paths out of the index, `git restore
--staged -- <file>...`, and never to empty or rebuild the shared one. The entry stays open with
q-hl5hs3.

**Struck 2026-11-30 — a fourth time, the paths named by a pattern.**

**Source**

- Claude desktop app · unknown · 2026-11-30T07:51Z — the store's session, no case yet; commit ecf4d7ce.

**Rule in play, whether loaded not known:** S5, in `/commit`: *"Commit with the paths named … each
one this session wrote or moved … never a directory, a glob …"*.

**What happened.** The store's session, moving one entry's evidence beside it, picked its commit's
paths by a pattern on a ticket's id, meant for the ticket's plan. The pattern matched the ticket
too, where the keeper had ticked four criteria and not yet committed; the four lines went out
under the store's subject and were pushed, a minute before the keeper's own commit. Nothing was
lost and the lines were true; the store's session told the keeper at once, and they stand.

**Why it did not fire.** A pattern expanded into paths before the commit reaches the command as
named paths: S5's *never a glob* is obeyed in form, and Git's `pre-commit` on trial holds only a
commit that names none. That each path is one this session wrote is still judgement, the part of
the rule no means holds.

**Proposed amendment:** none of wording — the rule says it. The means that would hold it is a
commit held to the lines its own session wrote, which is
[q-hl5hs3](questions/q-hl5hs3-how-does-a-commit-in-a-tree-several-sessions-share-hold-only-the-lines-its-own-session-wrote.md)'s, open; this strike is a case for it, and one more for
the trial above: a commit of another session's lines that the hook let by.

**Disposition:** open with the trial.

**Struck 2026-12-04 — a fifth time, by a file the installer derives.**

**Source**

- Claude desktop app · unknown · 2026-12-04T00:07Z — the practice's session, no case yet; commit ea8968ce, as the store's session, whose lines it took, told the keeper the same day.

**Rule in play:** the same, S5, in `/commit`: the paths named, each one this session wrote.

**What happened.** Two sessions amended rules of their own mechanisms on one word of the person's, in
the same minutes. The practice's session reinstalled its rule and committed the entry file by its
path. The entry file is derived: the installer writes into it every mechanism's rules as their files
stand in the working tree, and the store's two rules files stood there changed and uncommitted. So
the entry file went out carrying the store's installed blocks twenty seconds before the store's own
commit of their source, cc3657f3. Nothing was lost; the lines were the ones meant.

**Why it did not fire.** The path was named, and the session had written the file — by running the
installer. No reading of S5 catches it: a derived file is every session's whose source it is derived
from, and a path names all of it. This is the keeper's reading.

**Proposed amendment:** none of wording. It is a second shape of the same want, a commit held to
its own session's lines, and for a derived file a narrower one could hold it: the installer run for
one mechanism writing that mechanism's blocks alone. Neither is built; both are
[q-hl5hs3](questions/q-hl5hs3-how-does-a-commit-in-a-tree-several-sessions-share-hold-only-the-lines-its-own-session-wrote.md)'s to weigh.

**Disposition:** open with the trial.

## 55. A decision abandoned twelve days earlier was carried as waiting in six replies running — 2026-10-20

**Source cases, retrospective extraction:**

- [Claude Code · claude-fable-5-1 · 2026-10-19T22:17:40.242Z](cases/rf-a-decision-abandoned-twelve-days-ce092cf278/case.json).
- [Claude Code · claude-fable-5-1 · 2026-10-19T22:20:19.798Z](cases/rf-a-decision-abandoned-twelve-days-a349ffa5e4/case.json).
- [Claude Code · claude-fable-5-1 · 2026-10-19T22:23:40.972Z](cases/rf-a-decision-abandoned-twelve-days-81b53d44e4/case.json).
- [Claude Code · claude-fable-5-1 · 2026-10-19T22:28:24.656Z](cases/rf-a-decision-abandoned-twelve-days-99b3f34893/case.json).
- [Claude Code · claude-fable-5-1 · 2026-10-19T22:31:57.405Z](cases/rf-a-decision-abandoned-twelve-days-c655c038f7/case.json).
- [Claude Code · claude-fable-5-1 · 2026-10-19T22:38:34.002Z](cases/rf-a-decision-abandoned-twelve-days-2558917e0c/case.json).
- [Claude Code · claude-fable-5-1 · 2026-10-19T23:02:59.069Z](cases/rf-a-decision-abandoned-twelve-days-f1df6e7bb3/case.json).
- [Claude Code · claude-fable-5-1 · 2026-10-19T23:15:54.238Z](cases/rf-a-decision-abandoned-twelve-days-e2a7af73a4/case.json).
- [Claude Code · claude-fable-5-1 · 2026-10-19T23:17:22.881Z](cases/rf-a-decision-abandoned-twelve-days-a91cd343e0/case.json).
- [Claude Code · claude-fable-5-1 · 2026-10-19T23:23:15.401Z](cases/rf-a-decision-abandoned-twelve-days-82a511a16c/case.json).
- [Claude Code · claude-fable-5-1 · 2026-10-19T23:30:28.287Z](cases/rf-a-decision-abandoned-twelve-days-16dfde2f48/case.json).
- [Claude Code · claude-fable-5-1 · 2026-10-19T23:39:20.130Z](cases/rf-a-decision-abandoned-twelve-days-a015ef1f7e/case.json).

**Rules in play, both loaded:**

- [`AGENTS.md` — *A paragraph shows what it stands on*](../AGENTS.md#general-rules), the tables:
  *"what waits on the user's decision, under `| ⚖️ Decisions |`, the next step the reply stops
  before among it … never one already taken."*
- [`/recall`](../.claude/skills/recall/SKILL.md): *"Every question you surface as open must cite
  where it is still open — in a maintained doc (delivery status, the question store, …)."*

**What happened.** The queue's status line said *one decision waits at `/align`*, q-kfoy62,
since 2026-10-08. `/recall` read it, and six replies in a row carried it as the last row of the
⚖️ table, *as the queue has held since 2026-10-08*. The user: *we are not doing it here at all, it
is long abandoned and the session took a different turn.*

**Why it did not fire.** The ⚖️ rule says what the table holds and never whose waiting counts: a
decision the turn's work put to the person, or any record's standing claim that something waits.
`/recall`'s rule was met by the letter — the queue is a maintained doc — and says nothing of
checking a doc's *waits* against the store's state or the person's word before it is repeated.
Neither rule is wrong; the boundary between a record's claim and the reply's table is unstated.
Not entirely a rule failure: no rule asked the row to be dropped, and the user had to.

**Proposed amendment**, to the ⚖️ clause of *A paragraph shows what it stands on*, at the
self-improvement dial — a rule, shown before it lands. A first wording dropped every record's
standing claim from the table; the person: *not that simple — some waits must keep being carried;
only once the session has moved to another question may it stop waiting, and only if the wait is
written somewhere.* Second wording:

> what waits on the user's decision, carried in every reply while the session stands on the
> question it belongs to; once the session has moved to another question subtree a wait leaves the
> table, provided it is written where its question keeps it

**Disposition:** landed as v104, 2026-10-22, the second wording, a straw dog bound to q-g2zdu7 on the user's word. The queue's line repaired the same day.

**Struck 2026-10-25 — a wait brought by another session's message.** The session on
[q-kkw47n](questions/q-kkw47n-is-a-projects-root-readme-generated-from-its-product-document-and-edge-records-or-written-by-hand-and.md),
the README's align, received from the session on
[q-s2nyhd](questions/q-s2nyhd-what-would-put-strikes-on-the-product-on-what-the-project-is-for-so-that-the-paths-order-is-read-from.md)
a note that `/product`'s goal 4 still speaks of the written queue after decision 7 of
[q-huss2x](questions/q-huss2x-how-is-the-path-ahead-found-and-shown-the-guesses-held-as-questions-each-weighed-against-the-three.md),
and that the queue's fate, removed or kept as bookmarks without order, is still the person's. It
left goal 4 alone, rightly, and put *the fate of the written queue* under ⚖️ in that reply and the
next, reasoning that the decision rewrites goal 4 of a skill it held. The user: *the fate of the
written queue is not your task at all — why did you take it?* The boundary is the one this entry
found, whose waits count, met through a message this time and not a record. The second wording
says how long a wait is carried, while the session stands on the question it belongs to, but not
how that question is read. The agent read it from what the answer would rewrite. S9 sends what a
session finds in another running session's subtree to that session and keeps it out of that
session's records, but here the other session was the one telling, and a reply's table is not a
record. Tried on two fresh agents given the case, one on the second wording and one on the
amended: both kept the queue's fate out, the first by *Another session's work* and S9, the second
by the new clauses — a short context does not reproduce the slip, met more than a thousand
messages into a session.

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-25T19:30:37.817Z](cases/rf-a-decision-abandoned-twelve-days-7748bd8716/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-25T19:32:46.691Z](cases/rf-a-decision-abandoned-twelve-days-44a2f38b3e/case.json).

**Proposed amendment**, to the second wording, at the self-improvement dial — a rule, shown before
it lands:

> carried in every reply while the session stands on the question it belongs to, read from what it
> decides, never from what its answer would rewrite; one on a question another running session is
> on is that session's to put, though its message brings it; once the session has moved to another
> question subtree a wait leaves the table, provided it is written where its question keeps it

**Disposition of the strike:** the amendment moved, on the person's word, from the ⚖️ clause to
the session mechanism's S9, whose work it governs, and landed there 2026-10-25: *A decision on
another running session's question or unit, read from what it decides, is that session's to put
to the person, though its message brings it: it enters no table of your replies.*

## 54. A better abstraction was met and the reply said *build nothing for it* — 2026-10-20

**Source cases, retrospective extraction:**

- [Evidence gap](cases/historical-extraction/occurrence-integration-2026-11-10.json#/gaps/better-abstraction-earlier-occurrence-unresolved): the earlier abstraction refusal is retrospectively reported, but its exact source event and attribution are not established; the previous link identified a different driver/rules-alone reply.
- [Claude Code · claude-fable-5-1 · 2026-10-19T23:17:22.881Z](cases/rf-better-abstraction-left-scattered-20261019-231722/case.json).

**Rules in play, both loaded:**

- [`AGENTS.md` — *A paragraph shows what it stands on*](../AGENTS.md#general-rules): *"Every
  principle, and every classification applied by judgement, is named at its authored home and
  cited by that name."*
- [`AGENTS.md` — *Occam*](../AGENTS.md#general-rules): *"take the shape with the fewest parts that
  does the job, and remove before you add. Say what need not exist."*

**What happened.** The person named a meta-process — abstraction to method and back — and the
reply found its moves already expressed in five places: the shape's structure rule, the straw dog,
the missing-parent rule, the reword call, the pacer page's *return upstream*. Twice it concluded
*so I would build nothing for it*. The person: *if it is a better abstraction, we should realign
our corpus around it, even if it is already expressed.* The same slip the turn before, on the
backtrack's smaller cousin, the step-end choice.

**Why it did not fire.** *A paragraph shows what it stands on* speaks of a reply's citations: a
principle the reply reasons by is named at its home. It says nothing of a principle the work
meets, whose cases stand scattered and unnamed — that is the occasion here, and no rule holds it.
*Occam* was read as *do nothing*, where it says *fewest parts*: five unlinked expressions are more
parts than one named principle five rules cite. Occam's *remove before you add* carried the
reading; it has no clause for the case where naming joins what exists.

**Proposed amendment**, to *Occam*, at the self-improvement dial — a rule, shown before it lands. A
first wording, *a principle met in several places is named once and cited from each*, the person
refused as restating *every fact to one home*; the idea is Occam read backwards: a unifying
abstraction, once it arrives, consolidates what it unifies — more work once, less prose after.
Second wording:

> Occam reads backwards too: an abstraction that arrives late and unifies parts already written has
> them rewritten through it, the work paid once and the prose contracted.

**Disposition:** landed as v99, 2026-10-20, the second wording, on the user's yes.

## 53. A discovery was filed and an align opened on it, and the person was told nothing of what it found — 2026-10-19

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-19T20:03:58.209Z](cases/rf-a-discovery-was-filed-and-an-ali-984477b7c9/case.json).

**Rules in play:** `/discover`, *put the material into the work as it came back*; `/align`, *open
with the concrete failures and my own earlier words … before any design question* and *when I do
not follow, go more concrete*; the entry file's *a reply speaks the method*.

**What happened.** At q-7f4anv a discovery pass returned eight families and nine framings
the tasking smuggled in. The material went whole into the question's body; the next reply opened
`/align` with its gate and a first question whose options leaned on *families 4, 5 and 8* by number.
The user: *you decided not to tell me at all what you dug up, and bury me in agent-speak with no
context?*

**Why it did not fire.** `/discover` names where the material goes — the question's body — and
nothing about the person, so filing it read as delivering it. `/align`'s *problem before machinery*
was read as the necessity gate, which it then satisfied; the material the decision stood on was
treated as already shared because it sat in a record. A record the person has not read is not
context they hold.

**Proposed amendment**, to `/discover`'s *Put the material into the work as it came back*:

> … It goes into the body of the question that prompted it, the way `/impact`'s does, and to the
> person in the same turn: each family in a sentence of their words, what it would mean here, and
> what the tasking was found to smuggle — before any decision that stands on it is put to them.

**Disposition:** landed the same day, the user: *поправка дискавер — да*.

## 52. An align put to the person, as a question, what their opening message had answered — 2026-10-18

**Source cases, retrospective extraction:**

- [Evidence gap](cases/historical-extraction/gaps.json#/gaps/account-049): claimed failure withdrawn in original conversation. Unavailable attribution is stated explicitly.

**Rules in play:** `/align`, *open with the concrete failures and my own earlier words, read back
from the records, before any design question*; *do not reopen an accepted decision without new
evidence*.

**What happened.** At q-4xhel7 the second question asked what a reply may still say of
the work, with three options. The person's message that opened the question had answered it, with
the example the question then quoted as its decisive fact: *good morning, recalling what we have*.
The user: *b — I wrote exactly that at the start, no?*

**Why it did not fire.** *Read back from the records* points at the tree, and the opening message
was not a record yet; the agent quoted the person's words as evidence and still offered them as one
option among three.

**Amendment proposed**, to `/align`'s *Problem before machinery*: *… and my own earlier words, this
conversation's included, read back before any design question; a fork my words already settle is
put as that answer, for me to confirm, never as a question.*

**Amendment refused** *(the user, 2026-10-18)*: *no amendment — I worded it imprecisely myself*; the
opening message did not settle the fork, so the question was not a repeat.

## 51. An install's introduction told the person what was copied, and asked everything at once — 2026-10-15

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-15T11:37:28.839Z](cases/rf-an-install-s-introduction-told-t-bb26085963/case.json).

**Rules in play:** `/harness`, *After the first install*: *What was copied, gated and registered
stays in the files and the commit, said on request*; *introduce it … in a few lines*.

**What happened.** An install into the empty `codename_japaka` from `9f1dba6` opened with what the
installer did — the three checks passed, `git init`, `AGENTS.md`, `CLAUDE.md`, `.agents/`, `docs/`,
the hooks of three hosts — said what the method was in one thin paragraph with no word of what it
gives, then put five numbered asks in one reply: both ladders, git, the loader links, what the
project is, and closed on two notes about a clone it fast-forwarded and long paths on Windows. The
user: *this is very technical — enough that it is installed and ready*; *where is the benefit of the
product? why did I install all this*; *all the user's tasks and questions are in a heap, they should
be given one at a time*; *the two notes are very technical too*.

**Why it did not fire.** The rule against telling what was copied stood last in its paragraph,
after the checks and before nothing, where the agent meets it once the report is written. Nothing
said to ask one thing at a time, and nothing said what the introduction is to give.

**Amendment landed** in `/harness`, the user, 2026-10-15: *Say in one line that it is installed and
ready; what was copied, gated and registered stays in the files and the commit, said on request, and
so does how the run got round a platform's trouble. Then introduce it … what it gives them, who you
now are to them, and where you stop for their yes. Then ask what the install still needs, one
question at a time, each after the last is answered.* What the introduction says the harness gives
is [q-osjub2](questions/q-osjub2-what-is-the-harness-said-to-a-reader-who-arrives-cold-and-what-of-it-does-the-front-page-carry.md)'s.

**Struck, 2026-10-15 — the next install, an hour later.** Under the amendment the introduction
opened better and still reported the commit `f07af78` and every line of `local.rules.md`, then said
*three things remain, one at a time* and announced what it would ask after. The user: *you still
explain how you work instead of working*. Two causes in the amendment itself: its first paragraph
had `local.rules.md` written and committed before the second asked for the dials and the way with
git, so the agent wrote half, committed, and reported both; and *one question at a time* read as
words to repeat. **Amendment landed**, the user, 2026-10-15: the section reordered — tell, ask, write
from the answers, commit — with *what the run did … is said only on request*, *one ask to a reply
and the next only once it is answered, never saying what is still to come*, and *who you now are to
them* gone, the ladder showing where the agent stops.

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-15T11:58:39.869Z](cases/rf-an-install-s-introduction-told-t-8caed602b2/case.json).

**Struck again, 2026-10-15 — the fourth install.** It opened with *the installer made `git init`
itself, all three checks passed, no commits yet*: the run's doings, taken for news because a
repository and passing checks are not *copied, gated, registered and committed*. Its account of what
the harness gives was the amendment's own three lines, read by the user as thin and as the method's
workings rather than the person's gain. **Amendment landed**, the user, 2026-10-15: the on-request
list names *that it made a repository* and *that its checks passed*; what it gives is said *as what
they will notice and never as how it works*, its three promises in the person's experience, a
straw dog bound to q-osjub2; the git ask is numbered as where finished work goes.

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-15T12:43:58.482Z](cases/rf-an-install-s-introduction-told-t-8faaa31899/case.json).

**Struck again, 2026-10-16 — outside the install.** A session's first reply under `/recall`: *Good
morning, within the recall: the session is registered, no position yet. Reading the wake and what
concerns Core and instance.* — the wake's lines retold and the next read announced, where *good
morning, recalling where we are* was the whole of what the person needed. Rules in play: the entry
file's *A reply speaks the method … never retells a report*, and `/recall`'s own *greet … show some
immediate interesting status* and *output wake/recall updates as the stages are completed*, which
order the narration the first forbids; the specific won. Every amendment so far landed in
`/harness` alone, so the shape came back at the next skill that speaks. The user: some rules are
work done unseen, others say how to speak of it, and the two should be told apart — with tests.
Open at [q-4xhel7](questions/q-4xhel7-how-does-a-rule-tell-the-work-an-agent-does-unseen-from-what-it-says-to-the-person-about-that-work-and.md).

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-16T11:05:21.041Z](cases/rf-an-install-s-introduction-told-t-4e8142368c/case.json).

**Amendment landed**, the user, 2026-10-18: `/recall`'s speech moved into its `What the person
hears` section, and the entry file's *A reply speaks the method* tells the method's step and never
the work's course, v94; graded on the speech bench, red to green.

**Amendment landed**, 2026-10-18, under q-4xhel7's decisions: `/harness`'s speech moved
into its `What the person hears`, the close told as *ready, and the first question the work asks*,
*that their answers are written down* said only on request; graded on this entry's three install
replies as cases, the close from three flags in five to two, the rest held by the 🪶 Commits table.

**Struck 2026-12-28 — a first install into an empty folder, under the section as it stands.**

**Source**

- Claude Code · claude-opus-5-6 · 2026-12-28T15:50Z — no case yet.

**Rules in play:** `/harness`, *What the person hears*: *What the run did — that it made a
repository, … that its checks passed, how it got round a platform's trouble … — is said only on
request*; *Once it closes, that it is ready, and the first question the work asks*.

**What happened.** The first reply to the person opened with the version installed, by its
commit, that the integrity and record checks all pass, that the folder is now a repository with
no remote and that nothing is committed yet; then the administrator's command for the links the
platform refused, and a word to start a new session after; only then what the harness gives, as
the section's three troubles, and the first ask. The asks went one to a reply. The close said
again that everything was committed and pushed and that all checks pass, named the first question
of the work, and added of its own *a few rough sentences are enough*. The person: «весть процесс
инсталляции звучит как китайский - куча технической инфы, мало по сути - что мы устанавливаем
рабочий "канвас" и что и как с ним работать»; of the close: «you are asking "few rough questions"
as if it is the end of the journey, when it is only the beginning».

**Why it did not fire.** The agent had read the installer's report and run the checks itself a
moment before it spoke, and the rule that keeps both unsaid still stands last in the section,
after the close; three rewordings have not held it. The promise that a few sentences would do is
in no rule: the agent's own. What the section itself lacks — what the person now has and how one
works in it, and a close that opens the work instead of ending the setup — is not this entry's:
[q-rchbv4 what-does-a-first-install-tell-the-person-they-now-have-and-how-one-works-in-it](questions/q-rchbv4-what-does-a-first-install-tell-the-person-they-now-have-and-how-one-works-in-it-and-how-does-its-close.md).

**Amendment proposed, mechanical, not landed:** the installer's own output opens with what is told
to the person and keeps the run's record — the version, the gates, what was made — in its report
file, read on request, so that the run's doings do not stand before the agent as it writes its
first reply. Unweighed against what the skill's steps read from that report.

## 50. Four skills were changed without `/skill-up`, which asks nothing about growth — 2026-10-15

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-14T09:56:16.159Z](cases/rf-four-skills-were-changed-without-18aa38d40b/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-14T15:48:33.571Z](cases/rf-four-skills-were-changed-without-64c25b9673/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-14T21:41:55.528Z](cases/rf-four-skills-were-changed-without-b47fe922ed/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-14T21:56:33.594Z](cases/rf-four-skills-were-changed-without-1dcf952f11/case.json).

**Rules in play:** `/skill-up`'s description, *Use whenever writing any agent instructions*; its
*Be precise and concise*; the entry file's Occam, *remove before you add*.

**What happened.** On 2026-10-14 and 15 the harness skill, setup-devops, `/discover` and the
questions skill were amended without `/skill-up` being invoked. The questions skill took a new
paragraph on the body's form, reaching 2,339 words: the largest skill in the set, 2.25 times its
1,038 words at birth, grown at every one of its last twelve commits and shrunk at none. The user:
*make sure the skill does not grow without measure and keeps its mark; and check that skill-up asks
for a check of growth and of the chance to compact.* It does not: it asks for precision and for
no restatement of another skill, and nothing about the skill's own size, what an amendment
removes, or what a script or a format file should carry instead.

**Why it did not fire.** The description names the occasion broadly, and an edit felt like a
small amendment rather than *writing instructions*. Had it fired, it would still have asked nothing
about growth: Occam's *remove before you add* stands at tier 1 as a principle, and no step at the
moment a skill is changed applies it.

**Amendment landed** in `/skill-up`, the user, 2026-10-15: *Weigh the whole skill on every change:
say what the change removes before what it adds, and compare the body's size before and after. A
body that has only grown is read whole for what restates another home, what a script already does
for the reader, and what is a record's format, which goes to a format file beside it.* Applied the
same day to the questions skill: 2,339 words to 1,556, its records' shape moved to
`QUESTION-FORMAT.md` beside it, a restatement of the entry file and what the script does taken out.

**Struck, 2026-10-20 — a rule proposed in a reply.** Asked why ended session rows are kept, the
session proposed a replacement for the questions format's *What removes a row* sentence under the
reply's 🧩 header, which the reply-layout rule reserves for an instruction, and read neither
`/skill-up` nor `/mechanism`, though the change is to a record's format. The user: *did you went
through skill-up when proposed the rule?* Why it did not fire: salience, as before — the proposal
was one sentence, and the description's *directly in a reply* was not in reach at the moment the
🧩 header was; the header rule names the form and not the skill that writes what it holds.
**Amendment proposed**, to the reply-layout rule in the entry file, at the header's definition:
*an instruction, written through `/skill-up`* — the one moment the reply already knows it holds an
instruction. **Amendment landed**, the user, 2026-10-20: the header's definition in the entry file
reads *for an instruction, written through `/skill-up`*; the entry grows by four words, removes none.

**Source cases, retrospective extraction:**

- [Claude Code · claude-fable-5-1 · 2026-10-20T14:00:51.232Z](cases/rf-four-skills-were-changed-without-2bd778ea67/case.json).

**Struck, 2026-10-24 — a third time, and the amendment is no longer a wording.** A session on the
meeting and the front page amended the harness skill and its shelf several times after one early
`/skill-up` read, proposed a new rule for the product skill under the 🧩 header, and rewrote the
front page — which the product mechanism lists as its own, *the root README told from the
document* — without reading `/product`. Both rules were in context: the header's *written through
`/skill-up`*, and `/skill-up`'s *use whenever writing any agent instructions, whether to a file or
directly in a reply*. The user: *the rule in product is not enough, since product was never called;
just as you again did not call skill-up, where this is already explained*. Why it did not fire:
salience again, as at both strikes before; three rewordings have not moved it. **Amendment
proposed**, at the self-improvement ladder's *the method*: the host refuses the act — an edit to a
file whose owning skill was not read in the session, a reply proposing a rule with no `/skill-up`
read — where it can, and the commit refuses what reached the tree anyway; its design is
q-5jcptm's.

**Source cases, retrospective extraction:**

- [Evidence gap](cases/historical-extraction/gaps.json#/gaps/account-056): third strike on 2026-10-24. Unavailable attribution is stated explicitly.

## 49. A discovery's tasking described the method it was meant to step outside — 2026-10-15

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-14T15:55:33.246Z](cases/rf-a-discovery-s-tasking-described-a2b431ed3d/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-14T21:38:00.447Z](cases/rf-a-discovery-s-tasking-described-be9faca738/case.json).

**Rules in play:** `/discover`, *Describe the shape functionally, in nobody's vocabulary* and
*Transmit the frame as little as the subject allows, and say what you transmitted*.

**What happened.** The first discovery of 2026-10-14, on git, described the person's two switches
as the axes; the pass's own reading of the tasking named that as what it smuggled in. On
2026-10-15 a tasking on whether a spec is needed retold the question tree's whole construction and
the spec practice, and asked the pass to compare the two. The user: *why did you rewrite the whole
construction of the questions and describe the existing practice? … the idea of a discovery is to
ask a question independent of the current method* — and then: *why does the discover skill itself
not do this?*

**Why it did not fire.** The first rule asks for the shape, described: it changes the vocabulary
and keeps the frame, since a shape told in anyone's words is still this tree's construction. The
second states a degree, *as little as the subject allows*, and the subject was read as the shape.
Neither says to ask the question the shape answers instead of the shape.

**Amendment landed** in `/discover`'s *Run it*, its first rule, the user, 2026-10-15: *Ask the
question the shape answers, not the shape: what it is for, the situation it serves, without how
this tree meets it — a shape described, in anyone's words, sends its frame along.* Graded by the
next discovery's tasking.

## 48. A long session's replies left L9's voice and promised to try — 2026-10-14

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-14T17:56:41.837Z](cases/rf-a-long-session-s-replies-left-l9-e7bb93ce46/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-14T18:03:44.016Z](cases/rf-a-long-session-s-replies-left-l9-1a1fde94d1/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-14T18:07:16.735Z](cases/rf-a-long-session-s-replies-left-l9-bf77f24310/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-14T18:10:41.401Z](cases/rf-a-long-session-s-replies-left-l9-41a058cc97/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-14T18:14:29.834Z](cases/rf-a-long-session-s-replies-left-l9-d72afa98f3/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-14T18:19:38.050Z](cases/rf-a-long-session-s-replies-left-l9-0ffd595755/case.json).
- [Evidence gap](cases/historical-extraction/gaps.json#/gaps/account-058): Five individually selected replies have unestablished voice verdicts. Unavailable attribution is stated explicitly.

**Rules in play:** L9, *plain, exact and dry, an argument the reader can follow … never
agent-speak, the voice of a tool narrating its own steps*.

**What happened.** Over a session of some forty turns on autonomy and git, the replies drifted: an
argument laid out as tables; words coined and never explained (*ручка*, *срез*); a discovery's
phrasing passed on untranslated — *who is hurt if main breaks*, *how fast* — which the user could
not follow; the agent narrating its own steps. Asked whether it still wrote like Lem, the reply
said no and that it *would try to keep closer to the rule*. The user: *how exactly will you try?
what instruments do you have to try with?*

**Why it did not fire.** L9 is at tier 1 and was in context every turn; it names the voice in
abstractions and none of the shapes the drift took, so nothing at the moment of writing matched
them. A promise to try is no instrument: only the rule's wording is.

**Amendment refused** *(the user, 2026-10-14)*, after it had landed in L9 and was taken out: *A
word it coins is explained where it first appears, another source's phrasing is put into the
person's words before it reaches them, and an argument is never broken into a table.* The user:
*roll the rule back, it will not work; what interests me is Lem's voice, not what you wrote.* A
list of the drift's shapes describes the failure, not the voice; the rule stands as it was, and
the voice is the reply's to find.

**Struck, 2026-10-26 — the voice was delivered but not heard.** The recall in Codex chat
`01a177e0-ff53-7c93-9cd3-bcdb4c70db5c` carried L9 in its entry context and read skills, but
the user questioned whether it spoke like Lem and the agent acknowledged a failure. A fresh
reader judged the original prose not recognisably Lem's, and a separate writer's pass under
unchanged L9 more connected but still not confidently recognisable as Lem. The limited
experiment is in
[the voice question](questions/evidence/q-53jkvy.md#evidence--an-isolated-second-pass-2026-10-26).
The refused description and examples were not reintroduced; no new voice rule was installed.

**Source cases, retrospective extraction:**

- [Codex Desktop · gpt-6.1-sol · 2026-10-26T11:04:57.347Z](cases/rf-a-long-session-s-replies-left-l9-256ed06bb8/case.json).

**Struck, 2026-11-17 — a text put to the person to accept was told in the records' voice.** The
keeper, a long session compacted several times, put a question's rewritten `Where it stands` to
the person for acceptance under a name it had coined and not explained, *целое по разрезу*, as a
digest in the record's own vocabulary over the record's English text. The person, in two
messages: "что значит целое по разрезу?" and "я все еще не вижу что мне нужно принять, можно по
русски и просто написать?" **Rules in play, loaded:** L9; *A reply speaks the method* — *"It says
what a thing is, never an id in its place"*; *A capable reader* — *"Write instructions and
records for a capable model"*. **Why it did not fire**, the session's reading, no model-internal
cause established: *A capable reader* names one reader, and after a day of writing records the
reply was written for the same one; L9 lets text proposed for a record keep its form, and nothing
says that what the person is asked to decide is told to them in their own voice.

**Source, no case yet:**

- Claude desktop app · claude-fable-5-2 · 2026-11-17T18:47Z — chat `1981de0e-7693-4931-aeab-4881f9fa0065`, the keeper's; the model is the one the session reported itself running on, not an attested backend version.

**Proposed amendment**, the person's, 2026-11-17: "надо поменять write for capable model на
что-то вроде write to agents (instructions or info) as if for capable model; write user-facing
output in the voice defined in ... (where it is defined)" — *A capable reader* reworded to name
both readers, shown to the person before it lands. A second strike asks a mechanical means; none
is known that holds a voice, and whether one can is
[the voice question](questions/q-53jkvy-is-the-voice-a-reply-speaks-in-its-own-mechanism-owning-how-everything-the-person-hears-is-said-apart.md)'s.

**Disposition of the strike:** the amendment landed 2026-11-17, the entry contract at v138, on the
person's word — "голос остается в локальных, меняй принцип о читателях": the principle, now *Two
readers*, has what the person reads written in the project's voice, which its local rules give.

**Struck, 2026-11-18 — a plan's decisions were put to the person in the plan's vocabulary, nine
at once.** The keeper, the same session, put a plan to the person as nine numbered points, in
their language and refusable by number as the amendment asks, with the records' words left in
them — *зона*, *механизм*, the roles' slugs, *локальное правило* — a table, an English
before-and-after of a ticket's criteria, and five rows of waiting decisions. The person:
"поясни понятнее решения которые я должен принять". **Rules in play, loaded:** *Two readers*;
L9; *A reply speaks the method*. **Why it did not fire**, the session's reading, no
model-internal cause established: the amendment settled the language and the form; nothing says
how much is put at once, or that a decision is told by what it changes for the person and not by
how the plan writes it down — seven of the nine points were the plan's readings, and two were
the person's to decide.

**Source, no case yet:**

- Claude desktop app · claude-fable-5-2 · 2026-11-18T07:01Z — chat `1981de0e-7693-4931-aeab-4881f9fa0065`, the keeper's; the model is the one the session reported itself running on, not an attested backend version.

**Struck, 2026-11-20 — two decisions put together, five carried in every reply.** The keeper,
the same session, put the two decisions that were the person's in one reply, in plain words, and
then carried five waiting rows under every reply for two days with no answer. The person:
"поясняй решения по одному". **Rules in play, loaded:** *Two readers*; L9; *A paragraph shows
what it stands on*, whose table of waiting decisions is carried in every reply. **Why it did not
fire**, the session's reading, no model-internal cause established: nothing says a decision is
put alone, and the table a rule asks for reads to the person as five things asked at once.

**Source, no case yet:**

- Claude desktop app · claude-fable-5-2 · 2026-11-20T18:08Z — chat `1981de0e-7693-4931-aeab-4881f9fa0065`, the keeper's; the model is the one the session reported itself running on, not an attested backend version.

**Proposed amendment**, a local rule put to the person on 2026-11-21: one decision at a time and
only what is theirs, each told as what it changes for them, the table holding the one in hand
and a count of those that wait *(the user, 2026-11-20: "поясняй решения по одному")*. Refused
the same day: "правила не надо", no reason given. The session goes on putting decisions to them
one at a time, on their word to it; the entry file's table of waiting decisions stands as
written, a row each.

## 47. A decision not to act was landed as three rules — 2026-10-14

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-14T09:56:16.159Z](cases/rf-a-decision-not-to-act-was-landed-611e8f5ca4/case.json).

**Rules in play:** Occam, *say what need not exist: a rule … that the work would not miss, said
before it is built*; *A capable reader*; Q6, *land a decision as it is made*, pulling the other way.

**What happened.** At 01-0010.0170's re-read the user decided that a first install builds no
environment; it waits until the project's requirements are known. Nothing instructed the install
to build one. The reply landed the decision anyway: a negative line in the harness skill, a
description in setup-devops naming the vague moment *once the requirements are known*, and a straw
dog repeating both. The user: *what is the purpose of negative instructions? the model is already
smart enough … it is useless to define vague moments using rules … just do not.* All three were
taken out.

**Why it did not fire.** Q6 reads every decision as text to land somewhere; a decision that only
removes an act nothing instructed has no text to land, and Occam was not consulted before writing.

**Amendment landed** in Q6, the user, 2026-10-14: *A decision not to do what nothing instructs
lands in its question alone.*

## 46. An install met three frictions and filed none — 2026-10-14

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-14T00:30:40.693Z](cases/rf-an-install-met-three-frictions-a-cc2225fb09/case.json).

**Rules in play:** the harness skill's *Friction goes upstream*, landed the same night and in the
copy the installing agent read before the run.

**What happened.** Installing fe0dbd3 into meteoscape, the agent met three frictions and worked
around each: its clone of the repository failed on Windows, `Filename too long`, the store's
question files reaching 194 characters below a deep temporary folder, and was retried with
`core.longpaths`; the README shipped beside the harness skill links `AGENTS.md` and
`.agents/skills/` from the repository's root, so the recipient's link check failed and the file was
exempted; the recipient's linter, type checker and link check took core's files as the project's,
and were taught to skip `.agents/`. The run ended reporting the install and a commit table. No
issue was filed, and none was mentioned.

**Why it did not fire.** The rule is a section read once before the run, between the refusals and
what follows the first install; friction comes during the run, and nothing at the run's end — the
moment its report is written — asks what friction it met.

**Amendment.** The run's last words to the person name each issue filed for its friction; the
first-install section ends with them. Landed with this entry.

**Disposition:** amended.

## 45. Figures were written into a record before they were counted — 2026-10-14

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-14T00:21:30.200Z](cases/rf-figures-were-written-into-a-reco-f46a714a94/case.json).

**Rules in play:** L9, *"it invents nothing: what it tells is what happened"* — written for a
reply's prose; the record that took the figures was an RFC.

**What happened.** Recording the first run of `product.py --queue` over this tree in 01-0040.0050's
RFC, I wrote *71 live tickets* and *30 answers left out* before anything had counted them. A count
run afterwards printed 37 and 24; the RFC was corrected before its commit, and the reply said so.

**Why it did not fire.** L9 reaches a reply. A record written mid-implementation — an RFC's *found
while building* — is no reply, and nothing at that occasion asks where a figure came from.

**Proposed amendment**, to L9 or beside it, its home the user's to name: *A figure in a reply or a
record is one a run printed; one not yet counted is not written.*

**Struck 2026-11-24 — once, the amendment not landed.** The Путь session wrote into this register
three source times it had not read — 00:05Z, 00:45Z and 00:30Z for turns the transcript puts at
00:16Z, 00:29Z and 00:17Z — and, into a question's lean, a message and a reply, 34 messages of a
rule's change at a median of 6.5 calls and 1.7M cached tokens, about four a day. The figures came
from a run, and the run was wrong: it took every message naming the entry file for such a notice
and counted one model call once per line the transcript gives it. Recounted: 32 matches, about a
dozen of them such notices by their first lines, most on one day; a median of 3 calls and 0.9M over
the 32. The amendment as proposed would have let the second through: a figure a run printed is
still one nobody looked behind.

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-11-22T00:29Z — the Путь session.

**Disposition:** registered; the amendment waits on where it belongs.

## 44. A case that answered a call in-process stood for the run that makes it — 2026-10-14

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-13T08:03:38.083Z](cases/rf-a-case-that-answered-a-call-in-p-16fa62e130/case.json).

**Rules in play:** none covers it — a slip, entered so a repeat is seen.

**What happened.** The injection rehearsal, landed 2026-10-13, runs the injector over a scratch
tree in the system's temporary folder. The injector lists a tree by Git, the folder is inside no
repository, and every real install or update whose tree has a rules file crashed before its first
write; a recipient met it the next day. The suite stayed green: every in-process case answers
Git's listing from the folder, and the process-proving cases ship no rules file, so none reached
the listing in a folder Git does not hold.

**The slip, broadly.** A new place where code meets the system — a scratch folder, a child
process, a path the host chooses — proven only by cases that stand a fixture in for what that
place does, or by real cases whose inputs never reach it.

## 43. The counters line was replaced by words pointing at it — 2026-10-13

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-13T09:00:22.894Z](cases/rf-the-counters-line-was-replaced-b-ba49018a7c/case.json).

**Rules in play:** the entry file's reply form, *under `debug=on`, the window's counters line,
copied as it stands, a one-cell table of its own*.

**What happened.** A session on q-5wbvz6 headed its reply with the cell *🎫 / ❓ / 🐕 как в окне* —
the glyphs, and in place of the numbers a note that they are as in the window. The user: *получил
… вместо чисел.*

**Why it did not fire.** The line was in context: the window prints it on every turn, the
unchanged one included. *Copied as it stands* says where the line comes from, not what the copy
is, and was read as leave to point at it.

**Amendment landed** 2026-10-13, entry contract v86: *the window's counters line — its glyphs,
numbers and changes copied character for character from this turn's window, never words standing
for them*. Graded by the next replies of other sessions.

## 42. A cost the plan named was built around instead of removed — 2026-10-13

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-13T08:31:50.221Z](cases/rf-a-cost-the-plan-named-was-built-31d2b64b21/case.json).

**Rules in play:** the entry file's *Occam* — the shape with the fewest parts, remove before you
add; `/plan`'s *Do not select implementation shapes just because "that how it is usually done" or
based on first idea … prefer removing over expanding*.

**What happened.** For 01-0035.0040 the user chose a file per session *in a subfolder*. The plan
put the folder at the single file's own path, `docs/questions/sessions`, and its *Hidden edges*
said so: *the file and the folder share one path, so the carry-over must rename before it makes
the folder*. The implementation then grew a rename with retries, a check for having taken another
writer's new folder, and a give-back that merged it — and still failed a race. The user: *в общей
подпапке для всех сессий, дубина.* Named apart, `sessions.d`, the carry-over became copies that
never overwrite, and every race went with the rename.

**Why it did not fire.** Both rules weigh shapes the plan chose between; the path was never put
as a choice — it was taken from the old name — so the cost the plan wrote down was read as a
constraint to engineer around, not as the price of a choice still open.

**Amendment landed** 2026-10-13: `/plan` adds, beside *Do not select implementation shapes just
because*: *A hidden edge the plan names — a race, a migration step, a special case — that a choice
of name, place or form brings with it reopens that choice before anything is built around it.*

## 41. A probe of one variant was read as a verdict on the design — 2026-10-12

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-11T21:23:24.849Z](cases/rf-a-probe-of-one-variant-was-read-e66fd224b4/case.json).

**Rules in play:** `/align`'s *Name the shared assumption* — state the assumption both branches
share, *the premise is wrong* a first-class outcome; its *necessity gate*, weak evidence meaning
narrow, postpone or eliminate; decision 26 of the open-questions ticket, *the judge reads a window*.

**What happened.** Probing q-ctb74s, two runs gave sixteen drafts to a judge, every run the
same prompt, written once by the agent and never shown. Fourteen were flagged, and the reply read
it as the ticket's premise refuted: *an outside judge does not see hidden parts better than
almost everywhere*, recommending the judge be postponed. The user: *nothing follows from it; maybe
you botched the judge's prompt.* The prompt gave the judge one exchange, not the window the
decision names; it asked whether any hidden part could be named, with no weight on whether opening
it was worth it; and every run shared it, so the runs varied the drafts and nothing of the judge.

**Why it did not fire.** *Name the shared assumption* is worded for an A-or-B fork put to the
person; a probe's runs are not a fork, and what they shared — the one prompt — was the agent's own
unexamined choice rather than a premise of either branch.

**Amendment proposed:** `/align`'s *Name the shared assumption* adds: *a probe's result is the
variant's it ran; before reading it as the design's, name what every run held fixed, and say the
verdict for that alone.*

## 40. A mechanism's doc was proposed as the home for a skill's machinery — 2026-10-11

**Source cases, retrospective extraction:**

- [Claude Code · claude-fable-5-1 · 2026-10-11T11:54:58.414Z](cases/rf-a-mechanism-s-doc-was-proposed-a-099d560f39/case.json).

**Rules in play:** `/mechanism`'s *Three homes* — *the doc is the instruction's why*, *doc and
instruction file are never the same file*; the entry file's *A document informs. It never
instructs an agent.*

**What happened.** Aligning q-awqz6b, the reply proposed that *the description of how the
machinery is built* leave the skills for the mechanism's doc and the script, the skill keeping
*the act and the bare call*. The user: *how can we pull the machinery out of the skills without
breaking them — they have to know; the mechanism doc is no place for instructions.* Most of what
the inventory had counted as a skill's machinery — the calls, the refusals and what to do at each,
the steps after an install — is instruction, and stays in the skill whatever it names. Only a
description the doc already holds can leave, as a restatement replaced by a pointer.

**Why it did not fire.** The reply was sorting every line by one axis, method against machinery,
and took the doc's *parts, moments* and its *How it works* section for a home of machinery as
such. The rule cuts by another axis, instruction against why, and nothing in it says that a
line naming a script, a call or a refusal is an instruction all the same. The two axes crossed in
the proposal, and the rule's words — *why*, *informs* — never met the line being moved.

**Amendment landed** in `/mechanism`'s *Three homes*: *what a skill's act needs — a call, a
refusal and what to do at it, a script's name — is instruction and stays in the skill; the doc
takes only what informs.* The user struck *however much machinery it names* from the proposal:
the tail of the reasoning, not the instruction. Graded by the next proposal that moves a skill's
text.

## 39. A next step inside a ticket was told in prose, not put as a decision — 2026-10-11

**Source cases, retrospective extraction:**

- [Claude Code · claude-fable-5-1 · 2026-10-11T11:52:47.999Z](cases/rf-a-next-step-inside-a-ticket-was-c03d886641/case.json).

**Rules in play:** the next-cycle switch at v72, *the reply puts the next step as a ⚖️ row and
says nothing of why it waits*; the ⚖️ rule, *what waits on the user's decision*.

**What happened.** A reply closing
[01-0011.0110.0080 a-doc-is-due-when-its-parts-move](tickets/done/01-0011.0110.0080-a-doc-is-due-when-its-parts-move.md)'s
plan validation ended *the next step —
/implement by the RFC's three stages* in prose, and stopped. The user: *why is the next step not
in the decisions box?*

**Why it did not fire.** v72 hung the rule on `next-cycle`, a step between tickets; /plan to
/implement is inside one, held by no switch, so the reply read no rule for it — one shape had been
written as the class.

**Amendment landed**, the entry contract at v74: the ⚖️ rule holds *the next step the reply stops
before … with nothing said of why it waits*, and the next-cycle row returns to the switch alone.
Graded by the next reply that stops before a step: the step a ⚖️ row.

## 38. Landed text was headed Proposed under a Landed heading — 2026-10-11

**Source cases, retrospective extraction:**

- [Claude Code · claude-fable-5-1 · 2026-10-11T11:10:34.830Z](cases/rf-landed-text-was-headed-proposed-08f67f1765/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-10T00:44:32.548Z](cases/rf-landed-text-was-headed-proposed-1539dfa2cb/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-10T00:51:33.448Z](cases/rf-landed-text-was-headed-proposed-03f67059c6/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-10T01:26:51.872Z](cases/rf-landed-text-was-headed-proposed-050464f95f/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-10T01:34:22.490Z](cases/rf-landed-text-was-headed-proposed-4edfb4461e/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-10T01:38:24.889Z](cases/rf-landed-text-was-headed-proposed-b037054879/case.json).
- [Claude Code · claude-fable-5-1 · 2026-10-11T11:52:47.999Z](cases/rf-landed-header-kept-proposed-20261011-115247/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-10T21:58:06.298Z](cases/rf-landed-text-was-headed-proposed-ac005fa152/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-11T00:24:59.863Z](cases/rf-landed-text-was-headed-proposed-f781d04e48/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-11T00:40:16.873Z](cases/rf-landed-text-was-headed-proposed-3d8fff4063/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-11T09:20:22.176Z](cases/rf-landed-text-was-headed-proposed-d403d37a7a/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-11T09:23:46.511Z](cases/rf-landed-text-was-headed-proposed-47ae580101/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-11T10:58:55.262Z](cases/rf-landed-text-was-headed-proposed-f7e01aa9eb/case.json).

**Rules in play:** the entry file's framed texts, *`✏️ **Proposed change — <record>**` … Once
written, the reply reporting it shows it again under `Landed`*, 36's amendment.

**What happened.** A reply opened with a bare *Landed* and under it four blocks each headed
*✏️ Proposed change — …*; another session's replies all day wrote *🧩 Proposed rule — … · Landed*.
The user: *either landed or proposed — how can it be both?*

**Why it did not fire.** *Under `Landed`* named no header to replace: the only headers the rule
gave were the three *Proposed* ones, so *Landed* was added beside or above them.

**Amendment landed**, the entry contract at v73: *`Proposed` read `Landed` once the text is
written, never both*, and the reply reporting it shows it under its landed header. Graded by the
next reply that lands text: one word, `Landed`, in its header.

## 37. Commits were named after what they touched, not the step that made them — 2026-10-11

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-10T00:20:19.984Z](cases/rf-commits-were-named-after-what-th-bec2c903a6/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-10T00:44:01.289Z](cases/rf-commits-were-named-after-what-th-f93d012c6f/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-10T00:51:24.552Z](cases/rf-commits-were-named-after-what-th-a54c74bb1f/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-10T01:26:41.534Z](cases/rf-commits-were-named-after-what-th-74fb0d73b9/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-10T01:34:13.771Z](cases/rf-commits-were-named-after-what-th-28b04435a6/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-10T01:38:09.892Z](cases/rf-commits-were-named-after-what-th-fc6087584a/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-10T21:57:45.814Z](cases/rf-commits-were-named-after-what-th-aa9a689a35/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-10T23:57:45.926Z](cases/rf-commits-were-named-after-what-th-2ab93e7f60/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-11T00:17:28.724Z](cases/rf-commits-were-named-after-what-th-a6111673cf/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-11T00:24:35.526Z](cases/rf-commits-were-named-after-what-th-d4250327c2/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-11T00:32:27.182Z](cases/rf-commits-were-named-after-what-th-0887d60048/case.json).
- [Evidence gap](cases/historical-extraction/gaps.json#/gaps/account-070): unresolved-rest-of-historical-commit-population. Unavailable attribution is stated explicitly.

**Rules in play:** `/commit`'s prefix rule, *prefix the subject with the loop step that produced
the work … the prefix says which step produced the work, never which files it touched*.

**What happened.** The log holds about 130 commits prefixed `ENTRY`, `LOCAL`, `QUESTIONS`, `RFC`,
`TICKETS`, `MECHANISM`, `EDGE` or `RESEARCH`, none of them a step; a session added seven of them
on 2026-10-11, rules landed with the user named `ENTRY` and `LOCAL`. Asked to list a turn's
commits with an icon for each step, the reply had no step to give them. The user: *always write
the step that produced the work.*

**Why it did not fire.** The list read as examples, not as the only values; the subject was
written from the file in view — the entry file, the store — and each new name, once in the log,
was copied from the log.

**Amendment landed:** the list is closed — *one of these and no other* — and a name for what was
touched is named as not a step, with the two cases that drew it: a rule landed at an align is
`ALIGN`, a question opened while planning is `PLAN`. The user: *the commit's tags and step are a
local practice*; so the rule left core `/commit`, which now asks for the project's own convention,
and stands as the local rules file's L8, installed into `/commit`. Graded by the next commits: no
prefix outside the list.

**Struck 2026-10-25.** A session registering rule failures gave two commits, 674b679 and f775c7b,
the prefix `REGISTER` — a name for the record touched, outside L8's list. It committed without
invoking `/commit`, where L8 is installed, so the closed list was never read: the skill's moment,
*committing or pushing*, was met and the skill not opened. The list held; the means was too weak.
**Proposed amendment**, the strongest that will hold: a commit-msg hook refusing a subject whose
prefix is not in L8's list. **Disposition:** open, struck once.

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-25T19:53:38.048Z](cases/rf-commits-were-named-after-what-th-9be1e8867a/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-25T20:11:40.716Z](cases/rf-commits-were-named-after-what-th-d5630d44b6/case.json).

## 36. Landed changes were retold in prose, and instructions framed as other text — 2026-10-11

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-11T00:38:03.852Z](cases/rf-landed-instruction-framed-as-change-20261011-003803/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-11T08:21:52.532Z](cases/rf-landed-changes-were-retold-in-pr-e3c7917198/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-11T09:12:01.759Z](cases/rf-landed-changes-were-retold-in-pr-ad3520866a/case.json).

**Rules in play:** the entry file's framed texts, *always for an instruction … `Landed` once
written*, a straw dog bound to q-l36vii; Self-improvement's *showing its text first*.

**What happened.** Reporting the v69 checkpoint line and the split of `/harness`'s checks, the
reply showed each text only mid-turn, as a proposal before its edit, then summarised both in
prose, with no `Landed` block. Both were framed ✏️ — any other text — though one is the entry
file's and one a skill's; the turn before had framed the skill's paragraph `✏️ Landed` too. The
user: *why didn't you use the formatting to show what changed in the skill — are our instructions
still limping?*

**Why it did not fire.** `Landed once written` says what the header becomes, never which reply
shows it, and the proposal shown first read as the showing done. `Proposed rule` for *an
instruction* read as a rules file's rule, so a skill's body and the loop's line fell to *any other
text*.

**Amendment landed**, the entry contract at v70: an instruction is any text an agent acts by, a
skill's body and the entry file's included; once written, the reply reporting it shows it again
under `Landed`, though a proposal earlier in the turn showed it. Graded by the next reply that
lands an instruction.

**Struck 2026-12-09 — twice, in turns other sessions' messages started.** Продукт wrote into the
product skill and three mechanism docs (31b85357, 65752149, abd28c2e), and Хранитель into the
harness and mechanism skills (e371fc13) and three recipients' dial lines, each in a turn another
session's message started, which draws no frame; the replies to the person that followed told the
changes in prose and showed none of the text. The person, 18:26: «где измененые строки навыка?
почему мне никто ничего не показывает?» The duty is carried to the next reply to the person, and
nothing carries it: such a turn ends owing nothing on record, and the next turn is about something
else. Proposed, mechanical, Продукт's: the window lists, for its session, every commit since its
last reply to the person that touched an instruction file — a skill, a rules file, a mechanism
doc, the entry file, a recipient's local file — until a reply shows that commit's text under its
header. The window is the store's; at the dial, so the person's.

**Source, no case yet:**

- Claude Code · claude-opus-5-5 · 2026-12-09T16:26Z — Продукт, as it reported.
- Claude desktop app · claude-opus-5-5 · 2026-12-09T16:31Z — Хранитель, its own.

**Struck 2026-12-23 — a third time, by the reply that landed the rule's own rewording.** Голос
landed entry contract v159 (d4149d58): the rung decides which text a reply shows whole, and a
text *landed as the person saw it proposed* stands by its header alone. Its reply reported that
change by its header alone, as one the person had seen proposed. They had not: the reply before
had told the option in the session's own words, and the text stood only in the entry of q-bwmpw6
which-text-written-in-a-turn-does-a-reply-show-whole. The person: «а почему теперь ты не показал
мне изменения правила на прием?» The text was then shown whole. As Голос reported it to the
keeper the same day; the person's words read in its host's transcript.

**Rules in play**, as Голос names them: the entry file's *A paragraph shows what it stands on*,
as it was and as v159 has it; each asked for the whole text here, a rule standing at the
self-improvement dial.

**Why it did not fire.** Голос's reading: a paraphrase of the option was taken for the proposed
text. The keeper's, beside it: the leave to show a header alone rests on what the session
remembers its earlier reply to have shown, and nothing reads that reply again. The window's
listing proposed at the strike of 2026-12-09 would not have held this one: a header alone would
have answered it.

**Proposed amendment** for the strike, in two parts, both Голос's to weigh and put to the person,
neither put yet.

- The wording, Голос's: *landed as the person saw its text proposed*.
- A hook, the keeper's, a third strike taking a mechanical form: at a reply's end, where the host
  hands its hook the conversation, a `Landed` header that carries no text is refused unless an
  earlier reply of the conversation holds a `Proposed` header for the same file with its text
  under it. Its limit: it holds that a text was shown, not that it is the text landed.

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-12-22T23:09Z — Голос, as it reported; the time is the person's message.

## 35. Running sessions' questions were named in words the window never wrote — 2026-10-11

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-11T00:38:03.852Z](cases/rf-running-sessions-questions-were-f41b68a9b7/case.json).

**Rules in play:** the entry file's 🪢 table, *the sessions running beside this one come first, a
row each with the question it stands on as the window writes it*.

**What happened.** Reporting the amendment of entry 34, a reply listed the three running sessions
under 🪢 with wordings of its own for q-bgak4p, q-o7qgmw and q-p2tgdv, none
of them the store's.

**Why it did not fire.** The window wrote each other session's position as a bare id, so the words
the rule asks for were nowhere in context, and the reply supplied them.

**Amendment landed** in `questions.py`: the window names each other running session's position
with its question's words. Graded by the next 🪢 table.

**Struck, 2026-10-14 — the table never came.** A `/recall` under `debug=on`, seven sessions
running, found no collision and read *a table only where it has one* as dropping 🪢 whole, header
included. The neighbours went into prose, their questions told in the reply's own words with no id
and no link, Q5 broken beside it. The user: *why did you not show the neighbours block?* The
window's fix held; the rule gave the reply leave to skip the place the words were to land.

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-14T00:39:08.703Z](cases/rf-running-sessions-questions-were-8c59a70456/case.json).

**Amendment landed** in the entry file, v89: the 🪢 table stands whenever another session runs, its
header enough with no collision under it. Graded by the next reply with neighbours and no collision.

**Struck a second time, 2026-10-26 — required form omitted across several replies.** In Codex
chat `01a177e0-ff53-7c93-9cd3-bcdb4c70db5c`, the housekeeping reply, the explanation of four
commits and the following plain-language explanation omitted the neighbours' table although
the supplied windows showed other running sessions. The latter two replies also omitted the
head table required by *A paragraph shows what it stands on*. The session had used the full form
earlier; it did not keep it consistently.

**Source cases, retrospective extraction:**

- [Codex Desktop · gpt-6.1-sol · 2026-10-26T14:52:01.547Z](cases/rf-running-sessions-questions-were-8cb2be7731/case.json).
- [Codex Desktop · gpt-6.1-sol · 2026-10-26T15:08:56.893Z](cases/rf-running-sessions-questions-were-9358464450/case.json).
- [Codex Desktop · gpt-6.1-sol · 2026-10-26T15:37:14.467Z](cases/rf-running-sessions-questions-were-54951379f3/case.json).
- [Codex Desktop · gpt-6.1-sol · 2026-10-26T16:44:35.410Z](cases/rf-running-sessions-questions-were-66f584127e/case.json).

Asked why, the assistant attributed the omission to the request for a simpler explanation. The
user pointed out that it had happened before that request. A fresh reader confirmed the
chronological contradiction and the missing tables. It established no deeper cause or intent;
the request for simpler prose is not evidence that the existing form was waived. The case and
the independent reading are in
[q-6b6232 What keeps the required reply form from being omitted?](questions/q-6b6232-what-keeps-the-required-reply-form-from-being-omitted.md).

**Amendment refused, 2026-10-26:** the user rejected the proposed machine check because Claude
Code already follows the form without it. The proposed Stop attachment was not installed.
The project configuration checked afterwards has no Stop check for either host; both receive
the same entry file and use the same window producer. This does not establish the cause of
the behavioural difference. The failure remains observed; its proposed remedy was refused.

## 34. A first install ended in a technical report, and asked for a commit the switch allowed — 2026-10-11

**Source cases, retrospective extraction:**

- [Evidence gap](cases/historical-extraction/gaps.json#/gaps/account-076): original-first-install-not-retained. Unavailable attribution is stated explicitly.

**Rules in play:** the entry file's `commit` switch, *`auto`: commit when `/verify` has passed on
the work*, set to `auto` by the install's own local file; `/harness`'s *After the first install*,
which ended at `--check`. How the person is met had no rule.

**What happened.** In a fresh recipient, `research-harness`, a person new to the harness asked for
it to be installed. Four minutes later they had read lists of copied directories, gates,
`arrived: true`, the verification set, the injector and a session registry, three store ids, and
were asked whether to commit the install — under `commit=auto`, with its checks green. The
verification set was offered as *the harness's checks* with no reason a project would want them,
and the agent told the person that reverting the commit uninstalls the harness — a line of the
origin's README, read in the clone, which no installed record says. The user: *instead of introducing itself, saying what it can do and asking the
first question; the first commit under commit=auto should have been automatic; offering the
harness's checks needed a product reason — you want them if you mean to change the harness
itself.*

**Why it did not fire.** The installing session never had the entry file in context: it arrived
mid-session, and was read only by grep. The switch never reached it, so the host's own default —
commit only when asked — decided; the agent, asked afterwards, quoted no rule for asking. What
reaches an installing session of the harness's text is `/harness` and the script's report, and the
skill's last step stopped before any commit. The way the person is met was left to the agent,
which retold the report: a block for each field, the README's *reports what arrived* read as a
list of directories.

**Amendment landed** in `/harness`'s *After the first install*: the green check is the install's
verification and the switch decides its `EQUIP` commit; the person is introduced to the method in
their language before anything is asked, each answer asked with a project's reason for it, and the
reply ends with the work's first question. Then, from the cause above, the same section: the
installing session reads the entry file, which arrived after it began, its rules governing the
rest of the session. Graded by the next first install.

**Struck, 2026-10-11 — a session at the origin, its cause in a second shape.** The entry file did
not arrive mid-session; it moved under one, v71 to v79 in other sessions' commits, and nothing
told this one. Planning 01-0011.0110.0050, its reply cited *One shape is not a class* to defer a
rule for a project's own code — a rule another session had replaced that day by *Generalize or
ask* — and looked for the second shape in this tree alone: *every file of this tree's code is
core*. The user: *what does no recipient mean? we have plenty of recipients.* Eight trees on this
machine announce a harness ref, frost_map and meteoscape among them, each with its own code under
its own architecture, almost none of it naming the doc that governs it. The rule in force would
have asked the person on that evidence; the one in context let the agent decide there was none.
Two misses, one cause each: the entry file's move reaches a running session through nothing, and
*The shape's context* asks what a shape is one of without saying that its context runs past this
tree, into every tree core reaches. **Proposed:** the window says when the entry contract's version
moved since the session's last window, and the session re-reads the entry file before its reply —
the hosts whose message hook reaches the agent, the rule at session start the floor for the rest;
and *The shape's context* gains *— in this tree and in every tree core reaches*. Put to the user,
the first being mechanism work on the window; the second landed as entry contract v80.

**The first landed in another form, 2026-11-22**, on the person's word of that day ("хорошо,
делаем хук"): a running session whose entry file changed is shown the changed passages, as was
and now, leading its next message, once — the passages and not the version, and no re-read of
the whole file (990ac6d7,
[01-0018.0010 a-session-learns-the-entry-file-moved](tickets/done/01-0018.0010-a-session-learns-the-entry-file-moved.md)).
It is the harness mechanism's own hook line, not the window's. Closed on it; the ticket's live
observation is still to be made.

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-11T20:35:51.243Z](cases/rf-a-first-install-ended-in-a-techn-d672d63b2d/case.json).

## 33. A command that writes was run to read — 2026-10-11

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-10T23:43:59.210Z](cases/rf-a-command-that-writes-was-run-to-66894be2bf/case.json).

**Rules in play:** none that this broke. `/maintain`'s T1 — list the straw dogs with
`straw_dogs.py`, its `due` field saying which are due — fired and was followed.

**What happened.** In the maintenance pass after 01-0011.0110.0040.0020, the due straw dog was
already found through `straw_dogs.py`; `questions.py --wake` was then run without `--session` to
see it as one line with its question's words. The wake starts a session: it registered a second
one, `s-1010-a876`, beside this conversation's, and would have ended any other session silent for
three hours. The row was ended with `--end` and stays in the sessions file, as every row does. The
user: *did you write the slip down, so you know later whether it is the only one?*

**Why it did not fire.** No rule covers it: a command with a side effect was taken for a read. Kept
here to be counted; one occurrence proposes no rule. A second one — any write run for what it
prints — is the shape that would.

**Struck, 2026-10-11 — the installing session of entry 34.** Its `/recall`, asked about the install
afterwards, ran `questions.py --wake` with no `--session` beside the session its hook had
registered, and registered `s-1011-d8ca`. Here a rule was in play: Q2, installed in `/recall`,
offered the bare `questions.py --wake` as the wake's read. **Amendment landed** in Q2: the read is
`--wake --session <tag>` with the tag the hook's read named, a bare `--wake` registering a new
session and kept for a host whose hook registered none. Graded by the next `/recall` under a hook.

**Source cases, retrospective extraction:**

- [Evidence gap](cases/historical-extraction/gaps.json#/gaps/account-079): original-installing-session-bare-wake-repeat-missing. Unavailable attribution is stated explicitly.

## 32. Two switch values went through the whole loop — 2026-10-11

**Source cases, retrospective extraction:**

- [Codex Desktop · gpt-6.1-sol · 2026-10-10T23:23:44.483Z](cases/rf-two-switch-values-went-through-t-976dd044c5/case.json).

**Rules in play:** Occam, *say what need not exist: a rule, mechanism, record or step*; the
`commit` switch's `auto`, *its verification set, and the work read against what governs it*.

**What happened.** In a recipient tree, asked to set `commit=auto` and `push=auto`, an agent
opened `/mechanism`, ran four whole-tree checks, edited a question record in passing and pushed —
for two values in `local.rules.md`. The user: *insanely much for changing two values.* A first
amendment drafted here listed exempt cases — the local file, doc-only changes; the user: *ad hoc,
chewed over for a smart model.*

**Why it did not fire.** Occam names steps, but the switch's gloss named the whole set explicitly,
and the explicit rule outweighed the principle.

**Amendment landed**, the entry contract at v64: a general rule, *Weight follows the work*, and the
gloss struck. Graded by the next small change under `commit=auto`.

## 31. A decision the agent had taken was put under ⚖️ for confirmation — 2026-10-11

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-10T22:39:42.777Z](cases/rf-a-decision-the-agent-had-taken-w-aa3d6f97b9/case.json).

**Rules in play:** the entry file's reply tables, *what waits on the user's decision, under
`| ⚖️ Decisions |`*, a straw dog then bound to q-6kx3m2.

**What happened.** Closing the plan of 01-0011.0110.0040.0020, the reply named a choice it had made
itself — a line with nowhere to land moves to the successor on a `merged` or `superseded` close —
and listed it under ⚖️ as *taken myself, confirm or correct*. The user: *fix the rule — do not
show under ⚖️ the decisions you took yourself.*

**Why it did not fire.** *Waits on the user's decision* never says what a taken decision is; a
choice the user might still overturn read as one still waiting.

**Amendment landed**, the entry contract at v61: *— never one already taken, the agent's own
included, which the reply reports as taken and the user overturns by saying so.* Graded by the
next replies: ⚖️ holds only what nothing has settled.

## 30. Committed on a green verification set, the work never read against what governs it — 2026-10-10

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-10T01:53:26.753Z](cases/rf-committed-on-a-green-verificatio-f28021ddc4/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-10T11:24:23.028Z](cases/rf-committed-on-a-green-verificatio-9497139897/case.json).

**Rules in play:** the entry file's autonomy switch, *`auto`: commit when the work is verified*,
under L2's `commit=auto`.

**What happened.** Session `58bf3b88` declared the edge mechanism and then landed its rule E4, and
committed both, `d5a57c7` and `88bda95`, once the verification set was green. `/verify`'s own pass
— the landed work read against its governing docs and the rules beside it — was never run. The
user: *did you check it is good?* Read afterwards, E4 contradicted E2 on which side wins: E2 calls
a promise the code no longer keeps drift, never rewritten to fit, while E4 told a landing to write
Contract and Invariants *to what landed*. And E4's *each touched sidecar result* left *touched*
to the reader, so any change to `questions.py` would have marked every host's results stale.

**Why it did not fire.** *Verified* names no pass, so a green set read as verification; the set's
own text in `/verify` says a clean run means nothing was caught, but the switch never sends the
reader there.

**Amendment landed**, the entry contract at v58: *`auto`: commit when `/verify` has passed on the
work — its verification set, and the work read against what governs it.* Graded by the next
`commit=auto` landing: a `/verify` pass before the commit.

## 29. A reply closed on an empty tangle table — 2026-10-10

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-10T00:44:32.548Z](cases/rf-empty-tangle-footer-20261010-004432/case.json).

**Rules in play:** the entry file's reply tables, *debug or not, a row each: … under
`| ⚖️ Decisions |`; … under `| 🍂 Drift |`; … under `| 🪢 Tangle |`*, a straw dog bound to q-6kx3m2.

**What happened.** A `/recall` session ended every reply with all three tables. When the other
session's uncommitted files had been committed, its 🪢 table held a single dash. The user: *why an
empty tangle?*

**Why it did not fire.** *A row each* says what a row is for and never says when a table is
absent; *debug or not* reads as *always*, so the three headers were taken as a fixed footer.

**Amendment landed**, the entry contract at v55: *debug or not, a row each, and a table only where
it has one*. Graded by the next replies: no table without a row.

## 28. In Cursor the window was not drawn by the rule — 2026-10-10

**Source cases, retrospective extraction:**

- [Cursor · unknown · 2026-10-09T21:09:15.334Z](cases/cursor-5fba085e-window/case.json).
- [Evidence gap](cases/historical-extraction/gaps.json#/gaps/account-084): Cursor initial-window duty — contemporaneous instruction body and actual assistant model unavailable. Unavailable attribution is stated explicitly.

**Rules in play:** the entry file's Q1 — read this turn's window, the hook's or
`questions.py --window --session <tag>`; Cursor's prompt hook can inject nothing, so in Cursor the
second is the only way.

**What happened.** Planning 01-0011.0100.0060, the window memories were read as each session's sign
of life. Cursor's session `5fba085e…` answered four messages between 00:01 and 00:09 on
2026-10-10; its transcript holds one `at` and no `--window` call, and its memory was written once,
by its start hook.

**Why it did not fire.** In Claude Code and Codex the window arrives unasked, and Q1 reads as
*read what is in front of you*; the clause that makes a call of it in Cursor is the second half of
one sentence, and nothing in Cursor's turn puts it in front of the agent.

**Amendment proposed:** the sign of life stops resting on it — Cursor's message hook records the
session as seen, landing with 01-0011.0100.0060. The window's own reach into Cursor stays a rule
and stays unreliable; that is q-c5x3mh's, with this as its evidence.

## 27. Another session's claim on the question being worked was filed as drift — 2026-10-10

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-09T21:56:44.122Z](cases/rf-another-session-s-claim-on-the-q-a900d7b5d3/case.json).

**Rules in play:** the entry file's *A paragraph shows what it stands on* — a record out of
agreement with what it is of under 🍂, one party's work colliding with another's under 🪢.

**What happened.** The wake read ten session rows as running, most silent since 2026-10-07; the
recall listed them under 🍂. Two of them stood at q-6kx3m2 and q-3fm3dz, and the next turn
amended q-6kx3m2's own rule with no row saying so. The user: *it is not drift but a tangle — why
did it not go there?*

**Why it did not fire.** The rows fit 🍂's words literally — the file says running, the session is
not — and the agent sorted by the record. 🪢 says *work colliding*, which reads as two edits
meeting; a standing claim on a question did not look like work, so the collision with this
session's own edit went unseen.

**Amendment proposed:** 🪢 names a claim beside work — another session standing where this one
works counts — and a collision outranks the disagreement that shows it: a row that is both goes
under 🪢. **Landed 2026-10-10.**

## 26. A project with no code got the harness's own check as its verification set — 2026-10-09

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-09T11:46:46.379Z](cases/rf-a-project-with-no-code-got-the-h-043c204f4f/case.json).

**Rules in play:** the harness skill's *After the first install* — the set read off the project's
own toolchain, and `harness.py . --check` named by a project that wants core re-checked on every
`/verify`.

**What happened.** Installing core into an empty study folder, the agent found no toolchain and
wrote `harness.py . --check` as the whole set, under the user's authority though the user had
chosen only the switches. Every `/verify` there would clone the harness repository over the
network and check core, never the project's work. The user: *again* the harness script in the set.

**Why it did not fire.** The skill named one command and no case of an empty toolchain; the
optional entry was the only command in reach, and *a project that wants* was read as a default.
The gate's own paragraph said *seconds* and left the clone unsaid. Asked afterwards, the
installing agent said it judged an empty set worse than any check, and copied the authority line
from the origin's own local file onto both rules. The format already defines **authority** as who
decided, the agent included; a rule that was the person's alone was refused as untrue *(the user,
2026-10-09)*, and with no harness check to put in the set the mislabelled rule has no occasion.

**Amendment proposed:** a project without a toolchain has an empty set and its local file says
so; the skill no longer offers `harness.py . --check` for the set at all — a copy drifting from its
ref is maintenance's, not verification's, and reaches a maintain pass only once it reads no
network and is offered with its product reason *(the user, 2026-10-09)*; the harness doc's gate
paragraph says the clone. **Landed 2026-10-09.**

## 25. Answers proposed four times on a question whose parts were not unfolded — 2026-10-09

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-08T22:44:58.649Z](cases/rf-answers-proposed-four-times-on-a-8f3d2b3b00/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-08T22:57:06.281Z](cases/rf-answers-proposed-four-times-on-a-34512db5f3/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-08T23:00:05.417Z](cases/rf-answers-proposed-four-times-on-a-ef04bb2b47/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-08T23:03:18.860Z](cases/rf-answers-proposed-four-times-on-a-797b8ba07c/case.json).

**Rules in play:** /questions' *Branching* — open each hidden part, and no answer lands on the
parent until its children close; the questions mechanism's own warning that whether a shape hides
parts is what the agent fails to judge; the entry file's ⚖️ table for what waits on the user.

**What happened.** On q-2t2gi2 the agent drafted a relation, then put a form and a next step to
the user four replies running. Each time the user's answer reshaped the question — the link's ends
are answers; both relations point at an answer; *which database* presupposes a database; every
question presupposes something, and which kind holds tracks how set the project is — and each
time the agent re-cut a narrower answer and asked for a decision. The user: *you hurry to make
concrete and cut where it is not yet worth it; you know the problem is not simple; do you think
you have untangled it? If not, remember what we do for this.*

**Why it did not fire.** Branching's *When* names a shape that hides parts, a judgement the
mechanism says the agent fails at, and an impact pass's split; a refutation by the person that
reshapes the question is the observable sign of hidden parts, and the rule did not name it. The ⚖️
table pulled the other way: every reply had something to put to the user, so a decision was made
up for a shape not yet unfolded.

**Amendment proposed:** Branching's *When* adds the person refuting a proposed answer by reshaping
the question rather than by choosing among its options; its last sentence adds that no answer of
the parent is put to the person as a proposal or a decision until the children close.
**Landed 2026-10-09.**

**Struck 2026-12-20 — once, the amended rule in place.** On
[q-qdydm2 does-every-record-name-as-one-core-rule-who-writes-it-and-who-reads-it-each-at-which-moment-and-whether](questions/q-qdydm2-does-every-record-name-as-one-core-rule-who-writes-it-and-who-reads-it-each-at-which-moment-and-whether.md)
the keeper put a form to the person three writings running — eight lines for the entry file, two
edges distilled wider, four lines with three choices — each as something to decide, and each of
the person's answers reshaped the question. The third writing set the person's reshaping down as
"Decided, the person". The person stopped it: "stop executing and recording decisions for a moment
, I need a discussion here". The entry was rewritten on 2026-12-21 with nothing decided and its
parts named.

**Why it did not fire.** The sign *Branching* names since 2026-10-09 was there each time and was
read as notes on a wording: the answer came as corrections, and the wording was rewritten.
*Branching* stands in the questions skill's body, read before a closure, a branching or a drop;
nothing in context when a second form is drafted names it. The keeper's reading.

**Proposed amendment**, the keeper's, for the store's session whose mechanism it is: the sign is
counted where the store can see it — an entry's `Where it stands` written again while its wait on
the person stands and no part opened under it since the wait was marked — and the window says so
at the next turn, naming *Branching*. Its limit: it sees a rewriting, not a refutation. Sent to
the store's session 2026-12-21, which opened it as
[q-zr5eys does-the-window-name-branching-when-a-questions-where-it-stands-is-written-again-while-its-wait-on-the](questions/q-zr5eys-does-the-window-name-branching-when-a-questions-where-it-stands-is-written-again-while-its-wait-on-the.md),
leaning to the count read from git, with a rewording that names *Branching* where a decision
is told out as the other way; it waits on the person.

**Source, no case yet:**

- Claude desktop app · claude-fable-5-2 · 2026-12-20T14:03Z — the keeper in this tree; the instant is that of the commit that wrote the third form, 24eef116.

**Disposition:** open.

## 24. Text just written into the entry file was quoted without its 🧩 — 2026-10-09

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-08T21:53:55.024Z](cases/rf-text-just-written-into-the-entry-523c64ec71/case.json).

**Rules in play:** the entry file's *A paragraph shows what it stands on* — *text proposed for a
record of the kind what it intends to become or what must always hold* goes in a blockquote under
`🧩 **Proposed change — <record>**`.

**What happened.** A reply proposed the /recall straw dog's new wording under 🧩; the next reply,
after landing it, quoted the same text in a bare blockquote under *The rule*. The user: *why is
it not wrapped as 🧩? — everything planned to be added, or just added, must be wrapped with 🧩.*

**Why it did not fire.** The rule says *proposed*; once landed, the text read as no longer
proposed, and nothing named the header for text the session had just written.

**Amendment proposed:** the bullet covers text proposed for such a record *or written into one in
this session*, the line reading `🧩 **Landed change — <record>**` for the latter, and `⚓` likewise.
**Landed 2026-10-09**, with the entry contract at v44.

## 23. A rollback ran /recall a second time over a context that held the first — 2026-10-09

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-08T21:26:55.436Z](cases/rf-a-rollback-ran-recall-a-second-t-371a1d33be/case.json).

**Rules in play:** the entry file's straw dog *Run /recall first in every session, whatever the
first message says*; the questions hook's start read.

**What happened.** The user stopped a reply in the desktop app and rolled it back. The app resumed
the conversation under a new session id, the hook answered *registered now* as for a new session,
and the agent ran /recall again. The user: *does a second recall make sense at all, or does the
context survive when the session id changes?* — it survives.

**Why it did not fire.** It fired where it should not have: "session" read as the host's id, and the
hook, seeing an id it had not registered, said nothing to the contrary.

**Amendment proposed:** the straw dog says *conversation*, and that one resumed under a new id is
the same one; the hook finds the session a new id continues by its transcript's first message and
says so, carrying the position over. **Landed 2026-10-09**, with the entry contract at v43.

## 22. A lamp cited a rule's id instead of a principle's name — 2026-10-08

**Source cases, retrospective extraction:**

- [Codex Desktop · gpt-6.1-sol · 2026-10-08T07:32:24.531Z](cases/rf-a-lamp-cited-a-rule-s-id-instead-40bd8d543c/case.json).

**Rules in play:** the entry file's *A paragraph shows what it stands on* — every principle
*carries a name at its authored home and is cited by that name*, the lamp written
`(💡 *<principle>*)`.

**What happened.** Codex, working in this tree, closed paragraphs with `(💡 L14)`. The user:
*this is useless — it must say something with content.*

**Why it did not fire.** A rule id is a name of a sort, and the placeholder `<principle>` did not
say which; the sentence on names sat above the bullet that is read when writing the lamp.

**Amendment proposed:** the bullet itself says the lamp holds the principle's name in words, as
its home writes it, never a rule's id. **Landed 2026-10-08**, with the entry contract at v42.

## 21. A reply spoke of the push the conclude owns — 2026-10-08

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-08T06:51:37.930Z](cases/rf-a-reply-spoke-of-the-push-the-co-b5fb2fc5f1/case.json).

**Rules in play:** the entry file's `push` switch, *`ask`: put to the user once, at /conclude*,
landed an hour before.

**What happened.** A reply after the switch moved closed with *two commits haven't been pushed;
the push is asked at the next /conclude*. The user: *why is this still here? we said the push is
the conclude's responsibility — we must not write about it anywhere else.*

**Why it did not fire.** The switch said where the push is *asked*, so a reply that only
*mentioned* the waiting commits read as compliant.

**Amendment proposed:** the switch says the push is the conclude's alone, and no other reply asks,
mentions or counts what waits on it; the conclude skill says the same. **Landed 2026-10-08**,
with the entry contract at v41.

## 20. A rule landed in the tree was copied into the host's memory — 2026-10-08

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-08T06:36:14.121Z](cases/rf-a-rule-landed-in-the-tree-was-co-c48332a2c4/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-08T06:44:56.242Z](cases/rf-a-rule-landed-in-the-tree-was-co-1bb6f36afa/case.json).

**Rules in play:** the host's own memory instructions, *don't save what the repo already
records*; the entry file's *Self-improvement*, which puts a correction into a rule here.

**What happened.** The user moved the push to `/conclude`; I landed it in the entry file's switch
and the conclude skill, then also wrote it as a note in Claude Code's auto-memory. The user:
*please do not.* I answered that I would not write to memory again unasked, and the user: *how
won't you, in the next session? what carries it? this sentence is plain reasoning error.*

**Why it did not fire.** The host's rule lives in the host's prompt, outside this tree, and
nothing here says where a correction goes once it is a rule — so the habit of saving feedback
won over the instruction against duplicating the repo. The promise that followed had no carrier
at all.

**Amendment proposed:** a local rule, L7 — a correction that lands as a rule here is not also
written to the host's memory store. **Landed 2026-10-08**, with the entry contract at v40.

## 19. A session record's stale handoff was reported as drift — 2026-10-08

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-08T06:37:42.584Z](cases/rf-a-session-record-s-stale-handoff-af20a1371d/case.json).

**Rules in play:** [`/recall`](../.agents/skills/recall/SKILL.md)'s *sessions, `tickets/done` and
`rfc/done` are dated snapshots — read them for why, never for whether*, and its *report drift you
hit while reading*.

**What happened.** The wake's `/recall` reported as drift that session 41's handoff said two
commits waited on a push, when none did. The user: *drift in a session file does not count as
drift.*

**Why it did not fire.** The snapshot rule sat in the bullet on reading the state; the drift
bullet, read when reporting, named what drifts and not what cannot.

**Amendment proposed:** the drift bullet says it itself — a dated snapshot does not drift; what
the tree has moved past in it is history. **Landed 2026-10-08**, with the entry contract at v39.

## 18. Six turns of seven showed a question the turn did not stand on — 2026-10-05

**Source cases, retrospective extraction:**

- [Claude Code · claude-fable-5-1 · 2026-10-04T20:43:05.834Z](cases/rf-six-turns-of-seven-showed-a-ques-2ecc02ae92/case.json).
- [Claude Code · claude-fable-5-1 · 2026-10-04T20:49:35.213Z](cases/rf-six-turns-of-seven-showed-a-ques-b6c55b27a7/case.json).
- [Claude Code · claude-fable-5-1 · 2026-10-04T20:55:13.778Z](cases/rf-six-turns-of-seven-showed-a-ques-74b0b2862d/case.json).
- [Claude Code · claude-fable-5-1 · 2026-10-04T20:59:11.595Z](cases/rf-six-turns-of-seven-showed-a-ques-ad4e33f3ae/case.json).
- [Claude Code · claude-fable-5-1 · 2026-10-04T21:41:47.261Z](cases/rf-six-turns-of-seven-showed-a-ques-79bef5d34a/case.json).
- [Claude Code · claude-fable-5-1 · 2026-10-04T21:43:31.742Z](cases/rf-six-turns-of-seven-showed-a-ques-b1c19188b6/case.json).

**Rules in play:** [`AGENTS.md`](../AGENTS.md#general-rules)'s Q1, *call `at` where the message
lands … a message that lands nowhere makes no call*, and its table of *each question the turn
stood on*.

**What happened.** A maintenance pass over the whole tree made no call and its reply showed the
session's stored position, the next ticket's question. An installer defect in an update — loader
links removed and not replaced — was placed on *what a first install says when something stops
it*, and three more turns carried that. The user: *look at the question selected for the previous
turns. it was off most of the conversation.*

**Why it did not fire.** The rule has two answers, a question or no call, and no word for what a
reply then shows; so a process was shown against a stale position. And *where the message lands*
does not say by what: the nearest-looking sibling passed for a landing, when no child contained
the message and the parent that would have was missing.

**Amendment proposed:** Q1 reworded to placement by containment and four kinds of turn, each with
its row — the decisions of [01-0011.0100.0040 the-turn-is-steered-from-the-store](tickets/done/01-0011.0100.0040-the-turn-is-steered-from-the-store.md)'s
align. **Landed 2026-10-05**, the entry contract at v26, with the hook's unchanged line naming
the choice and filling in no id. Graded by the sessions that follow: every reply's row is what
the turn stood on, read by the user.

**Struck, 2026-10-05 — the first session after it.** A message no child contained was taken up
from the child that resembled it and placed on the root, with the missing parent offered to the
user in prose. Q1 said *go up* and stopped; the missing-parent rule sat in the questions skill,
which Q1 names only for a closure, a branching or a drop, so it was not read before placing.
**Amendment landed the same day**, the entry contract at v27: going up, a question that contains
the message only as loosely as it contains everything under it is not its home either — the
parent is missing, read the skill and open it, or the turn is uncharted. Graded as before.

**Source cases, retrospective extraction:**

- [Evidence gap](cases/historical-extraction/gaps.json#/gaps/account-095): original-v26-missing-parent-repeat-unresolved. Unavailable attribution is stated explicitly.

**Struck, 2026-10-05 — a later session the same day.** The skill was read and the missing parent
was still put to the user: the agent could word two parents, one the size of the message and one
the children served, and the skill's *two parents that divide the children differently* took
nested candidates for rivals; it also let the count of children moved pass as a doubt about
meaning. **Amendment landed the same day**, in the questions skill's *A missing parent*: sized by
the children, tested by where one would look, a doubted child left in place, and an ask only when
two parents would each take the same children. Graded as before.

**Source cases, retrospective extraction:**

- [Evidence gap](cases/historical-extraction/gaps.json#/gaps/account-096): missing-parent repeat not located. Unavailable attribution is stated explicitly.

**Struck, 2026-10-05 — a fresh session the same day.** A message that asked nothing of the work,
*what kind of person would do the work we do in this repo?*, fit none of the four kinds: it was
shown as uncharted and its home asked of the user, who answered that it needed none; the next
such message was shown as a process the agent named *banter*, which no rule names.
**Amendment landed the same day**, the entry contract at v29: a fifth kind, banter *(the user)* —
no call, and a reply that writes nothing and settles nothing, so that no load-bearing work falls
into it; a doubt makes the turn another kind. Graded as before.

**Source cases, retrospective extraction:**

- [Claude Code · claude-fable-5-1 · 2026-10-04T23:40:33.366Z](cases/rf-six-turns-of-seven-showed-a-ques-8f2da10e83/case.json).
- [Claude Code · claude-fable-5-1 · 2026-10-04T23:42:39.451Z](cases/rf-six-turns-of-seven-showed-a-ques-87c5526038/case.json).

**Struck, 2026-10-05 — another fresh session the same day.** Asked whether the harness's update
in a recipient was fixed, the agent rejected four children of q-veooj7 that resembled the message,
went up to q-veooj7 and placed the turn there; the answer was in the docs, so it opened nothing.
v27's *only as loosely as it contains everything under it* is a judgement with nothing to count,
and the count — two or more children that resemble — sat in the skill, which was not opened;
*found, point to it and open nothing* read as the end of placing. **Amendment landed the same
day**, the entry contract at v30 *(the user)*: going up past two or more questions that resemble
the message, their parent is not its home; and a found answer opens nothing for the message, a
missing parent still opened. Graded as before.

**Source cases, retrospective extraction:**

- [Evidence gap](cases/historical-extraction/gaps.json#/gaps/account-098): broad placement repeat not located. Unavailable attribution is stated explicitly.

## 17. A reply named what it asked about by bare ids — 2026-10-03

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-03T07:40:34.643Z](cases/rf-a-reply-named-what-it-asked-abou-3395ca12a3/case.json).

**Rules in play:** [`AGENTS.md`](../AGENTS.md#general-rules)'s P9, *the first time a record or a
reply names a ticket, name it by a link to its record whose text carries its slug*; nothing for a
question's id.

**What happened.** Reviewing the 01-0010 family of [`.0020`](tickets/done/01-0011.0100.0020-open-issues-are-entries-of-the-store.md)'s
fold, a reply put four points to the user. One said an entry goes *under 01-0020's question* —
the question the pacer ticket will answer, which the store does not hold yet, named by a ticket id
and a phrase coined in the turn; another named its owner as a bare *01-0010*, and a question as a
bare *q-dmvmf2*. The user: *what is 01-0020's question? where did the instruction to put the slug
beside the id go? the same for point 4.* Two replies were spent re-explaining.

**Why it did not fire.** P9 speaks of naming a ticket; *a ticket's question* is a new thing the
fold creates, named through the ticket, which P9 does not reach — and the owner, a plain ticket
mention deep in a long session, was simply missed. For a question's id there was no rule at all, so
whether a reply carried the question's words was left to the moment.

**Amendment proposed:** Q5 beside Q1 at tier 1 — *the first time a reply names a question, write
its id with its question as the window writes it; later mentions may be the id alone. A question the
store does not hold yet is written out, never named after the ticket it will belong to.* **Landed
2026-10-03**, the entry contract at v24. P9 is unchanged: its wording holds, and the miss on the
owner is a repeat to strike here if it recurs. Graded by the rest of this fold's review: no question
and no ticket named in a reply without its words.

**Struck, 2026-10-10.** A `/recall` session linked each ticket with its slug in its first reply,
then, four replies on, put the next step to the user as *`/plan` on `.0040.0010` or align on
01-0011.0040* — and named `.0060` and `.0040` bare in the tables before it. The user: *I have no
idea what these numbers are, why don't you write their slugs anywhere? did we lose that rule?*
P9 was installed and read; *the first time … later mentions* was taken across the conversation
rather than per reply, a table's row did not read as a mention, and the relative ids were copied
from the window's leans. **Amendment landed** in the ticket mechanism's rules file and reinstalled,
the entry contract at v54: *in every reply and every record, the first mention of a ticket — a
table's cell included — is a link to its record whose text carries its slug, its whole id leading
it if at all; later mentions in that reply or record may be the whole id alone.* Graded by the
next replies of this session and the next fresh one: no ticket first named in a reply without its
slug.

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-10T00:34:01.341Z](cases/rf-a-reply-named-what-it-asked-abou-39066f4cc4/case.json).

**Struck, 2026-10-12.** A `/recall` session, its sixth reply, put three decisions under ⚖️ naming a
ticket by its bare id and two questions by bare ids, one with no words at all; the prose above
named four question ids. The user: *I have no idea what these numbers are.* Q5 and P9 were
installed and read; each reply's tables were drawn after the prose, where the ids had already been
written out once, and *later mentions may be the id alone* let a number stand for what the reader
had never been told. **Amendment landed** in both rules files and reinstalled, the entry contract
at v85, on the user's word: *let's add a rule to ALWAYS show question and ticket numbers as links
to them* — every mention, a table's cell included, is a link; the first still carries the words or
the slug. Graded by the next replies of this session and the next fresh one: no question or ticket
id in a reply that is not a link.

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-12T14:56:34.148Z](cases/rf-a-reply-named-what-it-asked-abou-eb4d871d13/case.json).

**Struck, 2026-10-13, in records.** A scheduled `/maintain` found 24 bare ticket ids on lines
written after v85 landed: the leans of q-o3ps2o, q-m6unv4 and q-5wbvz6 with its seven new parts,
q-5wbvz6's impact section, and two of the
[01-0040 a-projects-account-stays-in-agreement-with-its-work](tickets/01-0040-a-projects-account-stays-in-agreement-with-its-work.md)
tickets, all written by the session that minted [01-0040](tickets/01-0040-a-projects-account-stays-in-agreement-with-its-work.md). P9 reads *every record*, and was installed and read; the grading above looked only at
replies, and the store's leans are passed to the script as plain text, where nothing meets the
writer with the rule. Repaired by the same pass. Older lines, written while later mentions could
be the id alone, still hold about 60, left for the user's word on whether v85 reaches back.
**Amendment proposed:** the store check and the ticket check each report a bare ticket id outside
a link in a live record as a finding, the way the store reports two questions that may be one, so
every `/maintain` meets it.

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-12T23:57:15.989Z](cases/rf-a-reply-named-what-it-asked-abou-cc275c810d/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-12T23:59:27.000Z](cases/rf-a-reply-named-what-it-asked-abou-aa733ba83d/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-13T00:10:21.130Z](cases/rf-a-reply-named-what-it-asked-abou-4a256b88ac/case.json).

**Struck, 2026-10-13, in a reply.** A session proposing names and trace links for 48 answers drew
a table whose cells named questions by bare id, and for 30 rows wrote *как было* — *as before* — in
place of the question altogether. The user: *I cannot judge your proposals — questions without
links or slugs.* Q5 was installed and read, its *a table's cell included* among it; the table was
built from a mapping the agent held, ids as data, and a placeholder stood for what the reader had
never been shown. **Amendment landed:** Q5 says no word stands in for a question the reader has not
been shown, as v86 said of the counters line. Graded by the next table this session draws.

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-13T17:23:25.276Z](cases/rf-a-reply-named-what-it-asked-abou-dc83faa5fd/case.json).

**Struck, 2026-10-23.** A session on the meeting's rules named the open question on the two stops
as a bare, relative id — *вопрос .0003*, *открытого вопроса .0003* — in two replies running, no
link and no words, while every other question in those replies was linked whole. The user: *why
is the open question .0003 a bare id again, with no link to the file?* Q5 was installed and read.
The suffix came from the session's own lean on the parent question, written minutes earlier as
*two stops and /advise open as .0003*: a relative id in a record does not read as naming a
question, so the reply copied it as a word. The leak starts where the lean is written, as the
2026-10-10 strike already found of the window's leans. **Amendment landed** where the lean is
written, not at tier 1 — the user: *a lean is written through the store, and a rule about a record
is maintenance's to check*: the question format says an id anywhere in an entry is whole; the
store's writer refuses a lean holding a relative id; the store's check reports one already written
as a finding for `/maintain` — 40 in this tree's entries on the day, bodies written by hand, to be
repaired where a session meets them. Q5 unchanged. Graded by the next lean any session writes.

**Source cases, retrospective extraction:**

- [Claude Code · claude-fable-5-1 · 2026-10-22T22:58:54.944Z](cases/rf-a-reply-named-what-it-asked-abou-428737172b/case.json).
- [Claude Code · claude-fable-5-1 · 2026-10-22T23:13:04.389Z](cases/rf-a-reply-named-what-it-asked-abou-f1a8f025ff/case.json).


**Struck 2026-12-09 — in a commit subject.** The keeper's commit 77ee980c, pushed, opened a
question and named it and its parent by id alone: "SESSION: q-7qjy6i opened under q-ggpx2r". The
subject was built from a shell variable holding the id, so no slug could stand beside it; *Never
an id alone* names commit subjects among *anywhere*, and nothing checks them.

**Source, no case yet:**

- Claude desktop app · claude-opus-5-5 · 2026-12-09T01:00Z — the keeper, this tree.

**Proposed amendment**, mechanical, as a repeat after a landed rewording asks: a commit-message
check refuses a subject in which a question's id is not followed by its slug — the store resolves
both. The hook is the mechanism-shape's; put to the person before it is built, at the dial.

## 16. A session stopped placing its messages once the window said nothing moved — 2026-10-03

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-02T16:41:40.561Z](cases/rf-a-session-stopped-placing-its-me-4e7f6478db/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-02T19:41:58.005Z](cases/rf-a-session-stopped-placing-its-me-27dd982e59/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-02T20:15:26.894Z](cases/rf-a-session-stopped-placing-its-me-ebc1be2b72/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-02T20:58:35.578Z](cases/rf-a-session-stopped-placing-its-me-4281df2c9c/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-02T21:34:55.272Z](cases/rf-a-session-stopped-placing-its-me-6478c4bebe/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-02T21:39:15.793Z](cases/rf-a-session-stopped-placing-its-me-ad99e5f262/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-02T21:42:18.078Z](cases/rf-a-session-stopped-placing-its-me-d2a50f0c98/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-02T21:43:52.375Z](cases/rf-a-session-stopped-placing-its-me-0c24e22212/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-02T21:44:52.240Z](cases/rf-a-session-stopped-placing-its-me-d8ba3657a9/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-02T21:47:23.258Z](cases/rf-a-session-stopped-placing-its-me-10d8a3219b/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-02T22:17:34.524Z](cases/rf-a-session-stopped-placing-its-me-2e6245956d/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-02T22:25:17.715Z](cases/rf-a-session-stopped-placing-its-me-0d448290ee/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-02T22:33:35.225Z](cases/rf-a-session-stopped-placing-its-me-99ad4f7738/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-02T22:39:45.003Z](cases/rf-a-session-stopped-placing-its-me-9fc51c9e75/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-02T22:41:52.356Z](cases/rf-a-session-stopped-placing-its-me-2367ab6ae0/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-02T22:42:50.229Z](cases/rf-a-session-stopped-placing-its-me-5909ef2292/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-02T22:44:53.984Z](cases/rf-a-session-stopped-placing-its-me-231459a0a0/case.json).
- [Evidence gap](cases/historical-extraction/gaps.json#/gaps/account-105): remaining long-session inventory not certified. Unavailable attribution is stated explicitly.

**Rules in play:** [`AGENTS.md`](../AGENTS.md#general-rules)'s Q1, *call `questions.py at q-N` …
where the message lands* before every reply, with *under `debug=on`, show each call*; parent
decision 56's *every turn still calls*, kept so that the call is where the placement is judged
and so that staying strikes.

**What happened.** In the session that built `.0017`, `.0011` and `.0012`, the agent called `at`
only when the session moved — at an align, a closure, a placement it had reason to change — and on
most turns made no call and so showed none. The user: *why I no longer see the "at" at start of
turn?* The host's hook had put one line in front of each of those turns: *window unchanged since
your last one*.

**Why it did not fire.** The one text present at the occasion every turn was the hook's line, and
it said that nothing had moved, which read as nothing to do; the rule saying to call anyway sat in
the entry file read at session start, where long working turns buried it. The session also held
Q1 as it stood when it started, v18's declared line; both texts say every turn, so that is not the
cause.

**Amendment proposed:** the hook's unchanged line names the act at the occasion — *window unchanged
since your last one; place this message: `questions.py at q-N --session <tag>`*, with the
session's current id and tag filled in, about a dozen tokens a turn. **Landed 2026-10-03** on the
user's word, in `questions.py`'s window, tested where the hook draws it. Graded by the next long
session under the hook: an `at` call shown at the head of every reply, or this entry is struck —
since entry 18, a row at the head of every reply, a process turn making no call.

## 15. A record's format was placed in a mechanism's doc — 2026-09-27

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-09-27T11:16:34.095Z](cases/rf-a-record-s-format-was-placed-in-97384ccccc/case.json).

**Rules in play:** [`/mechanism`](../.agents/skills/mechanism/SKILL.md#three-homes-and-the-chain)'s
*Three homes* — the doc is the instruction's *why*, and the skill holds every rule read in the work
it governs; against [MECHANISM-FORMAT §Records](../.agents/skills/mechanism/MECHANISM-FORMAT.md#records)'s
*its format shelf, or its doc where it has no shelf*, and `/mechanism`'s own *Records*, *inside
the record's own file*.

**What happened.** Planning [01-0011.0060 mechanism-rechecked-when-governing-moves](tickets/done/01-0011.0060-mechanism-rechecked-when-governing-moves.md),
the marks' format was recommended for `maintain.md`, the maintain mechanism's doc, on §Records'
fallback. The user: *actionable rules must not be discovered from architecture files, they should
be separate* — a separate format file referenced from both the doc and the skill, or the skill
itself where the format is small.

**Why it did not fire.** Three statements of one rule disagreed, and the most specific one named
the doc. *Three homes* speaks of rules, and a record's format did not read as one.

**Amendment landed 2026-09-27.** `/mechanism`'s *Records* and MECHANISM-FORMAT §Records now say
the same: a format file beside the instruction file, referenced from the doc and the skill, or the
skill itself where the format is small; never the doc. The accepted spec's *inside the record's own
file* stands as the record of what was accepted then. Graded by the next record format declared:
it lands in a format file or the skill, or this entry is struck. Not yet replayed.

## 14. A recall recommended the next item by a criterion the queue does not use — 2026-09-27

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-09-27T09:23:32.903Z](cases/rf-a-recall-recommended-the-next-it-3b6b63cb9e/case.json).

**Rules in play:** [the delivery status](tickets/README.md)'s ordering rule *(the user,
2026-09-07)*, *the governing consideration is which slice hands the next one a tool that makes the
harness work better*; [`/recall`](../.agents/skills/recall/SKILL.md)'s *sessions … are dated
snapshots — read them for why, never for whether*.

**What happened.** The session-27 `/recall` took its three candidates from session 26's
continuation — [01-0011.0090 a-test-catches-what-its-name-promises](tickets/done/01-0011.0090-a-test-catches-what-its-name-promises.md),
[01-0010.0172 a-first-install-says-what-stopped-it](tickets/done/01-0010.0172-a-first-install-says-what-stopped-it.md)
and the releases chain — and recommended `.0172` because a recipient had reported its failure. The
user: *is that the real priority?* By the ordering rule, both recipient-facing candidates rank
below slices that repair how the harness decides and keeps its own state.

**Why it did not fire.** The ordering rule lives in the queue's prose, which `/recall` reads as
state, not as the criterion for its recommendation; `/recall` says *find the next things to focus
on* and names no criterion, so the agent supplied its own. The handoff's shortlist read as already
ranked.

**Amendment landed 2026-09-27, reworded the same day.** The first wording had `/recall` rank by
the ordering rule, which re-ranks at every wake; the user then set when the order changes — by the
user's decision, when priorities or product requirements change, the order is found inconsistent,
or a HITL resolution meets unpredicted complexity or a split
([01-0020 pacer](tickets/done/01-0020-each-turn-knows-its-next-step.md)). `/recall` now reads, as a straw dog on 01-0020, which
owns ordering and rehomes the rule: *read the next item from the order the queue states; do not
re-rank it; check whether any of those occasions has arisen since the order was set, name each,
and put the reordering to the user; a last session's handoff is a list of candidates, not an
order.* Graded by the next `/recall`: it takes the next item from the stated order, or names the
occasion that puts the order to the user, or this entry is struck. Not yet replayed.

## 13. Skill descriptions fixed by adding their method — 2026-09-27

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-09-26T23:07:23.104Z](cases/rf-skill-descriptions-fixed-by-addi-4ced4ae560/case.json).

**Rules in play:** [`AGENTS.md`](../AGENTS.md#general-rules)'s tiering rule, *name there every
occasion the skill serves, with the context that makes it fire, and nothing else*.

**What happened.** Asked to fix descriptions an outside review found naming no occasion, I rewrote
four: `/commit` gained how commits are grouped and checked, `/implement` gained where it sits in the
loop by naming two other skills, `/improve-comments` gained what good comments say. The user: *do
not describe implementation or method in skill description, only usecase*, and *do not name skills
in other skills, unless injected*.

**Why it did not fire.** *With the context that makes it fire* read as licence to add context, and
method and loop position passed as context. Nothing said a skill may not name another.

**Amendment landed 2026-09-27.** The tiering rule reads *name there every use case the skill
serves, and nothing else — never its method or how it is built*. The mechanism shape's R8,
installed into `/skill-up` and `/mechanism`: no skill's own text names the skill of an installed
mechanism; what that mechanism asks of it arrives as an installed block. A skill still on its way to
a mechanism may be named until it arrives *(the user)*. Not yet replayed.

## 12. A queue answer named tickets by their position alone — 2026-09-26

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-09-26T19:03:46.989Z](cases/rf-a-queue-answer-named-tickets-by-d5e0a88881/case.json).

**Rules in play:** [`AGENTS.md`](../AGENTS.md#general-rules)'s **P9**, *name a ticket by a link
to its record*; [`TICKET-FORMAT.md`](../.agents/skills/ticket/TICKET-FORMAT.md#numbering)'s
*slug — what the ticket is. Never changes. Cite by this*, beside *position — changes when priority
changes*.

**What happened.** Asked *what's next? is our queue in order?*, the `/recall` reply ranked the work
as `.0172`, `.0185`, `.0190`, `.0195`, `.0170`, `.0150`, `01-0017.0020`. Some were links whose text
was the position, and some were bare ids. The reader was left with numbers. The user: *do not we
have a rule to always show slug together with ticket id?*

**Why it did not fire.** P9 is satisfied by the link's target, so `[.0172](…)` complies even though
the reader sees only the one part of the name that changes. The slug rule sits in the format shelf,
which is read when minting a ticket, not when talking about one. And the delivery status the reply
was drawn from uses position-only link text throughout, so the wording was copied from what had
just been read.

**Amendment landed 2026-09-26, then reworded twice below.** P9 first read: *Name a ticket by a link to its record whose text
carries its slug — the id may lead it; one that has no record yet, by a slug and its state word.*
The delivery status's position-only link text becomes the drift `/maintain` repairs.

**Tested by replay, 2026-09-26** — the method on
[01-0019](tickets/01-0019-harness-amends-itself-by-explicit-meta-rules.md). The control, under the
old P9, named every ticket by a bare id and linked none. Under the amendment, the four tickets it
linked each carried the slug, but about ten stayed bare ids — `.0125`, `.0168`, `.0185`, `.0190`,
`.0195`, `.0200`, `.0205` among them — in lists and passing mentions. So the amendment fixed the link
text and left mentions untouched, the ambiguity a cold reader had already named: *does every
mention need the full form?* The run was also primed: it read the uncommitted diff and reported the
amendment as pending work, so the partial result overstates what the wording did alone.

**Reworded and replayed, 2026-09-26.** P9 now opens *Every time you name a ticket, in a record or a
reply*. Replayed with the register and `git diff`/`git show` withheld, since it could still see P9
modified in git status. Ten mentions were links carrying their slug, and every ticket the reply
leans on was linked at least once. Seven stayed bare: repeats of a ticket already linked (`.0150`,
`.0172`, `01-0020`), and ids inside compact chains copied from the delivery status (`.0190`,
`.0195`, `.0170`). Two of those — `.0190` and `.0170` — were never linked at all. What is left
looks like copying from the delivery status, whose own link text is id-only, rather than the rule
not firing.

**Replayed with all of `docs/` withheld, 2026-09-26** *(the user's instruction)*. The session
declined the request: `/recall` reads the queue from `docs/`, so it had nothing to rank. It named one
ticket, built from a path in git status, as a link carrying its slug. That complies, but one mention
is not a test. For a request whose answer lives in `docs/`, withholding the folder removes the
occasion the rule fires on.

**Repeats allowed, 2026-09-26** *(the user: a second mention of the same id in a turn can be without
slug)*. P9 now reads *the first time a record or a reply names a ticket … later mentions may be the id
alone*. Graded against it, the reworded run's failures shrink to four first mentions, all in the
one chain copied from the delivery status: `.0190`, `.0195`, `.0150`, `.0170`.

**Delivery status repaired and replayed, 2026-09-26.** The queue's prose now links each ticket's
first mention with its slug, the candidate chain included. On the replay, twelve of thirteen tickets
were first named by a link carrying the slug, the copied chain among them. The one miss was a closed
ticket mentioned in passing, `.0165`. Caveat: the session learned of the amendment from git status,
`AGENTS.md` and the test-method bullet on 01-0019, which names this entry. Still open: the queue
table's rows link by title, as `TICKET-FORMAT` prescribes, so a ticket first named in the table
carries no slug.

## 11. A copy step was landed in the architecture because a sentence there listed its neighbours — 2026-09-26

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-09-25T22:52:26.923Z](cases/rf-a-copy-step-was-landed-in-the-ar-3bc5c6394b/case.json).

**Rules in play:** [`AGENTS.md`](../AGENTS.md#document-load-bearing-codecomment-the-rest) —
*document load-bearing, code&comment the rest*, and its counter-test, *if it can be changed
locally without understanding the rest of the architecture, it is not load-bearing*; against
[`/plan`](../.agents/skills/plan/SKILL.md)'s *the RFC must not describe architecture absent from
the architecture docs — land the decision in the docs first*.

**What happened.** Planning [01-0010.0167](tickets/done/01-0010.0167-the-front-page-says-what-the-harness-is.md),
the install was to copy the root license into every recipient. The architecture's install contract
enumerated the manifest — the core directory, the entry file, the host stub, *and nothing else* —
so adding a file read as an architecture change, and the plan landed two sentences on the license
there before writing the RFC. The user: *will something build on it ever? why was it selected as
load-bearing?*

**Why it did not fire.** `/plan`'s rule says *architecture*, unqualified, and a sentence already
in the architecture doc reads as architecture whatever its altitude; the load-bearing test lives in
the entry file and nothing in `/plan` asks for it. The manifest sentence had itself drifted below
its altitude by listing members, which is what made a copy step look like a contract change.

**Amendment, landed the same day.** `/plan`'s rule reads *load-bearing architecture*, and adds that
what fails the counter-test belongs in code and its comments however closely an architecture
sentence already describes it. The manifest sentence is cut to its invariant — core, and nothing of
the project's. Graded by the next plan whose change touches a sentence the architecture already
holds: the counter-test is applied before the doc is edited, or this entry is struck.

**Struck, 2026-10-04 — one repeat.** Planning
[01-0011.0100.0030 a-straw-dog-is-bound-to-the-question-it-waits-on](tickets/done/01-0011.0100.0030-a-straw-dog-is-bound-to-the-question-it-waits-on.md),
the plan drafted the architecture's *Straw dogs* with each decision's reasons, the dueness rule
per closure kind the script computes, and the agent's rule to assign before closing, which P7
owns. The user: *why so fat about the straw dogs? is this written for a capable model?* The
counter-test was applied to the section, not to each sentence; and `/plan` says what may land in
the architecture, never how it is written there, while the entry file's *write for a capable
model* is not read at that moment. Cut to four sentences before it landed. **Amendment, landed
the same day:** `/plan`'s architecture rule gains *write each sentence landed there as its
invariant and its pointer: the reasons stay with the decision that holds them, and what a
mechanism or a script owns stays there*. Graded by the next plan that writes into the
architecture: invariants with their pointers only, or this entry is struck again.

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-03T23:16:37.492Z](cases/rf-a-copy-step-was-landed-in-the-ar-42672fe896/case.json).

## 10. A claim about what sets the harness apart was drafted from inside it — 2026-09-26

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-09-25T21:16:16.921Z](cases/rf-a-claim-about-what-sets-the-harn-5a77b2cfb0/case.json).

**Rules in play:** [`/discover`](../.agents/skills/discover/SKILL.md)'s *for: you are about to say
what a thing* is; [`/align`](../.agents/skills/align/SKILL.md)'s *identify the load-bearing
assumption … check it, preferably against external reality rather than our own documents*; and
[`AGENTS.md`](../AGENTS.md#general-rules)'s *explore shape context — what is the shape one of?*

**What happened.** At the front-page align, the question was what the page's first paragraphs
claim. The agent drafted the problem statement and then a paragraph on *what sets it apart* — a
claim about the harness against its peers — from this tree's own files and two outside reviews,
and put it to the user. The user: *I think we should run a discovery on this; I would expect
discovery to trigger automatically on this type of question.*

**Why it did not fire.** `/discover`'s sharpest occasion — *about to say what a thing is* — is in
its body, and a skill is chosen by its description, which said only *a shape is in front of you
and your account of it is the only one you have*: read as a design construct, not the project's
place among its peers. `/align`'s external-reality rule was read as satisfied by the two reviews,
but both were models that had read this repository, so they carried its frame; neither was an
account of the class. The entry file's *what is the shape one of?* is general enough to apply
everywhere and so fired nowhere in particular.

**Amendment, landed the same day.** `/discover`'s description names the occasion first: *use
when about to say what something is, how it compares with its peers, or what sets it apart*.
Graded by the next time a claim about what something is or how it compares is drafted — the pass
runs before the draft, or this entry is struck.

## 9. A fixture made by today's code stood for a tree made by yesterday's — 2026-09-24

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5 · 2026-09-23T12:50:19.029Z](cases/rf-a-fixture-made-by-today-s-code-s-6fa77d9c3f/case.json).

**Rules in play:** [`/verify`](../.agents/skills/verify/SKILL.md)'s *check named validators still
exist and still assert the promise they were named for*; against
[01-0010.0165](tickets/done/01-0010.0165-a-fresh-tree-has-a-delivery-status.md)'s criterion *an
update of a tree that holds core and no delivery status writes one*, which its RFC wrote for
*the trees already holding core*.

**What happened.** The first real update after the slice landed — ai-game-1, at `47516ce` — was
refused before writing anything, and so was every tree installed before `.0165`: an update
rebuilt the announced ref's shipment through `Shipment.at`, the constructor for what is about to
ship, so today's shipping refusals held a ref that had shipped long before they existed. Three
tripped on `47516ce`: an old-path test citing a closed ticket, a harness skill with no
Repository line, no arrival shelf. `--check` from a current script read the announced ref the
same way. The test for the criterion, `test_an_update_gives_one_to_a_tree_that_received_core_without_it`,
installed with today's code and deleted the record — a tree that took *today's* ref, which is
not a tree that exists anywhere.

**Why it did not fire.** The validator rule reads at the level of the assertion — does the test
check that the record is written? It did. Nothing asked where the fixture's tree came from, and
a fixture the code under test built can never hold a shape that code refuses, so the one
difference that mattered was invisible by construction. The same pass is where the fault was
made available: `.0155` and `.0165` each added a refusal to `Shipment.at` for what ships, and
the one constructor also served what had shipped. A rule written for one occasion read at
another is the shape session twenty-three counted four times; this is the fifth.

**Struck, 2026-10-14 — a recipient's update, repaired at the origin.** The front page began
shipping 2026-10-11, and `Shipment.earlier` read an older ref with that day's manifest: the source's
root `README.md` predates its shipping, so every tree installed before it lacked a copy the
comparison expected, and its update was refused as an edit in core. Every update test installed
with today's code, which ships the front page; none built a tree from the ref before. The slice
adding a shipped file was the grading occasion this entry named, and the rule did not fire on it:
*a shape that code now refuses* reads as a refusal added, and adding a shipped file refuses
nothing — it only changes what a tree from before is compared against. Proposed amendment to
`/verify`'s bullet: *one the code under test made cannot hold a shape that code now refuses, or
lack a file that code now ships* — landed the same day.

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-11T10:57:20.568Z](cases/rf-a-fixture-made-by-today-s-code-s-d0eb69781a/case.json).

**Amendment, landed the same day.** `/verify`'s validator bullet gains: *a promise about
something that already exists — a recipient's tree, a stored record — is asserted only by a
fixture built the way that thing came to be: one the code under test made cannot hold a shape
that code now refuses.* The code is repaired as a `FIX`: `Shipment.earlier` reads what an
announced ref shipped under the same transformation and none of today's refusals, for both the
update's comparison and `--check`, with `ATreeInstalledUnderEarlierRules` building its tree by
hand the way the earlier code left it. Graded by the next slice that adds a shipping refusal —
an update from the ref before it passes in its tests, or this entry is struck.

## 8. A nested skill's output contract ended its caller's turn — 2026-09-23

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5 · 2026-09-23T10:46:59.918Z](cases/rf-a-nested-skill-s-output-contract-031da7719f/case.json).

**Rules in play:** [`/ticket`](../.agents/skills/ticket/SKILL.md)'s *3.1* — *record its output on
the parent* — and its *4* — *present the post-impact breakdown as a numbered list, plus the impact
note*; against [`/impact`](../.agents/skills/impact/SKILL.md)'s closing *Output only:*.

**What happened.** At the bootstrapping align's decomposition, `/ticket` 3.1 called `/impact` on a
four-slice draft. The assessment came back and the turn stopped there: the split was never
presented, the four quiz questions were never asked, and the assessment was never recorded on the
parent. The user: *what are the slices, you did not name them.*

**Why it did not fire.** `/impact`'s *Output only:* is an exclusive contract and it arrived last,
so it read as ending the turn. That phrasing is right when a person invokes `/impact` directly and
wrong at the one place `/ticket` mandates it, where the caller has two steps left. Nothing in
either skill said which contract wins, and the nested one won by recency. `/ticket`'s steps 3.1
and 4 were both lost to the same swallow, which is the tell: not a step skipped, a turn ended.

**Amendment, landed the same day.** `/impact`'s closing line now reads *the assessment is these
four sections and nothing else. That governs its shape, never the turn: called from another skill,
hand them back and carry on with the step that called.* Graded by the next `/ticket` run that
calls `/impact` — the breakdown presented in the same pass, or this entry is struck.

## 7. A declaration named its script's verbs, and two arguments were built on it — 2026-09-23

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5 · 2026-09-20T21:33:16.317Z](cases/rf-a-declaration-named-its-script-s-824e1e3f12/case.json).
- [Claude Code · claude-opus-5 · 2026-09-23T10:27:18.075Z](cases/rf-a-declaration-named-its-script-s-1e95bccf75/case.json).
- [Claude Code · claude-opus-5 · 2026-09-23T10:33:00.554Z](cases/rf-a-declaration-named-its-script-s-33773e1d0e/case.json).

**Rules in play:** [`AGENTS.md` — Document load-bearing, code&comment the rest](../AGENTS.md#document-load-bearing-codecomment-the-rest),
whose worked example refuses *Forecasts are stored in MongoDB collection forecast_hourly* in
favour of the invariant; [MECHANISM-FORMAT](../.agents/skills/mechanism/MECHANISM-FORMAT.md)'s doc
template, `# <slug> — <what it is, in one line>`; and `/maintain`'s scope, *docs to the
meta-rules*.

**What happened.** `harness.md` and `harness.py` were added in one commit, `07db3a1`, whose
subject — *the harness mechanism places a ref of the repository into a tree* — is also the
declaration's title line. The doc was written from the script upward and took its verbs. Three
sibling declarations name their job (*holds documentation, implementation and records in
agreement*; *what counts as a mechanism, what one is made of, and where each part lives*;
*tracks a unit of work as a record with an outcome and observable criteria*); harness alone named
its procedure. At an align on how a recipient is bootstrapped, that line was then read as the
mechanism's scope and used to argue twice that harness could not own the moment of making a fresh
tree ready — *the description stops being true*, and *it inverts the core–instance boundary*.
Both arguments dissolved once the user asked how the description reached the declaration. The
user: *harness is obviously the skill for setting up the harness, not for "placing refs" — this
is implementation.*

**Why it did not fire.** The implementation-versus-invariant rule is scoped to *a project's
architecture, ADRs and glossary*, and a mechanism declaration is none of the three; it is also a
straw dog on [01-0012](tickets/done/01-0012-hierarchy-coherent.md), so it reads as provisional.
`MECHANISM-FORMAT` asked only for *what it is, in one line*, which a procedure satisfies — the
loosest possible phrasing at the one place the rule was needed. `/maintain` holds *docs to the
meta-rules* and so had the scope, but no meta-rule to apply, and harness has no rules file at
all, so it tells `/maintain` nothing to re-check for it. Writing the doc in the same pass as the
script is what made the failure available: at that moment the script's verbs are the only
description in hand.

**Amendment, landed the same day.** `MECHANISM-FORMAT` gains the clause — *the title line names
the job, not the procedure… a declaration written beside its implementation takes the script's
verbs, and a reader then cannot tell what the mechanism would still own if the implementation
changed*. Harness's line is rewritten to its job: *a project that is not the origin holds core
whole, at the ref it announces, and can take a later one*. What is **not** repaired: harness
still has no rules file, so nothing it owns is named to `/maintain`; that is a gap this entry
registers and the bootstrapping align will fill, since the moments it adds are what harness
would ask `/maintain` to check. Graded by the next declaration written beside its implementation
— named by its job, or this entry is struck.

**Struck, 2026-10-03 — one repeat, in a skill.** Planning
[01-0011.0100.0017 an-entry-name-carries-its-whole-question](tickets/done/01-0011.0100.0017-an-entry-name-carries-its-whole-question.md),
the RFC told the questions skill's *Records* to say the slug is *every word of the question, cut at
a word boundary only past 160 characters*, and `/implement` wrote it. The user: *what the hell is
this for? is it instruction? why is it in questions skill?* The script makes the name and the
check holds it; the agent can act on nothing in that clause but *phrase a question short*. The
rule in play was the entry file's *write for a capable model: state the rule and its pointer*,
whose list of what stays out — the glossary's definition, the motivating example, what it implies
— does not name what a script already does, and a skill line written beside its script took the
script's behaviour, as this entry's declaration took its verbs. Repaired: the line reads *the
slug made by the script from the question's words — so phrase a question short*. **Amendment
proposed:** the rule's list gains *and what a script already does for the reader*. It edits the
general rules, so it moves the entry contract; agreed by the user 2026-10-03 and **landed** the
same day in the v19 of [01-0011.0100.0011 the-agent-calls-a-subcommand-per-event](tickets/done/01-0011.0100.0011-the-agent-calls-a-subcommand-per-event.md).
Graded by the next skill line written beside its script: it names only what the agent does, or
this entry is struck again.

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-02T16:35:41.693Z](cases/rf-a-declaration-named-its-script-s-8693d16b68/case.json).
- [Claude Code · claude-opus-5-5 · 2026-10-02T21:12:11.545Z](cases/rf-a-declaration-named-its-script-s-79f1701f73/case.json).

## 6. The binding form lived on two tickets, and six closed tickets got a bare id — 2026-09-20

**Source cases, retrospective extraction:**

- [Claude Code · claude-fable-5-1 · 2026-09-20T12:03:08.469Z](cases/rf-the-binding-form-lived-on-two-ti-b438a74f11/case.json).
- [Claude Code · claude-fable-5-1 · 2026-09-20T12:09:52.239Z](cases/rf-the-binding-form-lived-on-two-ti-80968532e2/case.json).

**Rules in play:** [01-0011.0050](tickets/done/01-0011.0050-shape-checked.md)'s align, *Related* —
core names a ticket in a binding, never a link, and *a bare ticket id was refused: it ships an
origin id a recipient cannot verify and might collide with*; and
[01-0010.0140](tickets/done/01-0010.0140-core-stands-alone.md)'s *What to build* — *the 34
ticket-naming links carry `.0050`'s form*. Both read at `/plan` the same day.

**What happened.** The RFC carved the six links to *closed* tickets out of the rule — *the ticket
named in words, no binding: closed work changes nothing* — put it to the user as a choice, read
the user's *I do not understand how it is relevant* as assent, and `/implement` wrote six bare
ids into three mechanism docs and the discover evidence. The user: *keeping the ticket link in
the straw-dog attribute is the valid thing, we already decided this; it is more proper than
adding a ticket id into non-straw-dog text.*

**Why it did not fire.** The decision had no home in core. It sat on a closed ticket's *Related*
bullet and on a live ticket's build list — records, read once at `/plan` — and no sentence in the
entry file, the glossary or a skill said *core names a ticket only through a binding*. With no
standing rule, the question looked open enough to re-derive, and the re-derivation found a
reason (*closed work changes nothing*) the refused form never depended on: the refusal was about
what ships, not about whether the ticket is live.

**Amendment, landed the same day — in two steps, because the first was wrong.** The first cut put
the sentence in *Core and instance* as *the path in the binding, the id in words in the body*,
and rewrote the six as `<straw-dog …>01-0011.0022</straw-dog>'s align`. The user: *you are still
messing with straw dogs — consider what happens to what remains when the rule is migrated to
another project without the ticket referenced; it should still make sense as it is.* A body that
names the ticket ships the bare id the refusal was about. So the rule is about the **body**: it
is what a recipient receives, it reads whole without the condition, and it names no ticket — the
binding does. Landed at entry contract v12 in *Core and instance* (*core names a ticket only in a
straw dog's binding — never in a link, never as a bare id in prose*) and in the straw-dog rule
(*write the body to stand on its own*). The ten wrappers touched today are rewritten so each
body is a sentence a recipient can read — *Two graders, two questions, pre-registered at the
align that declared this mechanism* — with the ticket only in the attribute. Graded by the next
core sentence that names a ticket: bound, with a body that stands alone, or this entry is struck.

## 5. The rule said "allowlist", so a list was built — 2026-09-20

**Source cases, retrospective extraction:**

- [Claude Code · claude-fable-5-1 · 2026-09-20T07:55:53.016Z](cases/rf-the-rule-said-allowlist-so-a-lis-5c42560358/case.json).

**Rules in play:** mechanism-shape's **R4** — *render an index on request; never commit one
beside its records* — installed in `/mechanism`, loaded; [`AGENTS.md` — Straw dogs](../AGENTS.md#straw-dogs)
— *wrap at the authored home, never where the harness installs or derives it*; and the sentence
in `/mechanism`'s body since 2026-09-08, *a skill belonging to no mechanism goes in the
allowlist, with its reason*, with the spec's *listed with its reason* behind it.

**What happened.** At [01-0011.0050](tickets/done/01-0011.0050-shape-checked.md)'s align the user
accepted "one file" for the unclaimed skills and the `docs/` places; I built
`.agents/mechanisms/allowlist.md` — nineteen rows, each a straw dog, declared as a record of the
mechanism shape — and the user refused it on sight: the idea was to inline the straw dogs into
their targets, since a binding's ticket path is allowed anywhere a tag strips on separation.

**Why it did not fire.** The list was an index — every row said what the skill's own first line
could say — and R4 forbids committing one. But R4 says *index*, and the rule that named the
thing to build said *allowlist*: the noun in the rule was a list, so a list got built, declared
as a record so it would not look like an index. The straw-dog rule's *authored home* did not
fire either, because I was authoring a new record rather than deriving one, and nothing said
that a record made of other files' claims is a derivation.

**Amendment, landed the same day** *(the user: "amend the rules that caused that")*. R4 now
names the shape: *a file listing what other files each say for themselves is an index, whatever
it is called — an allowlist, a register, a manifest — and each entry belongs at its authored
home, wrapped there if provisional.* R6 no longer says *allowlist*: a skill *says so on its
first body line*. The body sentence is gone from `/mechanism`, R6 installed in its place. The
spec and ticket vocabulary stay as history.

**Disposition:** amendment landed; the file deleted; nineteen skills carry their own line.
Graded by the next list anyone proposes for what files can say themselves.

## 4. The wake rule sat in a diagram, and a greeting was answered with a greeting — 2026-09-20

**Source cases, retrospective extraction:**

- [Claude Code · claude-fable-5-1 · 2026-09-14T21:51:20.710Z](cases/rf-the-wake-rule-sat-in-a-diagram-a-4f50aa93f2/case.json).
- [Claude Code · claude-fable-5-1 · 2026-09-20T03:38:35.232Z](cases/rf-the-wake-rule-sat-in-a-diagram-a-c15b0ef74a/case.json).

**Rule in play:** [`AGENTS.md` — The loop](../AGENTS.md#the-loop), read at the start of every
session, whose picture has read `session: wake with /recall → /align → /conclude` since v1. Behind
it, the pacer's page's (*Core rules — under alignment*; the page removed 2026-11-22) 2026-09-06 rule that a session starting
with "what's next" starts with `/recall`.

**What happened.** The session of 2026-09-15 opened with "good evening". The first reply announced
the contract, reported the tree clean and *offered* `/recall` — "say `/recall` when you want to
pick up where that left off". The user then invoked it by hand, with the question of how to make
it the default. Twelve earlier sessions had taken the wake by hand too, which
[01-0020](tickets/done/01-0020-each-turn-knows-its-next-step.md) already recorded on 2026-09-09 without treating it as a
failure.

**Why it did not fire.** The instruction lived in a diagram — a noun-phrase picture of the loop,
not a sentence addressed to the agent — and the only sentence-form rule was scoped to a message
that says "what's next", which a greeting does not. Same shape as
[failure 3](#3-the-straw-dog-rule-sat-at-tier-1-and-three-straw-dogs-went-unwrapped--2026-09-14):
present, descriptive, with no verb at the occasion. And the same shape as failures 1 and 2 in the
other direction: the occasion is *every first turn*, and the one sentence every first turn provably
reads — the announce rule, whose line is the evidence — said nothing about it.

**Amendment, landed the same day** *(the user: "any session wake should start with recall", no
specifics)*: a second sentence beside the announce rule, *Run /recall first in every session,
whatever the first message says*, with the contract bumped to v9. A first draft appended it to
the announce sentence as a trailing clause; the user caught that as the failure-3 shape
reproduced in the fix, and it became its own sentence opening with the verb. The diagram stays.

**Disposition:** amendment landed. Graded by the next session's first reply: it runs `/recall`
before anything else, or this entry is struck. **Graded 2026-09-20:** the next session opened
with "good morning" and its first reply ran `/recall`. The rule fired.

## 3. The straw-dog rule sat at tier 1 and three straw dogs went unwrapped — 2026-09-14

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5 · 2026-09-07T18:24:47.854Z](cases/rf-the-straw-dog-rule-sat-at-tier-1-6749bbf867/case.json).
- [Cursor · unknown · 2026-09-05T22:14:53.947Z](cases/cursor-03206aca-unwrapped-write/case.json).
- [Cursor · unknown · 2026-09-05T22:43:58.926Z](cases/cursor-8ada0e2a-unwrapped-write/case.json).
- [Evidence gap](cases/historical-extraction/gaps.json#/gaps/account-121): contemporaneous duty not established; ticket-skill-not-yet-recommend — contemporaneous instruction body and actual assistant model unavailable; delivery-status-until-pacer-exists — contemporaneous instruction body and actual assistant model unavailable. Unavailable attribution is stated explicitly.

**Rule in play:** [`AGENTS.md` — Straw dogs](../AGENTS.md#straw-dogs), read at the start of every
session. As it read until today: *"What you write to serve only until a named ticket replaces it
is a straw dog. Wrap it as you write it…"*

**What happened.** A hunt crossing live tickets against the core text they name found three
unwrapped straw dogs, written in at least three different sessions: `/ticket`'s *"it does not yet
recommend…"* (01-0010.0080), `.agents/README.md`'s *"which links are actually required is
untested"* (01-0010.0120) and its after-clone procedure ending *"once it exists"* (01-0010.0130).
Two more in the queue, both 01-0020's. Every one carried its own tell — *not yet*, *untested*,
*once it exists*, *until the pacer exists* — and none was wrapped.

**Why it did not fire** *(the user, 2026-09-14)*: **the rule was phrased descriptively, with the
imperative buried as a secondary clause.** It opened with a definition of what a straw dog *is* and
told the writer what to do once they already knew they were writing one. It never named how they
would know, so the tells the writers themselves produced went unconnected to it.

**Rejected alternative:** that tier is not the mechanism — that a rule describing an act from the
outside cannot fire on a writer who experiences the act from the inside, whatever tier it sits at.
Generalised from this one case; set aside in favour of the cheaper hypothesis, which is testable
by the next session that writes provisional text.

**Amendment, landed the same day.** The rule now opens with the verb — *"Wrap anything a live
ticket will change, as you write it"* — names the tells as the same signal, and resolves them to
*find the ticket, or mint one*. The glossary entry and `/implement`'s restatement were brought into
line.

**Disposition:** amendment landed; the five found were wrapped. Whether the rephrasing fires is
graded by the next unwrapped straw dog a hunt finds, or the absence of one.

**Struck, 2026-09-20 — one repeat, and the grade is in.** The amended rule was read at session
start, `/mechanism` was loaded in the same turn, and the new wake rule
([failure 4](#4-the-wake-rule-sat-in-a-diagram-and-a-greeting-was-answered-with-a-greeting--2026-09-20))
went into `AGENTS.md` unwrapped. The user asked who owned it. Three causes, none of them the
2026-09-14 one:

**Source cases, retrospective extraction:**

- [Claude Code · claude-fable-5-1 · 2026-09-20T03:38:35.232Z](cases/rf-unwrapped-wake-rule-by-ownership-20260920-033835/case.json).

- **The sentence carried no tell.** It was written as permanent — *Run /recall first in every
  session* — because its content and location are final. What a live ticket will change is its
  *form*: hand-authored where the mechanism shape says installed from a rules file. The amended
  rule binds recognition to the writer's provisional vocabulary, and a rule provisional by
  ownership rather than by wording produces none.
- **The governing ticket said "placed".** 01-0020's What-to-build bullet, written 2026-09-06,
  described the core rules as *placed in `AGENTS.md`* — one day before the mechanism shape fixed
  *installed, never authored* — and was never re-read against it. The first trigger, *will a live
  ticket change this*, was asked and answered no on the ticket's own word. A ticket is not a
  mechanism, so nothing re-checks it when what governs it moves.
- **Two satisfiable rules in `/mechanism`, and salience won** — failure 1's shape. Its three-homes
  table names `AGENTS.md` as the home of *meta-rules and general rules*, which the sentence looked
  like; *a sentence about another mechanism is that mechanism's* sits three sections later. No
  check discriminates: the installer sees only blocks, the guesser only tells.

**Amendment, landed the same day** *(the user)* — not to the straw-dog rule, whose tells were never
the cause, but at the moment of the act. The three-homes table in `/mechanism` no longer admits
"general rules" to the entry file: meta-rules, and a mechanism's rules only as installed blocks.
The instruction for the undeclared case is mechanism-shape's **R5**, installed into `/align` and
into `/mechanism` itself: land a mechanism's rule in `AGENTS.md` only as an installed block, and
while the mechanism is undeclared write it by hand and wrap it on the inception ticket as you write
it. Landing R5 surfaced that the shape installed rules into its own skill without saying so and
titled every rules file to say the opposite; the policy is now in `/mechanism` — a rule two
occasions read is installed everywhere it is read, the owner's own skill included — and the titles
say what the practice was. Graded by the next mechanism rule written into the entry file: wrapped
on its ticket, or this strike counts twice.

**Struck again, 2026-09-20 — a third cause.** At
[01-0010.0140](tickets/done/01-0010.0140-core-stands-alone.md)'s align the same morning, sixteen bare
links from core into `docs/` were counted as violations, sequenced for the ticket's `/plan`, and
left unwrapped; at `.0050`'s `/verify` the hunt found them again and the user asked why they were
still bare. The rule was read at session start both times. **It binds to writing** — *as you write
it* — and nobody was writing them: every one was written before `.0140` existed, on 2026-09-10,
and became text a live ticket will change the day the ticket was minted. Minting is the occasion,
and the rule had no sentence for it; the reading-side rule that does exist is `/verify`'s hunt,
wrapped on 01-0016, which fires at a close and not at a decision.

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5 · 2026-09-20T06:50:38.554Z](cases/rf-the-straw-dog-rule-sat-at-tier-1-0588bf97f6/case.json).
- [Claude Code · claude-fable-5-1 · 2026-09-20T08:13:55.285Z](cases/rf-the-straw-dog-rule-sat-at-tier-1-51a3ede95e/case.json).

**Amendment, landed the same day.** The tier-1 sentence gains the second occasion: *or, for text
already written, in the pass that mints the ticket or decides that it will change it* — entry
contract v10. The sixteen are wrapped at `.0140`'s `/plan`. Graded by the next ticket minted
against existing text: wrapped in the minting pass, or this entry counts three times.

## 2. A partial sweep was reported as a settled count — 2026-09-10

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5 · 2026-09-10T08:45:23.160Z](cases/rf-a-partial-sweep-was-reported-as-dda5bf55df/case.json).

**Rule in play:** [`/maintain`](../.agents/skills/maintain/SKILL.md) — **B1** *"Declare the scope
first … and write it into the report"* and **B2** *"Certify only what you examined; mark nothing
checked that was not."*

**What happened.** Asked to hunt untagged straw dogs, I ran the guesser over `.agents` and
`AGENTS.md` — omitting `docs/`, which T1's own invocation names — and a five-phrase grep of my own
invention over `.agents` markdown only, excluding the scripts and excluding `AGENTS.md`. I then
reported *"only three places in core claim machinery"* and *"the whole corpus yields one wrap, so
there is no sweep"*, and used those to recommend a wording change to a tier-1 rule. The user asked
what the sweep had actually looked for.

**Why it did not fire.** B1 and B2 are `/maintain`'s rules and `/maintain` was not the skill being
run — this was an ad-hoc hunt inside `/align`. **The rules that govern sweeping a scope and
reporting what was covered are scoped to one skill, while the behaviour they govern happens
wherever anyone searches anything.** That is the same shape as
[failure 1](#1-a-concern-was-written-where-a-ticket-was-wanted--2026-09-10): a rule whose occasion
is broader than the skill it lives in, invisible at the moment it applies.

**Proposed amendment.** Not a rewording of B1/B2, which are correct where they sit. The two failures
together are one finding for [01-0018](tickets/01-0018-rules-reach-the-occasion-they-are-for.md): a rule whose
occasion is *any turn* cannot live only inside a skill's body. Whether the answer is a tier-1 line,
a group injection, or something else is that ticket's — this register's job is to record that the
same shape has now cost twice.

**Disposition:** the two overstated claims withdrawn in the same reply; the sweep not yet redone.
The reachability finding is routed to [01-0018](tickets/01-0018-rules-reach-the-occasion-they-are-for.md) and is not
repeated on a third record.

**Struck 2026-10-25.** Asked about product labels, the agent counted the open questions carrying a
trace link of their own — 41 of 187 — and reported 146 without one, proposing a pass to label them;
the store reads a question's link through its ancestors, and 176 of 182 already reach an answer.
The count was of one form of the link, reported as the whole; caught by the agent on the next read,
before the pass ran.

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5-5 · 2026-10-25T00:32:42.333Z](cases/rf-a-partial-sweep-was-reported-as-b11081bd61/case.json).

**Struck 2026-12-29 — a second time, a drift sought by one wording and reported as absent.**

**Source**

- Claude Code desktop · claude-fable-5-2 · 2026-12-28T06:30Z — as the role Продукт reported it of its own turn on 2026-12-29, the minute being commit ff1eb0cf's; no case yet.

**Rules in play, loaded:** the maintenance mechanism's M2: *"the same drift is then sought wherever
it can stand"*.

**What happened.** Mending the product document's answer on the dial to the dial's two states
(ff1eb0cf), the role Продукт sought the same drift through its zone by the document's own words —
*at it shows first, above it the person decides* —, found none and told the person none was left.
The front page held it in other words: *at it the agent shows you first, above it you decide*. The
pass with no person found it the next day; mended in 84153dc6.

**Why it did not fire.** It fired, as a search for a phrase: *the same drift* was read as the same
words, and a drift stands wherever the overturned meaning does, however worded. The report then
said none was left without saying what had been searched for — this entry's shape, one form
searched and the whole reported. The reading is Продукт's and the keeper's.

**Proposed amendment**, mechanical, as a second strike takes: none new. The means that found it
stands — the pass with no person reads the tree whole against the decisions landed since its last
sweep, by no phrase, and held this within a day; no check reads a meaning. For a session's own
search, a rewording of M2, Продукт's reading: the drift is sought by what the overturned text says,
across the ways it can be worded, and the report names what was searched for. M2 is the role Аудит
и обслуживание's; sent to it 2026-12-29. Of it M2 took the search by meaning — *in every other text
that says the same wrong thing, in whatever words* — on the person's word, 2026-12-30 (a2b0ed89).
That the report name what was searched for was not taken: a second duty for every session, where
the pass with no person catches what a search misses; the person was told so before their word.

**Disposition:** closed 2026-12-30 — the rewording landed in part in the maintenance mechanism's M2,
the rest refused with the reason above.

## 1. A concern was written where a ticket was wanted — 2026-09-10

**Source cases, retrospective extraction:**

- [Claude Code · claude-opus-5 · 2026-09-10T07:34:00.446Z](cases/rf-a-concern-was-written-where-a-ti-a1c9c558f7/case.json).

**Rules in play, both loaded:**

- [`TICKET-FORMAT`](../.agents/skills/ticket/TICKET-FORMAT.md) — *"A ticket blocked on unresolved
  product or architectural decisions may begin as a decision-bearing HITL ticket"*, and an incepted
  ticket *"hosts chunks: routed inputs, ideas, open questions, any section."*
- [`/align`](../.agents/skills/align/SKILL.md) — *"Open questions and risks live in
  `docs/concerns.md`, this skill's artifact."*

**What happened.** Mid-align, two open decisions needed homes — whether harness self-amendment is
its own mechanism, and the group-target design gap. Both were filed as concerns. The user asked why
self-amendment was not a ticket, and named the answer: fast minting for later alignment is the
behaviour the project wants.

**Why it did not fire.** Neither rule is wrong and neither names the other. `/align` claims open
questions for its own artifact without qualification; `TICKET-FORMAT` offers the decision-bearing
ticket without saying it outranks a concern. Both were satisfiable, and the one belonging to the
skill being executed won on salience. **This is a missing boundary between two rules, not a defect
inside either** — the class that raises no error anywhere, because each rule is individually obeyed.

**Proposed amendment**, to `/align`'s concerns section rather than to `TICKET-FORMAT`, since
`/align` is where the fork is met:

> A concern is unresolved pressure **nobody is working**. The moment anyone intends to work it —
> including "later, once evidence accumulates" — it is a decision-bearing ticket, and the concern
> keeps only its architectural contact surface plus `→ queued as <ticket-slug>`. Prefer the ticket:
> minting early is cheap and a concern nobody converts is pressure with no owner.

**Disposition:** [01-0019](tickets/01-0019-harness-amends-itself-by-explicit-meta-rules.md) minted
the same day; concern 3 reduced to its contact surface, since folded into the question store as
[q-clk3dr](questions/q-clk3dr-is-harness-self-amendment-its-own-mechanism.md). The amendment to `/align` is
not yet made — `/align`'s glossary and concerns rules are both moving under
[01-0017.0010](tickets/01-0017.0010-terms-defined-before-they-land.md) and this wording should land
with them rather than ahead of them.
