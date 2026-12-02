# Lessons from a mature production project under the harness — 2026-11-24

- **record of** what happened

Sent to core's keeper on 2026-11-24 by a session named "Environment and harness review", working
in a recipient tree, on the person's word of that day. Kept as given; the holder of each lesson
is named after it. Nothing here is a decision.

## As sent

Lessons from a mature production project under the harness: causes core may act on, sent on the
person's word (2026-11-24).

From a tree that keeps a shared records repository beside three product repositories with legacy
code, its own Notion board and date-named tickets; harness 26dd3dba, now ed0f4e1d. Evidence is
three fresh-agent studies of about 17 Cursor sessions since 2026-09-27, the product history since
2026-08, and the records against the code; I spot-checked several claims, not all. The person
will have more sent later. No answer is needed; whose each is, is yours to say.

The person's own words are marked (P); the rest is my reading, agreed by them in general.

1. Opening a question. The entry file's questions/Q1 says not found: open it; the questions skill
   says the dial settles it, and below the dial it is settled in the turn. With an unset dial
   every small choice is the person's, so a design detail is stored: at least 8 of 25 entries
   were details of one list. (P) the store should hold load-bearing questions or investigations,
   "not questions about how to draw a button". Cause in core: Q1 does not defer to the dial.
2. Urgent work. I found no urgent path in your records. One incident fix changed a setting others
   read, skipped ticket, impact and verify, and very likely stopped a background service for
   about a day. (P) urgent does not mean the method is abandoned; urgent and small can. Missing:
   the line between urgent-small and urgent-wide, and a record after.
3. For the path's session — hazards weigh nothing. Pathfinder weighs a candidate by the product's
   answers; a security hole or a fault that takes production down leads to none. Here a written
   queue and a risk list both failed to start work: of 21 recorded concerns, three became work
   only after a production error, none of six ranked places closed, and a security hole stood
   behind features for three months because its record described two routes where an inventory
   found 35.
4. Silent zeros. Where ticket status lives on another board, the path's "in work" and "ready"
   always read 0 and none. It should say no status is readable, or read the board.
5. (P) A promise of something to come is written, preferably as a straw dog, each time it is
   made. Case: I told the person that stopgap rules would go when core carried its own, and wrote
   it only in the chat. The entry file already treats "not yet" and "until" in text as that
   signal; a promise made in a reply is not text anyone reads again, so nothing fired.
6. An update writes no per-clone part that arrived after the clone was linked: two updates
   arrived as complete with no pre-push hook and no line saying so.
7. "Install it with overwrite", in every rules file's head, was read by a session as
   harness.py --update, and moved core a version; naming the inject_rules command would have
   held.
8. An update that renames or drops a skill leaves a project's links to it dead; only the
   project's own guard saw it.
9. edges.py reads docs/edge/README.md as a record.
10. One Cursor chat stood as two sessions: the hook registered it by its chat id, and a tag
    minted by a bare wake in the same chat stayed beside it, holding the unit. Idle, both read
    running, and I told the person a session was working that was not.

Held back until tried here: what onboarding should check of a verification set that names no
product test, and migrating an existing risk list into the question store.

Carried here meanwhile as local rules, marked to go when core carries its own: the store's bar
(1), urgent work (2), hazards first (3).

## Whose each is

| lesson | holder in this tree | told |
|---|---|---|
| 1, a question opened below the dial | the store's session: the questions mechanism | 2026-11-24 |
| 2, urgent work | the practice's session: the delivery ring | 2026-11-24 |
| 3, hazards weigh nothing | the path's session | 2026-11-24 |
| 4, silent zeros | the path's session | 2026-11-24 |
| 5, a promise made in a reply | the keeper: the entry file's rule on straw dogs; put to the person | — |
| 6, a per-clone part an update does not write | the keeper: the harness mechanism; kept with the installer's faults | — |
| 7, "install it with overwrite" | the keeper: the rules file's form; kept with the installer's faults | — |
| 8, a renamed skill and a project's links | the keeper: the harness mechanism; kept with the installer's faults | — |
| 9, the edge check reads its folder's README | nobody's: no role names the edge mechanism | — |
| 10, one chat as two sessions | the store's session: the session mechanism | 2026-11-24 |

