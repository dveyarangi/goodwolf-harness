# Mechanism: mechanism-shape
"""What is the person's own stays out of what the repository publishes: their home folder
written as a path, and each line of a list they keep in the clone's Git directory.

    python .agents/scripts/gw/personal.py --check [--all]

The home folder is read from the machine at run time and the list from `<git directory>/gw-personal`,
a file no commit can hold, one string to a line, `#` opening a comment — so nothing here, and
nothing the check reports, names anyone: a finding is a file, a line and a count.

The files read are those the branch's upstream does not hold as they stand in the working tree:
each that differs from the upstream, and each not yet added and not ignored. What the upstream
holds is public, and reading it again before every commit guards nothing; what was pushed with
no check run is read by `--all` alone, and what is staged is not read apart. `--all` reads
every file the repository speaks for — for a list that has gained a line, or a tree checked for
the first time — and so does a branch with no upstream to compare with. A zip archive among the
files is read member by member, one inside another included, and a finding in one is named
`<archive>!<member>`. A list that is not UTF-8 text, or UTF-16 under its byte-order mark, fails
the check rather than guard nothing unseen.

The path is met as the folder's name under its parent's, whatever separates them: any run of
backslashes or slashes — one, or as many as each layer of JSON doubles it to —, their URL-encoded
forms, or the hyphen a host's own folder names put there. A name running on from, or into,
letters of ASCII, digits or an underscore is not the path, and the folder's name alone is not
looked for, since a short one is an ordinary word: it goes on the list where it is wanted. A
letter is matched in either of its cases, in a file of UTF-8 and in one of UTF-16 that opens
with its byte-order mark.

A push that carries a file of the method reads it too, through `harness.py --pre-push`: each
commit the push sends, each file as that commit wrote it.

Exit 0 when no file holds either, 1 when one does, 2 on usage.
"""

from __future__ import annotations

import codecs
import io
import json
import re
import subprocess
import sys
import zipfile
from collections.abc import Callable, Iterator
from dataclasses import dataclass, field
from pathlib import Path, PurePath

sys.path.insert(0, str(Path(__file__).resolve().parent))

from docs_corpus import corpus  # noqa: E402  (path set just above)

USAGE = "usage: personal.py --check [--all]"
LIST = "gw-personal"
HOME_PATH = "holds the home folder's path"
LISTED = "holds a line of the person's list"
_ENCODED = (b"%5c", b"%2f")
_SEPARATOR = rb"(?:(?:[\\/]|" + b"|".join(_ENCODED) + rb")+|-)"
_WORD = frozenset(bytes([byte]) for byte in b"0123456789abcdefghijklmnopqrstuvwxyz_")
_UTF16 = (codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE)
_ZIP = b"PK"
UNREADABLE = f"the person's list, {LIST} in the Git directory, is not UTF-8 text: save it as UTF-8"


class Unreadable(Exception):
    """The person's list cannot be read as text, so what it guards is unknown."""


@dataclass(frozen=True)
class Note:
    where: str
    problem: str
    places: int

    def as_record(self) -> dict:
        return {"where": self.where, "problem": self.problem,
                "detail": f"{self.places} place{'' if self.places == 1 else 's'}"}


@dataclass
class Checked:
    files: int = 0
    listed: int = 0
    diagnostics: list[Note] = field(default_factory=list)

    def as_record(self) -> dict:
        return {"files": self.files, "listed": self.listed,
                "diagnostics": [note.as_record() for note in self.diagnostics]}


def check(root: Path, home: PurePath, listed: tuple[str, ...], names: list[str] | None = None) -> Checked:
    """The files named, or every file the repository speaks for: one note for a file holding the
    home path, one for a file holding a listed line, each at the first line that holds it, with
    the places counted."""
    path = _home_as_written(home)
    lines = tuple(re.compile(_as_met(line)) for line in listed)
    checked = Checked(listed=len(listed))
    for name in corpus(root) if names is None else names:
        checked.files += 1
        _note(checked, name, (root / name).read_bytes(), path, lines)
    return checked


