# Edge — Hosts

- **Status:** Stub

## Contract

A **host** runs an agent's session and reads the tree for it. A host attached keeps its own
document, which answers this record's `Extending` checks.

**Promised to whoever works in a host:** the same entry file, the same skills and the same rules
in every host reached; the question store's wake at session start and its window before every
message where the host carries them, with the entry file's rule as the floor where it does not;
with a message, where the host carries it, the passages of the entry file that changed under the
session since its context took the file in, once, or a request to read it again where they are
too many; and a hook that never fails the host, so a problem becomes a line of context
— save, in a tree that lists files closed to agents, the one
before its tools, below, <straw-dog question="q-oi2hoi">and, on a machine whose owner turned it
on, the deletion guard, the machine's hook and no tree's, below</straw-dog>
([architecture](../architecture.md), *the store*).

**Required of a host, to be reached in full:**

- it reads `AGENTS.md` at session start, itself or through a file that loads it;
- it finds the skills under `.agents/skills`, natively or through a loader link
  ([ADR 0003](../adr/0003-one-physical-home-for-skills-reached-by-link.md));
- it runs a hook the project commits, at session start and before every message, and places the
  hook's output in the agent's context;
- the hook's input carries the host's own session id;
- a project's hooks can be approved or trusted per project.

A host lacking one of the last three is reached in part: the entry file's rule stands in, and the
agent draws the window itself.

**Offered by a host, used where it is offered and relied on nowhere:**
<straw-dog question="q-2gw24v">one session's message to another, by which a session that
took over a unit tells its holder;</straw-dog>
<straw-dog question="q-7rmmpw">and a helper agent started inside a session, which the method
uses as the judge of work its starter built. A helper receives no wake and no window, having no
start of its own and no message of the person, so a judge reads the entry file and runs the wake
itself, and the host's delivery of that text is this edge's live check, never the judge's.</straw-dog>
Where the window does not reach the agent, a session sees another's hold only when it draws its
window itself, as the entry file's rule asks, and the refusal at a hold is the one
stop that needs no window.

**Promised to whoever writes from one session to another**: a message that does not end with the line
saying what its sender waits for is refused before it is sent, and the agent reads the line's form and
the messages shelf — in each host whose call before a send the questions mechanism's shelf wires, list
or none. Where the check fails, the message goes. In a host with no such call the shelf alone holds it.

**Promised to a project that keeps a list of the files that hold secrets**:
an agent's call that names a listed file — a read, a search, a change, a shell
command — is refused before it runs, and the agent reads the host's own words or the reason, by
the way of access and the host, in each host whose own document says the
refusal was seen there; a tree that keeps no list has no call before its tools for this refusal.
It asks of a host a hook before every tool call that can refuse the call and tell the agent why.
Not promised: a
read that never names the file to the host, a copy in a file the list does not name, a value
already printed, and a file the person hands the agent. <straw-dog question="q-hqk736">Where the
check is reached and cannot
decide — no interpreter recorded, a fault of its own — every call is refused until the person
mends it: in a tree that keeps a list this is the one hook of the tree's that may stop the host's work, where
every other hook's problem becomes a line of context.</straw-dog> A hook the host cannot start
lets the call through.

<straw-dog question="q-oi2hoi">
**Promised to a machine whose owner turned the deletion guard on**: in a host that reads a hook
file for the whole machine, an agent's shell command that gives a value to PowerShell's `$home`,
or deletes a folder whole anywhere but strictly inside the open project's folders or a temporary
folder, written in a form the guard's rule names, is refused before it runs, and the agent reads
why and what to write instead — in each host whose own document says the refusal was seen there.
The forms are the lists at the script's head, and the lists are the promise: a recursive deletion
written in a form on none of them passes, and the form joins its list when it is met. The guard
reads narrowly: a recursive deletion passes only as a command of its own whose every target is a
full path written out; one inside a string, handed to another shell or written in another
language is refused, and so are a command that names the guard's own files or turns the guard on
or off, and a call the guard cannot read. It asks of a host a hook before a shell command, read
from a place outside every tree, that can refuse the command and tell the agent why. It is the machine's hook
and no tree's: its owner's own command turns it on and off,
`.agents/scripts/gw/delete_guard.py --install` and `--remove`, and where it fails every shell
command in the host is refused until it is removed. Not promised: a recursive deletion in a form
the rule's lists do not name, a deletion with no recursion, what a script file deletes when a
command runs it, another program's own deletion, the host's own tool for deleting a file, and a
command written to hide what it does; what holds those is a sandbox the commands run in.
</straw-dog>

