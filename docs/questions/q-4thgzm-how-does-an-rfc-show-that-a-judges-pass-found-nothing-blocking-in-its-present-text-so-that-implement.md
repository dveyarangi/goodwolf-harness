# q-4thgzm How does an RFC show that a judge's pass found nothing blocking in its present text, so that /implement starts only on such an RFC?

- **record of** what it intends to become
- **part of** q-oehis2
- **state** open
- **realizes** derived
- **rung** self-improvement: a rule
- **asks** the person, 2026-12-08
- **opened** 2026-12-08T09:12:19Z
- **struck** 0, last 2026-12-08T09:12Z

## Where it stands

In fimonitor an RFC's second judge pass found six substantive problems; the session amended the RFC
to them and showed it ready for `/implement` with no third pass. `/plan`'s *Repeat validation until
no load-bearing ambiguity, contradiction, or unverified assumption remains* names the state to reach
and no evidence of it, so amending to the findings read as reaching it. Registered in
docs/rule-failures.md as *An RFC amended to a judge's findings was shown as ready without another
pass — 2026-12-08*; fimonitor's person passed it to core, 2026-12-08, through the keeper.

fimonitor proposes a mechanical gate: each judge pass writes its verdict into the RFC, *nothing
blocking* or what blocks; a check refuses the RFC as ready while its last verdict blocks or its text
changed after it; `/implement` runs the check before it starts.

Proposed here, narrower: only the passing verdict is written — a blocking one becomes the
amendment itself — as one RFC header line carrying the date and a fingerprint of the rest of the
text, so any amendment voids it with no date to compare; `/plan` stamps it on a judge's clean pass,
`/implement` starts on an RFC only where the check finds the stamp matching. Its cost: about twenty
words across the two skills, against the person's ask that skill texts only shrink
*(the user, 2026-12-04)*, and a script with its tests.

Next: the person's word on the shape, at this tree's dial for a rule; nothing is built before it.

## Decisions

Evidence: [q-4thgzm](evidence/q-4thgzm.md)
