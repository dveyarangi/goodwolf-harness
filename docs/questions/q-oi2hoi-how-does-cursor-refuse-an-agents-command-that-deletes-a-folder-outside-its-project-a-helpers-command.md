# q-oi2hoi How does Cursor refuse an agent's command that deletes a folder outside its project, a helper's command included?

- **record of** what it intends to become
- **part of** q-bsd3ga
- **state** open
- **rung** development: load-bearing, self-improvement: the method
- **asks** the person, 2026-12-23
- **opened** 2026-12-23T23:48:15Z
- **struck** 0, last 2026-12-23T23:48Z

## Where it stands

An agent's shell command can delete outside the tree it works in, and nothing but the agent's own
care stands between the command and the folder. In Cursor a hook before a shell command can refuse
it.

Asked for by the person, 2026-12-24, in a recipient's tree and handed to core: a block on
dangerous deletions, in Cursor alone, its exact rules shown to them before it is turned on
(evidence: *The person's words, 2026-12-24*). The case: on 2026-12-23 a helper of a Cursor session
ran a PowerShell command that gave a temporary folder's path to `$home` and deleted that
variable's folder whole; PowerShell keeps `$HOME` read-only, so the assignment failed, the command
went on, and the deletion ran on the user's own folder (evidence: *The case, 2026-12-23*).

Known: what the hook is documented to receive and answer, read on 2026-12-24 at the address
Cursor's own redirects to, a page that calls itself another product's — whether it describes the
Cursor installed on the person's machine is not established. Not stated there: whether the hook
fires for a helper's command, and the accident was a helper's (evidence: *What the hooks page
says, 2026-12-24*). A draft by the recipient's harness session stands outside every tree, turned
on nowhere and judged by nobody but its builder (evidence: *The recipient's draft, 2026-12-24*).

Kin: [01-0120.0040 cursor-refuses-a-call-that-names-a-listed-file](../tickets/01-0120.0040-cursor-refuses-a-call-that-names-a-listed-file.md),
Ready and not built, plans Cursor's first hook before a tool, under
[q-tmg4gw how-does-cursor-refuse-a-call-that-names-a-listed-file-a-failing-hook-included](q-tmg4gw-how-does-cursor-refuse-a-call-that-names-a-listed-file-a-failing-hook-included.md);
the two share the hook, what a failing hook does, and the unknown about a helper. The harness's
call before a tool, `.agents/scripts/gw/before_tool.py`, holds one refusal and no table of them,
is wired only in a tree that lists files closed to agents, and runs from the tree's own hook file.

Waits on the person, 2026-12-24: three choices, each answerable alone.

1. **Where the guard stands.** For the whole machine, in the place Cursor reads for it: it holds
   every Cursor project on the computer, a tree without the harness included, and outlives a
   deleted user folder; it is an install outside every tree, turned on by the person's own
   command, and the page lists that place for managed installs, so that this Cursor reads it is
   to be seen. Or in each harness tree's own hook file, merged by the install as the other hooks
   are: nothing outside the tree, and no hold on a Cursor session opened anywhere else. Or both.
2. **What it does where it cannot decide** — a path it cannot read, a fault of its own, a timeout.
   Refuse: a broken guard stops every shell command in Cursor until the person mends or removes
   it, the hosts edge's second hook that may stop a host's work. Or let through: the edge's
   promise stands, and the guard is silent exactly where it is blind.
3. **How much the guard reads.** Narrow, a rule a person can read whole: an assignment to `$home`
   is refused; a recursive deletion passes only where every target is a full path written out in
   the command, under the open project or a temporary folder; every other recursive deletion is
   refused, and the agent told to write the path out. It costs refusals of sound commands that
   name their folder by a variable. Or wide, as the draft: the command read with PowerShell's own
   parser and its variables followed, so fewer sound commands are refused; the rules are then a
   program of some 410 lines nobody can be shown exactly, in a language core has none of, and by
   its builder's count about 1.2 s on every command.

The keeper recommends the whole machine, refusing, and the narrow rule. After the person's word: a
ticket; the script in core with its tests, judged by a subagent; a trial in Cursor with a command
that deletes nothing real, a helper's among them; the rules shown to the person, whose word alone
turns the guard on. The plan settles the language and how a hook outside every tree finds its
interpreter.

Not asked for and not built: the same hold in Claude Code and Codex, where the same command does
the same. The seam is kept: nothing in the rules is Cursor's own but the form of the answer.

Evidence: [q-oi2hoi](evidence/q-oi2hoi.md)
