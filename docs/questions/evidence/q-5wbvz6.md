# Evidence of q-5wbvz6

- **record of** what happened

## As it stood before the form — 2026-11-10

Opened 2026-10-12 from the align on what is now q-455on5. The user: *the customer is not only
me — I'd like to add a product method for all users; first we need to focus on the mechanism
itself working properly both ways* — and: *not core, method*. Every project steered under the
method keeps a product document, which leads its work (q-455on5) and stays true to it as work
appears (q-y4mm3y). This tree's own product document is the first case.

## Open within it — 2026-10-12

- **41 of 155 open questions reached no row** on 2026-10-12. Under decision 2 a question outside
  the purpose root is not expected to: of those, the product needs with no row — the work's shape
  (q-34c7dz beside the row bound to q-p2tgdv), what each host shows unasked, a session's
  lifecycle, this mechanism itself — are the ones to re-read once the purpose root is drawn here.

## Discover pass, 2026-10-13

Asked by the user mid-align, of the whole situation: a product document per project, three seeded
roots each owned by a module, the hand-off from a product decision to implementation questions,
and the back-reference from those to the answer rows. A separate process, told not to read this
repository; transmitted: the question-tree organisation, the three-root split, the hand-off as
proposed, the owners' worry about coupling. Its material as it came back:

### Families

**1. Requirements engineering — goal models and traceability** (KAOS, i*, Gotel & Finkelstein, SysML, DO-178C)
- Mapping: pains/causes = problem analysis (obstacles in KAOS); goals = goals/soft-goals; answer rows = operationalisations/requirements; building questions = design elements. The purpose document is a goal model + requirements baseline. (high)
- Back-reference = a **trace link**, specifically a *satisfy/realize* link (SysML «satisfy», «refine»). Inheritance by sub-questions = **trace propagation**. Derived state = **coverage analysis** over a traceability matrix. A building question with no row = an **orphan**; a row with nothing building it = an **unrealised requirement**. (high)
- The explicit "none" is DO-178C's **derived requirement** — one with no parent, which must be flagged and reviewed. (high)
- Hand-off = **requirements allocation** (or baselining then allocation). (high)
- Ladder: CMMI REQM SP1.4 asks for bidirectional traceability; storing one direction and traversing for the other is how mature tools (DOORS, Polarion) do it. Mid-ladder, sound. (medium)
- Known failures: **trace decay** — links rot because nobody is paid to maintain them (Cleland-Huang); links made for compliance and never read; granularity mismatch between rows and design units. (high, as practice knowledge)
- Evidence: Rempel & Mäder (2017) — traceability completeness correlates with fewer defects. Correlation, not proof of payoff. (medium)

**2. Systems/design engineering — means-ends hierarchies** (Suh's axiomatic design, QFD, Rasmussen's abstraction hierarchy)
- Mapping: purpose rows ≈ functional requirements; building questions ≈ design parameters; pains → causes → answers is a QFD whats/hows cascade. (medium)
- Back-reference = a cell of Suh's **design matrix** (FR→DP), or the **"why" link** of a means-ends hierarchy: up answers *why*, down answers *how*. (high)
- Hand-off = Suh's **zigzagging**: choose a DP for an FR, then decompose the FR again in light of that DP, iterating between domains. A one-shot crossing that closes the purpose question is the less mature version. (medium)
- On the coupling worry: Suh's **coupled design** and the independence axiom are the test. Rasmussen would say purpose and building are one hierarchy at different abstraction levels; splitting them into two trees is a chosen cut, and the cross-link is its price. (medium)
- Known failures: QFD matrices bloat, are filled once and abandoned. (medium)
- Longevity: means-ends reasoning is still taught everywhere; the independence axiom is a principle, not evidence. (high)

