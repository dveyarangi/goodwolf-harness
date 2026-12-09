# Evidence of q-4asl2q

- **record of** what happened

## Two recipients' restructurings, read from their git and records, 2026-12-09

Read by two read-only subagents, one tree each, briefed with the person's account and asked for
what contradicts it too. Citations are the recipients' paths and commits.

**The person's account** *(the person, 2026-12-09)*: fimonitor and game-delta went the same way —
a quick prototype, then the work bogged down, then the person called for a refactoring, and a
storm of problems began; not because the problems were new, but because the agents dug in
everywhere at once instead of laying out a roadmap. A guess, not a decision: lay a refactoring out
so it advances beside the product's path and is led by it; a stage needs safety and robustness
when it comes, and at the start a seam marked in the architecture is enough; perhaps noticed
automatically when its time comes; perhaps `/review-architecture` revived for it.

### fimonitor (D:\Dev\AI\fimonitor)

- **Prototype**, 11-15 to 11-18: 14 tickets closed; the harness installed in the first commit
  (88393b3), 164 of 210 commits on 11-16/17 records. Code at f408fbf: ~11.0k lines, 23 flat files.
  Six tickets of that time still read In progress.
- **Before the call**, 11-19 to 12-05: 39 commits, 3 of them code, no ticket closed — the records
  are operations (the strap dropping off Bluetooth, keeping collectors alive, the machine's
  health). No complaint of slowness is recorded. Delivery was speeding up just before the call:
  five tickets closed on 12-06/07, 21 code commits. Code at b033277 (12-07): ~24.8k lines, 37
  files, four over 1000 lines.
- **A seam marked and never built**: the collector writes only through the back end, in
  architecture.md since 11-16; 01-0120 collector-sends-to-back-end Planned since 11-16,
  `collector.py:27` still imports the store.
- **The call**, 12-07T22:17Z, opened as q-af5u7j (an app made of a module per device): the app is
  to be passed on to others, so it must be modular — paraphrased in
  `docs/questions/evidence/q-af5u7j.md:7`. The word *refactor* stands nowhere in its records; it
  was framed as generalising for other people.
- **What opened in ~24 h**: 16 load-bearing questions, 12 still open; five tickets (01-0370 to
  01-0410), none implemented; zones 10 → 12; 11 session rows running; 266 commits, product work
  going on beside it throughout. 01-0370 adapter-half-derives-in-the-service went through 17 judge
  passes (24 commits to its RFC) and is still unbuilt. An edge withdrawn five minutes after it
  landed (a6cd13a, ab45237); a settled place for devices flipped three times; the vocabulary
  renamed mid-flight.
- **What surfaced**: mostly defects already there, found by four `/impact` passes in one day
  (`docs/questions/evidence/q-tz2d3x.md` :38, :71, :124, :227 — agents open the store directly,
  the route guarded by a Host check alone, the starter's fixed list serving six uses, the strap's
  adapter buried in the collector), and scope grown through review; little new breakage.
- **The person's objection**, recorded at `docs/questions/evidence/q-tz2d3x.md:259-264`:
  «почему вдруг щитшторм проблем? у нас же работала система, и ты вдруг лезешь во все крайности.
  нужен инкрементальный план», then «а инфраструктура адаптеров уже готова? и трей это вообще не
  твоя работа». The record's own diagnosis: the cut had pulled the whole end state into its first
  tickets. An ordered roadmap landed only after it, 7b7af7d (`docs/edge/adapters.md:146`), and
  q-33gytj asks for steps that each leave the system running. No roadmap in `docs/product.md`;
  `local.rules.md:100` reads "the roadmap, none yet"; no cap on work in progress.
- **Rule failures of 12-08** (`docs/rule-failures.md:337-551`): nine, most of friction between
  sessions; two of planning — an RFC shown ready while its last judge pass still found holes, and
  one family of gaps patched alone pass after pass; the person's addition at :519: a decision that
  breaks something else, or a hole that comes back, hints at a missing load-bearing decision.

### game-delta (D:\Dev\workspaces\games_workspace\game-delta)

