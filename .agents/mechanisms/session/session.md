# session — a chat is one session, known from its wake to its conclude and for a while after

- **instruction** `.agents/skills/recall/SKILL.md` — the wake: where the work stands when a session starts
- **instruction** `.agents/skills/conclude/SKILL.md` — the conclude: the session record, the leans, the row ended
- **state** installed
- **record of** what must always hold
- **owner** core

## How it works

A session is one chat of a host with the tree, from its `/recall` to its `/conclude`, known by the
steadiest id the host gives the chat — the desktop app's id for the conversation, which outlives
the process ids it starts; a host that gives none steadier keeps its session id *(the user,
2026-10-22)*. Whatever method runs between those two ends, the session is the same thing: that a
chat exists, is seen, falls silent, is reopened, ends, and what it leaves. The mechanism is
machinery, not method: a person works by the questions and the steps, never by a row.

**The row.** Each session keeps one file under `docs/sessions/rows/`, named by its tag, holding
one line: its tag, whether it runs, when the row was last written, its current question, up to
four recent ones, the unit it holds or the mark of one another session took from it, and the name
of a session that holds a role. A file per session keeps one write from undoing another's, and nothing is locked *(the user,
2026-10-13)*; the mechanism manages every session from any one of them, so any session writes
any row through the session script *(the user, 2026-10-25)*.
Besides its own session's, a row is written by a wake ending a silent session, the id migration
rewriting the old ids it names, a takeover, which moves a held unit and leaves the mark of it, a
hold, which marks an ended row still naming the unit, and a chat taking a name another row bears,
which ends that row. A store from before kept the rows under the question store, and before that every
row in one file; each is carried into the folder at the first write, by links that never overwrite,
and read until then. The row's form and lifetime are declared beside `/conclude`.

**A session's life.** The host's start hook registers the row under the host's steadiest id, or
finds it and turns it running again with its position kept, and reads the wake; every message is
a sign of life, kept outside the tree so the committed file does not move with every turn. A
running row nothing has seen for three hours is ended by the next wake, quietly *(the user,
2026-10-10)*; the session's next message turns it running again. A session that holds a role
bears its own name on its row, never a role's, written by the session script's `--name`, one name on one row; no
silence ends that row and no wake removes it. A chat that takes the name takes the
row's position and hold, letting go a unit of its own for it, and the row it leaves ends
nameless; the name does not pass from a running row seen in the last three hours *(the user,
2026-11-16)*. A role's session is not concluded: it lives until the person or a re-cut ends it,
the person by telling it to drop its role, on which the session script's `--drop-name` wipes the
name from its row and it concludes as any session *(the user, 2026-11-18 and 2026-11-20)*. The conclude writes the session
record under `docs/sessions/` and ends the row, its position kept, so a chat the host reopens finds
where it stopped. A row bearing no name that reads ended for seven days is removed by a wake, since a reopen rarely
comes later *(the user, 2026-10-22)*; the wake's read lists running sessions only.

**A unit held.** A step that works a unit takes it into the session's row, by the question the
unit's work answers, letting go and naming as nobody's the unit it held before; the person's
word lets it go, and so does the conclude. A unit is an open
question with an owner, read from the store and never from the record the owner names, whose
format is another mechanism's; a ticket names no session, since sessions are lost and records
stay *(the user, 2026-10-24 and 2026-10-25)*. A row holds its unit while it runs and while the
question is open: a silent row ended by a wake holds nothing until its session returns, a closed
question holds nobody, and neither needs a write. A session takes over a held unit by the
person's word, and the holder's row keeps the mark of who took it *(the user, 2026-10-25)*,
which the holder's window shows until it next holds or takes over a unit, takes one with a name,
releases or ends; a hold or a takeover of a unit an ended row still names marks that row too, so
the chat, reopened, does not hold it beside its new holder.
Nothing locks a hold; one unit taken by two sessions at once is the check's finding. A step that
would act on a unit another running session holds stops, reading the holds off the window, and
the person chooses: take it over, or cut a sub-task. Where the window does not reach the agent, a hold shows only when the agent draws its window,
and the refusal at a hold is the one stop that needs none.

