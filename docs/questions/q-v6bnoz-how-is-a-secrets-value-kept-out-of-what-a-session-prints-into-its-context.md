# q-v6bnoz How is a secret's value kept out of what a session prints into its context?

- **record of** what it intends to become
- **part of** q-xmk75m
- **state** open
- **owner** [01-0120 a-file-that-holds-secrets-is-closed-to-agents](../tickets/01-0120-a-file-that-holds-secrets-is-closed-to-agents.md)
- **rung** development: load-bearing, self-improvement: the method
- **lean** 2026-11-26, the user: Where it stands accepted whole - the host refuses every call of an agent that names a file on the project list of holders, a reader that hides every value alone let through; no rule in the entry file. 2026-11-30: the refusal for Claude Code built, seen live, judged and closed - q-wjv4mi. 2026-12-02, the user: a scan names the files for the list - decision 6; a secret known to be burned stays readable and is reminded of, or muted - decision 7; neither built; the list renamed local.secrets.txt, carried by the update, the name guarded at an install and against Git's ignore rules - decisions 9 and 10, built. The reader and the other two hosts not begun
- **asks** the person, 2026-12-02
- **opened** 2026-11-25T07:36:53Z
- **struck** 4, last 2026-12-02T00:34Z

## Where it stands

Nothing stood between a session and a file whose values are secrets, and a value once printed stays
in the host's transcript. The shape below was accepted whole by the person on 2026-11-26
("Принимаю") and is built through
[01-0120 a-file-that-holds-secrets-is-closed-to-agents](../tickets/01-0120-a-file-that-holds-secrets-is-closed-to-agents.md) and its four slices.

Decided by the person, decisions 1 to 4 (2026-11-26 and 2026-11-27), with decision 5 below them: core stops a known holder from
being printed and looks for nothing printed after the fact; the stop is the host's refusal before
the call, with no rule in the entry file; the host refuses every call of an agent's that names a
listed file, a read, a search, a change or a shell command, the masking reader alone let through,
and a listed file is changed by the person until the secrets leave it; where the check cannot run,
the call is refused, on trial under
[q-hqk736](q-hqk736-does-a-check-of-closed-files-that-refuses-every-call-when-it-cannot-run-stop-work-often-enough-to-be.md).

Settled by the keeper beneath those: the list is the project's, one tracked file of paths, and a
tree that keeps none has nothing wired; the reader shows a listed file's names and structure and
never a value, and nothing of a form it does not know; the hosts come one at a time, Claude Code,
then Codex, then Grok Build, a host's record claiming the refusal only once it was seen live there — a
helper's own call in Claude Code aside, taken on the host's documentation by the person's decision
of 2026-11-30
([q-wjv4mi](q-wjv4mi-how-does-claude-code-refuse-an-agents-call-that-names-a-file-on-the-projects-list-of-secret-holders.md)
decision 4); no mechanism is added, the harness mechanism wiring the hook as it wires the others.
This question's decision 4 as built holds where the hooks' wrapper is reached; where the host
cannot start the hook or stops it at its time limit, the call passes and the host's own rule for
each listed file holds the file, the setting `onFailure: "block"` left unset since it would refuse
a shell inside a nested repository every command.

Not held, and said so to a project that installs it: a read that never names the file to the host,
such as a script, a glob or a program that loads it; a copy of a value in a file no list names; a
value already printed.

Where the work is: Claude Code's refusal is built, seen live in a recipient's tree on 2026-11-29,
passed by a judge that did not build it, and closed on 2026-11-30 —
[01-0120.0010 claude-code-refuses-a-call-that-names-a-listed-file](../tickets/done/01-0120.0010-claude-code-refuses-a-call-that-names-a-listed-file.md) under
[q-wjv4mi](q-wjv4mi-how-does-claude-code-refuse-an-agents-call-that-names-a-file-on-the-projects-list-of-secret-holders.md),
whose decisions it keeps: the host's deny rule and the hook both hold it, the agent reads the host's
own words or the reason by the way of access and the host, and a line may leave the tree by `..`.
The reader, Codex and Grok Build (`.0020` to `.0040`) are planned and not begun. Whether the host's own
rule holds a line that leaves the tree is open as
[q-m743ob](q-m743ob-can-the-list-of-closed-files-name-a-file-outside-the-tree-in-a-repository-beside-it-that-a-session.md).

