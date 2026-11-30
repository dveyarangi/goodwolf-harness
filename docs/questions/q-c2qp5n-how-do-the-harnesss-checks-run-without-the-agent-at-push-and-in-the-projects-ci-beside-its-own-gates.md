# q-c2qp5n How do the harness's checks run without the agent — at push and in the project's CI, beside its own gates?

- **record of** what it intends to become
- **part of** q-t3p7na
- **state** open
- **owner** [01-0010.0240](../tickets/01-0010.0240-the-checks-run-without-the-agent.md)
- **rung** development: load-bearing, self-improvement: the method
- **lean** the user, 2026-10-29: Where it stands accepted 2026-10-26; the hook at pre-push (7), the push checked in a copy of what it sends, all eight on a push of the method's files (8), the hook written only inside the project (9); all nine in CI, a workflow file of core's own, the hook told and the file asked at install; narrowed 2026-11-22 by q-7ebz2f decision 19, the agent's wording agreed to by the person: from 01-0010.0250.0110 on no code push carries the store and the code's push reads only its own references into it
- **opened** 2026-10-25T21:00:48Z
- **struck** 1, last 2026-10-29T23:50Z

## Where it stands

The harness's checks run without an agent: at push, through a Git hook, and in the project's CI,
through a workflow of core's own — beside the project's gates, never in their place, and over the
records the method keeps in the tree, never the project's code.

**Which checks.** Nine: `questions.py`, `sessions.py`, `tickets.py`, `product.py`, `edges.py`,
`maintain.py`, `inject_rules.py`, `mechanisms.py` and `harness.py <tree> --check`. A push whose
commits carry a file under the method's roots — `docs/`, `.agents/`, the entry file, its host stub
and the local rules file — runs the eight local checks; a push that carries none runs nothing;
`harness.py --check` clones the source and runs in CI alone. In CI all nine run on every run. So
it holds until the store leaves the code's branches with
[01-0010.0250.0110](../tickets/01-0010.0250.0110-the-questions-live-on-a-branch-of-their-own.md);
from then on no code push carries the store, and CI reads the questions from the fetched store
branch (1, as narrowed 2026-11-22). The
roots stand in the launcher until each mechanism's table of its records, decided in
[q-5jcptm](q-5jcptm-which-skill-must-be-read-before-a-file-is-edited-or-a-rule-proposed-and-how-does-the-host-refuse-the.md)'s
decision 2, carries them. Core's tests stay with the tree that develops the harness.

**At push.** A launcher core tracks matches the paths the pushed commits carry in the shell — a
push of code starts no interpreter and pays only the listing of its files — and otherwise checks
out what the push sends into a temporary copy, runs the checks there side by side and removes the
copy, about 6.5 s here with ten sessions running, holding no lock another session's `git add` or
`git commit` waits on. Any finding in the copy refuses the push: what is checked is what is sent,
and no other session's unfinished write is in it. From 01-0010.0250.0110 on the store's entries
are not among what the copy holds: the store's own push needs no check, a broken entry being
refused before its commit, and the code's push reads only the code's own references into the
store, against the committed `gw/questions` branch (8, as narrowed 2026-11-22). A refused push leaves its commits in the clone,
mended by the next. `harness.py . --links` writes the clone's one-line
`pre-push` where Git names it, only inside the project — its Git directory, or a hooks folder of its
own work tree — and only where none or core's stands; beside another hook, in husky's folder, or
where Git names a folder outside the project, it writes nothing and gives the line and its place.

**In CI.** Where the project runs GitHub Actions, `.github/workflows/goodwolf.yml` — checkout,
Python 3.13, the nine checks — a check of its own on every pull request, required or not by the
project's branch setting, none of the project's workflow files touched. Elsewhere the step is a
line in the report. This tree takes the same file.

**At install.** The hook is written unasked, and the person told in one sentence among what the
install spares them that a push carrying a broken record of the method stops and names it, pushes
of code untouched. The workflow file is a fourth ask — checked in CI as well, beside their own
checks, or only at push from this computer — the first proposed, the file written only on it.

**Left to the build**, none of it a decision of this question: whether a recipient's verification
set names the launcher in place of its own list of checks; the lowest Python core states —
since 35a9a16c no script calls `PurePosixPath.full_match`, and the checks pass on 3.12; and, in a tree with a method, the report made before anything is
written listing the hook and the workflow file, the work of
[q-d73veg](q-d73veg-how-does-the-install-read-a-tree-with-a-method-and-report-what-goodwolf-would-change-there-before.md).

## Decisions

