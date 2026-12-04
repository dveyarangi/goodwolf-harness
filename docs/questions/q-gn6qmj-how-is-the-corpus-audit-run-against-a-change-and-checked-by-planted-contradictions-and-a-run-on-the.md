# q-gn6qmj How is the corpus audit run against a change, and checked by planted contradictions and a run on the unchanged text?

- **record of** what it intends to become
- **part of** q-7f4anv
- **state** open
- **owner** [01-0019.0030 the-audit-is-checked-against-planted-contradictions](../tickets/01-0019.0030-the-audit-is-checked-against-planted-contradictions.md)
- **rung** self-improvement: the method
- **lean** 2026-10-24: minted as its slice of 01-0019, Planned
- **opened** 2026-10-26T15:07:45Z
- **struck** 0, last 2026-10-23T22:57Z

## Where it stands

An amendment to an instruction can contradict another rule of the corpus. The audit layer reads
the amended text against the corpus for the conflicts it brings, and is itself checked so that its
reach and its noise are known
([01-0019.0030 the-audit-is-checked-against-planted-contradictions](../tickets/01-0019.0030-the-audit-is-checked-against-planted-contradictions.md),
Ready 2026-11-20, AFK).

Agreed, within
[q-7f4anv](q-7f4anv-how-is-an-amendment-to-an-instruction-tested-before-it-lands-against-which-cases-chosen-how-run-with-no.md#decisions)'s
shape accepted by the user 2026-10-21: two layers, an audit of the corpus beside behaviour cases
(the user, 2026-10-19); the audit checked by two readings — contradictions planted in a copy of the
text give its sensitivity, a run on the unchanged text its background, and a finding counts only
above the background; the plants kept as cases in `docs/` and run again when the model or the
audit's text changes (the user, 2026-10-21). It runs through the staging and the host adapter the
tracer built,
[01-0019.0020 one-amendment-is-tested-end-to-end](../tickets/done/01-0019.0020-one-amendment-is-tested-end-to-end.md), done 2026-10-26.

Proposed in the ticket: the auditor reads the amended text with the files it shares terms with and
lists the conflicts; run on the doc-rule bench's first compression, it must report the conflicts
that bench found.

Nothing of the audit is built: `amendment.py` runs behaviour cases and judges them, and no plant or
background run exists. The ticket has no RFC.

Next: the ticket's `/plan`, then its build; it is AFK, and nothing waits on the person.