**3. Product management — discovery → delivery** (Torres's Opportunity Solution Tree, Adzic's Impact Mapping, dual-track agile)
- Mapping: outcome = the project's purpose; opportunities = pains/causes; solutions = answer rows; delivery = building. (high)
- Back-reference = Impact Mapping's **deliverable→impact** link, or a portfolio tool's **parent link / roll-up** (epic→initiative→objective). (high)
- Hand-off = the **discovery-to-delivery hand-off** — which Cagan and Torres criticise as an antipattern ("throwing over the wall"); they favour continuous, overlapping tracks. (high)
- Ladder: the shape sits on the "output" rung. Its answer states record **shipped**, not **pain relieved**; outcome-focused practice adds validation — did the cause go away? (high)
- Known failures: the **feature factory** — shipped answers mistaken for relieved pains; solution trees that go stale once delivery starts. (medium)
- Evidence: almost entirely practitioner literature. (high that this is so)

**4. Design science research — Hevner's three cycles** (2004, 2007)
- Mapping: purpose = **relevance cycle** (environment, problems, opportunities); building = **design cycle** (build/evaluate); landscape = **rigor cycle** (knowledge base of methods and prior artefacts). The closest established precedent for the three-way split. (medium-high)
- Back-reference: Hevner has no named link; relevance is a property of the artefact, not a pointer. (medium)
- Hand-off: requirements enter the design cycle from relevance, and **field testing returns** to it — the cycles return results to their source; this shape's hand-off has no return path. (high)
- Ladder: Hevner's guidelines require evaluation inside the design cycle; the shape has no evaluation step. (high)
- Known failures: weak relevance return; a ritual "rigor" survey bolted on. (medium)
- Longevity: still widely taught in IS; a framework, not evidence. (high)

