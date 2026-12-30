# Evidence of q-g47shm

- **record of** what happened

## The person's words — 2026-12-30

Told that when to split would be shown to them again inside the text of `/impact`:

> когда делить задачу - ох, хороший вопрос. я бы прогнал по нему дискавери, но не только для софтверных задач, а
> для разнообразных. еще вопрос - на какого размера задачах агенты показывают хорошие результаты по бенчам,
> например, а какие вне покрытия измерений

## What the discovery returned — 2026-12-30

One `/discover` pass, a general-purpose subagent with the public web, told to read no file of the machine. The host
started it inside the tree, so it was handed the entry file whatever its tasking said. Filed as it came back, its
headings lowered to fit.

What the tasking sent: a piece of work of any kind — to build, find out, write, decide, heal, stage, teach,
negotiate, repair; taken whole or divided; when, along what lines, and where the dividing stops; the worker a person,
a group, or an automated worker that starts each piece knowing only what it was given; look across kinds of work, not
one industry. The line drafted for `/impact` was not given.

### When work is divided, along what lines, and where dividing stops: 13 accounts

**Claim marks**
- (P) = a principle taught and used. (E) = evidence, with date and what it was observed on.
- Confidence: H, M or L.

**Source marks**
- [O] = I opened the text, or the page through a page-reading tool.
- [A] = I read only the abstract or catalogue summary.
- [S] = seen only in search-result extracts.
- [M] = from memory, not checked this session.

Everything is paraphrase. Where a field's wording matters, go to the source.

#### 1. The accounts

##### 1. Weak ties: cut where little crosses (systems theory, engineering design)