Decided on the evidence of 2026-11-30 *(the user, 2026-12-02, decisions 6 and 7)*: where the
person is asked which files hold secrets, at an install and an upgrade, a scan names the files
that hold a value shaped like one, printing none, and the person lists them or moves the secrets
out; no read of an unlisted file is masked. A secret known to be burned — committed to the
repository or printed in a session — is not closed: its file stays readable, and the person is
reminded of it at high priority until it is replaced or they mute the reminder. Neither is built.
Decision 7 narrows decision 1's *notices nothing after the fact* to what is not known. Opening a
listed file stays the person's, by hand, as the harness skill says.

The list is renamed `local.secrets.txt` *(the user, 2026-12-02, decision 9, over decision 8 of the
same day)*; `before_tool.py` keeps its name. A tree that holds a list is carried by the update,
its list read throughout, and the name is kept with two guards *(decision 10)*: an install
refuses, unread, a tree that already holds a file under it, and a list Git ignores fails the
check. Left open by the guards: a tree that has core and holds, or later keeps, a file of values
under the list's name where no list was wired — an update and a check read it as the list, print
its lines, and the update writes them into the host's settings (evidence: *The judge's three
looks at the list's rename, 2026-12-02*). A refusal at a list's first wiring was tried for it
and taken out unlanded, the person not having seen it; it waits on them.

Open, for the plan of decisions 6 and 7: which scanner, and who runs it; what counts
as burned in a repository — any commit, a pushed one, a public one; how a print in a session
becomes known, and where the record of the burned stands, no value in it; where the reminder is
shown and what a session pays for it; how it is muted and where that word is kept; whether the
scan is one step with the scanner asked of `/devops`
([q-e5rt7f](q-e5rt7f-does-devops-put-a-secrets-scanner-on-a-projects-commits-and-its-pipeline-and-run-it-once-over-its.md)).
The plan rewrites three sentences of the harness skill, bound here as straw dogs until then: that
a project lists the files that hold secrets, which decision 7 narrows to those not burned; and
twice that no file is read to decide whether it belongs on the list, which decision 6's scan
meets.
A recipient's own record of its burned secrets answers three of these from a week's use
(evidence: *What a recipient's record of burned secrets shows, 2026-12-02*).
Not seen for Claude Code, and owned by no narrower question now that
[q-wjv4mi](q-wjv4mi-how-does-claude-code-refuse-an-agents-call-that-names-a-file-on-the-projects-list-of-secret-holders.md)
is closed: the terminal, and a call under the mode that skips permission prompts. Not settled: which
standing word a host's conformance uses for a check taken on the host's documentation.

Next: the update notes, with the question of which files hold secrets as the first of them, and
with it the slice for decisions 6 and 7, its split put to the person before it is minted; then
the reader. Waiting on the person: whether an update that would first wire a list refuses one
none of whose lines names a file in the tree.

## Decisions

1. **Core stops a known holder from being printed, and notices nothing after the fact** *(the
   user, 2026-11-26: "Не дать напечатать", of the three put to them - stop, notice, both)*. Left out by
   it: a value printed from a file no list names, a copy in a host's transcript among them.
2. **The stop is the host's refusal before the read, never a rule the agent follows** *(the user,
   2026-11-26: "Отказ хоста", of the two put to them)*. The refusal's own text names the way to
   read the file with its values hidden; the entry file carries no line for it. Left out by it: a
   read that never names the file to the host - a script, a glob.
