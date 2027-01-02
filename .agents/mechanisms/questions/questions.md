# questions — every open question of the tree is kept in one store, with each session's current question known

- **instruction** `.agents/skills/questions/SKILL.md` — the calls, and closing, branching and dropping; the entries' shape in `QUESTION-FORMAT.md` beside it
- **state** installed
- **record of** what must always hold
- **owner** core

## How it works

A discussion opens a question, splits it, dives into one branch and moves on; what was left open
above is carried in nobody's record. The store writes every open question down with its relations
and its state, and every running session's current question beside them, so a question left behind
is found again and an answer landed above an unexpanded shape is caught.

**The unit is the open question.** One entry per question, with two relations kept apart — *part
of*, a decomposition, and *depends on*, cannot be asked until — and a closure by recorded kind.
Level is depth in that structure, derived and never written; a shift in a conversation is a message
attaching to a different question. A ticket is a method's goal and stays the method's; the store is
core's substrate, beneath whatever method a tree runs.

**Three roots from the start.** <straw-dog question="q-5wbvz6">A store holding no entry, at a first install or an update, is
seeded with three root questions and nothing else — no parts under them, no links between them:
the purpose, the structure, and the space of neighbours, history and evolution the project moves
in, worded or named on the shelf [`STORE-ARRIVAL.md`](../../skills/questions/STORE-ARRIVAL.md).</straw-dog> Each is where a person's
judgement is spent: choosing the goal from the space of ideas; correcting the model where it is
ineffective, wasteful or destructive in the structure; and seeing what the model misses in the
landscape, which can move both the others. *What is this project?* is what the three answer
together, never an entry. How one root's answers bear on another's is the project's own, so
nothing fixes it. A line of the shelf's `roots` block is a root's words, or `from <shelf>`: the
root that shelf declares, the one line of its `root` block, a grammar the store owns
*(the person, 2026-12-21)* — so a root worded with a leading lowercase `from ` is read as a
declaration. <straw-dog question="q-o3ps2o">A
shelf a line names is always there: a named declaration that is missing is a damaged tree, and the
seed refuses it rather than seed a store short, which could not be seeded again.</straw-dog>

**The turn.** Before drafting, the agent reads the window — the path from the root to its session's
current question, the children along it, how many stand open deeper, which the tree under one
question draws, the other roots, the other sessions — and says what the turn is: on a question, placed on the lowest one that contains
the message and never on one that only resembles it, nor on a far one that holds it only as it
holds everything beneath it, where the parent is missing and is opened; a process, the agent carrying out what it
knows how to do, which is placed nowhere; uncharted, a question whose home the person settles; or
banter, a message that asks nothing of the work. Answering that message writes and settles nothing;
work already required in the session continues and determines what the turn is.
What it places it writes by calling the script, one call per event, each
validated and written whole; the script gives a new question an id that never changes, and its
place is its *part of* alone, so a move rewrites that line and nothing else; a
reword gives an open question new words under the id it has, since the same question means the
same answers and never the same wording. The
window prints position,
never relevance: the one judgement of the turn is the agent's. The rule placing a message is
installed at tier 1, since its occasion is every turn.

**What keeps coming back rises.** A question reached twelve hours or more after it was opened or
last struck is struck, counted by the script from the `at` call with no judgement of the agent's;
the count shows on its line of the tree and ranks it where a session starts. The time gap tells a
return from a stay without telling sessions apart, so a resumed conversation's new id changes
nothing; a question worked for days strikes too, so the count ranks time spent as well as returns.

**Which role answers.** In a tree whose local rules hold a table of roles, a question answers to its
parent's role unless it carries a mark of its own, `none` included; the role is computed at each
reading and only a difference is written, so a call takes off each mark it made repeat the parent's.
The agent gives it at `open` or by the `role` call; a call that changes roles — a move and an
`open --between` too — names each question whose role changed, the session that holds the role given, and,
for a role other than the parent's, asks whether the question is a part of the parent at all. The
table is read by the session script; a role it lacks is refused at the call and fails the check,
which finds, and refuses none of, the open questions no role holds. In a tree with no table every
mark is refused and nothing else changes. <straw-dog question="q-kp6t2g">The
window shows no role; `--tree` does.</straw-dog>

