# What the harness is for

- **record of** what must always hold

**What it is for.** A harness that keeps an agent's work coherent on any task that needs a memory
of its own and holds a moving target — research, learning, a diary, development. It gives that
work the memory of the exploration space, the person's place in it, and instructions that reach
the occasion they are for and can be carried out there. And it lets your own method be built on
it: a memory of its own, its instructions reaching their occasions, and its amendment by the same
means as the harness amends itself. It is a metasystem: it develops two things by the same means —
a project's work and the method it is worked by *(the user, 2026-12-09)*. It is modular: a core
of memory and self-improvement, and the method for the work at hand installed on it. Software development is the first such method, and
the one the product is tested by *(the user, 2026-10-25)*: this tree develops the harness with the
harness, and every project that takes it is a trial. What such a project sends up is the product's
own feedback, weighed as this tree's work whether or not this tree uses what it touches
*(the user, 2026-11-29: «это наш фидбэк по сути»)*.

The leading product document. The project's goals and its front page are derived from it, and a
piece of work earns its place by the pain it relieves. It was found, not designed: at the
front-page align of 2026-10-08 every attempt to say what the harness *is* came out as its
implementation, until the user named the pains. The argument is in
[q-m6unv4](questions/q-m6unv4-what-is-this-project-for.md) "What is this project for?".

**What it does, in one line.** For a person steering agents on one project, it develops both the
work and the method the work is done by, so that the agent reaches what was meant at less cost, the
person stands where they are needed or choose to be, and what works can be told from what only
seems to *(the user, 2026-12-16)*.

Fewer steps, each more precise: at every step the agent knows what
is needed now — which rule, which record, which question — and does that, not the rest. The
project's own practices stay its own, by its choice; the harness fits into them and replaces none.
Its memory stays true: one home for every fact, every record knowing which side wins against the
code, what rests on what linked, the open questions kept with the thinking on them, the whole
reaching the agent before every message.

## Pains

1. **The agent is ineffective.** It does not reach the intended result: work called done that does
   not work, or is not what was meant.
2. **The agent is costly or slow.** *(the user, 2026-12-04)*
3. **The person is in the wrong place.** Left out of what matters, or pulled into every step.
4. **The person can't tell what works.** Neither in their own project nor in what they are
   offered.

## Where the person stands

Where the work needs them or where they choose to be, and nowhere else *(the user, 2026-12-02)*:
where models are weak; at the decisions that bear load; where they want to learn; where a mistake
cannot be undone; where what the project is for and what comes next is decided; where the agent
persuades; where the way of working changes; where the agent's picture breaks; at the seams.

## Goals with no guarantee yet

None may be lost, though nothing guarantees any of them yet.

- **G1 Better over time, not worse.** Decisions do not erode, contradictions do not pile up, and a
  lesson learned holds in the next session.
- **G2 No harm.** The agent does not destroy work, leak secrets, or act beyond what it was allowed.
- **G3 The agent is the interface.** The person steers the project, settings included, through the
  agent and never needs to open a file; a hand edit is rare and treated as drift *(the user,
  2026-10-23)*.
- **G4 The person's places stay visible as autonomy grows.** Through artifacts they can read: how
  the agent's understanding moved and what moved it; what is held, on whose input, and what is in
  doubt *(the user, 2026-12-02)*.

## Causes

- **C1** Instructions don't reach the agent, or are scattered, contradictory or unchecked.
- **C2** The model decides where models are weak.
- **C3** The person's ideas and the exploration space diverge; a task set wrong is one case.
- **C4** The exploration space is lost — between sessions, at a compaction, at a resume — or costs
  a search to reach.
- **C5** Agents are out of sync.
- **C6** What was decided and what was built drift apart.
- **C7** Failures go unseen or unattributed, so nothing is learned.
- **C8** The process weighs the same for small and large work, and the method's instructions cost
  context every session.
- **C9** Where the person is placed depends on the agent's mood, not on the decision's weight.
- **C10** What the work stands on is invisible: the person cannot cheaply check it or trust it.
- **C11** The agent builds what no problem asks for.
- **C12** The agent can act beyond what it was allowed: nothing bounds its permissions, it may take
  a document's text for an instruction, and its writes may overwrite another's.