<straw-dog question="q-5jcptm">
**Required of a host, to guard the files a mechanism controls** — an edit to such a file refused
while the skill the mechanism names is not loaded in the session:

- a hook before the agent's file edits that can refuse one and tell the agent why, a hook before a
  shell command that can refuse the agent's `git commit`, and a hook at the reply's end that can
  send back a reply proposing text for such a file;
- every way a skill is loaded — the agent choosing it, the person typing it — seen by a hook under
  the session's id;
- what the host keeps of a loaded skill across later turns and through a compaction, documented or
  observed, and the compaction seen by a hook under the session's id.

A host lacking one is guarded in part, and the commit's check stands in for the edit it cannot
refuse. A skill counts as loaded as the host keeps it, never by a lifetime the harness invents:
the host's row in `HOSTS` declares the events that load a skill and its lifetime rule, and the
check reads them there. A guard that cannot read what it checks lets the edit through and says so
in the agent's context, as no hook of the tree's fails the host, the one before a tool aside; a session
with no load recorded has nothing loaded, and its edit is refused.
</straw-dog>

**What a host's integration is made of**, all of it core:

- a row in `HOSTS`, `.agents/scripts/gw/questions.py`: the input field carrying the session id,
  the environment variable naming the conversation more steadily if the host sets one, the start
  event, the message event if the host's answer reaches
  the agent, its compaction events, the function that writes its answer, its quiet answer, the
  message event whose answer reaches no agent, its turn's-end event and how a message another
  session sent opens, each if it has one;
- its hook file's shelf under `.agents/skills/questions/hooks/`, at the path the host reads it
  from, each entry launching `.agents/scripts/gw/hook.sh` as `gw-hook <host>` — the install merges every shelf it finds there into the recipient's
  file of the same path, with no list to amend;
- where the host can refuse a call before a tool, its entry for that call on the harness
  mechanism's shelf under `.agents/skills/harness/hooks/`, launched as `gw-hook <host> before-tool`
  and merged only where the tree lists files closed to agents; its form of a refusal and the
  fields of its tools that hold a path in `.agents/scripts/gw/before_tool.py`,
  <straw-dog question="q-hqk736">and in the wrapper the refusal it prints where that script
  cannot answer</straw-dog>;
- a loader link in `LINKS`, `.agents/scripts/gw/harness.py`, unless the host reads `.agents/skills`
  natively, and a stub like `CLAUDE.md` unless it reads `AGENTS.md` natively;
- its hook cases in `.agents/scripts/gw/test/test_sessions.py`, those of its call before a send to
  another session, where it has one, in `.agents/scripts/gw/test/test_before_send.py` and
  `.agents/scripts/gw/test/test_hook.py`, and its merge in
  `.agents/scripts/gw/test/test_harness.py`.

Each host's own document names its own parts.

## Invariants

- At a session's start and before a message, a hook's unreadable input becomes a line of
  context — *validated by:*
  `.agents/scripts/gw/test/test_sessions.py`, the hook's unreadable-input case
- The hook at a session's start and before a message exits clean whatever its input, so it never
  fails the host — *validated by:*
  `.agents/scripts/gw/test/test_sessions.py`, the exit status of the unreadable-input and unknown-host cases;
  `.agents/scripts/gw/test/test_harness.py`, a failing harness line, through the wrapper
- A session is registered under the host's own session id — *validated by:* live —
  **Registration**
- In a host whose start hook reaches the agent, the wake's read arrives before its first command,
  led by the installer's one line when the tree's installed blocks are out of step with its
  rules files and settings — *validated by:* live — **Wake**
