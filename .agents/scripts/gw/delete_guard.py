# Mechanism: harness
r"""The deletion guard: what Cursor's call before a shell command is answered with, on a machine
whose owner turned the guard on.

    python delete_guard.py                           (Cursor's call: its payload on standard input)
    python delete_guard.py --install [--place DIR]   (the owner's command: turns the guard on)
    python delete_guard.py --remove [--place DIR]    (the owner's command: turns it off)
    python delete_guard.py --status [--place DIR]

The rule, whole. A command is refused when it

1. gives a value to PowerShell's `$home`: by an assignment, alone or bracketed (`$home = ...`,
   `($home) = ...`, `$home ??= ...`); anywhere on the left of a list, which is `$home`, a comma
   and an `=` further on with no statement's end, brace or quote between them
   (`$home, $x.y = ...`, `($home, $a) = ...`); by `++` or `--` before it or behind it; in any
   case and scope; by `Set-Variable`, `New-Variable`, `sv` or `nv` with the word `home` standing
   on its own anywhere in the command, a scope before it or not, no parameter of theirs read; by
   `set home`, or `set` with `-Name home`; by a parameter that writes a variable, which is any
   whose name holds `var` (`-OutVariable home`, `-SessionVariable home`, `-var home`), the short
   names `-ov`, `-ev`, `-wv`, `-iv`, `-pv` and `-sv`, and a shortening to three letters or more
   of `-OutVariable`, `-ErrorVariable`, `-WarningVariable`, `-InformationVariable`,
   `-PipelineVariable`, `-SessionVariable`, `-StatusCodeVariable`, `-ResponseHeadersVariable`
   or `-BindingVariable`; through the `variable:` drive; or as the variable of a `foreach`.
   PowerShell keeps that name for the user's own folder and refuses the value, and what follows
   runs on that folder. `$env:HOME` is another variable and passes, and so does cmd's
   `set HOME=...`.

2. deletes recursively, unless every deletion in it stands as a command of its own with every
   target written out in full inside the open project or a temporary folder.
   - The removers: `Remove-Item`, `rm`, `ri`, `del`, `erase`, `rd`, `rmdir`, `rimraf`, each also
     with a version behind it (`rimraf@5`); `find` with `-delete` or `-exec rm`; and a
     `.Delete(` or `::Delete(` call.
   - A sign of recursion anywhere in the command holds every remover in it to this: `-Recurse`
     or a shortening of it, with a value or without (`-Recurse:$true`); `--recursive` or a
     shortening; cmd's `/s`, in a word that opens with a slash (`/s`, `/s/q`, `/q/ah/s`) or in
     the run of cmd's switches that closes a word (`C:\x/s/q`); a cluster of flags holding `r`
     or `R`, which is any dash word with an `r` that the guard does not know as a parameter or an
     operator of PowerShell's; `-Depth` or a shortening of three letters or more; `-s` beside a
     listing (`Get-ChildItem`, `gci`, `dir`, `ls`), where it is the listing's `-Recurse`; a
     splat (`@name`); `find`; `rimraf`; the words `recurse` and `recursive`, a colon and a value
     behind them or not. A command with a remover and no such sign passes.
   - cmd's switches: `/p`, `/f`, `/s`, `/q`, and `/a` with its attributes (`/a:h`, `/ah`,
     `/a-h`); a remover of cmd's — `del`, `erase`, `rd`, `rmdir` — is read with them glued to
     its name (`rd/s/q`).
   - A command of its own: the remover is the first word of a statement — not inside quotes or
     backticks, not after another program — with none of its arguments bracketed, braced or
     carried over a line by a comma. A bracket that ends it closes one the command opened, and
     from that bracket to the command's next end — a `;`, a `|`, an `&`, a line's end — nothing
     stands but brackets closing likewise, a redirection with where it leads, and after those a
     word that carries a block on (`catch`, `finally`, `else`, `elseif`, `while`, `until`), a
     type or several behind it (`catch [System.IO.IOException]`), straight before the bracket
     that opens its block. Where cmd's `/s` stands in the command, a remover of cmd's is not
     ended by a `;`, which cmd reads as a space between two targets. For `find`: `-delete`, or
     `-exec rm` with flags, `{}` and its end, and nothing else run.
   - Its targets: every word that is no parameter. A dash word made only of `rm`'s flags takes no
     value, so the word after it is a target; after `--` every word is one; the value of a
     parameter that could be a path is judged as a target. For a remover of cmd's, a word made
     only of cmd's switches is no target and any other slash word is one; where cmd's `/s`
     stands in the command, a target with cmd's switches glued behind it is judged as written
     and again without them (`rd D:\x/s/q` deletes `D:\x`).
   - Written out: no variable, no `~`, no `%NAME%`, no substitution, none of
     `` $ ` ^ ! = < > # ; `` or a quote.
   - In full: `C:\...` or `C:/...`, or Git Bash's `/c/...`, on Windows; from `/` elsewhere.
   - Inside: strictly under one of the folders Cursor has open or a temporary folder, once `..`
     and the links the disk holds are resolved; never one of those folders itself. With a
     wildcard, the folder before the wildcard is what is judged, and a `..` after it is refused.
     A folder that is a drive's root, the user's own folder or a folder holding it counts for
     nothing, and where the user's folder is not known no folder counts.
   - It names a target: a remover with none takes its targets from a pipe.
   - A program's own deletion passes where it is the program's own word: `git rm`, `docker rm`,
     `podman rm`, `gsutil rm`, `aws s3 rm`, and `npm`, `pnpm`, `yarn` or `bun` installing or
     removing a package of a remover's name.

3. deletes a tree by a means the guard cannot read: PowerShell given an encoded command; or a
   tree-deleting call of another language or of .NET written in the command (`rmtree(`,
   `rmtree "`, `rmSync(`, `rmdirSync(`, `removeSync(`, `fs.rm(`, `fs.rmdir(`, `promises.rm(`,
   `fs.remove(`, `fse.remove(`, `'fs-extra').remove(` with its quote escaped or not,
   `emptyDir(`, `emptyDirSync(`, `Deno.remove(`, `remove_tree(`, `remove_dir_all(`,
   `remove_dir`, `RemoveAll(`, `rm_rf`, `rm_r`, `deleteRecursively(`, `deleteDir(`,
   `DeleteFolder(`, `Directory]::Delete(`, `DeleteDirectory(`, `.Delete(` given an argument).

4. names the guard's own copy; or the folder the machine's hook file stands in — `ProgramData`
   or `ALLUSERSPROFILE`, `/etc`, or `/Library/Application Support`, and then `Cursor`, with
   nothing between the names but separators, quotes, escapes, dots and what closes a variable
   (`C:\ProgramData\Cursor`, `%ProgramData%\Cursor`, `C:\\ProgramData\\Cursor`,
   `/Library/Application\ Support/Cursor`); or this script with `--install` or `--remove`, or
   with a call of its `install(` or `remove(`: the guard is the owner's to turn on and off, from
   a terminal of their own.

Text that only mentions such a thing — a commit message, a search for it, a comment after a
deletion — is refused the same: the guard reads no shell's grammar. A call the guard cannot read
is refused, and so is any fault of its own.

What is promised: the guard holds the forms this rule names, and no more. The lists above are the
promise. A recursive deletion written in a form on none of them passes; the form joins its list
when it is met. What holds the rest is a sandbox the commands run in, never this reading.

Not held: a recursive deletion in a form no list above names; a deletion with no sign of
recursion, PowerShell's own asking before it deletes a folder with children standing in; a flag
carried in a variable (`rm $flags x`); what a script file deletes when a command runs it; another
program's own deletion (`git clean`, `robocopy /MIR`, a package manager's script); a link inside
a deleted folder that leads out of it; a folder moved into a temporary folder and deleted there;
a block carried on after a deletion's closing brace under a shell that takes that brace for a
letter (`{ rm -r a } else { b; }` under bash, where `b` is a target); a parameter that writes a
variable, of a name on no list here, shortened until it holds no `var`; a parameter or a sign
shortened below the letters the rule names; a call of another language under a name of the
caller's own; the folder the machine's hook file stands in, named in pieces, through a variable
of the caller's own or by the short name a disk gives it (`PROGRA~3`); the guard turned off by
its own code read under another name; Cursor's own tool for deleting a file; a command written
to hide what it does. The guard reads what an agent writes by mistake.

The script stands alone and imports nothing of core: its installed copy runs outside every tree.
"""

