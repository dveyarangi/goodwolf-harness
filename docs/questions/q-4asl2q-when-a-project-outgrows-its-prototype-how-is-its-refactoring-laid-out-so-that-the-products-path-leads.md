# q-4asl2q When a project outgrows its prototype, how is its refactoring laid out so that the product's path leads it stage by stage, instead of opening everywhere at once?

- **record of** what it intends to become
- **part of** q-fjlob4
- **state** open
- **realizes** A45 "Work weighed to its shape"
- **rung** self-improvement: the method
- **asks** the person, 2026-12-08
- **opened** 2026-12-08T22:08:02Z
- **struck** 0, last 2026-12-08T22:08Z

## Where it stands

Two recipients, fimonitor and game-delta, went from a prototype to a restructuring that opened a
storm of problems *(the person, 2026-12-09)*. Read from their git and records (evidence: *Two
recipients' restructurings, 2026-12-09*): the one restructuring laid out as ordered steps
finished; the two laid out as an end state handed to many sessions at once did not, and what
surfaced was mostly defects already there, found by the method's own review run over the whole
end state, with friction between sessions on top. In neither tree did a roadmap order the work;
fimonitor wrote one only after the person objected. Neither used `/review-architecture`.

The person's guess, not decided: a refactoring advances beside the product's path and is led by
it; robustness is paid at the stage that needs it, and at the start a seam marked in the
architecture is enough; its time may be noticed automatically; `/review-architecture` may be
revived for it.

Near it: what `/review-architecture` owns,
[q-a2mmjn](q-a2mmjn-what-does-review-architecture-own.md), whose proposed list already holds
*offer deepening as refactor tickets* and *run again as the project grows*; the weight a stage
carries, [q-p2tgdv](q-p2tgdv-how-does-the-method-lighten-for-small-work-and-weigh-more-for-large.md);
the path ahead, [q-huss2x](q-huss2x-how-is-the-path-ahead-found-and-shown-the-guesses-held-as-questions-each-weighed-against-the-three.md).

Open: what marks a refactoring's time; what lays it out against the product's path, and which
mechanism owns that; what a marked seam holds before its stage comes.

Agreed: Практика shapes it, its zone holding `/review-architecture`, `/ticket` and `/impact`, with
Путь for the roadmap *(the person, 2026-12-09, «Практика, Путь helps»)*.

An outside read of how others stage a restructuring ran, on the person's word (evidence: *An
outside read of how a restructuring is staged, 2026-12-09*): nine accounts, none tested on a case
like these. They meet on one goal at a time kept green, the defects already there recorded and kept
out of the change, parallel work only where it is mechanical and split into independent pieces,
and order by where change is about to land; they part on whether the product or the risk sets that
order. It found the question assuming, among others, that the product knows what it needs next,
that the flood of old defects is the parallel layout's cost rather than a missing rule of scope,
and that a rewrite is out.

Agreed: the product's next need sets the order of a restructuring's stages; risk is its check —
a known fault that cuts across the whole is marked as a seam in the architecture and takes its
stage when a product need first touches it (decision 1). A defect already there that a stage
surfaces is recorded where the project keeps its work and kept out of the stage's change, which
its review judges alone; it takes its stage when a product need first touches it, save one the
stage cannot stay working over, which becomes the stage's prerequisite (decision 2). A restructuring's time is marked when the planning
of a product ticket — its impact or its plan — finds the restructuring that prepares the feature
larger than the feature; it is laid out from that need, as its first stage (decision 3).

Waiting on the person (2026-12-09): how a due restructuring is laid out into stages, and where
parallel work may run. The one restructuring here that finished went as ordered steps; the two
that stalled were an end state handed to many sessions at once, which broke every condition the
outside read gives for parallel change.

- **A goal and its prerequisites, one at a time** — recommended. The product need is the goal; a
  naive attempt shows what breaks, each break a prerequisite; the attempt is reverted and the
  prerequisites are done from the leaves up as tickets, each kept working before the next. Parallel
  work only where the pieces are mechanical and independent, each reviewed on its own, with a cap
  on how many are open. Reverting costs an agent little, the prerequisites become the stage's
  tickets, and no end state is reviewed whole.
- **An end state drawn first, then cut into tickets** — what both stalled restructurings did: the
  whole picture is seen, but reviewed at once, and its pieces lean on each other.

Then: which mechanism owns the layout, and what a marked seam holds before its stage comes.

## Decisions

1. The product's next need sets the order of a restructuring's stages; risk is its check, a known
   cross-cutting fault marked as a seam in the architecture taking its stage when a product need
   first touches it *(the person, 2026-12-09, «Product, risk as a check»)*. Not: the hardest cases
   first, which makes the restructuring a project of its own beside the product.
2. A defect already there that a stage surfaces is recorded where the project keeps its work and
   kept out of the stage's change, whose review judges only what the stage changes; it takes its
   stage when a product need first touches it, save one the stage cannot stay working over, which
   becomes the stage's prerequisite *(the person, 2026-12-09, «Yes, kept out»)*. Not: fixed as found,
   which takes a stage's boundary away.
3. A restructuring's time is marked when the planning of a product ticket — its impact or its
   plan — finds the restructuring that prepares the feature larger than the feature; it is laid out
   from that need, as its first stage *(the person, 2026-12-09, «When planning finds it»)*. Not: a
   measured signal of churn and complexity, weak on a young prototype; nor the person calling it,
   which nothing prompts.

Evidence: [q-4asl2q](evidence/q-4asl2q.md)
