# q-4asl2q When a project outgrows its prototype, how is its refactoring laid out so that the product's path leads it stage by stage, instead of opening everywhere at once?

- **record of** what it intends to become
- **part of** q-fjlob4
- **state** open
- **realizes** A45 "Work weighed to its shape"
- **rung** self-improvement: the method
- **opened** 2026-12-08T22:08:02Z
- **struck** 1, last 2026-12-09T16:03Z

## Where it stands

Two recipients, fimonitor and game-delta, went from a prototype to a restructuring that opened a
storm of problems *(the person, 2026-12-09)*. The one restructuring laid out as ordered steps
finished; the two laid out as an end state handed to many sessions at once did not, and what
surfaced was mostly defects already there, found by the method's own review over the whole end
state; in neither tree did a roadmap order the work (evidence: *Two recipients' restructurings*).
An outside read of nine accounts meets the same points, none tested on such a case (evidence: *An
outside read of how a restructuring is staged*).

Agreed: the product's next need orders the stages, risk its check, a known cross-cutting fault
marked as a seam and staged when a product need first touches it (decision 1); a defect already
there is recorded and kept out of the stage, save one the stage cannot stay working over
(decision 2); the time is marked when a product ticket's impact or plan finds the restructuring
larger than the feature (decision 3); the layout is a goal and its prerequisites, one at a time,
parallel only where mechanical and independent, with a cap (decision 4). Its working-through is
Путь's *(the person, 2026-12-09)*.

Worked through by Путь, not decided (evidence: *The layout worked through, 2026-12-09*):

- **Who owns the layout** — no mechanism of its own; the parts fall where the delivery ring
  already stands. The time is marked by `/impact` and `/plan` (decision 3). The layout is the
  ticket mechanism's: the product ticket is the parent, the prerequisites its children in
  dependency order, leaves first, one in work at a time. The order among other work is the
  path's: a restructuring takes no row of the roadmap, its tickets stand under the milestone of
  the need that called it, and where no milestone holds that need the person is asked for it
  before anything is laid out — fimonitor's restructuring was laid out with no roadmap at all.
  `/review-architecture` owns none of it; its proposed *offer deepening as refactor tickets*
  ([q-a2mmjn what-does-review-architecture-own](q-a2mmjn-what-does-review-architecture-own.md))
  would order work by no product need, against decision 1, and reads *mark it as a seam* instead.
  Two rules meet it: `/ticket` asks every slice to be vertical, and a prerequisite is often a
  change of structure alone, verified by the behaviour it keeps; `/plan` changes no code, so the
  naive attempt is the impact's trace, and a break that `/implement` meets past it becomes a new
  prerequisite, the stage reverted to working. Not: the layout the path's, which builds nothing
  and decomposes no work; nor a mechanism of its own, one more part for what three already do.
- **What a marked seam holds before its stage** — an open question naming the fault and the
  boundary meant; the architecture's sentence of that boundary wrapped as a straw dog bound to it;
  a `TODO` naming the question at each place the code crosses it; and in the question's body the
  defects met there, per decision 2. No ticket, no design, no tests until a product need touches
  it, and the touch is readable: a straw dog or a `TODO` of a seam's question in what a product
  ticket changes makes the seam's stage that ticket's prerequisite, which `/impact` names. Not: a
  Planned ticket, which fimonitor's collector seam stood as for three weeks, ordered by nothing;
  nor the architecture's sentence alone, which reads as true while the code contradicts it, and
  which every review finds again.
- **The principles the project is brought to** — not the project's architectural decisions but
  the practice's meta-principles of clean architecture *(the person, 2026-12-09)*: where they are
  held and how they reach every occasion that shapes the code is
  [q-6vy3ya where-does-the-practice-hold-its-meta-principles-of-clean-architecture](q-6vy3ya-where-does-the-practice-hold-its-meta-principles-of-clean-architecture-deep-modules-boundaries.md),
  Практика's. What a restructuring adds: its stages apply them to what each touches, and fimonitor's
  restructuring settled its own shape inside the tickets, by many sessions at once — the place for
  devices three times, the vocabulary renamed mid-flight — where game-delta's finished one stated its
  principle first, one file one owner (97edc01).
- **The scale, read at a restructuring's start** — the person's guess, 2026-12-09: `/impact` or a
  new audit, perhaps `/review-architecture` under a shorter name, run first to see how large the work
  is. Worked through: `/impact` traces one change's consequences and finds the restructuring larger
  than the feature (decision 3), but reads no whole; the whole is read against the practice's
  principles, once they have one home (decision 5) — every place the code departs from them, each
  marked as a seam, their count and spread the scale. That is `/review-architecture`'s ground
  widened: today it finds deepening opportunities alone, and its kept use is the harness's arrival
  in a project that already exists, the same reading
  ([q-a2mmjn what-does-review-architecture-own](q-a2mmjn-what-does-review-architecture-own.md)).
  Not decided: the reading, its name, and whether it runs at every restructuring's start or only
  where `/impact` finds the need larger than the feature.

Next: the practice's principles brought to one home that every reader reaches, first (decision 5),
[q-6vy3ya where-does-the-practice-hold-its-meta-principles-of-clean-architecture](q-6vy3ya-where-does-the-practice-hold-its-meta-principles-of-clean-architecture-deep-modules-boundaries.md), Практика's;
then the two above are put to the person again, the path's part to land in the pathfinder skill by
Путь, the ticket's, impact's and plan's to go to Практика.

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
4. A due restructuring is laid out as a goal and its prerequisites, one at a time; parallel work
   only where the pieces are mechanical and independent, each reviewed on its own, with a cap on
   how many are open. Its working-through is a scenario for Путь *(the person, 2026-12-09, «да,
   только это сценарий для проработки Пути»)*. Not: an end state drawn first and cut into
   tickets, what both stalled restructurings did.
5. The practice's principles are brought to one home that every reader reaches before a
   restructuring's layout is settled *(the person, 2026-12-09, «сначала надо упорядочить наши
   принципы практики - сделать их одним домом, и чтобы все читатели могли дотянуться»)*. Not: the
   layout decided first, its stages applying principles held in pieces.

Evidence: [q-4asl2q](evidence/q-4asl2q.md)
