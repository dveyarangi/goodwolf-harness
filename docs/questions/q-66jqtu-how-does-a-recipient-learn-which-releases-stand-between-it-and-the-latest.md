# q-66jqtu How does a recipient learn which releases stand between it and the latest?

- **record of** what it intends to become
- **part of** q-j2ryiq
- **state** open
- **owner** [01-0010.0195 a-recipient-reads-before-it-takes](../tickets/01-0010.0195-a-recipient-reads-before-it-takes.md)
- **rung** development: a feature, self-improvement: a script
- **opened** 2026-10-03T10:07:57Z
- **struck** 0, last 2026-10-03T09:54Z

## Where it stands

A recipient cannot learn which changes of core stand between its announced ref and the latest, nor
what each asks of it, so it takes a change blind or never hears of it. frost_map is the standing
case: its verification set names the scripts' old path, and its update is held so that it can be
taken with a note *(the user, 2026-09-24)*.

Agreed at the align of
[01-0010.0160 harness-edge-changes-reach-an-update](../tickets/01-0010.0160-harness-edge-changes-reach-an-update.md)
*(the user, 2026-09-21)*: `--check` names the releases between a recipient's ref and the latest; the
agent reads their notes and aligns with its person before updating; the three gates alone decide
`arrived`, with no acknowledgement flag and no refusal on a recipient's own files.

[01-0010.0195 a-recipient-reads-before-it-takes](../tickets/01-0010.0195-a-recipient-reads-before-it-takes.md),
Planned, answers it: `--check` reports the releases, `--update` defaults to the core repository's
head and reports the notes it crossed, the harness skill's flow becomes check, read, align, update,
and a tree whose ref predates the core repository is re-pointed by one `--update --from`;
frost_map and ai-game-1 are its cases. It waits on
[01-0010.0190 core-is-published-as-a-release](../tickets/01-0010.0190-core-is-published-as-a-release.md),
Planned: there are no releases to count yet.

Open: what `--check` says with no network,
[q-ji3ofr](q-ji3ofr-does-check-without-a-network-say-unknown-or-refuse.md).

Next: the parent
[q-j2ryiq](q-j2ryiq-how-does-a-recipient-learn-what-a-harness-change-asks-of-it-before-taking-it.md)
is next in work *(the user, 2026-11-28)*, now that
[01-0120.0010 claude-code-refuses-a-call-that-names-a-listed-file](../tickets/done/01-0120.0010-claude-code-refuses-a-call-that-names-a-listed-file.md)
is closed, its first slice's align first; this ticket's `/plan` follows
[01-0010.0190 core-is-published-as-a-release](../tickets/01-0010.0190-core-is-published-as-a-release.md), and nothing waits on the
person here before then.