from __future__ import annotations

import codecs
import json
import ntpath
import os
import posixpath
import re
import shutil
import sys
import tempfile
from pathlib import Path
from typing import NamedTuple

USAGE = "usage: delete_guard.py | delete_guard.py --install|--remove|--status [--place DIR]"
EVENT = "beforeShellExecution"
COPY = "gw_delete_guard.py"


def main(argv: list[str]) -> int:
    """Answers Cursor's call, or runs one of the owner's commands. A call is always answered and
    exits clean; an owner's command that could not be carried out says why and exits 1."""
    if not argv:
        try:
            answer = answer_to(_the_payload())
        except BaseException as fault:  # noqa: BLE001  (whatever broke, the answer is a refusal)
            answer = _refusal_of(Refusal("fault", type(fault).__name__))
        sys.stdout.write(json.dumps(answer))
        return 0
    if argv[0] in _THE_OWNERS and (len(argv) == 1 or (len(argv) == 3 and argv[1] == "--place")):
        place = Path(argv[2]) if len(argv) == 3 else _the_machines_place()
        if argv[0] == "--install" and _is_the_machines(place):
            print(_NOT_YET_FOR_A_MACHINE, file=sys.stderr)
            return 1
        try:
            print(_THE_OWNERS[argv[0]](place))
        except (_Unreadable, OSError) as refused:
            print(f"delete_guard: {refused}", file=sys.stderr)
            return 1
        return 0
    print(USAGE, file=sys.stderr)
    return 2


# TODO q-oi2hoi how-does-cursor-refuse-an-agents-command-that-deletes-a-folder-outside-its-project-a-helpers-command:
# goes, with the refusal in `main`, once a judge passes the guard.
_NOT_YET_FOR_A_MACHINE = (
    "delete_guard: not turned on: no judge has passed the guard yet. Into a folder of your choosing it "
    "still installs: --install --place DIR"
)


# TODO q-oi2hoi how-does-cursor-refuse-an-agents-command-that-deletes-a-folder-outside-its-project-a-helpers-command:
# the payload's fields and the answer's form are read from a page that documents another product
# in Cursor's format; the trial in Cursor corrects them.
def answer_to(payload: str | None) -> dict[str, str]:
    """Cursor's answer to one call: `allow`, or `deny` with what the person and the agent are
    told. A payload that cannot be read — `None` stands for one — and any fault here are answered
    with a refusal: a guard that cannot decide refuses. The call's form is on trial until it is
    seen in Cursor."""
    try:
        call = json.loads(payload)
        command, roots = call["command"], call.get("workspace_roots") or []
        if not isinstance(command, str):
            raise TypeError("the command is no text")
    except Exception as unread:  # noqa: BLE001  (however it fails to read, it is not read)
        return _refusal_of(Refusal("unread call", type(unread).__name__))
    try:
        roots = [root for root in roots if isinstance(root, str)]
        found = refusals(command, roots, _temporary_folders(), os.path.expanduser("~"), os.name == "nt")
    except Exception as fault:  # noqa: BLE001  (whatever broke, the command is not let through)
        return _refusal_of(Refusal("fault", f"{type(fault).__name__}: {fault}"))
    return _refusal_of(found[0]) if found else {"permission": "allow"}


class Refusal(NamedTuple):
    """One reason a command is refused: its kind — `home`, `outside`, `not written out`,
    `unreadable`, `the guard`, and for a call `unread call` or `fault` — and what it was read
    from."""

    kind: str
    what: str


def refusals(command: str, roots: list[str], temporary: list[str], home: str, windows: bool) -> list[Refusal]:
    """Every reason the rule refuses a command for, in the rule's order; none where it passes.
    `roots` are the folders the host has open, `temporary` the temporary folders, `home` the
    user's own folder, and `windows` says which form a full path takes."""
    text = _as_a_shell_takes_it(command)
    return [
        *_values_given_to_home(text),
        *_recursive_deletions(text, _Places(roots, temporary, home, windows)),
        *_trees_deleted_by_other_means(text),
        *_the_guards_own_named(text),
    ]