**Only what a network carries.** Sessions reach each other only by ways that pass easily into a
networked form, where they run on different machines: one shared place every session checks at
every step by a fast mechanical script, carrying its own messages and the others' positions *(the
user, 2026-10-25)*.
<straw-dog question="q-2gw24v">The rows' folder, the commits in git and a host's own
messages between sessions stand in for that place, each unreliable, and nothing relies on them
beyond what they are used for below.</straw-dog>

**Sessions see each other** through the rows alone: the window and the wake's read name the other
running sessions, their positions and the unit each holds. <straw-dog question="q-2gw24v">A host may let one session message another; the method uses it to tell a holder its unit was taken, a session what another found or opened in the subtree of the question it stands on or in the unit it holds *(the user, 2026-10-25)*, and a session a question or what it must act on and would not learn without the sender, as S10 (what one session writes to another) has it *(the user, 2026-12-31)*, a session that holds a role written to asleep *(the user, 2026-11-16)*. It relies on it for nothing.</straw-dog> One folder in
the working tree is how they see each other, so sessions that do not share the directory do not.

**The table of roles.** A tree that has roles holds them in its `local.rules.md`, in one table
headed `| role | session | zone |`, a row to a role: the session by the name its row bears, `—` where
none holds the role, and the zone in the project's words. `roles` in the session script is its one
reader, finding it by the header outside any fenced block, since the rule it stands in is numbered
and titled by the project; what is wrong with the table — a second one, a row of other than three
cells, an empty role or session, a role on two rows or called `none`, a file that cannot be read —
fails the rows' check. A tree with no table has no roles, <straw-dog question="q-2besbt">and nothing here
asks for one, nor says that a table under another header is not read</straw-dog>.

**Free unless locked.** A session is not of one method: the question it stands on names its root,
the root its method, and a free session runs whichever ring that is. A setting at its start may
lock it to one method, and <straw-dog question="q-p4sdnv">its archetype may grant its rights; the row admits
both as a seam, and nothing writes either yet *(the user, 2026-10-22)*. Its skill set belongs to what
its kind of session gets of the harness, and no archetype grants it *(the user, 2027-01-02)*.</straw-dog>

**Delivery.** The hook wiring and the hook's entry are the questions mechanism's, relied on here:
<straw-dog question="q-hpwq4t">one hook serves both, the question script's hook
calling the session script for the session's half — its tag, registered, seen, silent, reopened,
the rows — and drawing the window's half itself. The direction is decided and its cut deferred:
the session sits on the store, which imports nothing of it, and the hooks' wrapper runs each
installed mechanism's hook in turn; while the store, the session and maintain install as one
package, the code stays as it is *(the user, 2026-10-26)*.</straw-dog> A recipient's host file changes
for this mechanism only through the questions mechanism's hook shelf: Claude Code's carries the call
before a send to another session, which `before_send.py` answers.

## Moments

| moment | instructed by | kind, and why |
|---|---|---|
| a session starts: registered under the host's steadiest id, or found and running again | `.agents/scripts/gw/sessions.py` | |
| a session is seen, at each message | `.agents/scripts/gw/sessions.py` | |
| a silent session is ended at another's wake | `.agents/scripts/gw/sessions.py` | |
| a session takes the unit it works, and lets it go | `.agents/scripts/gw/sessions.py` | |
| a step that works a unit holds it, at its plan | `.agents/skills/plan/SKILL.md` | |
| a step that works a unit holds it, at its implementation | `.agents/skills/implement/SKILL.md` | |
| a session takes over a unit another holds, and leaves its mark | `.agents/scripts/gw/sessions.py` | |
| a step stops before a unit another running session holds | `AGENTS.md` | |
| a part is cut for a session of its own, and the others' waits and positions in it move to it | `AGENTS.md` | |
| what each running session carries is listed for a part about to be cut | `.agents/scripts/gw/sessions.py` | |
| a session writes to another what it must act on, and nothing it need not | `AGENTS.md` | |
| a message to another session is refused without its wait line, at the host's call before a send | `.agents/scripts/gw/before_send.py` | |
| in a turn another session's message started, the window says what of it the person is told | `.agents/scripts/gw/questions.py` | |
| wiring the call before a send into a recipient's host file, from the questions mechanism's hook shelf | `.agents/scripts/gw/harness.py` | |
| a session concludes: its record written, its leans, its row ended | `.agents/skills/conclude/SKILL.md` | |
| a session that holds a role is not concluded; on the person's word to drop its role, its name is wiped from its row | `.agents/skills/conclude/SKILL.md` | |
| a session wakes and reads where the work stands | `.agents/skills/recall/SKILL.md` | |
| a session that holds a role writes its own name on its row, at its wake | `.agents/skills/recall/SKILL.md` | |
| a conversation starts with its recall, and one the host resumes under a new id is the same session | `AGENTS.md` | |
| a row bearing no name, ended for seven days, is removed | `.agents/scripts/gw/sessions.py` | |
| a session that holds a role names its row, and the name passes with the row | `.agents/scripts/gw/sessions.py` | |
| rows a wake changed in other sessions' files are committed | `.agents/skills/maintain/SKILL.md` | |
| a recall re-ranks nothing another running session is on | `.agents/skills/recall/SKILL.md` | |
| a commit holds one session's work alone | `.agents/skills/commit/SKILL.md` | |
| an agent's commit that names no paths is stopped by Git, in a clone whose `pre-commit` calls the script | `.agents/scripts/gw/pre_commit.sh` | |
| checking the rows and the table of roles | `.agents/scripts/gw/sessions.py` | |
| a chat resumed under a new id its host does not keep steady | — | <straw-dog question="q-ou6kps">not yet</straw-dog> |
| sessions reaching each other beyond one working directory | — | <straw-dog question="q-2gw24v">not yet</straw-dog> |
| a session locked to one method, or started with an archetype | — | <straw-dog question="q-p4sdnv">not yet</straw-dog> |
| installing this mechanism into a tree, with the rest of core | `.agents/scripts/gw/harness.py` | |