3. **The host refuses every call of an agent's that names a listed file** - a read, a search, a
   change, a shell command - the masking reader alone let through *(the user, 2026-11-26: "Любое
   обращение", of the two put to them)*. A listed file is changed by the person until the secrets
   leave it. Its cost, put with it: a holder that keeps ordinary settings beside the secrets is
   closed to agents whole.
4. **Where the check cannot run, the call is refused** *(the user, 2026-11-27: "Запрещать при
   сбое", of the two put to them with the first slice's plan - the call passing with a warning, or
   refused)*. Its cost, put with it: the refusal may close the command that mends the fault, and
   the person then mends it by hand in a terminal. The keeper's reading under it: with no check
   to tell which call names a listed file, every call is refused until the fault is mended.
   Kept, asked again once Claude Code's own rule stood beside the hook and a failed check no
   longer left a file open *(the user, 2026-11-27: "Запрещать", and "проверим будет ли это
   кусаться по ходу дела")*: on trial, under
   [q-hqk736](q-hqk736-does-a-check-of-closed-files-that-refuses-every-call-when-it-cannot-run-stop-work-often-enough-to-be.md).
   As built it holds where the wrapper is reached: with no interpreter recorded, or where the
   script faults, every call is refused. It does not hold where the host cannot start the hook
   or stops it at its time limit: there the host lets the call through, and the host's own rule
   for each listed file still stands. The host's setting that would turn that round,
   `onFailure: "block"`, is not set: with it, a shell standing inside a nested repository would
   be refused every command, the one that returns it included. The narrowing is the keeper's,
   not the person's decision: the person was told of it on 2026-11-27, when the decision was
   asked again and kept, and the same trial watches it.
5. **The person is asked which files still hold secrets at an upgrade too, not at the first
   install alone** *(the user, 2026-11-28: "не только в первую. при апгрейде тоже надо бы")*: no
   home yet. Nothing an update runs carries an instruction said once to the tree that takes it;
   what would is the note of
   [q-j2ryiq](q-j2ryiq-how-does-a-recipient-learn-what-a-harness-change-asks-of-it-before-taking-it.md),
   taken into work next, with this as its first note *(the user, 2026-11-28: "Да, следующими",
   of the two put to them - the notes next, or a line in every update's report)*. Until a note
   stands, the keeper tells the sessions of the trees it reaches. Moved here from the closed
   question of Claude Code's refusal, where it was made.
6. **A scan names the files for the list** *(the user, 2026-12-02: «Сканер наполняет список», of
   the three put to them on the evidence of 2026-11-30 — the list alone, a scan that fills it,
   every read and search masked)*: where the person is asked which files hold secrets, at an
   install and an upgrade, a scan names the files that hold a value shaped like one, printing
   none; the person lists them or moves the secrets out. Not: every read and search masked — put
   with it as the keeper's reasons, every session in every tree would pay, and a guess by shape
   both misses values and hides what is none.
7. **A secret known to be burned is not closed** *(the user, 2026-12-02: «но секреты можно
   открыть должно быть», and «те, про которые мы знаем что их спалили - либо в репо, либо в
   сессии - продолжаем их читать и нудим high-priority напоминанием про них - ну или мютим, если
   юзверь решил»)*: where a secret is known to have been committed to the repository or printed
   in a session, the agent goes on reading its file, and the person is reminded of it at high
   priority until it is replaced, or mutes the reminder. It narrows decision 1's *notices
   nothing after the fact* to what is not known.
8. **The names `local.closed.txt` and `before_tool.py` are kept as shipped** *(the user,
   2026-12-02: «принимаю имена файлов запрета по твоей рекоммендации», of the two put to them —
   kept, or renamed)* → [the harness skill](../../.agents/skills/harness/SKILL.md), *Files closed
   to agents*.
9. **The list of closed files is named `local.secrets.txt`** *(the user, 2026-12-02:
   «local.closed.txt -> local.secrets.txt»)*, over decision 8 for the list; `before_tool.py`
   stays. A tree that holds the list under its former name is carried by the update itself *(the
   user, the same day: «Да, обновлением», of the two put to them — the update moving the file,
   or the script reading both names)* →
   [the harness skill](../../.agents/skills/harness/SKILL.md), *Files closed to agents* and
   *Refusals, and what to do*.
10. **The name is kept, with two guards** *(the user, 2026-12-02: «secrets с защитой», of the two
    put to them once the ticket's judge had found that a project may already keep a file of
    secret values under that name and that common ignore rules hide it from Git — the former
    name back, or this one guarded)*: an install refuses, unread, a tree that already holds a
    file under the list's name; every run that finds a list asks Git, and a list it ignores
    fails the check → [the harness skill](../../.agents/skills/harness/SKILL.md), *Refusals, and
    what to do*. Not: the former name back. Left open by it, as put: a tree that already has
    core and later keeps a file of values under the list's name. Wider than put, by the judge's
    second look: the same holds of a tree that has core and already keeps such a file when a
    list is first wired there.

Evidence: [q-v6bnoz](evidence/q-v6bnoz.md)