- **Prototype**, 11-05 to ~11-10: the flight prototype in three slices
  (`docs/questions/q-74syfw-what-gets-built-first.md:19`); ~9.0k lines at f13c5c3. Then ~19.5k by
  11-14, tunnel.gd 1620 lines, after nine standing sessions started on 11-11 (178 commits a day).
- **Signals before the first restructuring**, `docs/sessions/orchestration-report-2026-11-15.md`:
  68 of 231 paths written by two or more sessions, architecture.md under 12 session ids (:143);
  master red 5–6 times (:76); 13 of 25 closed tickets without an RFC (:68); local rules 46 → 175+
  lines (:102); the suite ~40 minutes (:113); a session: most of its turn goes to coordination
  (:180). Twelve rule failures 11-10 to 11-15. The phone at ~1 FPS (11-10, 11-13).
- **Restructuring A — the code's cut**, 11-15 to 11-20, *(the person, 11-15, «да»)*: every file
  sessions write together cut to one owner, one file at a time, the suite after each; laid out as
  five ordered steps in `q-y446pq`; finished 11-20 (48fb3c1, 52abd11, e0d303c); architecture.md
  split by owner (a9d7b99). Rule 97edc01: two sessions writing one file is the sign to refactor
  the boundary between them. Product work nearly stopped during it; tunnel.gd did not shrink
  (1638 → 1830 in the working tree now).
- **Restructuring B — the frame**, 11-28, five decisions accepted whole (`q-frcyd7`:31) and split
  across five sessions at once (:18-27): 01-0550 work-that-can-wait-never-lengthens-a-frame, RFC
  in six stages, one landed (6ffa354), the ticket still Planned; 01-0530
  the-tunnel-ahead-is-grown-off-the-frame not started; 14 questions opened on 11-28, eight
  load-bearing or feature questions still open; all nine sessions running. Product work went on
  (35 product commits on 11-28/29). What surfaced: old performance debts measured for the first
  time, a profiler hang from worker threads, two test runs at once, a level added to the frame
  check unasked, the shared tree against worktrees, roles reshuffled. Session work stopped on
  11-30; since then only the nightly sweep commits, with 24 game files uncommitted.
- **Seams**: architecture.md on 11-07 named no module seams inside the game; seams between areas
  appeared only during the cut (3359baf). No roadmap anywhere in the tree.

### Across the two

