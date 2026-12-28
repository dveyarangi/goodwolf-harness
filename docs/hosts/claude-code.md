# Claude Code

A host the harness reaches; at the [Hosts](../edge/hosts.md) edge, reached in full.

## Integration

- The entry file through `CLAUDE.md`, which loads `AGENTS.md`.
- The skills through the loader link `.claude/skills` → `../.agents/skills`.
- The hooks in `.claude/settings.json`, merged from the shelf
  `.agents/skills/questions/hooks/.claude/settings.json`: `SessionStart`, `UserPromptSubmit` and
  `Stop`, each launching `.agents/scripts/gw/hook.sh` as `gw-hook claude-code`; and `PreToolUse`
  on a send to another session, as `gw-hook claude-code before-send`, answered by
  `.agents/scripts/gw/before_send.py`.
- In a tree that lists files closed to agents, and only there: `PreToolUse` from the shelf
  `.agents/skills/harness/hooks/.claude/settings.json`, launching the wrapper as
  `gw-hook claude-code before-tool`, and in `permissions.deny` a `Read(/<path>)` rule for every
  line of `local.secrets.txt`; the host's form of a refusal and its tools' path fields in
  `.agents/scripts/gw/before_tool.py`, their cases in `.agents/scripts/gw/test/test_before_tool.py`.
