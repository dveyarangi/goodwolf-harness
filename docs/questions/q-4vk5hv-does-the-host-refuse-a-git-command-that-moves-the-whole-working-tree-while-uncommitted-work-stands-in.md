# q-4vk5hv Does the host refuse a git command that moves the whole working tree while uncommitted work stands in it?

- **record of** what it intends to become
- **part of** q-qlox7i
- **state** open
- **rung** self-improvement: a rule
- **asks** the person, 2026-12-09
- **opened** 2026-12-09T04:25:35Z
- **struck** 0, last 2026-12-09T04:25Z

## Where it stands

The register's slip *A shared checkout was stashed whole to push one commit — 2026-11-24* has
struck twice since its entry, both on 2026-12-09: the maintenance pass ran
`git pull -q --rebase --autostash` at 04:16:58Z, and the reapply returned an old copy of
[q-t5vmk3](q-t5vmk3-how-does-core-reach-a-recipient-tree-and-leave-it-working-at-a-first-install-and-at-each-update.md)
how-does-core-reach-a-recipient-tree over a committed change, which Хранитель put back by hand;
the Аудит и обслуживание session ran the same pull at 04:22Z, its autostash took 23 files of four
sessions out of the tree, the reapply was refused, and `git stash pop` brought them back a minute
later. No rule or skill instructs a stash; each session reached for it to bring the checkout
current. In this tree every session commits to the one local `main`, which therefore already holds
every session's commits: a pull is never needed to push, and one is refused only where the remote
holds commits this checkout lacks.

Proposed (Хранитель, 2026-12-09), at the dial, so shown to the person before it is built:
`before_tool.py`, the harness's call before a tool, refuses a shell command that runs
`git stash` (save, push or bare), `git pull` or `git rebase` with `--rebase` or `--autostash`,
`git reset --hard`, `git clean`, or `git checkout`/`git restore` over `.`, while
`git status --porcelain` shows any uncommitted line, saying: «Uncommitted work stands in this
tree, other sessions' among it; this command moves the whole tree. Every session's commits are
already on this checkout's main: push. A push refused as behind its remote is the person's to
settle.» Not: telling the calling session's own lines from others', which git cannot do; a
rewording, which the slip's second strike rules out.