## Answers

Coverage is `product.py --coverage`'s, read from the questions whose trace links name the answer.
An answer not chosen yet is bound in *waits on* to its purpose question.

| answer | causes | 1 | 2 | 3 | 4 | G1 | G2 | G4 | waits on |
|---|---|---|---|---|---|---|---|---|---|
| **The shared exploration space** — memory keeps it; alignment keeps it matching the person's ideas | | | | | | | |  | |
| **A1 The question store** — open questions as a tree, each with its lean and what it waits on; every message placed on its question before the reply; questions returned to rise | C3, C4 | ● | ● | ● | |  |  |  |  |
| **A2 The store handed over every message** — its neighbourhood, at session start too; on Grok Build the agent fetches it before a message by rule | C4 | ● | ● | ● | |  |  |  |  |
| **A3 A position kept through compaction and resume** — a resume under a new identity included | C4 | ● | ● |  | |  |  |  |  |
| **A4 A session resumes at its step** | C4 | ● | ● |  | |  |  |  |  |
| **A5 Provisional text bound to its question** — answers under a changed answer marked suspect | C3, C6 |  |  | ● | | ● |  |  |  |
| **A6 A question split before it is answered** | C2, C3 | ● | ● |  | |  |  |  |  |
| **A7 An outside judge of where a message belongs** — outside the agent | C3 | ● |  | ● | |  |  |  |  |
| **A8 No question left to sink** | C4 |  |  | ● | |  |  |  |  |
| **A55 What is known reaches the sessions it concerns** — an input, a result derived from it or an assumption, each with who stands behind it and how far it is trusted | C4, C5, C10 | ● |  | ● | |  |  |  | <straw-dog question="q-3onwjn">✗</straw-dog> |
| **Alignment of intent** | | | | | | | |  | |
| **A9 Alignment by question** — `/align`: one question at a time, or up to three related, each with a recommended answer (the user, 2026-12-04); facts looked up, decisions put to the person; opens on the present customer, the observable problem and why what exists cannot serve | C3, C9, C11 | ● | ● | ● | |  |  |  |  |
| **A10 A shared glossary, terms defined before use** — before a term lands in a record | C3 | ● |  | ● | |  |  |  |  |
| **A11 A task takes its form before its ticket** — in its question; a decision lands as it is made | C3 | ● | ● |  | |  |  |  |  |
| **Decisions placed by their weight** | | | | | | | |  | |
| **A12 The load-bearing test** — `/impact` sends load-bearing work to the person and an align on its question, local work to the agent and a ticket; a raised decision that bears no load is settled and reported; doubt counts as load | C2, C8, C9 | ● | ● | ● | |  |  |  |  |
| **A13 Human checkpoints and the dial** — HITL or AFK on every ticket; a question's `Where it stands` accepted; a dial on each method's ladder: below it the agent acts, at or above it the agent recommends and the person decides; a question's highest rung says where it stops | C2, C9, C12 | ● | ● | ● | |  | ● |  |  |
| **A14 The project names its stopping decisions** — by the dial it sets on each ladder | C9 |  | ● | ● | |  |  |  |  |
| **A15 A record of model weaknesses** — deciding which decisions go to the person | C2, C9 | ● |  | ● | |  |  |  | <straw-dog question="q-jv7khp">✗</straw-dog> |
| **Visible footing** | | | | | | | |  | |
| **A16 Each reply shows its footing** — the question it stands on, the principle it reasons by, what waits on the person, in plain words; every step leaves a record | C10, C2 | ● |  | ● | |  |  | ● |  |
| **A56 The work shown to the person through exhibits** | | | | | | | | ● | <straw-dog question="q-pcnqd5">✗</straw-dog> |
| **Guards on known model weaknesses** | | | | | | | |  | |
| **A17 Guards on model reasoning** — an outside view before saying what a thing is (`/discover`); a plan probed by the cheapest example that could prove it wrong; one case is not a class; the fewest parts, removing before adding; no reopening a settled decision without new evidence | C2, C11 | ● | ● | ● | |  |  |  |  |
| **A18 Guards on the checks** — a check written before what it checks and seen to fail; a run with no tests is not a pass; a fixture built the way the real thing came to be | C7 | ● |  |  | | ● |  |  |  |
| **Delivery and evaluation** | | | | | | | |  | |
| **A19 Delivery against criteria** — thin vertical slices; a plan validated against the governing docs; test-first; `/verify` against the ticket, the plan, the docs and the project's checks; checks run before a commit<straw-dog question="q-t3p7na">, and on a copy of what a push sends, refusing it on any finding</straw-dog> | C3, C7 | ● | ● |  | |  |  |  |  |
| **A20 The project's checks, guarded** — a rule on who may change them | C7 | ● |  |  | |  |  |  |  |
| **A21 A failure traced to its cause** — what let it through corrected | C7 | ● |  |  | | ● |  |  | <straw-dog question="q-2wmklw">✗</straw-dog> |
| **A22 Every mechanism graded from outside** — each names what would show it working | C7 |  |  |  | | ● |  |  |  |
| **A23 Tests that catch what they promise** — the harness's own tests, against their names | C7 |  |  |  | | ● |  |  |  |
| **Instructions that reach the agent** | | | | | | | |  | |
| **A24 Each rule written once, installed where it is read** — at the tier its occasion is read at, and checked | C1 | ● | ● |  | | ● |  |  |  |
| **A25 Rules in a followable form** — an occasion and a checkable outcome, no overlap, no contradiction | C1 | ● |  |  | | ● |  |  |  |
| **A26 Each skill owns only its own** — and everything a mechanism produces has a reader, usually an agent; the person reads the top summaries | C1 | ● | ● |  | |  |  |  |  |
| **A27 Rules observed reaching their occasion** | C1 | ● |  |  | |  |  |  |  |
| **A28 A document informs, never instructs** | C1, C12 | ● |  |  | |  | ● |  |  |
| **One source of truth between decisions and code** | | | | | | | |  | |
| **A29 Decisions in the records** — the architecture, its records and the glossary; who decided each rule, and when | C1, C6 | ● |  | ● | | ● |  |  |  |
| **A30 Every record says which side wins** — against the code | C6 | ● |  |  | | ● |  |  |  |
| **A31 Load-bearing written, the rest in code** — comments included | C6, C8 | ● | ● |  | | ● |  |  |  |
| **A32 An edited thing carries its mark back** — to the record that governs it | C6 | ● |  |  | | ● |  |  |  |
| **A33 The path read from the records** — the work in hand, the ready work and what each serves, the roots' balance; ordered by the product roadmap, no written queue | C6, C9 |  | ● | ● | |  |  |  | <straw-dog question="q-ojs4jd">✗</straw-dog> |
| **A34 A contract per edge** — for its consumers and its extenders, its outward text derived from it | C6, C10 | ● |  |  | | ● |  |  |  |
| **Maintenance** | | | | | | | |  | |
| **A35 Maintenance** — `/maintain`: records against each other and the code, a clock of what is due, finished records archived<straw-dog question="q-hh7trc">; a sweep of the whole tree with no person, on the host's schedule, for what the decisions landed since the last one contradict</straw-dog> | C6, C8 | ● | ● |  | | ● |  |  |  |
| **Self-improvement — the seed of a test suite for instructions** | | | | | | | |  | |
| **A36 The rule-failure register** — rules that were in place and did not fire; the next occurrence grades the rewording | C7, C1 | ● |  |  | | ● |  |  |  |
| **A37 Failures replayed as tests** — against the amended rule | C7, C1 | ● |  |  | | ● |  |  |  |
| **A38 The method measured against none** — on the same tasks, with and without it | C7 | ● |  |  | | ● |  |  |  |
| **A39 Its cost counted** — what it saves, and the share of the spend that went into results the person accepted and that still stood a month later | C7, C8 |  | ● |  | | ● |  |  |  |
| **A40 A free reading of the record** — for what is missing, redundant or out of balance (`/dream`, `/advise`) | C7 |  |  |  | | ● |  |  |  |
| **Coordination between sessions** | | | | | | | |  | |
| **A41 Sessions collaborate** — each, in the tree or a worktree of it, sees where the others stand; a commit holds only its own session's work<straw-dog question="q-ja5mp4">; standing sessions each answer for an area of the tree and hand the rest to its holder</straw-dog> | C5, C12 | ● | ● |  | |  | ● |  |  |
| **A42 No session overwrites another** — the question store<straw-dog question="q-7xob27"> and the sessions' rows</straw-dog> refuse a write made on a stale read (the user, 2026-11-16)<straw-dog question="q-qlox7i">; every other file is the host's: its stale-write refusal, a worktree per session where it offers one (the user, 2026-10-11)</straw-dog> | C5, C12 | ● | ● |  | |  | ● |  |  |
| **A43 A starting session takes a free area** | C5 |  | ● |  | |  |  |  |  |
| **A51 Several people develop one project together** — their queue, their decisions, their branches | C5 |  |  | ● | |  |  |  | <straw-dog question="q-37xc3y">✗</straw-dog> |
| **Process weighed to the work** | | | | | | | |  | |
| **A44 A turn runs to the person's next decision** — the first at or above the dial, reassessed there; no rule holds it to one step (the user, 2026-11-22) | C8, C9 |  | ● | ● | |  |  |  |  |
| **A45 Work weighed to its shape** — the shape recommended; a lighter path for small work, a heavier one for large | C8 |  | ● | ● | |  |  |  |  |
| **Refusing harm** | | | | | | | |  | |
| **A46 Writes that refuse** — a refusal writes nothing, interference is a failure, a removal needs the fingerprint it expects, push waits for a yes; in the harness's own scripts<straw-dog question="q-qlox7i">; an agent's own edits are guarded by the host, not the harness</straw-dog> | C12 |  |  |  | |  | ● |  |  |
| **A47 Agent roles** — bounding an agent's permissions, its rights over the records and its skills | C12, C5 |  |  |  | |  | ● |  |  |
| **A48 The host refuses forbidden actions** | C12 |  |  |  | |  | ● |  |  |
| **Knowing what works** | | | | | | | |  | |
| **A53 Checks put to the reader about their own project** — on the front page beside each strength, each run there: does a trusted check fail when it should, is the next step written, how old is the oldest waiting question, how much does a fresh session read, which decisions should have come to the person | C7, C10 |  |  |  | ● |  |  |  |  |
| **A54 The study** — the reader's agent follows its text on its own project, installing and running nothing of the harness's, and reports what the harness would change there, at what cost, in what order, and what it costs a newcomer to recover where things stand | C7, C10 |  |  |  | ● |  |  |  |  |
| **The project's own account** | | | | | | | |  | |
| **A50 The product document kept in step with the work** — answers numbered, the questions that build each linked to it, drift between them found | C6, C10 | ● |  | ● | | ● |  |  |  |
| **A52 The front page tells a newcomer what the harness is for** | C10 |  |  | ● | |  |  |  | <straw-dog question="q-osjub2">✗</straw-dog> <straw-dog question="q-ecxzr5">✗</straw-dog> <straw-dog question="q-t2eady">✗</straw-dog> |
| **Adopting the harness** | | | | | | | |  | |
| **A49 Installs and updates without losing the project's own rules** — the answer to the trouble below | | | | | | | ● |  | |