def in_commits(root: Path, home: PurePath, listed: tuple[str, ...], commits: list[str]) -> Checked:
    """Each file each commit wrote, as that commit wrote it, a finding named `<commit>:<file>:<line>`.
    A push publishes every commit it carries, so a later commit that takes the path out takes
    nothing back from the one that put it in."""
    path = _home_as_written(home)
    lines = tuple(re.compile(_as_met(line)) for line in listed)
    checked = Checked(listed=len(listed))
    for where, data in _written(root, commits):
        checked.files += 1
        _note(checked, where, data, path, lines)
    return checked


def _written(root: Path, commits: list[str]) -> Iterator[tuple[str, bytes]]:
    """Each file each commit wrote, `<commit>:<file>` and its bytes, read by one `git log` and one
    `git cat-file --batch`, since a process per file costs a push seconds on a commit of hundreds."""
    if not commits:
        return
    listing = subprocess.run(
        ["git", "-c", "core.quotepath=off", "log", "--stdin", "--no-walk=unsorted", "--format=%x01%H",
         "--name-only", "-z", "--no-renames", "--diff-filter=d", "--diff-merges=first-parent"],
        cwd=root, input="\n".join(commits) + "\n", capture_output=True, encoding="utf-8",
    )
    if listing.returncode != 0:
        return
    wanted: list[tuple[str, str]] = []
    commit = ""
    for token in listing.stdout.split("\0"):
        token = token.lstrip("\n")
        if token.startswith("\x01"):
            commit = token[1:]
        elif token:
            wanted.append((commit, token))
    batched = [(commit, name) for commit, name in wanted if "\n" not in name]
    for commit, name in wanted:
        if "\n" in name:  # a name the batch's lines cannot carry is read alone
            blob = subprocess.run(["git", "cat-file", "blob", f"{commit}:{name}"], cwd=root, capture_output=True)
            if blob.returncode == 0:
                yield f"{commit[:12]}:{name}", blob.stdout
    if not batched:
        return
    out = subprocess.run(
        ["git", "cat-file", "--batch"], cwd=root, capture_output=True,
        input="".join(f"{commit}:{name}\n" for commit, name in batched).encode("utf-8"),
    ).stdout
    at = 0
    for commit, name in batched:
        end = out.find(b"\n", at)
        if end < 0:
            return
        header = out[at:end].split()
        at = end + 1
        if len(header) == 3 and header[2].isdigit():
            size = int(header[2])
            if header[1] == b"blob":
                yield f"{commit[:12]}:{name}", out[at:at + size]
            at += size + 1


def _note(checked: Checked, name: str, data: bytes, path: re.Pattern[bytes] | None,
          lines: tuple[re.Pattern[bytes], ...]) -> None:
    """One note for a file holding the home path, one for a file holding a listed line, each at
    the first line that holds it, with the places counted."""
    for where, member in _with_members(name, data):
        held = _folded(member)
        for problem, places in ((HOME_PATH, _paths_in(held, path)), (LISTED, _lines_in(held, lines))):
            if places:
                first = held.count(b"\n", 0, min(places)) + 1
                checked.diagnostics.append(Note(f"{where}:{first}", problem, len(places)))


def _with_members(name: str, data: bytes) -> Iterator[tuple[str, bytes]]:
    """A file's bytes, then each member of the zip archive it is, to any depth: what an archive
    holds is held compressed, and its own bytes show none of it."""
    yield name, data
    if not data.startswith(_ZIP) or not zipfile.is_zipfile(io.BytesIO(data)):
        return
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        for member in archive.infolist():
            if not member.is_dir():
                yield from _with_members(f"{name}!{member.filename}", archive.read(member))


def unpublished(root: Path) -> list[str] | None:
    """The files a commit made now could publish that the branch's upstream does not hold: each
    that differs from the upstream, committed or not, and each not yet added and not ignored.
    None where the branch has no upstream, so nothing is known to be public."""
    differing = _listed_by_git(root, "diff", "--name-only", "-z", "@{upstream}")
    added = _listed_by_git(root, "ls-files", "-z", "--others", "--exclude-standard")
    if differing is None or added is None:
        return None
    return [name for name in dict.fromkeys(differing + added) if (root / name).is_file()]


