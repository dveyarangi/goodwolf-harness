# q-mpk3bc Does this tree's CI run every check on each push and pull request?

- **record of** what it intends to become
- **part of** q-c2qp5n
- **state** open
- **owner** [01-0010.0240.0020 this-trees-ci-runs-every-check](../tickets/01-0010.0240.0020-this-trees-ci-runs-every-check.md)
- **rung** development: load-bearing, self-improvement: the method
- **asks** the person, 2026-12-09
- **opened** 2026-10-29T18:04:49Z
- **struck** 2, last 2026-12-09T01:18Z

## Where it stands

Agreed under
[q-c2qp5n](q-c2qp5n-how-do-the-harnesss-checks-run-without-the-agent-at-push-and-in-the-projects-ci-beside-its-own-gates.md)
*(the user, 2026-10-26)*: CI runs every check on every run, never a subset by what changed, since a
wrong map would skip a check in silence (decision 1) — at the origin eight, `harness.py --check`
having no installed copy here to compare; CI takes a workflow file of core's own,
`.github/workflows/goodwolf.yml`, beside any workflow of the project's and touching none, written
by the install, this tree taking the same file (decision 5). Narrowed *(the agent's wording, agreed
by the person, 2026-11-22)*: once
[01-0010.0250.0110 the-questions-live-on-a-branch-of-their-own](../tickets/01-0010.0250.0110-the-questions-live-on-a-branch-of-their-own.md)
lands, CI reads the questions from the fetched store branch.

Built 2026-12-09 by
[01-0010.0240.0020 this-trees-ci-runs-every-check](../tickets/01-0010.0240.0020-this-trees-ci-runs-every-check.md),
its plan judged by a fresh subagent: the file's source is core's, under the harness skill's shelf,
and this tree's copy is checked byte for byte against it; Python 3.13; the eight read from the list
the pre-push hook runs, each run, every finding named (evidence: *Impact and local proof of the
plan — 2026-12-09*). The harness, product and mechanism-shape docs, read the night after by a
reader who wrote none of it as claiming more than the run does, say since 65752149 what it runs:
the push's checks without the reading of what is the person's own, and the copy held to its source;
the sessions keeping the other mechanisms' docs were sent the same reader line.

Asks the person: the ticket's second criterion, a pull request carrying a broken record seen red.
The pre-push hook refuses such a branch before it reaches the remote, so seeing it takes either
(a) a throwaway branch pushed once with the hook skipped, `--no-verify`, and a pull request opened
from it, closed and the branch deleted after; or (b) a fork with no hook, under another GitHub account, whose first run waits for
the maintainer's approval. Either way the closed pull request stays in the public repository's
list. Recommended: (a), the branch named for the test and removed within the
hour; skipping a hook is the person's to allow.

Next: the person's word on the red run; then the judge's observation and `/verify`.

Evidence: [q-mpk3bc](evidence/q-mpk3bc.md)
