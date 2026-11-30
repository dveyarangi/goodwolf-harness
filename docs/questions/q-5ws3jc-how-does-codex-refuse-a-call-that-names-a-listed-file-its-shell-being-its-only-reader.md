# q-5ws3jc How does Codex refuse a call that names a listed file, its shell being its only reader?

- **record of** what it intends to become
- **part of** q-v6bnoz
- **state** open
- **owner** [01-0120.0030](../tickets/01-0120.0030-codex-refuses-a-call-that-names-a-listed-file.md)
- **rung** development: load-bearing, self-improvement: the method
- **opened** 2026-11-26T22:00:56Z
- **struck** 0, last 2026-11-26T22:00Z

## Where it stands

In Codex a session reads a file only through its shell, so a refusal of a call that names a file
on the project's list of secret holders can stand only on the hook Codex runs before a shell
command and a patch — a hook Codex's own documentation calls a guardrail, not a complete boundary
([the Codex record](../edge/hosts/codex.md)).

Agreed above it, on
[q-v6bnoz](q-v6bnoz-how-is-a-secrets-value-kept-out-of-what-a-session-prints-into-its-context.md)
*(the user, 2026-11-26 and 27)*: the host refuses every call of an agent's that names a listed file,
the masking reader alone let through. Settled there by its keeper: the hosts come one at a time,
Claude Code, then Codex, then Cursor, and a host's record claims the refusal only once it was seen
live there.

[01-0120.0030 codex-refuses-a-call-that-names-a-listed-file](../tickets/01-0120.0030-codex-refuses-a-call-that-names-a-listed-file.md),
Planned, answers it: the same script that answers Claude Code's hook answers Codex's; a shell
command and a patch naming a listed file are each refused and the reader's command let through,
observed live by someone who did not build it; Codex's record at the hosts edge says what was seen
and what the hook does not hold, observed, never assumed from the other host.

Open: what Codex's hook lets past. It waits on
[01-0120.0010 claude-code-refuses-a-call-that-names-a-listed-file](../tickets/done/01-0120.0010-claude-code-refuses-a-call-that-names-a-listed-file.md),
In progress, for the list and the script.

Next: [01-0120.0010](../tickets/done/01-0120.0010-claude-code-refuses-a-call-that-names-a-listed-file.md)
finished, then this ticket's `/plan`; its rung, load-bearing, is above the dial, so the plan's
decisions are the person's, and nothing waits on the person before then.