_WHY = {
    "home": "It gives a value to $home, the name PowerShell keeps for the user's own folder: the value is "
    "refused and what follows runs on that folder. Use another name.",
    "outside": "It deletes a folder whole outside the open project and the temporary folders, or one of "
    "those folders itself: {what}",
    "not written out": "It deletes recursively and a target is not written out in full: {what} - write "
    "every target as a full path inside the open project or a temporary folder, in a command of its own.",
    "unreadable": "It holds a recursive deletion the guard cannot read - inside quotes, after another "
    "program, bracketed, or in another language: {what} - run the deletion as a command of its own, "
    "every target a full path inside the open project or a temporary folder.",
    "the guard": "It names the guard's own files, or turns the guard on or off ({what}): that is the "
    "owner's, from a terminal of their own.",
    "unread call": "The guard could not read this call ({what}), and it refuses what it cannot read.",
    "fault": "The guard failed on this call ({what}), and it refuses where it cannot decide.",
}
_TO_THE_AGENT = (
    " Do not reach the same deletion another way - a script file, another shell, another language. If a "
    "folder outside the project must go, give the person its full path and let them delete it."
)
_TO_THE_AGENT_OF_A_BROKEN_GUARD = " Run nothing more in the shell and tell the person: the guard is theirs to mend."
_TO_THE_OWNER_OF_A_BROKEN_GUARD = (
    " It is yours to mend, or to turn off from a terminal of your own: delete_guard.py --remove."
)


def _refusal_of(refusal: Refusal) -> dict[str, str]:
    why = _WHY[refusal.kind].format(what=refusal.what)
    broken = refusal.kind in ("unread call", "fault")
    return {
        "permission": "deny",
        "user_message": f"The deletion guard refused a command. {why}"
        + (_TO_THE_OWNER_OF_A_BROKEN_GUARD if broken else ""),
        "agent_message": f"Refused by this machine's deletion guard. {why}"
        + (_TO_THE_AGENT_OF_A_BROKEN_GUARD if broken else _TO_THE_AGENT),
    }


def _the_payload() -> str | None:
    """The host's payload as it wrote it, decoded by its own mark and never in the console's code
    page, which Cursor on Windows was seen to write past. Bytes that are no text of that form are
    no payload: replaced, two folders' names could read as one."""
    try:
        raw = sys.stdin.buffer.read()
        if raw.startswith((codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE)):
            return raw.decode("utf-16")
        return raw.decode("utf-8-sig")
    except (OSError, ValueError, AttributeError):
        return None


def _temporary_folders() -> list[str]:
    if os.name == "nt":
        return [tempfile.gettempdir(), os.path.join(os.environ.get("SystemRoot", r"C:\Windows"), "Temp")]
    return [tempfile.gettempdir(), "/tmp", "/var/tmp"]


# --- the command as it is read


def _as_a_shell_takes_it(command: str) -> str:
    """The command with what a shell reads as the same thing made the same: PowerShell takes the
    long dashes for a hyphen and the curled quotes for quotes; a line carried on by a backtick, a
    backslash or a caret is one line; cmd takes its switches glued to a remover's name."""
    text = command.translate(_READ_ALIKE)
    text = re.sub(r"[`\\^]\r?\n", " ", text)
    return _A_REMOVER_OF_CMD_GLUED_TO_ITS_SWITCHES.sub(r"\1 ", text)


# cmd's switches for its removers: `/p`, `/f`, `/s`, `/q`, and `/a` with its attributes.
_A_SWITCH_OF_CMD = r"/(?:[pfsq?]|a:?[rhsaoil-]*)"
_A_REMOVER_OF_CMD_GLUED_TO_ITS_SWITCHES = re.compile(
    rf"(?<![\w.\\/-])(rd|rmdir|del|erase)(?=(?:/[a-z?]|{_A_SWITCH_OF_CMD})(?:[/\s]|$))", re.IGNORECASE
)
_READ_ALIKE = {
    0x2013: "-", 0x2014: "-", 0x2015: "-", 0x2212: "-", 0x00A0: " ",
    0x201C: '"', 0x201D: '"', 0x201E: '"', 0x2018: "'", 0x2019: "'", 0x201A: "'", 0x201B: "'",
}  # fmt: skip
# Every word of the command whatever holds it: quotes, backticks, brackets and commas only part
# words here, so a deletion written inside any of them is still met.
_BETWEEN_WORDS = re.compile(r"[\s;|&(){}\[\]'\"`,=<>]+")


def _every_word(text: str) -> list[str]:
    return [word for word in _BETWEEN_WORDS.split(text) if word]


class _Statement(NamedTuple):
    """One statement of the command: its words as written, their quotes taken off; the character
    that ended it; and, where that is a closing bracket, whether it closes one the command
    opened."""

    written: list[str]
    ended_by: str
    closes: bool

    @property
    def words(self) -> list[str]:
        """Its words from its command on: a shell's keyword or a `NAME=value` before it dropped."""
        return _from_its_command(self.written)


def _statements(text: str) -> list[_Statement]:
    """The command cut at `;`, `|`, `&`, a line's end and a bracket or brace outside quotes. No
    shell's grammar is read; `{}`, a `;` or a bracket after a backslash, and the `&` of a
    redirection are words' own. A quote one shell escapes ends the quoted text early, which only
    makes the guard refuse more."""
    statements: list[_Statement] = []
    opened: list[str] = []
    words: list[str] = []
    word: list[str] | None = None
    quote = ""
    at = 0
    while at < len(text):
        char, before, after = text[at], text[at - 1 : at], text[at + 1 : at + 2]
        at += 1
        if quote:
            if char == quote:
                quote = ""
            else:
                word.append(char)
            continue
        if char in "'\"":
            quote = char
            word = word if word is not None else []
            continue
        if char == "{" and after == "}":
            word = [*(word or []), "{}"]
            at += 1
            continue
        a_words_own = (char in "();" and before == "\\") or (char == "&" and (before == ">" or after == ">"))
        ends = char in ";|&\n(){}" and not a_words_own
        if ends or char.isspace():
            if word is not None:
                words.append("".join(word))
                word = None
            if ends:
                closes = bool(opened) and opened[-1] == _WHAT_IT_CLOSES.get(char)
                if closes:
                    opened.pop()
                elif char in _WHAT_IT_CLOSES.values():
                    opened.append(char)
                statements.append(_Statement(words, char, closes))
                words = []
            continue
        word = word if word is not None else []
        word.append(char)
    if word is not None:
        words.append("".join(word))
    statements.append(_Statement(words, "", False))
    return statements