**Delivery.** Where a host's hooks can add context, the window comes from them, and the session
mechanism's registration with it; the rule stays the floor every host reads. Claude Code
and Codex take context at session start and before every message; Grok Build's hooks put none in
front of its agent, so the agent draws the wake and the window by the rule, and the hooks only
register the session and mark it seen. At a turn's end, where the host has a hook there — Claude Code's
`Stop` — the store reads the finished reply and keeps the marks of its decisions. From the first line
opening with ⚖️ on, a wait is named by the first question in a table's row, and in the decision
told out under a ⚖️ heading, which a table's header row is not, the rows between left out — linked
to its entry, else by its id as written; each such open question asks the person, save one in another running session's work — at
or under the question it stands on, unless this session stands there too or below it, or in a
unit it holds — which is that session's to put and is never written; one both stand on is both
sessions'. No reply takes a mark off, nor a close save a merge or a supersession, which carries it to its
target: the `unask` that records the person's answer
does, or the `unask` a session makes as it sends a wait at a cut to the session the
part was cut for, where nothing else waits on it (S12 a part cut for a session takes what the
others carry for it) — a mark lost costs a wait, a stale one a line: a marked wait whose answer the
question already records is reported as taken and its mark taken off, never brought again
*(q-2cbkvs what-must-a-decision-put-to-the-person-carry decision 8)*.
Nothing is said back. The window lists the branch's marks, the rows the reply shows.
Before a send to another session, Claude Code's call before a tool, wired on this mechanism's
shelf, runs the session mechanism's refusal of a message without its wait line.
A window stays in the conversation once drawn, so the next is drawn
only when what it shows moved — another running session read for the unit it holds, never its
position, save where that makes a wait the other's or gives it back — and again at a start or after a
compaction. It is kept under a host's cap on what a hook puts in front of the agent, past which the
host shows the beginning alone; so it opens, inside that beginning, with what the session acts on —
its question, its unit, the path, the waits, the other running sessions with their units — and counts
there what it leaves for below. What is handed to it to say first leads it while short and follows
that opening when long, the rest then left to the next message
*(q-t7qsuq what-does-the-window-show-first-so-that-what-a-session-acts-on-stands-inside-what-the-host-shows decision 1)*.
Either form ends with the counters — <straw-dog question="q-2zouxq">the tree's open tickets,</straw-dog> open questions and straw dogs, each
with what came and went since the session's previous window, matched by name — since <straw-dog question="q-2zouxq">a ticket or</straw-dog>
a straw dog moves while no entry does; the names are remembered outside the tree beside the
window's own memory, which a compaction empties and they outlive.
<straw-dog question="q-4seese">In a linked git worktree a drawn window adds a line saying the
worktree reads and writes its own branch's copy of the store, which reaches the other sessions
only when the branch is merged.</straw-dog>

**Principles**, behind the rules and never installed:

- **Depth is the instrument against breadth**: when a question's open children outgrow what the
  window can show, find the question they jointly serve and insert it above them.
- **A skipped question is found by impasse**, or by the method's plan, never by walking
  presuppositions upward.
- **Decide at the level asked**; go down to look, and return.
- **Descend or hold is a value question**: resolve the higher question first only when its answer
  could flip this one and is cheaper to get than the flip would cost; otherwise decide under it,
  record the dependency, and the answer is born suspect.
- **The same question means the same answers**, never the same wording.
- **A question is held when it is worth its cost**, when someone can say what one might have
  thought instead, and when a clairvoyant could answer it without judgement.

**Three levels**, each usable without the next: the store, where the agent judges and nobody watches
it; a judge outside the generator, which catches the agent's own descents; the hook, after which
nothing is left to remember. The window's half of the hook lands with the store; so does the mark
of a reply's decisions, written after the turn with no judge, since it reads what the reply names
and judges nothing; placing the turn after it waits on the judge. Whether a question is load-bearing, or hides parts, is the judge's to
judge, since the agent fails at both; without a judge the instruction stands where the agent reads
it, and the agent tries.

**Rights.** An agent's rights over the store come from the archetype it starts with.
<straw-dog question="q-p4sdnv">Every archetype that reaches the store holds every right, so the store
checks none. The skill set an agent starts with is no part of its archetype: it belongs to what its
kind of session gets of the harness. Which mechanism keeps archetypes and roles is not
settled.</straw-dog>

