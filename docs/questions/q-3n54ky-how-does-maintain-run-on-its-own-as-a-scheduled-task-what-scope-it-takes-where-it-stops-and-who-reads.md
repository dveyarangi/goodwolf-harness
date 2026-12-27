# q-3n54ky How does /maintain run on its own as a scheduled task — what scope it takes, where it stops, and who reads what it leaves?

- **record of** what it intends to become
- **part of** q-7ld3wt
- **state** open
- **rung** development: load-bearing, self-improvement: the method
- **lean** 2026-12-09: both slices built; the sweep (0100) runs nightly, its judged runs of 2026-11-21, 11-23 and 12-08 failed narrow; closes with 0100, after the person's word on the two wordings q-hh7trc asks
- **opened** 2026-10-25T19:00:27Z
- **struck** 0, last 2026-10-25T18:21Z

## Where it stands

Drift is repaired where a session meets it, and `/maintain` also runs on the host's schedule with no
person present. The question is what such a pass takes as its scope, where it stops for the person,
and who reads what it leaves.

Agreed by the user, 2026-10-25, and landed: a pass sweeps the whole tree, across mechanisms, for what
contradicts the decisions landed since its last sweep, besides the levels its marks call due
(decision 1); *since* is read from one tree-wide mark, moved only by the pass that closes the sweep
(decision 2); the instruction is `/maintain`'s section *A pass with no person*, and the host's task
is one line calling it (decision 4). What a pass leaves at or above the dial is an open question
marked *asks the person*, which every wake shows until it closes:
[q-re6h4k](q-re6h4k-how-does-what-a-pass-leaves-for-the-person-wait-in-the-wake-until-it-is-settled.md)
decision 2, the user, 2026-10-25, which replaced the mark's field of decision 3; built by
[01-0011.0110.0090 what-a-pass-leaves-waits-until-settled](../tickets/done/01-0011.0110.0090-what-a-pass-leaves-waits-until-settled.md).
The server starts no `/maintain` for now — the user, 2026-10-26,
[q-7ebz2f](q-7ebz2f-how-do-sessions-on-separate-branches-share-one-question-store-and-one-registry-of-sessions.md)
decision 14.

The sweep, [01-0011.0110.0100 a-pass-with-no-person-sweeps-new-decisions](../tickets/01-0011.0110.0100-a-pass-with-no-person-sweeps-new-decisions.md),
is built and runs each night, In progress and not yet verified: the judged runs of 2026-11-21,
2026-11-23 and 2026-12-08 each failed narrowly on what they left untold.

Open, each in a question of its own: whether the sweep holds, judged on a night run —
[q-hh7trc](q-hh7trc-how-does-a-pass-with-no-person-sweep-the-tree-for-what-the-decisions-landed-since-its-last-sweep.md);
whether a pass takes the role that holds the maintenance —
[q-m2dquq](q-m2dquq-does-a-pass-with-no-person-take-the-role-that-holds-the-maintenance.md);
what a pass reads and tells the next —
[q-tug2bm](q-tug2bm-what-does-a-pass-with-no-person-read-of-a-tree-and-what-does-it-tell-the-next-pass-of-what-was-read-and.md);
who says that a pass with no person is one, to a script that holds its caller to what started it —
[q-mn6pam](q-mn6pam-who-says-that-a-pass-with-no-person-is-one-where-a-script-holds-its-caller-to-what-started-it.md).
Open here alone: whether the server ever starts `/maintain` (evidence: *As it stood before the form*).

Next: the person's word on the two wordings of `/maintain` q-hh7trc how-does-a-pass-with-no-person-sweep
asks, the two checks being built since 2026-12-09; a night run judged under them, then `/verify` and the close of
[01-0011.0110.0100 a-pass-with-no-person-sweeps-new-decisions](../tickets/01-0011.0110.0100-a-pass-with-no-person-sweeps-new-decisions.md).
Nothing here waits on the person; what does for the sweep stands in q-hh7trc
how-does-a-pass-with-no-person-sweep, and of who says a pass is one in q-mn6pam
who-says-that-a-pass-with-no-person-is-one.

## Decisions

1. **A scheduled pass sweeps the tree for what the decisions landed since the last one contradict,
   across mechanisms** *(the user, 2026-10-25)*, besides the levels its marks call due. Evidence,
   2026-10-25: the day's pass ran eight hours after q-huss2x's decision 7 withdrew the written
   queue as the order of work and found none of the four rules still reading it — they stood in
   the question, ticket, product and session mechanisms, none of whose files had moved; dueness
   follows a mechanism's own files and crosses into no other. Not: dueness alone; nor the sweep
   left to the session that met the drift — M2 finds what a session meets, the pass what nobody
   does.
   → [maintain.md](../../.agents/mechanisms/maintain/maintain.md), *How it works*
2. **"Since the last pass" is read from a mark**, one tree-wide row in the maintenance mechanism's
   marks — the commit the decisions were last swept to — moved only by the pass that closes the
   sweep *(the user, 2026-10-25)*. Not: the last pass's own commit found by its subject — a
   commit's subject is the project's convention, and a pass that fails leaves none.
   → [MARKS-FORMAT.md](../../.agents/skills/maintain/MARKS-FORMAT.md)
3. **What a pass leaves for the person is a fixed field of its mark, delivered by the wake**
   *(the user, 2026-10-25)*: closing a level, the pass writes in its mark what it repaired and,
   in a field of its own, each decision it waits on; the maintenance script reads the field, not
   prose, and the wake shows a section of what waits from maintenance only while the field holds
   anything; a rule the maintenance mechanism installs in `/recall` puts each line of that
   section to the person as a decision. A line goes when the one who settles it writes the mark
   again with the field empty — not when it is read. Not: an open question per item — the path
   shows a question touched lately for a week, and one nobody takes sinks; nor a report file of
   its own — a second record beside the marks; nor the model deciding from a report whether
   anything was left — what a script can tell, a script tells; nor a rule installed only while
   items wait — the installer reads settings, not records, and the wake already arrives every time. Its form —
   a field of the mark — superseded by q-re6h4k's decision 2: an open question
   marked as waiting, which the wake shows until it closes.
4. **The pass's instruction is `/maintain`'s, a section of its own for a pass with no person**
   *(the user, 2026-10-25)*; the host's scheduled task is one line that calls it. Not: the
   instruction in the host's task — outside the tree, checked by nothing, shipped to no recipient
   the front page promises a schedule to.
   → [/maintain](../../.agents/skills/maintain/SKILL.md), *A pass with no person*

Evidence: [q-3n54ky](evidence/q-3n54ky.md)
