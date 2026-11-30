# q-e5rt7f Does /devops put a secrets scanner on a project's commits and its pipeline, and run it once over its history?

- **record of** what it intends to become
- **part of** q-3cx2m3
- **state** open
- **rung** development: a feature, self-improvement: a rule
- **opened** 2026-11-30T10:14:43Z
- **struck** 0, last 2026-11-30T10:14Z

## Where it stands

`/devops` sets up a project's toolchain, pipeline and error tracking and has no step against a
secret committed to the repository. A recipient's session asked for one on 2026-11-30
([An eighth message, 2026-11-30 — as sent](../research/recipient-lessons-2026-11-24.md#an-eighth-message-2026-11-30--as-sent), its first item): in one estate
keys and passwords were committed across several repositories over about four years and found only
by a hand audit.

Proposed only, by that message: the skill adds a standard secrets scanner, set to report without
printing a value, to the project's commit checks and its pipeline, and in a project with history
runs it once over that history and records what it finds.

The keeper's reading beneath it, not the person's: the step is read only where `/devops` runs, so
no other session pays for it; a record of what the scan finds names the file and the kind and never
a value; a secret found in history is spent, and replacing it is the person's. What such a scan
finds is also what the question of which files hold secrets asks at an install and an upgrade
([q-v6bnoz](q-v6bnoz-how-is-a-secrets-value-kept-out-of-what-a-session-prints-into-its-context.md), decision 5).

Open: whether the step is taken; whether it names a tool or leaves the choice to the skill's own
look-up; where the record of a history's scan stands; how a step this tree never runs is verified,
which is [q-3cx2m3](q-3cx2m3-what-does-setup-devops-own.md)'s.

Next: waiting on the person — whether `/devops` takes the step.