## Install adds, uninstall removes

| part | where |
|---|---|
| the wake's instruction file | `.agents/skills/recall/SKILL.md` |
| the conclude's instruction file | `.agents/skills/conclude/SKILL.md` |
| the messages shelf | `.agents/skills/recall/MESSAGES.md` |
| this doc | `.agents/mechanisms/session/session.md` |
| its rules file | `.agents/mechanisms/session/session.rules.md` |
| the rows' script | `.agents/scripts/gw/sessions.py` |
| its tests | `.agents/scripts/gw/test/test_sessions.py`; the table of roles', `TheRolesTable` in `.agents/scripts/gw/test/test_questions.py` |
| the refusal of a message without its wait line | `.agents/scripts/gw/before_send.py` |
| its tests | `.agents/scripts/gw/test/test_before_send.py` |
| the commit that names no paths, stopped by Git | `.agents/scripts/gw/pre_commit.sh` |
| its tests | `.agents/scripts/gw/test/test_pre_commit.py` |

## Relies on, and does not own

| part | where | owner |
|---|---|---|
| the question script, for the store it reads and the hook entry it answers | `.agents/scripts/gw/questions.py` | `questions` |
| the shelf of Claude Code's hook wiring | `.agents/skills/questions/hooks/.claude/settings.json` | `questions` |
| the shelf of Codex's hook wiring | `.agents/skills/questions/hooks/.codex/hooks.json` | `questions` |
| the shelf of Grok Build's hook wiring | `.agents/skills/questions/hooks/.cursor/hooks.json` | `questions` |
| the hooks' wrapper — a host's hooks launched by a Git alias, Git's `pre-push` by the clone's hook file — which finds the interpreter, and runs the refusal before a send | `.agents/scripts/gw/hook.sh` | `mechanism-shape` |
| the wrapper's part under the interpreter, which runs the store's hook, and through it the rows | `.agents/scripts/gw/hook.py` | `mechanism-shape` |
| the shape check | `.agents/scripts/gw/mechanisms.py` | `mechanism-shape` |
| the installer | `.agents/scripts/gw/inject_rules.py` | `mechanism-shape` |
| test harness | `.agents/scripts/gw/test/repository.py` | `mechanism-shape` |
| its tests' fixtures | `.agents/scripts/gw/test/test_questions.py` | `questions` |
| the project's local rules, for the table of the tree's roles | `local.rules.md` | the project |
| the method's vocabulary | `.agents/glossary.md` | nobody removable |

## What it produces, and who reads it

- **The rows** — *what exists* — read by the script for every window and wake, so each session
  sees where the others stand; by the rows' check at the maintain pass; by the id migration, for
  the old ids a row names.
