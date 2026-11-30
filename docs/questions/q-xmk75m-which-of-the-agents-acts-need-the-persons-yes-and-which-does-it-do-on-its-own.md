# q-xmk75m Which of the agent's acts need the person's yes, and which does it do on its own?

- **record of** what it intends to become
- **part of** q-p4mcme
- **state** open
- **owner** [01-0020.0010](../tickets/done/01-0020.0010-the-agent-asks-at-its-dial.md)
- **rung** development: load-bearing, self-improvement: the method
- **lean** 2026-10-27, the user: the autonomy dial remains; local plausibility or usefulness does not authorize bypassing an applicable harness directive, landed verbatim in AGENTS.md v131. No stop at every ring phase and no new enforcement mechanism were agreed; the earlier ladder ownership decision remains.
- **opened** 2026-10-22T00:32:49Z
- **struck** 3, last 2026-10-26T19:05Z

## Where it stands

**The problem.** How far the agent goes alone is set by five switches in the entry file — `commit`,
`push`, `next-cycle`, `breakdown`, `repair` — each `ask` or `auto`. They grew one occasion at a
time and do not say what the person cares about. They contradict each other: the installing agent
must say where it stops for the person's yes, while `push` may be mentioned by `/conclude` alone.
They gate the two acts practitioners leave free — a local commit, a push to one's own branch — and
say nothing of joining the shared line. Four areas have no line at all: irreversible git
operations, the environment, other sessions' work, local decisions on how to build. The harness's
own rules change after the agent shows the text, without a yes.

**The shape agreed.** Autonomy is a **dial on a ladder of scale**, one ladder for each method whose decisions differ in how far they reach:

- at the dial the agent settles the decision and asks before acting on it;
- below it the agent settles and acts on its own;
- above it the agent settles nothing: it brings the options and a recommendation, the person
  decides.

A reply reports what was settled at the agent's own rung, describes the rung below, and is silent on
the lowest. A decision's rung is read from what it decides — the reach of its consequence — never
from the record that holds it; a case between two rungs takes the higher.

The dial is the same for every ladder and carries nothing of any one method. A ladder's rungs are
its method's mechanism's: development's belong to delivery (q-ggpx2r), whose ladder still stands
in the entry file as a straw dog bound to that question;
self-improvement's to the mechanism shape ([q-tt733j](q-tt733j-how-does-the-harness-amend-its-own-rules-by-stated-meta-rules.md), decision 1).
The two ladders known today:

| ladder | rung | what a decision on it changes | the line the person is shown |
|---|---|---|---|
| development | code | how a feature is written, inside a plan, touching no contract | writing the code inside agreed work |
| | a feature | what one piece of work delivers | what one piece of work should deliver |
| | load-bearing | what several parts rely on | a load-bearing architectural decision, e.g. module boundaries |
| | a product slice | which answer is built next, and its shape | what gets built next |
| | the whole product | what the project is for | what the project is for |
| self-improvement | a wording | words, meaning unchanged | rewording a rule, its meaning unchanged |
| | a mechanism's script | how a mechanism's code does what its rules say | fixing a script that carries a rule out |
| | a rule | one rule, core's or the project's own, a skill's included | changing an instruction or a skill |
| | the method | how the work is done — a mechanism's parts, moments and records, the rings, the principles, the entry contract | changing the way of working |

The zones are marked 🤖 done alone, ✋ settled and shown first, 💬 brought as options *(the user,
2026-10-15)*.

Self-improvement's dial is at a rule. Commit and push are not decisions on a ladder: work
closes with its commit, and push follows the project's way of working with git, which is the
environment's to propose (q-2djjb2). Mending a violation is the work of the rung the
mended thing is on; that it happened is shown under debugging, a mechanism of its own
(q-l36vii). An act off the ladder — `reset --hard`, a force-push, a message to a person, an
install outside the tree — is a security setting held by a mechanical check, never a rule; the dial
itself is among them.