def _listed_by_git(root: Path, *arguments: str) -> list[str] | None:
    listing = subprocess.run(
        ["git", "-c", "core.quotepath=off", *arguments], cwd=root, capture_output=True, encoding="utf-8"
    )
    return [name for name in listing.stdout.split("\0") if name] if listing.returncode == 0 else None


def listed(root: Path) -> tuple[str, ...]:
    """The person's list for this clone: the lines of its file, comments and blanks aside; none
    where the clone keeps no such file."""
    directory = _git_directory(root)
    if directory is None or not (directory / LIST).is_file():
        return ()
    data = (directory / LIST).read_bytes()
    try:
        text = data.decode("utf-16") if data.startswith(_UTF16) else data.decode("utf-8-sig")
    except UnicodeDecodeError as refused:
        raise Unreadable from refused
    lines = (line.strip() for line in text.splitlines())
    return tuple(line for line in lines if line and not line.startswith("#"))


def report(checked: Checked, out: Callable[[str], None] = print) -> int:
    out(json.dumps(checked.as_record(), indent=2, ensure_ascii=False))
    return 1 if checked.diagnostics else 0


def _home_as_written(home: PurePath) -> re.Pattern[bytes] | None:
    """The home folder under its parent's name, by any separator a record writes a path with,
    neither name running on into a longer word; a home with no named folder above it gives none,
    its own name being a word like any other."""
    if not home.name or not home.parent.name:
        return None
    return re.compile(_as_met(home.parent.name) + _SEPARATOR + _as_met(home.name) + rb"(?![0-9a-z_])")


def _as_met(string: str) -> bytes:
    """A pattern for `string` in bytes folded by `_folded`, whatever the case of its letters: a
    letter of ASCII in lower case, any other in each case it has. The file's bytes are never
    turned to text and lowered whole, which cost more than reading them."""
    met = []
    for character in string:
        cases = sorted({form.encode("utf-8").lower() for form in (character, character.lower(), character.upper())})
        written = b"|".join(re.escape(case) for case in cases)
        met.append(written if len(cases) == 1 else b"(?:" + written + b")")
    return b"".join(met)


def _folded(data: bytes) -> bytes:
    """A file's bytes with the letters of ASCII lowered, as UTF-8: UTF-16 under its byte-order
    mark is written over to it, and bytes that are neither stay as they are."""
    if data.startswith(_UTF16):
        data = data.decode("utf-16", errors="replace").encode("utf-8")
    return data.lower()


def _paths_in(held: bytes, path: re.Pattern[bytes] | None) -> list[int]:
    """Where the home path stands. What precedes it is read here and not by the pattern, which
    then opens on plain letters and is sought at a file's speed."""
    if path is None:
        return []
    return [met.start() for met in path.finditer(held) if not _runs_on_from_a_word(held, met.start())]


def _runs_on_from_a_word(held: bytes, at: int) -> bool:
    """Whether the letters at `at` continue a word begun before them; a URL-encoded separator
    ends in a letter or a digit and begins none."""
    return held[at - 3:at] not in _ENCODED and held[at - 1:at] in _WORD


def _lines_in(held: bytes, lines: tuple[re.Pattern[bytes], ...]) -> list[int]:
    return [met.start() for line in lines for met in line.finditer(held)]


def _git_directory(root: Path) -> Path | None:
    """The clone's Git directory, read from the tree and by no process: `.git` itself, or for a
    linked worktree the directory its own names as common to the clone."""
    dot_git = root / ".git"
    if dot_git.is_dir():
        return dot_git
    if not dot_git.is_file():
        return None
    pointer = dot_git.read_text(encoding="utf-8").strip()
    if not pointer.startswith("gitdir:"):
        return None
    own = (root / pointer.removeprefix("gitdir:").strip()).resolve()
    common = own / "commondir"
    return (own / common.read_text(encoding="utf-8").strip()).resolve() if common.is_file() else own


def main(argv: list[str], root: Path, home: PurePath, out: Callable[[str], None] = print) -> int:
    if argv not in (["--check"], ["--check", "--all"]):
        out(USAGE)
        return 2
    try:
        kept = listed(root)
    except Unreadable:
        out(UNREADABLE)
        return 1
    return report(check(root, home, kept, None if "--all" in argv else unpublished(root)), out)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:], Path(__file__).resolve().parents[3], Path.home()))