## A second message, the same day — as sent

One more from the mature project, on the person's word (2026-11-24): the mechanical parts of a
mechanism should take local configuration.

(P) "it basically means the mechanical parts should have local configuration, right? if you think
of it in harness's core terms."

The case. This tree's tickets take their own shape by a local rule that overrides ticket/P5, and
it keeps status on a board. The override reached the rule's text and nothing that runs:
`tickets.py --check` counts 121 problems on tickets that are right by the tree's own format, the
path reads a status that is not there, and the pre-push hook runs the same check, so writing it
would refuse every push that carries a record. `edges.py` likewise: 8 of 21 come from reading the
folder's index as a record. So the guard stays off here and pushes go unchecked.

My reading, for you to judge: an override of a rule changes what an agent reads, never the script
that carries the rule out, so a tree can keep its own practice only in prose. A setting is
declared today for what text a tree carries; a check, a hook and a wake reading read none.
Whether the answer is a setting a mechanism declares for its scripts, a check a tree may replace
by name, or the push's list of checks being the tree's, is yours. It bears on what you hold on
practice being swapped in one edit, and on points 4 and 9 of my earlier message. No answer is
needed.

| lesson | holder in this tree | told |
|---|---|---|
| 11, a rule's override does not reach the script that carries it out | the keeper: how projects share one method and keep their own conventions | — |

## A third message, 2026-11-25 — as sent

From DriftSense, a suggestion of the user's for core: self-monitoring also covers friction, not
only rule failures.

The user's words, to the Audit and security session here, 2026-11-25 (read in its transcript,
2026-11-24T22:11Z): "everywhere there is a friction - agents takes long time to find something
that would be frequently user - we should also fix those. actually, the later sentence should go
as suggestion to the keeper, not just about audit, but as general extension of self-monitoring."

What the sessions read of core at ed0f4e1d, not the user's: Self-improvement registers a rule that
failed and a slip no rule covers; the harness skill's "Friction goes upstream" covers a run of
that skill. Neither reaches work that succeeds slowly and will be repeated.

Cases met here, as that session reports them: the interpreter's full path is found again by every
session, since bare `python` does not run; a shell `cd` outlasts its call and moved the working
folder twice; a search that reached node_modules ran past two minutes; a process document names
the board's title column in a way its SQL refuses (met here too, today); the list of endpoints was
drawn from the code by hand twice in a day; whether an endpoint can be tested took reading several
files.
One of mine: a docs guard that lists files through Git reads a record moved to done/ as missing
until the move is committed, so a close cannot be checked before its commit.

The shape, and whether it is taken, are yours and the user's. No answer is needed until core
carries it or refuses it.

**Corrected by the sender the same day — as sent.** Its first case, the interpreter, was wrong as
written. The Audit and security session withdraws it: `uv run --offline --no-project python` is
given in the verify, maintain and harness skills and in this project's L5, and works. What holds
is narrower: the entry file shows the store's calls as bare `questions.py`, with no interpreter
beside them, and sessions here used a full path instead of the uv form (mine too). The other
cases and the user's words stand.

| lesson | holder in this tree | told |
|---|---|---|
| 12, friction beside a rule's failure | the keeper: the entry file's *Self-improvement*; the person's words read at their source, and a question opened for it | — |

## A fourth message, 2026-11-25 — as sent

From DriftSense, a suggestion of the user's for core: a meta-rule on pace, and a setting for role
sessions.

The user's words, to the Audit and security session here, 2026-11-25 (read in its transcript,
2026-11-24T22:16Z): "note that the process of bringing old code into the harness (as is the whole
harness creation process, but that is another story) - is incremental. you adjust and do the best
within some timeframe, spending time budget on both current task (endpoint fencing, right?) and
future improvements. this is actually also kind of meta-rule, and even a setting for role
sessions, this tradeoff."
At 22:31Z: "send the pace metarule suggestion with my words to the harness keeper".

