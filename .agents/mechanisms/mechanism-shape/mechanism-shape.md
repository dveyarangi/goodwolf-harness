# mechanism-shape — what counts as a mechanism, what one is made of, and where each part lives

- **instruction** `.agents/skills/mechanism/SKILL.md` — the shape: membership, the three homes, moments, injection, records, incept, amend and retire
- **state** always on
- **record of** what must always hold
- **owner** core

## How it works

A mechanism is part of how the work gets done, and it owes an account of itself: one instruction
file, a doc saying why that instruction is what it is, and evidence saying why the doc is. This
mechanism is that rule, and it is declared by its own shape — the first application, and the one
that would be worthless if the shape could not carry it.

The three homes cut on **when the thing is read** — session start, the work a rule governs, or
changing the mechanism itself. There is no fourth home because there is no fourth occasion, and any
other cut — by subject, by author, by importance — puts a rule where its reader is not.

**A format shelf declares form; why a form is what it is belongs here.** The shelf is read while
writing to the form, and a reason at that moment is text between the reader and the thing they
came for. The cut is the same one the three homes make, applied inside a mechanism's own parts.

**A mechanism declares its own records** because no other mechanism can say when someone else's
record is finished. A maintainer's duty to archive finished records is a duty to read that
declaration, so a record that carries none is a duty that cannot be discharged rather than a duty
nobody has.

**One mechanism per skill**, so that naming a skill names its owner. A skill with two owners would
make every reference ambiguous at the moment it is needed most, and a moment instructed
`elsewhere` names the skill, which resolves against a file rather than against a declaration that
may not exist yet. The converse is not required: a mechanism may own several skills when each acts
on a record it declares — the start and the end of one record are two acts of one mechanism, and
splitting them across two mechanisms to keep one skill each cuts a lifecycle in half. The record
is the brake: a skill acting on none of the mechanism's records is not its own.

**Core works the same over any `docs/` whose records keep their declared shapes**; the check
holds the part a script can see, the paths a core file names.

**A mechanism names its owner, core or local, and is neither by silence.** A local one is the
project's own and travels nowhere, so it reserves nothing in another tree: what its files name
under `docs/` is the project's and no leak, the tree that holds it maintains it, and an origin's
never ships. The owner sits in the declaration because the tree keeps no manifest: the check
cannot know what shipped, and a file is told from core's by the claim it already carries *(the
user, 2026-11-15; the bullet's words, 2026-11-16)*. A core
mechanism names no file of a local one, in its declaration or as a rule's target, and every file
or folder a local one names under the core directory is told as its own by its place or its
claim; prose that links a skill is read by neither rule.
A rule a local mechanism installs into a core file is the instance's, as the local block is.

**Mechanical by construction**, because a mechanism whose parts a script cannot enumerate cannot be
checked, and an unchecked declaration is exactly the label this shape exists to prevent.

It is **always on**. Nothing can install or uninstall the thing that defines what installing
means, so it has no lifecycle scripts, and the parts table below is what a person moving this
between trees takes rather than what an installer adds.

The check is what makes the declaration a claim rather than a label. It rules on form: whether
every named part is where the doc says, whether each moment carries an instruction or a stated
kind of absence, whether the referents resolve. Whether a moment *should* exist, and whether an
absence is honestly classified, are judgements it records and never makes.

## Moments

