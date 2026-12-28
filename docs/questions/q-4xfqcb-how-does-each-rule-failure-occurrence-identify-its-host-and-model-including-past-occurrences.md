# q-4xfqcb When does the check of the register's hosts and models join the verification set, so that it runs unasked?

- **record of** what it intends to become
- **part of** q-tt733j
- **state** open
- **rung** development: load-bearing, self-improvement: the method
- **asks** the person, 2026-12-28
- **opened** 2026-11-10T08:27:34Z
- **struck** 1, last 2026-11-09T07:50Z

## Where it stands

`rule_failures.py --check` checks that every occurrence in the rule-failure register names its
host, model and time in one `**Source**` line, and that its case agrees. Nothing runs it unasked,
so a register out of form is found only by whoever thinks to run it.

**Agreed.** The form: each occurrence, the first and every strike, names the host, the model and
the time it happened under, as its source recorded them, in one line (the user, 2026-11-09; the
entry file's *Self-improvement*). The past occurrences carry it, taken from their sources, a model
the source lacks written `unknown` (evidence: *Evidence — historical occurrences, 2026-10-27*).

**Today.** The check passes: 173 occurrences, 10 unknown models, 17 evidence gaps, no diagnostic.
It is in no verification set — L3 of the local rules lists nine checks without it — and two straw
dogs wait on this question: the entry file's *run by hand until it joins the verification set*,
and mechanism-shape's doc on the check's report.

**Open.** Only when it joins. Adding its line to L3 changes the local rules, whose authority is
the user's.

Next: the person's word on adding `rule_failures.py --check` to L3; once it lands, both straw dogs
are rewritten.

Evidence: [q-4xfqcb](evidence/q-4xfqcb.md)