## Moments

| moment | instructed by | kind, and why |
|---|---|---|
| placing a message before answering it | `AGENTS.md` | |
| naming a question in a reply by its id and its slug, a decisions table's row by its id alone | `AGENTS.md` | |
| rewriting a question's `Where it stands` whole as the session leaves it by an `at` on another, before it clears its context, and after a compaction | `AGENTS.md` | |
| reminding a session of that rewrite, at an `at` off an open question and in the window after a compaction | `.agents/scripts/gw/questions.py` | |
| closing, branching or dropping a question | `.agents/skills/questions/SKILL.md` | |
| giving a question the role that answers for it, at its opening or later | `.agents/skills/questions/SKILL.md` | |
| naming the roles a call changed and the session to tell, and asking for the role at an `open` that gave none | `.agents/scripts/gw/questions.py` | |
| re-parenting, merging or pruning by hand | `.agents/skills/questions/SKILL.md` | |
| drawing the window | `.agents/scripts/gw/questions.py` | |
| delivering a session's window through a host's hook | `.agents/scripts/gw/questions.py` | |
| keeping the marks of a reply's decisions at a turn's end | `.agents/scripts/gw/questions.py` | |
| writing entries and the position from a call | `.agents/scripts/gw/questions.py` | |
| writing a question's argument, the body after its parts, by hand | `.agents/skills/questions/QUESTION-FORMAT.md` | |
| landing a decision an align makes, and holding one with nowhere to land yet | `.agents/skills/align/SKILL.md` | |
| checking the store | `.agents/scripts/gw/questions.py` | |
| finding, at a maintenance, an open question a decision in force answers or makes moot, and putting it to the person or marking it as asking them | `.agents/skills/maintain/SKILL.md` | |
| reading the store at a session's wake: the most struck, what asks the person, the deferred, the straw dogs due | `.agents/scripts/gw/questions.py` | |
| marking an open question as asking the person, shown by every wake until it is answered, its mark taken off on the person's word before the question closes, a merge or a supersession carrying it to its open target; its mark taken off by the session that sends its wait at a cut, where nothing else waits on it (S12 a part cut for a session takes what the others carry for it) | `.agents/skills/questions/SKILL.md` | |
| <straw-dog question="q-huss2x">reading the path ahead at the wake and on request: the roadmap's rows, the work in hand, what was touched lately with no ticket, the candidates with their reasons and the running sessions beside each, the roots</straw-dog> | `.agents/scripts/gw/questions.py` | |
| writing the session's leans | `.agents/skills/conclude/SKILL.md` | |
| leaving a finished subtree out of the window, where it stands | `.agents/scripts/gw/questions.py` | |
| installing this mechanism into a tree, with the rest of core | `.agents/scripts/gw/harness.py` | |
| seeding the roots of a store holding no entry, called by the install | `.agents/scripts/gw/questions.py` | |
| judging a message outside the agent | — | <straw-dog question="q-epk7c6">not yet</straw-dog> |
| detecting a shape that hides children | — | <straw-dog question="q-mro2st">not yet</straw-dog> |
| holding a ticket's open questions under the question it answers | `.agents/skills/ticket/TICKET-FORMAT.md` | |
| saying which straw dogs are due | `.agents/scripts/gw/questions.py` | |
| carrying the hook wiring into a recipient tree | `.agents/scripts/gw/harness.py` | |
| <straw-dog question="q-ubd6uz">migrating a store whose ids say where a question sits to ids that never change, once in each tree</straw-dog> | `.agents/scripts/gw/migrate_ids.py` | |
| <straw-dog question="q-rslc3e">bringing each entry's body in a store that predates the form to it, and an owner an older `assign` named by its record's id alone to its slug, once in each tree</straw-dog> | `.agents/scripts/gw/bring_to_form.py` | |
| removing this mechanism from a tree | — | <straw-dog question="q-qzeuf3">not yet</straw-dog> |

## Install adds, uninstall removes

