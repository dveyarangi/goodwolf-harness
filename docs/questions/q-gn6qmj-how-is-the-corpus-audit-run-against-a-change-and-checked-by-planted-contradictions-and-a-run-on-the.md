# q-gn6qmj How is the corpus audit run against a change, and checked by planted contradictions and a run on the unchanged text?

- **record of** what it intends to become
- **part of** q-7f4anv
- **state** open
- **owner** [01-0019.0030 the-audit-is-checked-against-planted-contradictions](../tickets/01-0019.0030-the-audit-is-checked-against-planted-contradictions.md)
- **rung** self-improvement: the method
- **lean** 2026-12-30: whole corpus, one folder a case, a finding is two changed runs of three and no unchanged; one choice asks the person, how many examples try the auditor and from where
- **asks** the person, 2026-12-09
- **opened** 2026-10-26T15:07:45Z
- **struck** 1, last 2026-12-09T01:46Z

## Where it stands

An amendment to an instruction can contradict another rule of the corpus. The audit layer reads
the amended text against the corpus for the conflicts it brings, and is itself checked so that its
reach and its noise are known
([01-0019.0030 the-audit-is-checked-against-planted-contradictions](../tickets/01-0019.0030-the-audit-is-checked-against-planted-contradictions.md),
Blocked since 2026-12-09 on the choices below, HITL).

Agreed, within
[q-7f4anv](q-7f4anv-how-is-an-amendment-to-an-instruction-tested-before-it-lands-against-which-cases-chosen-how-run-with-no.md#decisions)'s
shape accepted by the user 2026-10-21: two layers, an audit of the corpus beside behaviour cases
(the user, 2026-10-19); the audit checked by two readings — contradictions planted in a copy of the
text give its sensitivity, a run on the unchanged text its background, and a finding counts only
above the background; the plants kept as cases in `docs/` and run again when the model or the
audit's text changes (the user, 2026-10-21). It runs through the staging and the host adapter the
tracer built,
[01-0019.0020 one-amendment-is-tested-end-to-end](../tickets/done/01-0019.0020-one-amendment-is-tested-end-to-end.md), done 2026-10-26.

**The auditor reads the whole instruction corpus**, the entry file and every skill *(the person,
2026-12-30: «Да, все целиком»)*, 217 kB in 49 files that day. Run on the doc-rule bench's first
compression, it must report the conflicts that bench found.

Whether it reads them in one call or in pieces the person left to what serves an agent better *(«но по
кусочкам, если их много, не? или не знаю как лучше для агентов»)*. Taken by the agent, 2026-12-30: the
plants decide. They run in one call first; where that misses any, all of them run again in pieces, and
the way that finds more is kept. In pieces, every piece carries the entry file and the files the change
touches, whole, beside its share of the rest, so the changed text still meets every other rule. What
the pieces cannot show is a conflict between two skills standing in different ones. Evidence:
*In one call or in pieces — 2026-12-30*.

Planned 2026-12-09: [the RFC](../rfc/01-0019.0030-the-audit-is-checked-against-planted-contradictions.md),
judged by a fresh reader — sound with amendments — and amended on its findings (evidence: *Impact
of planning 01-0019.0030 — 2026-12-09*). Nothing is built.

The *auditor* is a kind of judge with rules of its own, and keeps its name *(the person, 2026-12-30:
«аудитор это тип судьи со своими правилами, верно? можно продолжать звать его аудитором»)*. It is a
fresh model call, told neither what changed nor which version it reads, that lists the places where two
rules of the text it is given contradict each other; it clears nothing and refuses nothing. It was
run by hand on 2026-10-19, on
[the doc-rule bench's first compression](../research/doc-rule-bench/results/run-1.md); what is planned
is the script that runs it. No glossary holds the word: its entry lands with the auditor's text.

*When* it runs is not this question's *(the person, 2026-12-30: what the auditor reads is one question,
when it works another)*. That the test, this audit in it, stands between proposing an amendment and
landing it is agreed; whether every amendment takes it or only some is
[q-vc6c73 how-does-the-test-become-a-step-of-every-amendment](q-vc6c73-how-does-the-test-become-a-step-of-every-amendment-the-harness-makes.md)'s.

**A case is one folder** under `docs/cases/`, one `case.json` holding the pinned corpus, the
substitution and the expected conflicts *(the person, 2026-12-30: «Да, одной папкой»)*;
q-j5s7gp how-is-a-recorded-rule-failure-replayed-as-a-test decision 12, which keeps instruction versions
out of a case, is of replayed failures.

**A finding is a conflict reported in at least two of three runs on the changed text and in none on the
unchanged** *(the person, 2026-12-30: «cтрого и экзамен»)*, read by the agent as the strict rule with
the plants showing what it misses. An old conflict noticed half the time passes for new about one time
in sixteen; a new one noticed two times in five is caught about one time in three. Not: reported more
often on the changed text than on the unchanged, which lets the old one through one time in three.
Where the plants show it missing too much, the rule comes back to the person.

Taken by the agent, 2026-12-30, the auditor's noise being agreed to be known:

- **Two null cases** stand beside the eight plants, one in the entry file and one in a skill: a block
  reworded, its meaning kept. What the auditor reports as new there is a false finding, given as a rate.
- **A conflict is counted within an arm by its two blocks, and meets the background by its blocks or by
  the sentences it quotes**, so a reworded block does not make an old conflict new.

Asks the person one choice, which takes the place of item 3 of the RFC's *For /align*. The person asked on
2026-12-30 «а почему ты думаешь, что двух достаточно? и как-то маловато примеров»: they are not enough.
Two contradictions found show an auditor that is not broken, never one to be relied on, and eight
invented plants leave its reach nearly unknown.

- **How many examples, and from where.** Recommended: some twenty, those this tree really had first —
  eleven are on record (evidence: *Contradictions this tree really had — 2026-12-30*), October's three
  among them — and invented ones for the kinds they leave out. No pass mark is set before the first run:
  each example is shown found or missed, and the person says from the list whether the auditor is
  relied on. About 70 calls where 40 were planned. The other: the eight invented and October's three as
  planned.

Next: on the person's word, `/implement` by the RFC's stages; the ticket is Ready and AFK from there.

That the plants are not written by who writes the auditor's text is the RFC's own choice since
2026-12-30, with its reason there; it leans on no clause of the entry file.

Evidence: [q-gn6qmj](evidence/q-gn6qmj.md)
