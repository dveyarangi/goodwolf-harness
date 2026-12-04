# q-mpk3bc Does this tree's CI run every check on each push and pull request?

- **record of** what it intends to become
- **part of** q-c2qp5n
- **state** open
- **owner** [01-0010.0240.0020 this-trees-ci-runs-every-check](../tickets/01-0010.0240.0020-this-trees-ci-runs-every-check.md)
- **rung** development: load-bearing, self-improvement: the method
- **opened** 2026-10-29T18:04:49Z
- **struck** 1, last 2026-10-29T23:51Z

## Where it stands

This tree's checks run at commit, through the pre-commit launcher, and nothing runs them on a push
or a pull request: a record broken past a commit, or one read clean on the disk and broken in the
index, reaches main unseen.

Agreed under
[q-c2qp5n](q-c2qp5n-how-do-the-harnesss-checks-run-without-the-agent-at-push-and-in-the-projects-ci-beside-its-own-gates.md)
*(the user, 2026-10-26)*: CI runs every check on every run, never a subset by what changed, since a
wrong map would skip a check in silence (decision 1) — at the origin eight, `harness.py --check`
having no installed copy here to compare; CI takes a workflow file of core's own,
`.github/workflows/goodwolf.yml`, beside any workflow of the project's and touching none, shipped
with core (decision 5). Narrowed *(the agent's wording, agreed by the person, 2026-11-22)*: once
[01-0010.0250.0110 the-questions-live-on-a-branch-of-their-own](../tickets/01-0010.0250.0110-the-questions-live-on-a-branch-of-their-own.md)
lands, CI reads the questions from the fetched store branch.

Open, the plan's: which Python the runner sets up, the checks running on 3.12 and up.

Nothing is built: no workflow file stands in the tree. The ticket,
[01-0010.0240.0020 this-trees-ci-runs-every-check](../tickets/01-0010.0240.0020-this-trees-ci-runs-every-check.md),
is Ready since 2026-11-20; a recipient's CI is its sibling `.0030`'s.

Next: the ticket planned and built, a pull request carrying a broken record seen red by someone who
did not build it; nothing waits on the person.
