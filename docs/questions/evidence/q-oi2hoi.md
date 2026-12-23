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