- The staged restructuring finished (game-delta's cut: five ordered steps, the suite after each);
  the two laid out as an end state handed to many sessions at once did not (fimonitor's modules,
  game-delta's frame).
- The storm was mostly the method's own review — `/impact` and the judge passes — run over the
  whole end state at once, each hole it found becoming a question, a rule or a ticket, with
  friction between many sessions on top; little was breakage in running code.
- In neither tree did a roadmap order the restructuring; product work ran beside it, not leading
  it.
- A seam was marked once and left unbuilt for three weeks (fimonitor's collector through the back
  end); where none was marked (game-delta), the seams were drawn under pressure.
- What preceded each call, and could be read by a machine: files written by two or more sessions
  (game-delta already treats this as the sign); files past a thousand lines and growing; a seam in
  the architecture with no code behind it; a suite growing past what a session waits for. In
  fimonitor the call came from a product need — passing the app to others — not from a slowdown.
- `/review-architecture` was used in neither tree.

Thin: why each tree went quiet (fimonitor 11-19 to 12-05, game-delta 11-17 to 11-27 and since
11-30); fimonitor's call is kept only paraphrased.

## An outside read of how a restructuring is staged — 2026-12-09

On the person's word, 2026-12-09 («Yes, run it»). A fresh process started outside the tree could
not sign in (OAuth session expired), so the pass ran as a subagent of the Практика session: the host
hands such a subagent this tree's entry file; its tasking told it to read nothing in the repository
and to ignore the project's instructions, and carried the question below with no house terms. It
searched the web. Its report, as it came back:

> A software project begins as a prototype: built fast, by one person working with AI coding agents,
> to find out what the product should be. […] Where the restructuring was laid out as a short
> sequence of ordered steps, each finished before the next, it finished. Where it was laid out as a
> described end state and handed to many agents working in parallel at once, it stalled […]. In
> neither case did the product's own plan of what to build next decide the order of the
> restructuring. The question: how should a restructuring of a project that has outgrown its
> prototype be laid out, so that it advances in stages, each stage led by what the product needs
> next, rather than being opened everywhere at once?

### How to read this

I checked each account below against web sources on 2026-12-09. Each claim is labelled in one of
three ways. A **principle** is what a field recommends. **Evidence** is something measured or
reported about what happens, with its date. **Testimony** is a practitioner reporting their own
experience. I found no study that compares a restructuring done as ordered steps with one done as an
end state handed to parallel workers. I also found none on restructurings led by AI agents of
AI-built prototypes. Every account below is therefore inferred onto your case, not tested on it.

### 1. The accounts

#### A. Refactor as part of feature work: preparatory refactoring, floss refactoring, *Tidy First?*

**What it says to do.** Don't run a restructuring project. Before each feature, restructure only as
much as that feature needs: "make the change easy, then make the easy change" (Kent Beck, as quoted
by [Fowler](https://www.martinfowler.com/articles/preparatory-refactoring-example.html)). Keep
changes to structure in commits separate from changes to behaviour. Beck's
[*Tidy First?*](https://www.oreilly.com/library/view/tidy-first/9781098151232) (2023) treats how much
to tidy as an economic question: tidying buys options. One rule of thumb, from secondary notes: more
than about an hour of tidying before a behaviour change means you have lost track of the minimum
needed. In this account the order of the restructuring *is* the product plan, by construction.

**How far along your case is, by its measure.** Past the point where it works on its own. You report
that the structure "no longer carries what is being asked of it". By this account's measure, that
means each feature's preparatory step has grown too large to fit in front of the feature.

**How it goes wrong.**
- It handles local structure well and cross-cutting structure badly. A survey of 107 engineers
  ([Ivers et al. 2022](https://ar5iv.labs.arxiv.org/html/2202.00173)) argues explicitly against the
  research focus on small "floss" refactoring.
- That survey found 71% had wanted a large-scale refactoring and could not do it. The main barrier
  was new features being put first. Feature-led refactoring is exactly the mode where that pressure
  wins.

**Confidence.**
- High that this is the mainstream principle.
- Evidence that floss refactoring is the most common practice: high. It comes from Murphy-Hill and
  Black's 2008 work and later studies of commit histories
  ([summary and replications](https://arxiv.org/pdf/1412.6359)). One talk reported 91% of
  refactorings happened during floss refactoring
  ([Murphy-Hill](https://microsoft.com/en-us/research/uploads/prod/2016/02/en-us-events-fs2011-murphy-hill_how_are_developers_using_refactoring_tools.pdf)).
  This shows it is common, not that it works better.
- Fowler's claim that preparing first is "usually faster" is testimony.

#### B. The Mikado Method (Ellnestam and Brolund, Manning, 2014)

**What it says to do.**
1. Name a goal, which can be a product need.
2. Try it naively and write down what breaks, as prerequisites of the goal.
3. **Revert** to a working state.
4. Repeat for each prerequisite, which builds a dependency graph.
5. Implement from the leaves upward, each leaf finished and kept green before the next.

The graph is the only artifact
([authors' article](https://www.methodsandtools.com/archive/mikado.php);
[book](https://manning.com/books/the-mikado-method)). Of all the accounts, this one matches your
request most directly: ordered steps, each finished, rooted in a goal that can be a feature.

**How far along your case is.** At the start. The method would have you state the restructuring as a
feature the product needs next, not as an end state, and discover the steps.

**How it goes wrong.**
- The graph explodes when the goal is too large.
- People are reluctant to revert and keep partial work.
- It depends on fast feedback from builds and tests, which a prototype may lack.
- For agents, reverting is cheap. This is a point in its favour, but it is my inference.

**Confidence.** High on what the method prescribes. I found no controlled evidence that it works,
only practitioner reports.

#### C. Legacy-code practice (Michael Feathers, *Working Effectively with Legacy Code*, 2004)

**What it says to do.** Define legacy code as code without tests. For each change, in order:
1. Identify the change points.
2. Find the test points.
3. Break dependencies at seams.
4. Write characterization tests that pin down current behaviour.
5. Change and refactor.

([notes](https://uknow.drew.edu/confluence/x/Io_S); [seam](https://martinfowler.com/bliki/LegacySeam.html)).
The change points come from the next feature, so the order is product-led.

**How far along your case is.** A fast, AI-built prototype is likely "legacy" in Feathers' sense from
birth. Each stage would begin with characterization tests where the next feature lands.

**What it knows that bears on your stall.** Characterization tests record current behaviour, bugs
included, and preserve it. Fixing those bugs is deliberately left out of the restructuring. Your
stalled case surfaced a flood of existing defects during review. This account would have recorded
them and left them as they were, not reviewed them as part of the restructuring.

**Confidence.** High as a long-standing principle, but it is from 2004, before AI agents.

#### D. Behavioural code analysis, or "hotspots" (Adam Tornhill)

**What it says to do.** Rank structural debt by how often a file changes multiplied by its
complexity. Fix only the hotspots, which Tornhill reports as 2–4% of code drawing 20–70% of
development activity
([SREcon 2024 slides](https://usenix.org/system/files/srecon24emea_slides-tornhill.pdf);
[*Software Design X-Rays*](https://www.oreilly.com/library/view/software-design-x-rays/9781680505795/f_0019.xhtml)).
Your product plan would be a forecast of where change will land, and history the observed record of
it.

**How far along your case is.** Early. A young prototype has a short history, and AI-generated churn
inflates how often files change.

**How it goes wrong.**
- Churn is not the same as debt.
- Code can look complex merely because it is unfamiliar.

**Confidence.** Medium on the principle; change frequency is a known defect predictor. Low to medium
on the specific figures, which come mostly from the author and his vendor, CodeScene.

#### E. Incremental replacement: strangler fig, branch by abstraction, Evans' "bubble" contexts

**What it says to do.** Pick one capability. Build its new structure beside the old, behind a façade
or an anticorruption layer, route to it, and grow it until the old part can be removed. Evans' 2013
paper
([PDF](https://domainlanguage.com/wp-content/uploads/2016/04/GettingStartedWithDDDWhenSurroundedByLegacySystemsV1.pdf))
starts with a small, low-commitment "bubble context". Its "autonomous bubble" variant can run cut off
from the old system for a time.
[Fowler's strangler fig entry](https://www.martinfowler.com/bliki/StranglerFigApplication.html) was
revised in 2024 and points to the *Patterns of Legacy Displacement* catalogue. The bubble you choose
can be the capability the product needs next.

**How far along your case is.** This applies when a region's *model* is wrong, not merely untidy.
Whether that is true of your prototypes, I cannot tell from here.

**How it goes wrong.**
- The replacement never finishes, so two structures coexist and the transitional architecture
  becomes permanent.
- Teams do the easy parts first and stall at a "false summit" on the hard ones
  ([InfoQ 2025](https://www.infoq.com/news/2025/12/moving-mountains-stein);
  [Vin 2026](https://brandonvin.github.io/2026/04/08/matryoshka-migrations.html)).

**Confidence.** High that this is widely practised. The evidence is case reports.

#### F. Migration engineering at scale: Larson, Google's large-scale changes, Lemaire, the Microsoft field study

**What it says to do.** Will Larson ([2018](https://lethain.com/migrations/)) runs a migration in
three phases:
- **Derisk:** write a design and try it on the *hardest* cases first. He warns against starting with
  the easiest.
- **Enable:** build tooling that migrates the easy majority.
- **Finish:** "stop the bleeding" so new code can't use the old way, track progress openly, and close
  the long tail yourself.

Google ([*Software Engineering at Google*, ch. 22](https://abseil.io/resources/swe-book/html/ch22.html),
2020) parallelises large changes only under specific conditions:
- The changes are mostly mechanical and nearly behaviour-preserving.
- They are split into shards that are independent, each tested and reviewed on its own.
- Review is done against a pattern by a global approver.
- The number of outstanding shards is capped.
- **Failures that already existed are explicitly ignored.**

Lemaire's *Refactoring at Scale*
([2020](https://oreilly.com/library/view/refactoring-at-scale/9781492075523/ch04.html)) plans by
milestones. In Microsoft's field study of Windows refactoring
([Kim, Zimmermann, Nagappan, FSE 2012 / TSE 2014](https://www.microsoft.com/en-us/research/?p=167039)),
a dedicated team worked over years, and the most-refactored modules saw fewer dependencies between
modules.

**How far along your case is.** Before the derisk phase.

**What this account explains about your stall.** Google's parallelism works because the four
conditions above hold. The stalled case broke each of them: the work was judgement-heavy, not
mechanical; the pieces depended on each other; the whole end state was reviewed at once; and
existing defects were counted in.

**Where it conflicts with your question.** Larson's "hardest cases first" cuts against ordering by
the product's next need.

**Confidence.**
- Principles: high, from leading practitioners.
- The survey evidence (Ivers 2022, 107 respondents, no claim that it generalises): medium. About 80%
  of those who carried out a large-scale refactoring said they met their goals.

#### G. Flow and lean product development (Reinertsen, 2009; DORA, 2025)

**What it says to do.** Limit work in progress, keep batches small, and get fast feedback. Invisible
queues are the root cause of poor performance
([summary](https://www.academia.edu/8250071/The_Principles_of_Product_development_flow)). On this
account, opening the whole restructuring at once is one maximal batch with maximal work in progress.
Integration and review become the queue. The flood of findings is that queue made visible.

DORA's [2025 report](https://dora.dev/dora-report-2025/) calls AI an "amplifier". Working in small
batches is one of its seven AI capabilities, because AI produces large changes that are hard to
review.

**How far along your case is.** The sequential case already follows it. The parallel case broke it.

**How it goes wrong.** Its warning is about over-large batches. It says little about how to pick what
goes first.

**Confidence.** High as a principle. DORA's evidence is survey-based and correlational, but recent
(2025).

#### H. Coordinating parallel agents, and Conway's law

**What it says to do.** Parallel writers make implicit decisions that conflict with each other. Share
full context, or don't parallelise writing
([Cognition, "Don't Build Multi-Agents", June 2025](https://cognition.ai/blog/dont-build-multi-agents);
[LangChain](https://blog.langchain.com/how-and-when-to-build-multi-agent-systems) agrees that writing
is harder than reading).

My inference from Conway's law: you split parallel work along the existing structure. When that
structure is the very thing being changed, there is no stable way to split it, which explains the
friction you saw.

**Evidence on agents.**
- On RefactorBench ([ICLR 2025](https://arxiv.org/html/2503.07832v1)), baseline agents solved 22% of
  multi-file refactorings against 87% for a human under time limits. Agents that tracked their state
  did better.
- A difference-in-differences study of 806 repositories that adopted Cursor
  ([He et al., MSR '26](https://arxiv.org/abs/2511.04427)) found velocity gains faded after about two
  months. Static-analysis warnings rose 30% and complexity rose 41%, and these are linked to the
  later slowdown.
- This is the closest evidence that AI-built projects reach your inflection point, and do so fast.

**Confidence.** Medium. The evidence is recent (2025–26) but from a field moving quickly. The essays
are testimony.

#### I. Life-cycle stage models: Beck's 3X, and North's "spike and stabilise"

**What it says to do.** Beck's 3X stages are Explore, Expand and Extract. Each phase needs a
different approach. Explore ends when the market chooses. Expand ends when the cost of delay gives
way to the cost of friction
([Beck, Jan 2023](https://newsletter.kentbeck.com/p/delay-versus-friction)). Beck says the move to
Extract succeeds only with incentives to remove friction and senior staff who finish migrations.

North's "spike and stabilise" (Øredev 2011;
[one team's write-up](https://medium.com/ingeniouslysimple/building-features-with-spike-stabilise-1906a9006a87))
works piece by piece. A piece is stabilised only once it has proven its value, which naturally
orders the work by the product.

**How far along your case is.** "Users of a sort" suggests late Explore or early Expand. Beck would
warn against running an Extract-style, whole-system restructuring this early.

**Confidence.** Low to medium. These are essays and talks, not studies.

### 2. What the question assumes

1. **That two cases are evidence about method.** In your cases, sequential versus parallel is
   confounded with other differences: step list versus end state, size, who reviewed, and how much
   structure each case started with. Either could have produced the difference.
2. **That "staged" and "led by the product" go together.** Larson puts the hardest cases first.
   Mikado roots the work in a goal, but the goal need not be a product goal. Ordering by product need
   can leave the most damaging structural fault for last.
3. **That the product knows what it needs next.** In a prototype, that is the thing still being
   discovered. A plan of what to build next can change and strand stages already in flight.
4. **That the restructuring is a bounded project.** Accounts A and I treat it as continuous, or as a
   phase transition, not a project.
5. **That the flood of existing defects is a cost of the parallel method.** Google and Feathers each
   have a rule that puts existing defects outside the change. The flood may show a missing scoping
   rule, not a wrong ordering.
6. **That restructuring, not replacement, is the right frame.** For a prototype built to learn,
   Brooks' "plan to throw one away" has more force than for mature systems. Spolsky's warning against
   rewrites (2000) points the other way. The question never weighs a rewrite.
7. **That structure is the bottleneck.** Missing tests or slow feedback may be what actually stops
   the work (accounts C and H).

### 3. Accounts considered and refused, and what was not found

I refused these because I could not say how they map onto ordering this restructuring:
- **Cynefin.** It classifies the situation but gives no layout for the work.
- **Wardley mapping's evolution stages.** It maps components, not code structure. At most it says
  "buy the commodity parts", which does not order the work.
- **Brand's shearing layers in buildings, and staged "damage-control" surgery.** These are suggestive
  analogies, but I could not state what they prescribe in software terms.
- **Lehman's laws of software evolution.** They describe complexity growing, not how to lay out the
  cure.
- **Real-options theory on its own.** Its usable part is already inside *Tidy First?*.
- **Search-based automated refactoring research.** It recommends individual refactorings but does not
  address order by product need.

**Not found:**
- Any comparative study of sequential versus parallel restructuring.
- Any study of agent-led restructuring of prototypes.
- Lemaire's own text on stalls.
- Dan North's own written definition of spike and stabilise.

That absence is itself a result. Everything above about your specific case is inference from
adjacent practice, not tested evidence.

**Where the accounts converge, as I read them.** They agree on four points, though none of them was
tested on a case like yours:
- One goal at a time, small batches, and each step kept green.
- Existing defects recorded but kept out of scope.
- Parallelism only for mechanical work split into independent pieces.
- Ordering by where change is about to land.

They disagree on one point: whether that ordering should come from the product (accounts A, B, C, I)
or from risk (account F).

## The layout worked through, 2026-12-09

By Путь, on the person's word that the working-through is its scenario, read against the two
recipients and the harness's own skills.

Where each part of decisions 1 to 4 already has a home: the time, `/impact` and `/plan`
(decision 3); breaking a parent into children in dependency order, blockers first, `/ticket`; one
in work at a time and a cap, the ring's cap on questions in work where a tree sets one (fimonitor
set none); order among the rest of the work, the path, its candidates under the roadmap's
milestones; marking what an open question will change, the straw dog in a record and the `TODO`
in code, read at every wake and by `straw_dogs.py --guess`.

Read against the two trees: fimonitor's call came from a product need, the app passed to others,
but no milestone held it, so the layout had nothing to be ordered by and drew the whole end state;
its one marked seam, the collector writing only through the back end, stood in architecture.md and
as a Planned ticket from 11-16, the code still crossing it at `collector.py:27` on 12-07, and was
pulled into the first tickets with everything else. game-delta's finished restructuring was one
goal, files cut to one owner, laid out as five steps, the suite after each — the shape of decision
4; its stalled one was five decisions accepted whole and handed to five sessions, the shape refused.

What meets the layout in the skills: `/ticket` asks for vertical slices through every layer and
refuses a horizontal one, where a prerequisite is often structure alone; `/plan` changes no code,
where the outside read's goal-and-prerequisites method tries the goal naively and reverts.