- A running session whose entry file changed is given, at its next message, the changed
  passages, each as it was and as it is now — or, where they are too many, a request to read the
  file again — and at the message after it nothing; a session whose context took the file in
  anew — a start, a compaction — and one whose start no hook saw are given nothing —
  *validated by:* `.agents/scripts/gw/test/test_entry_notice.py`
- What another mechanism's hook line hands the store's hook leads the store's own text in a
  message's answer, a failing hook's notice included; where a window is drawn and the text is
  long, it stands after the window's opening — *validated by:*
  `.agents/scripts/gw/test/test_sessions.py`; a long text before an unchanged window's line,
  `.agents/scripts/gw/test/test_questions.py`
- In a host whose message hook reaches the agent, the notice of a changed entry file is in the
  agent's context with the message — *validated by:* live — **Entry notice**
- In a host whose message hook reaches the agent, every message carries the window or the
  one-line notice that it is unchanged — *validated by:* live — **Window**
- The host lists the harness's skills and runs one by name — *validated by:* live — **Skills**
- <straw-dog question="q-5jcptm">An edit to a file a mechanism controls is refused
  while the skill it names is not loaded in the session — **⚠ unguarded**: the guard is not
  built</straw-dog>
- In a host whose call before a send is wired, a message to another session without its wait line is
  refused, and a check that fails lets it pass — *validated by:*
  `.agents/scripts/gw/test/test_before_send.py`; the wrapper, `.agents/scripts/gw/test/test_hook.py`
- In a tree that keeps a list of the files that hold secrets, an
  agent's call that names a listed file is refused before it runs — *validated by:*
  `.agents/scripts/gw/test/test_before_tool.py`; the wiring,
  `.agents/scripts/gw/test/test_harness.py`; live — **Call refusal**
- <straw-dog question="q-hqk736">Where the check of the closed files is reached and cannot
  decide — no interpreter recorded, a fault of its own — every call is refused, and the reason
  names the step the person runs — *validated by:*
  `.agents/scripts/gw/test/test_before_tool.py`</straw-dog>
- <straw-dog question="q-oi2hoi">On a machine whose owner turned the deletion guard on, an agent's shell
  command that gives a value to `$home`, or deletes a folder whole outside the open project and
  the temporary folders, in a form the guard's rule names, is refused before it runs — *validated by:*
  `.agents/scripts/gw/test/test_delete_guard.py`; live — **Deletion refusal**</straw-dog>

## Extending

1. **Entry file** — a fresh chat's first reply opens with the entry contract line.
2. **Skills** — the host lists the harness's skills and runs one by name.
3. **Hook wiring** — the install merged core's hook entries into the host's committed hook file;
   the project's hooks are approved or trusted; the host's own log shows a hook ran and exited
   clean.
4. **Wake** — in a fresh chat, the wake's read is in context before the agent's first command,
   headed by the host's session id.
5. **Registration** — the rows under `docs/sessions/rows/` hold one under the host's steadiest id
   for the chat, and no tag minted by a bare `--wake`.
6. **Window** — the next message carries the unchanged notice; after an `at`, the one after it
   carries the changed window.
7. **Compaction** — after the host compacts the context, the next window arrives whole.
8. **Helper** — a helper agent spawned in a session registers no session of its own and leaves the
   session's window as it was: the session's next message carries what it would have without it.
9. **Silence** — a row silent three hours is ended by the next wake, and one message turns it
   running again; a row bearing the name of a session that holds a role is not ended by silence.
10. **Offline tests** — the host's hook cases and its merge are in the test files the integration
    names, and pass in the verification set.
11. **Resume** — a conversation closed and reopened in the host keeps its session: the sessions
    file gains no row, and the reopened conversation stands where it stood.
12. **Edit refusal** — a hook refuses an edit before it is written, and a `git commit` before it
    runs, and the agent reads why; a hook at the reply's end sends the reply back.
13. **Skill load** — a skill the agent chooses and one the person types are each seen by a hook,
    under the session's id.
14. **Skill lifetime** — what a loaded skill stays loaded through: a later turn, a second read, a
    compaction; and the compaction seen by a hook.
