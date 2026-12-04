# q-ji3ofr Does --check without a network say unknown, or refuse?

- **record of** what it intends to become
- **part of** q-66jqtu
- **state** open
- **owner** [01-0010.0195 a-recipient-reads-before-it-takes](../tickets/01-0010.0195-a-recipient-reads-before-it-takes.md)
- **rung** development: a feature, self-improvement: a script
- **opened** 2026-10-03T11:36:20Z
- **struck** 0, last 2026-10-03T10:17Z

## Where it stands

[01-0010.0195 a-recipient-reads-before-it-takes](../tickets/01-0010.0195-a-recipient-reads-before-it-takes.md) makes `harness.py --check`
name the releases standing between a recipient's announced ref and the latest. This question asks
what it says in a tree with no network: that the count is unknown, or a refusal.

Standing today: `--check` clones the core repository whole and resolves the ref, so it already
fails without a network. Agreed at the align of 01-0010.0160, 2026-09-21: the three gates alone
decide `arrived`, with no flag and no refusal on what a recipient holds in its own files.

Open: whether the pending-release count, which tells rather than guards, fails more softly than
the integrity check beside it (evidence: *As it stood before the form*).

Next: 01-0010.0195's `/plan`, once
[01-0010.0190 core-is-published-as-a-release](../tickets/01-0010.0190-core-is-published-as-a-release.md) publishes releases to
count — neither started; nothing waits on the person.

Evidence: [q-ji3ofr](evidence/q-ji3ofr.md)
