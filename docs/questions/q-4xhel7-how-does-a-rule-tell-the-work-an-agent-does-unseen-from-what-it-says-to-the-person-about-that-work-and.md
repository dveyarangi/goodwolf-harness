# q-4xhel7 How does a rule tell the work an agent does unseen from what it says to the person about that work, and how is a reply tested for keeping them apart?

- **record of** what it intends to become
- **part of** q-awqz6b
- **state** open
- **rung** development: a feature, self-improvement: the method
- **lean** 2026-10-20: speech marked in a skill's What the person hears, work untold; /recall, /harness, /maintain and the entry file (v94, v95) speak from it, graded on the speech bench; Q2 takes, never reports; waits on a case for the reply after /recall's reads and on /maintain's store words
- **asks** the person, 2026-12-04
- **opened** 2026-10-18T14:12:05Z
- **struck** 2, last 2026-10-26T09:41Z

## Where it stands

Replies told the person the work's course — what was read, run or written, what comes next to read
— where the person needed the method's step and what to decide; the rules wrote speech and work in
the same words.

Agreed: speech is marked and work is not, and work is not told by default (the user, 2026-10-18,
decision 1); the method's step is told and its course is not (the user, 2026-10-16, confirmed
2026-10-18, decision 2); a skill's speech stands in one section, `## What the person hears` (the
user, 2026-10-18, decision 3); a reply is tested by a second fresh reader given only the message
and the reply, five runs a case, debug off (the user, 2026-10-18, decision 4); a commit and a
repair's detail are machinery, shown under `debug=on` alone (the user, 2026-10-18, decision 5).
`/recall` takes from the wake's store words and does not report them (the user, 2026-10-20).

Landed: the entry file's *A reply speaks the method* names the method's step and sends the rest to
a skill's `What the person hears`; `/recall`, `/harness`, `/maintain` and `/pathfinder` have the
section; the 🪶 Commits table stands under the debugging mechanism. The
[speech bench](../research/speech-bench/) graded the morning, the install and the maintain report
red before and green after (evidence: *The first slice landed — 2026-10-18*, *The second slice
landed — 2026-10-18*).

Open: the reply after `/recall`'s reads is ungraded, and a live case shows the other side of it — a
recall that stopped after its reads with no result, the greeting's brevity taken over the skill;
a completion check outside the drafting agent is proposed there, its scope undecided
([rule failures](../rule-failures.md), *A recall stopped after reading, without its result —
2026-10-26*). Also open: the reader's split on the method's own description at the install;
`/maintain`'s store words; decision 1's home, the method mechanism's doc once declared; the other
skills' speech, written as each is next touched.

Next: a bench case for the reply after `/recall`'s reads; the completion check's shape waits on the
person.

## Decisions

1. **Speech is marked, work is not** *(the user, 2026-10-18)*: what an agent says to the person
   stands in a marked block of its skill, written in the person's words — what they learn and what
   they decide; everything unmarked is work, and work is not told by default, one rule in the entry
   file saying so. Chosen over marking both kinds, which classifies hundreds of rules and needs the
   default all the same, since the agent narrates its steps with no rule asking (rule failure 48),
   and over a reserved verb alone, which leaves nothing to check. The mark is what makes a speech
   rule checkable against the work's vocabulary: in both failures the speech was already set apart
   — `/recall`'s `<hitl>`, `/harness`'s *After the first install* — and was written in the work's
   words. Home: the method mechanism's doc once declared; meanwhile here.
2. **The method's step is told, its course is not** *(the user, 2026-10-16, in the message that
   opened this question — "the whole first sentence can be replaced with *good morning, recalling
   what we have*"; confirmed 2026-10-18)*: a reply names the step as the person would — *recalling
   where we are*, *checking what was done* — and never what the work read, ran or wrote, nor what
   it will read next; a skill's speech block adds what the person hears at its occasion. The entry
   file's *the step* is read as the agent's own step and is to say *the method's step*. Home: *A
   reply speaks the method*, the straw dog bound to q-awqz6b, once this question's `Where it
   stands` is accepted.
3. **A skill's speech stands in one section, `## What the person hears`** *(the user, 2026-10-18)*,
   to start with; the inline tag at each occasion was the alternative. `/recall`'s `<hitl>` — the
   user's own hand edit of 2026-10-08, read by no script — is not this: the method glossary's HITL is
   a ticket that needs a person's decision, so the block is renamed into the section, not kept.
4. **A reply is tested by a second reader who knows nothing of the rules** *(the user,
   2026-10-18)*: a fresh agent writes the reply under the tree's rules from the person's message and
   what the host gave the session; a second fresh agent, given only the message and the reply, says
   whether it tells the assistant's own workings and quotes the sentences; five runs a case,
   counted. Shown live before it was chosen: the morning case reproduced the failure on its first
   run, and the reader flagged every sentence of it — and the debug tables too, so the bench runs
   with debug off.
5. **A commit and a repair's detail are machinery** *(the user, 2026-10-18, on the second slice's
   bench: "commits is told as the table in the debug mode", "maintain report can tell what was
   fixed in debug mode")*: the 🪶 Commits table stands under `debug=on` alone, beside the counters
   line; a maintain report names what it put right in a few words, and what was wrong in it only
   under `debug=on`. Home: the entry file's reply form, v95, and `/maintain`'s `What the person
   hears`, both straw dogs bound to q-l36vii, whose debugging mechanism will install them.

Evidence: [q-4xhel7](evidence/q-4xhel7.md)