**5. Design rationale / argumentation** (Rittel & Kunz's IBIS, gIBIS, Compendium, MacLean's QOC, Nygard's ADRs)
- Mapping: the question tree is an **IBIS issue map**; closing with a pointer = an issue resolved by a chosen **position**; decisions landing in documents = ADRs. (high)
- Back-reference = gIBIS's **"is-suggested-by"** (a new issue suggested by a position), or **generalizes/specializes**. (medium)
- Hand-off = **a position spawning new issues** — routine in IBIS, not a special cross-module crossing. (medium)
- Ladder: IBIS was designed as a *graph* for wicked problems; a strict tree is a simplification, and multi-parent issues are the first thing to break it. (high)
- Known failures: the **capture problem** — rationale is costly to record and benefits someone else later (Grudin's asymmetry; Buckingham Shum & Hammond 1994); maps become write-only. (high)
- Evidence: thin and mixed for rationale capture; lightweight ADRs survive because they are cheap. (medium)

**6. Software architecture — modularity and bounded contexts** (DDD, plugins, AOP, CQRS)
- Mapping: modules = **bounded contexts / plugins**; the purpose module installing rules into the building module's procedures = **extension points / hooks**, at the limit **aspect weaving**; the derived answer state = a **read model / projection** (CQRS). (medium-high)
- Back-reference = a **foreign key held by the downstream context** — a data dependency of building records on purpose records even when no code depends on purpose. Standard remedies: an **opaque correlation id / tag** the building side stores without interpreting; an **upstream-owned association** (the purpose module keeps the link table); an **anti-corruption layer**. (medium)
- Hand-off = a **domain event** ("AnswerChosen") consumed downstream. (medium)
- Known failures: obliviousness in AOP produces invisible coupling and **feature interaction** (Filman & Friedman's quantification/obliviousness debate); plugins that rewrite their host's procedures are the classic hard-to-reason-about case. (medium)

**7. Organisational design — functional vs cross-functional structure, Conway's law**
- Mapping: modules owning roots = **functions owning domains** (product, engineering, research — the "product trio"). (medium)
- Hand-off = the **functional hand-off**, the best-documented coordination loss in organisational design; Conway's law predicts the module boundary will show up as a seam in the work. (medium)
- Counter-pattern: cross-functional ownership of a question from *why* through *built*. (medium)

### What the tasking smuggled in

- **Tree, not graph.** Rows already address several causes; a building question may realise several rows, and one row may need many building questions. The single-parent tree plus one back-reference is a choice the brief treats as given.
- **Roots as partitions rather than viewpoints.** In ISO 42010 terms purpose, structure and landscape may be *concerns every question has*, not bins each question falls into. Hevner treats them as interacting cycles, not territories.
- **"Owned by a module"** merges three things: who owns the questions, who owns the documents, who owns the procedures.
- **"Present" as the end state.** None of the families stops at "built"; the shape lacks evaluation against the pain.
- **Coupling framed as the main risk.** The families' recorded failure is link decay and capture cost — nobody maintaining or reading the links. Code-level coupling is secondary.
- **"Is there a better-known concept for the back-reference"** assumes one thing to name. There are two: a *trace link* (this realises that row — a standing claim to check) and a *provenance link* (this was spawned by that decision — history). The hand-off produces both, and they behave differently over time.
- **"The building module must not depend on purpose"** assumes the reference must be typed; an opaque "realises: <ref>" field removes most of the puzzle.
- **Self-study swaps in a learning module "instead of" purpose.** Learning objectives *are* a purpose; it may be a specialisation of the purpose module, not an alternative to it.
- **Three as the right number** comes from the seed, not an argument; Hevner gives independent precedent, not evidence of fit.

### Nothing to take

- CMMI maturity-level numbering, DOORS-style link-type taxonomies, DO-178C certification ceremony — costs of a regulated setting this is not in.
- Suh's mathematical design-matrix treatment (information axiom, quantitative tests).
- QFD's full House of Quality roof.
- Hevner's guidelines as publication criteria.
- None of these families offers evidence that a question tree outperforms other forms for steering AI agents — only principles with continued life: means-ends reasoning, bidirectional traceability, keeping rationale capture light, and closing the loop with evaluation.

## Impact of the split, 2026-10-13

Of the draft split of the accepted spec, [01-0040](../../tickets/01-0040-a-projects-account-stays-in-agreement-with-its-work.md): the end state, and [01-0040.0010](../../tickets/done/01-0040.0010-an-answers-coverage-is-read-from-the-questions-that-realize-it.md) coverage read from
the questions that realize an answer (the trace link, the document's format, the check rendering
coverage, the mechanism declared with `/product`), [01-0040.0020](../../tickets/done/01-0040.0020-drift-between-the-document-and-the-work-is-found.md) drift found, [01-0040.0030](../../tickets/done/01-0040.0030-a-decided-purpose-question-opens-its-building.md) allocation,
[01-0040.0040](../../tickets/done/01-0040.0040-this-trees-account-runs-on-the-mechanism.md) this tree's account on the mechanism, [01-0040.0050](../../tickets/done/01-0040.0050-the-queue-shows-what-each-item-realizes.md) the queue shows what each item realizes,
[01-0040.0060](../../tickets/done/01-0040.0060-seeded-roots-come-from-their-mechanisms.md) seeded roots from their mechanisms, [01-0040.0070](../../tickets/01-0040.0070-the-root-readme-is-told-from-the-product-document.md) the README told from the document, 01-0040.0080 a
release note says which answers moved; and the re-cut of the release family.

### Impact
- **Must change:** the question store — a new part on every entry, read by the parser, the writer,
  the store check and the window; the questions mechanism's doc and rules file (the part, the
  statement at opening, the seed); `/align`'s and the questions skill's installed blocks; a new
  mechanism declared (doc, rules file, `/product`, its script and tests), which the mechanism shape
  check and the install's part tables read; this tree's product document, numbered and rebound.
- **Must verify:** the store's 258 tests and the harness's 109 — the part is optional, so every
  store written before it must read unchanged; the install shipping the new script into a recipient
  with no product document, where the check must find nothing.
- **Re-cut:** [01-0010.0185 an-edge-change-writes-its-line](../../tickets/01-0010.0185-an-edge-change-writes-its-line.md) loses *the releases mechanism declared* — its occasion rule comes from
  the edge mechanism's rules file; [01-0010.0190 core-is-published-as-a-release](../../tickets/01-0010.0190-core-is-published-as-a-release.md)'s note takes its product half from the coverage
  that moved, composed by `/product`; [01-0010.0160 harness-edge-changes-reach-an-update](../../tickets/01-0010.0160-harness-edge-changes-reach-an-update.md)'s end state reads the same otherwise.

### Hidden edges
- **Two front pages.** The harness mechanism ships *the front page* into every recipient beside
  the harness skill, while this tree's root README never ships. Decision 10 gives the product
  mechanism a project's root README; here that README is also the account core ships outward.
  [01-0040.0070](../../tickets/01-0040.0070-the-root-readme-is-told-from-the-product-document.md) meets the harness mechanism's row, not only q-kkw47n. Outrun 2026-10-25: the install has
  shipped the root README as the front page since 2026-10-14, one document; q-kkw47n's
  decision 1.
- **The harness's doc names who words the roots** — its *Relies on* row says the questions
  mechanism *owns the store and words its roots*. [01-0040.0060](../../tickets/done/01-0040.0060-seeded-roots-come-from-their-mechanisms.md) changes that row.
- **No edge line is written for the store's new part.** The occasion rule is [01-0010.0185](../../tickets/01-0010.0185-an-edge-change-writes-its-line.md)'s, not
  built; the part ships to every recipient as [01-0010.0145](../../tickets/done/01-0010.0145-core-scripts-under-one-directory.md)'s script move did, unannounced. Compatible
  because optional — say so in [01-0040.0010](../../tickets/done/01-0040.0010-an-answers-coverage-is-read-from-the-questions-that-realize-it.md), and let [01-0010.0185](../../tickets/01-0010.0185-an-edge-change-writes-its-line.md) replay it.
- **The window draws parts.** If it draws the new one, every session pays for it every message.
- **frost_map's 27 structure questions** become orphans the day a product document appears there.
  That is the finding working, not noise, but its first run will be loud.

### Leave alone
- The ticket record and `tickets.py`: a ticket reaches the product through its question.
- The reply form, q-6kx3m2's session's ground.
- [01-0018.0010 a-session-learns-the-entry-file-moved](../../tickets/done/01-0018.0010-a-session-learns-the-entry-file-moved.md) and the high-frequency regime, out of the order by the user's word.
- Publishing a release and the recipient's read before taking it ([01-0010.0190](../../tickets/01-0010.0190-core-is-published-as-a-release.md)'s publish, [01-0010.0195 a-recipient-reads-before-it-takes](../../tickets/01-0010.0195-a-recipient-reads-before-it-takes.md)).

### Recommendation
**Narrow.** 01-0040.0080 builds the coverage that moved since a release before any release exists: its
only reader is [01-0010.0190](../../tickets/01-0010.0190-core-is-published-as-a-release.md)'s note, still Planned. Fold it into the re-cut [01-0010.0190](../../tickets/01-0010.0190-core-is-published-as-a-release.md), where the
reader is built. [01-0040.0060](../../tickets/done/01-0040.0060-seeded-roots-come-from-their-mechanisms.md) generalises seeding with one concrete shape, the product mechanism's root;
it is small, so keep it, late. The rest proceeds.

**Second pass, on the narrowed split** (01-0040.0080 folded into [01-0010.0190](../../tickets/01-0010.0190-core-is-published-as-a-release.md)): proceed — every slice's
output has a reader inside the split or in [01-0010.0190](../../tickets/01-0010.0190-core-is-published-as-a-release.md), and the hidden edges above stand.

## Impact of the roots slice, 2026-10-13

A slice added before [01-0040.0020](../../tickets/done/01-0040.0020-drift-between-the-document-and-the-work-is-found.md), the tree taking the three seeded roots by
[q-2ydspq](../q-2ydspq-how-does-this-trees-store-take-the-three-seeded-roots.md)'s decisions.

- **Must change:** q-m6unv4's words; two new roots; nineteen roots moved, every id under them
  renamed — 172 live entries and 68 in `done/`, links and bare ids under `docs/`, straw-dog bindings
  in 56 files of core, the entry file and the local rules among them, and every session line.
- **Hidden edges:** the entry file's bindings change, which is a change of the entry file, so its
  contract version moves; a session running at the move holds ids that no longer exist; ids in
  commit messages stay as they were, history; paths grow by one position, the writer cutting slugs
  that would pass the path limit.
- **Leave alone:** the store's code — the move is its own call, tested; tickets, which keep their
  ids.
- **Recommendation:** proceed, as one slice, when no other session runs.
