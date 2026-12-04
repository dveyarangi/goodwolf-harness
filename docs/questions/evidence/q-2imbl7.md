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