| part | where |
|---|---|
| instruction file | `.agents/skills/questions/SKILL.md` |
| this doc | `.agents/mechanisms/questions/questions.md` |
| the records' format | `.agents/skills/questions/QUESTION-FORMAT.md` |
| the shelf of a fresh store's roots, each a root's words or the mechanism's shelf that declares it | `.agents/skills/questions/STORE-ARRIVAL.md` |
| its rules file | `.agents/mechanisms/questions/questions.rules.md` |
| the store's script | `.agents/scripts/gw/questions.py` |
| its tests | `.agents/scripts/gw/test/test_questions.py`; the marks hook's, `TheMarksAtATurnsEnd` in `.agents/scripts/gw/test/test_sessions.py` |
| <straw-dog question="q-ubd6uz">the one-time migration</straw-dog> | `.agents/scripts/gw/migrate_ids.py` |
| <straw-dog question="q-ubd6uz">its tests</straw-dog> | `.agents/scripts/gw/test/test_migrate_ids.py` |
| <straw-dog question="q-rslc3e">the one-time bringing to the form</straw-dog> | `.agents/scripts/gw/bring_to_form.py` |
| <straw-dog question="q-rslc3e">its tests</straw-dog> | `.agents/scripts/gw/test/test_bring_to_form.py` |
| the shelf of Claude Code's hook wiring | `.agents/skills/questions/hooks/.claude/settings.json` |
| the shelf of Codex's hook wiring | `.agents/skills/questions/hooks/.codex/hooks.json` |
| the shelf of Grok Build's hook wiring | `.agents/skills/questions/hooks/.cursor/hooks.json` |
| its line endings, kept LF in every clone | `.agents/.gitattributes` |

## Relies on, and does not own

| part | where | owner |
|---|---|---|
| citation reader | `.agents/scripts/gw/docs_corpus.py` | `mechanism-shape` |
| test harness | `.agents/scripts/gw/test/repository.py` | `mechanism-shape` |
| the shape check | `.agents/scripts/gw/mechanisms.py` | `mechanism-shape` |
| the installer | `.agents/scripts/gw/inject_rules.py` | `mechanism-shape` |
| the hooks' wrapper — a host's hooks launched by a Git alias, Git's `pre-push` by the clone's hook file — which finds the interpreter | `.agents/scripts/gw/hook.sh` | `mechanism-shape` |
| the wrapper's part under the interpreter, which runs the store's hook and hands it what the other mechanisms' hook lines print: the installer's, the harness mechanism's; and, last, its own line, the local time with its offset | `.agents/scripts/gw/hook.py` | `mechanism-shape` |
| the refusal of a message to another session without its wait line, which Claude Code's shelf here wires before a send | `.agents/scripts/gw/before_send.py` | `session` |
| the interpreter record the wrapper reads, made by the link step | `.agents/scripts/gw/harness.py` | `harness` |
| the rows' script, for each session's row, the table of the tree's roles, and the write that replaces a file whole, tried again while Windows refuses it | `.agents/scripts/gw/sessions.py` | `session` |
| <straw-dog question="q-2zouxq">the ticket maintainer, for the live tickets the counters count and the path reads</straw-dog> | `.agents/scripts/gw/tickets.py` | `ticket` |
| the product document's reader, for how much of each answer is built, which the path shows | `.agents/scripts/gw/product.py` | `product` |
| the roadmap's keeper — its rows the path prints first, once the person has ordered the work | `.agents/skills/pathfinder/SKILL.md` | `pathfinder` |
| <straw-dog question="q-ubd6uz">the mover, which the migration moves the entries with</straw-dog> | `.agents/scripts/gw/move_doc.py` | `ticket` |
| the shelf that declares the purpose root, which the store's shelf names and the seed refuses to go without | `.agents/skills/product/PRODUCT-ARRIVAL.md` | `product` |
| the method's vocabulary | `.agents/glossary.md` | nobody removable |

## What it produces, and who reads it

- **A fresh store's roots** — *what it intends to become* — read by the first session's `/recall`
  and every window after, before the project has written a question of its own; worded on the
  shelf or by the mechanism a line of it names, written by the script, the project's from then on.
- **The entries** — *what it intends to become, what happened once closed* — read by the script at every window, wake, path, call and check, by a
  person through `--tree`, by the product mechanism's script, which asks `realizes` for each
  question's trace link — a part the store keeps as written and never resolves — and by the other
  mechanisms' scripts through `read_store`: the rows' for what a row names, the ticket maintainer
  for what a ticket answers, the straw dogs' listing and the shape check for whether one is due.