| moment | instructed by | kind, and why |
|---|---|---|
| deciding whether a thing is a mechanism | `.agents/skills/mechanism/SKILL.md` | |
| incepting one | `.agents/skills/mechanism/SKILL.md` | |
| telling an inceptor what to hand `/maintain` | `.agents/skills/mechanism/SKILL.md` | |
| amending a declared one, editing a skill that is an instruction file included | `.agents/skills/mechanism/SKILL.md` | |
| running one experiment, a case run under three instruction conditions, with blind calibrated judging | `.agents/scripts/gw/amendment.py` | |
| auditing a change: the conflicts it brings to the instructions it joins, told from those that stood before it | `.agents/scripts/gw/amendment.py` | |
| trying the auditor on contradictions known beforehand | `.agents/scripts/gw/amendment.py` | |
| retiring a declared one | `.agents/skills/mechanism/SKILL.md` | |
| installing a declared mechanism into a tree, with the rest of core | `.agents/scripts/gw/harness.py` | |
| removing one declared mechanism from a tree | — | <straw-dog question="q-qzeuf3">not yet</straw-dog> |
| checking that a declaration is true | `.agents/scripts/gw/mechanisms.py` | |
| refusing an edit to a file a mechanism declares while the skill it names is not loaded — this mechanism's, since the declarations it holds the edit to and the hooks' wrapper that launches it are, the host's row read from `HOSTS` | — | <straw-dog question="q-qd74xu">not yet</straw-dog> |
| installing a mechanism's rules into skills, its own included, and the project's local file after every mechanism's | `.agents/scripts/gw/inject_rules.py` | |
| writing a tree's empty local file where none stands, called by the install; a local file with no rule is nothing to install and its rules nothing to refuse, the values it sets read and refused as any are | `.agents/scripts/gw/inject_rules.py` | |
| retracting them | `.agents/scripts/gw/inject_rules.py` | |
| running the installer over every source under the tree's settings, so a changed setting brings the tree to match | `.agents/scripts/gw/inject_rules.py` | |
| changing one of the tree's settings and bringing the tree to match | `.agents/scripts/gw/inject_rules.py` | |
| rendering the tree's settings as one table, on request | `.agents/scripts/gw/inject_rules.py` | |
| telling a session at its start that the tree's blocks are out of step with its settings, where the tree lists files closed to agents, running the harness mechanism's line on whether its host is set to hold the list and telling it what that prints, and, in a worktree lacking its host's link to the skills, making the links and telling it so | `.agents/scripts/gw/hook.py` | |
| running the harness mechanism's hook line before the store's hook, and handing the store's hook what it prints | `.agents/scripts/gw/hook.py` | |
| telling a session, where the clone has no interpreter recorded for its hooks, which step records one | `.agents/scripts/gw/hook.sh` | |
| running the harness mechanism's answer to a host's call before a tool, <straw-dog question="q-hqk736">and refusing the call where it cannot answer</straw-dog> | `.agents/scripts/gw/hook.sh` | |
| running the session mechanism's answer to a host's call before a message to another session, and letting the send pass where it cannot answer | `.agents/scripts/gw/hook.sh` | |
| deciding at a push whether what it sends wakes the method's checks | `.agents/scripts/gw/hook.sh` | |
| handing the store's hook the local time with its offset, last, at every event | `.agents/scripts/gw/hook.py` | |
| reporting a retired tag left in core | `.agents/scripts/gw/mechanisms.py` | |
| writing a mechanism's rule where a session reads it, the entry file included, at `/align` or here | `.agents/skills/mechanism/SKILL.md` | |
| re-checking a mechanism when what governs it has moved | — | elsewhere — re-checking derived work against a changed source is maintenance, `.agents/skills/maintain/SKILL.md` |
| writing or changing a skill's text | — | elsewhere — a sibling mechanism's subject, and both apply when a skill is an instruction file, `.agents/skills/skill-up/SKILL.md` |
| recording that no mechanism names an installed skill yet | `.agents/skills/skill-up/SKILL.md` | |
| asking whether every installed skill is claimed, and every part a mechanism owns names it | `.agents/scripts/gw/mechanisms.py` | |
| holding core to citing only what its mechanisms declare | `.agents/scripts/gw/mechanisms.py` | |
| finding a mechanism's doc, or asking what is declared at all | — | unowned by design — the directory is a routing table and the index renders it on request; looking something up needs no rule |

## Install adds, uninstall removes

| part | where |
|---|---|
| instruction file | `.agents/skills/mechanism/SKILL.md` |
| format shelf | `.agents/skills/mechanism/MECHANISM-FORMAT.md` |
| this doc | `.agents/mechanisms/mechanism-shape/mechanism-shape.md` |
| its rules file | `.agents/mechanisms/mechanism-shape/mechanism-shape.rules.md` |
| the check | `.agents/scripts/gw/mechanisms.py` |
| the check's tests | `.agents/scripts/gw/test/test_mechanisms.py` |
| the installer | `.agents/scripts/gw/inject_rules.py` |
| the installer's tests | `.agents/scripts/gw/test/test_inject_rules.py` |
| the hooks' wrapper — a host's hooks launched by a Git alias, Git's `pre-push` by the clone's hook file — finding the interpreter and starting the one process each hook waits for | `.agents/scripts/gw/hook.sh` |
| the wrapper's part under the interpreter, running every mechanism's hook line, its own — the local time with its offset, at every event — and the store's hook in that one process | `.agents/scripts/gw/hook.py` |
| the wrapper's tests of its call before a send; of the hook line it runs, `TheWrapper` in `.agents/scripts/gw/test/test_harness.py` and `ThroughTheWrapper` in `.agents/scripts/gw/test/test_before_tool.py` | `.agents/scripts/gw/test/test_hook.py` |
| the test harness's tests | `.agents/scripts/gw/test/test_repository.py` |
| the instruction experiments: one case under three conditions, the audit of a change, the auditor's trial | `.agents/scripts/gw/amendment.py` |
| the experiments' tests | `.agents/scripts/gw/test/test_amendment.py` |
| the rule-failure register's attribution check | `.agents/scripts/gw/rule_failures.py` |
| the attribution check's tests | `.agents/scripts/gw/test/test_rule_failures.py` |
| the check that what is the person's own stands in no file | `.agents/scripts/gw/personal.py` |
| that check's tests | `.agents/scripts/gw/test/test_personal.py` |
| citation reader | `.agents/scripts/gw/docs_corpus.py` |
| test harness | `.agents/scripts/gw/test/repository.py` |

