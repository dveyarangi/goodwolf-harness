# q-2rio5w Does /maintain hold a record's citation of code in another repository to that code, as the code moves?

- **record of** what it intends to become
- **part of** q-7ld3wt
- **state** open
- **rung** development: load-bearing, self-improvement: the method
- **opened** 2026-11-27T00:27:00Z
- **struck** 0, last 2026-11-27T00:27Z

## Where it stands

A record may cite code in a sibling repository by file and line, and nothing notices when that code
moves. `/maintain` marks with a fingerprint only the files inside the tree (G1), and the edge check
asks only that a validator's file exists. In DriftSense, 665 citations of its siblings' code, 414
with a line; of 15 read, 8 pointed at a line the code had moved from and 1 claim had been overtaken
([the audit](../research/harness-in-driftsense-audit.md), round 4). A rule by file and commit flagged
every moved line in the sample whose change was committed, and missed two in a working tree not yet
committed (evidence: *As it stood before the form — 2026-11-27*).

Agreed: nothing yet.

Gathered, 2026-12-04: the audit of the harness in DriftSense judges a citation by its outcome — in
a live record it leads to the code it speaks of and its claim holds — and leaves the means here; it
leaves a record of what happened out, by the entry file's M2 *drift is repaired where met*, which
bears on whether a done record is held at all
([q-2iboch](q-2iboch-how-does-the-harness-fare-in-a-project-that-runs-it-judged-by-what-it-promises-first-audited-in.md)
how-does-the-harness-fare-in-a-project-that-runs-it, the decision on citations).

Proposed, as ways seen, none chosen: a citation pins a commit; it names a symbol instead of a line;
or it is re-read when its file changes. DriftSense's own audit method plans the lapse by file and
commit, not built.

Open: which of these; whether a done record, a record of what happened, is held at all; and who
reads another repository's history — `/maintain`, a recipient's own audit, or neither.

Next: an align with the person, above both dials; nothing is built until then.

Evidence: [q-2rio5w](evidence/q-2rio5w.md)
