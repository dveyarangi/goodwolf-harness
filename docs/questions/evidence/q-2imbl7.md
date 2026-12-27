# Evidence of q-2imbl7

- **record of** what happened

## The probe, 2026-12-04

The Хранилище session, Claude Code in the desktop app on Windows, model Opus 5.5, wired a call
before a tool in its untracked `.claude/settings.local.json`, matcher
`SendMessage|mcp__ccd_session_mgmt__send_message`, to a scratch script that logged the payload,
refused a message holding `HOOK-PROBE`, and gave context without a refusal for one holding
`HOOK-CONTEXT`. Each send went to `local_00000000-0000-0000-0000-000000000000`, a session that
does not exist, so a send the hook let through reached nobody. The wiring was removed after.

- `SendMessage`, `HOOK-PROBE`: refused; the tool's error was the hook's reason; the log held one
  call, `tool_name` `SendMessage`.
- `mcp__ccd_session_mgmt__send_message`, `HOOK-PROBE`: refused, the error prefixed
  `PreToolUse:mcp__ccd_session_mgmt__send_message hook error:`; one call logged.
- `SendMessage`, `HOOK-CONTEXT`: the send ran and failed, session not found; the context came
  after the tool's result, twice, once under each tool's name; the log held both calls,
  `SendMessage` then `mcp__ccd_session_mgmt__send_message`.
- The payload carries `tool_name`, `tool_input` with `to` or `session_id` and `message`,
  `session_id`, `transcript_path`, `cwd`, `permission_mode`.
- The settings were edited mid-session and the first send after it was already caught.

## The keeper's answer, 2026-12-04

Asked by the Хранилище session, the Хранитель session answered by message: it will write the
`before-send` branch in `.agents/scripts/gw/hook.sh` beside `before-tool` once the person agrees,
and asks for the script's path, how it is called and its exit for a refusal. q-nqfpz2 holds the
person's scheme of 2026-12-04, not landed as a rule: the sender always says whether it waits; a
forgotten wait is read as waiting for an action, never for a report; the receiver then writes
nothing, holds what matters for its next message, or writes at once where there is an action; the
person also wanted a hook to hold the wait line. The three values fit it; a refusal costs one more
tool call in the sender's turn, on a context already read, and adds nothing to waking a receiver.

## The host's tail, 2026-12-04

The Хранитель session wired the call in 4b7ca7ae on the person's «Wire it», and unwired it in
7644383a: every send from a session that has handled another's artifact content was refused. Seen
live: `SendMessage` to a `local_` id passed, then the inner `mcp__ccd_session_mgmt__send_message`
was refused, the desktop app having appended its own notice after the sender's text, a line
`<artifact-content-authored-by-others/>` and a paragraph under it, so the wait line was no longer
last. The script now reads the wait line above that line.

## The live check, 2026-12-04

Wired again by the Хранитель session in aa87350e. The Хранилище session, Claude Code in the
desktop app, sent through `SendMessage` to `local_00000000-0000-0000-0000-000000000000`, a session
that does not exist: a message without the wait line was refused, the reason the line's form and
the shelf whole; the same message ending `Waits: nothing` went through to the host, which answered
that the session was not found.

## A send inside the session, 2026-12-28

A follow-up to a subagent was refused, run by the Практика session on that day's script, and a helper of it had the same
for `main` on the script of 2026-12-04; reported by it and by the Хранитель session. The script read the message and never whom it went to. It now lets through a send to `main` and one to a subagent the host
keeps a file of beside the session's transcript, `<session>/subagents/agent-<id>.jsonl`; any other recipient is held as
before, a session addressed by its title among them. Tried through the hooks' wrapper with a payload built by hand on
the files of a session in the desktop app: a subagent's id passed, the title and the `local_` id of a session were refused.
A subagent addressed by a name is still held: none of the 123 on this machine has a name in the host's file of it.
