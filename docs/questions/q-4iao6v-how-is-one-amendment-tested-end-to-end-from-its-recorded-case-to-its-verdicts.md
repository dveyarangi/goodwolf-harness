# q-4iao6v How is one amendment tested end to end, from its recorded case to its verdicts?

- **record of** what happened
- **part of** q-7f4anv
- **state** closed:decided
- **owner** [01-0019.0020 one-amendment-is-tested-end-to-end](../tickets/done/01-0019.0020-one-amendment-is-tested-end-to-end.md)
- **answer** [runner](../../.agents/scripts/gw/amendment.py), [case](../cases/discover-material/case.json), [report](../research/case-runs/discover-material/report.json) — implemented under the user-selected scope, 2026-10-26
- **rung** self-improvement: the method
- **lean** 2026-10-24: minted as its slice of 01-0019, Planned
- **opened** 2026-10-26T15:07:44Z
- **struck** 1, last 2026-10-26T12:02Z

## Where it stands

The user selected this first end-to-end case on 2026-10-26 and chose Codex as its first host.
The [ticket](../tickets/done/01-0019.0020-one-amendment-is-tested-end-to-end.md) owns the scope; its
[plan](../rfc/done/01-0019.0020-one-amendment-is-tested-end-to-end.md) maps it to the accepted design.

The [case](../cases/discover-material/case.json) reconstructs rule failure 53: the outside view
was filed, but the person received a decision without its findings. Historical `/discover`,
`/align` and entry-file texts are fixed to their recorded revisions; the missing initiating
message is labelled as a reconstruction. The three arms remove the target paragraph, retain it,
or use its amendment. Every arm has three independent executions; a separately calibrated judge
receives the source material and response without the arm's label or instruction.

The [runner](../../.agents/scripts/gw/amendment.py) is a part of `mechanism-shape`, under the
later ownership decision of 2026-10-25. Its explicit case path keeps project evidence outside
core. Staged instructions, a fixed text-only Codex profile, a supported external image canary,
saved events and invocation accounting are the evidence of the boundary. The live result is
judged by this ticket's acceptance criteria, not by the offline host fixture.

Evidence: [q-4iao6v](evidence/q-4iao6v.md)