<straw-dog question="q-m6unv4">
Read by column:

- **1 Ineffective** has the most answers, and most of them are in place.
- **2 Costly or slow** has no session overwriting another's write; it waits most on a lighter path for
  small work, and on its cost counted.
- **3 Wrong place** rests on the load-bearing test, HITL and the dial, visible footing and the
  exploration space. The dial lets the person move where they stand.
- **4 Can't tell what works** rests on the checks the front page puts to the reader and the
  study: the page carries the checks and the study's text ships; whether either shows a reader
  what works is not graded yet.
- **G1** rests on one source of truth, maintenance — now with a pass that sweeps the tree with no
  person — and self-improvement, and nothing measures whether it holds.
- **G2** has guarded writes, the dial, and a push refused on a broken record. Roles have begun as
  the mechanisms a standing session holds, a change in another's asked of the session that holds it.
  Claude Code refuses an agent's call that names a file on the project's list of files closed to
  agents, by core's call before a tool and the host's own rule for each listed file — wired
  only in a tree that lists such files,
  [built](rfc/done/01-0120.0010-claude-code-refuses-a-call-that-names-a-listed-file.md), seen live
  in a recipient's tree on 2026-11-29 on a decoy and passed by a judge that did not build it; a
  helper's own call is taken on the host's documentation
  ([q-wjv4mi](questions/q-wjv4mi-how-does-claude-code-refuse-an-agents-call-that-names-a-file-on-the-projects-list-of-secret-holders.md)).
  Git's own `pre-commit` stops an agent's commit that names no paths, in this tree's clone alone
  and on trial. The question store's writes refuse a stale read<straw-dog question="q-qlox7i">;
  every other file's are the host's</straw-dog>.
