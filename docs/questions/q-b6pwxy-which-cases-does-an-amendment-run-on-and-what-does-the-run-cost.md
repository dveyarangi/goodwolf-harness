# q-b6pwxy Which cases does an amendment run on, and what does the run cost?

- **record of** what it intends to become
- **part of** q-7f4anv
- **state** open
- **owner** [01-0019.0050 an-amendment-runs-on-the-skills-it-touches](../tickets/01-0019.0050-an-amendment-runs-on-the-skills-it-touches.md)
- **rung** self-improvement: the method
- **lean** 2026-10-24: minted as its slice of 01-0019, Planned
- **asks** the person, 2026-12-09
- **opened** 2026-10-26T15:07:46Z
- **struck** 1, last 2026-12-09T01:19Z

## Where it stands

Before an amendment to a rule lands, it is run on behaviour cases. The question is which cases,
and what the run costs.

Agreed, the whole shape accepted on [q-7f4anv](q-7f4anv-how-is-an-amendment-to-an-instruction-tested-before-it-lands-against-which-cases-chosen-how-run-with-no.md) *(the user, 2026-10-19 to 2026-10-21)*:
- The cases are the keep cases of the skills the amended rule lands in, read from the targets its
  rules file names; for the entry file, those of its section. They stand beside the rule's own
  fix, near-miss and bias cases.
- Three runs to a case and mode. The no-instruction mode is for the rule's own cases alone.
- The standing text's results are reused while it, the model, the case's input and its criteria
  are unchanged.
- The cost is a formula of the cases, stated before the run and checked after it.
- The author never sees the keep cases.

What a case holds, and reuse, follow [q-j5s7gp](q-j5s7gp-how-is-a-recorded-rule-failure-replayed-as-a-test-against-the-amended-rule.md) decisions 1–17.

Merged here *(the user, 2026-11-25)*: a landed amendment that a later rewrite silently undoes is
caught by replaying its recorded failure against the current rule, which running an amendment's
cases does (evidence: *Carried from q-uo7kbk — 2026-11-25*).

Found on planning [01-0019.0050 an-amendment-runs-on-the-skills-it-touches](../tickets/01-0019.0050-an-amendment-runs-on-the-skills-it-touches.md),
2026-12-09 (evidence: *What 01-0019.0050 found on planning — 2026-12-09*). The tree holds no keep
case, and no case names a skill. The runner takes only a case that holds both instruction
versions, and one case of 218 does. Splitting the versions out into the experiment is
[01-0019.0040 a-noticed-failure-leaves-a-case](../tickets/01-0019.0040-a-noticed-failure-leaves-a-case.md)'s
work, which the slice does not name as a dependency. The skills a rule lands in can be read from
the rules files' targets today.

Open: whether the register's entry then numbered 22, *never a rule's id*, gone at v49, has
regressed, still to be judged. How failure types cut the cases is [q-z2v465](q-z2v465-what-types-of-failure-and-of-behaviour-are-an-instruction-sets-test-cases-cut-by-and-how-are-the-types.md)'s.

Next: the person decides two things before 01-0019.0050 is planned; nothing of it is built until
then.

**What a keep case is.**
- (a) A recorded failure's fix case, once its amendment has landed, becomes a keep case of the
  skills its rule lands in. Each case names those skills, read from its register entry's rules in
  play through their rules files' targets. Cost: one backfill of the 218 cases' skills, mechanical
  where an entry names its rules; no case is written. It is the merge of 2026-11-25 carried
  through: a past fix that stops holding is caught.
- (b) A keep case is written apart for each skill, from what the skill must keep doing. Cost: a
  set of new cases for every skill, by hand. It covers behaviour no failure has touched yet.
- (c) Both: (a) now, (b) where a skill has no recorded failure.

Recommended: (a). It needs no new cases, it is what the merge of 2026-11-25 asks for, and the run
still supplies the cases, so the author does not see them. (b) can join later as near-misses.

**What "the standing text unchanged" covers, for reuse.**
- (a) The whole staged instruction text. Cost: every change anywhere reruns every case.
- (b) The text the case loads, which a case names in its situation. Cost: the case must say what
  it loads; a rule it reaches but does not name goes unnoticed.

Recommended: (a) for now, cheap to build and never wrongly reused. (b) once cases name what they
load.

Evidence: [q-b6pwxy](evidence/q-b6pwxy.md)