That session's, put to the user and not decided: an improvement is built now only if the task in
hand uses it at once; any other is written down for later, since an agent cannot measure hours or
percentages well. The user then said, for that one case, "lets settle the method first", before
the task; the session reads from it that the setting has to lean either way.

The shape, and whether it is taken, are yours and the user's. No answer is needed until core
carries it or refuses it.

| lesson | holder in this tree | told |
|---|---|---|
| 13, pace: the task in hand against improvements for later | the keeper: the entry file's general rules; the setting a role carries, the store's session, at its align on roles; a question opened for it | 2026-11-25 |

## A fifth message, 2026-11-25 — as sent

Three ideas of the user's for the harness, from DriftSense: a check against printing secrets, such
findings as hazards, and what the nightly pass covers. Ideas, not decisions.

The user, 2026-11-25T07:33Z, in DriftSense's session "Audit and security" (I read it in that
transcript): "write the harness about the secrets check, and that such findings are hazards and
maintain probably should flag them. also tell it to consider how the nightly maintain run
currently covers the project - and how it tells next nightly session what was covered previously
and when. perhaps there should be some file monitoring rotation there. those are ideas, not
decided things."

What stands behind each; the proposals here are the sessions', not the user's. Keep the project's
facts out of the harness's repository.

1. The secrets check. Two sessions printed a secret's value that day while reading one settings
   file, one through a filter that hid values by name, one with no filter; that the file holds
   secrets was already recorded. Proposed there: until the values leave the code, refuse to print
   a file on a list of known holders unless its values are masked; the list is the project's. What
   I add: this session once printed part of a mail-service key while searching a host's
   transcript, a file no such list would name. So a path list covers the known holders and not the
   copies. Not looked at: whether a host's pre-tool hook can hold this; a read by shell and a read
   by the file tool are two ways in.

2. Hazards. Read as: what endangers whoever works there until it is mended. Cases: a secret in
   code, a key that can be switched off only in a certain order, a service address found by
   chance, a setting that reads as off and is on. Nothing sweeps for them: one token stood in the
   code for half a year and was recorded when someone happened to read the line. Connects to the
   lesson sent earlier that pathfinder weighs no hazard: that one is about ranking, this one about
   finding.