</straw-dog>

## Correction and evaluation, together

These two cut across every pain, and neither works without the other.

- **Evaluation without correction** produces a report nobody acts on.
- **Correction without evaluation** rewords rules blind.

Work is evaluated against its own criteria and the project's checks. A failure is traced to its
cause above, and corrects both the work and whatever let it through: an instruction, a decision
boundary, a task's form.

A disagreement between records, or between a record and the code, is repaired where a session
meets it, and every session meets its own. What no session meets, a pass with no person sweeps for
on the host's schedule: whatever the decisions landed since its last sweep contradict. The repair
by encounter stays the method; the sweep catches what it leaves.

## Who it is for

Every pain above is framed for a person steering agents on one project, in one session or several
at once: sessions in one tree and its worktrees see each other's position; the question store
refuses a write on a stale read<straw-dog question="q-qlox7i">, and the host keeps their other writes apart</straw-dog>.
<straw-dog question="q-37xc3y">Several people sharing one project — their queue, their decisions, their branches — are not served yet.</straw-dog>

## A trouble of the harness itself

**The method doesn't fit the project, and the project's changes are lost on update.** This is a
trouble of adopting a tool, not of developing with agents. The stance behind every answer: the harness
integrates. A project's practices — its gates, its decision records, its scripts, its coordinators —
stay as they are, kept by the project's choice; the harness is added beside them, and what it asks
is counted against what the project's method already asks, so the gain shows as fewer and more
precise steps, never as a practice removed. The harness answers it with:

