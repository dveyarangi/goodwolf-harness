# q-hh7trc How does a pass with no person sweep the tree for what the decisions landed since its last sweep contradict?

- **record of** what it intends to become
- **part of** q-3n54ky
- **state** open
- **owner** [01-0011.0110.0100 a-pass-with-no-person-sweeps-new-decisions](../tickets/01-0011.0110.0100-a-pass-with-no-person-sweeps-new-decisions.md)
- **rung** development: load-bearing, self-improvement: the method
- **lean** 2026-12-09: the run of 2026-12-08 judged, fail narrow, the third strike; the two checks in maintain.py and G3's new text ask the person again
- **asks** the person, 2026-12-09
- **opened** 2026-10-25T20:00:44Z
- **struck** 4, last 2026-12-09T01:23Z

## Where it stands

A decision that lands can leave records elsewhere in the tree saying the opposite, and nobody is
there at night to see it. The question is how a scheduled pass with no person finds and handles
that.

Built: besides what is due, the pass sweeps every file in the decisions' homes that changed since
the tree's sweep mark. It repairs below the dial in its own work or in nobody's, tells another
session what lies in its work, leaves each decision at or above the dial as a question to the
person, and moves the mark once it has finished —
[/maintain, *A pass with no person*](../../.agents/skills/maintain/SKILL.md). A finding told to the
session whose work holds it counts as swept (the user, 2026-11-17). The pass runs nightly; its runs
of 2026-11-25, 2026-11-27 and 2026-11-30 left their marks.

Open: the acceptance of
[01-0011.0110.0100 a-pass-with-no-person-sweeps-new-decisions](../tickets/01-0011.0110.0100-a-pass-with-no-person-sweeps-new-decisions.md),
a night run read by a judge who did not build it. The last run judged, 2026-11-23, failed narrow:
the failure G3 was amended for came back, its second strike, which takes a mechanical amendment
(evidence: *The night run of 2026-11-23, judged*). Proposed, and put to the person 2026-11-23 and
2026-11-25, neither accepted nor refused: two checks in `maintain.py` and G3's new text. The roles'
design does not hold the first check, and whether the pass takes the maintenance role is
[q-m2dquq](q-m2dquq-does-a-pass-with-no-person-take-the-role-that-holds-the-maintenance.md)
(evidence: *The two checks and the new G3: the person's answer, 2026-11-25*). What the run of
2026-11-24 told this unit was mended 2026-12-09 (evidence: *The night run of 2026-11-24: told to
this unit, waiting*). The run of 2026-12-08, judged 2026-12-09, failed narrow again: a finding its
subagent returned dropped while the sweep was marked, the third strike, and another session's
decisions in its own ⚖️ Decisions, against S9 (evidence: *The night run of 2026-12-08, judged —
2026-12-09*).

Decided by the person, 2026-12-09, «да, оба», with the mends the trial brought: both checks and G3's
new text are built. What was put to them, 2026-11-23, 2026-11-25 and 2026-12-09: the two
checks in `maintain.py` and G3's new text. The checks: the sweep is marked only with a findings
file, every finding the pass and its subagents met standing in it with what was done — repaired,
told, asked, or judged no drift and why — and refused where one stands without; a level is marked
only against committed text, refused where a file it reads differs from its commit. G3 then reads
`--mark '*' decisions <outcome> <commit> --findings <file>` and drops "a finding left neither
repaired, told nor asked" from what leaves the sweep unmarked, the script holding it instead. The
options: build both — the second strike takes a mechanical amendment, and neither check depends on
whether the pass takes the role (q-m2dquq does-a-pass-with-no-person-take-the-role); build only the
second, the committed-text check, leaving the abandoned finding to G3's words that failed twice;
build neither. Recommended: both — the run of 2026-12-08 dropped a finding a third time, under
G3's words. The checks hold only a finding the pass writes into the file; one it leaves out they
cannot see.

Tried on fresh agents and judged, 2026-12-09: holds with a mend — the subagents write their own
findings into the file, written once all have returned, and an unfinished sweep stays unmarked
(evidence: *G3's new text tried on fresh agents and judged, 2026-12-09*).

Built 2026-12-09, test-first by a subagent, judged by another — sound with mends, the mends made:
the sweep is marked only with a committed findings file, every finding in it with its outcome,
`told` naming whom, `asked` the question, `no drift` its why, a file the swept commit already held
refused; a level is marked only where its surface, its doc and its skill directories stand as HEAD
holds them (form: [MARKS-FORMAT.md](../../.agents/skills/maintain/MARKS-FORMAT.md)). The check
holds only a finding written into the file; one left out it cannot see.

Asks the person, found by the judge: F4 marks a level once what was repaired is committed — the
pass now learns that order from the refusal; and how subagents write into one findings file —
appending, never rewriting, or a file each — since two writing at once can lose a finding the
check cannot see. Both tried on fresh agents and judged, holding with mends, the mended text tried
again (evidence: *F4's order and how subagents write the findings file, tried and judged,
2026-12-09*). Recommended: F4 marks a level "once your repairs are committed"; G3's subagents
append "by a write that only adds, never one that rewrites the file".

Next: a night run under the new G3, judged; then `/verify` and the ticket's close.

## Decisions

1. **A finding in work another session holds or the project gives to one is told to that session,
   running or not, and counts as swept** — the user, 2026-11-17. Not: the pass repairing in a
   zone and telling after, which writes into another session's work. →
   [/maintain G2](../../.agents/skills/maintain/SKILL.md)
   2026-11-18: "running or not" dropped from G2 — whom a session is written to is the messages
   shelf's, where a role's row reads running asleep and an ended row is taken to the person; the
   person's word, a sleeping zone told, stands.

Evidence: [q-hh7trc](evidence/q-hh7trc.md)