_WHAT_IT_CLOSES = {")": "(", "}": "{"}
_KEYWORDS = frozenset({"then", "do", "else", "elif", "if", "while", "until", "!"})


def _from_its_command(words: list[str]) -> list[str]:
    at = 0
    while at < len(words) and (words[at] in _KEYWORDS or re.match(r"[A-Za-z_]\w*=", words[at])):
        at += 1
    return words[at:]


def _name(word: str) -> str:
    """A command's word as the name of its program: no folder, no case, no `.exe`, no `@` of cmd
    before it and no `@version` a runner is given behind it."""
    named = re.split(r"[\\/]", word.lstrip("@"))[-1].lower().split("@")[0]
    return re.sub(r"\.(exe|cmd|bat)$", "", named)


# --- rule 1: a value given to `$home`

_A_HOME = r"\$\{?(?:(?:global|script|local|private|variable):)?home\}?"
_A_SCOPE = r"(?:(?:global|script|local|private):)?"
# In a list `$home` is given a value wherever it stands on the left: last, it is followed by the
# `=`; before that, by a comma and an `=` further on in the same statement.
_HOME_GIVEN_A_VALUE = re.compile(
    rf"""{_A_HOME}[\s)]*(?:[-+*/%]|\?\?)?=(?!=)"""
    rf"""|{_A_HOME}[\s)]*,(?:[^=;|&\n{{}}'"]|\$\{{[\w:]+\}})*=(?!=)"""
    rf"""|{_A_HOME}(?:\+\+|--)(?![\w-])"""
    rf"""|(?<![\w-])(?:\+\+|--){_A_HOME}(?![\w.:])"""
    r"""|\bset\s+['"]?home['"]?(?![\w.=-])"""
    r"""|\bvariable:[\\/]?home(?![\w.])"""
    rf"""|\bforeach\s*\(\s*{_A_HOME}(?![\w.])""",
    re.IGNORECASE,
)
_HOME_AFTER_A_PARAMETER = re.compile(
    rf"""-([a-z]+)(?::|\s)\s*['"]?\+?{_A_SCOPE}home['"]?(?![\w.])""", re.IGNORECASE
)
_WRITE_A_VARIABLE = (
    "variable", "outvariable", "errorvariable", "warningvariable", "informationvariable", "pipelinevariable",
    "sessionvariable", "statuscodevariable", "responseheadersvariable", "bindingvariable",
)  # fmt: skip
_THEIR_SHORT_NAMES = frozenset({"ov", "ev", "wv", "iv", "pv", "sv"})
_GIVE_A_VARIABLE_A_VALUE = frozenset({"set-variable", "new-variable", "sv", "nv"})
_BETWEEN_WORDS_OF_POWERSHELL = re.compile(r"[\s;|&(){}\[\]'\"`,]+")
_HOME_ON_ITS_OWN = re.compile(rf"(?:-[a-z]+:)?{_A_SCOPE}home", re.IGNORECASE)


def _values_given_to_home(text: str) -> list[Refusal]:
    """Rule 1, one reason at most. No command's parameters are read: beside a command that gives
    a variable a value, the word `home` on its own is taken for the variable's name."""
    given = _HOME_GIVEN_A_VALUE.search(text)
    if given:
        return [Refusal("home", given.group(0).strip())]
    words = [word.lower() for word in _BETWEEN_WORDS_OF_POWERSHELL.split(text) if word]
    for after in _HOME_AFTER_A_PARAMETER.finditer(text):
        written = after.group(1).lower()
        if _writes_a_variable(written) or ("set" in words and "name".startswith(written)):
            return [Refusal("home", after.group(0).strip())]
    gives = [word for word in words if word in _GIVE_A_VARIABLE_A_VALUE]
    if gives and any(map(_HOME_ON_ITS_OWN.fullmatch, words)):
        return [Refusal("home", f"{gives[0]} ... home")]
    return []


def _writes_a_variable(written: str) -> bool:
    """A parameter that writes a variable: by what its name says, by its short name, or
    shortened as PowerShell lets it be."""
    return (
        "var" in written
        or written in _THEIR_SHORT_NAMES
        or (len(written) >= 3 and any(name.startswith(written) for name in _WRITE_A_VARIABLE))
    )


# --- rule 2: a recursive deletion

