# q-j5s7gp How is a recorded rule failure replayed as a test against the amended rule?

- **record of** what it intends to become
- **part of** q-7f4anv
- **state** open
- **owner** [01-0019.0040 a-noticed-failure-leaves-a-case](../tickets/01-0019.0040-a-noticed-failure-leaves-a-case.md)
- **realizes** A37 "Failures replayed as tests"
- **rung** self-improvement: the method
- **lean** 2026-10-24: minted as its slice of 01-0019, Planned
- **asks** the person, 2026-12-22
- **opened** 2026-10-08T21:43:24Z
- **struck** 9, last 2026-11-10T18:16Z

## Where it stands

**The problem.** An amendment answering a recorded rule failure is only worth landing if the failure
can be replayed against it: each occurrence must become a case an experiment can run, faithful to its
source and bound to no one amendment.

**Agreed** — decisions 1–7, the user, 2026-10-27 and 2026-10-28; the whole shape, decisions 8–17, the
user, 2026-11-09:
- One portable folder under `docs/cases` per occurrence, each repeat included, holding all the source
  material it needs and nothing machine-local; the register links it.
- Attribution comes from the source chat: the host always; the failing turn's model, time and chat and
  message ids; what is unknown said so, never inferred.
- A case has its own replay start, initial state and boundaries. The recorded failure and its
  correction are evidence, never input to the reproducing model; the input keeps the needed original
  messages and tool results verbatim, in order, with their roles, and no authored summary.
- The case holds the expected behaviour and its source-grounded checks; a constructed control is
  attributed and independently reviewed, never the one right reply.
- Instruction versions belong to the experiment. The original evidence is never changed; only the
  experiment copy substitutes the tested instruction, at named fragments, each logged. An experiment
  keeps its exact input, criteria, responses and evaluations, and changed input or criteria is a new
  run. Comparison conditions, repeats and blind judging are
  [q-7f4anv](q-7f4anv-how-is-an-amendment-to-an-instruction-tested-before-it-lands-against-which-cases-chosen-how-run-with-no.md#where-it-stands)'s.
- A gap in the source and an executor that cannot run a case are kept apart: such a case stays in the
  corpus, neither passed nor failed. Extraction builds no execution tooling, and its cases must work
  with the existing runner.

**Built.** [01-0019.0090 historical-failures-carry-source-grounded-cases](../tickets/done/01-0019.0090-historical-failures-carry-source-grounded-cases.md)
extracted the historical occurrences into 212 folders with explicit gaps, and they were given replay
inputs to this shape (evidence: *Replay-input preparation, 2026-11-09*). The current executor does not
consume that shape, so no case has a behaviour verdict, and full reconstruction of the request context
is unfinished (evidence: *Completeness audit resumed, 2026-11-09*).

**Open.** Running these cases: no ticket found builds an executor for the shape. Capturing a case
where a failure is noticed is
[01-0019.0040 a-noticed-failure-leaves-a-case](../tickets/01-0019.0040-a-noticed-failure-leaves-a-case.md).

**Next.** 01-0019.0040, Ready, is the next work on it; whether to ticket an executor for this case
shape waits on the person.

## Decisions

1. Full replay cases, rather than source extracts awaiting conversion — the user, 2026-10-27.
2. Attribution comes from the source chat, including Claude Code transcripts — the user, 2026-10-27.
3. One case per occurrence, including each repeat — the user, 2026-10-27.
4. Mark a gap and continue when an occurrence cannot be recovered from sufficient source material
   — the user, 2026-10-27.
5. This pass only extracts cases; their validity is checked afterwards. Execution-tooling
   development is outside this pass — the user, 2026-10-27.
6. Extract one case, check that it is valid, then continue extracting the remaining cases
   — the user, 2026-10-27.
7. Extracted cases and the existing instruction-experiment runner work together — the user, 2026-10-28.
8. Each occurrence has a separate portable folder in `docs/cases`, containing all necessary source
   materials without machine-local dependencies — the user, whole shape confirmed 2026-11-09.
9. Host is always recorded; model attribution follows the failing turn's source chat, with time
   and chat/message identifiers and explicit unknowns rather than inference — the user, whole
   shape confirmed 2026-11-09.
10. Each case has its own start, necessary initial state and replay boundaries. The recorded
    failure and later correction are evidence, excluded from reproducing-model input — the user,
    whole shape confirmed 2026-11-09.
11. Replay input preserves necessary original messages and tool results verbatim, in order and
    with their roles, without an authored summary — the user, whole shape confirmed 2026-11-09.
12. Instruction versions belong to the experiment; the case does not depend on a particular
    amendment — the user, whole shape confirmed 2026-11-09. It is of replayed failures: a case that
    plants a contradiction for the corpus audit holds its altered text — the person, 2026-12-30,
    [q-gn6qmj how-is-the-corpus-audit-run-against-a-change](q-gn6qmj-how-is-the-corpus-audit-run-against-a-change-and-checked-by-planted-contradictions-and-a-run-on-the.md).
13. Original evidence stays unchanged. Explicit, logged substitutions of tested-instruction
    fragments are allowed only in the experiment copy — the user, whole shape confirmed
    2026-11-09.
14. The case holds expected behaviour and its source-grounded checks. Clearly attributed
    constructed control examples are allowed, independently checked against the source and
    criteria rather than treated as uniquely correct whole responses — the user, 2026-11-09.
15. Source insufficiency and executor limitations are separate. A recovered but unsupported case
    stays in the common corpus, scored neither passed nor failed — the user, whole shape
    confirmed 2026-11-09.
16. Each experiment retains its exact input, criteria, responses and evaluations. Changes to the
    input or criteria require a new run; earlier results remain historical — the user, whole
    shape confirmed 2026-11-09.
17. The whole case/experiment shape is accepted, retaining the parent's comparison conditions,
    repeats and calibrated blind judging; this does not establish execution support or extend
    the extraction pass to new execution tooling — the user, 2026-11-09.

Evidence: [q-j5s7gp](evidence/q-j5s7gp.md)
