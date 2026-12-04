# q-7kimiz Does a project under Node need Python for core, or do its scripts run on Node too?

- **record of** what it intends to become
- **part of** q-yyr5br
- **state** open
- **rung** development: a product slice, self-improvement: a rule
- **lean** the user, 2026-10-26: copies of the scripts in JavaScript beside the Python weighed — a port once and a double for every change after; one runtime, or Python fetched by the install, weighed against it; left open, waiting on which runtime the recipients have
- **opened** 2026-10-25T22:29:50Z
- **struck** 0, last 2026-10-25T22:29Z

## Where it stands

Core's scripts run on Python 3 and its standard library alone, as `/harness` tells an installer, so
a project under Node must install Python to take the harness. The person asked what keeping copies
of the scripts in JavaScript beside the Python would cost, as an answer to objection 20 of [the
meeting's objections](../research/meeting-run4-objections.md), *Python and uv in a TypeScript
repository*.

Agreed: nothing. Meanwhile core needs Python 3.

Weighed by the person, 2026-10-26, the lean: copies in JavaScript — a port once and a double for
every change after — against one runtime, or Python fetched by the install; left open, waiting on
which runtime the recipients have. The scripts then stood at twelve files and 10,242 lines, their
tests calling them in-process and so testing no copy (evidence: *As it stood before the form —
2026-10-25*); `.agents/scripts/gw/` now holds eighteen and some 13,300 lines.

Open: which way, and on what recipient evidence; no recipient is recorded as refusing Python.

Next: it waits on which runtime the recipients have — a Node recipient that will not have Python
— as the person's lean says; objection 20 in the walk of
[q-yyr5br](q-yyr5br-what-turned-the-evaluating-agent-against-installing-and-what-answers-each-objection.md)
waits on this answer, not this on it. The choice is the person's, at a product slice.

Evidence: [q-7kimiz](evidence/q-7kimiz.md)
