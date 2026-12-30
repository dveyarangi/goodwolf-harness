# q-a2kdwl How does a project remove the harness?

- **record of** what it intends to become
- **part of** q-veooj7
- **state** open
- **owner** [01-0010.0200 a-project-can-remove-the-harness](../tickets/01-0010.0200-a-project-can-remove-the-harness.md)
- **rung** development: a feature, self-improvement: a script
- **asks** the person, 2026-12-09
- **opened** 2026-10-03T10:08:03Z
- **struck** 1, last 2026-12-09T01:16Z

## Where it stands

`harness.py` installs, updates and checks, and nothing removes the harness, though *can I get it
out again* is among the first things a cautious adopter asks; the product document says there is
no uninstall, a straw dog bound here.

[01-0010.0200 a-project-can-remove-the-harness](../tickets/01-0010.0200-a-project-can-remove-the-harness.md),
Ready, minted at the front-page align of 2026-09-26, answers it. One command removes exactly what
the tree's announced ref shipped, read as an update reads it, and the loader links the install made
— a link removed, never what it points at. It leaves the local file, everything under `docs/` and
any file under `.agents/` the ref did not ship, reported as the project's own. It refuses over an
edited core file, naming it, and over a tree that announces no ref, writing nothing. The harness
skill names it in one line beside install, update and check.

Open beneath it: whether removal takes an override for an edited core file, as an update takes
`--overwrite`,
[q-2ehlfq](q-2ehlfq-does-removal-take-an-override-for-an-edited-core-file-or-is-it-always-resolved-by-hand.md);
what removing one mechanism takes out, and what does the removing,
[q-qzeuf3](q-qzeuf3-what-does-removing-one-mechanism-take-out-of-a-tree-and-what-does-the-removing.md).
Beside it: an install that carries a project's own method into core leaves something removal must
give back; whichever of this ticket and
[01-0010.0150 harness-meets-a-tree-with-a-method](../tickets/01-0010.0150-harness-meets-a-tree-with-a-method.md)
lands second owes the other a case.

Planned, 2026-12-09, by the Голос session on work the Хранитель session handed it for the night:
[the RFC](../rfc/01-0010.0200-a-project-can-remove-the-harness.md), judged three times that night
(evidence: *The plan and its judges*) and again from 2026-12-16, each pass since a line of the RFC's
*Judge's passes*. The first of those found that a check, an update and so the removal read the
announce line as an edit once the installed commit is tagged or another machine shortens hashes
otherwise, against the mechanism's doc; the plan mends it in the one reading all three share. The
second found that a link the project had at a loader link's place before the install was taken for
core's; one Git tracks is now left, or put back where the install repointed it, and one committed
repointed is left leading nowhere, the report saying so. The third found nothing blocking. The command
is `harness.py <target> --uninstall [--from REPOSITORY]`; it reads the announced ref as an update
does, refuses before any write, removes the entry file last so a stopped run is finished by running
again, and takes Python's caches beside core's scripts with it. Nothing is built: the plan waits on
the person, as this question reserved it.

Waits on the person — the plan, and three things an install or the link step writes that the
ticket does not name, each with what the RFC recommends:
1. The host files' hook wiring (`.claude/settings.json`, `.codex/hooks.json`, `.cursor/hooks.json`):
   core's entries taken out, the project's left, a file left empty deleted; the deny rules for files
   closed to agents left and named. Left as it is, every host session in the tree runs a hook whose
   script is gone.
2. The clone's own — core's `pre-push`, the interpreter record, the links' exclude lines: removed,
   but left and reported when another worktree of the clone still holds core, or Git cannot say.
   These are shared by every worktree; a line pasted beside another tool's hook is named for the
   person to take out by hand.
3. The folders the install made to hold a link or a host file: pruned when empty.
And what
[q-2ehlfq does-removal-take-an-override-for-an-edited-core-file](q-2ehlfq-does-removal-take-an-override-for-an-edited-core-file-or-is-it-always-resolved-by-hand.md)
asks:
4. An edited core file: removal takes no override; an update with `--overwrite` at the announced ref
   puts core's text back, and the removal then runs. It costs a second command.
Recommended: the plan as written, with all four. Built after the person's word, tests first.

Owed to the plan, found by the pass with no person, 2026-12-30: it says of the fourth that it "settles
and shows" it, where a feature is at the dial and the person decides. The fourth is
put to the person above; the line is mended with the first edit the person's answer brings, since
any edit has the plan judged again.

Evidence: [q-a2kdwl](evidence/q-a2kdwl.md)