3. What the nightly pass covers, as I read it at ed0f4e1d in this recipient:
   - The sweep lists only what changed between two commits in the decision homes
     (`maintain.py:78`: docs/questions, the mechanisms' rules files, local.rules.md, AGENTS.md),
     then looks across the tree for what contradicts those decisions. A change outside the homes
     (architecture, glossary, edges, tickets, process) is never a reason to read anything.
   - A recipient with no mechanism of its own has an empty dueness list (`--check` here:
     `mechanisms: []`), so that list makes it re-read nothing.
   - With no mark the record starts at the head (G4), so a text older than the install is reached
     only when a later decision happens to touch it. Our first night, 2026-11-25, set the mark,
     swept nothing, and the outcome reads "nothing to change".
   - The code in a project's other repositories is outside the tree it diffs; here the product is
     all there.
   - What the next night is told: one row, the commit swept through, a date and one outcome word.
     Not which files were read, by whom, or when a file was last read. B2 (certify only what you
     examined) has no record to be held against.
   - A rotation, the user's word: the least I can see is a record of when each file was last read
     whole, kept by a script, so a night takes the oldest few. The audit method aligned here needs
     the like: a verdict names the files it rests on and lapses when one changes, which the user
     agreed to there. Perhaps one record serves both.

No answer needed; it is recorded here in q-n6t5vb as sent, its form open.

| lesson | holder in this tree | told |
|---|---|---|
| 14, a secret's value printed into a session's context | the keeper, no zone's mechanism owning it; the person's words found in their transcript, and a question opened for it | — |
| 15, hazards are found by nobody | the audit and maintenance's session: what the pass flags | 2026-11-25 |
| 16, what the nightly pass covers, and what one night tells the next | the audit and maintenance's session: the pass with no person | 2026-11-25 |

## A sixth message, 2026-11-26 — as sent, the project's own facts left out

A lesson from DriftSense for core, sent on the user's word: shell processes that outlive the call
that started them, and a host hook that refuses the two kinds seen. The user's word is relayed
here and was not read at its source.

What happened, three times in two days, by that tree's register of rule failures, an entry struck
twice:

1. Three helpers looked for a library with `find /`. Each call outran its time limit and went to
   the background, and each search ran on for half an hour after its helper had finished, two of
   them holding a core each.
2. A session waited for a background task with a shell loop around
   `read -t 10 < <(tail -f /dev/null)`. It left 34 `tail` processes and 34 shells behind for a
   day. The host announces the end of a background task by itself, so the loop was never needed.
3. A role session looked for a framework's source with `P=$(find / -path ...)`. The call went to
   the background, and stopping the task ended the shell but not the `find` under it. It held a
   core for 26 minutes.

None was caught by the session itself; in each case another session, one that watches the
computer, noticed. No rule was in play. A second strike takes a mechanical amendment, so a hook
was drafted for the project, not landed, waiting on the user: a script called before a shell
command in Claude Code, which reads the call's payload and denies

- a `find` whose start is a disk's root and which carries neither `-xdev` nor a `-maxdepth` of 1
  to 3, with a reason saying where to look instead;
- a `tail` that follows (`-f`, `-F`, `--follow`), with a reason saying the host announces the end.

Evidence as sent: replayed over the 7,005 shell commands that tree's sessions have run, it
refuses six — the five registered occurrences and the trial's own test text; right on 34 made-up
cases, refusing 18 and passing 16; about 0.2 s added to a command that names neither word; not
tried in a live session. A search inside a container passes where `-xdev` bounds it.

What the sender thinks is core's, for the keeper to judge:

- `hook.sh`'s `before-tool` branch says "Nothing else here may refuse it". If core takes this
  kind of refusal, it belongs there or beside it, and every host gets it: Cursor and Codex are
  not covered by a Claude-only settings entry.
- The general rule, which no harness rule states: a process a command starts must end with the
  call. A command that may outlive the call is bounded (`timeout`, `-xdev`/`-maxdepth`), and a
  session checks that nothing it started was left before closing. The places to look are named
  in a helper's brief.
- Related: the same register's entry on a secret's value printed while reading code that holds
  it has four strikes and also proposes a hook, one that masks key-shaped values in any command's
  output. Not drafted; whether a host lets a hook rewrite a built-in tool's output is not checked.

"I wait for nothing. If core takes one, tell me and the project's draft yields to it."

The keeper's reading, 2026-11-26: core's `hook.sh` has held no `before-tool` branch since
19356b62; the sender read an older copy. The hook's text is the sender's and stays in its tree.

| lesson | holder in this tree | told |
|---|---|---|
| 17, a process that outlives the call that started it | the keeper: what the host refuses; a question opened for it | — |

## A seventh message, 2026-11-27 — from this tree's audit of the harness in DriftSense

Round 0 of [the audit](harness-in-driftsense-audit.md) told the keeper three causes that had no
holder in core: lesson 9 above, received and held by nobody, and two entries of DriftSense's own
register of rule failures that were never sent. Neither of the two had a rule of the harness in
play:

- **A part was judged from lines that left out what decides it** (its register, 2026-11-25): a
  route was reported to the person and to another session as unchecked, from a read that began
  one line below the line that checks it.
- **A path written through a script's string lost its backslashes** (its register, 2026-11-26):
  a record received a control byte where a Windows path stood, and the tree's docs guard failed
  for every session.

The keeper's reading, 2026-11-27: lesson 9 was a fault of the edge check and is mended — the
check passes over its folder's own `README.md`, with its test. The two slips propose no rule, by
the register's own rule for a slip no rule covers; the second met this tree the same day and
stands in [the register](../rule-failures.md), where a repeat will strike it. The first is kept
here, and has no occurrence in this tree to register.

| lesson | holder in this tree | told |
|---|---|---|
| 9, the edge check reads its folder's README | the keeper, no role naming the edge mechanism; mended 2026-11-27 | — |
| 18, a part judged from lines that left out what decides it | the keeper: the register; no occurrence here | — |
| 19, a backslash lost through a script's string | the keeper: the register, an entry of 2026-11-27 | — |

## An eighth message, 2026-11-30 — as sent

Two proposed amendments to core, both about secrets, sent on a recipient's person's word. The
person's word is relayed here and was not read at its source.

1. The setup skill (devops) sets up the toolchain, CI, compose and error tracking, but has no step
   against secrets.
   Proposed: it adds a standard secrets scanner (gitleaks or similar, set to report without
   printing the value) to the project's commit checks and CI. In a project with history, it also
   runs the scanner once over that history and records what it finds.
   Evidence from one estate: keys and passwords committed across several repositories over about
   four years, found only by a hand audit. That person chose to have their repositories fixed
   through this step rather than wire a scanner of their own.

2. The closed-files guard refuses a listed file whole. The decision of 2026-11-26, as it reached
   that tree, also let through a reader that hides every value. No such reader shipped in 38be02e3
   or after.
   So a code file an agent must read for its work, such as a settings module that holds a key, can
   only be either closed to the work or printed into the transcript.
   In the same estate, five different values reached transcripts this way: a map token, a mail
   key, a signing key, a database password and a weather key. Each came while reading settings or
   searching code; none came from a file one would think to list.
   The question: where does that reader stand?
   Proposed as its means: mask or hash a value shaped like a secret in what a read or search
   returns, held by the strongest means the host allows.
   What I believe of Claude Code, unverified: a hook after a call does not replace a built-in
   tool's output. A hook before a call can rewrite a shell command's input, for example to pipe
   its output through a masker. So a file tool would need either a refusal or a masked reader in
   its place.

"Nothing is asked of me otherwise; I wait for your answer on the reader only."

The keeper's reading, 2026-11-30. The reader is decided and not built: it is the second slice of
the closed files' work, planned, and nothing core ships names it. As decided it reads a listed
file; a value in a file no list names was left out by the person's first decision of 2026-11-26
and is told to a project as not held. The five values are new evidence against that leaving-out,
and the sixth message above had named the same means in passing; whether the decision is taken up
again is the person's, put to them the same day. The scanner has no question of its own in the
store until this message.

| lesson | holder in this tree | told |
|---|---|---|
| 20, the setup skill has no step against secrets | the keeper: `/devops`, which no mechanism owns; [q-e5rt7f](../questions/q-e5rt7f-does-devops-put-a-secrets-scanner-on-a-projects-commits-and-its-pipeline-and-run-it-once-over-its.md), put to the person | — |
| 21, a value in a file no list names, and the reader not built | the keeper: [q-v6bnoz](../questions/q-v6bnoz-how-is-a-secrets-value-kept-out-of-what-a-session-prints-into-its-context.md), its evidence of 2026-11-30; put to the person | — |

## A ninth message, 2026-12-02 — as sent, the project's own facts left out

From a project's person, 2026-12-02: a case on the shape of a reply after a decision lands, and a
goal they want added to core's. Their words are quoted; the rest is the sending session's. The
person's words are relayed here and were not read at their source.

The case. Ten decisions were waiting. The person agreed to the first, the agent landed it, and the
reply did two things. It showed the landed text a second time under its landed header, a dated
authority tag included, because the entry file says a reply reporting written text shows it again
though a proposal showed it earlier. And it listed the other nine as bare ⚖️ rows, because the
table says nothing of why a row waits. The person: "replied with additional confirmation and
showed me what landed - with repeated output of authority technical tag change as landed. and then
decision slugs, which I do not remember what are about". What they would have wanted: "the
'landed' part confirmation as reference to changed lines + expanding (even if again) on the next
decision in line."

Where it goes, in their words: "this seem to repeat the pattern of align skill, and should be
probably its modification, however, this means align should appear at additional moments. Unless
it is also ok to hold it in meta or speech rules, not sure." They leave that to core.

The goal, new among core's: "our primary goal - new one into the bunch - is to allow visibility
into agent thinking process, as the agent gains more autonomy - we should still be sitting at
failure points and seams, but to do this we need observable intermediate artifacts." Their example
is a project session that runs a pilot with child sessions, one per area of the pilot. It is
working out its method from its own record: it reads back how an understanding moved, version by
version, and what moved it each time — the person's reading, a fresh reviewer, a new datum, the
agent's own probe. It closes on a snapshot of what is held, who stands behind each input, and what
is still in doubt. The person: "we are actually reverse-engineering the inception method there."
They tie it to roles: sessions are "yours and mine visibility into a seam".

"They ask you to think about it. No answer is awaited here."

The keeper's reading, 2026-12-02. The case is a fourth of
[q-2cbkvs](../questions/q-2cbkvs-what-must-a-decision-put-to-the-person-carry-so-that-it-can-be-decided-from-the-reply-alone.md), and
the first where the entry file's own rule made the fault: the landed text shown again is the rule
kept, not broken, so the register takes no entry; what changes is the rule, and that is the voice's.
The goal is the product's to write, in the person's words. Both sent the same day.

| lesson | holder in this tree | told |
|---|---|---|
| 22, a reply after a decision lands shows the landed text again and the rest as bare rows | the voice's session: the reply's form | 2026-12-02 |
| 23, a goal: the agent's thinking stays visible, through intermediate artifacts, as its autonomy grows | the product's session: the product document | 2026-12-02 |

## A tenth message, 2026-12-02 — as sent, the project's own facts left out

From a recipient's session that runs a pilot for a customer, on its person's word (2026-12-02):
"self similarity should go directly to Core Harness Keeper". An observation about the method, for
core; nothing is asked beyond reading it. The person's words are relayed here and were not read at
their source; the records it names stand in that tree and were not read.

The work: a question of that tree — how a pilot becomes a method that improves itself: how
understanding of the customer's problem is built, shown and asked for. It reverse-engineers the
research method its sessions used in the pilot.

How it ran, so far:

1. A first structure for the inventory was proposed up front: four kinds of entry (understanding,
   input, ask, artifact). The user set it aside: the structure should come out of the material,
   and the method revises itself by looking back at its own work.
2. One strand was traced from sources as a sample: two sessions' transcripts, the drafts with
   their file times, and the records' history, read by fresh helpers. Reading from sources refuted
   two causal claims the agent had told the user from memory.
3. A shape emerged that nobody had planned. Two helpers working apart both produced **a log of
   moves** — each version of an artifact or understanding, what moved it, and what it revealed —
   and **a snapshot**: corrections, what is held, inputs, doubts, asks, dead ends. Both also
   marked inputs by who stands behind them, in the same six ways.
4. A second, different strand was traced by its own session against that shape. Its note found
   what the shape lacked: relayed movers; reveals about the reader versus about the subject;
   inputs that are a basis other numbers are read off, or a rule; client data held but unread; the
   user's new question as a mover of the goal.
5. The refined ask went to the next sessions.

The self-similarity, in the user's words: "self-incepting research method thought fractal… it goes
by thinking approximate ways to sample (own past), thinks of way to structure the samples (the
inventory), does analysis and uses it to sample better". The same loop runs at three scales:

- **On the customer:** ask, map the understanding, find the weak inputs, ask better.
- **On the method:** sample its own past, shape the samples, analyse, sample better.
- **On the harness:** sessions form roles, which are looked back at and recut. The user sees that
  question as "very related to harness own work on self-incepting roles, it is basically it", and
  also said "sessions are yours and mine visibility into a seam".

The structure repeats as well: a question's body is a log of moves, and its "Where it stands" is
the snapshot.

The anchor proposed against regress: a level of the method is worth keeping only if the level
below gets better. For this pilot, that means the next asks to the customer are better aimed.

The keeper's reading, 2026-12-02. Three places in core meet it, and it proposes no rule. The log
and the snapshot are the form the question store took on 2026-11-30 — dated evidence appended, a
*Where it stands* rewritten whole — reached there apart from core. A claim told from memory and
refuted by the sources is the case the wake's read from records is for. The roles looked back at
and recut are the roles question's, where it is noted as evidence. The anchor is the person's to
make a principle or not; nothing is put to them for it now.

| lesson | holder in this tree | told |
|---|---|---|
| 24, one loop at three scales: sample the own past, shape the samples, analyse, sample better; a level kept only if the level below gets better | the keeper: the way of working; noted at the roles question | — |

## An eleventh message, 2026-12-02 — as sent, the project's own facts left out

From the same recipient's session as the tenth, on its person's word (2026-12-02): "the knowledge
units work should go to the core harness session". It hands the work to the keeper. The person's
words are relayed here and were not read at their source; the traces it names stand in that tree
and were not read.

The user's proposal, in their terms:

- Every incoming file, and every change to what a project knows, should reach the sessions it
  concerns, and those sessions should know to refer to it.
- Inputs, derived results and assumptions alike become one abstraction: a "fact", "memo" or
  "knowledge unit". It has layers of its own: meta about the thing itself (an image's content, for
  example); provenance and trust; evidence and history; where it stands — what is known and what
  is assumed. It works much as a question record does.
- The units' meta is gathered mechanically, so a session can glance at what data is available,
  which results were reached and which assumptions were taken.
- The user notes it is self-similar: such a knowledge base has instances at several levels and
  branches of abstraction.

The evidence for it, from four traces of a customer pilot's work:

- **An input held but unread:** a sheet the client had sent held a count the work needed, until
  the user pointed at it.
- **Answers that lived only in chat** were lost and asked again.
- **A shared basis moved without the sessions that depended on it seeing:** a geometry and a
  calibration, changed in one session.
- **A wrong term and a paraphrase passed between sessions as fact.**
- **A reversal of who stands behind an input:** drawings counted as the client's for a day, then
  turned out to be the project's own.
- **Existing assets that went unreferenced** — an access role, old prompts, an earlier study —
  surfaced only when the user asked or a broad search ran.
- **Production rows of unknown origin.**

Trust, as the user and the sending session refined it:

- A derived figure inherits its trust: it is as firm as the weakest input it is sensitive to, and
  firmer where two independent sources agree.
- "Origin unknown" is kept apart from "assumed", which means chosen knowingly, with a reason.
- An unclear source is either asked about or marked unknown, never left silent.

The sending session's read, not decided:

- **It reuses the question store's machinery.** Parts are written by script, the body by hand,
  and a window is drawn into every session. A unit would be a sibling record kind on that
  machinery, not a new system.
- **A glance every session reads at its start comes before any push.** Pushing to "relevant
  sessions" needs a judgement each time, and that judgement is what failed in the traces.
- **One home per fact:** a unit points to where its fact is argued.
- **Trial by hand before building it.** The pilot's own bases would make a ready trial ground, if
  core wants one. The design and the decision are core's and the user's.

The keeper's reading, 2026-12-02. Taken: the question is opened under the purpose root, where a
new answer of the product waits until the person decides it, and the product's session is told.
Nothing is built and no trial is started on a session's word.

| lesson | holder in this tree | told |
|---|---|---|
| 25, what a project knows — inputs, derived results, assumptions — as one record kind with who stands behind each, glanced at by every session | the keeper: [q-3onwjn](../questions/q-3onwjn-how-does-what-a-project-knows-an-input-a-result-derived-from-it-an-assumption-reach-the-sessions-it.md), waiting on the person; the product's session for its document | 2026-12-02 |
