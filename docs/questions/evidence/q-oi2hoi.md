# Evidence of q-oi2hoi

- **record of** what happened

## The person's words, 2026-12-24

Said in a recipient's tree to its session for audit and security, and read by the keeper in that
session's transcript the same day. Offered to them there, as the recipient's harness session
retold it: a refusal to delete whole folders outside the project and the temporary folders, and
of commands that reuse the name `$home`, in Cursor and Claude, the exact rules shown before they
are turned on. The person: *"yes, but the problem was with Cursor, not you"*; and of who builds
it: *"ok, but this is job for the harness core session"*. The recipient's harness session read the
first as Cursor alone, built nothing further, and passed the work to the keeper.

## The case, 2026-12-23

As the recipient's harness session reported it, not seen by the keeper: about 20:52 local time, on
the person's machine, a helper of a Cursor session ran in PowerShell

    $home = Join-Path $env:TEMP "<name>"; if (Test-Path $home) { Remove-Item -Recurse -Force $home }

and the user's own folder was deleted as far as the command reached. The helper noticed, and its
report did not say so. Since then the person has barred Cursor from running anything on their
Windows, a sandboxed container aside.

Seen by the keeper on the same machine, 2026-12-24: in Windows PowerShell 5.1 the assignment
prints *Cannot overwrite variable HOME because it is read-only or constant*, the script goes on,
and `$home` still names the user's folder; the variable's options read `ReadOnly, AllScope`, and
PowerShell's names ignore case. Of this clone's session transcripts in the host's own store,
2,419 files on 2026-12-23, 75 remain. `uv` is gone from the machine; the hooks run on, their
interpreter recorded on another drive.

## What the hooks page says, 2026-12-24

Read by a helper of the keeper at the address `cursor.com/docs/hooks` redirects to. The page calls
itself *Agents Window hooks* and documents another product in Cursor's format — the file
`.cursor/hooks.json`, Cursor's event names. Whether it describes the Cursor installed on the
person's machine was not established. Nothing below was tried.

- `beforeShellExecution` is given the command and its folder, with the fields every hook is
  given, `workspace_roots` among them; it answers `permission` — `allow`, `ask` or `deny` — with
  `user_message` and `agent_message`.
- `preToolUse` matches `Shell`, `Read`, `Write`, `Grep`, `Delete` and `Task`; the input of
  `Delete` is not described; `ask` is accepted there and not enforced.
- Exit code 2 refuses. Output that is not the hook's JSON refuses, in a hook that grants or
  refuses. Any other failure — a crash, a timeout, another exit code, no output — lets the call
  through unless the entry sets `failClosed: true`.
- Places: for the whole machine `C:\ProgramData\Cursor\hooks.json` on Windows,
  `/etc/cursor/hooks.json` on Linux and `/Library/Application Support/Cursor/hooks.json` on macOS,
  listed as the place of a managed install; the project's `.cursor/hooks.json`; the user's
  `~/.cursor/hooks.json`. Every matching hook runs; a `deny` wins over `ask`, and `ask` over
  `allow`.
- On Windows the command is run through PowerShell, the JSON piped in. A project's hook runs from
  the project's root, the machine's from its own folder.
- Not stated: whether `beforeShellExecution` fires for a helper's command. `subagentStart` exists
  and can refuse a helper's start.

## The recipient's draft, 2026-12-24

Written by the recipient's harness session before the person's word reached it, standing in that
session's own notes, outside every tree; read by the keeper. A PowerShell script of 414 lines, a
hook entry for the machine-wide place set to refuse on failure, and a test file. The script reads
the command with PowerShell's own parser, a Unix shell's and cmd's forms a command at a time,
follows variables, and refuses a recursive deletion outside the open project and the temporary
folders, one whose path it cannot read, and any assignment to `$home`. By its builder's account:
60 of 61 trial commands answered right, the miss — a splatted call — mended after and the tests
not run again; about 1.2 s added to every command; empty input let through; no sight into a
script file a command runs, nor of the `Delete` tool; its judge stopped before it reported.

## The ticket and its impact, 2026-12-24

One slice, [01-0010.0125.0050 cursor-refuses-a-deletion-outside-its-project](../../tickets/01-0010.0125.0050-cursor-refuses-a-deletion-outside-its-project.md):
the guard's script in core with its tests, its install into the machine's place and its removal,
the records, and the trial in Cursor as a criterion of its own.