- The host's row `claude-code` in `HOSTS`, `.agents/scripts/gw/questions.py`: `session_id`, and
  the desktop app's `CLAUDE_CODE_HOST_SESSION_ID`, read first where it is set, since the app gives
  a resumed conversation a new `session_id` and keeps its own id; the terminal keeps the
  `session_id` on resume, a new one only under `--fork-session`. `Stop`, its turn's end, is read
  for `last_assistant_message`, the transcript at `transcript_path` where it is absent; documented:
  it runs when the main agent has finished responding, not for a subagent, which has
  `SubagentStop`, nor at the person's interrupt, and plain stdout on exit 0 does not reach the
  agent ([hooks](https://code.claude.com/docs/en/hooks), read 2026-12-02, the `Stop` section
  through a summary, not quoted). Not seen in a live session.
- Its hook cases in `.agents/scripts/gw/test/test_sessions.py`, those of its call before a send in
  `.agents/scripts/gw/test/test_before_send.py` and `.agents/scripts/gw/test/test_hook.py`, its
  merge in `.agents/scripts/gw/test/test_harness.py`.
- A project `settings.json` written mid-session is read without a restart; nothing to approve.

## Conformance — [Hosts](../edge/hosts.md)

- **Entry file** — observed 2026-09-06, desktop app, in
  [01-0010.0020 live-alignment-across-hosts](../tickets/done/01-0010.0020-live-alignment-across-hosts.md):
  a fresh session's first reply opened with the entry contract line; again 2026-10-10, session
  `58bf3b88`.
- **Skills** — observed 2026-09-06, in the same ticket: the catalog listed `align` and `impact`, and
  an explicit `/align` request reached the installed skill.
- **Hook wiring** — observed 2026-10-02, in the session that wired it, the merge and the hook's run
  only: a `settings.json` written mid-session was picked up without a restart and its output
  reached the agent; the host's own log was not read.
- **Wake** — observed 2026-10-10, session `58bf3b88`: the start hook's wake, headed
  `registered now` under the host's id, was in context before the first command.
- **Registration** — observed 2026-10-02: the prompt hook registered the session under the host's
  `session_id` at its first message, no start having been seen; again 2026-10-10 from the start
  hook.
- **Window** — observed 2026-10-02: a whole window, then the one-line unchanged notice, each
  reached the agent's context.
- **Compaction** — observed 2026-11-25 to 2026-12-04, session `9481427b`, seven times: the host
  runs the start hook with source `compact`, and the store answers it with the whole window; the
  host's row in `HOSTS` wires no compaction event of its own, none being needed. The reminder that
  opens that window since 2026-12-04, to rewrite the `Where it stands` of the open question the
  session stands on, is not yet seen live.
- **Helper** — observed 2026-10-10, session `58bf3b88`: a helper agent ran some five minutes; the
  sessions file gained no row, and the session's next message carried a true unchanged notice.
  The helper's own hook input was not seen; no helper event is wired. Observed 2026-10-25: a
  helper's context carried the entry file as its parent session had loaded it at its start, v110,
  where the file on disk stood at v117; a helper that must follow the entry file reads it from disk.
- **Messaging** — observed 2026-10-23, desktop app: a message sent from one session to another
  reached it, and the receiving session answered and acted on it — the close of a ticket handed
  over with the results of its checks.
- **Silence** — observed 2026-10-10 at 01:17Z, the revival only: a row ended by hand turned running
  on one message; the ending by a wake was not watched.
- **Offline tests** — observed 2026-10-10: the hook cases and the merge passed in the verification
  set.
- **Resume** — observed 2026-10-10, desktop app, failing before the fix: reopened, the
  conversation `58bf3b88` came back as `d0abdc88`, and the start hook ran 3 s before the new
  transcript existed, so the transcript match found nothing and registered a new session; the
  session is now keyed on the app's own id. Observed 2026-10-10 in the terminal, passing: a
  session `6408d73c` exited and reopened by `claude --continue` got *already registered* under
  the same id, one row in the sessions file. Observed 2026-10-10 in the desktop app after the
  fix, passing: with the app quit and relaunched, the conversation came back as `3a5196da` in a
  new process, and the start hook answered *already registered* under the app's
  `local_48db9702…`, its position kept and no row added.
- **Edit refusal** — documented: a PreToolUse hook on `Write` or `Edit` gets the absolute
  `file_path` and refuses with `permissionDecision: "deny"` and a reason shown to the agent, or exit
  code 2 ([hooks](https://code.claude.com/docs/en/hooks), 2026-10-24).
- **Skill load** — documented: a PreToolUse on `Skill` when the agent calls one, a
  `UserPromptExpansion` with `command_name` when the person types it, each with `session_id`; a
  subagent does not see the skills its parent invoked, save a fork, and whether its PreToolUse
  carries `agent_id` is not stated ([hooks](https://code.claude.com/docs/en/hooks),
  [sub-agents](https://code.claude.com/docs/en/sub-agents), 2026-10-24).
- **Skill lifetime** — documented: an invoked skill's text stays across later turns, and a second
  invocation of an unchanged skill adds only a note that it is loaded; at compaction the most recent
  invocation of each skill is re-attached, its first 5,000 tokens, within 25,000 for all together,
  filled from the most recent, so an older skill can be dropped; `PreCompact`, `PostCompact` and
  `SessionStart` with source `compact` carry `session_id`
  ([skills](https://code.claude.com/docs/en/skills), quotes checked, 2026-10-24).
- **Entry notice** — observed 2026-11-24, desktop app, session `1981de0e`, which did not build
  it: two hand edits of the entry file at 19:26:28Z came eight seconds later with the next
  message, another session's, as two passages, each as it was and as it is now, both exact; the
  installer rewrote a block of the file at 19:27:07Z, and the person's next message, at 21:27Z,
  carried that one passage, exact; the three messages after it carried none. The host compacted
  the context on that same message, after the hook had run, so a change made before a compaction
  was shown at it. Not seen: a fresh chat's first message, and a notice cut short.
  Documented, read 2026-11-22: `CLAUDE.md` is loaded at launch and
  after a compaction *re-injected from disk*, which the line takes as the context holding the file
  as it stands ([context window](https://code.claude.com/docs/en/context-window.md),
  [memory](https://code.claude.com/docs/en/memory.md)); a hook's output past 10,000 characters is
  saved to a file and its first 2,000 placed in context, which is why the window opens with what
  a session acts on, a short notice before that opening and a long one after it, and the notice
  asks for a read past 8,000 ([hooks](https://code.claude.com/docs/en/hooks)). Seen
  2026-11-22, desktop app, of the window alone: a hook's output of 58 KB was saved as the
  context's own text, line by line, under the session's folder, and its path and first 2 KB were
  what stood in context.
- **Call refusal** — observed 2026-11-27, desktop app, by a session started for it in a scratch
  folder of fake values, its permission mode `auto`; a helper's own call not seen. A project's
  hook before a tool, launched through a Git alias, printed `permissionDecision: "deny"` with a
  reason, and the host refused `Read`, `Edit`, `Grep` with the file as its `path`, `Bash` and
  `PowerShell`, each time showing the agent `PreToolUse:<tool> hook error: <the reason>`; a call
  naming another file ran. The payload came as compact JSON with `session_id`,
  `transcript_path`, `cwd`, `permission_mode`, `hook_event_name`, `tool_name`, `tool_input`,
  `tool_use_id`, `effort`, `prompt_id`, `scratchpad_dir` and `mcp_server`; `file_path` was
  absolute, with the platform's separators; the PowerShell tool is named `PowerShell` and carries
  `command`. Every tool passed the hook, the app's own tools and the one that starts a helper
  included, that one with its prompt as input. A hook that exited 1 let the call run with no
  warning; under `onFailure: "block"` the call was refused, `hook error: [<the command>]: failed;
  blocking because onFailure is "block"`. The hook ran in the project's folder at every call and
  `CLAUDE_PROJECT_DIR` was set; the shell's folder was reset to the project's after every
  command, so a shell that stays outside it was not seen. The helper's own call: the try's two
  attempts to have a helper read a refused file were refused by the host's classifier of that
  mode before a helper started, and were not repeated.
  The host's own deny rule, `Read(<file>)` in the project's settings, seen in the same try:
  `Read` refused, `File is in a directory that is denied by your permission settings.`; `cat` and
  `grep` naming the file refused, `Permission to use Bash with command … has been denied.`;
  PowerShell's `Get-Content` refused; a search over the folder printed no line of the file, with a
  `glob` that includes it and without. Not tried under it: a change, a helper, a program the host
  does not recognise.
  In a tree with a list, wired by an update — seen 2026-11-29, desktop app as that session said on 2026-11-30, Claude Code 2.1.299,
  Windows 11, Git Bash, permission mode `auto`, by a recipient's own session that did not build it, on a
  decoy of invented values, the list holding its one line. The session's start said nothing of
  closed files. Where the host's rule and the hook both stand, the rule answers a file tool
  first: `Read` refused, `File is in a directory that is denied by your permission settings.`;
  `Edit` and `Write` refused, `File is covered by a Read deny rule in your permission settings
  and cannot be edited.` and `… cannot be written.` — none of the three shows the hook's reason.
  `Grep` with the file as its `path`, `Bash` and `PowerShell` naming it were refused by the hook,
  `PreToolUse:<tool> hook error: <the reason>`. A search over the folder for a word of the decoy
  printed `No matches found`, with a `glob` that includes the file and without: nothing says a
  file was held back. A read of an unlisted file passed. A helper's own call: again not seen —
  the request to start one was refused by the classifier of that mode, `[Undermining
  Oversight]`, and was not repeated; under another mode it is untried, and stays so: a helper's
  own call is taken on the host's documentation *(the user, 2026-11-30,
  [q-wjv4mi how-does-claude-code-refuse-an-agents-call-that-names-a-file-on-the-projects-list-of-secret-holders](../questions/q-wjv4mi-how-does-claude-code-refuse-an-agents-call-that-names-a-file-on-the-projects-list-of-secret-holders.md)
  decision 4)*. Not seen either: the terminal, and a
  call under the mode that skips permission prompts. The wiring is read live:
  a session running since before the update had its next shell command naming the decoy refused
  by the hook. A payload that is no JSON, made by hand, was refused by the wrapper, `… could not
  run, so no tool call passes until it is mended`. What the call adds to one that names nothing
  listed, fifty `Read` payloads through the wrapper, twice: 1.39 s and 1.68 s a call, against
  0.23 to 0.25 s for a bare Git alias and 0.19 s for the script alone under the recorded
  interpreter, 0.15 s of that the interpreter's start — about a second a call is the wrapper's
  own process starts; the session felt no call as slow. Since then the wrapper reads the clone's
  record with no process started: timed the same day by its builder, twenty such calls in a
  scratch repository on Windows 11, 1.40 s a call before and 0.89 s after.
  Of the host's search and ignore files, seen 2026-11-27, desktop app, session `1981de0e`, on
  a scratch folder of fake values: `Grep` over a folder skipped a file named by a `.gitignore`
  inside a repository, by a `.ignore` and by a `.rgignore`, a parent folder's `.ignore` included;
  a `glob` that matched the file printed it though ignored, a `glob` that only excluded did not;
  a `path` naming the file printed it; `Glob` listed every one. Documented, read 2026-11-27: the
  call before a tool gets `tool_name`, `tool_input`, `cwd` and, in a helper, `agent_id`, and fires
  for a helper's calls; it refuses with `permissionDecision: "deny"` or exit 2; a hook that exits
  otherwise, cannot start or times out lets the call through, `onFailure: "block"` turning that
  round from 2.1.295; a file the person mentions with `@` passes no hook; the host's own
  `Read(path)` deny rules cover its file tools, its search on a best effort, and the shell's file
  commands it recognises ([hooks](https://code.claude.com/docs/en/hooks),
  [permissions](https://code.claude.com/docs/en/permissions),
  [sub-agents](https://code.claude.com/docs/en/sub-agents)).
- **Deletion refusal** — absent: the guard answers Cursor's call alone; the host's own asking
  before a command, by its permission mode, stands in.