- the project's own rules file, applied last and kept through updates;
- an update that stops rather than overwrite a hand edit, and a refusal that writes nothing;
- a check that the installed copy matches the release it came from;
- a check that core never depends on a project's own documents;
- a first install that ends with the project's verification set written from what exists, an
  empty one stated.

Its open parts:

- <straw-dog question="q-n3pc22">An install meets an existing `CLAUDE.md` or `AGENTS.md` by moving it aside, in one mode only.</straw-dog>
- <straw-dog question="q-g63szs">An install does not draft an architecture and glossary from the project's code.</straw-dog>
- <straw-dog question="q-id2wgu">An install does not find what the project exists to solve, or the answers it has already built into its docs and code.</straw-dog>
- <straw-dog question="q-j2ryiq">An update does not say what changed or what the project has to do about it.</straw-dog>
- <straw-dog question="q-qclm3z">A harness failure found in a project does not reach the harness.</straw-dog>
- <straw-dog question="q-hgzz3s">An improvement a project makes to the harness does not reach it either.</straw-dog>
- <straw-dog question="q-7caadu">What maintenance re-checks for the harness inside a project is not settled.</straw-dog>
- <straw-dog question="q-ai2jzt">A shipped skill's name can collide with a project's own command.</straw-dog>
- <straw-dog question="q-qmq6ty">A project cannot change how it builds in one edit.</straw-dog>
- <straw-dog question="q-a2kdwl">There is no uninstall.</straw-dog>
- <straw-dog question="q-kecvv7">Three hosts are supported.</straw-dog>

Its home is q-veooj7 "How do projects share one development method without losing their own
conventions?".