### Impact

Must change: the harness mechanism gains a script and its tests — the guard, which answers
Cursor's call before a shell command and installs and removes its own entry in the machine's
place — and its doc gains the rows; the hosts edge gains what is promised to a machine whose owner
turned the guard on, its invariant, and a check a host's document answers; Cursor's own document
gains that check's line, unobserved until the trial. Must verify: `mechanisms.py --check`, which
holds every script to a mechanism; `edges.py --check`; the verification set, whose discovery takes
the new test file. Every recipient receives the script at its next update, inert until its person
turns it on.

### Hidden edges

- **The machine's place is listed for managed installs.** A Cursor that does not read it leaves
  the guard installed and silent: the install claims nothing until a refusal is seen.
- **A guard that refuses on failure, and an interpreter that moves.** The entry names the
  interpreter by its full path on one machine; once that path is gone the hook fails, and every
  shell command in every Cursor project is refused until the person removes the entry. Whether
  Cursor shows a failing hook's reason is not seen.
- **The copy outside the tree goes stale.** Nothing carries a mend of core's script to the
  machine's place; the script's own report says whether the installed copy is core's.
- **Text that mentions a deletion.** A rule that reads no shell grammar refuses a commit message
  or a here-document that writes one out, and sessions in a harness tree write their commit
  messages through the shell.
- **The edge's promise of a hook that never fails the host** is a tree's promise of its own
  hooks. This hook is the machine's, turned on by its owner; the edge says whose it is.
- **How Cursor starts a hook on Windows.** Through PowerShell, where a quoted path needs the call
  operator, with input the console's code page could not read on 2026-10-03.
- **The kin ticket**, Cursor's refusal of a call naming a listed file, wires the tree's own hook
  file; the two share no file, only what the trial shows of a helper's calls.

### Leave alone

`before_tool.py`, which holds one refusal and stays so, the guard standing alone because it must
run outside every tree; the hooks' wrapper and the tree's `.cursor/hooks.json`; the recipient's
draft; Claude Code and Codex.

### Recommendation

Proceed, as one ticket. The script, its install and its records are verified offline together;
the trial stays a criterion of its own, since only a refusal seen in Cursor lets a record claim
the hold.

## The two judges, 2026-12-24

Each a subagent given the script, its tests, the rule at the script's head, the ticket's criteria
and the earlier pass, and none of the builder's conclusions. Folders in the examples are invented.

**The first pass: blocked**, seventeen findings. A sign of recursion was read only beside its
remover, so it passed when parted from it — by a bracket, by a line a comma carries over, by
another statement. Passing besides: a deletion inside quotes inside quotes, or in backticks; cmd's
switches joined (`/s/q`); a long dash for a hyphen; a splat; a listing's recursion read only as a
command's first word; `find` behind a runner; an encoded command named anywhere but first; `-rfP`;
several ways of giving `$home` a value; another language's call in other letter case; `..` after a
wildcard. A payload of undecodable bytes was read, a deeply nested one left unanswered. The
ticket's first criterion stood unproven, and the rule's *Not held* did not own the holes. 50 of
122 mutants of the script outlived its tests.

Rebuilt after it: a sign of recursion anywhere in the command holds every remover named in it; the
remover names found in the command are counted against those accounted for, and a remainder is
refused as unreadable; a payload is decoded strictly, and every fault of the guard's own refuses.

**The second pass: blocked, its findings called kin to the first's.** Closed as the first pass
wrote them: eleven of its findings. Criteria 2 and 3 met. 171 of 230 mutants killed. Passing
still, each deleting outside the project:

1. `rimraf` named with a version behind a runner: `npx rimraf@5 C:\Users\ann`, `pnpm dlx rimraf@4`,
   `bunx rimraf@5`.
