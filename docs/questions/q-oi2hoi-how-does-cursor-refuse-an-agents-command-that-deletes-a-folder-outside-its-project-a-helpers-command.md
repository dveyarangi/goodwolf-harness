# q-oi2hoi How does Cursor refuse an agent's command that deletes a folder outside its project, a helper's command included?

- **record of** what it intends to become
- **part of** q-bsd3ga
- **depends on** q-lalnk2
- **state** open
- **owner** [01-0010.0125.0050 cursor-refuses-a-deletion-outside-its-project](../tickets/01-0010.0125.0050-cursor-refuses-a-deletion-outside-its-project.md)
- **rung** development: load-bearing, self-improvement: the method
- **asks** the person, 2026-12-25
- **opened** 2026-12-23T23:48:15Z
- **struck** 1, last 2027-01-01T04:14Z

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
Cursor's own redirects to, a page of Grok Build's. Grok Build has stood in Cursor's place among the
hosts since 2026-12-31
([q-kecvv7 how-does-the-harness-reach-more-hosts-than-claude-code-codex-and-cursor](q-kecvv7-how-does-the-harness-reach-more-hosts-than-claude-code-codex-and-cursor.md#decisions),
decision 2), and [its document](../hosts/cursor.md) takes that page as the host's own; the hook is
tried nowhere. Not stated there: whether the hook
fires for a helper's command, and the accident was a helper's (evidence: *What the hooks page
says, 2026-12-24*). A draft by the recipient's harness session stands outside every tree, turned
on nowhere and judged by nobody but its builder (evidence: *The recipient's draft, 2026-12-24*).

Kin: [01-0120.0040 cursor-refuses-a-call-that-names-a-listed-file](../tickets/01-0120.0040-cursor-refuses-a-call-that-names-a-listed-file.md),
Ready and not built, plans Cursor's first hook before a tool, under
[q-tmg4gw how-does-cursor-refuse-a-call-that-names-a-listed-file-a-failing-hook-included](q-tmg4gw-how-does-cursor-refuse-a-call-that-names-a-listed-file-a-failing-hook-included.md);
the two share the hook, what a failing hook does, and the unknown about a helper. The harness's
call before a tool, `.agents/scripts/gw/before_tool.py`, holds one refusal and no table of them,
is wired only in a tree that lists files closed to agents, and runs from the tree's own hook file.

Decided by the person: on 2026-12-24 — *"Take all three"*, to the keeper's three recommendations
(decisions 1 to 3) — the guard stands for the whole machine, in the place Cursor reads for it, and
is turned on by the person's own command; where it cannot decide it refuses; it reads narrowly, by
a rule a person can read whole. On 2026-12-25 — *«согласем с советом»*, to the two decisions as
put with the keeper's advice (decisions 4 and 5) — the guard is promised to hold the forms its
rule names and no more; and it refuses a command that names its own files, its own `--install`
and `--remove` with them.

Built, and turned on nowhere: `.agents/scripts/gw/delete_guard.py` with its tests, the rule whole
at the script's head, the promise and what is not held beside it and in the hosts edge and the
harness mechanism's doc. The install into the machine's own place refuses, however the place is
named, while no judge has passed the guard; the machine's place holds nothing of it. The guard's
tests pass on Windows and, in a container, on Linux, and the whole suite passes.

Judged four times by a subagent that did not build it, and blocked four times (the ticket's
*Judge's passes*). Two passes before decision 4 found recursive deletions written in forms on no
list of the rule (evidence: *The two judges, 2026-12-24*). Two since, the guard mended between
them with a test before each line, found forms the rule's own words cover that still pass, and
forms the lists name that no test holds (evidence: *The third judge — 2026-12-25*, *The third
pass mended, and the fourth judge — 2026-12-25*). The fourth called its findings kin to the
third's: the breaker is tripped, and no judge starts until the person decides.

What the fourth pass found. Holding: every form the third pass named, the accident's command, a
deletion inside the project or a temporary folder, the refusal where the guard cannot decide, the
install and the removal in a stand-in place. Blocking:

1. `rm -rf <a folder inside> *>/dev/null` passes, and so does cmd's `del /s /q <inside> *>nul`.
   `*>` is PowerShell's redirection of every stream; bash and cmd read a target `*` and a
   redirection after it, and the command deletes what the current folder holds. The guard takes
   the word for a redirection under every shell. It stood so from the first build, and three
   judges read past it.
2. `$home` given a value through the `variable:` drive or by `set` with a scope before the name
   (`Set-Item variable:global:home x`, `set global:home x`), and by `++` or `--` parted from it
   by a space.
3. Criterion 1's last clause unproven for forms the last mend put on the lists: eight of the
   nine shortened parameters that write a variable, `rmdir` and `erase` glued to their switches,
   cmd's `/p` and the attributes of `/a`, a `;` inside a target, a quote or an escape between the
   names of the machine's place. Each is refused today, and with it taken out of the code every
   test still passes.
4. The rule's text misleads in three places: it names a redirection only after a closing
   bracket; *Written out* reads as though a quoted target were refused, and it passes; and
   *Not held* owns none of 1 and 2.

What the four passes show. Decision 4 promised the forms the rule names, and the rule names kinds
in words — *in any case and scope*, *every word that is no parameter* — while the code holds
lists. Each mend lengthens the rule, whose head now runs to a hundred lines, and each form added
brings kin that no test holds. A rule that says what is refused, read over what PowerShell, cmd
and bash each make of one line, has shown no end a judge reaches; and the one finding that
deletes by an agent's plain mistake, the first above, lay in what the rule lets through.

**Asked of the person, 2026-12-25, the breaker tripped — what form the rule takes:**

- (a) The rule turned round: it says what passes, and refuses the rest. A deletion passes only
  where it is the whole command, in one of a few exact forms, its targets full paths inside the
  open project or a temporary folder, written in letters the rule lists; every other command
  that holds a remover's name is refused, recursive or not. A command that names `home` as
  PowerShell's variable, or the machine's place, is refused whether it writes there or reads.
  What changes: the rule is a page; a judge can try what passes to its end; ordinary commands
  are refused more often — a file deleted by a relative path, a deletion inside an `if` — and the
  refusal says what to write; rules 1, 2 and 4 are rebuilt, and decision 4's promise is replaced.
  This is (b) of 2026-12-25, declined then on the keeper's advice; the two passes since are what
  is new.
- (b) The rule kept, and what blocks narrowed: a finding blocks where a command an agent writes
  by mistake deletes outside, or the guard lets through what it cannot read; a form the rule's
  words cover on a strict reading, and a named form without a test, are notes, mended as met.
  What changes: the first finding and the three places in the text are mended, and a fifth judge
  reads by that measure. What it rests on: that a fifth pass finds no second `*>`, which three
  passes did not find.
- (c) No guard that reads commands: Cursor runs its commands in the sandbox the person already
  allows, and nowhere else; the script is turned on nowhere, and its ticket closes unbuilt.

The keeper's advice: (a).

And apart from it, answerable alone: decision 5 says the guard refuses a command that names its
own files. Built, rule 4 refuses the installed copy and the machine's place; a command that names
the script in a tree passes (`rm .agents/scripts/gw/delete_guard.py`). Kept so, and decision 5
reworded to say it — the keeper's advice, the installed copy being what runs and the tree's file
standing under git — or widened to the script wherever it lies.

Open besides: that this Cursor reads the machine's place, which the page lists for managed
installs; how Cursor starts a hook there, and whether it honours the entry's timeout; whether the
hook fires for a helper's command. Each is seen at the trial, or the guard's record says what was
not seen.

Next: the person's decision, written into the ticket with `passes.py --decided`, which lets a
judge start again. By (a) or (b) the guard is rebuilt or mended to it and judged; once a judge
passes, the install's hold is taken off and the rule shown whole to the person, whose word alone
turns the guard on; then the trial in Cursor with a command that deletes nothing real, a helper's
among them. By (c) the ticket and this question close on it.

Not asked for and not built: the same hold in Claude Code and Codex, where the same command does
the same. The seam is kept: nothing in the rules is Cursor's own but the form of the answer.

This entry, the ticket, its plan, the script and the records that tell of the guard still name
Cursor as the host it holds
([the sweep of 2027-01-01](../mechanisms/sweep-2027-01-01-1a1550b81a.md), its three findings on the
guard). They are renamed in one pass, once the person has answered two things: whether decision 1
holds for Grok Build as it stands, asked in
[q-lalnk2 do-the-decisions-taken-for-cursor-before-grok-build-took-its-place-hold-for-grok-build-as-they-stand](q-lalnk2-do-the-decisions-taken-for-cursor-before-grok-build-took-its-place-hold-for-grok-build-as-they-stand.md),
and the rule's form above. By (c) the guard closes unbuilt, and a decision taken anew rewrites what
a renaming now would have written.

An outside audit, kept by the role Аудит и обслуживание, 2026-12-30, would move `delete_guard.py`
out of core. Nothing is opened for it: it is weighed with the rule's form, which waits on the
person.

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
