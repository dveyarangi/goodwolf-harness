# Evidence of q-wjv4mi

- **record of** what happened

## What a recipient's sessions show, 2026-11-27

Round 5 of [the audit of the harness in DriftSense](../../research/harness-in-driftsense-audit.md),
told to the keeper, counted there by hash and never printed. Over three days of that tree's
sessions in Claude Code, values shaped like a secret reached a session's context in 9 sessions of
23. Tool calls that read a file holding secrets came to 77, more than half of them on one
settings file the product's own code is built around; 163 more named such a file only in a
search.

What it bears on here:

- The print is common, not rare, where the secrets still stand in files.
- The file most read is one an agent has ordinary reason to read, so the refusal will be met
  often, and the reader of
  [01-0120.0020 an-agent-reads-a-listed-file-without-its-values](../../tickets/01-0120.0020-an-agent-reads-a-listed-file-without-its-values.md)
  is what makes the refusal livable there.
- A search for text that mentions a listed file is told apart from a search of the file: the
  first passes, the second is refused — as the script stands.

## What the live check saw, 2026-11-29

Stage 5, run in a recipient's tree by its own harness session, which did not build it, on a decoy
of invented values; what was seen, call by call, is in
[Claude Code's sidecar](../../edge/hosts/claude-code.md), **Call refusal**. Every call that named
the decoy was refused, a search over its folder printed nothing of it, a read of another file
passed.

Two things it left with the person. The first is decided, decision 4; the Contract's pending
mark at the edge stands until the second is:

- **A helper's own call was not seen**, a second time: the host's classifier of the permission
  mode refused the request to start one, and it was not repeated. The ticket's criterion asks for
  it observed live; the host's documentation says its call before a tool fires for a helper's
  calls.
- **At a read or a change the agent does not read why.** Where the host's rule and the hook both
  stand, the rule answers `Read`, `Edit` and `Write` first, in the host's own words, which name
  neither the list nor what to do; the hook's reason is shown at a search by path and in a shell.
  The edge promises that the agent reads why. Four more places state flatly that the agent
  reads the reason, and the person's decision rewrites or leaves each:
  `.agents/skills/harness/SKILL.md`, "and the agent reads why";
  `.agents/mechanisms/harness/harness.md`, its *produces* bullet, "read by the agent whose call
  it was, with its reason"; `.agents/scripts/gw/before_tool.py`, its docstring, "a reason the
  agent reads"; the edge's own check of a host, **Call refusal** under *Extending*, "and the
  agent reads why". Each is bound to this question as a straw dog.

What it cost: 1.4 to 1.7 s a call through the wrapper, about a second of it the wrapper's own
process starts, paid by every tool call while a list stands. Cut the same day: the wrapper reads
the clone's record with no process started, 1.40 s a call before and 0.89 s after on the
builder's machine.

Met beside it, at the update: the shape gate failed on a row of the questions mechanism's doc
that names a record a recipient holds only once its person orders the work, so the update read
`arrived: false` — mended in that doc the same day by the session that holds it; and no test
installed the real core into an empty tree and read its gates, which one now does, finding at
once that a first install does not arrive either
([q-dvsn25](../q-dvsn25-does-a-first-install-arrive-while-two-mechanisms-rely-on-the-local-file-it-has-not-written-yet.md)).
A plain clone of the repository
into a deep folder on Windows failed on two paths under `docs/cases/` as too long; the installer,
which checks nothing out, did not.

## The judge's pass, 2026-11-30

`/verify` by a judge that did not build it, at a0aebf0f: does not pass. Mended the same day, each
below the dial:

- **A path through `..` passed the hook**, against the plan's *What "names" means*.
  `before_tool.py` resolves `.` and `..` by the text alone; held by a test. A line of the list
  that leaves the tree is compared the same way, and nothing is promised of it
  ([q-m743ob](../q-m743ob-can-the-list-of-closed-files-name-a-file-outside-the-tree-in-a-repository-beside-it-that-a-session.md)).
- **The refusal where the script fails named no step**, against the ticket's criterion. The
  wrapper's text names `harness.py . --check`, and both of its refusals `py -3` for Windows; held
  by tests.
- **No test merged the shelf the origin ships.** One does now, in the class that installs the
  origin's core into an empty tree.
- **The plan against what ran.** Stage 5 ran in the desktop app under one permission mode: the
  terminal and a call under the mode that skips permission prompts were not seen, and the plan
  and the sidecar say so. The installer's switch is a list with a line.
- **The flat statements that the agent reads why** are bound to this question as straw dogs, and
  the refusal where the check cannot decide has an invariant of its own at the edge.

The full suite failed twice in one run at a0aebf0f, on the installer's real path — `TheRealPath`
and `TheSourceARecipientHolds` — while another session's commit landed mid-run; both passed
alone, and the whole suite passed with the mends, 1353 tests, other sessions' commits landing in
that run too. The cause is not established.

Left with the person: the names the plan calls not yet theirs.

## The judge's second pass, 2026-11-30

The same judge, at cbaf7c73, on the two commits that answered its first report: passes with
findings, nothing in them blocking the close, which waits on the person's decision of the reason
at a read or a change. The ticket's criteria on the check that cannot run, the wiring, the
report's notes and the edge's promise are met and ticked; its verification is not.

Its notes, each given a home:

- The step the fault's refusal names tells whether the copy is whole, and would report nothing
  wrong for the one fault met so far, a payload the script cannot read — written in the evidence
  of [q-hqk736](../q-hqk736-does-a-check-of-closed-files-that-refuses-every-call-when-it-cannot-run-stop-work-often-enough-to-be.md).
- The suite's two failures in one run are not explained:
  [q-wfwma6](../q-wfwma6-what-made-two-tests-of-the-installers-real-path-fail-once-in-a-full-run-each-passing-alone.md).
- A line of the list that leaves the tree is now matched at a path field, and the installer
  would write the host's rule for it; nothing is promised of it
  ([q-m743ob](../q-m743ob-can-the-list-of-closed-files-name-a-file-outside-the-tree-in-a-repository-beside-it-that-a-session.md)).
- A search over a folder with a plain `glob` naming the file passes the hook, as the plan words
  it, and the host's rule alone holds it; no fixture updates from a previous ref that lacks the
  shelf.

The four ticked boxes went to main in another session's commit, ecf4d7ce, whose paths were
picked by a pattern; the lines stand as written
([the register](../../rule-failures.md), *A directory-wide add committed another session's work
in progress*).

## The judge's third pass, 2026-11-30

The same judge, on the two commits that landed decisions 5 and 6, with a full run of the suite
at the second of them, 1354 tests: passes, the ticket's verification met. Every place that spoke
of what the agent reads at a refusal says decision 5, and the sidecar contradicts none; the test
of a line that leaves the tree proves decision 6 and claims nothing of the host's rule.

Mended with the close: one flat line of the plan on what the host shows the agent, and the third
name, the shelf's place, missing from this entry.

Left under [q-m743ob](../q-m743ob-can-the-list-of-closed-files-name-a-file-outside-the-tree-in-a-repository-beside-it-that-a-session.md): decision 6 stands in the plan, this entry and a `TODO`
only — the skill and the mechanism's doc say nothing of a line that leaves the tree, and the
installer's report says without a qualifier that the host's rule keeps a listed file out of a
search, where that rule is unseen for such a line.