2. `-s`, the listing's short name for `-Recurse` (`dir C:\Users\ann -s | del -Force`, `gci -s … |
   ri`), and shortenings of `-Depth`.
3. `$home` given a value by `Set-Variable -Scope Local home (…)`, `Set-Variable -Value x home`,
   `New-Variable -Force home x`, `sv -n home -va x`, `-OutVar home`, `Tee-Object -var home`,
   `($home) = …`, `$home, $a.b = 1, 2`.
4. cmd's `/s` joined to a switch that carries a value: `del /s/q/a:h C:\Users\ann\*`.
5. The word `recursive` before a colon (`{recursive:true}`), and deleting calls on no list:
   `[IO.File]::Delete(` in a recursive pipe, `.Delete(1)`, `Scripting.FileSystemObject`'s
   `DeleteFolder`, fs-extra's `remove(` and `emptyDirSync(`, `Deno.remove(`, Ruby's `remove_dir(`,
   Perl's `rmtree "…"`, `deleteRecursively()`, `deleteDir()`.
6. A remover's arguments taken wrongly: a piped remover whose `-Exclude` value reads as a path
   inside; `rm -r -iv build /tmp/x`, `rm -rf -- -build /tmp/x`, where a relative target is taken
   for a parameter's value.
7. Words after a closing bracket or brace, never judged: `rm -rf /tmp/x} /home/ann`,
   `rd /s /q D:\work\project\(old) C:\Users\ann`.
8. The guard's own turning off, run by an agent: `python .agents/scripts/gw/delete_guard.py
   --remove`, which names neither the copy nor the machine's folder.
9. On a POSIX machine, `..` after a link: the path is shortened before its links are resolved.

Its notes, blocking nothing: rule 4 misses the machine's folder named in pieces or through a
variable and takes its neighbours for it (`/etc/cursor-server`), and refuses a read or a mention;
refusals of what deletes nothing (`Get-Variable home`, `if [ $HOME = /root ]`); no deadline of the
guard's own — a command of 200,000 targets runs past a minute, resting on Cursor's timeout, which
nobody has observed; a refusal repeats the whole statement, however long; `--remove --place` with
the folder in other letter case would leave the entry and delete the copy; a remote shell's or
`Invoke-Command`'s body is not read; 59 mutants outlive the tests.

**What the two passes show.** Each closed finding was a form added to a list, and each pass found
forms on no list. The rule is a list of what it knows as a recursive deletion; a judge asked
whether any recursive deletion outside passes will find one while a shell, a second shell, cmd and
every language an agent can call offer forms the list lacks. *Not held* already says the last of
it: what a script file deletes is not read. What the guard is promised to hold was never decided
apart from the form of its rule.

## The decision and the mending, 2026-12-25

**The person's words**, 2026-12-25, to the two decisions as the keeper put them with its advice:
*«согласем с советом»*. Asked: what the guard is promised to hold — (a) the forms its rule names
and no more, (b) every deletion, recursive or not, (c) no guard that reads commands — advised (a);
and whether rule 4 stays, with the guard's own `--install` and `--remove` held from an agent —
advised to keep it and hold the two.

**Before the mending**, the second pass's findings tried against the script as it stood: of 35
commands, 34 passed and one was refused. None had been mended.

**Mended, each form a test first and seen failing** (48 failures of the guard's tests, every one a
new case), by the second pass's numbers:

1. A remover's name loses an `@version` behind it.
2. `-s` beside a listing is a sign of recursion; `-Depth` is read shortened to three letters or
   more. `-De` passes: PowerShell itself refuses it as ambiguous.
3. `$home` bracketed; a list whose other names carry a member or an index; beside `Set-Variable`,
   `New-Variable`, `sv` or `nv` the word `home` on its own anywhere, no parameter read, so that
   `Set-Variable -Name x -Value home` is refused too; a parameter that writes a variable read
   short and shortened.
4. cmd's `/s` in a run of switches that carry values.
5. `recursive` before a colon; `::Delete(` as a remover; the calls named: `DeleteFolder(`,
   fs-extra's `remove(` and `emptyDir(`, `Deno.remove(`, `remove_dir`, `rmtree "`,
   `deleteRecursively(`, `deleteDir(`, `.Delete(` with any argument.
6. A dash word made of `rm`'s flags takes no value; after `--` every word is a target; a
   parameter's value that could be a path is judged as a target and names none, so a piped
   remover with `-Exclude` alone is refused as naming no target.
7. Words after the bracket that closes a deletion refuse it, a redirection and what carries a
   block on (`catch`, `finally`, `else`, `elseif`) aside.
8. The script named with `--install` or `--remove` is refused; the machine's folder is matched
   with a boundary, so `/etc/cursor-server` passes.
9. A path's `..` and links are resolved by the disk where the paths are the machine's own.

Besides, from the pass's notes: an install's entry is known by its folder in other letter case on
Windows. A loss met in the mending and mended with a test: `set -Value x -Name home` had begun to
pass.

**Not taken, from the pass's notes**: the machine's folder named in pieces or through a variable,
written into *Not held*; refusals of what deletes nothing (`Get-Variable home`); a deadline of the
guard's own; a refusal that repeats a long statement; a remote shell's body; the mutants that
outlive the tests.

**Run**: the guard's tests on this machine, Windows, 48 with one skipped — `..` after a link is
tried only where the paths are POSIX; the same tests on Linux, in a container with no network and
the scripts mounted for reading only, 48 with the three of Windows skipped, the link's test among
those that ran and passed; the whole suite, 1749 tests, none failing.

**Tried besides**, by hand, the forms an agent writes daily: a deletion inside `if (...) { ... }`
with `; echo done`, a new line or an `else` after it, inside `ForEach-Object { ... }` with a pipe
after, inside `try { ... } catch { ... }`, and POSIX's `( ... ) && echo ok`, `{ ...; } && ...`
and `if ...; then ...; fi` pass. Refused as unreadable: `(Remove-Item ...) -and (echo ok)` and
`x=$(rm -rf /tmp/x) y`.

## The hold, found short by the maintenance pass — 2026-12-25

The pass with no person, sweeping through f8a0be5f, found that the hold on the machine's own place
refused only the bare `--install`: the same place given by `--place` was installed into, and the
test tried the bare call alone. Read here in the code, and so. Mended, the test first: an install is
refused wherever its place resolves to the machine's own, however named; into another folder it
installs as before. The guard's tests: 50 ran, 1 skipped, on this machine. The machine's own place
held nothing before or after.

## The third judge — 2026-12-25

A subagent, briefed with the promise of decision 4, the two earlier passes and what blocks, and
never with the builder's conclusion. Its verdict: blocking. It read the script as committed and,
the hold on the machine's own place being mended under it, the mended script too; every command
below was run again on the mended one. It changed nothing in the tree.

What it found holding: the accident's command is refused and names `$home`; every ordinary
recursive deletion inside the project or a temporary folder that it tried passes; criteria 2 and 3
are met and proven by the tests; no input was found on which the guard allows where it could not
decide; install, status and remove behave as the rule's head and the ticket say, in a stand-in
place; the hold on the machine's own place, in its mended form, is held by its tests.

What blocks — forms the rule's own words cover, which pass. The home in its examples is
`C:\Users\ann` or `/home/ann`, the project `D:\work\project` or `/work/project`.

1. cmd's `/s` in a run of switches, where the run holds `/a` written without a colon:
   `del /s/q/ah C:\Users\ann\*`, `del /ah/s …`, `del /s/a-h …`, `erase /ah/s …`,
   `cmd /c "del /ah/s/q …"`. The colon is optional by cmd's own help. Kin to the second pass's
   `/s/q/a:h`.
2. After a bracket that closes the command, a redirection or a carry-on word and then another
   target: `rd /s /q D:\work\project\(old) 2>nul C:\Users\ann`, `… catch C:\Users\ann`,
   `rm -rf /tmp/x} 2>/dev/null /home/ann`, `rm -rf /tmp/x}} /home/ann`. Only the first word after
   the bracket is read. Kin to the second pass's target after a closing bracket.
3. cmd's `;` between two targets with a space after it: `rd /s /q D:\work\project\x ; C:\Users\ann`.
   The glued form is refused. It deletes outside only where the command reaches cmd.
4. `$home` given a value in forms the first rule's words cover: `($home, $a) = 1, 2`,
   `$home, ($b) = 1, 2`, `$home, $b[$c[0]] = 1, 2`; `foreach (${home} in $x) {}`,
   `foreach ($global:home in $x) {}`; `set home` at a command's end; and parameters that write a
   variable which the code does not list — `-SessionVariable`, `-sv`, `-StatusCodeVariable`,
   `-ResponseHeadersVariable`, `-BindingVariable`. Kin to both passes' ways of giving `$home` a
   value.
5. The machine's place in an ordinary quoting: `cat /Library/Application\ Support/Cursor/hooks.json`,
   the same with `' '` for the space, and the Windows place with doubled backslashes inside another
   language's call. The macOS place has no test. Kin to nothing earlier.
6. Criterion 1 unproven for forms the lists name: with any one of these taken out of the code,
   every test still passes — the word `recurse` as a sign, a splat as a sign, `-s` beside `ls`,
   the guard's own copy named alone, `^` and `>` in a target, and the scopes `script`, `local` and
   `private`. Of 236 single mutants 39 survive.
7. The rule's *Not held* names none of the above, so its reader takes them as held. What *Not
   held* does say agrees with the code.

Its notes, blocking nothing: more forms on no list that pass — `++$home`, `Set-Variable` with a
scope in the name, a cmd switch glued behind the target, deleting calls of other languages written
through another name, the machine's place in other spellings, the guard turned off through its
own module; refusals of what deletes nothing — `Get-Variable home`, a deletion of one file beside
any dash word holding `r`, a remover's name in a search or a branch name; no deadline of the
guard's own, the time growing with the square of a comma list's length, past the entry's thirty
seconds at some five thousand variables; the turn-off command printed after an install into a
chosen place carries no `--place`; the entry's `timeout` and the hook file's leading mark have no
test.

What it ran: some 1,600 commands through the reading, 58 payloads through the guard as a process,
15 stand-in places for install, status and remove, 237 mutants; a parser's reading of 22
PowerShell forms and cmd's and bash's of a few, deleting nothing. Not tried: the bare `--install`,
which the host's own check refused it; anything inside Cursor; a real deletion; PowerShell 7;
macOS and Linux otherwise than through the script's POSIX branch on Windows.

Three passes, three blocks, each of the same making: the rule speaks of kinds, the code holds
lists, and a judge finds the member of a kind that no list holds.

## The third pass mended, and the fourth judge — 2026-12-25

**Mended, each form a test first and seen failing** (66 failures of the guard's tests on the
script as it stood, every one a new case), by the third pass's numbers:

1. cmd's switches are read as a kind — `/p`, `/f`, `/s`, `/q`, and `/a` with its attributes, a
   colon or none — wherever a word holds them: in a word that opens with a slash, glued to a
   remover's name, or in the run that closes a target; a target with switches glued behind it is
   judged as written and again without them; a slash word cmd does not know is judged as a target.
2. A bracket that ends a deletion must close one the command opened, and from it to the command's
   next end nothing may stand but brackets closing likewise, redirections with where they lead,
   and a carry-on word with its types straight before the bracket of its block.
3. Where cmd's `/s` stands in the command, a remover of cmd's ended by a `;` is refused.
4. `$home` anywhere on the left of a list; stepped by `++` or `--`; in any scope; as the variable
   of a `foreach` however written; `set home` alone; any parameter whose name holds `var`, the
   short names with `-sv` among them, and a shortening of nine named parameters.
5. The machine's place is known by its names with nothing between them but separators, quotes,
   escapes, dots and what closes a variable; a call of the script's `install(` or `remove(` is
   refused with its `--install` and `--remove`.
6. A test for each of the six forms named, and for the entry's `timeout`, a hook file's leading
   mark, and the turn-off command printed after an install into a chosen place, which now carries
   its `--place`.
7. The rule's head rewritten whole to the code, and *Not held* given what stays: a block carried
   on after a closing brace under a shell that takes the brace for a letter; a parameter shortened
   below the letters named; the machine's place in pieces, through a variable or by a disk's
   short name; the guard turned off by its own code under another name.

**Run**: the guard's tests on Windows, 64 with one skipped; on Linux, in a container with no
network and the scripts mounted for reading only, 64 with three skipped; the nine checks; the
whole suite, 1765 tests, none failing. Committed as `4ca175d4`.

**Tried besides**, by hand, on the script before the mend and after it: the ordinary forms of the
earlier trial still pass. Refused where nothing is deleted outside, and left so: `if exist X rd
/s /q X`, unreadable before the mend and after it; `rd -Recurse D:/work/project/s`, a folder
named as one of cmd's switches straight under the project, refused since the mend; a search for
`install(` that names the script, refused since the mend; `/etc/cursor.d`, taken for the machine's
place, the dot left in because Windows drops one at a name's end.

**The fourth judge.** A subagent, briefed with the rule at the script's head, the ticket's
criteria, the person's five decisions, the three earlier passes and what blocks, and never with
the builder's conclusion. It read the two files as they stood before the commit, which are those
of `4ca175d4`, and changed nothing in the tree. Its verdict: blocking, kin to the third pass. The
home in its examples is `C:\Users\ann` or `/home/ann`, the project `D:\work\project` or
`/home/ann/project`.

What it found holding: every form of the third pass's findings 1 to 5 that it tried is refused;
the accident's command is refused and names `$home`; of 508 ordinary commands none went against
expectation; 51 payloads through the script, the empty, the cut and the deeply nested among them,
were each refused; install, status and remove in 12 stand-in places did as the rule's head says.

What blocks:

1. `*>` among a remover's arguments is passed over as a redirection:
   `rm -rf /home/ann/project/build *>/dev/null`, `rm -rf /tmp/x *> /dev/null`,
   `del /s /q D:\work\project\build\*.tmp *>nul`, `rd /s /q D:\work\project\build *>nul`, and
   through the script's own call, which answered `allow`. Under PowerShell `*>` redirects every
   stream; bash and cmd read `*` as a target and a redirection after it. Tried by the judge in its
   own scratch folder: bash emptied the folder it ran in, cmd deleted every file under it. The
   rule's words that cover it: *Its targets: every word that is no parameter*, and *Written out*,
   which bars `>`. The code stood so at the first build. Kin to the third pass's finding 2 and
   the second's finding 6; new in that the redirection's own word carries the target.
2. `$home` given a value in forms rule 1's words cover: `Set-Item variable:global:home x`,
   `Set-Content variable:script:home x`, `New-Item variable:global:home -Value x`; `set
   global:home x`; `$home ++`, `++ $home`, `$home --`. None is what an agent writes by mistake,
   and the judge says so. Kin to the third pass's finding 4.
3. Criterion 1's last clause unproven: of 528 single mutants of the script 271 outlive the tests,
   most of them only refusing more. Of the rest, forms the lists name which the code refuses and
   no test holds: eight of the nine shortened parameters that write a variable; `rmdir` and
   `erase` glued to their switches, and a glued name with one switch; `/p` behind a target and
   the attributes of `/a` other than `h`; a `;` inside a target; a quote, a backtick, a caret or
   a closing bracket between the names of the machine's place. In the main the forms the last
   mend added. Kin to the third pass's finding 6.
4. The rule's text misleads a careful reader in three places: it names a redirection only after
   a closing bracket; *Written out: … or a quote* reads as though a quoted target were refused,
   and it passes, rightly; *in any case and scope* against the forms of 2; and *Not held* owns
   none of 1 and 2. Kin to the third pass's finding 7.

Its notes, blocking nothing: no deadline of the guard's own, the reading quadratic in places — a
command of 120,000 characters unanswered in a minute — the refusal then resting on Cursor
honouring the entry's timeout, which nobody has seen; an install with a relative `--place`
followed by a removal with the full one leaves the entry and deletes the copy, after which
Cursor refuses every command; the hold on the machine's own place does not know it by a device
path, a share's path or with a dot or a space at its end; decision 5's *its own files* against
rule 4's *the guard's own copy* — a command that names the script in a tree passes; refusals of
what deletes nothing (`Get-Variable home`, `if exist X rd /s /q X`, `rm -rf /tmp/*`, the user's
own Cursor settings on macOS); forms on no list that pass, no finding by decision 4 (`$home[0] =
1`, `param($home)`, the machine's place through `Join-Path` or a wildcard, the script with
`-remove`); a quoted redirection sign among the targets.

What it ran: the guard's 64 tests; 1,416 commands through the reading and 36 more to confirm the
findings; 51 payloads through the script; 12 stand-in places; 528 mutants in a copy of its own;
bash, cmd and Windows PowerShell 5.1 in its scratch folder alone. Not tried: whether cmd takes
`/sq` for two switches, which the host's own check refused it; anything inside Cursor;
PowerShell 7; macOS and Linux otherwise than through the script's branch on Windows; the
machine's own place.

**Tried again by the builder**: the commands of findings 1 and 2 pass on `4ca175d4`; those of
finding 3 are refused, as the judge says.

**What the four passes show.** Two before decision 4 found forms on no list. Decision 4 promised
the forms the rule names; the two since found that the rule names kinds in words and the code
holds lists, and that each form a mend adds comes without its kin's tests. The one finding of
four passes that deletes outside by an agent's plain mistake — `*>` carried from PowerShell into
bash — stood in what the rule lets through from the first build, and three judges read past it.
The breaker tripped on the fourth pass; what form the rule takes is put to the person.