The last two, and the hooks' wrapper in its two files, are shared by every script in the tree and claimed here
because this mechanism is the one that cannot leave: where a shared part's ownership bites, the
claimant is the always-on mechanism, so no uninstall can remove what another mechanism needs
*(the user, 2026-09-08, applying the shape's own ownership decision; the wrapper since
2026-10-23, when the installer's line joined the store's hook there)*.

## Relies on, and does not own

| part | where | owner |
|---|---|---|
| the method's vocabulary | `.agents/glossary.md` | nobody removable |
| a `not yet`'s question and whether it is due, read by the check | `.agents/scripts/gw/questions.py` | `questions` |

## What it produces, and who reads it

- **This declaration** — *what must always hold* — read by whoever amends a mechanism or debugs one, and parsed by the check
  on every `/verify`.
- **The evidence**, one file per mechanism under `docs/mechanisms/`, named by the slug — *what happened* — read at amend time,
  by whoever is about to change this doc and needs to know what was already refuted. Never read
  during ordinary work, which is why it lives outside `.agents/` and is excluded from re-checks.
- **`--check`'s report** — *what exists* — read by `/verify` through the verification set, by
  the pre-push check, `harness.py --pre-push`, at a push that carries a file of the method, and by the CI run at every push and pull request where the project holds core's workflow, and by anyone who runs it. Its exit status is what the set consumes; its JSON is for the person reading a failure.
  Its `core cites` key lists every path under `docs/` a core file names and where it stands —
  a painted door, skipped inside an instance-owned block, local in a file of a local mechanism,
  or a leak — read by whoever ports core: an exclusion nobody can see is the review the check
  replaces, so all four are shown and never a total.
- **`rule_failures.py --check`'s report** — *what exists* — that every occurrence in the
  rule-failure register names its host, model and time, and its case agrees; read by anyone who
  runs it, its exit status for a gate and its JSON for the person reading a failure.
  <straw-dog question="q-4xfqcb">Nothing runs it unasked yet: the register's attribution
  is committed, and the check has still to join the verification set.</straw-dog>
- **`personal.py --check`'s report** — *what exists* — that no file a commit could publish and
  the branch's upstream does not hold already
  holds the person's home folder written as a path, read from the machine at run time, or a line
  of the list the person keeps in the clone's Git directory, `gw-personal`, where no commit can
  hold it and which the person fills, or a session on their word; a
  finding is a file, a line and a count, never what was met. Read by whoever runs it; a tree
  whose repository others read names it in its verification set. With `--all` it reads every
  file the repository speaks for, which core runs nowhere unasked: it is run when the list gains
  a line, and by a pass with no person, where a tree's own rules have it run. A push that
  carries a file of the method reads the same in every commit it sends, each file as that
  commit wrote it, and is refused on a finding: a check of the tree alone passes a commit whose
  path a later one took out. A push of code alone starts no interpreter, and is not read.
- **`--index`'s render** — *what exists* — read on request by someone asking what is declared. **Nothing runs it
  unasked**, and nothing consumes its output: it exists so the register never becomes a file, and
  a register nobody asks for is a register nobody needed.

- **Its rules file** — *what must always hold* — `mechanism-shape.rules.md`, read by the installer alone, and by whoever
  amends a rule of the shape that other skills read. It declares two settings, `instruction-trial` and `look`. Its block is installed in `/maintain`, in
  `/align`, in this mechanism's own skill, which reads R1 *records are checked by their
  maintainer script* and R4 *an index is derived* at incept, R5 *a mechanism's rule reaches the
  entry file installed* when a rule is written and R6 *a part names its mechanism* and R8 *an
  installed mechanism is reached by its rules, not by name* when a skill is, in `/skill-up`,
  which reads R5, R6 and R8, so named, when a skill or a rule is written, with R9 *an instruction is
  tried before it lands* while the setting `instruction-trial` is on, and — R7 *a project's
  answers live in its local file* — in the entry file, where every session reads where a
  project's answers live, and in `/verify`, where the check that holds a local block to its
  source is run and a drifted one is routed to the file rather than edited in place. **A rule two occasions read is installed everywhere it is read, the owner's own
  skill included** *(the user, 2026-09-20)*: the rules file is read by nobody at session time and
  no body restates a rule, so installation is the only path such a rule has into its owner's body.
  The alternative — authored in the owner, installed elsewhere — puts one rule in two files and
  leaves the check nothing to compare the authored copy against.
