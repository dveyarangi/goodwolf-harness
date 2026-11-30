# Evidence of q-c2qp5n

- **record of** what happened

## Why it is open, the user, 2026-10-25

The evaluating agent in xuanxue-cabinet, whose first principle is that a rule with no mechanism
enforcing it does not work, objected that the harness checks its own records, not the code, and
only when the agent runs it — document discipline where gates stand, a step back
([objection 8](../../research/meeting-run4-objections.md)). The user closed it by building, as
decision 9 of
[q-yyr5br](../q-yyr5br-what-turned-the-evaluating-agent-against-installing-and-what-answers-each-objection.md):
the harness's checks run without the agent, at commit and in the project's CI, beside the
project's gates and never in their place.

## Facts gathered, 2026-10-25

**What runs today, and where.** The checks run only when an agent runs the verification set. This
tree has no `pre-commit` hook and no CI. Five recipients on this machine hold core: none has a Git
hook, none runs a harness check in CI, and each names the checks by hand in its own L3, every list
different — three checks in one, `harness.py . --check` in another, a project script beside them in
a third. The install writes that list: the record checks `tickets.py`, `questions.py`, `edges.py`,
`product.py`, `maintain.py`, and core's own `mechanisms.py`, `inject_rules.py` only for a project
that means to change the harness; `sessions.py` is in none of the lists.

**xuanxue-cabinet.** No Git hook at all; its gates are CI's — `.github/workflows/ci.yml`, a job
`checks` of Node scripts beside typecheck, coverage ratchets and the build.

**How long.** The eight checks of this tree's L3, through the interpreter the links step recorded,
with ten sessions running on an eight-core machine: 11.5 s one after another, 16 s through `uv`;
2.6 s side by side. The six record checks side by side: 2.3 s.

**What a Git hook meets.** `.git/hooks` is not tracked, so a hook is written per clone; the one
per-clone step is `harness.py . --links`, which already records the interpreter in the Git
directory, because a bare `python` may be the Windows Store stub — it is on this machine. A tool
that owns the hooks — husky, lefthook, pre-commit — sets `core.hooksPath` or writes the same file.
A `pre-commit` hook runs on the working tree, not the index: in a checkout several sessions share,
another session's unstaged write is read by this commit's check.

**Which Python a runner needs.** The scripts take the standard library alone, so a CI job needs
only an interpreter beside the project's own toolchain — one `actions/setup-python` step in a Node
job. Core states no lowest version: run through Python 3.12.13, the system Python of Ubuntu
24.04, every check passes but `inject_rules.py`, which calls `PurePosixPath.full_match`, new in
3.13 (`inject_rules.py:771`). Since 35a9a16c no script calls it, and the suite and the checks pass
on 3.12.13 *(the keeper, 2026-11-20, on the person's word)*.

**Where it touches the guard.**
[q-5jcptm](../q-5jcptm-which-skill-must-be-read-before-a-file-is-edited-or-a-rule-proposed-and-how-does-the-host-refuse-the.md)'s
decision 5 holds the agent's `git commit` by a host hook while a staged file's skill is not
loaded, and leaves to its build whether Git's own `pre-commit` is wired for a commit made outside
any agent. This question wires that `pre-commit`; the two meet at the commit and test different
things — the guard whether a skill is loaded, this whether the records agree.

**What a hook sees of the commit.** Git keeps no record of who staged a file, but a commit
named by paths, `git commit -- <file>…` as S5 has every session make it, builds a temporary index
of `HEAD` and those paths and hands the hook that index in `GIT_INDEX_FILE`: `git diff --cached
--name-only` in the hook lists this commit's files alone, though another session has staged
others in the shared index — tried 2026-10-26 in a scratch repository, a file staged beside the
named one absent from the hook's list and still staged after. A bare `git commit` takes the
shared index whole.

**On Windows.** Git for Windows runs a hook under its own `sh` whatever shell started the commit:
a `#!/bin/sh` hook written with no executable bit, committed from Windows PowerShell, ran under
`MINGW64_NT`, tried 2026-10-26 — the same ground the host hooks' `hook.sh` already stands on. The
tree checks text out LF whatever the clone's `core.autocrlf` (`.gitattributes`), so a tracked
launcher arrives runnable; the interpreter is the one `--links` records, a bare `python` being the
Store stub here.

**What each check reads beyond its own records.** `tickets.py`, `product.py` and `mechanisms.py`
read the question store; `questions.py` reads the session rows; `maintain.py` reads core's shape
through `mechanisms.py` and `inject_rules.py`.

## Impact of the split, 2026-10-26

The draft split, under a parent **01-0010.0240** whose end-state is this `Where it stands`:
**.0010**, a tracer — in this tree a commit carrying a broken record of the method is refused and
names it, a commit of code starts no interpreter, a finding in a file the commit does not carry is
a warning: the launcher, the map of what each check reads, decision 2's rule, and `--links`
writing the one-line hook; **.0020**, this tree's CI runs every check on each push and pull
request through core's workflow file; **.0030**, an install wires both in a recipient — the hook
unasked and told, the workflow file on the fourth ask, the line and its place beside a standing
hook.

### Impact

Must change: `harness.py`'s link step, which writes the hook beside the interpreter record, and
its install, which asks and writes the workflow file; a new launcher and the workflow file as
core's parts, declared in the harness mechanism's doc under *Install adds, uninstall removes*
with its first-line claim, as the shape check holds; a lowest Python core states —
`inject_rules.py`'s `PurePosixPath.full_match`, which held the checks above 3.12, gone since 35a9a16c; the
harness skill's install asks and *What the person hears*; this tree's own `.github/workflows/`.
Must verify: `test_harness.py`'s link and install tests; that the host hooks' `hook.sh` and the
interpreter record are untouched; that every check's report names the file of each diagnostic —
`questions`, `sessions`, `tickets`, `edges`, `product` carry `record` on each; `mechanisms`,
`inject_rules` and `maintain` are to be read at the plan.

### Hidden edges

- **A diagnostic with no file.** Decision 2 reads the file of each finding; a check that reports
  one without a file can only fail the commit or pass it blind. The launcher fails on it, and the
  plan reads each check's report for it.
- **The origin has no `harness.py --check`.** Core's own repository is never installed into, so
  this tree's CI runs eight; the ninth is a recipient's.
- **Removal.** [01-0010.0200](../../tickets/01-0010.0200-a-project-can-remove-the-harness.md), Ready,
  removes what the install made; the hook and the workflow file join that list.
- **The guard's commit check.** [01-0010.0125](../../tickets/01-0010.0125-the-host-blocks-what-a-rule-forbids.md)'s
  decision 5 refuses the agent's `git commit` before it runs while a staged file's skill is not
  loaded; the hook refuses after Git starts it while a record it carries is broken. Two refusals at
  one commit, each naming its own reason; neither waits on the other.
- **The meeting's report.** In a tree with a method the report made before writing lists the hook
  and the file — [01-0010.0150.0010](../../tickets/01-0010.0150.0010-the-harness-reads-a-tree-with-a-method-and-reports.md),
  In progress in another session, told 2026-10-26.
- **Rollout here.** The hook lands in this clone at its next `--links`, and every running session
  commits through it from then: a false red stops all of them, which decision 2 is for.

### Leave alone

The host hooks and their merge; the checks' own rules, which this work runs and never changes;
the project's own hooks and workflow files.

### Recommendation

Proceed with the split. The tracer is narrow and lands where the need is sharpest — this tree has
no gate before its shared main — and the install slice is the one a person must see, so it is the
one HITL.