**What changes.** The entry file's autonomy table and the switch names in its *Human checkpoints*
line give way to the ladders and the dial's meaning, with an entry-contract bump; a project's dials
live in its local file. The skills reading a switch — commit, conclude, implement, ticket, verify,
recall, questions, harness — read the dial instead. Product rows A13 and A14 are rewritten through
`/product`. A recipient's switches become its dial on update, the person asked only what has no
translation. The Self-improvement section reads its own dial. The question format gains the`nquestion's highest rung, and the entry file says the agent never writes its dial.

**The work**, sliced and approved 2026-10-14, minted 2026-10-15: the agent asks at its dial
(01-0020.0010, the tracer, carrying the install's proposal); a reply reports by its dial
(01-0020.0020, against the reply form of 01-0011.0110.0020); a recipient's switches become its dial
on update (01-0010.0210); self-improvement's dial (01-0019.0010). The host's check of off-ladder
acts is 01-0010.0125's.

**How it is checked.** Telling a decision's rung is judgement, so it is tested on cases: real
decisions from this tree's history, each with the rung the person gives it, read by an agent without
the session's context and graded against the person's. The switches-to-dial translation is a pure
function, tested over every combination recipients hold. The host check is tested in both
polarities. An install into an empty folder is read for the dial it proposes and the stops its
introduction names.

**The path a change takes** follows its method's ladder. On development's, delivery's:
code at once, a feature a ticket, load-bearing and above an align on its question until
its `Where it stands` is accepted.

**Which questions stop.** A question carries its highest rung on each ladder it touches, estimated
by the agent at opening and raised as higher decisions turn up, lowered only by the person; it stops
for the person while that rung is at or above the ladder's dial. A method may declare no ladder; its
mechanism then states which decisions are the agent's and which the person's.

**What the install proposes.** Each ladder shown as a list of acts, an example only where needed, the
proposed line alone marked ✋ and one sentence for the zones, the person naming the line the agent
stops at; development proposed at a feature,
self-improvement at a rule; the lines declared by each ladder's mechanism. An unset dial is at the
lowest rung.

**Out of the agent's reach.** The dial stays a local rule; the agent never writes it, and a host
hook refuses an edit that changes its lines, built with 01-0010.0125.

## Decisions

1. Autonomy is a dial on a ladder of scale: at the dial the agent asks, below it acts on its own,
   above it decides nothing and proposes; it reports at its level, describes the level below and
   leaves the lowest unsaid *(the user, 2026-10-14)*.
2. Development's ladder runs by consequence: code, a feature, load-bearing,
   a product slice, the whole product *(the user, 2026-10-14)*.
3. An act either belongs to the ladder or is a security setting, held by a mechanical check and
   not by a rule *(the user, 2026-10-14)*; held for the check in [q-bsd3ga](q-bsd3ga-which-forbidden-actions-does-the-host-refuse-instead-of-trusting-the-agent.md).
4. Self-improvement's ladder: a wording, a mechanism's script, a rule, the method; its dial at a
   rule *(the user, 2026-10-14; amended twice 2026-10-15)*. Not: a local rule below a core rule — a
   local rule overrides any core rule in its project and holds the dial itself, so the two stand on
   one rung; nor a skill's act as a rung of its own — a skill's body is rules; nor a mechanism as a
   rung apart from the method — to the person both are the way of working.

5. A decision's rung is read from what it decides, never from the record that holds it; minting a
   ticket or taking the next one is on the rung of what the ticket decides or the order it changes
   *(the user, 2026-10-14)*. Not: a rung per kind of record — one ticket carries several rungs.
6. Repair is no rung: mending a violation is the work of the rung the mended thing is on, and that
   it happened is shown under debugging *(the user, 2026-10-14)*. Not: a `repair` switch, nor a
   repair reported in every reply.
7. Commit and push are no decisions on a ladder: work closes with its commit, push follows the
   project's way of working with git *(the user, 2026-10-14)*. Not: a switch per act, nor push held
   for `/conclude`.
8. A change's path follows the same ladder as the dial: code is done at once, a feature takes a
   ticket, load-bearing and above are aligned on their question until its `Where it stands` is
   accepted *(the user, 2026-10-15)*. Not: a scale of size of its own — the discovery of 2026-10-15
   found the families scaling on risk, reversibility and boundaries crossed, not size. The path is
   development's, the practice mechanism's — delivery's since the split of 2026-11-16; it answers
   part of q-p2tgdv.
9. The dial carries nothing of any one method: core holds the ladder, the dial and their meaning;
   a ladder's rungs, and anything else particular to a method, belong to that method's mechanism —
   development's to the practice mechanism (delivery since the split of 2026-11-16),
   self-improvement's to self-amendment — written while
   those are undeclared as straw dogs bound to their questions *(the user, 2026-10-15: "we do this
   work not only for the development ladder but for all ladders, so nothing may take on development
   specifics except by being bound to the future mechanism of the development method")*. Not:
   development's ladder in core, the others to follow.
10. A method's mechanism states which of its decisions are the agent's and which the person's; a
    ladder with a dial is the form for decisions that differ in how far their consequences reach,
    and a method may have none *(the user, 2026-10-15: in study the agent still decides what to
    suggest learning next, or what to repeat after an exam)*. Not: a method without a ladder
    leaving every decision to the person.
11. A question carries its highest rung on each ladder it touches, `<ladder>: <rung>`: the agent
    writes it as an estimate when it opens the question and raises it when a higher decision turns
    up, never lowers it; the person may. A question stops for the person while its highest rung on
    a ladder is at or above that ladder's dial. The form is the questions mechanism's; the names
    and their order are each ladder's mechanism's *(the user, 2026-10-15)*. Not: no mark — the
    person then has no moment to step in before a decision is taken; nor HITL or AFK — it goes stale
    when the dial moves; nor one rung per question — one question holds decisions on several.
12. The install shows each ladder to the person as a list of acts, one line a rung without its name,
    an example only where a line needs one, said as one case of many; the proposed line alone is
    marked ✋, and one sentence says below it the agent acts, at it shows first, above it the person
    decides; the person names the line the agent stops and shows at. It proposes development at a feature
    and self-improvement at a rule. A rung's line and example are declared by its ladder's mechanism
    beside the rung; the install reads and shows them. A dial the project has not set is at the
    lowest rung *(the user, 2026-10-15)*. Not: the dial asked as *earlier or later* — the person
    has not seen the ladder; nor a rung's name — it means nothing before the method is known.
13. The dial stays a local rule, installed from the local file into the entry file and held to its
    source by the injection check. The agent never writes its dial: a host hook refuses an edit that
    changes the dial's lines in the local file, and a shell command that writes the local file at
    all, built with 01-0010.0125 *(the user, 2026-10-15)*. Not: the dial in a file of its own — a
    hook sees the edit's text and can guard lines; nor the whole local file denied — every local
    rule would fall to the person to type.

Evidence: [q-xmk75m](evidence/q-xmk75m.md)
