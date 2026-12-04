# q-x6g4cx Does the core repository mirror this tree's history, or is each release one commit?

- **record of** what it intends to become
- **part of** q-m3pldh
- **state** open
- **owner** [01-0010.0190 core-is-published-as-a-release](../tickets/01-0010.0190-core-is-published-as-a-release.md)
- **rung** development: load-bearing, self-improvement: a script
- **opened** 2026-10-03T11:36:21Z
- **struck** 0, last 2026-10-03T10:17Z

## Where it stands

When core is published to a repository of its own, that repository's commits either mirror this
tree's history or carry one commit per release. Mirroring makes the published core auditable against
this tree, and carries this repository's own commit vocabulary into trees that never asked for it;
one commit per release is opaque, and is what an instance reads (evidence: *As it stood before the
form — 2026-10-03*).

Agreed: nothing on the history itself. What surrounds it is the scope of
[01-0010.0190 core-is-published-as-a-release](../tickets/01-0010.0190-core-is-published-as-a-release.md): a release's note is
derived from the edge record's lines since the last release, never from the commit log, and is
composed by `/product` in its note format *(the user, 2026-10-13)*; every publish is a release and
`HEAD` the latest. So what changed and why already reaches a recipient without the history; the
choice turns on whether anyone else needs the history mirrored.

Open: the choice, judged against what a recipient needs to answer *what changed and why*; the
ticket's acceptance asks that it land in its durable home with its provenance.

Next: decided at 01-0010.0190's `/plan` — the ticket Planned, behind
[01-0010.0185 an-edge-change-writes-its-line](../tickets/01-0010.0185-an-edge-change-writes-its-line.md), whose own align precedes
it; the rung is load-bearing, so the choice waits on the person there.

Evidence: [q-x6g4cx](evidence/q-x6g4cx.md)
