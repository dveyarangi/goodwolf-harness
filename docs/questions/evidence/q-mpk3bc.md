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