- **Each entry's evidence**, `docs/questions/evidence/<id>.md` — *what happened* — read by a person
  or an agent taking the question up, through the line its entry ends with, and by `passes.py` for the
  judge's passes it writes there; the store's check holds each
  entry to the shelf's form — `Where it stands` and `Decisions`, once each and in order, no dated
  heading in them, the line last and naming its own file — and every file of evidence to its entry,
  and reads no evidence's text.
- **The window** — *what exists* — read by the agent at a start, after a compaction and before every
  message where what it shows moved, from the host's hook or the rule. After a compaction, where the
  host's start hook is told so — Claude Code's and Codex's shelves both match it — it opens with the reminder to rewrite the `Where it stands` of the open question the session
  stands on, the summary still holding what moved; an `at` off an open question prints the same
  reminder for the one it leaves.
- **The wake's read** — *what exists* — read by the agent at session start, from the hook or `/recall`; it names
  the straw dogs due, whose text `/maintain` rewrites, and every open question asking the person, which
  `/recall` puts to them as a decision until it is answered and its mark taken off with `unask` *(the user, 2026-10-25 and 2026-10-26)*;
  S12 (a part cut for a session takes what the others carry for it) adds the `unask` of the session
  that sends its wait at a cut.
- **The fingerprint of each session's last window**, outside the tree — *what exists* — read by the script alone,
  to tell whether anything moved; a start or a compaction clears it.
- **The hook wiring** — *what must always hold* — read by the installer, which merges each shelf
  file into the host file at its own path beside the project's hooks, and by each host from there.
  Claude Code's shelf carries, beside the store's hooks, the call before a send to another session,
  which the session mechanism's `before_send.py` answers through the hooks' wrapper.
- **The hook's answers** — *what exists* — read by the host, which places them in the agent's
  context, the lines the hooks' wrapper hands over as `GW_NOTICE` leading them, a long one after a
  window's opening.
- **The reading of a hook's payload**, `hook_input` and `session_of` — *what exists* — read by the
  harness mechanism's hook line, `entry_notice.py`: the payload as the host wrote it, and the host,
  the event and the session it speaks for.
- **The check's report** — *what exists* — read by `/maintain` at its pass, by `/verify` through the
  verification set and by the pre-push check, `harness.py --pre-push`, at a push that carries a file
  of the method, and by the CI run at every push and pull request where the project holds core's
  workflow.
- **The former ids** — *what happened* — `docs/questions/former-ids.md`, written once by the
  migration: each old id beside the id it has now, read by the script to tell a session naming an
  old id where it went, and by a person reading history.
- **The rules file** — *what must always hold* — read by the installer alone. Its blocks sit in the
  entry file, `/recall`, `/conclude`, `/maintain` and `/align`.

Nothing else; the tree is rendered on request and never committed.

## Not yet at the shape

**Three `not yet` rows**, each bound to an open question.

<straw-dog question="q-la5n2i">
**The store's paths** are painted doors held by hand in the shape check.
</straw-dog>

## What retires this

If it works, nothing: it is the core other things are built on. Two conditions would show that it
does not work as a substrate. A host that comes to keep a conversation's question structure itself
— position, tree, and the moments with the same outputs — in which case the store is the host's.
Or its own measure: over a stated span, the calls and suspect marks led to no amendment
the session would not have made anyway, counted as judged shifts, suspect marks cleared and
reopenings refused against the turns and tokens spent declaring — it costs and does not save. The
store becoming the ticketing is not a retirement.

## What would show it working, graded by someone who did not build it

Three yes-or-no tests, pre-registered at the align that incepted it:

1. Drift deliberately in a chat: does the turn's `at` call name the shift in the same turn?
2. Break a session at a deep question: does the next wake open at it, with its path?
3. Change a parent's answer: is every child under it reported suspect before anyone reads them?

The third is what the mechanism was raised for. And per host, recorded as observed or not: does a
live session register under the host's own id through its hook, and, in Claude Code and Codex, is
the window in context before the agent drafts, with no call of its own?
