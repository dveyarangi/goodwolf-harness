# q-gn6qmj How is the corpus audit run against a change, and checked by planted contradictions and a run on the unchanged text?

- **record of** what it intends to become
- **part of** q-7f4anv
- **state** open
- **owner** [01-0019.0030 the-audit-is-checked-against-planted-contradictions](../tickets/01-0019.0030-the-audit-is-checked-against-planted-contradictions.md)
- **rung** self-improvement: the method
- **lean** 2026-12-30: the auditor reads the whole corpus, the plants deciding between one call and pieces; three choices ask the person, the counting rule and the bench answer decided together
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

Asks the person, three choices the RFC leaves open, each in its *For /align* with what it costs, by its
number there:

2. **Where a plant is kept**, against q-j5s7gp how-is-a-recorded-rule-failure-replayed-as-a-test
   decision 12, which puts instruction versions in the experiment and not the case. Recommended:
   one folder per case under `docs/cases/` with one `case.json` — the pinned corpus, the
   substitution, the expected conflicts — decision 12 read as speaking of replay cases.
3. **The bench's known answer on another model.** The bench found its three conflicts on one model
   over five runs, one of them two times in five; the audit runs on Codex, three runs. Recommended:
   strict — each must stand above the background, a miss fails the criterion and comes to the
   person.
4. **What counts above the background.** Three changed runs against three on the unchanged text,
   counted "more in the changed", lets a standing conflict through about one audit in three, and
   nothing measures false findings on changed text. Recommended together: null plants, rewordings
   that keep the meaning, giving a false-finding rate; a conflict known by the sentences it quotes,
   not by their blocks; and a finding counted at two changed runs of three and none in the
   background — a standing conflict through about one time in sixteen. That rule reaches the
   bench's rarest conflict about one time in three, so under choice 3's strict reading the third
   criterion would fail about two runs in three: choices 3 and 4 are decided together.

Next: on the person's word, `/implement` by the RFC's stages; the ticket is Ready and AFK from there.

Before that, one citation in the RFC is settled. That the session writing the auditor's text does not
write the plants rests there on the entry file's rule that a builder does not stand as the case its
work is tried on; since v160, 2026-12-28, that clause stands neither in the entry file nor in the
skill `/judge`. Whether it was meant to go is with the role Хранитель, on
[q-7rmmpw how-is-produced-work-gone-over-again](q-7rmmpw-how-is-produced-work-gone-over-again-over-what-scope-by-what-criteria-by-whom-and-to-what-result.md);
the citation follows that answer.

Evidence: [q-gn6qmj](evidence/q-gn6qmj.md)