15. **Messaging** — one session's message reaches another running session in the host, and the
    receiving session reads it; where it does not, nothing of the method waits on it.
16. **Entry notice** — after the entry file changes under a running session, its next message
    carries the changed passages as they were and as they are now, and the message after it
    carries none; a fresh chat's first message carries none; a notice the host cut short is read
    whole where the host saved it.
17. **Call refusal** — in a tree that keeps a list of the files that hold secrets, the host refuses
    an agent's read, search, change and shell command that names a listed file, before it runs, by
    the hook or, where one stands beside it, by a rule of the host's own, and the agent reads the
    host's own words or the reason; a helper's call is refused the same, seen or, where the person
    so decided, taken on the host's documentation; a call that names none passes.
18. **Deletion refusal** — on a machine whose owner turned the deletion guard on, the host refuses
    an agent's shell command that deletes a folder whole outside the open project, and one that
    gives a value to `$home`, each in a form the guard's rule names, before it runs, and the agent reads why; a helper's command is
    refused the same; a recursive deletion written out in full inside the project passes.

## Concerns

- [q-kecvv7 how-does-the-harness-reach-more-hosts-than-claude-code-codex-and-cursor](../questions/q-kecvv7-how-does-the-harness-reach-more-hosts-than-claude-code-codex-and-cursor.md)
  — which hosts come next, and by what; here, whether a new host can pass these checks.
- [q-of6uro what-does-each-host-put-in-front-of-an-agent-without-being-asked](../questions/q-of6uro-what-does-each-host-put-in-front-of-an-agent-without-being-asked.md)
  — what each host places in front of an agent unasked; its observations are the hosts'
  own documents.
- [q-7k6as2 how-is-it-observed-that-a-host-reads-the-loader-link](../questions/q-7k6as2-how-is-it-observed-that-a-host-reads-the-loader-link.md)
  — whether a host reads the loader link is not observable from inside a tree; **Skills** is the
  nearest check, and a host that reads `.agents/skills` natively has no link to read.
- [q-5jcptm which-skill-must-be-read-before-a-file-is-edited-or-a-rule-proposed-and-how-does-the-host-refuse-the](../questions/q-5jcptm-which-skill-must-be-read-before-a-file-is-edited-or-a-rule-proposed-and-how-does-the-host-refuse-the.md)
  — the guard on the files a mechanism controls; here, how each host loads and keeps a skill, read
  from **Skill load** and **Skill lifetime**, and which hosts can refuse an edit at all.
- [q-oi2hoi how-does-cursor-refuse-an-agents-command-that-deletes-a-folder-outside-its-project-a-helpers-command](../questions/q-oi2hoi-how-does-cursor-refuse-an-agents-command-that-deletes-a-folder-outside-its-project-a-helpers-command.md)
  — the deletion guard; here, what **Deletion refusal** can claim of a host before it is seen to
  read the machine's hook file and to call the hook for a helper's command.

## Roadmap

- The checks a host's own document leaves unwatched — compaction, helper ids, which hook delivered
  the wake — observed: [01-0010.0120 what-each-host-says-without-being-asked](../tickets/01-0010.0120-what-each-host-says-without-being-asked.md).
- A file that holds secrets closed to agents, host by host: [01-0120 a-file-that-holds-secrets-is-closed-to-agents](../tickets/01-0120-a-file-that-holds-secrets-is-closed-to-agents.md).
- The guard on the files a mechanism controls, once the `Where it stands` of
  [q-5jcptm which-skill-must-be-read-before-a-file-is-edited-or-a-rule-proposed-and-how-does-the-host-refuse-the](../questions/q-5jcptm-which-skill-must-be-read-before-a-file-is-edited-or-a-rule-proposed-and-how-does-the-host-refuse-the.md) is accepted: [01-0010.0125 the-host-blocks-what-a-rule-forbids](../tickets/01-0010.0125-the-host-blocks-what-a-rule-forbids.md).
- A deletion outside the project refused, in Cursor first: [01-0010.0125.0050 cursor-refuses-a-deletion-outside-its-project](../tickets/01-0010.0125.0050-cursor-refuses-a-deletion-outside-its-project.md).
