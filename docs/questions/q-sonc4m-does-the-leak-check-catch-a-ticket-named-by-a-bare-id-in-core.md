# q-sonc4m Does the leak check catch a ticket named by a bare id in core?

- **record of** what it intends to become
- **part of** q-veooj7
- **state** open
- **owner** [01-0010 a-shared-harness-improves-without-losing-project-conventions](../tickets/01-0010-a-shared-harness-improves-without-losing-project-conventions.md)
- **rung** development: a feature, self-improvement: a rule
- **lean** 2026-10-19: a test holds it as an expected failure — the check reads paths, not ticket ids; L10 says it meanwhile
- **opened** 2026-10-03T11:36:20Z
- **struck** 0, last 2026-10-03T10:33Z

## Where it stands

Core names a ticket never, and a question only as a straw dog's binding or a `TODO q-N` — the
local rule L10 *(the user, 2026-10-19)*, read by whoever writes core. The leak check in
`mechanisms.py` holds every path under `docs/` that core names, but reads no bare ticket id, so a
ticket named in prose by its id alone passes it (evidence: *As it stood before the form —
2026-10-23*).

Agreed *(2026-10-19, with L10)*: until the check reads a bare id, L10 says it, and the test
`test_a_ticket_named_by_its_bare_id_is_a_leak` stands as an expected failure under a `TODO` naming
this question.

Today core's text names no ticket by a bare id: the authority lines the evidence names no longer
carry one, and the only ids left are the specimens of the ticket and question formats,
`01-0090.0030`.

Open: whether the check learns to read a bare id, and how it then tells a format's specimen from a
ticket named.

Next: the check's change, inside [01-0010 a-shared-harness-improves-without-losing-project-conventions](../tickets/01-0010-a-shared-harness-improves-without-losing-project-conventions.md), sits at a feature and at a rule, both at their dials —
the agent settles it and shows the person before it lands; nothing waits on the person until then.

Evidence: [q-sonc4m](evidence/q-sonc4m.md)