_REMOVERS = frozenset({"remove-item", "rm", "ri", "del", "erase", "rd", "rmdir", "rimraf"})
_REMOVERS_OF_CMD = frozenset({"del", "erase", "rd", "rmdir"})
_ONLY_SWITCHES_OF_CMD = re.compile(rf"(?:{_A_SWITCH_OF_CMD})+", re.IGNORECASE)
_SWITCHES_OF_CMD_BEHIND_A_WORD = re.compile(rf"(.*?)((?:{_A_SWITCH_OF_CMD})+)", re.IGNORECASE)
_THE_SIGN_OF_CMD = re.compile(r"/s(?=[/:]|$)", re.IGNORECASE)
_A_METHODS_DELETE = re.compile(r"(?:\.|::)delete\s*\(", re.IGNORECASE)
_LISTINGS = frozenset({"get-childitem", "gci", "dir", "ls"})
_A_LISTINGS_OWN_SIGN = re.compile(r"-s(?::.*)?", re.IGNORECASE)
# What may follow a bracket that closes a deletion of its own, besides a redirection: a word that
# carries a block on, a type or several behind it, straight before the bracket that opens the block.
_CARRIES_A_BLOCK_ON = frozenset({"catch", "finally", "elseif", "else", "while", "until"})
_A_TYPE = re.compile(r"\[[\w.]+\],?")
_REDIRECTION = re.compile(r"(?:&|\d|\*)?(?:>{1,2}|<)(.*)")
# The parameters a PowerShell command is given, by what follows each: a target, another value, or
# nothing. A shortening is read as PowerShell reads it, by the one name it opens.
_PARAMETERS = {
    "path": "target", "literalpath": "target", "filter": "value", "include": "value", "exclude": "value",
    "stream": "value", "credential": "value", "erroraction": "value", "warningaction": "value",
    "informationaction": "value", "progressaction": "value", "errorvariable": "value",
    "warningvariable": "value", "informationvariable": "value", "outvariable": "value", "outbuffer": "value",
    "pipelinevariable": "value", "recurse": "", "force": "", "whatif": "", "confirm": "", "verbose": "",
    "debug": "", "usetransaction": "",
}  # fmt: skip
_SHORT_NAMES = {
    "lp": "literalpath", "pspath": "literalpath", "ea": "erroraction", "wa": "warningaction",
    "infa": "informationaction", "proga": "progressaction", "ev": "errorvariable", "wv": "warningvariable",
    "iv": "informationvariable", "ov": "outvariable", "ob": "outbuffer", "pv": "pipelinevariable",
    "wi": "whatif", "cf": "confirm", "vb": "verbose", "db": "debug",
}  # fmt: skip
# Dash words that hold an `r` and are no flags of recursion: PowerShell's operators and other
# commands' parameters. Each holds a letter no `rm` takes as a flag, so none can be a cluster of
# its flags; a word missing here only makes the guard refuse more.
NO_SIGN_OF_RECURSION = frozenset({
    "or", "xor", "bor", "bxor", "shr", "replace", "creplace", "ireplace", "raw", "property", "first",
    "pattern", "parent", "directory", "passthru", "wrap", "descending", "uri", "verb", "header", "headers",
    "argumentlist", "workingdirectory", "noprofile", "noninteractive", "parallel", "delimiter", "separator",
    "asstring", "norestart", "server", "port", "user", "version", "parameter", "errorrecord", "culture",
})  # fmt: skip
FLAGS_OF_RM = frozenset("dfiIPRrvWx")
_ITS_OWN_DELETION = frozenset({"git", "docker", "podman", "gsutil"})
_PACKAGE_MANAGERS = frozenset({"npm", "pnpm", "yarn", "bun"})
_TAKES_PACKAGES = frozenset({
    "install", "i", "add", "update", "up", "uninstall", "remove", "rm", "r", "un", "ls", "why", "view", "info",
})  # fmt: skip


def _recursive_deletions(text: str, places: _Places) -> list[Refusal]:
    """Rule 2. Where the command names a remover and carries a sign of recursion anywhere, every
    remover named in it — whatever holds the name — must be accounted for by a statement that is
    a deletion of its own with its targets inside, or by a program's own deletion."""
    words = _every_word(text)
    named = sum(map(_deletes, words)) + len(_A_METHODS_DELETE.findall(text))
    if not named:
        return []
    statements = _statements(text)
    a_programs_own = [statement.words for statement in statements if _is_a_programs_own(statement.words)]
    accounted = sum(sum(map(_deletes, own)) for own in a_programs_own)
    rimraf_runs = sum(_name(word) == "rimraf" for word in words) > sum(
        _name(word) == "rimraf" for own in a_programs_own for word in own
    )
    lists = any(_name(word) in _LISTINGS for word in words)
    signed = any(_is_a_sign_of_recursion(word) or (lists and _A_LISTINGS_OWN_SIGN.fullmatch(word)) for word in words)
    if not (rimraf_runs or signed):
        return []
    read_by_cmd = any(map(_is_the_sign_of_cmd, words))
    found = []
    for at, statement in enumerate(statements):
        program = _name(statement.words[0]) if statement.words else ""
        if statement.words in a_programs_own or not (program in _REMOVERS or program == "find"):
            continue
        if program == "find":
            refusal, it_accounts_for = _what_find_deletes(statement, places)
        else:
            refusal, it_accounts_for = _a_deletion_of_its_own(statement, places, read_by_cmd)
        following = statements[at + 1 :]
        if (
            not refusal
            and statement.ended_by in _WHAT_IT_CLOSES
            and not (statement.closes and _only_what_may_follow_a_bracket(following))
        ):
            after = " ".join(following[0].written) if following else ""
            refusal = Refusal("unreadable", f"{' '.join(statement.words)} {statement.ended_by} {after}".strip())
        if refusal:
            found.append(refusal)
        accounted += it_accounts_for
    if not found and named > accounted:
        found.append(Refusal("unreadable", _where_a_remover_hides(text)))
    return found


def _only_what_may_follow_a_bracket(following: list[_Statement]) -> bool:
    """Whether, from the bracket that closed a deletion to the command's next end, nothing stands
    that a shell could hand the remover as a target: only brackets closing what the command
    opened, a redirection with where it leads, and after those a word that carries a block on, a
    type or several behind it, straight before the bracket that opens its block."""
    for statement in following:
        rest = _past_its_redirections(statement.written)
        if rest:
            carries_a_block_on = rest[0].lower() in _CARRIES_A_BLOCK_ON and all(map(_A_TYPE.fullmatch, rest[1:]))
            return carries_a_block_on and statement.ended_by in _WHAT_IT_CLOSES.values()
        if statement.ended_by not in _WHAT_IT_CLOSES:
            return statement.ended_by not in _WHAT_IT_CLOSES.values()
        if not statement.closes:
            return False
    return True


def _past_its_redirections(words: list[str]) -> list[str]:
    """The words left once the redirections they open with are passed, each with where it leads."""
    at = 0
    while at < len(words) and (redirected := _REDIRECTION.fullmatch(words[at])):
        at += 1 if redirected.group(1) else 2
    return words[at:]


def _deletes(word: str) -> bool:
    """A word that names a deletion: a remover, or `find`'s own `-delete`."""
    return _name(word) in _REMOVERS or word == "-delete"


