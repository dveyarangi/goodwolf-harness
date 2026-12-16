# q-mpk3bc — evidence

## Impact and local proof of the plan — 2026-12-09

**Impact.** The change adds one file of core's, its source under the harness skill's shelf and its
copy where GitHub reads workflows, and three rows of the harness doc; `harness.py` is unchanged and
the checks are run as they stand. What it touches beyond the tree: every push and pull request to
the repository starts a run, and a red run is seen by whoever reads the repository. What depends on
it: [01-0010.0240.0030 an-install-wires-the-checks](../../tickets/01-0010.0240.0030-an-install-wires-the-checks.md)
writes the same source into a recipient on its yes. Not load-bearing beyond q-c2qp5n's decisions
1, 5 and 6, which it carries out.

**A fresh judge's pass** over the first RFC (a subagent that did not write it) found the part's
path declared where a recipient that answers *only at commit* has no file, which the shape check
would fail in every such tree; the source moved into core, beside the hooks' shelf. It also found a
loop over a failed import that would stay green, and Python 3.12 against decision 5's 3.13. The RFC
was amended for each.

**Local proof**, a clone of depth one at 85f2aef with the change laid over it, the run's two steps
under `bash -e` and Python 3.12 (3.13 is not on this machine offline; the hosted run proves it):

- the tree as it is: both steps exit 0;
- a ticket's `Status` bullet removed: non-zero, `failed: tickets`, the finding *the header has no
  Status bullet*;
- that and a question's state made `wobbly`: non-zero, `failed: questions tickets`, each finding
  named;
- `harness.py` made to exit at import: non-zero before any check runs;
- the copy edited by one line: non-zero, *.github/workflows/goodwolf.yml differs from core's
  source*.

Two clones of depth one the same night each met a finding on main within minutes of its commit —
`mechanisms.py` at 037901f9, `tickets.py` on a ticket's plan bullet — both mended by their
sessions.

## A pull request seen red — 2026-12-16

On the person's word the same day — «хорошо, если считаешь нужным», to a throwaway branch pushed
once with the hook skipped. One question's parent was changed to `q-zzzzzz` on a branch of its own,
in a worktree outside the shared checkout. A plain push was refused by the pre-push hook, naming the
record; the push with `--no-verify` went, and
[pull request 11](https://github.com/dveyarangi/goodwolf-harness/pull/11) was opened from it,
closed unmerged and its branch deleted within minutes.

A fresh subagent that built none of it was given the criterion and the pull request's number. What
it saw:

- **Met.** The run of event `pull_request`, 49787086248, failed at the step *every check*; its log
  names the record, line 4, "part of is `q-zzzzzz`, not one id", and ends `failed: questions`. It
  checked out the merge of the branch into main, not the branch head.
- The seven checks after the failing one ran and printed their output; the workflow file was the
  same on main, the branch and the merge. Main's run at the same base, 49779038202, was green on the
  same eight.
- What weakens it, in its account: the parent was malformed and not a well-formed id that no entry
  holds, so that check was not the one seen to fire — the pull request's text had said otherwise and
  was corrected; the finding stands only inside the check's group in the log, the run's annotation
  naming the failed check alone; one kind of break in one of eight checks was tried on GitHub, the
  others in the local proof above; main has no branch protection, so a red run blocks no merge,
  which the ticket leaves to the project's own setting.
