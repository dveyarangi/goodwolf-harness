# Evidence of q-5jcptm

- **record of** what happened

## Why it is open, the user, 2026-10-24

Two rules that were in place and did not fire, on the
same day: the reply-layout rule says a proposed rule is *written through /skill-up*, and
`/skill-up`'s own description says *use whenever writing any agent instructions, whether to a file
or directly in a reply*; the session proposed a rule for the product skill and amended the harness
skill and its shelf several times without reading `/skill-up`. And it rewrote the front page without
reading `/product`, whose mechanism lists *the root README told from the document* as its own. Register
entry 50 has now been struck three times, each amendment a rewording; rewording has not made it fire.
The user: *every file of ours must be edited through its skill or mechanism, and this must be
enforced mechanically, through hooks.*

**What the hosts allow, as known today.** Claude Code passes a hook before a tool runs the tool's
name, the file's path and the session's transcript path, and an exit with code 2 refuses the call
and hands the agent the reason: a hook can refuse an edit to a file whose owning skill was not read
in the session, read from the transcript. A hook at the end of a reply can refuse to stop and send
the agent back, so a reply proposing a rule with no `/skill-up` read can be returned. Codex and
Cursor: which of their hooks can refuse an edit is not verified — today the harness wires only their
session and prompt events. A write through the shell is not seen at the edit; git's pre-commit can
refuse a commit whose records fail their checks, on every host.

**What is to be settled.** The map from file to the skill that must be read before it is edited —
the mechanism docs' parts tables already say which mechanism owns which file; what an edit
proves by the skill being read, and what it does not; which acts besides an edit — a proposed rule,
a commit — are held this way; and what the hosts that cannot refuse an edit get instead.

## Facts gathered at the align, 2026-10-24

**The tree.** Nine mechanisms declare their parts: 73 paths, each with exactly one owner, none
disputed. The records the mechanisms keep — the question store, the tickets, the product document,
the edge records — are not in the parts tables; they are named in prose under *What it produces*.
Fifteen of the twenty-four skills have no mechanism (`Mechanism: not yet`), so their files have no
owner by the tables.

**Codex CLI**, from its hooks documentation (learn.chatgpt.com/docs/hooks), read 2026-10-24 through
a summarising fetch, field names to be spot-checked: a PreToolUse event covers `apply_patch` and
Bash, and denies with `permissionDecision: "deny"` and a reason, or exit code 2; a Stop event takes
`decision: "block"` and its reason becomes the next prompt, with a `stop_hook_active` guard; every
hook gets `transcript_path`, whose format the documentation calls not a stable interface; project
hooks load only when the project's `.codex/` layer is trusted. The documentation calls tool hooks
*a useful guardrail, not a complete enforcement boundary*.

**Cursor**, from cursor.com/docs/agent/hooks, the same day and caveat: `afterFileEdit` cannot block;
a generic `preToolUse` can deny with a message to the agent, but which tools it covers is not
documented; `beforeShellExecution` can deny a command; `stop` cannot block, but its
`followup_message` is submitted as the next user message, under a loop limit; every hook gets
`transcript_path`, and nothing says whether it records the rules or skills read.

**Claude Code**, from code.claude.com/docs/en/hooks and the sessions page, 2026-10-24: a PreToolUse
hook receives `session_id`, `transcript_path`, `tool_name` and `tool_input` — for Write and Edit an
absolute `file_path` — and, in a subagent, `agent_id`; it refuses with `permissionDecision: "deny"`
and a reason *shown to Claude*, or exit code 2; a matcher lists tools with `|`, and Bash and
PowerShell are separate tools whose `command` is seen. A Stop hook refuses to stop with
`decision: "block"` and a reason that becomes the next instruction, guarded by `stop_hook_active`
and capped at eight continuations; it receives `last_assistant_message`. The transcript's entry
format is internal and changes between versions, and how a skill read is recorded there is not
documented. A skill reaches the session two ways, each with its own event: a PreToolUse on `Skill`
when the agent calls it, a `UserPromptExpansion` with `command_name` when the person types the slash
command. Subagents fire the same hooks. **So the documented route is not to read the transcript but
to have those two events write that a skill was read, keyed by the session**, which the store's
session rows already are.

## How long a skill read lasts, by host, 2026-10-24

**Claude Code**, from code.claude.com/docs/en/skills, quotes checked against the page, and the
context-window, hooks and sub-agents pages through a summarising fetch: an invoked skill's text
*enters the conversation as a single message and stays there across later turns*, and the file is
not read again. A second invocation whose text is unchanged adds *a short note that the skill is
already loaded rather than a second copy*; the full text is added again only when it differs. At
compaction the most recent invocation of each skill is re-attached after the summary, its first
5,000 tokens, within 25,000 tokens for all skills together, filled from the most recent, so older
skills can be dropped entirely. `PreCompact`, `PostCompact` and `SessionStart` with source `compact`
fire around it, each with `session_id`. A subagent does not see the skills its parent invoked,
save a fork; whether a hook fired in a subagent carries `agent_id` on PreToolUse is not stated.