1. **The nine checks, each run when a file it reads changed** *(the user, 2026-10-26)*: the six
   record checks — `questions.py`, `sessions.py`, `tickets.py`, `product.py`, `edges.py`,
   `maintain.py` — `inject_rules.py`, `mechanisms.py` and `harness.py <tree> --check`. At commit a
   check runs only when a staged file is one it reads, its own records or another's; a commit
   that touches no file a check reads runs none, so a recipient's code-only commit pays nothing.
   In CI all nine run on every run, since a wrong map of what a check reads would skip it in
   silence and CI is the last gate. `harness.py --check` clones the source and needs the network,
   so it runs in CI alone. The map of what each check reads stands in the runner until each
   mechanism's table of its records, decided in
   [q-5jcptm](q-5jcptm-which-skill-must-be-read-before-a-file-is-edited-or-a-rule-proposed-and-how-does-the-host-refuse-the.md)'s
   decision 2, can carry it. The tests stay with the tree that develops the harness. Not: the
   install's list today, the record checks alone with core's own two only in a tree that changes
   the harness — a recipient's edited core and its rules edited and not re-installed would then go
   unseen; nor every check at every commit — 2.6 s side by side, paid on each code-only commit for
   records it did not touch. *2026-11-22, narrowed by
   [q-7ebz2f](q-7ebz2f-how-do-sessions-on-separate-branches-share-one-question-store-and-one-registry-of-sessions.md)
   decision 19 (option (b) of
   [q-4jh6qr](q-4jh6qr-what-do-the-store-decisions-derived-anew-on-2026-11-09-leave-unsaid-of-the-earlier-decisions-they-meet.md)
   item 5; the agent's wording, agreed to by the person, "по правкам согласен"):* what stood here — all nine in CI on every run, the questions among them
   read from the tree — holds until the store leaves the code's branches with 01-0010.0250.0110; from then on no code push carries the
   store; a broken entry is refused before its commit, so the store's push needs no check; the
   code's pre-push check reads only the code's own references into the store, against the committed
   `gw/questions` branch. CI then reads the questions from the fetched store branch
   (q-7ebz2f decision 13). That the push check reads the branch as committed is the plan of
   01-0010.0250.0110's; until 2026-11-24 this note also credited the person with CI's reading
   applying to recipients only, which was never put to them.
2. **At commit the checks read the working tree, and the commit fails only on a finding in a file
   it carries** *(the user, 2026-10-26)*: the files of the commit are read from the index the hook
   is handed, so a commit named by paths fails on its own files alone; a finding in any other file
   — another session's write half done — is printed as a warning and holds nothing. What a
   commit's file reads clean on the disk and broken in the index passes, and CI, which checks the
   commit itself, catches it. Not: the working tree with every finding failing — in this tree's
   shared checkout the question and ticket checks failed twice in an hour on other sessions'
   writes and passed a minute later, and an agent may not skip a hook; nor the index exported and
   checked apart — 2.8 s to export 1716 files, and every check reads the tree through
   `git ls-files`, which fails outside a repository; nor stashing what is unstaged around the
   check — it touches the shared checkout, other sessions' work.
3. **The checks run at commit, and a commit of code pays nothing for them** *(the user,
   2026-10-26)*: a commit that carries no file a check reads costs only the listing of its files,
   the paths matched by the shell with no interpreter started; a commit of records runs the checks
   it wakes side by side, measured 2026-10-26 with ten sessions running at up to 3 s for a question.
   Where the commit of records runs longer when the slice is verified, what a commit wakes is
   narrowed first. The commit is the only gate before the shared main in a tree that pushes each
   commit as it lands and has no CI, this one; where a project has CI, the author hears the finding
   in the work, not from a red run after it. Not: CI alone — here it would see the broken record
   once it stands on main, and elsewhere it waits on someone reading the red run.
4. **The hook is one line written per clone, calling a launcher core tracks** *(the user,
   2026-10-26)*: the launcher — the paths matched in the shell, the woken checks run, decision 2's
   rule — is a tracked file of core and moves with it; `harness.py . --links` writes the clone's
   `pre-commit` where Git names it, `git rev-parse --git-path hooks/pre-commit`, so a
   `core.hooksPath` is honoured, and only where none stands or the one standing is core's. Where
   another hook stands it is left untouched, and the report gives the one line and where it goes —
   `.husky/pre-commit`, `lefthook.yml`, `.pre-commit-config.yaml` — for the person, or the agent on
   their word, to add: the project's own stays where it is and core's stands beside it, as the
   host hooks' merge already holds, the line given because a hook file cannot be merged. Not:
   renaming the standing hook and calling it from core's — husky and lefthook rewrite their file
   at their next install and the chain breaks in silence; nor a `core.hooksPath` of core's — it
   turns husky off, standing in the place of the project's gates.
5. **CI takes a workflow file of core's own, beside the project's** *(the user, 2026-10-26)*: where
   the project runs GitHub Actions, the install writes `.github/workflows/goodwolf.yml` — checkout,
   Python 3.13 set up, the nine checks — and touches none of the project's own workflow files;
   the run stands in a pull request as a check of its own beside the project's, and whether it is
   required is the project's branch setting. A CI that is not GitHub's gets the step as a line in
   the report. This tree takes the same file, its own main the first live case. Not: the step as a
   line in the report alone — never added, it leaves the checks waiting on someone, objection 8
   again; nor a step inside the project's `ci.yml` — editing its gates, where its own `changes` job
   could skip the step and its edits break it.
6. **At install the hook is told and the workflow file asked** *(the user, 2026-10-26)*: the hook
   is local to the clone and fails only on a record of the method the commit carries, of a kind
   with the host hooks the install writes unasked; it is written without a question, and the
   person told in one sentence among what the install spares them that a commit carrying a broken
   record of the method stops and names it, commits of code untouched, so the first refusal does
   not surprise them. The workflow file is a new check on every pull request, seen by the whole
   team, and is the install's fourth ask, numbered and in their terms — *1. checked in CI as well,
   beside your own checks, a check of its own on every pull request; 2. only at commit, on this
   computer* — the first proposed, the file written only on it. Not: both unasked — the file
   changes the project's gates, which reaches outside the clone; nor both asked — the hook touches
   only what the method keeps, and one more ask is paid by every install.
7. **The hook is Git's `pre-push`, not its `pre-commit`** *(the user, 2026-10-29)*, on new
   evidence: Git holds the shared index's lock while `pre-commit` runs, and another session's
   `git add` fails for as long as it lasts — found by the RFC's validation and tried 2026-10-29 in a
   scratch repository, where `pre-commit` saw `.git/index.lock` held and `pre-push` saw none, a
   `git add` beside it going through. In a checkout ten sessions share, each commit of records would
   break every other session's adds and commits for its 3 s. `pre-push` is handed the refs it
   pushes on its standard input, so what the push carries is read from them. Here every commit is
   pushed as it lands, so a broken record still never reaches the shared main; a refused push
   leaves its commits in the clone, mended by the next commit. Decisions 2, 3, 4 and 6 read *push*
   for *commit* from this day; their reasons stand. Not: the commit hook with its 3 s accepted —
   every running session's adds and commits fail meanwhile; nor only the quick checks at commit —
   the lock is held for whatever runs, and the slow ones are where records break. *Opened for one
   hook, the person, 2026-11-24 — "хук pre-commit принимаю" — told its cost, the lock held about
   0.09 s longer at a commit naming its paths: a `pre-commit` on trial in this tree's clone alone,
   stopping an agent's commit that names no paths (S5), no check of the records in it.*
8. **The push is checked in a copy of what it sends, all eight checks on a push of the method's
   files** *(the user, 2026-10-29)*, on new evidence from the RFC's second validation and from this
   session's own push: the checks read the working tree, and what a push sends is not the working
   tree — `0c1a4f54` left out a citation repair its own rename had written on disk, main's ticket
   check failed on the committed tree, and every check on the working tree passed; found by
   checking the commit in a temporary worktree, mended in `03caafe1` and `bbb96ab7`. A copy holds
   exactly what is sent and none of another session's unfinished writes, so every finding is the
   push's: decision 2's rule — the working tree read, a finding outside the commit a warning —
   gives way, and with it the placement of findings that name no file. The checks also read past
   any fixed roots — a decided answer's links into any file, every `.md` for installed blocks —
   so a map of each check's reads cannot be made true, and the eight run on any push of the
   method's files: side by side a push costs its slowest check whatever runs, and with no lock
   held a woken check costs a processor, not a session's time. Decision 1 reads so from this day;
   its reason — a push of code pays nothing — stands. Measured 2026-10-29 in a clone of this tree:
   the copy made in about 2 s, the eight checks in 3.4 s, the copy removed in 1 s, a `git add`
   beside it going through. Not: the working tree with findings placed by file — another session's
   half-written record and a carried file mended on disk but not in the commit both judged
   wrongly; nor a per-check map — the reads it would have to hold are open-ended. *2026-11-22,
   narrowed by
   [q-7ebz2f](q-7ebz2f-how-do-sessions-on-separate-branches-share-one-question-store-and-one-registry-of-sessions.md)
   decision 19 (option (b) of
   [q-4jh6qr](q-4jh6qr-what-do-the-store-decisions-derived-anew-on-2026-11-09-leave-unsaid-of-the-earlier-decisions-they-meet.md)
   item 5; the agent's wording, agreed to by the person, "по правкам согласен"):* what stood here — the push checked in a copy of what it sends, the
   store's entries among it — holds until the store leaves the code's branches with 01-0010.0250.0110; from then on no code push
   carries the store, and the store's own push needs no check, a broken entry being refused
   before its commit; the code's pre-push check reads only the code's own references into the
   store, against the committed `gw/questions` branch.
9. **The hook is written only inside the project** *(the user, 2026-10-29)*: decision 4 writes it
   where Git names it, and a `core.hooksPath` may name a folder outside the project — a global one,
   set in a person's own Git config for every repository of the machine — where the hook would run
   at every push of every repository there, or husky's `.husky/_`, which husky writes anew at each
   install and would silently drop it. So it is written in the clone's Git directory, or in a hooks
   folder inside the project's own work tree such as `.githooks/`, where it is committed with the
   project and every clone takes it; in husky's folder or one outside the project nothing is
   written, and the report gives the line and its place — for husky, `.husky/pre-push`, which husky
   keeps. Decision 4 reads so from this day. Not: writing wherever Git names — a global folder
   carries the hook into every repository of the machine; nor nothing in any `core.hooksPath` — a
   project's own hooks folder is the place its hooks are meant to stand.

Evidence: [q-c2qp5n](evidence/q-c2qp5n.md)