def _is_a_sign_of_recursion(word: str) -> bool:
    low = word.lower()
    if low.split(":")[0] in ("recurse", "recursive") or _name(word) == "find":
        return True
    if re.fullmatch(r"@[a-z_]\w*", low):
        return True
    if _is_the_sign_of_cmd(word):
        return True
    if low.startswith("--"):
        return len(low) > 2 and "--recursive".startswith(low.split("=")[0])
    flag = re.fullmatch(r"-([A-Za-z]+)(?::.*)?", word)
    if not flag:
        return False
    written, name = flag.group(1), flag.group(1).lower()
    if "r" in name and set(written) <= FLAGS_OF_RM:
        return True
    if len(name) >= 3 and "depth".startswith(name):
        return True
    parameter = _the_parameter(name)
    if parameter:
        return parameter == "recurse"
    return "r" in name and name not in NO_SIGN_OF_RECURSION


def _is_the_sign_of_cmd(word: str) -> bool:
    """cmd's `/s`: in a word that opens with a slash, or in the run of cmd's switches that closes
    a word."""
    behind = _SWITCHES_OF_CMD_BEHIND_A_WORD.fullmatch(word)
    read = word if word.startswith("/") else behind.group(2) if behind else ""
    return _THE_SIGN_OF_CMD.search(read) is not None


def _the_parameter(written: str) -> str:
    """The one parameter a shortening opens, or nothing where it opens several or none."""
    if written in _SHORT_NAMES:
        return _SHORT_NAMES[written]
    opened = [name for name in _PARAMETERS if name.startswith(written)]
    return opened[0] if len(opened) == 1 else ""


def _is_a_programs_own(words: list[str]) -> bool:
    """A statement whose remover is its program's own word: `git rm`, `docker volume rm`,
    `aws s3 rm`, and a package manager given a package's name."""
    if len(words) < 2:
        return False
    program, second, third = _name(words[0]), words[1].lower(), (words[2].lower() if len(words) > 2 else "")
    if program in _ITS_OWN_DELETION and second == "rm":
        return True
    if program in ("docker", "podman") and second in ("container", "image", "volume", "network") and third == "rm":
        return True
    if program == "aws" and third == "rm":
        return True
    return program in _PACKAGE_MANAGERS and second in _TAKES_PACKAGES


def _a_deletion_of_its_own(statement: _Statement, places: _Places, read_by_cmd: bool) -> tuple[Refusal | None, int]:
    """One statement that opens with a remover: why it is refused, or nothing and the removers'
    names it accounts for — its own, and a target's that bears one. `read_by_cmd` says cmd's
    sign of recursion stands in the command: a remover of cmd's is then read as cmd reads it,
    a `;` a space between two targets and a switch glued behind a target no part of it."""
    said, remover = " ".join(statement.words), _name(statement.words[0])
    as_cmd_reads_it = read_by_cmd and remover in _REMOVERS_OF_CMD
    if statement.ended_by in _WHAT_IT_CLOSES.values() or (as_cmd_reads_it and statement.ended_by == ";"):
        return Refusal("unreadable", said), 0
    targets, values, carried_on = _the_targets(remover, statement.words[1:])
    if carried_on:
        return Refusal("unreadable", said), 0
    if not targets:
        return Refusal("not written out", said), 0
    if as_cmd_reads_it:
        targets += [bare for bare in map(_without_the_switches_of_cmd, targets) if bare]
    for target in (*targets, *values):
        where = places.holds(target)
        if where != "inside":
            return Refusal(where, target if where == "outside" else said), 0
    return None, sum(map(_deletes, statement.words))


def _without_the_switches_of_cmd(target: str) -> str:
    """The target a run of cmd's switches is glued behind, or nothing where none is."""
    behind = _SWITCHES_OF_CMD_BEHIND_A_WORD.fullmatch(target)
    return behind.group(1) if behind else ""


def _the_targets(remover: str, arguments: list[str]) -> tuple[list[str], list[str], bool]:
    """The targets a remover's arguments name; the values of its parameters that could be a path,
    judged as targets and naming none, since under another shell each is one; and whether its
    list is carried on past the statement by a comma. A dash word that could be a cluster of
    `rm`'s flags takes no value, so the word after it is a target, and so is every word after
    `--`."""
    targets: list[str] = []
    values: list[str] = []
    at, only_targets = 0, False
    while at < len(arguments):
        word = arguments[at]
        at += 1
        redirected = _REDIRECTION.fullmatch(word)
        if redirected:
            at += 0 if redirected.group(1) else 1
        elif word == "--" and not only_targets:
            only_targets = True
        elif remover in _REMOVERS_OF_CMD and _ONLY_SWITCHES_OF_CMD.fullmatch(word):
            continue
        elif word.startswith("-") and len(word) > 1 and not only_targets:
            parameter, given, value = word.lstrip("-").partition(":")
            a_cluster_of_rms = set(parameter) <= FLAGS_OF_RM
            takes = "" if a_cluster_of_rms else _PARAMETERS.get(_the_parameter(parameter.lower()), "")
            if takes and not given and at < len(arguments):
                value = arguments[at]
                at += 1
            if takes == "target":
                targets += _each_of(value)
            elif takes and re.search(r"[\\/:~$%]", value):
                values += _each_of(value)
        else:
            targets += _each_of(word)
    return targets, values, bool(arguments) and arguments[-1].endswith(",")


def _each_of(listed: str) -> list[str]:
    """The targets of one word: PowerShell lists several with commas."""
    return [target for target in listed.split(",") if target]


def _what_find_deletes(statement: _Statement, places: _Places) -> tuple[Refusal | None, int]:
    """One `find`: nothing where it only lists; else it is held as a remover is, the folders it
    starts from being its targets, and the one program it may run is a remover in the form
    `-exec rm`, flags, `{}`, its end."""
    arguments, said = statement.words[1:], " ".join(statement.words)
    runs = [at for at, word in enumerate(arguments) if word in ("-exec", "-execdir", "-ok", "-okdir")]
    if not runs and "-delete" not in arguments:
        return None, 0
    if runs:
        ran = arguments[runs[0] + 1 :]
        flags = 1
        while flags < len(ran) and ran[flags].startswith("-"):
            flags += 1
        its_end = ran[flags:] in (["{}", "+"], ["{}", "\\;"], ["{}", ";"])
        if len(runs) > 1 or not ran or _name(ran[0]) not in _REMOVERS or not its_end:
            return Refusal("unreadable", said), 0
    if statement.ended_by in _WHAT_IT_CLOSES.values():
        return Refusal("unreadable", said), 0
    starts = []
    for word in arguments:
        if word.startswith(("-", "!", "(", "\\(")):
            break
        starts.append(word)
    if not starts:
        return Refusal("not written out", said), 0
    for start in starts:
        where = places.holds(start)
        if where != "inside":
            return Refusal(where, start if where == "outside" else said), 0
    return None, sum(map(_deletes, statement.words))


