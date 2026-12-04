# q-z6agzf Where does a project's verification set live, and what shape does it take?

- **record of** what it intends to become
- **part of** q-t3p7na
- **state** open
- **realizes** A20 "The project's checks, guarded"
- **rung** development: load-bearing, self-improvement: a rule
- **lean** 2026-10-14, the user: the rule names the file that holds the project's checks, never the checks; where it is installed still open
- **opened** 2026-10-07T06:52:48Z
- **struck** 1, last 2026-10-14T15:48Z

## Where it stands

The verification set — a project's typechecker, its tests and every command required of landed
work — is run by `/implement`, `/verify` and `/maintain`. The question is where it lives, what shape
it takes, and how it follows the project's environment once tools are set up.

Agreed:
- The set lives in the project's local rules file and in no document, installed into the skills
  that run it *(the align of 2026-10-07 on [q-t3p7na](q-t3p7na-is-a-projects-environment-its-toolchain-its-checks-its-pipeline-a-mechanism-of-the-method-and-what-does.md); built by [01-0010.0170 arrival-becomes-a-sequence](../tickets/done/01-0010.0170-arrival-becomes-a-sequence.md))*; in this
  tree it is L3, wrapped as a straw dog on this question.
- The verification-set rule names the file that holds the checks, never the checks *(the user,
  2026-10-14, decision 1)*; `/verify`'s *The verification set* names the local rules file.
- In this tree, the checks always, the tests when a file that is not markdown changed *(L3, the
  user, 2026-10-11)*.

Proposed only, in the reading of open questions of 2026-11-25: whoever sets up the tools writes the
set into the local rules file, so it follows the environment.

Open: the set's shape and where its rule is installed; how the set follows the environment —
`/devops` writes its decisions to `docs/cicd.md` and leaves the set untouched, so the tests it adds
run at neither `/implement` nor `/verify` (merged from [q-jlygd6](q-jlygd6-how-does-a-projects-verification-set-follow-its-environment-once-one-is-set-up.md), the user, 2026-11-25;
evidence: *Carried from q-jlygd6 — 2026-11-25*); how long the set may take, its child
[q-o7qgmw](q-o7qgmw-how-long-may-the-verification-set-take-and-what-keeps-it-within-that.md).

Next: an align on the set's shape and who writes it, beside the open parts of [q-t3p7na](q-t3p7na-is-a-projects-environment-its-toolchain-its-checks-its-pipeline-a-mechanism-of-the-method-and-what-does.md); the
question stands at load-bearing, so it waits on the person.

## Decisions

1. The verification-set rule names the file that holds the project's checks, never the checks
   *(the user, 2026-10-14)*.

Evidence: [q-z6agzf](evidence/q-z6agzf.md)
