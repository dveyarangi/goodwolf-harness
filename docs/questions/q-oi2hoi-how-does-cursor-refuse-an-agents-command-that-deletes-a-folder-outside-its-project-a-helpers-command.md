# q-oi2hoi How does Cursor refuse an agent's command that deletes a folder outside its project, a helper's command included?

- **record of** what it intends to become
- **part of** q-bsd3ga
- **state** open
- **owner** [01-0010.0125.0050 cursor-refuses-a-deletion-outside-its-project](../tickets/01-0010.0125.0050-cursor-refuses-a-deletion-outside-its-project.md)
- **rung** development: load-bearing, self-improvement: the method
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

Decided by the person, 2026-12-24, on the keeper's three recommendations — *"Take all three"*
(decisions 1 to 3): the guard stands for the whole machine, in the place Cursor reads for it, and
is turned on by the person's own command; where it cannot decide it refuses; it reads narrowly, by
a rule a person can read whole.

Built, 2026-12-24, and turned on nowhere: `.agents/scripts/gw/delete_guard.py` with its tests, its
install tried in a folder standing in for the machine's place, and the records of the hosts edge
and of the harness mechanism. The rule stands whole at the script's head. Its own tests and the
whole suite pass.

Judged twice by a subagent and blocked twice (the ticket's *Judge's passes*; evidence: *The two
judges, 2026-12-24*). The first pass found the sign of recursion read only beside its remover, and
the guard was rebuilt to take a sign anywhere in the command. The second found the first's kin:
recursive deletions written in forms the rule's lists do not name, and the breaker tripped. What
the two passes showed: the rule knows a recursive deletion by lists — of removers, of signs of
recursion, of deleting calls of other languages — and what stands on no list passes; what a
script file deletes when a command runs it is never read, so no reading of a command's text holds
every deletion. Decision 3 had given the rule its form and not said what the guard is promised to
hold.

Decided by the person, 2026-12-25 — *«согласем с советом»*, to the two decisions as put with the
keeper's advice (decisions 4 and 5): the guard is promised to hold the forms its rule names and
no more; and it refuses a command that names its own files, its own `--install` and `--remove`
with them.

Mended to that, 2026-12-25, and turned on nowhere: every form the second pass found is named in
the rule at the script's head and held by a test written before its code; the promise stands at
the script's head beside what is not held, and in the hosts edge and the harness mechanism's doc.
The guard's tests pass on this machine and, in a container, on Linux, where `..` after a link is
tried (evidence: *The decision and the mending, 2026-12-25*). The install into the machine's own
place refuses while no judge has passed the guard. That hold stood short until the same day: it
refused the bare `--install` and let through an install whose `--place` named the machine's own
place; the pass with no person found it, and it now refuses that place however it is named, by a
test written first (evidence: *The hold, found short by the maintenance pass — 2026-12-25*). The
machine's place held nothing of the guard.

Judged a third time, 2026-12-25, and blocked: the first blocking pass counted since the decision,
the breaker not tripped (the ticket's *Judge's passes*; evidence: *The third judge — 2026-12-25*).
What holds: the accident's command, a deletion inside the project or a temporary folder, the
refusal where the guard cannot decide, the install, the status and the removal in a stand-in
place, and the hold. What blocks: forms the rule's own words cover still pass — cmd's `/s` in a
run with a switch of several letters; a second target after a closing bracket and a redirection
or a carried-on word; a second target after a `;` with a space, in cmd's form; `$home` given a
value inside a bracketed list, by `foreach` in its braced and scoped forms, by `set home` at a
command's end, and by a parameter that writes a variable and stands on no list; the machine's
place written with a shell's ordinary quoting — and six named forms are held by no test. The
rule's *Not held* owns none of it. The making is the one the first two passes showed: the rule
speaks of kinds, the code holds lists.

Open besides: that this Cursor reads the machine's place, which the page lists for managed
installs; how Cursor starts a hook there; whether the hook fires for a helper's command. Each is
seen at the trial, or the guard's record says what was not seen.

Next: the mend of what blocks, inside decisions 4 and 5 — a test before each line of code, a
refusal widened to its kind where one can be rather than a member added to a list, and the rule's
words and its *Not held* brought into exact agreement with the code; then a fourth judge, briefed
with the three passes. A blocking pass kin to the third, or a third since the decision, returns
the decision to the person. Once a judge passes, the install's hold is taken off and the rule
shown whole to the person, whose word alone turns the guard on; then the trial in Cursor with a
command that deletes nothing real, a helper's among them.

Not asked for and not built: the same hold in Claude Code and Codex, where the same command does
the same. The seam is kept: nothing in the rules is Cursor's own but the form of the answer.

## Decisions

1. The guard stands for the whole machine, in the place Cursor reads for it: it holds every Cursor
   project on the computer and outlives a deleted user folder; it is an install outside every
   tree, turned on by the person's own command *(the user, 2026-12-24)*. Not: each harness tree's
   own hook file, nor both.
2. Where the guard cannot decide — a path it cannot read, a fault of its own, a timeout — it
   refuses *(the user, 2026-12-24)*. Not: the call let through, the guard silent where it is
   blind.
3. The guard reads narrowly, by a rule a person can read whole: an assignment to `$home` is
   refused; a recursive deletion passes only where every target is a full path written out in the
   command, under the open project or a temporary folder; every other recursive deletion is
   refused, and the agent told to write the path out *(the user, 2026-12-24)*. Not: the command
   read with PowerShell's own parser and its variables followed, as the recipient's draft reads
   it.
4. The guard is promised to hold the forms its rule names and no more: the lists at the script's
   head are the promise, a recursive deletion written in a form on none of them is not held, and
   the form joins its list when it is met; what holds the rest is a sandbox the commands run in
   *(the user, 2026-12-25: «согласем с советом», to the decision as put with the keeper's
   advice)*. Not: every deletion, recursive or not, refused unless written out; nor no guard that
   reads commands.
5. The guard refuses a command that names its own files, and its own `--install` and `--remove`
   run by an agent: it is the owner's to turn on and off *(the user, 2026-12-25: «согласем с
   советом», to the decision as put with the keeper's advice)*. Not: rule 4 dropped as the
   keeper's addition, the two commands passing.

Evidence: [q-oi2hoi](evidence/q-oi2hoi.md)
