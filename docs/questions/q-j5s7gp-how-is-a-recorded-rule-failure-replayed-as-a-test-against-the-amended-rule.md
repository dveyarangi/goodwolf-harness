# q-j5s7gp How is a recorded rule failure replayed as a test against the amended rule?

- **record of** what it intends to become
- **part of** q-7f4anv
- **state** open
- **owner** [01-0019.0040](../tickets/01-0019.0040-a-noticed-failure-leaves-a-case.md)
- **realizes** A37 "Failures replayed as tests"
- **rung** self-improvement: the method
- **lean** 2026-10-24: minted as its slice of 01-0019, Planned
- **opened** 2026-10-08T21:43:24Z
- **struck** 9, last 2026-11-10T18:16Z

## Where it stands

The pass extracts one portable folder under `docs/cases` per historical failure occurrence,
including each repeat in `docs/rule-failures.md`, from original chats, including Claude Code
transcripts. Each folder contains all source material needed to inspect and reproduce its case;
register links reach it without machine-local transcript dependencies. Its provenance always
records the host, the source-reported model of the failing turn, timestamp and chat/message
identifiers, with unavailable attribution explicit rather than inferred.

A case has its own replay start, necessary initial state and replay boundaries. Source evidence
is broader than actor input: the recorded failure and subsequent correction remain evidence,
not hints supplied to the reproducing model. Replay context preserves the necessary original
messages and tool results verbatim, in order and with their roles, without an authored summary.
The case holds the expected behaviour, its source-grounded checks, and clearly attributed
constructed controls whose fitness for those checks is independently reviewed.

Instruction versions belong to an experiment; the case is independent of a particular amendment.
Original evidence remains unchanged. In its experiment copy, preparation may substitute the
tested instruction only at explicitly identified fragments, recording every substitution.
An experiment retains its exact input, criteria, responses and evaluations; changed input or
criteria requires a new run, while earlier results remain historical. The accepted comparison
conditions, repeats and calibrated blind judging remain those of the
[parent experiment](q-7f4anv-how-is-an-amendment-to-an-instruction-tested-before-it-lands-against-which-cases-chosen-how-run-with-no.md#where-it-stands).

Missing or insufficient source is an evidence gap. Executor inability is recorded separately:
the recovered case stays in the common corpus and is scored neither passed nor failed.
The sequence is one extracted case, independent validation of source fidelity, context
sufficiency and check discrimination, then extraction of the remaining occurrences. Recoverable
evidence is retained and work continues past explicit gaps.

The user accepted this whole shape on 2026-11-09. Execution-tooling development remains outside
the extraction pass. Compatibility with the existing runner is required; the current recovered
material and combined-input runner do not establish implementation of this agreed boundary.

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
    amendment — the user, whole shape confirmed 2026-11-09.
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