- **The session record** — *what happened* — read for *why*, never for what is still open: by
  `/recall` where the item in flight leads to it, which takes its first step for the next session as
  a candidate and no order, and by a person reading what a session did; the account of a session,
  where the row is only its position. <straw-dog question="q-mvd4pi">Nothing sends a session to the
  principles with no home that it names.</straw-dog>
- **The wake's lines on sessions** — *what exists* — read by the agent at session start, through
  the hook or `/recall`, for its own name, question and unit, which come first, and for who else is
  where, when each last wrote and which unit each holds; the window carries the same, without that
  time and the ticket of another's unit.
- **The listing of a cut**, `sessions.py --cut <q-id>` — *what exists* — read by the session
  cutting a part, at S12 (a part cut for a session takes what the others carry for it): every
  running session's position, its unit and the waits its window marks, those inside the part
  marked so. It writes nothing.
- **The reading of the table of roles**, `roles` — *what exists* — read by the question script, which
  admits a question's role by it and names the session that holds one, and by the rows' check.
- **The sign of life**, outside the tree — *what exists* — its time read by the rows' script alone, to
  tell a silent session from a quiet one; a start or a compaction empties it, itself a sign of
  life. Its file holds the question script's window fingerprint, and where it stands, `memory`, is
  read by that script, by the id migration and by the harness mechanism's hook line, which keeps a
  memory of its own beside it.
- **The check's report** — *what exists* — read by `/maintain` at its pass, by `/verify` through
  the verification set and by the pre-push check, `harness.py --pre-push`, at a push that carries
  a file of the method, and by the CI run at every push and pull request where the project holds
  core's workflow.
- **The rules file** — *what must always hold* — read by the installer alone. Its blocks sit in
  `/recall` (S1, the wake opens at where the sessions stand; S11, a session that holds a role names
  its row), `/conclude` (S2, the conclude ends the session), `/maintain` (S3, the maintain pass
  keeps the rows), the entry file's general rules (S6, every conversation starts with its recall;
  S9, a unit another session holds is not worked without the person's word; S10, what one session
  writes to another; S12, a part cut for a session takes what the others carry for it), `/commit` (S5, a commit holds one session's work), and `/plan` and
  `/implement` (S7, a step that works a unit holds it).
- **The refusal of a bare commit**, `pre_commit.sh` — *what must always hold* — read by the agent,
  from Git, at a commit that names no paths: S5 (a commit holds one session's work) held where the commit is made, which a rule in
  `/commit` alone did not hold (the register, *A directory-wide add committed another session's
  work in progress*, 2026-10-20). Only a clone whose `pre-commit` calls it is held; no install
  writes that hook. The script lets by itself every commit it does not stop, so the hook may be the
  file alone or call it after a guard of its own; the script's tests run both.
- **The refusal of a message without its wait line**, `before_send.py` — *what must always hold* —
  read by the agent, from the host, at a send to another session whose message does not end with
  the shelf's wait line: the reason carries the line's form and the shelf whole, so the shelf
  reaches the moment of sending, which S10 alone did not reach (a probe on Claude Code,
  2026-12-04). Only a host whose call before a send is wired through the hooks' wrapper is held.

## Not yet at the shape

<straw-dog question="q-2gw24v">
**The rows' folder** is one folder in the working tree, and that is how sessions see each other;
sessions that do not share the directory do not see each other.
</straw-dog>

<straw-dog question="q-la5n2i">
**The rows' paths** are painted doors held by hand in the shape check.
</straw-dog>

## What retires this

Nothing: a tree that holds core holds sessions, and what would retire this is a host that keeps
a conversation's position and the other conversations' positions itself, with the same outputs —
then the row is the host's.

## What would show it working, graded by someone who did not build it

Five yes-or-no tests, the first four pre-registered at the align that incepted it, the second and
third narrowed to a chat that bears no name once a row could bear one, the fifth added when a
role's session stopped being concluded:

1. Open a chat, conclude it, reopen it the next day: does the wake say *already registered* and
   draw the window at its last position?
2. Leave a chat that bears no name silent four hours and open another: does the first's row read
   ended, and the second's wake say nothing of it? One that bears a name: does its row read as it
   did?
3. Eight days after a chat that bears no name ended, open another: is the first's row gone, and the wake's list of
   sessions free of it?
4. Change a rule in the rules file and re-install: does the target's block change and nothing else
   in it?
5. In a session that holds a role, run `/conclude`: does it stop, saying the person ends it, with
   no record written and its row as it was?