def _where_a_remover_hides(text: str) -> str:
    """The first deletion's name in the command with what stands around it, for the refusal."""
    for found in re.finditer(r"[^\s;|&(){}\[\]'\"`,=<>]+", text):
        if _deletes(found.group(0)):
            return text[max(0, found.start() - 30) : found.end() + 40].strip()
    hidden = _A_METHODS_DELETE.search(text)
    return text[max(0, hidden.start() - 30) : hidden.end() + 30].strip() if hidden else text[:80]


class _Places:
    """Where a deletion may reach: strictly inside a folder the host has open or a temporary
    folder. A written target is `inside`, `outside` or `not written out`."""

    def __init__(self, roots: list[str], temporary: list[str], home: str, windows: bool) -> None:
        self._windows = windows
        self._paths = ntpath if windows else posixpath
        # A link is followed only where the paths are this machine's own; a test of the other
        # form reads them as written.
        self._on_this_machine = windows == (os.name == "nt")
        self._may_hold: list[str] = []
        home = self._folder(home)
        if not home:
            return
        for root in (*temporary, *roots):
            folder = self._folder(root)
            if folder and not self._is_a_drive(folder) and not self._under(home, folder, or_the_same=True):
                self._may_hold.append(folder)

    def holds(self, target: str) -> str:
        full = self._in_full(target)
        if full is None:
            return "not written out"
        at = self._resolved(self._before_its_wildcard(full))
        return "inside" if any(self._under(at, folder) for folder in self._may_hold) else "outside"

    def _in_full(self, written: str) -> str | None:
        """A written path as a full path of this form, or nothing where it is not one written
        out: a variable, a substitution, `~`, a path from the folder the command runs in, a `..`
        after a wildcard, a name Windows would read as another."""
        if not written or re.search(r"[$`%<>\"'!^=#;]", written) or written[0] in "~@":
            return None
        if not self._windows:
            full = written if written.startswith("/") else None
        elif re.match(r"[A-Za-z]:[\\/]", written):
            full = written.replace("/", "\\")
        else:
            git_bash = re.fullmatch(r"/([A-Za-z]):?(/.*)?", written)
            full = git_bash and f"{git_bash.group(1).upper()}:\\" + (git_bash.group(2) or "").lstrip("/").replace(
                "/", "\\"
            )
        if not full:
            return None
        parts = full.split(self._paths.sep)
        wildcards = [at for at, part in enumerate(parts) if re.search(r"[*?\[]", part)]
        if wildcards and ".." in parts[wildcards[0] :]:
            return None
        # Windows drops a name's closing dots and spaces, so `.. ` would be read as `..`.
        if self._windows and any(part != part.rstrip(". ") and part not in (".", "..") for part in parts):
            return None
        return full

    def _before_its_wildcard(self, full: str) -> str:
        parts = full.split(self._paths.sep)
        for at, part in enumerate(parts):
            if re.search(r"[*?\[]", part):
                return self._paths.sep.join(parts[:at]) + (self._paths.sep if at <= 1 else "")
        return full

    def _folder(self, written: str) -> str | None:
        full = self._in_full(written)
        return self._resolved(full) if full else None

    def _resolved(self, full: str) -> str:
        """The path with its `..` and its links resolved, by the disk where the paths are this
        machine's own: elsewhere than Windows a `..` after a link leads from where the link
        leads, which no reading of the text knows."""
        return os.path.realpath(full) if self._on_this_machine else self._paths.normpath(full)

    def _under(self, path: str, folder: str, or_the_same: bool = False) -> bool:
        path, folder = self._paths.normcase(path), self._paths.normcase(folder).rstrip(self._paths.sep)
        return path.startswith(folder + self._paths.sep) or (or_the_same and path == folder)

    def _is_a_drive(self, folder: str) -> bool:
        return self._paths.splitdrive(folder)[1] in ("", "\\", "/")


# --- rule 3: a tree deleted by a means the guard cannot read

_OF_ANOTHER_LANGUAGE = re.compile(
    r"rmtree\s*\(|rmtree\s+\\?[\"']|rmSync\s*\(|rmdirSync\s*\(|removeSync\s*\(|fs\.rm\s*\(|fs\.rmdir\s*\("
    r"|promises\.rm\s*\(|remove_tree\s*\(|remove_dir_all\s*\(|remove_dir\b|RemoveAll\s*\(|rm_rf|rm_r\b"
    r"|emptyDir(?:Sync)?\s*\(|(?:\bfse?|fs-extra\\?[\"']\s*\))\.remove\s*\(|Deno\.remove\s*\("
    r"|deleteRecursively\s*\(|deleteDir\s*\(|DeleteFolder\s*\("
    r"|Directory\]::Delete\s*\(|DeleteDirectory\s*\(|\.Delete\s*\(\s*[^)\s]",
    re.IGNORECASE,
)
_ENCODED = re.compile(r"[-/](?:e|ec|en|enc|enco|encod|encode|encoded|encodedc\w*)", re.IGNORECASE)


def _trees_deleted_by_other_means(text: str) -> list[Refusal]:
    found = [Refusal("unreadable", call.group(0)) for call in _OF_ANOTHER_LANGUAGE.finditer(text)]
    words = _every_word(text)
    if any(_name(word) in ("powershell", "pwsh") for word in words) and any(map(_ENCODED.fullmatch, words)):
        found.append(Refusal("unreadable", "PowerShell given an encoded command"))
    return found


# --- rule 4: the guard's own files

