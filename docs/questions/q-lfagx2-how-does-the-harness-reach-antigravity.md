# q-lfagx2 How does the harness reach Antigravity?

- **record of** what it intends to become
- **part of** q-kecvv7
- **state** open
- **rung** development: a product slice, self-improvement: a rule
- **asks** the person, 2026-12-30
- **opened** 2026-12-30T12:30:08Z
- **struck** 0, last 2026-12-30T12:30Z

## Where it stands

Antigravity is chosen as the fourth host ([q-kecvv7 how-does-the-harness-reach-more-hosts-than-claude-code-codex-and-cursor](q-kecvv7-how-does-the-harness-reach-more-hosts-than-claude-code-codex-and-cursor.md#decisions),
decision 1, the user, 2026-12-30). Without hook wiring, a chat in Antigravity receives no wake at
start, no window or entry-file notice before a message, and registers a minted tag by a bare
`--wake`; and Antigravity caps each loaded rule file at 24,000 bytes, cutting off the tail of
`AGENTS.md` once a tree's entry file outgrows that size (seen live in this origin tree on
2026-12-30: `29,843` bytes cut after line 249).

Observed and documented so far against the [hosts edge](../edge/hosts.md):

- `AGENTS.md` is loaded natively at session start, subject to the host's 24,000-byte per-file cap,
  and `.agents/skills` is discovered natively with no loader link (observed live 2026-12-30).
- Workspace lifecycle hooks live at `.agents/hooks.json`, grouped under top-level named hook keys
  rather than a top-level `hooks` object, with flat handler lists on `SessionStart`,
  `PreInvocation` and `Stop` and `{matcher, hooks}` groups on `PreToolUse`; payloads and outputs
  use strict camelCase protojson (`conversationId`, `hookEventName`, `invocationNum`,
  `transcriptPath`, `toolCall`, and `injectSteps[].systemMessage.systemMessage`); `PreInvocation`
  fires before every model call in a turn (`invocationNum == 0` at the turn's opening, `1, 2, …`
  after tool calls); no compaction hook event is documented (Antigravity `agy-customizations`
  reference, read 2026-12-30).

Open:

1. How `.agents/hooks.json` — a shared host file sitting inside `CORE` (`.agents/`) and keyed by a
   top-level hook bundle name (`goodwolf`) rather than `hooks` — is merged and checked by
   `harness.py` without shipping the origin's own `.agents/hooks.json` as a manifest copy or
   reporting the recipient's merged file as `own`.
2. How Antigravity's `24,000`-byte truncation of `AGENTS.md` is met so that the [hosts edge](../edge/hosts.md)
   promise (*the same entry file, the same skills and the same rules in every host reached*) holds
   when `AGENTS.md` exceeds 24,000 bytes, and what `entry_notice.py` remembers as the text in
   context.
3. Which events and scope belong to this first integration slice: `SessionStart`, `PreInvocation`
   gated on `invocationNum == 0`, and `Stop` (reading `transcriptPath` for decision marks), and
   whether closing `local.secrets.txt` (`PreToolUse` / `before_tool.py`) stays a separate slice
   under [01-0120 a-file-that-holds-secrets-is-closed-to-agents](../tickets/01-0120-a-file-that-holds-secrets-is-closed-to-agents.md)
   as for Codex and Grok Build, or lands together here.

Next: the person decides the first three alignment forks — `.agents/hooks.json` merging inside
`.agents/`, handling of the 24,000-byte `AGENTS.md` cap, and whether `local.secrets.txt` call
refusal is in this slice or its own under
[01-0120 a-file-that-holds-secrets-is-closed-to-agents](../tickets/01-0120-a-file-that-holds-secrets-is-closed-to-agents.md).