**Codex CLI**, from learn.chatgpt.com/docs/build-skills and /docs/hooks: a skill's full text is
loaded *when they decide to use that skill*, how it is delivered is not documented, and no hook
fires on a skill; explicit invocation is `$skill`. How long the text stays and what compaction does
to it are not documented. `PreCompact` and `PostCompact` exist, with `session_id`; `SessionStart`
has source `compact`. PreToolUse covers Bash, `apply_patch`, MCP and other local function tools, so
a `cat` of a SKILL.md is seen in the command, and no file-read tool is named.

**Cursor**, from cursor.com/docs/context/skills and /docs/agent/hooks: the agent *decides when they
are relevant*, delivery is not documented, and a skill typed as `/name` *attaches to one message*;
no hook fires on a skill. Lifetime and what summarising does to a skill are not documented.
`preCompact` observes and cannot block, with `conversation_id`; `preToolUse` covers Read, Shell,
Write and others, and `beforeReadFile` sees a file's path before it is read.

**So**: only Claude Code documents a lifetime, and it is the session's until a compaction that
does not carry the skill forward; on every host a compaction is seen by a hook keyed by the
session or conversation. Re-reading a skill in Claude Code does not bring its text forward again.

## Each host's skill load and lifetime, read deeper, 2026-10-24

The results stand at the [hosts edge](../../edge/hosts.md), in each host's sidecar under **Edit
refusal**, **Skill load** and **Skill lifetime**. Two correct what was gathered above: Cursor's
`preToolUse` covers `Write`, its name for an edit, and can refuse it; and Codex, read in its source
at `970111f`, injects a typed `$name` skill as a user message and has the model read a skill it
picks itself through a tool call, tells the model in its own catalog *Do not carry skills across
turns unless re-mentioned*, and drops every skill text at compaction, re-injecting none.

## The person on holding the reply, 2026-11-24

In the keeper's chat, asked whether to build a guard on a reply that shows a rule's frame — which
the keeper had put as new, this question unread: "да, сторож это хорошая идея, но тогда мы
енфорсим рамку как часть работы, и уже не сможем так легко ее снять. вторая проблема это что
пользователь может просто проигноррировать предложение и тогда сторож сработает вхолостую.
возможно это правильный способ, однако есть еще один - сторожить напрямую изменение файлов
правил?"

Two points against the fifth decision's reply: the frame becomes a part the guard stands on, and
it is a straw dog today; and a proposal the person passes over is held for nothing. No decision:
the fifth stands, and is weighed with these words where its slice is planned.

## A case the test passes, 2026-11-24

The register's entry *76. Rules were proposed in a reply without `/skill-up`*, struck a second
time: the keeper drew a rule's frame twice from the memory of `/skill-up`, the skill loaded in the
session's context both times. The third decision's test — loaded, not read in the turn — passes
both; neither an edit's refusal nor a reply's would have fired. Evidence for whoever takes the
tracer up; no decision. Read in the keeper's transcript the same day: the load was of 2026-11-15,
carried by the host across at least ten compactions, with no call of the skill between.

## The person on the tracer's turn, 2026-11-24

Asked in the keeper's chat whether to start the tracer's ticket now: "я думаю что мы решаем ту же
задачу  - или как минимум улучшаем исполняемость правил - ролями и короткими сессиями - текущая
задача хранилища." The ticket keeps its place in the order. The count the person asked for beside
it, before and after that work:
[q-b4um7c](../q-b4um7c-do-sessions-load-the-skill-their-act-needs-counted-from-the-hosts-transcripts-before-and-after-a-change.md).

## The person on when the guard is built, 2026-11-25

Twice that day. To the keeper, of the guard on rule files: "я думаю что мы решаем ту же задачу -
или как минимум улучшаем исполняемость правил - ролями и короткими сессиями". To the audit's
session, of what the guard reads at a commit: "это решение - усиление если не сработает новая
система ролей". So what is held above stands decided and is not built yet: it is the
reinforcement, taken up if the roles and the short sessions leave the skills unread. What tells
is the second reading of
[q-b4um7c](../q-b4um7c-do-sessions-load-the-skill-their-act-needs-counted-from-the-hosts-transcripts-before-and-after-a-change.md),
against its base of 2026-11-25, once the roles' cut is built.

## History left in the old account, moved at its rewrite — 2026-11-30

The entry's *Where it stands* before 2026-11-30 said, beside what its decisions hold: register
entry 50 had been struck three times, each amendment a rewording; and git's own pre-commit, on
trial in this clone since 2026-11-24, looked at an agent's commits alone.

## A second case the test passes, a recipient's, 2026-12-23

A recipient's session showed a skill's text as a proposal without drafting it through `/skill-up`,
2026-12-13 — the register's entry *76. Rules were proposed in a reply without `/skill-up`, one of
them a placeholder*, its strike of that day. Its harness session told the keeper on 2026-12-23: the
skill had been loaded earlier in that session and its rules were carried from memory, so a test of
the skill loaded in the session's context lets the case by, and a test of the skill run in the same
turn would have held it; the recipient builds no guard of its own and leaves it to core. With the
case of 2026-11-24 above, two on decision 3.