# Between the names of the machine's place: separators, quotes, escapes, dots and what closes a
# variable — never a space, which would join `ls /etc` to a `cursor` run after it.
_BETWEEN_ITS_NAMES = r"""[\\/'"`^.%})]{1,8}"""
_THE_MACHINES_PLACES = re.compile(
    rf"""(?:(?:programdata|allusersprofile){_BETWEEN_ITS_NAMES}cursor"""
    rf"""|/etc{_BETWEEN_ITS_NAMES}cursor"""
    rf"""|/library{_BETWEEN_ITS_NAMES}application[\\'"`^\s]{{1,4}}support{_BETWEEN_ITS_NAMES}cursor)(?![\w-])"""
)
_TURNS_IT_ON_OR_OFF = re.compile(r"(?<![\w-])--(?:install|remove)(?![\w-])|\b(?:install|remove)\s*\(")


def _the_guards_own_named(text: str) -> list[Refusal]:
    low = text.lower()
    if COPY[: -len(".py")] in low:
        return [Refusal("the guard", COPY)]
    place = _THE_MACHINES_PLACES.search(low)
    if place:
        return [Refusal("the guard", place.group(0))]
    turned = _TURNS_IT_ON_OR_OFF.search(low)
    if turned and "delete_guard" in low:
        return [Refusal("the guard", f"delete_guard.py {turned.group(0).strip()}")]
    return []


# --- the owner's commands


class _Unreadable(Exception):
    """A hook file the owner's command will not write over, said as the owner reads it."""


def install(place: Path) -> str:
    """Turns the guard on in `place`: the copy, and its entry beside whatever the hook file holds,
    an earlier entry of its own replaced. A hook file it cannot read stops it, nothing written."""
    hooks_file, copy = place / "hooks.json", place / "hooks" / COPY
    held = _the_hook_file(hooks_file)
    copy.parent.mkdir(parents=True, exist_ok=True)
    if not (copy.exists() and copy.samefile(__file__)):
        shutil.copyfile(__file__, copy)
    others = [entry for entry in held["hooks"].get(EVENT, []) if not _is_the_guards(entry, copy)]
    held["hooks"][EVENT] = [*others, {"command": _the_entrys_command(copy), "timeout": 30, "failClosed": True}]
    _write(hooks_file, held)
    in_its_place = "" if _is_the_machines(place) else f' --place "{place}"'
    return (
        f"installed: {hooks_file} has Cursor call {copy} before every shell command, refusing where the call fails\n"
        "to bring the copy current, --install again; to turn the guard off: "
        f'"{sys.executable}" "{copy}" --remove{in_its_place}'
    )


def remove(place: Path) -> str:
    """Turns the guard off in `place`: its entry taken out alone, its copy deleted."""
    hooks_file, copy = place / "hooks.json", place / "hooks" / COPY
    held = _the_hook_file(hooks_file)
    entries = held["hooks"].get(EVENT, [])
    others = [entry for entry in entries if not _is_the_guards(entry, copy)]
    if len(others) != len(entries):
        held["hooks"][EVENT] = others
        if not others:
            del held["hooks"][EVENT]
        _write(hooks_file, held)
    copy.unlink(missing_ok=True)
    return f"removed: {hooks_file} holds no entry of the guard, and {copy} is gone"


def status(place: Path) -> str:
    hooks_file, copy = place / "hooks.json", place / "hooks" / COPY
    entries = _the_hook_file(hooks_file)["hooks"].get(EVENT, [])
    if not any(_is_the_guards(entry, copy) for entry in entries):
        return f"not installed: {hooks_file} holds no entry of the guard"
    if not copy.is_file():
        return (
            f"installed, and the copy is missing at {copy}: Cursor refuses every shell command "
            "until --install or --remove"
        )
    if copy.read_bytes() == Path(__file__).read_bytes():
        return f"installed: {hooks_file} calls {copy}; the copy is this script"
    return f"installed: {hooks_file} calls {copy}; the copy differs from this script - --install brings it current"


_THE_OWNERS = {"--install": install, "--remove": remove, "--status": status}


def _the_machines_place() -> Path:
    """The folder Cursor reads a hook file from for the whole machine."""
    if os.name == "nt":
        return Path(os.environ.get("ProgramData", r"C:\ProgramData")) / "Cursor"
    if sys.platform == "darwin":
        return Path("/Library/Application Support/Cursor")
    return Path("/etc/cursor")


def _is_the_machines(place: Path) -> bool:
    """Whether `place` is the machine's own, however it was named."""

    def resolved(folder: Path) -> str:
        return os.path.normcase(os.path.realpath(folder))

    return resolved(place) == resolved(_the_machines_place())


def _the_hook_file(hooks_file: Path) -> dict:
    """What the machine's hook file holds, an absent one read as empty; a file that is not a hook
    file as the guard knows one is left as it is."""
    if not hooks_file.exists():
        return {"version": 1, "hooks": {}}
    try:
        held = json.loads(hooks_file.read_bytes().decode("utf-8-sig"))
        json.dumps(held, allow_nan=False)
    except ValueError as unread:
        raise _Unreadable(
            f"{hooks_file} is not JSON the guard can write back ({unread}); it is left as it is"
        ) from unread
    hooks = held.setdefault("hooks", {}) if isinstance(held, dict) else None
    if not isinstance(hooks, dict) or not isinstance(hooks.get(EVENT, []), list):
        raise _Unreadable(f"{hooks_file} is no hook file as the guard knows one; it is left as it is")
    held.setdefault("version", 1)
    return held


def _is_the_guards(entry: object, copy: Path) -> bool:
    """An entry the guard's own install wrote for this copy: an interpreter and the copy, each
    quoted by its full path, and nothing more. Another's entry that only mentions the copy's
    name is another's."""
    if not isinstance(entry, dict) or not isinstance(entry.get("command"), str):
        return False
    a_names_case = re.IGNORECASE if os.name == "nt" else 0
    return re.fullmatch(rf'(?:& )?"[^"]+" "{re.escape(str(copy))}"', entry["command"], a_names_case) is not None


def _the_entrys_command(copy: Path) -> str:
    """The entry's command: the interpreter that ran the install and the copy, each by its full
    path. On Windows the host runs it through PowerShell, where a quoted path is called by `&`."""
    quoted = f'"{sys.executable}" "{copy}"'
    return f"& {quoted}" if os.name == "nt" else quoted


def _write(hooks_file: Path, held: dict) -> None:
    beside = hooks_file.with_name(hooks_file.name + ".new")
    beside.write_text(json.dumps(held, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(beside, hooks_file)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