- **The installer's `--check` report** — *what exists* — read by `/verify` through the verification set, by
  the pre-push check, `harness.py --pre-push`, at a push that carries a file of the method, and by the CI run at every push and pull request where the project holds core's workflow, and by anyone who runs it. Its exit status is what the set consumes; a block absent, drifted or
  owned by nothing is what it fails on, and a block outside the section its anchor heads, a local
  block that is not last in its file, or an override naming a rule that is not installed where the
  override is.

- **A part's claim** — *what it intends to become, what must always hold once it names a
  mechanism* — the `Mechanism:` line a file an agent edits opens
  with: a skill a declaration names, and every script, test and hook a mechanism owns, under
  the scripts' folder or outside the core directory, naming its slug, so the agent meets the doc that governs the file where it works; a skill none names, `not
  yet` as a straw dog at its authored home. Written by whoever adds the file, through R6 *a part names its mechanism*; read by
  `--check` on every `/verify`, held to the parts tables both ways. Not a record of this
  mechanism: it is the file's own line, and no file lists them *(the user, 2026-09-20; every part
  that names its mechanism, 2026-10-11)*.

- **An audit case** — *what must always hold* — `docs/cases/<id>/case.json`: a change to the
  instructions and the conflicts the auditor should find in it, none for a harmless one. It holds the
  instructions as they stood, whole and pinned by a fingerprint; the passages replaced in them; each
  conflict expected, by its file, a quote and the quotes it may be reported against; and where it was
  taken from. Written by an agent never shown the auditor's text; read by
  `amendment.py --audit-cases`, which refuses one its own texts do not bear out.
- **An instruction experiment's files** — *what happened* — written to the output directory the
  caller names, outside any Git checkout: staged inputs, events and process results, the ledger of
  calls, the condition key or the order of the runs, and the final report. The caller reads the
  report; an independent reader checks it against the raw files; an audit of a change reads the
  report of the auditor's trial, and refuses one made on another model or another text of the script.
  A failed call is kept. An existing output directory is refused, save by an audit completing its
  own unfinished run.

Apart from the audit cases and these files, it writes no records beyond the mechanism directories that are its records.

## Not yet at the shape

<straw-dog question="q-of6uro">
**Only a push runs the check unasked.** It runs when a person types it, when the project's
verification set is run, which happens at `/verify`, and at every push that carries a file of the
method, through the pre-push hook and `harness.py --pre-push`, and in CI at every push and pull
request where the project holds core's workflow; nothing else runs it. That is
better than remembering and weaker than a mechanism that speaks at wake; the hook it speaks from
runs at push. A run that stays quiet
because nobody started it is indistinguishable from one that passed.
</straw-dog>

**Absence is not clearance.** A clean run means nothing was caught. It never means the tree obeys.

**Nothing refuses to retract the shape's own block from its own skill.** R1 *records are checked
by their maintainer script* and R4 *an index is derived* are installed
into this mechanism's instruction file by the same tool that retracts them, and `--retract`
cannot remove the always-on mechanism. The shape's block absent from `/mechanism` under `--check` is the
signal that the always-on mechanism has lost what it installed into itself, and the check is
what says it happened.

**Twelve declared mechanisms are still thin evidence for a shape.** The first three each forced
amendments to it, the fourth passed its check unedited and sharpened one word, the session's
loosened one skill per mechanism to one owner per skill — what each one forced is in the
evidence; the other seven left no account there — and
<straw-dog question="q-g6624x">the rest of the corpus meets it at once</straw-dog>.

## What retires this

A tree that can derive a mechanism's parts and moments from itself, making a doc that asserts them
a second home for what the code already says. Until then, declaration is the only way the claim
exists at all. Retirement removes the parts above and this directory; its entry point is its
skill's description, so retracting the mechanism takes it with the skill.

## What would show it working, graded by someone who did not build it

The next mechanism declared — `/maintain` — either passes
this check unedited, or the check has to change to admit it. Which of those happens is the shape's
first real test, and the session that runs it is not this one.

A declaration hand-fixed until the check went quiet is this mechanism failing, and reads
identically to success in the check's own output. The grader is whoever declares the second
mechanism: they answer whether the shape fitted something it was not written against, or whether
the second subject had to be bent to fit the first.