**What decides**
- Parts of a complex thing interact strongly inside clusters and weakly between them. Cut at the weak places. (P, H) Simon, *The Architecture of Complexity*, 1962 [M; discussed in [Saltzer's MIT notes](https://web.mit.edu/saltzer/www/publications/recguides/Simon.html) O]
- Each part should hide one decision likely to change, so a change stays inside it. (P, H) Parnas, *On the Criteria To Be Used in Decomposing Systems into Modules*, 1972 [M]
- Dividing ends when a further cut would go through a dense cluster. (P, M; my reading of the above)

**Mapping**
- Piece = the system. Part = a cluster with a thin boundary. Divider = whoever knows the dependencies. Worker = anyone who can work knowing only the boundary.

**How a division is judged**
- By how much crosses the boundaries, and whether a change in one part forces changes in others. A dependency matrix is the usual tool. (P, H) Steward 1981; Baldwin & Clark, *Design Rules*, 2000 [M]

**How it goes wrong**
- Too fine: the whole cycles and stops improving. Too coarse: little search, and early lock-in to a poor design. The too-fine error is the worse one. (E, M: simulation only, 2004) Ethiraj & Levinthal, [*Modularity and Innovation in Complex Systems*](https://doi.org/10.1287/mnsc.1030.0145) [A]
- Workers' ties usually follow the technical ties, but not universally. Open collaborative projects, mostly software, did not support the pattern. In fast-changing fields, people should know more widely than they act. (E, H: review of 142 studies, 2016) Colfer & Baldwin, [*The Mirroring Hypothesis*](https://doi.org/10.1093/icc/dtw027) [A]

**Made for / does not hold**
- Made for artefacts and organisations.
- Simon's thesis is that surviving complex systems *are* hierarchical, not that one should start by imposing a hierarchy. The right hierarchy may be hard to find among plausible wrong ones. His watchmaker arithmetic is also wrong by about a factor of two. (H) Saltzer notes [O]

##### 2. The margin: divide until the next cut costs more than it saves (economics, production, parallel computing)

**What decides**
- *By skill:* narrower work earns more per hour. The classic limit is the size of the market. (P, H) Smith, *Wealth of Nations*, 1776 [M]
- The more usual limits are the cost of coordinating specialists and the stock of general knowledge. (P, H; a theoretical model) Becker & Murphy, [*The Division of Labor, Coordination Costs, and Knowledge*](https://ideas.repec.org/a/oup/qjecon/v107y1992i4p1137-1160..html), 1992 [A]
- *By batch:* set-up cost pushes lots larger, waiting and holding cost pushes them smaller, and total cost is U-shaped. Cheaper set-up means a smaller best lot. (P, H) Harris 1913 [M]; course texts [S]
- *By grain:* split a computation until the cost of starting a piece is repaid and there is enough parallel work. Then stop, even if more could be split. (P, H) Frigo, Leiserson & Randall, *The Implementation of the Cilk-5 Multithreaded Language*, 1998 [S]

**Mapping**
- Piece = a volume of work. Part = a specialty, lot or grain. Divider = employer, planner or scheduler. Worker = an interchangeable unit of capacity.

**How a division is judged**
- Cost per unit, elapsed time, idle time.

**How it goes wrong**
- Too far: hand-over and set-up exceed the gain. Too little: queues, idle hands, late discovery of defects. (P, H) [M/S]
- Breaking arithmetic, sorting and transcription into microtasks took *longer* overall. It gave better quality and an easier experience, perhaps more resilient to interruption. (E, H for those tasks: 2015) Cheng, Teevan, Iqbal & Bernstein, [*Break It Down*](https://doi.org/10.1145/2702123.2702146) [A]

**Made for / does not hold**
- Repeated or voluminous work with known costs. For a one-off piece, the costs on both sides of the margin are guesses. (M)
- Computing practitioners report that hand-tuning grain is hard and performance is very sensitive to it. (M) [S]

##### 3. The answerable part: divide until each part can be priced, assigned and accepted (contracting, project control)

**What decides**
- *Project control:* parts must sum to exactly the whole. Stop at the package one party can own, estimate and be held to. A common rule of thumb is 8 to 80 hours; it is a heuristic, not a standard. (P, H) practitioner and PMI-hosted pages [S]
- *Public buying:* consider lots by quantity, trade or phase. If you do not divide, say why. Recital 78 names three reasons not to divide:
  - competition would be restricted;
  - execution would become excessively difficult or costly;
  - coordinating several contractors would endanger performance.

  (P, H: law) [Directive 2014/24/EU](https://www.legislation.gov.uk/eudr/2014/24/introduction), recital 78 [O], art. 46 [S]
- *Theory:* place a transaction where what crosses is easy to define, count and pay for. Keep dense exchange inside one party. (P, M) Baldwin, [*Where do transactions come from?*](https://doi.org/10.1093/icc/dtm036), 2008 [A]

**Mapping**
- Piece = deliverable or contract. Part = lot or work package. Divider = buyer or project manager. Worker = a party with its own interests.

**How a division is judged**
- Number of bidders, price, claims and renegotiation, variance against estimate, nothing left unowned.

**How it goes wrong**
- Too little: bundling treatment plant and distribution works cut competition and raised costs, with no sign of economies of scope. (E, M: developing-country water auctions, 2009) Estache & Iimi, [*(Un)bundling infrastructure procurement*](https://econpapers.repec.org/RePEc:wbk:wbrwps:4854) [A]
- The opposite result also exists: bundling lowered prices for one service class in US school broadband. (E, M) Aryal, Murry, Pal & Palit [S]
- Too much: suppliers can share the lots out among themselves. (P, M) Grimm, Pacini, Spagnolo & Zanza, [*Division into lots and competition in procurement*](https://www.cambridge.org/core/books/abs/handbook-of-procurement/division-into-lots-and-competition-in-procurement/60CDFD32C1D18CAFC6A3F09479D14DDC), 2006 [A]

**Made for / does not hold**
- Work whose result can be specified beforehand.
- Its own economists say theory gives limited guidance on how many lots, or how large. (H) same chapter [A]

##### 4. Intent: divide by purpose and stop at the level that can decide for itself (military and emergency command)

**What decides**
- Give each subordinate a task and its purpose, and leave the method to them. (P, H) US Army mission-command doctrine [S/M]
- The planner looks two levels down when sizing forces but tasks only one level down. A plan should contain only what is needed to coordinate two or more units and reach the objective. The less certain the situation, the less detail. (P, H) US Army, [*FM 5-0 Planning and Orders Production*](https://archive.org/details/fm-5-0-planning-and-orders-production-2022), 2022, paras 1-28, 1-117 [O]
- Number of parts is limited by what one head can direct: two to six manoeuvre units (P, H) FM 5-0, E-9 [O]. In US incident command it is about five, commonly three to seven (P, H) FEMA course texts [S].

**Mapping**
- Piece = mission. Part = task plus purpose. Divider = commander. Worker = a unit with judgement, who knows the intent two levels up.

**How a division is judged**
- Whether subordinates act rightly when the plan fails; tempo; synchronisation; units kept cohesive.

**How it goes wrong**
- Too much detail eats subordinates' time and constricts action. Too little leaves actions uncoordinated. More units give more options but slow decisions. Re-dividing midway costs time, effort and tempo. (P, H) FM 5-0, 1-117 to 1-120, E-8, E-9 [O]

**Made for / does not hold**
- Made for uncertain, hostile, time-pressed work.
- Gap crossings, air assaults and obstacle breaches are named as needing detailed planning. (P, H) 1-120 [O]
- I found no study behind the span numbers. FEMA material appeals to experience. (M)

##### 5. Redescription: divide where failure would be likely and costly (training, human factors)

**What decides**
- State the goal, then restate it as sub-goals plus the plan ordering them. Stop when probability of failure times cost of failure is acceptable for *this* learner. (P, H) Annett & Duncan, *Task Analysis and Training Design*, 1967 [A: its abstract poses the level-of-detail problem in exactly these two quantities]; stopping rule in lecture notes and summaries of Stanton, *Hierarchical Task Analysis*, 2006 [S]
- The same task is therefore divided to different depths for different people, and unevenly within itself. (P, H; follows from the rule)

**Mapping**
- Piece = a goal. Part = a sub-goal. Divider = analyst or teacher. Worker = the learner, whose present competence sets the depth.

**How a division is judged**
- Transfer: does practice on parts improve the whole?

**How it goes wrong**
- Practising parts separately generally *harmed* transfer when the parts run at the same time in the real task, but not when they run in sequence. Practising the whole with shifting emphasis worked. Experienced learners gained less, or lost more. (E, H: meta-analysis of 37 transfer studies covering this strategy and a second one, 2013) Wickens, Hutchins, Carolan & Cumming, [*Effectiveness of Part-Task Training…*](https://doi.org/10.1177/0018720812451994) [A]
- An earlier review found the same sequence/concurrency split. (E, M: psychomotor tasks, 1985) Wightman & Lintern, as reported in [DTIC ADA592596](https://archive.org/stream/DTIC_ADA592596/DTIC_ADA592596_djvu.txt) [O]

**Made for / does not hold**
- Made for tasks with an observable right performance.
- A summary of Stanton calls the stopping rule itself a challenging part of the method. (M) [S]

##### 6. Rehearsal: divide to understand, then undo the division (theatre)

**What decides**
- Ask what the play cannot exist without. That gives its few large episodes. Cut a unit smaller only while it is still too thin to act, or too big to take in. (P, H) Stanislavski, *An Actor Prepares*, 1936, ch. "Units and Objectives" ([public scan](https://archive.org/details/2015.126189.AnActorPrepares)) [O]
- The boundary is a change in what the character is after. (P, M) same; Carnicke 2009 via [Wikipedia, *Unit of action*](https://en.wikipedia.org/wiki/Unit_of_action) [O]
- The division is temporary. Small units belong to preparation and fuse into large ones in performance. Fewer and larger is better for carrying the whole. (P, H) [O]
- A later glossary ties size to what the actor can grasp and improvise at once. (P, H) Benedetti's edition of *An Actor's Work*, 2008, via the Wikipedia article [O]

**Mapping**
- Piece = play or role. Part = a unit with an objective. Divider and worker = the same person, with a director.

**How a division is judged**
- By whether the whole line of action holds in performance. No numerical measure found.

**How it goes wrong**
- Too fine: the student in the book counts over 200 units in going home, and the director reduces them to four. Too little: actors who cannot dissect a play drown in unrelated detail and lose the whole. (P, H) [O]

**Made for / does not hold**
- Made for acting. The book limits small units to preparation.
- I found no controlled evidence that it works. (H that I found none)

##### 7. Judgement: divide a question only if the parts are easier to judge than the whole (decision analysis, forecasting)

**What decides**
- Split into probabilities, values and components one can judge, then recombine by rule. (P, H) Raiffa, *Decision Analysis*, 1968 [M]
- Stop when the model is *requisite*: working it further gives the people concerned no new insight. (P, H) Phillips, [*A theory of requisite decision models*](https://doi.org/10.1016/0001-6918(84)90005-2), 1984 [S]
- Stop earlier if component estimates would be no more accurate than a direct estimate. (P, M) [S]

**Mapping**
- Piece = a decision or unknown quantity. Part = a component judgement. Divider = analyst with the problem's owners. Worker = a judge or expert.

**How a division is judged**
- Error against truth; consistency; whether owners act on it.

**How it goes wrong**
- Splitting improved estimates of extreme, uncertain quantities. Otherwise it often made them *less* accurate. (E, M–H: 10 problems, 280 subjects, 1,078 estimates, plus reanalysis, 1994) MacGregor & Armstrong, [*Judgmental decomposition: when does it work?*](https://doi.org/10.1016/0169-2070(94)90018-3) [S]
- Correlated errors in multiplied components compound. (P, M) [S]

**Made for / does not hold**
- Made for deciding and estimating.
- It assumes the recombination rule is known, which does not hold when the parts change one another's meaning. (M; my reading)

##### 8. Negotiation: the size of the piece is a move, not a fact

**What decides**
- *Fractionate* to lower the stakes: small issues are settled on their merits and avoid all-or-nothing confrontation.
- *Couple* when a subject is so narrow that only one side can gain: widen it until each gains something.
- Fisher gives no general rule; it depends on whether one wants to win or to settle. (P, H) Fisher, *Fractionating Conflict*, 1964, [excerpt](https://www.perlego.com/book/1579605/conflict-violence-and-nonviolence-pdf) [O, excerpt]

**Mapping**
- Piece = dispute. Part = issue. Divider = *either* party, against or with the other. Worker = the parties themselves.

**How a division is judged**
- Agreement reached, joint gain, conflict avoided.

**How it goes wrong**
- Dividing too much loses trades: groups considering issues together got better outcomes, more agreements and more insight into each other's priorities. Cooperative groups overcame the handicap of going one by one. (E, M–H: four-person groups, study 1 n = 84, 1993) Weingart, Bennett & Brett, [*The impact of consideration of issues and motivational orientation*](https://www.kellogg.northwestern.edu/academics-research/research/detail/1993/the-impact-of-consideration-of-issues-and-motivational-orientation) [A]
- Coupling can turn a narrow quarrel into a total one. (P, H) Fisher [O]
- A 1971 comment objects that Fisher treats issues and conflicts as the same thing. (M) [A]

**Made for / does not hold**
- Disputes between parties. The laboratory result is on strangers with assigned payoffs. (M; design detail from memory)

##### 9. The bearer's reserve: divide when the one worked on cannot stand the whole (surgery, continuing care)

**What decides**
- If completing the operation would kill, do only what stops bleeding and contamination. Close, restore physiology, return later for the definitive repair. The cut falls at what is survivable, not at an anatomical joint. (P, H) Rotondo et al., [*"Damage control"*](https://pubmed.ncbi.nlm.nih.gov/8371295/), 1993 [A]
- Dividing ends when the patient can bear the completion. (P, H)

**Mapping**
- Piece = the cure. Part = a stage. Divider = the surgeon, reading the patient during the act. Worker = the team, often a different one for the next stage. This account adds a term the others lack: the *bearer* of the work.

**How a division is judged**
- Survival, complications, later function.

**How it goes wrong**
- Overall survival was the same (55% vs 58%). In the worst-injured subset it was 77% vs 11%. (E, M: 46 patients, retrospective, 1993) [A]
- The first randomised trial was small and inconclusive; staging was not worse and may have been better. (E, M: 39 patients, published 2021) Harvin et al., [*DCL trial*](https://pubmed.ncbi.nlm.nih.gov/34423135/) [A]
- Overuse in patients who could have borne one operation is a recognised worry. (P, M) [M]
- Seams between carers do harm, and the seam can be improved. A structured hand-over programme was followed by 23% fewer medical errors and 30% fewer preventable adverse events. (E, H for the association: nine hospitals, 10,740 admissions, before/after design, 2014) Starmer et al., [*Changes in Medical Errors after Implementation of a Handoff Program*](https://pubmed.ncbi.nlm.nih.gov/25372088/) [A; the 30% figure S]

**Made for / does not hold**
- Severe physiological exhaustion. By its own logic it does not apply to a stable patient. (H)

##### 10. The whole task: divide between groups, not within the work (sociotechnical design, job design)

**What decides**
- Give a group a whole, recognisable task and let it divide the work inside. Specify no more than is essential. Deal with deviations close to where they arise. Do not draw boundaries that block sharing of knowledge. (P, H) Cherns, *The Principles of Sociotechnical Design*, 1976, via [summary](https://explore.psychsafety.com/n/cherns-1976/) [O]
- Dividing ends at the smallest unit that still has a whole task and can regulate itself. (P, M)

**Mapping**
- Piece = a production cycle. Part = a whole task for a group. Divider = designer outside, the group inside. Worker = a person who needs meaning and discretion.

**How a division is judged**
- Output, absence, conflict, satisfaction, and whether trouble is absorbed locally.

**How it goes wrong**
- Splitting the coal-face cycle by shift and trade broke up self-regulating groups. (E, M: British mines, case study, 1951) Trist & Bamforth, [*Some Social and Psychological Consequences of the Longwall Method*](https://doi.org/10.1177/001872675100400101) [title and secondary summaries S; content M]
- A comparison of two panels found the reunited form fitted the system better. (E, M–L: 38 vs 41 face workers, 1963) Trist, Higgin, Murray & Pollock, *Organizational Choice* [S]. I could not verify the productivity and absence figures usually quoted, so I do not give them.
- Motivational job features as a group, of which wholeness is one, explained 25% of variance in subjective performance and 34% in satisfaction. (E, H: 259 studies, 2007) Humphrey, Nahrgang & Morgeson, [meta-analysis](https://pubmed.ncbi.nlm.nih.gov/17845089/) [A]. I did not find wholeness's separate effect.
- Too little division: groups can become closed or overloaded. (P, L) [M]

**Made for / does not hold**
- Made for human industrial work. The part of the argument resting on meaning and motivation has no stated application to a worker without them. (M; my reading)

##### 11. Partitioning without a divider (behavioural ecology of insect societies)

**What decides**
- Nobody divides. Partitioning is kept where the colony gains more than it loses in transfer. The part ends where material is handed or dropped to another worker. (P, H) Ratnieks & Anderson, *Task partitioning in insect societies*, 1999 [review not opened; companion papers A]
- Long trails: grass-cutting ants form chains of two to five carriers more often than on short trails. (E, M: *Atta vollenweideri*, 2003) Röschard & Roces [S]
- Direct hand-over needs a large colony: waiting for a partner falls roughly exponentially with colony size. There is one best ratio of givers to receivers. (E, M: simulation, 1999) Anderson & Ratnieks, [*…Effect of Colony Size on Queueing Delay*](https://doi.org/10.2307/2463833) [A]
- The wait itself tells a worker that numbers are out of balance. (E, M: simulation, 1999) [Part II](https://pubmed.ncbi.nlm.nih.gov/10561126/) [A]

**Mapping**
- Piece = a load to gather and store. Part = a leg or a processing step. Divider = none (selection plus local rules). Worker = an individual that knows only what it meets. This is the closest natural case to a worker who knows only what it was given.

**How a division is judged**
- Colony intake rate, delay, losses at transfer.

**How it goes wrong**
- Too far: queues, dropped and unrecovered loads. A slower chain may still pay by spreading information about the food. (E/P, M) [S]

**Made for / does not hold**
- Made for repeated handling of material. It says nothing about one-off or unspecified work. (M; my reading)

##### 12. The isolated worker: divide by what a worker can do from what it is handed (automated agents, crowd work)

Two opposed schools live here.

**(a) Divide to the limit**
- Error compounds over steps, so cut to single steps and vote on each. Cost grows exponentially with steps per part, but only about as s·ln s when each part is one step. (E, H for the case: over a million error-free steps, Towers of Hanoi with 20 discs, 2025) Meyerson et al., [*Solving a Million-Step LLM Task with Zero Errors*](https://arxiv.org/html/2511.09030v1) [O, partial]
- The authors limit this to *execution* with the strategy given in advance. Finding the decomposition is open, and they do not know which tasks resist it. (H) [O]

**(b) Do not divide what shares decisions**
- Every action carries unstated decisions. Workers who cannot see each other's make conflicting ones. Default to one continuous worker; use helpers for bounded questions. (P, M: practitioner argument, June 2025) Yan, [*Don't Build Multi-Agents*](https://cognition.com/blog/dont-build-multi-agents) [O]

**Between them**
- Splitting suits broad, parallel searching. It is poor where all need the same context or depend on each other. Each part needs an objective, an output form, sources or tools, and boundaries; otherwise work is duplicated or missed. (P, M–H) Anthropic, [*How we built our multi-agent research system*](https://www.anthropic.com/engineering/multi-agent-research-system), 2025 [O]
- Same source: 90.2% better than one agent on an internal research test, at roughly 15 times the tokens of a chat. (E, M: vendor's own test)

**Mapping**
- Piece = a goal. Part = a prompt or sub-goal. Divider = person or lead agent. Worker = a model or stranger starting cold.

**How a division is judged**
- Success rate against a single worker, error amplification, tokens.
- Results across 260 configurations, six benchmarks and three model families:

| Measure | Result |
|---|---|
| Decomposable financial analysis | +80.8% vs one agent |
| Sequential planning | −70.0% vs one agent |
| Error amplification, independent workers | 17.2× |
| Error amplification, central checker | 4.4× |
| Token overhead, by arrangement | 58% to 515% |
| Diminishing returns begin | single worker already above about 45% success |

(E, M–H) Kim et al., [*Towards a Science of Scaling Agent Systems*](https://arxiv.org/html/2512.08296), Dec 2025, later version [O]. Its predictive model explains only about 37–41% of variance. By its own complexity score the best-gaining task sits just on the wrong side of its stated threshold, so treat the threshold as approximate.

**What size one worker can take whole**
- METR measures this in hours a skilled human newcomer would need, at 50% success.
- Nov 2026: up to about 27 hours on its *verifiable* tasks, with wide intervals. Agents appear to have worse judgement than experts where feedback is not fast. (E, M) METR, [*Q4 2026 capability update*](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) [O, partial]
- An earlier METR page calls readings above 16 hours unreliable on its older task set. It covers self-contained, automatically scored tasks, mainly software, machine learning and security. It warns that the hours do not transfer to other domains or to work needing prior context. (H) [*Time horizons*](https://metr.org/time-horizons/) [O]

**How it goes wrong**
- Too far: static divisions stopped crowd workers adapting. Complex work may be a basic limit of them. (E, M: 22 workers, six teams, web development, 2017) Retelny, Bernstein & Valentine, [*No Workflow Can Ever Be Enough*](https://doi.org/10.1145/3134724) [A]
- Too little: long runs accumulate errors. (P/E, M)

**Made for / does not hold**
- Mostly digital tasks with checkable answers.

##### 13. Unfolding: parts come out of the whole; they are not cut from it (Alexander's architecture)

**What decides**
- Begin with the whole as it is. Each step differentiates it further while preserving its structure, and the next part is known only after the last step. It ends when no further step improves the whole. (P, M) Alexander, *The Nature of Order*, 2002–04 [S/M; the ending rule is from memory, L–M]
- Clean, non-overlapping division is a habit of the mind, not a property of living things. In a real city units overlap, and a tree-shaped plan severs those overlaps. (P, H) Alexander, [*A City is Not a Tree*](https://www.patternlanguage.com/archives/alexander1.htm), 1965 [O]

**Mapping**
- Piece = an existing whole. Part = a centre that emerges and may belong to several others. Divider = the maker, step by step. Worker = the same maker, or users.

**How a division is judged**
- By felt life and fit. No accepted external measure.

**How it goes wrong**
- Dividing in advance yields parts that work alone and a dead whole.
- Doing too little is hardly discussed, as far as I found. (M)

**Made for / does not hold**
- Buildings and towns. Critics dispute it: a 1976 paper says a city is neither tree nor semilattice. (M) [S]

#### 2. Where the accounts disagree

1. **Fewer or more parts.** Rehearsal (6) and whole-task (10) want as few as possible. Isolated-worker school (a) wants as many as possible.
2. **Uncertainty.** Command (4) divides in *less* detail as uncertainty grows. Forecasting evidence (7) finds splitting helps *most* with extreme, uncertain quantities.
3. **What fixes the line.** The structure of the work (1), relative cost (2), who can be held to it (3), the worker's competence (5), the patient's strength (9), advantage over the other party (8).
4. **Permanent or temporary.** Contracts (3) make division binding. Rehearsal (6) insists it be dissolved.
5. **Must parts be separate and complete?** Project control (3) requires exact, non-overlapping coverage. Alexander (13) treats that as the error itself. Mirroring research (1) recommends overlapping knowledge even where action is separate.
6. **When it can be known.** Contracts (3) and maximal decomposition (12a) fix it beforehand. Surgery (9) and unfolding (13) find it during the work.
7. **Who divides.** One head (3, 4); the group itself (10); both opponents (8); nobody (11).
8. **What a worker must know.** Command (4) and school (b) in 12: the purpose above, or the full history. Weak ties (1) and school (a): only the boundary, by design.
9. **Which error is worse.** Simulation in 1 says too fine. The water-auction evidence in 3 says too bundled. The evidence in 5 says it depends on whether the parts run together.
10. **Speed.** Economics (2) divides to save time. The microtask experiment found division cost time and bought quality.
11. **What a bad seam calls for.** Hand-over research (9) improves the seam. Whole-task (10) and 12b remove it.

#### 3. What the question assumed, and who would refuse it

- **That there is a piece before it is divided.** Negotiation (8): its size is itself in play. Alexander (13): there is a whole, not a piece. Rittel & Webber, *Dilemmas in a General Theory of Planning*, 1973 [S]: for "wicked" problems, stating the problem and solving it are not separate.
- **That dividing stops for a reason inside the work.** Rittel & Webber: such problems have no stopping rule; one stops when time, money or patience runs out.
- **That someone divides.** Insect societies (11).
- **That whole and divided are alternatives.** Rehearsal (6) does both in turn. Part-task training (5) found a middle way: practise the whole with shifting emphasis.
- **That dividing comes first and the work after.** Surgery (9), unfolding (13), and crowd-work evidence (12).
- **That one depth suits a piece.** Redescription (5): depth differs by worker and by branch.
- **That only the work and the worker matter.** Surgery (9) adds the one who bears it. Contracts (3) and negotiation (8) add conflicting interests.
- **That the worker is a neutral instrument.** Whole-task (10): the division changes the worker. Braverman, *Labor and Monopoly Capital*, 1974 [M]: division often serves control and cheaper labour rather than the work. (P within that tradition, M)
- **That a cold-starting worker is a given.** School (b) in 12 treats it as a design choice to avoid.

#### 4. Considered and refused

- **Divide-and-conquer algorithms, dynamic programming.** Stops at a trivially solvable case. Refused: the parts are the same problem made smaller, and correctness of recombination is proved. I could not say what corresponds for healing, teaching or staging.
- **Cell division and embryology.** I could not identify a worker distinct from the piece. Used only as Alexander's metaphor.
- **Subsidiarity and federalism.** Decides *who* should hold a competence, not how a piece is cut or where cutting stops.
- **Splitting trials into phases.** Lines and purposes are clear (issue, fairness, economy), but I could not state what ends the dividing beyond judicial discretion.
- **"Least publishable unit" in science.** The part is a unit of credit, not of work.
- **Agile story-splitting.** The mapping is easy, but it is one industry's blend of accounts 2 and 3, not an independent one.
- **Religious classifications of labour, kitchen brigades.** These list kinds of work or posts. I know of no stated rule for when a piece is divided.
- **Mathematical lemmas and heuristics (Pólya).** Advice to decompose and recombine exists, but I could not find or recall a stopping rule its practitioners would own.

#### 5. Not known, or nothing usable found

- **No general, tested rule across kinds of work.** I found none. Every stopping rule above is local to its field.
- **Few stopping rules are tested as such.** The stopping rules in 3, 4, 5, 6, 7, 10 and 13 are taught; I found no controlled test of any. In particular: nothing comparing project outcomes by breakdown depth, no study behind the command-span numbers, no controlled evidence for theatrical units.
- **Dividing by whom.** I found nothing comparing the same work divided by the doer and by an outsider.
- **Cold-starting automated workers.** Evidence covers mainly software, search, finance analysis, planning games and puzzles. I found no comparable measurement of split versus whole for negotiation, teaching, staging, care, long writing or physical repair.
- **Size of piece and benefit of splitting are measured separately.** METR measures how large a task one agent completes; Kim et al. measure whether several beat one. I found no study crossing the two.
- **Numbers I could not confirm.** Output and absence in the composite coal faces; the separate effect of a job's wholeness; current results of a larger damage-control trial.
- **Access limits.** Several PDFs and publisher pages were blocked or unreadable. For Simon, Parnas, Phillips, Cherns, Trist, MacGregor & Armstrong, and the Ratnieks & Anderson review I did not read the original full text. The Annett & Duncan stopping rule rests on its abstract plus secondary summaries.

## What agents are measured to do by size of task — 2026-12-30

One general-purpose subagent with the public web. Filed as it came back, its headings lowered to fit; its last-but-one
section is its own inference, by its own label.

### At what task size are AI agents measured to do well? (web research, 2026-12-30)

**How to read the marks**
- **[O]** = I opened the page. The fetch tool gives a text extraction, so values that exist only in charts were not readable; I say so where it matters.
- **[S]** = seen only in a search result.
- **[2°]** = secondary source.
- "Horizon" = the human time at which a model's fitted success rate is 50% (or 80%).

#### Short answer

**Measured**
- On software-type tasks with an automatic check, the best public models reach 50% at about 40 human hours. The interval is 13 to 2,645 hours, so the upper end is effectively unknown.
- The newest 80% figures I could read are from spring 2026. They run from about 1 to 3 hours.
- On the same models, success falls with size in coding and computer use.
- On mixed freelance projects it does **not** fall with human hours.

**Outside measurement, or nearly so**
- Work of several weeks or more, apart from rebuilding known programs.
- Work with other people in it.
- Goals that only become clear during the work.
- Unwritten organisational knowledge.
- Most occupations outside computing.

#### 1. How size is measured, and what predicts success

| Measure | Evidence | Source |
|---|---|---|
| Human time | Fits well on METR's own suite: R² about 0.83 (2025 models). | [METR paper v3](https://arxiv.org/html/2503.14499v3) [O] |
| Human time, by domain | Strong on software and maths, weak on GPQA for top models, near zero on video questions. METR argues it works for multi-step tasks, not knowledge checks. | [METR, 2025-07-14](https://metr.org/blog/2025-07-14-how-does-time-horizon-vary-across-domains) [O] |
| Human time, freelance projects | Pass rate is "flat to slightly rising" with human hours. The authors say horizon analysis does not work there. | [CAIS, 2026-07-01](https://safe.ai/blog/significant-increase-in-digital-labor-automation) [O] |
| Whose time | Contractors took 5–18× longer than maintainers on the same issues. Agent results matched contractor time better. | METR paper v3 [O] |
| Files, lines, subtasks | All three predict. Files changed best separates models; subtask count is the sharpest. Kimi-K2.5 falls to 0% at 7+ subtasks, Claude Opus 4.7 to 15%. | [RoadmapBench, 2026-05-19](https://arxiv.org/html/2605.15846) [O] |
| Lines of code | Weak alone: R² = 0.21, for the gap between visible and hidden tests. | [SpecBench, 2026-09-09](https://arxiv.org/html/2605.21384) [O] |
| Number of linked PRs | Tasks nobody solved average 14.84 PRs; the easiest group averages 1.67. | [SWE-EVO, 2026-05-22](https://arxiv.org/html/2512.18470) [O] |
| Steps | Steps used grow with human time but are effort, not difficulty. Of human-easy tasks, 44.4% are hard for agents. | [OSWorld 2.0, 2026-07-13](https://arxiv.org/html/2606.29537) [O] |
| Cost to build and check the task | At equal length, tasks about 2.9× costlier give about 2.9× shorter horizons. | [METR Q4, 2026-11-20](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) [O] |
| Price paid | No significant correlation with success (o1, SWE-Lancer). | METR 2025-07-14 [O] |

I found no study that tests all of these against each other on one task set. RoadmapBench is the closest.

#### 2. Results by size

##### METR horizons

**Newest: Q4 update, 2026-11-20** ([page](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)) [O]

| Model | 50% horizon, old + new suites pooled (95% CI) | With alternative human-time estimates |
|---|---|---|
| GPT-6 Astra | 40 h (13–2,645) | 29 h (14–946) |
| Claude Opus 5.5 | 39 h (12–1,253) | 30 h (13–450) |

- On the new suite's verifiable part alone, the best public models reach "up to 27 hours".
- The new suite has 36 tasks in 12 families. Four of the families are hard to verify.
- 80% values are only in a chart. One secondary report gives Astra about 5.4 h on the verifiable part [S, 2°].
- A newsletter gives Opus 4.6 only 1.07 h on that part ([source](https://www.hackrlife.com/p/metr-agents-27-hour-tasks)) [O, 2°], against 12.0 h on the older suite below.

**Older suite, TH1.1** ([raw data](https://metr.org/assets/benchmark_results_1_1.yaml)) [O]. The file states no unit; I read it as minutes and converted.

| Model (release) | 50% horizon | 80% horizon |
|---|---|---|
| Claude Mythos Preview, early (2026-04) | 17.4 h (8.5–55) | 3.1 h (1.6–6.6) |
| Claude Opus 4.6 (2026-02) | 12.0 h (5.3–61) | 1.2 h (0.5–2.8) |
| Gemini 3.1 Pro (2026-02) | 6.4 h (3.9–11.6) | 1.5 h (0.9–2.6) |
| GPT-5.4 (2026-03) | 5.7 h (3.1–12.8) | 0.9 h (0.4–1.8) |

**What METR says about its upper end**
- Above 16 h, measurements are "unreliable with our current task suite". The [page](https://metr.org/time-horizons/) has not been actively updated since 2026-09-08 [O].
- Of 228 tasks in TH1.1, 31 were 8 h or longer, and only 5 of those had real human timings ([2026-01-29](https://metr.org/blog/2026-01-29-time-horizon-1-1/)) [O].
- Models saturated that suite within a year. In the Q4 update, human baselines directly inform only 9% of time estimates (Q4 page) [O].

##### Coding

| Suite | Size | Result | Source |
|---|---|---|---|
| SWE-bench Verified by time label | <15 min (194 tasks) / 15–60 min (261) / 1–4 h (42) / >4 h (3) | Claude Opus 5: 98 / 97 / 90 / 100%. GPT-5.6 Sol: 97 / 95 / 98 / 100%. Saturated and archived. | [Vals, 2026-09-01](https://www.vals.ai/benchmarks/swebench) [O] |
| SWE-bench Pro | Mean 107 lines, 4.1 files; "hours to days" | Best 43.6% public (Sonnet 4.5), 17.8% on private commercial code (Opus 4.1). Sharp decline as file count grows. | [paper, 2025-11-14](https://arxiv.org/html/2509.16941) [O] |
| SWE-bench Pro, later | Same | Frontier pass rate rose 23.3% → 80.3% in eight months; model not named in my extract. | [OpenAI, 2026-07-08](https://openai.com/index/separating-signal-from-noise-coding-evaluations/) [O] |
| RoadmapBench | Median 3,700 lines, 51 files | Opus 4.7 39.1%. Claude and Gemini about 41% under 1K lines, near the floor above 10K. Single trial per model. | link above [O] |
| SWE-EVO | Mean 610 lines, 21 files | GPT-5.2: 72.8% on Verified → 22.9% here. | link above [O] |
| ExpertCrowd-SWE | Median 471 lines, 4.5 files | Mean score: Opus 5.5 67.3%, GPT-6 Astra 63.7%. | [2026-11](https://arxiv.org/html/2611.13246) [O] |
| Multi-step SWE | 5–15 dependent steps, 2–4 h budget each | Opus 5.5 solves 18.5% of whole chains. 38 of 69 tasks unsolved by anyone. | [2026-11-04](https://arxiv.org/html/2611.07166) [O] |
| FrontierSWE v2 | 34 tasks, 20 h agent budget; human time not stated | Fable 5.2 69.9%, GPT-6 Astra 65.5% (mean partial score). A Mercor page shows Astra at 29.9% [S]; unresolved. | [site, undated](https://www.frontierswe.com/) [O] |
| Terminal-Bench 4.1 | 66 tasks; human time not stated | Copilot Fusion 71.2%, Opus 5.6 70.3%, GPT-6.3 Astra 68.2%. | [Snorkel, entries to 2026-12-21](https://snorkel.ai/leaderboard/terminal-bench/) [O] |
| MirrorCode (rebuild a program) | One solved program: 16,000 lines, estimated 2–17 human weeks | Opus 4.7 56% overall and the only model to finish Large targets. Fable 5 64% on a different subset [S, 2°]. | [paper, 2026-07-17](https://arxiv.org/html/2606.30182) [O] |
| SWE-Lancer | $50–$32,000 freelance jobs | No recent result found; paper is 19 months old. | [2025-05-29](https://arxiv.org/abs/2502.12115) [O] |

##### Outside coding

| Suite | Size | Result | Source |
|---|---|---|---|
| Remote Labor Index | Mean 28.9 h, median 11.5 h | Opus 5.6 52.9%, Fable 5.2 41.3%, GPT-6 Astra 20.8%. Best was 2.5% in Oct 2025. | [Scale, undated](https://labs.scale.com/leaderboard/rli) [O] |
| GDPval | Mean about 7–9.5 h, median 5 h, max 100 h (gold set) | Wins or ties: GPT-5.5 84.9%, Opus 4.7 80.3% (vendor-reported). | [OpenAI, 2026-04-23](https://openai.com/index/introducing-gpt-5-5/) [O] |
| GDPval by duration | Same | 2025 models: highest at 0–2 h, then steady decline. No newer breakdown found. | [paper, 2025-10](https://arxiv.org/html/2510.04374) [O] |
| OSWorld 2.0 | Median 1.6 h, about 318 tool calls | Launch: Opus 4.8 20.6%. By length: GPT-5.5 and Opus 4.7 20–24% under 45 min, no model above 10% at 137–163 min, zero beyond. | paper above [O] |
| OSWorld 2.0, later | Same | Opus 5 44.3% complete, 77.7% partial. | [Snorkel, undated](https://snorkel.ai/leaderboard/os-world-2-0/) [O] |
| APEX-Agents | About 1.8 h | Launch era: Gemini 3 Flash 24% [S]. No current score reached. | [Epoch](https://epoch.ai/benchmarks/apex-agents) [O] |
| TheAgentCompany | Simulated firm, 175 tasks [S] | Best 30%. Over a year old. | [2025-09-10](https://arxiv.org/abs/2412.14161) [O] |
| τ³-Banking | Customer dialogue; human time not stated | Qwen 3.8 Max 55.2%, Opus 5 48.7% (single try). | [taubench.com, undated](https://taubench.com/) [O] |
| BrowseComp | Short, checkable answers; human time not in the abstract | GPT-6 Astra 91.5% (vendor-reported). | [OpenAI, updated to 2026-12-11](https://openai.com/index/gpt-6-astra/) [O] |
| PaperBench | Replicate a paper | 21.0% (Claude 3.5 Sonnet) in the original. Aggregators now show up to 93%, self-reported [S]. | [2025-04](https://arxiv.org/abs/2504.01848) [O] |
| RE-Bench | 2–32 h budgets | At 2 h agents scored 4× humans; at 32 h humans scored 2× agents. 2024 models. | [2025-05-27](https://arxiv.org/abs/2411.15114) [O] |
| DeepResearch Bench II | Reports against expert rubrics | Strongest systems under 50% of rubrics, Jan 2026 [S]. | [paper](https://arxiv.org/html/2601.08536v1) |
| Vending-Bench 3 | 366 simulated days, start value $5,550 | GPT-6.3 Astra $73,596 ± 13,540; Opus 5.6 $55,424 ± 14,567. No human baseline. | [Andon Labs, updated 2026-12-23](https://andonlabs.com/evals/vending-bench-3) [O] |

**Real delegated work, not a benchmark.** OpenAI estimates success without human help on its researchers' own tasks, October 2026: 46% at 2–4 h and 35% at 4–8 h. By type it ranges from 79% (monitoring runs) to 25% (inference and serving code). Models are not named, and task lengths and success are estimates ([page](https://openai.com/index/research-acceleration-jagged-frontier/)) [O].

#### 3. Reliability

- **80% against 50%.** METR's 2025 paper puts the 80% horizon 4–6× shorter. In the table above the ratio runs from 4.3× (Gemini 3.1 Pro) to 10× (Opus 4.6); my arithmetic.
- **95% and 99%.** Not measured. METR says 99% would need many more, very short tasks ([page](https://metr.org/time-horizons/)) [O].
- **Every run of five** (ExpertCrowd-SWE, 100 tasks). GPT-6 Astra got full credit on all five runs for 15 tasks. Opus 5.5 got it at least once for 47. No model had full credit on more than 26.6% of runs.
- **Any of four** (Multi-step SWE). Opus 5.5 rises from 18.5% to 31.9%.
- **Ten runs, computer use.** Agent S3 with GPT-5: about 78% solved at least once, about 36% every time ([2026-04-20](https://arxiv.org/html/2604.17849)) [O].
- **Runs are not independent.** With open-weight models, long-task success fell below what independent trials predict ([2026-03](https://arxiv.org/html/2603.29231)) [O].
- **Trend.** Over about 24 months of releases, reliability improved little while accuracy rose; 15 models, two benchmarks ([Princeton, ICML 2026](https://arxiv.org/html/2602.16666)) [O].

#### 4. What is measured about splitting

**No direct test found.** I found no controlled study that gives the same large task whole and in parts, at equal budget, with current models. The evidence is adjacent.

| Question | Finding | Source |
|---|---|---|
| Parts from a clean state, or a chain on the agent's own work? | Over 80% on isolated milestones against at most 38% in continuous work (Opus 4.6). Sonnet 4.6 on scikit-learn: 93.2% → 21.1%. Cause given: accumulated regressions. | [SWE-Milestone, formerly EvoClaw, 2026-07-21](https://arxiv.org/html/2603.13428) [O] |
| Does an early failure spread? | A step passes 70.2% of the time after a passed step, 14.1% after a failed one. | Multi-step SWE [O] |
| Requirements all at once or bit by bit? | Average drop 39% when revealed over turns. The same pieces given together keep 95.1%. 2025 models, short tasks. | [2025-05](https://arxiv.org/html/2505.06120) [O] |
| Multi-agent vs single, compute held roughly equal | +80.8% on divisible financial analysis; −39 to −70% on sequential planning; −2 to −15% on SWE-bench Verified. Extra agents tend to hurt once the single agent is above about 45%. | [Google/MIT, 2026-04-08](https://arxiv.org/html/2512.08296) [O] |
| Same, reasoning only | Single agent equal or better from 500 thinking tokens up. Multi-agent wins when the context is heavily corrupted. | [Stanford, 2026-04-11](https://arxiv.org/html/2604.02460) [O] |
| Swarm of 5 vs best-of-k, matched tokens | Consistent gain only on one clear-metric optimisation task; consistent loss on two others. METR calls this suggestive. | METR Q4 [O] |
| Lead plus workers, budget **not** matched | GPT-5.6 Sol 0.58 → 0.64 at best. The paper gives 3–7× cost for teams overall. Delegating only planning did best. Haiku 4.5 teams were no better than solo. | [2026-10-12](https://arxiv.org/html/2610.17471) [O] |
| Two agents, one feature each | About 25% against roughly double for one agent doing both (GPT-5, Sonnet 4.5). In a separate 46-task test: 68.6% with 2 agents, 46.5% with 3, 30.0% with 4. | [CooperBench, 2026-01-26](https://arxiv.org/html/2601.13295) [O] |
| Research by many agents | +90.2% over one agent, but about 15× the tokens of a chat, against 4× for one agent. Internal test. | [Anthropic, 2025-06-13](https://www.anthropic.com/engineering/multi-agent-research-system) [O] |

**Cost of the hand-over**
- Taking over a half-done fix with only the repository, solve rates were 34–46%. The predecessor's notes or trace added 1–15 points and cut the successor's work by 20–59%. Small open models; no uninterrupted baseline ([Handoff Debt, 2026-08-30](https://arxiv.org/html/2606.02875)) [O].
- Eight agents passing a 300-character note lost 19–48% of what one agent with full memory gained. A fresh agent given the **full record** showed no clear loss in two of the three models reported; GPT-6 Astra differed by −0.49 marks ([2026-10-14](https://arxiv.org/html/2611.18642v1)) [O].
- Anthropic dropped its sprint-by-sprint split when Opus 4.6 held long builds together without it, and kept the planner and evaluator. Single runs, no statistics ([2026-03-24](https://www.anthropic.com/engineering/harness-design-long-running-apps)) [O].

#### 5. What the measurements leave out

| Kind of work | Status | Evidence |
|---|---|---|
| Automatic check | Measured, **known defects** | Epoch rates SWE-bench Pro "Flawed", [30%+ of tasks broken](https://epoch.ai/benchmarks/swe-bench-pro/review) (2026-09-01). Same verdict for [Terminal-Bench 4.0](https://epoch.ai/benchmarks/terminal-bench-4/review), 30 of 66 tasks (2026-09-04), and [OSWorld 2.1](https://epoch.ai/benchmarks/osworld-2-1/review), 36 of 50 audited (2026-09-28) [all O]. A Terminal-Bench contributor disputes the impact [S]. |
| Contamination | Known defect | OpenAI dropped SWE-bench Verified over training exposure and faulty tests (2026-02-23) [S]. MirrorCode found possible memorisation in 17 programs [O]. |
| Judged by people | **Barely measured** | METR: 4 families, no reliable trend. No agent-built evaluation was good enough to use; all public models were below experts given 15 minutes. Model judges overrate strong models: on RLI an LLM judge gave GPT-5.5 17.9% against 6.3% from people [O]. |
| Merged vs passes tests | Measured, narrow | Maintainers would accept about half of passing patches. For Sonnet 4.5 the horizon falls from 50 to 8 minutes. 3 repositories, models to late 2025 ([METR, 2026-03-10](https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/)) [O]. Newer: FrontierCode 2.0, built around whether a maintainer would merge, has Opus 5.6 at 57.6% ([2026-10-27 version](https://cognition.com/frontiercode)) [O]. |
| Goal unclear at start | **Barely measured** | Details removed on purpose: Opus 4.5 fell 100 → 47%, and recovered to 78% when it could ask ([LHAW, 2026-03-20](https://arxiv.org/html/2602.10525v2)) [O]. The missing facts exist and can be asked for; goals that form during the work I found nowhere. |
| Large existing codebase | Measured in part | See SWE-bench Pro's private set, SWE-EVO, ExpertCrowd-SWE. |
| Unwritten organisational knowledge | **Unmeasured**, as far as I found | GDPval excludes tacit knowledge and proprietary tools [O]. |
| Days | Barely measured, wide intervals | METR's longest runs are 48 h of agent time [O]. |
| Weeks and more | Close to unmeasured | MirrorCode only, with a full reference program to copy. Its human times are estimates from four people that differ up to tenfold [O]. |
| Other people in the work | **Close to unmeasured** | No METR TH2 task includes human interaction. RLI excludes teamwork and client contact. τ-bench and TheAgentCompany use simulated people [O]. |
| No benchmark at all | Large gap | Of 43 agent benchmarks, most sit in computing, 7.6% of US employment. Management has 1.4% of examples, legal 0.3%. "Interacting with Others" is largely absent ([CMU/Stanford, 2026-03-06](https://arxiv.org/html/2603.01203)) [O]. |
| Effect on real teams | Measured, unreliable | METR's follow-up: −18% time (−38 to +9) and −4% (−15 to +9). It calls its own estimate a "bad proxy" ([2026-02-24](https://metr.org/blog/2026-02-24-uplift-update/)) [O]. |

#### My inferences, not measured

1. **Size in hours is not one scale across kinds of work.** It predicts within coding and computer use and fails on freelance projects. A single "safe size" does not follow from the data.
2. **Dependent parts and files touched look like better warnings than hours**, for coding. This rests mainly on one benchmark with single trials.
3. **Splitting seems to help when each part starts from a checked state**, and to hurt when parts build on unchecked output or share context through short notes. This joins several studies; none tested it whole.
4. **Horizon figures likely overstate unsupervised results in real settings**, since maintainers accept fewer results than tests do and messier tasks score lower at equal length.
5. **The figures age in months.** RLI's best went from 2.5% to 52.9% in about 14 months. Most splitting studies used models from before mid-2026.

#### Not reached

- Mercor (FrontierSWE, APEX-Agents) and AlphaSignal pages refused access.
- METR's 80% chart values and MirrorCode's per-size solve rates exist only as figures.
- I found no current results for SWE-Lancer or TheAgentCompany, and no pass^k for current models on τ-bench.
- Several long papers were read only in their first 100,000 characters.

## The main figures read again at their sources — 2026-12-30

Three fresh readers, asked what each page says and not told the figure expected. The long pages were read in part, the
rest through the fetch tool's summary, so a figure confirmed there is confirmed by a second reading and not word for
word.

| figure | second reading |
|---|---|
| METR, 40 h (13–2,645) and 39 h (12–1,253) at 50% | the same |
| METR, up to 27 hours on the verifiable part | the same; the text read gives no interval with it |
| METR, above 16 h unreliable | the same, said of the older suite |
| METR, several agents against best-of-k at matched tokens | the comparison is there; *matched* not found in the part read |
| Remote Labor Index, 52.9% and 20.8%; projects of 28.9 h mean, 11.5 h median | the same; the page is undated |
| Remote Labor Index, no fall with human hours | the same, *flat to slightly rising*; no numbers given in text |
| OSWorld 2.0 by length | the same, from the summary alone |
| Milestones alone over 80%, in continuous work 38% | the same; the page has one pair for one model, 93.2% and 21.1%, and does not say whether *over 80%* is a mean or a best |
| A step after a passed step 70.2%, after a failed one 14.1% | the same, all models pooled; the page claims no cause |
| Several agents: +80.8% on divisible analysis, −39 to −70% on sequential planning | the same; run on models of 2025. The page says tokens were matched and also reports 58–515% overhead, and does not reconcile the two |
| Management 1.4% and legal 0.3% of benchmark examples | the same |

## The person's words on the three points — 2026-12-30

Shown the three points and asked whether the line on splitting is written by them:

> Отделять часть, только если её можно решить и проверить без остальных - это не говорит что это остается ван -шот
> задачей.
> то есть можно так обозначить правильно шов, но вторая часть - сложность под швом - все равно требует суждения.
> например, я тебе сказал бы - напиши два сервера. логично их отделить, но достаточно ли только отделить - неясно.
> если речь о задачах, то отделив сервера мы можем оценить что оба требуют например эскалации решений с человеком и
> дальнейшего импакта, например.
>
> для чего мы вообще отделяем части ? это тоже важный вопрос в контексте - если мы хотим выделить тему для
> исследования, то она может быть большой и подразумевает под-темы. если мы хотим передать задачу на исполнение
> джуну - к такой задаче другие требования

## The person's words on depth — 2026-12-30

Shown the reading that the splitting has no stopping rule of its own, each part judged anew and named by what it is
split off for:

> я думаю что глубина это настройка практики, не?

## The person's correction on depth — 2026-12-30

Shown the reading of depth as a setting, a value in the project's local rules beside the dial:

> я неправильно выразился - не настройка, а правила практики. у софта одни, у исследования другие, итд

## What software's rules already say of depth — read 2026-12-30

Read by the agent in the tree, after the correction:

- the entry file, *Helpers*: load-bearing work is aligned on its question, mechanical work is ticketed;
- `/ticket`, *Draft vertical slices*: a slice is thin, passes through every layer, and is demoable or verifiable
  on its own; a chunk already ticket-sized yields one ticket;
- `/ticket`, *Altitude decides whether a slice is a ticket*: work too large for one plan is split into
  subtickets, one plan each; a slice whose criteria cannot be written as behaviour is aligned first;
- the practice rule T2 *a plan's stages keep the tests green*, installed into `/plan`.

No rule of this kind stands for exploring: how a question is split into sub-questions is open,
q-mro2st how-is-a-question-split-into-the-sub-questions-it-needs-before-anyone-answers-it.

## The person's word on the four points — 2026-12-30

Shown the four points — the seam, the order and the judging of each part core's, what a part becomes and how far
it is cut the practice's — and asked whether to hand them to the role Хранитель for the skill's text:

> Да, передать

## The person's word on the seam — 2026-12-30

Shown `/impact` whole, with the paragraph that carried the four points of decision 1:

> Split a part off only where it can be decided and checked without the others - разве это не противоречит
> подразделению которое может придти от практики? давай ка снова установим, что вообще делает этот скил ) чет я
> запутался

Told that the proposal is to take the paragraph's first two sentences out — the seam and the order — and keep the
list of parts with each judged as the whole: «не режет, но показывает части? я не понимаю что ты предлагаешь». Told it
again on their own case of two servers — the skill lists the two servers and the protocol between them and says of
each whether it is load-bearing, and no longer rules whether a part may be cut off: «а кто тогда будет это делать?».

Read from the skills the same day: in software `/ticket`, step 2, drafts the cut by its rules of slices and then runs
`/impact` on the draft, which checks the cut and does not make it; `/plan` cuts a ticket into stages and runs
`/impact` on the planned change; the person approves the breakdown. For work of another kind no rule of cutting
stands in the tree. Told this, with the cost of each way — taken out, work other than software has parts listed and
nothing to cut it by until its practice writes rules; kept, every kind of work has an untried general rule a practice
may contradict — and asked «Убрать из навыка его собственное правило, где резать?», the agent advising to take it out:

> ладно
