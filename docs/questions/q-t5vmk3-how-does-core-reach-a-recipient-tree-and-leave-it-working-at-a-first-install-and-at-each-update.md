# q-t5vmk3 How does core reach a recipient tree and leave it working, at a first install and at each update?

- **record of** what it intends to become
- **part of** q-veooj7
- **state** open
- **rung** development: a product slice, self-improvement: a rule
- **lean** the user, 2026-10-11: seven first installs in a day, the hook wiring stands; 2026-10-25: core works on Windows with long paths off and in any script, names fitted to a clone 128 deep, the store renamed to fit, the hook saying why a store is cut short (01-0010.0230); still open: the loader-link misjudgement and the release flow
- **opened** 2026-10-13T14:38:27Z
- **struck** 6, last 2026-12-09T16:24Z

## Where it stands

Core reaches a recipient by its installer, at a first install and at every update after it, and
must leave the tree working: its hooks wired, its links made, its checks arrived, nothing of the
person's lost, nothing of the origin's left behind.

**What stands.** The hook wiring held through seven first installs in a day — the user,
2026-10-11. Core works on Windows with long paths off and in any script
([01-0010.0230 core-works-on-windows-and-in-any-script](../tickets/done/01-0010.0230-core-works-on-windows-and-in-any-script.md), done
2026-10-25). A clean clone of the origin standing where the project was meant is turned into an
install on an explicit flag, and a clone holding anything of the person's is refused (evidence:
*The clean clone's guard, repaired 2026-10-12*). An update takes core only from the repository,
never from a local folder — the user, 2026-11-16. The ref comparison sets aside what the tree's
settings render, reads a missing front page or license as no edit, and shears a copy's `TODO` ids
as the shipment's (evidence: *An update from `06a2afd`, 2026-10-14*; *The migrations of 2026-11-15
— what the migrated trees met*). Which copy of the script runs an update is settled in
[q-t4q6fi](q-t4q6fi-which-copy-of-the-script-runs-an-update-the-trees-own-or-the-incoming-refs.md).
A first install arrives, the local file seeded empty
([q-dvsn25](q-dvsn25-does-a-first-install-arrive-while-two-mechanisms-rely-on-the-local-file-it-has-not-written-yet.md),
9f9d4ce8), and is run by the incoming ref's own installer, as an update is (05650dea). The
harness skill's hand clone takes `core.longpaths`, so it checks out on Windows past core's long
names under `docs/cases` *(the person, 2026-12-08)*; those names stay past what a clone 128 deep
leaves room for.

**Open**, each met in a recipient and none mended (evidence: *The migrations of 2026-11-15*; *A
case, 2026-11-21*; *From a production tree, 2026-11-24*; *Met in a recipient, 2026-11-27*):
an announce stamp that git lengthens reads as an edit in core; the citation reader takes a code
block's text for a link; the entry file is rewritten at every update; a core rule landing beside
a local rule on the same ground goes untold; an update arrives with every gate passed while a
check it ships fails the tree — the store's form in fimonitor, 2026-12-08, its migration the
store's to ship, whether the arrival runs or reports it this question's; a per-clone part such as the pre-push hook is not written after the clone was
linked; a skill an update renames leaves the project's links to it dead. Also open: the loader
links misjudged under Codex,
[q-y7wq6e](q-y7wq6e-why-did-an-update-run-by-codex-judge-correct-loader-links-wrong.md); the
release flow; and the children on switches, departing mechanisms, telling a recipient what a change
asks of it, and meeting a tree with a method of its own.

The five trees that still held switches are updated, their dial from the translation of
[q-3g2wsy](q-3g2wsy-how-does-an-update-turn-a-recipients-switches-into-its-dial.md)
how-does-an-update-turn-a-recipients-switches-into-its-dial *(the person, 2026-12-09, «да, D1 и
D2 (a)»; for studies and xuanxue-workshop, «да, оба»)*: research-harness a19d848; studies 28591be,
its verification set kept as committed, its ids migrated in 09c1d7d; ai-game-1 and wind-2016 with
the harness untracked in both, as it stood; xuanxue-workshop 371c279, its rules naming a switch
reworded and pushed. Met on the way, each an open fault above again: the store's form failing
after every gate passed (research-harness, studies, xuanxue-workshop, mended by
`bring_to_form.py` and `migrate_ids.py`); the announce stamp read as an edit in core (studies,
wind-2016); and, new, a check core ships failing a recipient's own records — xuanxue-workshop's own
mechanisms named no owner, its tests no mechanism, a local rule's anchor gone with a core skill's
renumbering, one of its tickets holds a section the ticket form refuses — the first three mended
in the update, the ticket left to that tree.

Next: weigh the open faults into tickets; which are taken, and in what order, waits on the person.

**An order between two mends** *(an outside audit, read against the records by the role Философ,
2026-12-30)*: the pre-push hook is written at an update only after the checks hear a tree's local
overrides, which [q-veooj7](q-veooj7-how-do-projects-share-one-development-method-without-losing-their-own-conventions.md) holds
open. Mended first, the hook arrives at a recipient's next update and the push's checks —
`PUSH_CHECKS` in `harness.py` — stop its pushes of the method's records wherever a check reads an
overridden shape as a fault. What an install fetches from its source is
[q-huv55u](q-huv55u-what-does-an-install-or-an-update-fetch-from-its-source-and-how-is-that-cut-to-what-it-reads.md)'s.
The same audit names the push check's own cost, unmeasured: its worktree takes every file of the
tree, and each check is given 300 s, `CHECK_LIMIT`.

Evidence: [q-t5vmk3](evidence/q-t5vmk3.md)
