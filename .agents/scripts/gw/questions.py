# Mechanism: questions
"""The open questions of the tree, kept in one store, and whether the store keeps its shape.

    uv run --offline --no-project python .agents/scripts/gw/questions.py --check
    uv run --offline --no-project python .agents/scripts/gw/questions.py --window --session <tag>
    uv run --offline --no-project python .agents/scripts/gw/questions.py --wake [--session <tag>]
    uv run --offline --no-project python .agents/scripts/gw/questions.py --tree [<q-id>]
    uv run --offline --no-project python .agents/scripts/gw/questions.py --path
    uv run --offline --no-project python .agents/scripts/gw/questions.py --seed
    uv run --offline --no-project python .agents/scripts/gw/questions.py <event> ... --session <tag>

The store is `docs/questions/`: one file per question, named by an id given once and never
changed and the words it was opened with. Its place is its `part of` alone, so a re-parent
rewrites that line and nothing else; a finished subtree stays where it is and the window leaves it
out. Each session's position is its row, the session mechanism's, kept by `sessions.py`, which
this script imports for every window and wake. The formats are the questions skill's.

`--check` is the maintainer. It writes nothing; its exit status is the verdict and its JSON is for
the person reading a failure. A tree with no store has nothing to check and passes. `--window` is
what the agent reads before placing a message; `--wake` registers a session, ends every other gone
silent, and reads where the work stands; `--tree` draws the live tree for a person; `--path` reads the path ahead, which the wake carries; `--seed`
opens the roots of a store that holds no entry, as the install does, and is how a person resumes
an install that stopped there. Each
event of a turn is its own call — `at`, `open`, `move`, `reword`, `depend`, `undepend`, `close`,
`suspect`, `clear`, `lean`, `assign`, `realize`, `rung`, `role`, `ask`, `unask` — validated and written whole (decision 56, the agent calls a subcommand per event); `--help`
after any of them says what it takes.

`realizes` answers what a question realizes, for whichever mechanism keeps the answers: the store
keeps the trace link as written and never resolves it (the user, 2026-10-13).

A decision cited below by its number alone is one of the ticket that built the store,
01-0011.0100 the-open-questions-are-kept-by-a-mechanism.
"""

from __future__ import annotations

import argparse
import dataclasses
import codecs
import hashlib
import json
import os
import posixpath
import collections
import re
import secrets
import sys
import unicodedata
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import sessions  # noqa: E402  (path set above)
from docs_corpus import (  # noqa: E402  (path set above)
    QUESTION_ID,
    STRAW_DOG_SCOPE,
    bindings_in,
    cited_record,
    citations,
    corpus,
    committed,
    in_straw_dog_scope,
    question_bindings,
    read_text,
    target_of,
)

STORE = "docs/questions"
# The questions mechanism's shelf of the roots a fresh store opens with, each its words or a `from`
# line naming the shelf that declares it; this script reads it and the installer holds none of it
# (the user, 2026-10-09).
STORE_ARRIVAL = ".agents/skills/questions/STORE-ARRIVAL.md"
# The mechanism's hook wiring, one file per host file at that file's own path beneath this
# directory; the installer merges each into the host file it names and holds no path of its own.
HOOKS = ".agents/skills/questions/hooks/"
# A held question reached again at least this long after it was opened or last struck is struck
# (decision 53, a strike is a delayed reach); a constant until a project wants another.
STRIKE_AFTER = timedelta(hours=12)
# How many of the most-struck open questions the wake's read lists first (decision 54, the rank shows where a session starts).
WAKE_STRUCK_LINES = 5
# A twin shares at least this many content words, and at least half of the shorter title's.
TWIN_SHARED_WORDS = 3
SLUG_LENGTH = 160
# What Claude Code shows an agent of a hook's text past the host's cap is its beginning, 1,998
# characters at the longest seen, cut at a line's end: what a session acts on stands inside this.
HEAD_ROOM = 1_990
# What a host is handed before a window leads it up to this length and stands after the head past it.
LEAD_ROOM = 500
# Under Claude Code's cap of about 10,000 characters: the smallest text it was seen to cut had 9,800.
HOST_ROOM = 9_700
# The longest absolute path an entry may take: Windows' limit less its terminating null.
PATH_LIMIT = 259
# The longest file name, in UTF-8 bytes, that Linux and macOS filesystems hold.
NAME_LIMIT = 255
# The deepest folder a clone of the tree is fitted for, since a name written here is checked out
# there and Windows' long paths are off by default: a clone into a session's scratch folder under
# the user's profile stands about 120 characters deep.
CLONE_ROOM = 128
# The table of the ids the store's migration replaced, old to new, which history is read through;
# no entry. Written once by the migration and kept for good.
FORMER_IDS = f"{STORE}/former-ids.md"
_FORMER_ROW = re.compile(r"^\| *(q-\d{4,}(?:\.\d{4})*) *\| *(q-[a-z2-7]{6}) *\|")
# RFC 4648's base32 alphabet, lowercase, which an id draws from.
ID_ALPHABET = "abcdefghijklmnopqrstuvwxyz234567"
# `asks`: an open question waits on the person's decision and every wake shows it until its mark is taken off
# (q-re6h4k how-does-what-a-pass-leaves-for-the-person-wait-in-the-wake-until-it-is-settled, the
# user, 2026-10-25) — on the person's answer, or as its wait is sent at a cut where nothing else waits on it (S12 a part
# cut for a session takes what the others carry for it); a close other than a merge or a supersession waits for it.
PARTS = ("record of", "part of", "depends on", "state", "role", "owner", "answer", "realizes", "rung", "lean", "asks", "opened", "struck")
# A question's own role, written only where it differs from its parent's; this word where the
# parent has a role and the question has none (docs/architecture.md: "Question store").
ROLE = "role"
NO_ROLE = "none"
_ASKS = re.compile(r"^the person, (\d{4}-\d{2}-\d{2})$")
# A trace link names each answer by its reference and its name, as a ticket is named by id and
# slug, or states that the question realizes none (the user, 2026-10-13).
DERIVED = "derived"
# An entry carries what it is a record of as its first part, so the agent writing its body meets
# the kind in context (the user, 2026-10-08): what it intends to become while open, what happened
# once closed. The writer writes it from the state on every write; `kind` was the mark's earlier name.
MARK = "record of"
FORMER_MARK = "kind"
OPEN_KIND = "what it intends to become"
CLOSED_KIND = "what happened"
KINDS = ("decided", "pruned", "merged", "deferred", "moot", "superseded")
# The body's list a decision waits in until it has a home, and the arrow its home follows; no
# home is in the store, a ticket or an RFC (the user, 2026-10-11).
DECISIONS = "## Decisions"
# The body's opening part: the question as it stands, which a question a ticket answers carries
# (the user, 2026-10-15).
WHERE_IT_STANDS = "## Where it stands"
# The folder beside the entries that holds each one's dated evidence, a file per question, and the
# line that names it last in the entry's body (q-rslc3e how-is-a-questions-body-kept-serving-whoever-takes-it-up-as-its-argument-grows, decision 1); an entry holds its two parts
# in this order and nothing else besides (decisions 2 and 4).
EVIDENCE = f"{STORE}/evidence"
FORM = (WHERE_IT_STANDS, DECISIONS)
_EVIDENCE_LINE = re.compile(r"^Evidence: \[(?P<label>[^\]]*)\]\(evidence/(?P<file>[^)]*)\)\s*$")
ARROW = "→"
NOT_HOMES = (f"{STORE}/", "docs/tickets/", "docs/rfc/")
_USAGE = (
    "usage: questions.py --check | --window --session <tag> | --wake [--session <tag>] | --path "
    "| --tree [<q-id>] | --seed | <event> ... --session <tag>, the events "
    "at, open, move, reword, depend, undepend, close, suspect, clear, lean, assign, realize, rung, role, ask, unask"
)
# How many times an `open` draws an id again when another session took the one it drew.
OPEN_ATTEMPTS = 3
# How many times a turn's end writes its marks again when another writer moved an entry first.
MARK_ATTEMPTS = 3
_STOPWORDS = frozenset(
    "a an and are as at be by can do does for from how in is it of on or should the this to we "
    "what when where whether which who why will with".split()
)
_ID = QUESTION_ID
_TITLE = re.compile(rf"^# ({_ID}) (\S.*)$")
_BULLET = re.compile(r"^- \*\*([^*]+)\*\* ?(.*)$")
_CONTINUATION = re.compile(r"^\s+\S")
_STATE = re.compile(rf"^(open|closed:({'|'.join(KINDS)}))(, suspect)?$")
_IDENTITY = re.compile(rf"^{_ID}$")
# A slug's word as a name holds it: anything but a separator; the check compares it with the
# question's own words.
_WORD = r"[^\s/._-]+"
# A file named by its id and the words it was opened with; by its id alone where a tree was
# migrated while the name held no words.
# TODO q-ubd6uz: `done/` is read while a tree not yet migrated holds it.
_ENTRY_NAME = re.compile(rf"^{STORE}/(?:done/)?({_ID})(?:-({_WORD}(?:-{_WORD})*))?\.md$")
_DEFERRAL = re.compile(r"^until \S.*, meanwhile \S.*$")
_STRIKE = re.compile(r"^(\d+), last (\d{4}-\d{2}-\d{2}T\d{2}:\d{2})Z$")
_OPENED = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
OPENED_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
_ANSWER_NAMED = r'([A-Za-z0-9][A-Za-z0-9._-]*) "(\S(?:[^"]*\S)?)"'
_TRACE_LINK = re.compile(rf"^{_ANSWER_NAMED}(?:, *{_ANSWER_NAMED})*$")
# A question's highest rung on each ladder it touches, `<ladder>: <rung>` (the user, 2026-10-15).
_RUNG_NAMED = r"([a-z][a-z-]*): ([a-z][a-z' -]*[a-z])"
_RUNG = re.compile(rf"^{_RUNG_NAMED}(?:, {_RUNG_NAMED})*$")
# An owner as `assign` writes it: a markdown link, its label the record's id.
_LINK_LABEL = re.compile(r"^\[([^\]]+)\]")
_LINK_TARGET = re.compile(r"\]\(([^)\s]+)\)")
# An id in prose: never part of a word or a longer id, so `faq-7f3k2a` and `q-7f3k2ab` are not ids.
_BARE_ID = re.compile(rf"(?<![\w.]){_ID}(?!\w)")
_HEADING = re.compile(r"^#{1,6} +(.*?)(?: +#+)? *$")
# A fenced block holds samples, whose ids are examples and never references.
_FENCE = re.compile(r"^\s*(```|~~~)")
_ITEM = re.compile(r"^(?:-|\d+\.) +(\S.*)$")
_ROOTS_BLOCK = re.compile(r"^```roots\n(?P<said>.*?)^```", re.MULTILINE | re.DOTALL)
# A mechanism's declaration of its root, on its own arrival shelf: the store's grammar, which every
# declaring shelf follows. The line end after the info string keeps a `roots` block from reading as one.
_ROOT_BLOCK = re.compile(r"^```root\n(?P<said>.*?)^```", re.MULTILINE | re.DOTALL)
# A line of the `roots` block naming the shelf that declares the root standing in its place.
_DECLARED_BY = re.compile(r"^from (?P<shelf>.*)$")


@dataclass(frozen=True)
class Part:
    """One bullet of an entry, its continuation lines joined, and the line it starts on."""

    value: str
    line: int


@dataclass(frozen=True)
class Entry:
    """One question as its file says it. Nothing here has been judged yet.

    `body` is the argument after the parts, written by hand and kept as read: the script writes
    the parts and never the body (the user, 2026-10-03)."""

    record: str
    identity: str | None
    question: str
    parts: dict[str, Part]
    body: str = ""
    # Where the store's walk reaches it: the sibling key of every question from its root down to
    # it, so a flat sort by it is the tree's order. Set by the reader; empty for an entry the
    # writer has just made, which then sorts by its own key alone.
    walk: tuple = ()
    # Whether its subtree is done with — the architecture's *finished*: it and every question below
    # it neither open, deferred nor suspect, and none of them depended on by a question held open.
    # Set by the reader over the whole store; a closed question stays where it is.
    archived: bool = False
    # The lines among the parts that no part holds, each with its number: writing the entry would
    # drop them, so a call that would is refused.
    unheld: tuple[tuple[int, str], ...] = ()

    @property
    def state(self) -> re.Match[str] | None:
        said = self.parts.get("state")
        return _STATE.match(said.value) if said else None

    @property
    def kind(self) -> str | None:
        """How it closed, or `None` while it is open or its state cannot be read."""
        return self.state.group(2) if self.state else None

    @property
    def open(self) -> bool:
        return bool(self.state) and self.state.group(1) == "open"

    @property
    def suspect(self) -> bool:
        return bool(self.state and self.state.group(3))

    @property
    def parent(self) -> str | None:
        said = self.parts.get("part of")
        return said.value if said and _IDENTITY.match(said.value) else None

    @property
    def dependencies(self) -> list[str]:
        said = self.parts.get("depends on")
        return (_ids(said.value) or []) if said else []

    @property
    def held_open(self) -> bool:
        """Whether the live store must keep it: open, or closed with something still to re-read —
        a deferral whose condition the wake re-checks, or a suspect answer."""
        return self.open or self.suspect or self.kind == "deferred"

    @property
    def points_to(self) -> str | None:
        """The question a merge or a supersession points at."""
        answer = self.parts.get("answer")
        if self.kind in ("merged", "superseded") and answer and _IDENTITY.match(answer.value):
            return answer.value
        return None

    @property
    def trace_link(self) -> TraceLink | None:
        """The trace link it writes itself, or `None` when it writes none or its form cannot be read;
        what it realizes through an ancestor is `realizes`'s."""
        said = self.parts.get("realizes")
        return _trace_link(said.value) if said else None

    @property
    def role_mark(self) -> str | None:
        """The role it writes itself, `none` included, or `None` when it writes none or writes it
        empty; the role it has is `role_of`'s."""
        said = self.parts.get(ROLE)
        return said.value or None if said else None

    @property
    def opened(self) -> datetime | None:
        """When it was opened, to the second, or `None` when it never said or its form cannot be
        read."""
        said = self.parts.get("opened")
        if said is None or not _OPENED.match(said.value):
            return None
        return datetime.strptime(said.value, OPENED_FORMAT).replace(tzinfo=timezone.utc)

    @property
    def strike(self) -> Strike | None:
        """Its strike count and last stamp, or `None` when it has none or its form cannot be read."""
        said = self.parts.get("struck")
        written = _STRIKE.match(said.value) if said else None
        if written is None:
            return None
        try:
            last = datetime.strptime(written.group(2), "%Y-%m-%dT%H:%M").replace(tzinfo=timezone.utc)
        except ValueError:
            return None
        return Strike(int(written.group(1)), last)


@dataclass(frozen=True)
class Strike:
    """How often a held question was reached again after a delay, and when it was last stamped:
    at its opening, at its first reach if it predates the count, or at its last strike."""

    count: int
    last: datetime

    @property
    def text(self) -> str:
        return f"{self.count}, last {self.last:%Y-%m-%dT%H:%M}Z"


@dataclass(frozen=True)
class TraceLink:
    """The answers a question realizes, each a reference and its name as the link quotes them, or
    none, by its statement that it is derived. Neither is resolved here."""

    answers: tuple[tuple[str, str], ...]
    derived: bool = False


@dataclass(frozen=True)
class Diagnostic:
    record: str
    line: int | None
    problem: str

    def as_record(self) -> dict:
        return {"record": self.record, "line": self.line, "problem": self.problem}


@dataclass(frozen=True)
class Finding:
    """What a person should look at and the store is not wrong for: it never fails the run."""

    record: str
    line: int | None
    finding: str

    def as_record(self) -> dict:
        return {"record": self.record, "line": self.line, "finding": self.finding}


@dataclass(frozen=True)
class Skipped:
    """A file the check could not read. Reported and failed, never dropped: a narrowed scan is not
    a pass."""

    record: str
    why: str

    def as_record(self) -> dict:
        return {"record": self.record, "why": self.why}


@dataclass(frozen=True)
class Checked:
    present: bool
    entries: int
    diagnostics: list[Diagnostic]
    findings: list[Finding]
    skipped: list[Skipped]

    def as_record(self) -> dict:
        return {
            "store": "present" if self.present else "absent",
            "entries": self.entries,
            "diagnostics": [note.as_record() for note in self.diagnostics],
            "findings": [note.as_record() for note in self.findings],
            "skipped": [passed_over.as_record() for passed_over in self.skipped],
        }


class Refused(Exception):
    """A call the store cannot answer as asked. The message says what to settle first."""


def main(
    argv: list[str], root: Path, today: date | None = None, now: datetime | None = None
) -> int:
    today = today or date.today()
    now = now or datetime.now(timezone.utc)
    # A title may hold any character, and a Windows console's default encoding holds few of them:
    # printed as-is, one arrow in a question would end the run with nothing shown.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        if argv[:1] and argv[0] in EVENTS:
            return _called(root, argv, today, now)
        if argv == ["--check"]:
            checked = check(root)
            print(json.dumps(checked.as_record(), indent=2))
            return 1 if checked.diagnostics or checked.skipped else 0
        if len(argv) in (3, 4) and argv[:2] == ["--window", "--session"] and argv[3:] in ([], ["--full"]):
            print(window(root, argv[2], full=argv[3:] == ["--full"]))
            sessions.seen(root, argv[2], now)
            return 0
        if len(argv) == 2 and argv[0] == "--hook":
            print(hook(root, argv[1], hook_input(), now))
            return 0
        if argv == ["--wake"] or (len(argv) == 3 and argv[:2] == ["--wake", "--session"]):
            print(wake(root, now, argv[2] if len(argv) == 3 else None))
            return 0
        if argv == ["--path"]:
            print(path_ahead(root, now))
            return 0
        if argv[:1] == ["--tree"] and len(argv) <= 2:
            print(tree(root, argv[1] if len(argv) == 2 else None))
            return 0
        if argv == ["--seed"]:
            written = seed(root, now)
            for record in written:
                print(f"wrote {record}")
            if not written:
                print(f"{STORE} holds entries; left as it stands")
            return 0
    except Refused as refusal:
        print(f"refused: {refusal}")
        return 2
    except WriteInterrupted as stopped:
        print(f"stopped: {stopped}; nothing was rolled back")
        for record in stopped.completed:
            print(f"completed: {record}")
        return 1
    print(_USAGE)
    return 2


def check(root: Path) -> Checked:
    """Every entry, live and archived, and the sessions' rows against the store's shape; then what
    a person should look at in a store that keeps it."""
    if not (root / STORE).is_dir():
        return Checked(False, 0, [], [], [])
    entries, diagnostics, skipped = _entries(root)
    diagnostics += [note for read in entries for note in _answer_problems(root, read)]
    diagnostics += _waiting_problems(root, entries)
    index = {read.identity: read for read in entries if read.identity}
    row_problems, row_findings, unreadable = sessions.check(root, index)
    diagnostics += _identity_problems(entries) + _relation_problems(entries, index) + row_problems
    diagnostics += _form_problems(root, entries)
    table = sessions.roles(root)
    diagnostics += _role_problems(entries, table)
    findings = (
        row_findings
        + _likely_twins(entries)
        + _unstated(entries, index)
        + _unrunged(entries)
        + _repeating_marks(entries, index, table)
        + (_held_by_no_role(entries, index) if table is not None else [])
        + _former_ids_named(root, entries)
        + _owners_named_alone(entries)
    )
    return Checked(True, len(entries), diagnostics, findings, skipped + unreadable)


def _former_ids_named(root: Path, entries: list[Entry]) -> list[Finding]:
    """Each id the migration replaced, still named in an entry, a session's row or a straw dog's
    binding — what a branch made before the migration brings back when it merges — with the id it
    is now. Fenced blocks hold examples and are not read. A finding: the migration, run again on that
    branch, rewrites it."""
    table = former_ids(root)
    if not table:
        return []
    findings: list[Finding] = []
    index = {read.identity: read for read in entries if read.identity}
    for name in [read.record for read in entries] + sessions.records(root):
        inside = False
        for number, line in enumerate((root / name).read_text(encoding="utf-8").splitlines(), 1):
            if _FENCE.match(line):
                inside = not inside
                continue
            for found in [] if inside else _BARE_ID.findall(line):
                if found in table:
                    findings.append(Finding(name, number, f"names {found}, which is now {_named(index, table[found])}"))
    for name, number, identity in question_bindings(root):
        if identity in table:
            findings.append(Finding(name, number, f"binds {identity}, which is now {_named(index, table[identity])}"))
    return findings


def _entries(
    root: Path, seen: dict[str, bytes] | None = None
) -> tuple[list[Entry], list[Diagnostic], list[Skipped]]:
    """Every entry file read, with what its own text gets wrong: its form and its name. Whether its
    answer resolves reads other files, so it is the check's to ask and not every reader's.

    `seen`, when given, receives the bytes each entry was read from, so a writer can tell later
    whether the file moved since.
    """
    entries: list[Entry] = []
    diagnostics: list[Diagnostic] = []
    skipped: list[Skipped] = []
    for name in _entry_files(root):
        stem = _ENTRY_NAME.match(name)
        if stem is None:
            diagnostics.append(
                Diagnostic(name, None, f"is not named `<id>-<words>.md` in {STORE}/")
            )
            continue
        raw = (root / name).read_bytes()
        if seen is not None:
            seen[name] = raw
        try:
            read, problems = _read(name, raw.decode("utf-8"))
        except UnicodeDecodeError:
            skipped.append(Skipped(name, "is not UTF-8, so the entry cannot be read"))
            continue
        entries.append(read)
        diagnostics += problems + _name_problems(root, read, stem)
    return _in_walk(entries), diagnostics, skipped


def _in_walk(entries: list[Entry]) -> list[Entry]:
    """Every entry with where the tree's walk reaches it — from its root down by *part of*, a cycle
    or a missing parent ending the climb where it would repeat or break — and whether it is
    finished."""
    index = {read.identity: read for read in entries if read.identity}
    finished = _finished(entries)
    return [
        dataclasses.replace(
            read,
            walk=tuple(_sibling_key(at) for at in reversed(_ancestry(index, read.identity or ""))) or (_sibling_key(read),),
            archived=read.identity in finished,
        )
        for read in entries
    ]


def _finished(entries: list[Entry]) -> set[str]:
    """The ids whose subtrees are done with (docs/architecture.md: "Question store"): neither held
    open nor depended on by a question held open, and every question below them likewise. A cycle in
    *part of* is never finished, so a broken store still reads."""
    children: dict[str, list[Entry]] = {}
    for read in entries:
        if read.parent:
            children.setdefault(read.parent, []).append(read)
    leaning = {identity for read in entries if read.held_open for identity in read.dependencies}
    judged: dict[str, bool] = {}

    def done_with(read: Entry) -> bool:
        identity = read.identity or ""
        if identity in judged:
            return judged[identity]
        judged[identity] = False
        judged[identity] = (
            not read.held_open
            and identity not in leaning
            and all(done_with(child) for child in children.get(identity, []))
        )
        return judged[identity]

    return {read.identity for read in entries if read.identity and done_with(read)}


def _entry_files(root: Path) -> list[str]:
    """Every markdown file under the store but the table of former ids and the entries' evidence."""
    return sorted(
        name
        for name in corpus(root)
        if name.startswith(f"{STORE}/")
        and name.endswith(".md")
        and name != FORMER_IDS
        and not name.startswith(f"{EVIDENCE}/")
    )


def former_ids(root: Path) -> dict[str, str]:
    """Each id the migration replaced, with the one it gave; empty in a tree that never ran it."""
    path = root / FORMER_IDS
    if not path.is_file():
        return {}
    rows = (_FORMER_ROW.match(line) for line in path.read_text(encoding="utf-8").splitlines())
    return {row.group(1): row.group(2) for row in rows if row}


def now_called(root: Path, identity: str, index: dict[str, Entry] | None = None) -> str:
    """What to tell one who names an id the migration replaced: the id it gave, with its words
    where the index holds it, or nothing."""
    given = former_ids(root).get(identity)
    return f"; {identity} is now {_named(index or {}, given)}" if given else ""


def _named(index: dict[str, Entry], identity: str) -> str:
    """A question by its id and its words, as its entry writes them, where the index holds it:
    never an id alone (the user, 2026-12-04)."""
    entry = index.get(identity)
    return f"{identity} {entry.question}" if entry is not None else identity


# --- reading an entry ---------------------------------------------------------------------------


def _read(name: str, text: str) -> tuple[Entry, list[Diagnostic]]:
    """The entry a file's text holds, and whatever in it the format does not admit.

    A line the format does not admit is reported and the rest is still read, so one defect does
    not hide the others behind it. The parts end at the first blank line after one; what follows is
    the body, never read for parts, so a line in an argument that looks like a part is not one.
    """
    lines = text.splitlines()
    problems: list[Diagnostic] = []
    title = _TITLE.match(lines[0]) if lines else None
    if title is None:
        problems.append(Diagnostic(name, 1, "does not open with a title line `# q-NNNN <question>`"))
    parts: dict[str, Part] = {}
    last: str | None = None
    body = ""
    unheld: list[tuple[int, str]] = []
    carries_former_mark = False
    for number, line in enumerate(lines[1:], start=2):
        if last is not None and not line.strip():
            body = "".join(text.splitlines(keepends=True)[number:])
            break
        bullet = _BULLET.match(line)
        if bullet:
            last = bullet.group(1).strip()
            if last == FORMER_MARK:
                carries_former_mark = True
                problems.append(
                    Diagnostic(name, number, f"carries its kind as `- **{FORMER_MARK}**`: the part is `{MARK}`")
                )
            elif last not in PARTS:
                problems.append(Diagnostic(name, number, f"`{last}` is not a part of an entry"))
                unheld.append((number, line))
            elif last in parts:
                problems.append(Diagnostic(name, number, f"`{last}` is written twice"))
                unheld.append((number, line))
            else:
                parts[last] = Part(bullet.group(2).strip(), number)
        elif last in parts and _CONTINUATION.match(line):
            joined = parts[last]
            parts[last] = Part(f"{joined.value} {line.strip()}", joined.line)
        elif line.strip():
            problems.append(Diagnostic(name, number, "holds a line that is not one of its parts"))
            unheld.append((number, line))
    read = Entry(name, title.group(1) if title else None, title.group(2) if title else "", parts, body, unheld=tuple(unheld))
    return read, (
        problems
        + _state_problems(read)
        + ([] if carries_former_mark else _mark_problems(read))
        + _relation_form_problems(read)
        + _trace_link_problems(read)
        + _rung_problems(read)
        + _strike_problems(read)
        + _opened_problems(read)
        + _asks_problems(read)
        + _role_form_problems(read)
    )


def _kind(read: Entry) -> str | None:
    """What the entry is a record of, by its state; `None` where the state cannot be read."""
    if read.state is None:
        return None
    return OPEN_KIND if read.open else CLOSED_KIND


def _mark_problems(read: Entry) -> list[Diagnostic]:
    """The mark held equal to the kind the entry's state calls for. An unreadable state is
    reported as itself, so no kind is asked of it."""
    expected = _kind(read)
    carried = read.parts.get(MARK)
    if expected is None or (carried and carried.value == expected):
        return []
    if carried is None:
        return [Diagnostic(read.record, 1, f"names no kind: its parts open with `- **{MARK}** {expected}`")]
    said = "an open entry" if read.open else "a closed entry"
    return [Diagnostic(read.record, carried.line, f"is marked {carried.value}, and {said} is {expected}")]


def _ids(value: str) -> list[str] | None:
    """A comma-separated list of ids, or `None` where anything else is written."""
    written = [item.strip() for item in value.split(",")]
    return written if all(_IDENTITY.match(item) for item in written) else None


def _trace_link(value: str) -> TraceLink | None:
    """The trace link a `realizes` part writes, or `None` where its form is anything else: answers
    as `<reference> "<name>"`, comma-separated, each reference once, or `derived` alone."""
    if value == DERIVED:
        return TraceLink((), derived=True)
    if not _TRACE_LINK.match(value):
        return None
    answers = tuple(re.findall(_ANSWER_NAMED, value))
    references = [reference for reference, _ in answers]
    return TraceLink(answers) if len(set(references)) == len(references) else None


def _trace_link_problems(read: Entry) -> list[Diagnostic]:
    """A trace link is optional, since most questions inherit theirs; when written, it reads as
    one."""
    said = read.parts.get("realizes")
    if said is None or _trace_link(said.value) is not None:
        return []
    return [Diagnostic(read.record, said.line, f"realizes is `{said.value}`, {_NOT_A_TRACE_LINK}")]


_NOT_A_TRACE_LINK = 'not a trace link: answers as `<reference> "<name>"`, comma-separated, each once, or `derived`'


def _rung(value: str) -> tuple[tuple[str, str], ...] | None:
    """The rungs a `rung` part writes, `(ladder, rung)` each, or `None` where its form is anything
    else: `<ladder>: <rung>`, comma-separated, each ladder once.

    Only the form is the store's: the rungs' names and their order are each ladder's mechanism's.
    """
    # TODO q-ggpx2r: a ladder's rungs are checked by name, and a lowering told, once
    # its mechanism declares them.
    if not _RUNG.match(value):
        return None
    rungs = tuple(re.findall(_RUNG_NAMED, value))
    ladders = [ladder for ladder, _ in rungs]
    return rungs if len(set(ladders)) == len(ladders) else None


def _rung_problems(read: Entry) -> list[Diagnostic]:
    said = read.parts.get("rung")
    if said is None or _rung(said.value) is not None:
        return []
    return [Diagnostic(read.record, said.line, f"rung is `{said.value}`, {_NOT_A_RUNG}")]


_NOT_A_RUNG = "not a rung: `<ladder>: <rung>`, comma-separated, each ladder once"


def _asks_problems(read: Entry) -> list[Diagnostic]:
    """An entry asks the person in one form and only while it is open: a closed one carrying the
    part says the person was asked of a question already settled."""
    said = read.parts.get("asks")
    if said is None:
        return []
    if not _ASKS.match(said.value):
        return [Diagnostic(read.record, said.line, f"asks is `{said.value}`, not `the person, YYYY-MM-DD`")]
    if read.state is not None and not read.open:
        return [Diagnostic(read.record, said.line, "asks the person and is closed; a closed question asks nobody")]
    return []


def _role_form_problems(read: Entry) -> list[Diagnostic]:
    said = read.parts.get(ROLE)
    if said is None or said.value:
        return []
    return [Diagnostic(read.record, said.line, f"role is empty, not a role or `{NO_ROLE}`")]


def _relation_form_problems(read: Entry) -> list[Diagnostic]:
    """A relation is written as ids: one parent, any number of dependencies."""
    notes = []
    parent = read.parts.get("part of")
    if parent and not _IDENTITY.match(parent.value):
        notes.append(Diagnostic(read.record, parent.line, f"part of is `{parent.value}`, not one id"))
    dependencies = read.parts.get("depends on")
    if dependencies and _ids(dependencies.value) is None:
        notes.append(
            Diagnostic(
                read.record, dependencies.line, f"depends on is `{dependencies.value}`, not a list of ids"
            )
        )
    return notes


def _state_problems(read: Entry) -> list[Diagnostic]:
    said = read.parts.get("state")
    if said is None:
        return [Diagnostic(read.record, 1, "has no state")]
    if read.state is None:
        return [
            Diagnostic(
                read.record,
                said.line,
                f"state is `{said.value}`, not `open` or `closed:<kind>` over {', '.join(KINDS)}, "
                "with `, suspect` after it at most",
            )
        ]
    if read.open and "answer" in read.parts:
        return [Diagnostic(read.record, read.parts["answer"].line, "is open and carries an answer")]
    return []


def _strike_problems(read: Entry) -> list[Diagnostic]:
    """A strike is optional, since entries written before the count have none; when written, it
    reads as the writer writes it."""
    said = read.parts.get("struck")
    if said is None or read.strike is not None:
        return []
    return [Diagnostic(read.record, said.line, f"struck is `{said.value}`, not `<n>, last <YYYY-MM-DDTHH:MMZ>`")]


def _opened_problems(read: Entry) -> list[Diagnostic]:
    """`opened` is optional, since entries written before it have none; when written, it reads as
    the writer writes it."""
    said = read.parts.get("opened")
    if said is None or read.opened is not None:
        return []
    return [Diagnostic(read.record, said.line, f"opened is `{said.value}`, not `<YYYY-MM-DDTHH:MM:SSZ>`")]


def _name_problems(root: Path, read: Entry, stem: re.Match[str]) -> list[Diagnostic]:
    """The filename's id is the title's. The name keeps the words the question was opened with
    while a reword changes the title, so the slug is never held to the words."""
    if read.identity is None or stem.group(1) == read.identity:
        return []
    return [Diagnostic(read.record, 1, f"is named {stem.group(1)} and its title says {read.identity}")]

def _words(text: str) -> list[str]:
    """A text's words as a slug spells them, in any script: its letters, digits and the marks
    written on them, lower case, composed so a name reads the same from a filesystem that
    decomposes it, an apostrophe dropped inside a word."""
    text = unicodedata.normalize("NFC", re.sub(r"['’]", "", text.lower()))
    return "".join(c if c.isalnum() or unicodedata.category(c)[0] == "M" else " " for c in text).split()


# --- the answer ---------------------------------------------------------------------------------


def _answer_problems(root: Path, read: Entry) -> list[Diagnostic]:
    """A closed question points to its answer and never holds it (decision 43, a closed entry points to its answer).

    What it points to depends on how it closed: the doc, ADR or code that decided it; the
    question it was merged into or superseded by; for a deferral, the condition and the default
    to act on meanwhile; for a dead end, its one-line reason.
    """
    if read.kind is None:
        return []
    answer = read.parts.get("answer")
    if answer is None:
        return [
            Diagnostic(read.record, read.parts["state"].line, f"is closed:{read.kind} and has no answer")
        ]
    if read.kind == "decided":
        return _decision_link_problems(root, read, answer)
    if read.kind in ("merged", "superseded") and not _IDENTITY.match(answer.value):
        return [
            Diagnostic(
                read.record, answer.line, f"a {read.kind} answer is the id it points to, not `{answer.value}`"
            )
        ]
    if read.kind == "deferred" and not _DEFERRAL.match(answer.value):
        return [
            Diagnostic(
                read.record, answer.line, "a deferred answer reads `until <condition>, meanwhile <default>`"
            )
        ]
    return []


def _decision_link_problems(root: Path, read: Entry, answer: Part) -> list[Diagnostic]:
    """At least one link, and every link resolving: a renamed heading breaks it as a moved file does."""
    written = citations(answer.value)
    if not written:
        return [Diagnostic(read.record, answer.line, "a decided answer is not a link to what decided it")]
    return [
        Diagnostic(read.record, answer.line, f"the answer links {link}, which does not resolve")
        for link in written
        if not _resolves(root, read.record, link)
    ]


def _resolves(root: Path, citing: str, written: str) -> bool:
    target = target_of(written)
    if target.elsewhere:
        return True
    record = cited_record(root, citing, target)
    if record is None or not (root / record).exists():
        return False
    anchor = target.fragment[1:]
    if not anchor or not record.endswith(".md"):
        return True
    return anchor in _anchors((root / record).read_text(encoding="utf-8"))


def _anchors(text: str) -> set[str]:
    """The fragment each heading of a markdown file answers to, as the host renders it: lower
    case, punctuation dropped, each space a hyphen, a repeated heading numbered from its second."""
    seen: dict[str, int] = {}
    anchors: set[str] = set()
    inside_fence = False
    for line in text.splitlines():
        if _FENCE.match(line):
            inside_fence = not inside_fence
            continue
        heading = _HEADING.match(line)
        if inside_fence or heading is None:
            continue
        slug = re.sub(r"[^\w\- ]", "", heading.group(1).strip().lower()).replace(" ", "-")
        count = seen.get(slug, 0)
        seen[slug] = count + 1
        anchors.add(slug if count == 0 else f"{slug}-{count}")
    return anchors


# --- the decisions list -------------------------------------------------------------------------


def waiting_decisions(root: Path, read: Entry) -> list[str]:
    """The opening words of each decision in the entry's `## Decisions` list that has no home yet.

    A decision lands as it is made; one with nowhere to land yet waits in that list, and takes
    `→ <link>` when it lands (the user, 2026-10-11). The script reads the list and never writes it:
    the body stays the agent's.
    """
    return [_opening_words(item) for item in _decisions(read.body) if not _has_home(root, read.record, item)]


def is_home(root: Path, citing: str, written: str) -> bool:
    """Whether a link holds a decision for good: it resolves, and to a file outside the store, a
    ticket and an RFC — a question's body is where a decision waits, and a ticket and its plan
    expire once their work lands (the user, 2026-10-11)."""
    target = target_of(written)
    if target.elsewhere:
        return True
    record = cited_record(root, citing, target)
    return record is not None and not record.startswith(NOT_HOMES) and _resolves(root, citing, written)


def _decisions(body: str) -> list[str]:
    """Each item of the body's `## Decisions` list, `- ` or `N. `, its indented lines joined to it.

    The list runs to the next `## ` heading; prose between its items, as the bodies written before
    the list was read hold it, belongs to no item, and a fenced block is an illustration.
    """
    items: list[str] = []
    within = inside_fence = continuing = False
    for line in body.splitlines():
        if _FENCE.match(line):
            inside_fence = not inside_fence
            continuing = False
            continue
        item = _ITEM.match(line)
        if inside_fence:
            continue
        if line.startswith("## "):
            within = line.rstrip() == DECISIONS
            continuing = False
        elif within and item:
            items.append(item.group(1))
            continuing = True
        elif within and continuing and _CONTINUATION.match(line):
            items[-1] += f" {line.strip()}"
        else:
            continuing = False
    return items


def _has_home(root: Path, citing: str, item: str) -> bool:
    """Whether a decision names a home after its arrow, and only homes."""
    _, arrow, after = item.partition(ARROW)
    links = citations(after) if arrow else []
    return bool(links) and all(is_home(root, citing, link) for link in links)


def _opening_words(item: str) -> str:
    """The decision as a refusal names it: its first words, emphasis dropped."""
    return " ".join(item.replace("*", "").split()[:8])


def _waiting_problems(root: Path, entries: list[Entry]) -> list[Diagnostic]:
    """A live closed entry still holding a decision with no home: a hand edit did what `close`
    refuses. An archived entry is history and is not read for it."""
    return [
        Diagnostic(
            read.record,
            read.parts["state"].line,
            f'is closed and its Decisions list holds a decision with no home yet: "{words}"',
        )
        for read in entries
        if read.kind and not read.archived
        for words in waiting_decisions(root, read)
    ]


# --- the store as a whole -----------------------------------------------------------------------


def _identity_problems(entries: list[Entry]) -> list[Diagnostic]:
    """An id is one question's, live or archived: two files holding it make every reference to it
    ambiguous."""
    holders: dict[str, list[str]] = {}
    for read in entries:
        if read.identity:
            holders.setdefault(read.identity, []).append(read.record)
    return [
        Diagnostic(records[1], 1, f"{identity} is held by two files: {', '.join(records)}")
        for identity, records in sorted(holders.items())
        if len(records) > 1
    ]


# --- the relations ------------------------------------------------------------------------------


def _relation_problems(entries: list[Entry], index: dict[str, Entry]) -> list[Diagnostic]:
    """Relations are ids resolved over every entry, finished ones included: a finished question is
    still the same question."""
    return _orphans(entries, index) + _cycles(index) + _unmarked_suspects(entries, index)


def _orphans(entries: list[Entry], index: dict[str, Entry]) -> list[Diagnostic]:
    notes = []
    for read in entries:
        named = [("part of", read.parent)] + [("depends on", each) for each in read.dependencies]
        named.append(("answer", read.points_to))
        for relation, identity in named:
            if identity and identity not in index:
                line = read.parts[relation].line
                notes.append(
                    Diagnostic(read.record, line, f"{relation} names {identity}, which no entry holds")
                )
    return notes


def _cycles(index: dict[str, Entry]) -> list[Diagnostic]:
    """Each cycle in *part of* once, reported at its lowest id: a cycle has no root to draw a path
    from."""
    notes = []
    reported: set[str] = set()
    for start in sorted(index):
        walked: list[str] = []
        at: str | None = start
        while at in index and at not in walked:
            walked.append(at)
            at = index[at].parent
        if at not in walked:
            continue
        cycle = walked[walked.index(at) :]
        if reported.isdisjoint(cycle):
            reported.update(cycle)
            lowest = index[min(cycle)]
            notes.append(
                Diagnostic(lowest.record, None, f"part of runs in a cycle: {' → '.join(sorted(cycle))}")
            )
    return notes


def _unmarked_suspects(entries: list[Entry], index: dict[str, Entry]) -> list[Diagnostic]:
    """A closed entry whose ground moved and which does not say so.

    Two grounds are visible to a script: a parent reopened, which is its closure as *superseded*;
    and a dependency still open, which the entry was decided under. An entry already marked
    suspect says what this would, so it is not reported again.
    """
    notes = []
    for read in entries:
        if read.open or read.suspect or read.kind is None:
            continue
        parent = index.get(read.parent or "")
        if parent is not None and parent.kind == "superseded":
            notes.append(
                Diagnostic(
                    read.record,
                    read.parts["part of"].line,
                    f"is closed under {parent.identity} {parent.question}, which was superseded, and is not suspect",
                )
            )
        for identity in read.dependencies:
            if identity in index and index[identity].open:
                notes.append(
                    Diagnostic(
                        read.record,
                        read.parts["depends on"].line,
                        f"is closed, depends on {_named(index, identity)}, which is open, and is not suspect",
                    )
                )
    return notes


# --- for a person to settle ---------------------------------------------------------------------


def _likely_twins(entries: list[Entry]) -> list[Finding]:
    """Live title pairs sharing enough content words to be one question asked twice.

    Only live entries are paired: they track the open count, while finished ones grow without bound
    and are searched by title when a question looks asked before (decision 43, a closed entry points to its answer). Merging is a
    person's call, so a pair is a finding and never a failure.
    """
    live = [
        (read, set(_words(read.question)) - _STOPWORDS) for read in entries if not read.archived
    ]
    notes = []
    for at, (one, one_words) in enumerate(live):
        for other, other_words in live[at + 1 :]:
            shared = one_words & other_words
            shorter = min(len(one_words), len(other_words))
            if len(shared) >= TWIN_SHARED_WORDS and 2 * len(shared) >= shorter:
                notes.append(
                    Finding(
                        other.record,
                        1,
                        f"{one.identity} {one.question} and {other.identity} may be one question: both ask about "
                        + ", ".join(sorted(shared)),
                    )
                )
    return notes


def _unstated(entries: list[Entry], index: dict[str, Entry]) -> list[Finding]:
    """Each live open question at the top of the work its owner answers that has no `Where it
    stands` — the one its ticket's `Answers` names, read from the store's parts alone: a child its
    owner also owns is held by the parent's picture. A finding, since the questions written before
    the rule get theirs at their next touch (q-hzwok3 what-does-spec-own, decision 2)."""
    notes = []
    for read in entries:
        owner = _owner(read)
        if read.archived or not read.open or owner is None:
            continue
        parent = index.get(read.parent or "")
        if parent is not None and _owner(parent) == owner:
            continue
        if not any(line.strip() == WHERE_IT_STANDS for line in read.body.splitlines()):
            label = _LINK_LABEL.match(read.parts["owner"].value)
            named = label.group(1) if label else posixpath.basename(owner)
            notes.append(Finding(read.record, 1, f"{read.identity} is answered by {named} and has no Where it stands"))
    return notes


def _form_problems(root: Path, entries: list[Entry]) -> list[Diagnostic]:
    """Each entry whose body leaves the form (q-rslc3e how-is-a-questions-body-kept-serving-whoever-takes-it-up-as-its-argument-grows): nothing before its first section but blank
    lines; no section but `Where it stands` and `Decisions`, each once and in that order, and no
    dated heading within them, which is evidence; last, where it has evidence, one line naming its
    own file, which exists; and no file of evidence its entry does not name, or with no entry. A
    heading in a fenced block is text. A diagnostic: the store was brought to the form at once
    (decision 3), and the check holds it there (decision 2)."""
    beside = {
        name[len(EVIDENCE) + 1 : -3]
        for name in corpus(root)
        if name.startswith(f"{EVIDENCE}/") and name.endswith(".md")
    }
    notes: list[Diagnostic] = []
    for read in entries:
        notes += _body_form(root, read, beside)
    known = {read.identity for read in entries}
    notes += [
        Diagnostic(f"{EVIDENCE}/{name}.md", 1, f"{EVIDENCE}/{name}.md is evidence of no entry, against the form")
        for name in sorted(beside - known)
    ]
    return notes


_OPENING_FENCE = re.compile(r"^ {0,3}(?P<run>`{3,}|~{3,})(?P<info>.*)$")
_ANY_HEADING = re.compile(r"^ {0,3}(?P<level>#{1,6})(?: +(?P<text>.*?))?(?: +#+)? *$")
_DATED = re.compile(r"\d{4}-\d{2}-\d{2}")


def _body_form(root: Path, read: Entry, beside: set[str]) -> list[Diagnostic]:
    who = read.identity or read.record
    whole = (root / read.record).read_text(encoding="utf-8").replace("\r\n", "\n")
    at = whole.find(read.body) if read.body else -1
    first = whole.count("\n", 0, at) + 1 if at >= 0 else 1
    notes: list[tuple[int, str]] = []
    seen: list[str] = []
    evidence_at: int | None = None
    after_evidence = False
    fence: str | None = None
    for offset, line in enumerate(read.body.splitlines()):
        number = first + offset
        if fence is not None:
            if re.match(rf"^ {{0,3}}{re.escape(fence[0])}{{{len(fence)},}}\s*$", line):
                fence = None
            continue
        opening = _OPENING_FENCE.match(line)
        if opening and not (opening.group("run")[0] == "`" and "`" in opening.group("info")):
            fence = opening.group("run")
            after_evidence = after_evidence or evidence_at is not None
            continue
        heading = _ANY_HEADING.match(line)
        if heading:
            level = len(heading.group("level"))
            said = f"{heading.group('level')} {heading.group('text') or ''}".rstrip()
            if evidence_at is not None:
                after_evidence = True
            if level <= 2 and said not in FORM:
                notes.append((number, f"{who} holds `{said}`, a section against the form"))
            elif level <= 2 and said in seen:
                notes.append((number, f"{who} holds `{said}` twice, against the form"))
            elif level <= 2:
                if seen and FORM.index(said) < FORM.index(seen[-1]):
                    notes.append((number, f"{who} holds `{said}` after `{seen[-1]}`, against the form"))
                seen.append(said)
            elif _DATED.search(said):
                notes.append((number, f"{who} holds the dated heading `{said}`, evidence against the form"))
            continue
        evidence = _EVIDENCE_LINE.match(line)
        if evidence:
            if evidence_at is not None:
                notes.append((number, f"{who} names its evidence twice, against the form"))
                continue
            evidence_at = number
            if evidence.group("file") != f"{who}.md":
                notes.append((number, f"{who} names a file of evidence not its own, against the form"))
            elif evidence.group("label") != who:
                notes.append((number, f"{who} labels its evidence line other than by its id, against the form"))
            elif who not in beside:
                notes.append((number, f"{who} names {EVIDENCE}/{who}.md, which does not exist, against the form"))
            continue
        if line.strip():
            if evidence_at is not None:
                after_evidence = True
            elif not seen and not any("before its first section" in note for _, note in notes):
                notes.append((number, f"{who} holds text before its first section, against the form"))
    if evidence_at is not None and after_evidence:
        notes.append((evidence_at, f"{who} holds its evidence line before its end, against the form"))
    if evidence_at is None and who in beside:
        notes.append((first, f"{who} has evidence beside it and no line naming it, against the form"))
    return [Diagnostic(read.record, number, note) for number, note in notes]


def _unrunged(entries: list[Entry]) -> list[Finding]:
    """Each live open question without a `rung` part, in a store that uses the part: one whose
    method declares a ladder has given some question a rung, and then every open one carries its
    own (q-huss2x how-is-the-path-ahead-found-and-shown, decision 2). A store with no rung anywhere has no ladder, and is asked
    nothing. A finding, not a diagnostic: another session's question gains its rung at that
    session's next touch."""
    live = [read for read in entries if not read.archived]
    if not any("rung" in read.parts for read in live):
        return []
    return [
        Finding(read.record, 1, f"{read.identity} is open and has no rung")
        for read in live
        if read.open and "rung" not in read.parts
    ]


def _role_problems(entries: list[Entry], table: sessions.RolesTable | None) -> list[Diagnostic]:
    """Each mark, on a closed question too, naming a role the tree's table lacks, or standing in a
    tree with no table. A table whose file cannot be read judges no mark: that it cannot is the
    one fault told."""
    if table is not None and not table.readable:
        return []
    return [
        Diagnostic(read.record, read.parts[ROLE].line, f"role is `{read.role_mark}`, {_NO_TABLE if table is None else _NOT_NAMED}")
        for read in entries
        if read.role_mark and not _in_the_table(read.role_mark, table)
    ]


def _in_the_table(mark: str, table: sessions.RolesTable | None) -> bool:
    return table is not None and mark in (*table.held, NO_ROLE)


_NOT_NAMED = f"which the table of roles in {sessions.LOCAL_RULES} does not name"
_NO_TABLE = (
    f"and {sessions.LOCAL_RULES} holds no table of roles, a table headed `| role | session | zone |` "
    "with a row to a role; marks left from one that is gone are taken off with it put back"
)


def _repeats(index: dict[str, Entry], read: Entry) -> bool:
    """Whether its mark says what it would have without one: its parent's role, or for a root none.
    In a cycle, which the check refuses, the parent's role may be this mark itself, so it repeats
    nothing."""
    if read.role_mark is None or read.identity in [above.identity for above in _ancestry(index, read.parent or "")]:
        return False
    said = None if read.role_mark == NO_ROLE else read.role_mark
    return said == role_of(index, read.parent or "")


def _repeating_marks(entries: list[Entry], index: dict[str, Entry], table: sessions.RolesTable | None) -> list[Finding]:
    """Each mark that repeats its parent's role, which two sessions writing at once or a hand
    leave. A finding: the role is right today, and stays behind when the parent's changes. A mark
    the table refuses is told as that alone, since the call named here would be refused too."""
    return [
        Finding(
            read.record, read.parts[ROLE].line,
            f"{_named(index, read.identity or '')} has the role {read.role_mark}, which repeats its parent's; "
            f"`role {read.identity} {read.role_mark}` takes the mark off",
        )
        for read in entries
        if _repeats(index, read) and _in_the_table(read.role_mark or "", table)
    ]


def _held_by_no_role(entries: list[Entry], index: dict[str, Entry]) -> list[Finding]:
    """The open questions no role answers for, by the topmost question of each stretch, since one
    mark on it serves the stretch. A stretch runs through closed questions, which it does not
    count."""
    open_under: Counter[str] = Counter()
    for read in entries:
        if not read.open or role_of(index, read.identity or "") is not None:
            continue
        topmost = read
        for above in _ancestry(index, read.identity or ""):
            if role_of(index, above.identity or "") is not None:
                break
            topmost = above
        open_under[topmost.identity or ""] += 1
    return [
        Finding(
            index[identity].record, 1,
            f"{_named(index, identity)}: {count} open question{'' if count == 1 else 's'} from it down with no role; "
            f"`--tree {identity}` draws them",
        )
        for identity, count in sorted(open_under.items())
    ]


def _owner(read: Entry) -> str | None:
    """The file an entry's owner links, from the tree's root, so links written from different
    depths name one owner alike."""
    said = read.parts.get("owner")
    target = _LINK_TARGET.search(said.value) if said else None
    if target is None:
        return None
    return posixpath.normpath(posixpath.join(posixpath.dirname(read.record), target.group(1)))


def owner_named_alone(value: str) -> tuple[str, str] | None:
    """The record's id and the slug its linked file bears, where an owner part names the record by
    the id alone, as an older `assign` wrote it — never an id alone; `None` where the link's text
    already says more than the id, or the file bears no record's id."""
    label, target = _LINK_LABEL.match(value), _LINK_TARGET.search(value)
    if label is None or target is None:
        return None
    path = re.split(r"[#?]", target.group(1).strip("<>"), maxsplit=1)[0]
    named = _RECORD_ID.match(posixpath.splitext(posixpath.basename(path))[0])
    if named is None or label.group(1) != named.group(1):
        return None
    return named.group(1), named.group(2)


def _owners_named_alone(entries: list[Entry]) -> list[Finding]:
    """Each entry whose owner names its record by the id alone. A finding: the lines an older
    `assign` wrote predate the slug, and the store's one-time bringing to the form mends them."""
    notes = []
    for read in entries:
        said = read.parts.get("owner")
        named = owner_named_alone(said.value) if said else None
        if named is not None:
            notes.append(Finding(
                read.record, said.line,
                f"{read.identity}'s owner names {named[0]} by its id alone, its slug {named[1]} missing; bring_to_form.py mends it",
            ))
    return notes


# --- the window ---------------------------------------------------------------------------------


@dataclass(frozen=True)
class Store:
    """The live questions as a tree, with every id resolvable and every session's row.

    The tree is the live entries alone: a finished subtree stays in the store and no window draws
    it. Ids still resolve over every entry, finished ones included.
    """

    root: Path
    index: dict[str, Entry]
    children: dict[str, list[Entry]]
    roots: list[Entry]
    sessions: list[sessions.Session]

    def path(self, identity: str) -> list[Entry]:
        """From the root down to the question, following *part of* lines."""
        return list(reversed(_ancestry(self.index, identity)))

    def under(self, identity: str) -> list[Entry]:
        """Every live question below this one, in the walk's order."""
        found: list[Entry] = []
        waiting = list(self.children.get(identity, []))
        while waiting:
            read = waiting.pop()
            found.append(read)
            waiting += self.children.get(read.identity or "", [])
        return sorted(found, key=tree_order)


def draw_id() -> str:
    """One id at random (docs/architecture.md: "Question store"). A module function, so a test can
    draw its own."""
    return _random_id(secrets.choice)


def _random_id(choice: Callable[[str], str]) -> str:
    """Six characters of the alphabet, drawn again until they hold a letter and a digit."""
    while True:
        drawn = "".join(choice(ID_ALPHABET) for _ in range(6))
        if any(each.isalpha() for each in drawn) and any(each.isdigit() for each in drawn):
            return f"q-{drawn}"


def _ancestry(index: dict[str, Entry], identity: str) -> list[Entry]:
    """The question and every question it is part of, up to its root. A cycle stops the walk
    where it would repeat, so a broken store still renders."""
    found: list[Entry] = []
    at = index.get(identity)
    while at is not None and at not in found:
        found.append(at)
        at = index.get(at.parent or "")
    return found


def realizes(index: dict[str, Entry], identity: str) -> TraceLink | None:
    """What a question realizes: its own trace link, else its nearest ancestor's, else `None` —
    trace propagation, computed when read and never copied into a sub-question (the user,
    2026-10-13).
    A link whose form cannot be read is the check's to report, and is passed over here."""
    return next((carrier.trace_link for carrier in _ancestry(index, identity) if carrier.trace_link), None)


def role_of(index: dict[str, Entry], identity: str) -> str | None:
    """The role that answers for a question: its own mark's, else its nearest marked ancestor's,
    else `None` — computed when read and never copied into a child
    (docs/architecture.md: "Question store"). Whether the tree's table names the role is the
    check's to say."""
    mark = next((carrier.role_mark for carrier in _ancestry(index, identity) if carrier.role_mark), None)
    return None if mark == NO_ROLE else mark


def read_store(root: Path, seen: dict[str, bytes] | None = None) -> Store:
    """The store as the window and the wake read it. A file the check would report is read as far
    as it goes, and one that cannot be read at all is left out — the check is what says so."""
    entries, _, _ = _entries(root, seen)
    rows, _, _ = sessions.rows(root)
    live = sorted((read for read in entries if read.identity and not read.archived), key=tree_order)
    children: dict[str, list[Entry]] = {}
    for read in live:
        if read.parent:
            children.setdefault(read.parent, []).append(read)
    index = {read.identity: read for read in entries if read.identity}
    roots = [read for read in live if read.parent is None or read.parent not in index]
    return Store(root, index, children, roots, rows)


def due(root: Path, read: Entry) -> bool:
    """Whether a straw dog bound to this question is due: its text waited on an answer that has
    now landed, or on a question that no longer stands (the user, 2026-10-03 and 2026-10-04).

    A decided answer has landed when every link it holds is a home: while one cites a question's
    list, a ticket or an RFC, the decision waits there and has not reached its home (the user,
    2026-10-11). A merge or a supersession is never due: the binding follows the successor. A
    deferral, an open question and a suspect one are never due.
    """
    if read.suspect:
        return False
    if read.kind in ("moot", "pruned"):
        return True
    answer = read.parts.get("answer")
    if read.kind != "decided" or answer is None:
        return False
    links = citations(answer.value)
    return bool(links) and all(is_home(root, read.record, link) for link in links)


def successor(index: dict[str, Entry], read: Entry) -> Entry | None:
    """The question that finally stands where a merged or superseded one stood, following a chain
    of them to its end; `None` for a question that stands itself, or a chain that breaks or loops."""
    seen = [read]
    at = read
    while at.points_to:
        at = index.get(at.points_to)
        if at is None or at in seen:
            return None
        seen.append(at)
    return at if at is not read else None


def window(root: Path, tag: str, full: bool = False, before: str = "") -> str:
    """What the agent reads before placing a message: the session's position and what is near it.

    It prints position, never relevance — it has no idea what the message says. It opens with what
    the session acts on, inside what a host shows of a text past its cap, the text it is led by,
    `before`, counted. Below stand the children of each question on the path, and no more, since a
    host shows whole only what stays under its cap; what stands deeper is `--tree`'s, drawn under
    the one question a message leads to. The rendering is measured by the window test in the
    mechanism's evidence; a change to it reruns it.

    A text past `LEAD_ROOM` stands after the opening, and the rest of the window waits, so that the
    host cuts neither: what was drawn is not remembered, and the next message draws the whole.

    Every window drawn stays in the conversation, so one is drawn only when something moved: when
    neither this session's position nor any entry changed since the last one, a single line says
    so (decision 44, each host's hook delivers the window). Another session's position alone is not a change; a unit held, or
    taken from this session, is. `full` draws it all the same.

    Either form ends with the counters, since a ticket or a straw dog moves while no entry does.
    """
    led = f"{before}\n\n" if before else ""
    if not (root / STORE).is_dir():
        return f"{led}no store at {STORE}/: nothing to place a message in yet"
    seen: dict[str, bytes] = {}
    store = read_store(root, seen)
    held = sessions.held(root, tag)
    counters = _counters(root, store, tag)
    fingerprint = _fingerprint("".join(_drawn(store, held, room=0, moving=False)) + _own_copy(root))
    memory = sessions.memory(root, tag)
    if not full and memory.is_file() and memory.read_text(encoding="utf-8") == fingerprint:
        # The one line in front of most turns names the act, since "nothing moved" read as nothing
        # to do and the turn's `at` went unmade (rule failure 16). It names the choice and fills in
        # no id: the stored one, offered as the call, read as the placement (rule failure 18).
        return led + (
            f"window unchanged since your last one: {_session_named(store, held.tag)} at {_position(store, held.current)}; "
            f"say what this turn is — on a question, `questions.py at q-N --session {held.tag}` on the "
            f"one that contains the message; a process, no call — "
            f"or `--window --session {held.tag} --full` to draw it again\n{counters}"
        )
    if len(before) > LEAD_ROOM:
        sessions.forget_window(root, tag)
        head, _ = _drawn(store, held, min(HEAD_ROOM, HOST_ROOM - len(f"\n\n{led}{counters}")))
        return f"{head}\n\n{led}{counters}"
    head, rest = _drawn(store, held, HEAD_ROOM - len(led))
    memory.parent.mkdir(parents=True, exist_ok=True)
    memory.write_text(fingerprint, encoding="utf-8")
    return f"{led}{head}{rest}{_own_copy(root)}\n\n{counters}"


def _own_copy(root: Path) -> str:
    """In a linked worktree — a `.git` file where a main checkout holds the folder — the store read
    and written is that branch's own copy, which the main checkout does not see until the branch is
    merged: said once in each drawn window."""
    # TODO q-4seese: leaves once the questions live on a branch of their own, seen alike from every worktree.
    if not (root / ".git").is_file():
        return ""
    return (
        "\n\nthis worktree reads and writes its own branch's copy of the store: what it opens or closes "
        "reaches the other sessions only when the branch is merged"
    )


# --- the counters -------------------------------------------------------------------------------


@dataclass
class Counted:
    """What a window counted, by the names that tell one member from another: a ticket by its
    record, a question by its id, a straw dog by its record and the question it binds — never its
    line, which an edit above it moves. `records` holds each scanned record's size, time and
    bindings, so the next window reads again only what moved."""

    tickets: list[str]
    questions: list[str]
    records: dict[str, tuple[int, int, list[tuple[int, str]]]]

    @property
    def dogs(self) -> list[tuple[str, str]]:
        return [(name, bound) for name, (_, _, found) in self.records.items() for _, bound in found]


def _counters(root: Path, store: Store, tag: str) -> str:
    """The line a reply copies: open tickets, open questions and straw dogs, each with how many came
    and went since this session's previous window, its memory then moved to this one."""
    memory = Path(f"{sessions.memory(root, tag)}.counted")
    before, remembered = _recalled(memory)
    now = _tally(root, store, before.records if before else {})
    # Written by hand, and only when it moved: `asdict` copies every binding deeply, and closing a
    # written file costs more than the rest of the count, on every turn.
    said = json.dumps({"tickets": now.tickets, "questions": now.questions, "records": now.records})
    if said != remembered:
        memory.parent.mkdir(parents=True, exist_ok=True)
        memory.write_text(said, encoding="utf-8")
    kinds = (
        ("🎫", now.tickets, before.tickets if before else None),
        ("❓", now.questions, before.questions if before else None),
        ("🐕", now.dogs, before.dogs if before else None),
    )
    return " · ".join(f"{glyph} {len(named)}{_came_and_went(earlier, named)}" for glyph, named, earlier in kinds)


def _came_and_went(earlier: list | None, named: list) -> str:
    """` (+came-went)` after the total, each only where it is not nought and the brackets only
    where they hold one (the user, 2026-10-12); members matched by name and counted as many times
    as they stand. No earlier count — the session's first window — is nothing to compare, never
    everything come."""
    if earlier is None:
        return ""
    then, now = Counter(earlier), Counter(named)
    came, went = sum((now - then).values()), sum((then - now).values())
    moved = (f"+{came}" if came else "") + (f"-{went}" if went else "")
    return f" ({moved})" if moved else ""


def _tally(root: Path, store: Store, known: dict[str, tuple[int, int, list[tuple[int, str]]]]) -> Counted:
    # TODO q-2zouxq: the ticket count is the method's to add, not the store's to read.
    # The ticket mechanism says what a live ticket is; imported here, since it imports this module.
    import tickets

    stamps = _straw_dog_records(root)
    return Counted(
        tickets=tickets.live_tickets(list(stamps)),
        questions=sorted(read.identity for read in store.index.values() if read.open and read.identity),
        records={name: _scanned(root, name, stamp, known.get(name)) for name, stamp in sorted(stamps.items())},
    )


def _straw_dog_records(root: Path) -> dict[str, tuple[int, int]]:
    """Every record of the straw-dog scope with its size and time, by walking it: a quarter of
    what asking Git costs, at the price of counting a record Git ignores, which the listing skips."""
    found: dict[str, tuple[int, int]] = {}
    for prefix in STRAW_DOG_SCOPE:
        top = os.path.join(root, prefix)
        if os.path.isfile(top):
            stat = os.stat(top)
            found[prefix] = (stat.st_size, stat.st_mtime_ns)
        elif os.path.isdir(top):
            _walked(top, prefix, found)
    return {name: stamp for name, stamp in found.items() if in_straw_dog_scope(name)}


def _walked(folder: str, inside: str, found: dict[str, tuple[int, int]]) -> None:
    # The directory's own listing carries each file's size and time on Windows, so no file is
    # stat'ed again: on every turn the walk is most of the counters' cost.
    with os.scandir(folder) as listed:
        for item in listed:
            name = f"{inside}/{item.name}"
            if item.is_dir(follow_symlinks=False):
                _walked(item.path, name, found)
            elif item.is_file():
                stat = item.stat()
                found[name] = (stat.st_size, stat.st_mtime_ns)


def _scanned(
    root: Path, name: str, stamp: tuple[int, int], known: tuple[int, int, list[tuple[int, str]]] | None
) -> tuple[int, int, list[tuple[int, str]]]:
    """A record's size, time and bindings — the remembered ones while its size and time stand."""
    if known is not None and (known[0], known[1]) == stamp:
        return known
    return stamp[0], stamp[1], bindings_in(name, read_text(root, name))


def _recalled(memory: Path) -> tuple[Counted | None, str | None]:
    """The previous window's count and the text it was read from, or `None` where there is none to
    read — never a failure, since a window that cannot compare still counts."""
    try:
        text = memory.read_text(encoding="utf-8")
        said = json.loads(text)
        records = {name: (size, time, [tuple(found) for found in bound]) for name, (size, time, bound) in said["records"].items()}
        return Counted(said["tickets"], said["questions"], records), text
    except (OSError, ValueError, KeyError, TypeError):
        return None, None


def _drawn(store: Store, held: sessions.Session, room: int, moving: bool = True) -> tuple[str, str]:
    """The window: its head, at most `room` characters — where the session stands, the waits it puts
    to the person, who else is running, and how to draw the whole — then the rest, titles whole.

    What does not fit the head is counted in it and listed below; where the session stands is never
    cut. The other sessions are seated first, one row kept for a wait, and those holding a unit
    before the rest where not all fit, since a session reads the holds before it acts on a unit
    (S9). With `moving` false their rows leave their positions out, and stand in no order a move
    changes; whose a wait is, is read from where they stand all the same."""
    current = held.current if held.current in store.index else None
    others = [other for other in store.sessions if other.running and other.tag != held.tag]
    if not moving:
        others.sort(key=lambda other: other.tag)
    waits = _branch_asking(store, current, others) if current else []
    standing = _standing_lines(store, held, current)
    wait_rows = [f"  {_titled(store, read.identity, 64)}" for read in waits]
    fixed = standing + ["", _counted(WAITS, len(waits), 0), "", _counted(ELSEWHERE, len(others), 0), "", _THE_WHOLE]
    free = room - len("\n".join(fixed)) - 2 * len(str(len(waits) + len(others)))

    def other_rows() -> list[str]:
        return [_session_row(store, other, moving, 34, 26) for other in others]

    for_sessions = free - len("\n".join(wait_rows[:1])) - 1
    if _seated(other_rows(), for_sessions) < len(others):
        others.sort(key=lambda other: _unit_of(store, other) is None)
    seated = _seated(other_rows(), for_sessions)
    free -= sum(len(row) + 1 for row in other_rows()[:seated])
    shown = _seated(wait_rows, free)
    head = [*standing, ""]
    if waits:
        head += [_counted(WAITS, len(waits), shown), *wait_rows[:shown], ""]
    head += [_counted(ELSEWHERE, len(others), seated), *other_rows()[:seated], "", _THE_WHOLE]
    rest = _under("the rest of what waits on the person:", [f"  {_titled(store, read.identity)}" for read in waits[shown:]])
    rest += _under("the rest of the running sessions:", [_session_row(store, other, moving) for other in others[seated:]])
    rest += _around(store, held, current)
    return "\n".join(head), "".join(f"\n{line}" for line in rest)


WAITS = "questions on your branch that wait on the person"
ELSEWHERE = "other running sessions"
_THE_WHOLE = "cut here? the whole: `questions.py --window --session <tag> --full`"


def _standing_lines(store: Store, held: sessions.Session, current: str | None) -> list[str]:
    """Who the session is, the question it is on, its unit or who took it, and the path above."""
    lines = [f"{held.name} · {held.tag}" if held.name else f"session: {held.tag}"]
    if current is None:
        return [*lines, "on: no question yet — the first `at` call places you", *_unit_lines(store, held)]
    at, *above = _ancestry(store.index, current)
    lines.append(f"on: {_titled(store, current)}")
    if at.suspect:
        lines.append("    this question is closed and suspect: re-read its answer, or move with `at` before you work")
    elif not at.open:
        lines.append("    this question is closed: move with `at` before you work")
    lines += _unit_lines(store, held)
    if above:
        lines.append("above it, nearest first: " + " › ".join(f"{_titled(store, read.identity, 38)}{_closed_mark(read)}" for read in above))
    return lines


def _unit_lines(store: Store, held: sessions.Session) -> list[str]:
    """The session's own unit with its owner — by its question and its parent, where the order of
    its work stands, unless it is the question the session is on — or who took it over."""
    unit = _unit_of(store, held)
    if unit is None:
        return _own_unit_lines(store, held)
    named = "this same question"
    if unit != held.current:
        parent = store.index[unit].parent
        named = _titled(store, unit) + (f", under {_titled(store, parent, 60)}" if parent else "")
    return [f"holds: {named} · {sessions.owner_of(store.index, unit)}"]


def _session_row(store: Store, other: sessions.Session, moving: bool, at: int | None = None, unit: int | None = None) -> str:
    """Another running session: its name and tag, the question it is on, the unit it holds, their
    titles cut to the widths given."""
    said = [_session_named(store, other.tag)]
    if moving:
        said.append(_titled(store, other.current, at) if other.current else "on no question yet")
    holds = _unit_of(store, other)
    if holds:
        said.append("holds that one" if moving and holds == other.current else f"holds {_titled(store, holds, unit)}")
    return "  " + " · ".join(said)


def _around(store: Store, held: sessions.Session, current: str | None) -> list[str]:
    """What stands around the session, below the head: what was last settled on its path, the
    children beside it, what is in doubt, the other roots, and where it stood before."""
    lately = [_titled(store, each) for each in held.recent]
    stood = ["", f"you stood lately on: {'; '.join(lately)}"] if lately else []
    if current is None:
        return _under("roots:", [f"  {_titled(store, read.identity)}{_closed_mark(read)}" for read in store.roots]) + stood
    path = _ancestry(store.index, current)
    root = path[-1]
    below = store.under(root.identity or "")
    beside = [(read, child) for read in path for child in store.children.get(read.identity or "", []) if child not in path]
    shown = [*path, *(child for _, child in beside)]
    return (
        _under(
            "what was last settled on the way here:",
            [f"  {read.identity} {_cut(read.parts['lean'].value, 170)}" for read in path if "lean" in read.parts],
        )
        + _under(
            "questions beside your path:",
            [f"  under {read.identity}: {_titled(store, child.identity)}{_kind_mark(child)}" for read, child in beside],
        )
        + _under("in doubt under this root:", [f"  {_titled(store, read.identity)}" for read in below if read.suspect and read not in shown])
        + _under("other roots:", [f"  {_titled(store, read.identity)}{_closed_mark(read)}" for read in store.roots if read is not root])
        + (stood or [""])
        + [f"open under {root.identity}: {sum(1 for read in below if read.open)}; `--tree q-N` draws any part"]
    )


def _titled(store: Store, identity: str | None, width: int | None = None) -> str:
    """A question by its id and its words, cut to `width` where one is given; one the store does not
    hold by its id alone."""
    read = store.index.get(identity or "")
    return f"{identity} {_cut(read.question, width)}" if read else str(identity)


def _cut(text: str, width: int | None) -> str:
    """The text, or its words that fit in `width` and an ellipsis."""
    if width is None or len(text) <= width:
        return text
    return text[:width].rsplit(" ", 1)[0].rstrip(",;:-— ") + "…"


def _closed_mark(read: Entry) -> str:
    return "" if read.open else " (closed, suspect)" if read.suspect else " (closed)"


def _kind_mark(read: Entry) -> str:
    """How a question was closed, so that one asked again is seen as a reopening, and a deferral can
    be told from drift."""
    return "" if read.open else f" ({read.kind}, suspect)" if read.suspect else f" ({read.kind})"


def _counted(heading: str, every: int, here: int) -> str:
    """A heading of the head with how many it stands for and, where not all are under it, how many
    are further down."""
    return f"{heading}, {every}:" if here == every else f"{heading}, {every} — {here} here, {every - here} further down:"


def _seated(rows: list[str], room: int) -> int:
    """How many of the rows, from the first, fit in the room, each with its line's end."""
    taken = 0
    for count, row in enumerate(rows):
        taken += len(row) + 1
        if taken > room:
            return count
    return len(rows)


def _under(heading: str, lines: list[str]) -> list[str]:
    """A section below the head, opened by its blank line; nothing where it has no line."""
    return ["", heading, *lines] if lines else []


def _branch_asking(store: Store, current: str, others: list[sessions.Session]) -> list[Entry]:
    """Every question of the session's branch — its position and all under it — that asks the
    person and is in no other running session's work, by its date then in the tree's order: the
    rows the reply's decisions show (q-2cbkvs what-must-a-decision-put-to-the-person-carry decision
    3; S9, a unit another session holds is not worked without the person's word)."""
    asking = [
        read
        for read in store.index.values()
        if read.open
        and "asks" in read.parts
        and _ASKS.match(read.parts["asks"].value)
        and _within(store.index, read.identity, current)
        and not _whose(store, read, others, current)
    ]
    asking.sort(key=lambda read: (_ASKS.match(read.parts["asks"].value).group(1), tree_order(read)))
    return asking


# --- the wake -----------------------------------------------------------------------------------


def wake(root: Path, now: datetime, tag: str | None = None) -> str:
    """Where the work stands when a session starts: who else is where, what waits to be re-read,
    and the window this session opens on.

    Called without a tag it registers a new session and draws the window of a session with no
    position yet. Called with the tag of a registered one it registers nothing, so `/recall` asked
    mid-session reads the same as at the start without giving one conversation two sessions.
    Either way the other sessions' rows are tended first, as at a hook's start: the silent ended,
    the long ended removed.
    """
    if tag is None:
        held = sessions.register(root, now)
        sessions.tend(root, now, held.tag)
        return _wake_read(root, held, f"session: {held.tag}, registered now", now)
    held = sessions.held(root, tag)
    sessions.tend(root, now, held.tag)
    return _wake_read(root, held, f"session: {held.tag}, already registered", now)


def _wake_read(root: Path, held: sessions.Session, header: str, now: datetime) -> str:
    """Where this session itself stands, what keeps coming back, who else is running and where, what
    waits to be re-read, and this session's window. An ended session is nobody's business at a wake.

    Its own name, question and unit come first: a host may show an agent the read's head alone, and a
    chat cleared or compacted knows none of them."""
    store = read_store(root)
    live = sorted((read for read in store.index.values() if not read.archived), key=tree_order)
    others = [other for other in store.sessions if other.running and other.tag != held.tag]
    deferred = [read for read in live if read.kind == "deferred" and "answer" in read.parts]
    return "\n".join(
        [header]
        + _name_lines(held)
        + [f"current: {_position(store, held.current)}"]
        + _own_unit_lines(store, held)
        + [""]
        + _section("most struck, open:", [f"  {_line(read)}" for read in _most_struck(live)])
        + _asking_section(store, live, others, held.current)
        + _section("sessions:", [f"  {sessions.state(other, lambda at: _position(store, at))}{_holding(store, other)}" for other in others])
        + _section(
            "deferred, to re-check whether each condition is met:",
            [f"  {_line(read)} — {read.parts['answer'].value}" for read in deferred],
        )
        + _section("straw dogs due, their text to re-read:", _straw_dogs_due(root, store))
        + _section("suspect, to re-read:", [f"  {_line(read)}" for read in live if read.suspect])
        + _section("path:", _ahead_lines(root, now))
        + [window(root, held.tag, full=True)]
    )


ASKING = "asking the person, each to put to them as a decision:"


def _asking_section(store: Store, live: list[Entry], others: list[sessions.Session], current: str | None) -> list[str]:
    """Every open question asking the person, by its date then its id, none held back — a wait
    behind a count would sink; one in another running session's work names that session, whose
    it is to put. No heading where none asks."""
    asking = [read for read in live if read.open and "asks" in read.parts and _ASKS.match(read.parts["asks"].value)]
    if not asking:
        return []
    asking.sort(key=lambda read: (_ASKS.match(read.parts["asks"].value).group(1), tree_order(read)))
    return _section(ASKING, [f"  {read.identity} {read.question} ({_ASKS.match(read.parts['asks'].value).group(1)}){_whose(store, read, others, current)}" for read in asking])


def _whose(store: Store, read: Entry, others: list[sessions.Session], current: str | None = None) -> str:
    """The running session whose work holds the question — it holds it or a question above it, the
    unit open, or stands on it or above it nearer than `current`, the position of the session
    asking — or nothing. A session standing at or above `current` does not take a mark under it
    from the one standing nearer, so a mark is never lost from both: two standing on one question
    both see it."""
    above = {each.identity for each in _ancestry(store.index, read.identity or "")}
    mine = {each.identity for each in _ancestry(store.index, current)} if current else set()
    for other in others:
        stands = other.current in above and other.current not in mine
        if stands or (other.holds in above and store.index[other.holds].open):
            return f" — in {_session_named(store, other.tag)}'s work"
    return ""


def _straw_dogs_due(root: Path, store: Store) -> list[str]:
    """One line per straw dog whose question is due, where it stands and the question it waited on."""
    return [
        f"  {name}:{line} → {_line(read)}"
        for name, line, identity in question_bindings(root)
        if (read := store.index.get(identity)) is not None and due(root, read)
    ]


def _most_struck(live: list[Entry]) -> list[Entry]:
    """The open questions that came back most, highest count first and then by id, a few at most,
    so a session sees them before anything else and the read stays bounded (decision 54, the rank shows where a session starts)."""
    struck = [read for read in live if read.open and read.strike and read.strike.count]
    return sorted(struck, key=lambda read: (-read.strike.count, tree_order(read)))[:WAKE_STRUCK_LINES]


# --- the path -----------------------------------------------------------------------------------

# TODO q-huss2x: the path is the pathfinder's, drawn here until its mechanism draws it.
ROADMAP = "docs/roadmap.md"
# A row of the roadmap's table: its first cell an integer, the place in the order.
_ROADMAP_ROW = re.compile(r"^\s*\|\s*\d+\s*\|")
_CELL_END = re.compile(r"(?<!\\)\|")
AHEAD_READY = 5
AHEAD_STRUCK = 3
AHEAD_LATELY = 5
NO_STATUS = "unread — no ticket here carries a status"
_TICKET_ID = re.compile(r"^(\d\d-\d{4}(?:\.\d{4})*)-")
_FIRST_ID = re.compile(_ID)


def path_ahead(root: Path, now: datetime) -> str:
    """The path read from the records as they are, for the agent to tell the person: the roadmap's
    rows as written, the work in hand, the questions touched lately with no ticket, the candidates
    at the next boundary each with its reasons and the running sessions beside it, and how the roots
    balance. A reading, written nowhere, so two sessions read one path; it ranks nothing, the agent
    ordering by the rows it prints, and compares no count with the project's limit on work in hand,
    which the agent reads from the entry file.
    """
    if not (root / STORE).is_dir():
        return "path: no question store here"
    return "\n".join(["path:", *_ahead_lines(root, now)])


def _ahead_lines(root: Path, now: datetime) -> list[str]:
    ahead = _Ahead.read(root)
    lately = ahead.touched_lately(now)
    return [
        *_roadmap_lines(root),
        *ahead.in_work(),
        *ahead.touched_lately_lines(lately),
        "  ready, in id order, none ranked above another:",
        *ahead.ready_lines(),
        "  most struck, no ticket, past those touched lately:",
        *_or_none(line for read in ahead.most_struck(lately)[:AHEAD_STRUCK] for line in ahead.question_lines(read)),
        *_left_out(len(ahead.most_struck(lately)), AHEAD_STRUCK),
        "  roots:",
        *ahead.roots(),
    ]


def _roadmap_lines(root: Path) -> list[str]:
    """The roadmap's rows as they are written, the order the person gave; nothing where there is no
    roadmap or no row in it."""
    path = root / ROADMAP
    if not path.is_file():
        return []
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except UnicodeDecodeError:
        return [f"  roadmap: unread — {ROADMAP} is not UTF-8"]
    rows = [line for line in lines if _ROADMAP_ROW.match(line)]
    cells = [[cell.strip().replace("\\|", "|") for cell in _CELL_END.split(row.strip())[1:-1]] for row in rows]
    return ["  roadmap, the person's order, as written:", *(f"    {' · '.join(row)}" for row in cells)] if cells else []


def _left_out(found: int, shown: int) -> list[str]:
    """A list cut short says how many it left out, so a part is never read as the whole."""
    return [f"    and {found - shown} more"] if found > shown else []


def _or_none(lines) -> list[str]:
    found = list(lines)
    return found or ["    (none)"]


@dataclass(frozen=True)
class _Ahead:
    """What the path reads: the live store, the live tickets, the product document's coverage, the
    straw dogs' bindings and the running sessions — each mechanism's records through that
    mechanism's reader."""

    live: dict[str, Entry]
    index: dict[str, Entry]
    tickets: list
    coverage: dict[str, str]
    bindings: list[str]
    running: list[sessions.Session]

    @staticmethod
    def read(root: Path) -> "_Ahead":
        # TODO q-2zouxq: the path reads questions only; readiness is the method's to add.
        import product  # noqa: PLC0415  (it imports this module)
        import tickets  # noqa: PLC0415  (it imports this module)

        index = read_store(root).index
        live = {identity: read for identity, read in index.items() if not read.archived}
        bindings = [identity for _, _, identity in question_bindings(root)]
        running = [held for held in sessions.rows(root)[0] if held.running]
        return _Ahead(live, index, tickets.check(root).records, product.coverage_words(root), bindings, running)

    # --- the work in hand ---

    def in_work(self) -> list[str]:
        """The tickets In progress with none under them In progress: a parent is in progress
        because a child is, and is counted once, through the child."""
        # TODO q-b3myg2: sessions in the ring count too once the store can tell them.
        if self._status_kept_elsewhere():
            return [f"  in work: {NO_STATUS}"]
        going = [ticket for ticket in self.tickets if _status_of(ticket) == "In progress"]
        ids = [_ticket_id(ticket) for ticket in going]
        leaves = [ticket for ticket in going if not any(other.startswith(f"{_ticket_id(ticket)}.") for other in ids)]
        heading = f"  in work: {len(leaves)} — tickets In progress, a parent counted through its child; sessions are not counted"
        return [heading, *(self._ticket_line(ticket) for ticket in leaves)]

    # --- what waits ---

    def touched_lately(self, now: datetime) -> list[Entry]:
        """The open questions no ticket owns, below a root, stamped within the week the session
        rows also keep — what the store can say of a new idea, which records no boundary."""
        # TODO q-b3myg2: since the last boundary, once the store records one.
        horizon = now - sessions.GONE_AFTER
        found = [read for read in self._unowned() if read.strike and read.strike.last >= horizon]
        return sorted(found, key=lambda read: read.strike.last, reverse=True)

    def touched_lately_lines(self, lately: list[Entry]) -> list[str]:
        shown = [
            f"    {read.question} — {read.identity} (struck {read.strike.count}, {read.strike.last:%Y-%m-%d})"
            for read in lately[:AHEAD_LATELY]
        ]
        return [f"  touched lately, no ticket: {len(lately)}", *shown, *_left_out(len(lately), AHEAD_LATELY)]

    # --- the candidates ---

    def ready(self) -> list:
        """The Ready tickets, in id order: none stands above another, the roadmap's rows ordering
        answers and pains and no ticket."""
        return [ticket for ticket in self.tickets if _status_of(ticket) == "Ready"]

    def ready_lines(self) -> list[str]:
        if self._status_kept_elsewhere():
            return [f"    {NO_STATUS}"]
        ready = self.ready()
        shown = _or_none(line for ticket in ready[:AHEAD_READY] for line in self.ticket_lines(ticket))
        return [*shown, *_left_out(len(ready), AHEAD_READY)]

    def _status_kept_elsewhere(self) -> bool:
        """Tickets there are, and none says its status: a board keeps it, and none is not a count."""
        return bool(self.tickets) and not any(_status_of(ticket) for ticket in self.tickets)

    def open_work(self) -> "collections.Counter[str]":
        """How many open questions below a root reach each answer, through their own trace link or
        an ancestor's."""
        work: collections.Counter[str] = collections.Counter()
        for read in self.live.values():
            if not read.open or read.parent is None:
                continue
            link = realizes(self.live, read.identity)
            for reference, _ in (link.answers if link else ()):
                work[reference] += 1
        return work

    def most_struck(self, lately: list[Entry]) -> list[Entry]:
        """The open questions no ticket owns that came back most, roots left out — a root is struck
        whenever its tree is — and those already shown as touched lately."""
        shown = {read.identity for read in lately}
        struck = [read for read in self._unowned() if read.strike and read.strike.count and read.identity not in shown]
        return sorted(struck, key=lambda read: (-read.strike.count, tree_order(read)))

    def ticket_lines(self, ticket) -> list[str]:
        question = _answers_of(ticket)
        waiting = [_title_of(other) for other in self.tickets if _stem(ticket) in (other.fields.get("Depends on") or "")]
        return [self._ticket_line(ticket), self._reasons(question, waiting), *self._beside(question)]

    def question_lines(self, read: Entry) -> list[str]:
        return [f"    {read.question} — {read.identity}", self._reasons(read.identity, []), *self._beside(read.identity)]

    def _beside(self, identity: str | None) -> list[str]:
        """The running sessions already at a candidate, so it is never read as a gap with work
        beside it: each whose position or held unit is the candidate, under it or over it, by its
        name where it bears one. A position on a root is over everything and says nothing."""
        found = []
        for held in self.running:
            # A closed unit holds nobody, as the window's line of another session says.
            unit = held.holds if held.holds in self.index and self.index[held.holds].open else None
            where = [self._relation(at, identity) for at in (held.current, unit) if at]
            where = [relation for relation in where if relation]
            if where:
                found.append(f"{held.name or held.tag} ({min(where, key=('on', 'under', 'over').index)})")
        return [f"      beside {', '.join(found)}"] if found else []

    def _relation(self, position: str, identity: str | None) -> str | None:
        read = self.index.get(position)
        if not identity or read is None or read.parent is None:
            return None
        if position == identity:
            return "on"
        if _within(self.index, position, identity, strictly=True):
            return "under"
        if _within(self.index, identity, position, strictly=True):
            return "over"
        return None

    def _reasons(self, identity: str | None, waiting: list[str]) -> str:
        """Why a candidate stands: the answer it serves and how much of it is built, how often it
        came back, how much provisional text waits on it, and what waits on it. A reason the
        records do not hold reads `unread`, never guessed."""
        read = self.live.get(identity or "")
        struck = read.strike.count if read and read.strike else 0
        dogs = sum(1 for bound in self.bindings if identity and _within(self.index, bound, identity))
        dependents = [other.identity for other in self.live.values() if other.open and identity
                      and any(_within(self.index, needed, identity) for needed in other.dependencies)]
        unlocks = ", ".join([*waiting, *(dependent or "" for dependent in dependents)]) or "—"
        return f"      serves {self._serves(identity)} · struck {struck} · {dogs} straw dogs · unlocks {unlocks}"

    def _serves(self, identity: str | None) -> str:
        link = realizes(self.live, identity) if identity in self.live else None
        if link and link.answers:
            work = self.open_work()
            return "; ".join(f"{reference} {name}, {self.coverage.get(reference, 'unread')}, {work[reference]} open"
                             for reference, name in link.answers)
        return "derived" if link and link.derived else "unread"

    # --- the roots ---

    def roots(self) -> list[str]:
        """Each root, its open questions and those with a ticket on them or above them; a root with
        open questions and none with a ticket is thin."""
        lines = []
        for root in sorted((read for read in self.live.values() if read.parent is None), key=tree_order):
            under = [read for read in self.live.values()
                     if read.open and _within(self.index, read.identity or "", root.identity or "", strictly=True)]
            ticketed = [read for read in under if self._owned(read.identity or "")]
            thin = ", thin" if under and not ticketed else ""
            lines.append(f"    {root.question} — {root.identity}: open {len(under)}, with a ticket {len(ticketed)}{thin}")
        return _or_none(lines)

    # --- reading ---

    def _unowned(self) -> list[Entry]:
        return [read for read in self.live.values()
                if read.open and read.parent is not None and not self._owned(read.identity or "")]

    def _owned(self, identity: str) -> bool:
        """Whether a live ticket owns the question or a question above it — part of that ticket's work."""
        return any("owner" in at.parts and "/done/" not in at.parts["owner"].value for at in _ancestry(self.live, identity))

    def _ticket_line(self, ticket) -> str:
        return f"    {_title_of(ticket)} — {_ticket_id(ticket)} → {_answers_of(ticket) or 'unread'}"


def _within(index: dict[str, Entry], identity: str, ancestor: str, strictly: bool = False) -> bool:
    """Whether a question is the ancestor itself or one under it by *part of*, finished ones
    included; `strictly` leaves the ancestor itself out. An id the index does not hold is under
    nothing."""
    climb = _ancestry(index, identity)
    return any(read.identity == ancestor for read in (climb[1:] if strictly else climb))


def _status_of(ticket) -> str:
    return (ticket.fields.get("Status") or "").split("(")[0].strip()


def _answers_of(ticket) -> str | None:
    found = _FIRST_ID.search(ticket.fields.get("Answers") or "")
    return found.group(0) if found else None


def _stem(ticket) -> str:
    return posixpath.splitext(posixpath.basename(ticket.record))[0]


def _ticket_id(ticket) -> str:
    named = _TICKET_ID.match(_stem(ticket))
    return named.group(1) if named else _stem(ticket)


def _title_of(ticket) -> str:
    return ticket.title


# --- the hooks ----------------------------------------------------------------------------------


@dataclass(frozen=True)
class Host:
    """What one host's hooks send and expect: everything host-specific about delivery is here.

    Read from each host's hook documentation (decision 44, each host's hook delivers the window); a row is documented, not
    observed, until a live session in that host shows it.
    """

    session_field: str
    # An environment variable naming the conversation more steadily than the payload's field,
    # read first where it is set.
    conversation_variable: str | None
    starts: str
    messages: str | None
    compactions: tuple[str, ...]
    answer: Callable[[str, str, str], str]
    quiet: str
    # A message event whose answer reaches no agent: the session is only marked seen.
    signs_of_life: str | None = None
    # A turn's end, whose payload carries the finished reply or the transcript holding it: the
    # marks of the reply's decisions, its table's and the one told out under a ⚖️ heading, are kept,
    # and nothing is answered.
    ends: str | None = None
    # How a message opens that another session sent, on a host that lets one write to another.
    peers: re.Pattern[str] | None = None


def _hook_specific(event: str, context: str, tag: str) -> str:
    return json.dumps({"hookSpecificOutput": {"hookEventName": event, "additionalContext": context}})


def _cursor_answer(event: str, context: str, tag: str) -> str:
    """Cursor drops a start hook's context (a confirmed host defect), and passes its `env` to
    every later hook of the session, so the session's tag goes there too, for whatever the agent's
    shell can read of it. Its prompt hook can only allow or block, and always allows: nothing here
    may hold back the person's message."""
    if event == "beforeSubmitPrompt":
        return json.dumps({"continue": True})
    answer: dict = {"additional_context": context}
    if tag and event == "sessionStart":
        answer["env"] = {"QUESTIONS_SESSION": tag}
    return json.dumps(answer)


# Handed with the window in a turn another session's message started, where S10
# what-one-session-writes-to-another is to be kept and, read at the wake alone, was not.
PEER_LINE = (
    "another session's message started this turn: tell the person only what it changes for them, "
    "in one line where that is nothing"
)

HOSTS = {
    # The desktop app gives Claude Code a new session id when it resumes a conversation (a
    # rollback 2026-10-09, a reopening 2026-10-10) and keeps its own id for the conversation in
    # every process it starts; the terminal keeps the session id on resume, and sets no such id.
    "claude-code": Host(
        "session_id", "CLAUDE_CODE_HOST_SESSION_ID", "SessionStart", "UserPromptSubmit", (), _hook_specific, "",
        ends="Stop",
        # Both openings stand in the host's transcripts, 2026-12-23 to 2026-12-30.
        peers=re.compile(r"\s*(?:Another Claude session sent a message:\s*)?<cross-session-message\s"),
    ),
    "codex": Host("session_id", None, "SessionStart", "UserPromptSubmit", ("PostCompact",), _hook_specific, ""),
    # Cursor's prompt hook can only allow or block, so its agent draws the window by the rule, and
    # the hook only marks the session seen: in practice the agent draws none (rule failure 28).
    "cursor": Host(
        "conversation_id",
        None,
        "sessionStart",
        None,
        ("preCompact",),
        _cursor_answer,
        "{}",
        "beforeSubmitPrompt",
    ),
}


def hook_input() -> str:
    """The host's payload as it wrote it. The pipe's bytes are decoded by their own mark, never in
    the console's code page: Cursor on Windows wrote input the code page could not read, and the
    hook registered nothing."""
    pipe = getattr(sys.stdin, "buffer", None)
    if pipe is None:
        return sys.stdin.read()
    raw = pipe.read()
    if raw.startswith((codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE)):
        return raw.decode("utf-16")
    return raw.decode("utf-8-sig", errors="replace")


def hook(root: Path, host_name: str, payload: str, now: datetime) -> str:
    """What a host's hook prints: at a start the wake's read, or the window alone where the start is
    a registered session's compaction; at a message the window, or the wake's read where no start
    registered the session; at a compaction's own event and at any other, nothing for the agent,
    the compaction's forgetting the last window. A message marks its session seen; where its answer
    reaches no agent, it registers a session no start did, and draws nothing.

    It never fails the host. A prompt hook that fails can hold back the person's message, so any
    problem is answered as one line of context that names it, and the exit status stays 0. At a
    start or a message the notice goes out in the host's own form, since a host that reads its
    hook's answer as JSON would drop plain text.
    """
    host = HOSTS.get(host_name)
    event: str | None = None
    tag = ""
    try:
        if host is None:
            raise Refused(f"no host `{host_name}`; the hosts are {', '.join(HOSTS)}")
        sent = _sent(payload)
        event = sent.get("hook_event_name")
        if not event:
            # A host row leaves an event it lacks as None, so a payload naming none would match it.
            return ""
        tag = _tag(host, sent)
        if event in host.compactions:
            sessions.forget_window(root, tag)
            return host.quiet
        if event in (host.starts, host.messages):
            _refuse_a_store_cut_short(root)
        if event == host.starts:
            return host.answer(event, _started(root, tag, sent.get("source"), now), tag)
        registered = tag in {held.tag for held in sessions.rows(root)[0]}
        if event == host.ends:
            if registered:
                _keep_marks(root, tag, _reply(sent), now)
            return ""
        if event == host.messages:
            if not registered:
                # The start was never seen — the hooks arrived mid-session — so this is the start.
                return host.answer(event, _started(root, tag, None, now), tag)
            lead = "\n".join(line for line in (_notice(), _peer_line(host, sent.get("prompt"))) if line)
            drawn = window(root, tag, before=lead)
            sessions.seen(root, tag, now)
            return host.answer(event, drawn, tag)
        if event == host.signs_of_life:
            if not registered:
                sessions.register(root, now, tag)
            sessions.seen(root, tag, now)
            return host.answer(event, "", tag)
        return ""
    except Exception as problem:  # noqa: BLE001 — the boundary to a host: nothing may escape it
        notice = f"questions hook: {problem}"
        if host is not None and event == host.starts:
            return host.answer(event, _noticed(notice), "")
        if host is not None and event in (host.messages, host.signs_of_life):
            return host.answer(event, _noticed(notice), "")
        return notice


# The reply's decisions open on a line leading with the scales, outside a fenced block — a table's
# header row, or a heading or a bold line, under which alone a decision is told out; a question is
# named by a link to its entry, never to its evidence, or, unlinked, by its id as written (q-2cbkvs
# what-must-a-decision-put-to-the-person-carry decisions 4 and 6).
_DECISIONS_HEADER = re.compile(r"^[ \t]*(?:[|>*+-][ \t]*)*(?:#{1,6}[ \t]+)?(?:\*\*|__)?\u2696")
_REPLY_LINK = re.compile(r"\]\(<?([^)\s>]+)>?(?:\s[^)]*)?\)")
_ENTRY_TARGET = re.compile(rf"(?:^|[/\\])({_ID})(?:-[^/\\#]*)?\.md(?:#.*)?$")
_EVIDENCE_TARGET = re.compile(r"(?:^|[/\\])evidence[/\\]")
_REPLY_WHOLE_LINK = re.compile(r"\[[^\]]*\]\([^)]*\)")
_REPLY_BARE_ID = re.compile(rf"(?<![\w/.-])({_ID})(?![\w.])")
_REPLY_FENCE = re.compile(r"^[ \t]*(```|~~~)")
_TABLE_RULE = re.compile(r"^[ \t]*\|[\s|:-]*$")
_FOOTNOTE = re.compile(r"^[ \t]*\[\^")


def _reply(sent: dict) -> str:
    """The finished reply: the payload's own field where the host sends it, else the transcript's
    assistant text after its last user entry — the person's message or a tool's result — read
    leniently: what cannot be read is no reply, and keeps every mark as it stands."""
    said = sent.get("last_assistant_message")
    if isinstance(said, str):
        return said
    path = sent.get("transcript_path")
    if not isinstance(path, str) or not path:
        return ""
    try:
        lines = Path(path).read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return ""
    texts: list[str] = []
    for line in lines:
        try:
            item = json.loads(line)
        except ValueError:
            continue
        if not isinstance(item, dict):
            continue
        message = item.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        if item.get("type") == "user":
            texts = []
        elif item.get("type") == "assistant" and isinstance(content, list):
            texts += [block["text"] for block in content if isinstance(block, dict) and block.get("type") == "text" and isinstance(block.get("text"), str)]
    return "\n\n".join(texts)


def _named_under_the_table(reply: str) -> list[str]:
    """The waits the reply's decisions name, in order, from their first line opening with ⚖️ to
    the reply's end, outside fenced blocks: the first question named in each row of a table, and
    the first named in the decision told out under a ⚖️ heading, from the heading's own line on,
    the rows between left out — a link to its entry first, else its id as written; a footnote
    names none, nor does the text under a table no heading stands over."""
    fenced = False
    started = False
    telling = False
    named: list[str] = []

    def first(text: str) -> str | None:
        for target in _REPLY_LINK.findall(text):
            entry = _ENTRY_TARGET.search(target)
            if entry and not _EVIDENCE_TARGET.search(target):
                return entry.group(1)
        bare = _REPLY_BARE_ID.search(_REPLY_WHOLE_LINK.sub("", text))
        return bare.group(1) if bare else None

    def name(identity: str) -> None:
        if identity not in named:
            named.append(identity)

    for line in reply.splitlines():
        if _REPLY_FENCE.match(line):
            fenced = not fenced
            continue
        if fenced:
            continue
        heading = bool(_DECISIONS_HEADER.match(line))
        started = started or heading
        if not started:
            continue
        if line.lstrip(" \t>").startswith("|"):
            if not heading and not _TABLE_RULE.match(line) and (found := first(line)):
                name(found)
            continue
        telling = telling or heading
        if telling and not _FOOTNOTE.match(line) and (found := first(line)):
            name(found)
            telling = False
    return named


def _keep_marks(root: Path, tag: str, reply: str, now: datetime) -> None:
    """At a turn's end, the reply's decisions kept on the store (q-2cbkvs
    what-must-a-decision-put-to-the-person-carry decisions 3, 4, 7 and 8): each open question named
    under them asks the person. No reply takes a mark off: the `unask` that records the person's
    answer does, or the `unask` a session makes as it sends a wait at a cut
    to the session the part was cut for, where nothing else waits on it (S12 a part cut for a
    session takes what the others carry for it) — a mark lost costs a wait, a stale one a line. A
    mark in another running session's work is that session's to put (S9 a unit another session
    holds is not worked without the person's word), and is not written. A write another writer
    refused is tried again on what it wrote."""
    waits = _named_under_the_table(reply)
    for attempt in range(1, MARK_ATTEMPTS + 1):
        store = read_store(root)
        index = store.index
        others = [other for other in store.sessions if other.running and other.tag != tag]
        clauses = [
            Clause("asks", identity)
            for identity in waits
            if identity in index and index[identity].open and "asks" not in index[identity].parts
            and not _whose(store, index[identity], others, next((own.current for own in store.sessions if own.tag == tag), None))
        ]
        if not clauses:
            return
        try:
            declare(root, tag, clauses, now.date(), now=now)
            return
        except Refused:
            if attempt == MARK_ATTEMPTS:
                raise


def session_of(host_name: str, payload: str) -> tuple[Host, str | None, str]:
    """Which session a host's hook speaks for, for another mechanism's hook line: the host's row,
    the event and the session's tag, read as `hook` reads them. Refused where `hook` would answer
    with a notice — a host that is none of `HOSTS`, a payload that is not JSON, one naming no
    session."""
    host = HOSTS.get(host_name)
    if host is None:
        raise Refused(f"no host `{host_name}`; the hosts are {', '.join(HOSTS)}")
    sent = _sent(payload)
    return host, sent.get("hook_event_name"), _tag(host, sent)


def _tag(host: Host, sent: dict) -> str:
    """The session's tag: the host's conversation variable where it is set, its payload's field
    otherwise."""
    named = os.environ.get(host.conversation_variable, "") if host.conversation_variable else ""
    return sessions.tag_of(named or str(sent.get(host.session_field) or ""))


def _paths_limited() -> bool:
    """Whether this machine stops a path at `PATH_LIMIT`: Windows, unless its long paths are on."""
    if os.name != "nt":
        return False
    import winreg

    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SYSTEM\CurrentControlSet\Control\FileSystem") as key:
            return winreg.QueryValueEx(key, "LongPathsEnabled")[0] != 1
    except OSError:
        return True


def _refuse_a_store_cut_short(root: Path) -> None:
    """On a machine that stops paths at `PATH_LIMIT`, a committed entry past it was never checked
    out, or cannot be read if it was, and a window drawn from the rest would be wrong without a
    word: the hook says why instead. Elsewhere a missing entry was moved or deleted."""
    if not _paths_limited():
        return
    short = [name for name in committed(root, STORE) if len(str(root / name)) > PATH_LIMIT]
    if not short:
        return
    one = len(short) == 1
    raise Refused(
        f"{len(short)} {'entry' if one else 'entries'} of {STORE}/ {'is' if one else 'are'} not in this checkout, "
        f"{'its path' if one else 'their paths'} past Windows' {PATH_LIMIT}-character limit with long paths "
        f"off, the longest {max(len(str(root / name)) for name in short)}; no window is drawn from part of the "
        f"store. Clone into a shorter folder, or turn long paths on in Windows (`LongPathsEnabled`) and in Git "
        f"(`git config --global core.longpaths true`) and clone again."
    )


def _noticed(context: str) -> str:
    """The store's own text — a wake's read, a refusal — led by what the hooks' wrapper hands it as
    `GW_NOTICE`, the other mechanisms' hook lines first: the installer's, when the tree's installed blocks
    are out of step with its rules files and settings, the harness mechanism's, when the entry
    file changed under the session, and, last, the wrapper's own, the local time with its offset,
    at every event. First, since a wake passes a host's cap on a hook's output — Claude Code's 10,000
    characters — and only its head stays in the agent's context; `window` places it for itself."""
    notice = _notice()
    return f"{notice}\n\n{context}" if notice else context


def _notice() -> str:
    return os.environ.get("GW_NOTICE", "").strip()


def _peer_line(host: Host, prompt: object) -> str:
    """The line on whom the reply is for, where another session's message opens the turn; one the
    person quotes in a message of their own opens nothing."""
    if host.peers is None or not isinstance(prompt, str) or not host.peers.match(prompt):
        return ""
    return PEER_LINE


def _sent(payload: str) -> dict:
    """The host's payload as JSON; what is not is named by its length and its first characters,
    so a host's hook log shows what arrived."""
    try:
        return json.loads(payload)
    except json.JSONDecodeError:
        raise Refused(
            f"the hook's input is not JSON: {len(payload)} characters, beginning {payload[:40]!r}"
        ) from None


def _started(root: Path, tag: str, source: str | None, now: datetime) -> str:
    """A session starting, resuming or compacted: registered once under the host's id, running
    again if it had ended, and given a drawn window, since its context has none. A start that is
    not a compaction tends the other sessions' rows first."""
    sessions.forget_window(root, tag)
    held, registered_now = sessions.arrive(root, tag, now)
    if registered_now:
        sessions.tend(root, now, tag)
        return _noticed(_wake_read(root, held, f"session: {tag}, registered now", now))
    if source == "compact":
        return window(root, tag, full=True, before=_noticed(_compacted(root, held.current)).strip())
    sessions.tend(root, now, tag)
    return _noticed(_wake_read(root, held, f"session: {tag}, already registered", now))


# --- the tree -----------------------------------------------------------------------------------


def tree(root: Path, identity: str | None = None) -> str:
    """The live tree, whole or under one question: the index derived from the parent lines, for a
    person, rendered at every call and never committed (decision 34, the store, physically). A role
    is said on the question drawn from and where a mark stands; a line between has the role of the
    one above it."""
    if not (root / STORE).is_dir():
        return f"no store at {STORE}/"
    store = read_store(root)
    if identity is None:
        tops = store.roots
    else:
        top = store.index.get(identity)
        if top is None or top.archived:
            raise Refused(f"no live entry holds {identity}")
        tops = [top]
    lines: list[str] = []

    def draw(read: Entry, depth: int) -> None:
        said = read.role_mark or (role_of(store.index, read.identity or "") if depth == 0 else None)
        lines.append(f"{'  ' * depth}{_line(read)}" + (f"  (role: {said})" if said else ""))
        for child in store.children.get(read.identity or "", []):
            draw(child, depth + 1)

    for top in tops:
        draw(top, 0)
    return "\n".join(lines)


def _fingerprint(drawn: str) -> str:
    """What a window shows, taken of one drawn with no room in its head and the other sessions'
    positions left out: every row whole and below, so neither what the host is handed before a
    window, which moves how many rows its head seats, nor another session's move draws the next one.
    A hold or a takeover does, since a session reads the holds off its window before it acts on a
    unit (the path's order, the person, 2026-12-04, «окно первым»)."""
    return hashlib.sha256(drawn.encode()).hexdigest()


def _position(store: Store, current: str | None) -> str:
    """Another session's position with its question's words, so a reply can name it as written."""
    if current is None:
        return "no position yet"
    entry = store.index.get(current)
    return f"{current} {entry.question}" if entry else current


def _holding(store: Store, held: sessions.Session) -> str:
    """The unit a session holds, as another's line names it: the question and its owner, while
    the question is open; a closed question holds nobody."""
    unit = _held_unit(store, held)
    return f", holding {unit}" if unit else ""


def _name_lines(held: sessions.Session) -> list[str]:
    """The name of a session that holds a role, which its context loses when it is cleared."""
    return [f"name: {held.name}"] if held.name else []


def _own_unit_lines(store: Store, held: sessions.Session) -> list[str]:
    """The unit this session holds, or the mark of one another session took over from it."""
    unit = _held_unit(store, held)
    if unit:
        return [f"holding: {unit}"]
    if not held.taken:
        return []
    return [f"taken: {_position(store, held.taken)} by {_session_named(store, held.taken_by)}"]


def _held_unit(store: Store, held: sessions.Session) -> str | None:
    unit = _unit_of(store, held)
    return f"{_position(store, unit)} ({sessions.owner_of(store.index, unit)})" if unit else None


def _unit_of(store: Store, held: sessions.Session) -> str | None:
    """The unit a session holds, while its question is open; a closed one holds nobody."""
    entry = store.index.get(held.holds or "")
    return held.holds if entry is not None and entry.open else None


def _session_named(store: Store, tag: str | None) -> str:
    """A session by its name beside its tag, where it bears one: never a tag alone where a name
    stands (the user, 2026-12-04)."""
    other = next((each for each in store.sessions if each.tag == tag), None)
    return f"{other.name} {tag}" if other is not None and other.name else str(tag)


def _line(read: Entry) -> str:
    return f"{_short_line(read)}{_lean(read)}"


def _short_line(read: Entry) -> str:
    return f"{read.identity} [{read.parts['state'].value}] {read.question}{_count(read)}"


def _count(read: Entry) -> str:
    """How often the question came back, when it has, for a line of the tree and of the wake."""
    strike = read.strike
    return f" (struck {strike.count})" if strike and strike.count else ""


def _lean(read: Entry) -> str:
    lean = read.parts.get("lean")
    return f"  ~ {lean.value}" if lean else ""


def _section(heading: str, lines: list[str]) -> list[str]:
    """A heading, its lines, and the blank line that ends it. A heading with nothing under it says
    so, so an empty section is not read as a missing one."""
    return [heading] + (lines or ["  (none)"]) + [""]


def tree_order(read: Entry) -> tuple:
    """Tree order: a child after its parent and before the parent's next sibling, siblings by
    when they were opened (docs/architecture.md: "Question store")."""
    return read.walk or (_sibling_key(read),)


def _sibling_key(read: Entry) -> tuple:
    """Where a question stands among its siblings: those that never said when they opened first,
    by their old positions, then by `opened`, then by id — one key for every mix of the two."""
    # TODO q-ubd6uz: the old positions leave once no entry lacks `opened`.
    opened = read.parts.get("opened")
    identity = read.identity or "q-0"
    dotted = all(part.isdigit() for part in identity[2:].split("."))
    return (opened is not None, opened.value if opened else "", _positions(identity) if dotted else (), identity)


def _positions(identity: str) -> tuple[int, ...]:
    return tuple(int(position) for position in identity[2:].split("."))


# --- the writer ---------------------------------------------------------------------------------


@dataclass(frozen=True)
class Clause:
    """One event, as the writer applies it.

    A call makes one from its arguments; a judge's typed value will be turned into the same list
    without parsing (decision 39, the position is written by a script from the declared line), so the writer has one front door for both. An `opens`
    carries no id: the writer draws one.
    """

    verb: str
    question: str | None = None
    other: str | None = None
    lower: str | None = None
    text: str | None = None
    # The role an `opens` gives the question it opens, `none` included; `None` where it says none.
    role: str | None = None


# A record named by its id, `01-0090.0030` of a ticket's file name, is labelled by that id and its
# slug, never the id alone (P9 a ticket is named by a link carrying its slug, or by a slug and its state).
_RECORD_ID = re.compile(r"^(\d{2}-\d{4}(?:\.\d{4})*)-(.+)$")
EVENTS = (
    "at", "open", "move", "reword", "depend", "undepend", "close", "suspect", "clear", "lean", "assign", "realize",
    "rung", "role", "ask", "unask",
)


def _called(root: Path, argv: list[str], today: date, now: datetime) -> int:
    """One event of a turn, as its call says it (decision 56, the agent calls a subcommand per event): written whole and reported,
    or refused with its usage and nothing written."""
    try:
        said = _calls().parse_args(argv)
    except SystemExit as stopped:
        return stopped.code if isinstance(stopped.code, int) else 2
    left = sessions.held(root, said.session).current
    written = declare(root, said.session, [_clause(said)], today, now=now)
    if said.event == "ask" and not written.entries:
        print(f"{said.question} already asks the person; nothing written")
    if said.event == "unask" and not written.entries:
        print(f"{said.question} asks nobody; nothing written")
    if said.event == "role" and not written.entries:
        print(f"{said.question} already has the role {said.text}; nothing written")
    for record in written.entries:
        print(f"wrote {record}")
    index = read_store(root).index if written.opened or written.reworded else {}
    for identity in written.opened:
        print(f"opened {_named(index, identity)}")
    for identity in written.reworded:
        print(f"reworded {identity} {index[identity].question}")
    for line in _said_of_roles(root, said, written):
        print(line)
    if written.session is not None:
        print(_landed(root, written.session.current, left))
    return 0


def _said_of_roles(root: Path, said: argparse.Namespace, written: Written) -> list[str]:
    """What a call tells of roles: each one it changed, each mark it took off a question it did not
    name, and for a question it opened or gave a role, whom to tell and what to ask."""
    if not (written.roles or written.unmarked or said.event in ("open", "role")):
        return []
    index = read_store(root).index
    lines = [
        f"role changed: {_named(index, identity)} — {before or NO_ROLE} → {after or NO_ROLE}"
        for identity, (before, after) in written.roles.items()
    ]
    lines += [
        f"mark taken off: {_named(index, identity)}, whose parent now has its role, {role_of(index, identity) or NO_ROLE}"
        for identity in written.unmarked
    ]
    table = sessions.roles(root)
    if table is None or not written.entries:
        return lines
    if said.event == "role":
        lines += _on_a_role_given(root, index, said.question, said.text, said.session, table)
    for identity in written.opened:
        if said.role is None:
            lines.append(_the_role_asked(index, identity, table))
        else:
            lines += _on_a_role_given(root, index, identity, said.role, said.session, table)
    return lines


def _on_a_role_given(
    root: Path, index: dict[str, Entry], identity: str, role: str, tag: str, table: sessions.RolesTable
) -> list[str]:
    """The session that holds the role, to be told of a question marked with it unless it is the
    caller's own; and, where the parent answers to another role, whether the question is a part of
    it at all."""
    if role == NO_ROLE:
        return []
    lines = []
    holder = table.held.get(role)
    if holder is None:
        lines.append(f"{role} is held by no session")
    elif holder != sessions.held(root, tag).name:
        running = next((row for row in sessions.rows(root)[0] if row.running and row.name == holder), None)
        lines.append(
            f"tell session {sessions.session_named(running)}: {role} is the role it holds" if running
            else f"{role} is held by session {holder}, and no running session bears that name"
        )
    parent = index[identity].parent
    above = role_of(index, parent or "")
    if above is not None and above != role:
        lines.append(
            f"{identity} is under {_named(index, parent or '')}, which answers to {above}: is it a part of it, or something "
            "it waits on? One waited on stands beside it — the questions skill, *Where to open it*"
        )
    return lines


def _the_role_asked(index: dict[str, Entry], identity: str, table: sessions.RolesTable) -> str:
    """For a question opened with no role said, in a tree whose roles the table names."""
    if table.faults:
        return f"{identity} was given no role: {_what_is_wrong(table)}"
    role = role_of(index, identity)
    if role is None:
        return f"{identity} has no role; `role {identity} <role>` gives one, of {', '.join(table.held)}"
    return f"{identity} has its parent's role, {role}; where another role answers for it, `role {identity} <role>`"


def _what_is_wrong(table: sessions.RolesTable) -> str:
    return f"the table of roles in {sessions.LOCAL_RULES} is wrong — " + "; ".join(
        f"line {line}: {fault}" if line else fault for line, fault in table.faults
    )


def _compacted(root: Path, current: str | None) -> str:
    """The line that opens the window after a compaction, on an open question the session stands
    on: the reminder to rewrite its `Where it stands` where the work on it moved, which the summary
    still holds (q-rslc3e how-is-a-questions-body-kept-serving-whoever-takes-it-up-as-its-argument-grows decision 7, the user, 2026-12-04, a compaction in place of a clearing)."""
    standing = read_store(root).index.get(current or "")
    if standing is None or not standing.open:
        return ""
    return (
        f"after a compaction, on {current} {standing.question}: if the work on it moved, "
        f"rewrite its `{WHERE_IT_STANDS[3:]}` now\n\n"
    )


def _landed(root: Path, current: str | None, left: str | None) -> str:
    """Where an `at` placed the session: the question, and the one it left when it moved (the user,
    2026-10-03, amending decision 25, the attach moment's outputs); leaving an open question, the reminder to rewrite its
    `Where it stands` where the work on it moved (q-rslc3e how-is-a-questions-body-kept-serving-whoever-takes-it-up-as-its-argument-grows decision 7, the user, 2026-12-04)."""
    index = read_store(root).index

    def titled(identity: str) -> str:
        read = index.get(identity)
        return f"{identity} {read.question}" if read else identity

    if not left or left == current:
        return f"at {titled(current or '')}"
    landed = f"at {titled(current or '')} (from {titled(left)})"
    gone = index.get(left)
    if gone is not None and gone.open:
        landed += f"\nleaving {titled(left)}: if the work on it moved, rewrite its `{WHERE_IT_STANDS[3:]}` before going on"
    return landed


def _clause(said: argparse.Namespace) -> Clause:
    """The writer's clause for one call."""
    if said.event == "open":
        upper, lower = said.between or (said.under, None)
        return Clause("opens", other=upper, lower=lower, text=said.text, role=said.role)
    if said.event == "move":
        return Clause("moves", said.question, other=said.under)
    if said.event in ("depend", "undepend"):
        return Clause(f"{said.event}s", said.question, other=said.on)
    if said.event == "close":
        return Clause("closes", said.question, other=said.kind, text=said.pointer)
    if said.event in ("lean", "assign", "reword", "realize", "rung", "role"):
        return Clause(f"{said.event}s", said.question, text=said.text)
    return Clause({"at": "at", "suspect": "suspects", "clear": "clears", "ask": "asks", "unask": "unasks"}[said.event], said.question)


def _calls() -> argparse.ArgumentParser:
    """The events of a turn, one subcommand each, every one naming the session that makes it."""
    calls = argparse.ArgumentParser(prog="questions.py")
    events = calls.add_subparsers(dest="event", required=True)

    def event(name: str, does: str) -> argparse.ArgumentParser:
        call = events.add_parser(name, help=does, description=does)
        call.add_argument("--session", required=True, help="the session making the call")
        return call

    def of_question(name: str, does: str) -> argparse.ArgumentParser:
        call = event(name, does)
        call.add_argument("question", type=_question_id)
        return call

    of_question("at", "place the session at an open question")
    opening = event("open", "open a question; prints the id it was given")
    opening.add_argument("text", help="the question, phrased short")
    where = opening.add_mutually_exclusive_group()
    where.add_argument("--under", type=_question_id, help="its parent")
    where.add_argument("--between", nargs=2, type=_question_id, metavar=("UPPER", "LOWER"),
                       help="its parent, and a child of that parent moved under it")
    opening.add_argument("--role", help=f"the role that answers for it, one the tree's table of roles names, or `{NO_ROLE}`; its parent's when not said")
    moving = of_question("move", "give a question a new parent, or none")
    to = moving.add_mutually_exclusive_group(required=True)
    to.add_argument("--under", type=_question_id)
    to.add_argument("--to-root", action="store_true")
    of_question("reword", "give an open question new words; its id stays").add_argument("text")
    for name, does in (("depend", "a question waits on another"), ("undepend", "it waits no more")):
        of_question(name, does).add_argument("--on", required=True, type=_question_id)
    closing = of_question("close", "close a question by a kind, with its pointer")
    closing.add_argument("kind", choices=KINDS)
    closing.add_argument("pointer", nargs="?", help="what the questions skill's Closing names for the kind")
    of_question("suspect", "mark a question's answer to be re-read")
    of_question("clear", "lift the mark")
    of_question("ask", "mark an open question as asking the person, shown by every wake until it is answered or its wait is sent at a cut where nothing else waits on it")
    of_question("unask", "take the mark off a question the person has answered, or whose wait was sent at a cut to the session the part was cut for, where nothing else waits on it")
    of_question("lean", "write a question's lean").add_argument("text")
    of_question("assign", "name the record of the work that answers a question").add_argument("text", metavar="path")
    of_question("realize", 'write the answers a question realizes, `A7 "<name>", ...`, or `derived`').add_argument(
        "text", metavar="link"
    )
    of_question("rung", "write a question's highest rung on each ladder it touches, `<ladder>: <rung>, ...`").add_argument(
        "text", metavar="rungs"
    )
    of_question(
        "role", f"give a question the role that answers for it, one the tree's table of roles names, or `{NO_ROLE}`; its parent's role takes its mark off"
    ).add_argument("text", metavar="role")
    return calls


def _question_id(given: str) -> str:
    if not _IDENTITY.match(given):
        raise argparse.ArgumentTypeError(f"`{given}` is not a question id, `q-` and six base32 characters")
    return given


@dataclass
class Written:
    """What one declaration wrote: the entries, in the order written, so a session commits by path
    what it is told it wrote; the session's row it moved; the ids it opened; the ids whose
    questions it reworded; for each question the store held before whose role changed, the role
    before and after; and each question it did not name whose mark it took off, its role unchanged."""

    entries: list[str]
    session: sessions.Session | None
    opened: list[str]
    reworded: list[str] = field(default_factory=list)
    roles: dict[str, tuple[str | None, str | None]] = field(default_factory=dict)
    unmarked: list[str] = field(default_factory=list)


class Taken(Refused):
    """An id this declaration drew for an `opens` was written by another session meanwhile."""


def declare(
    root: Path,
    tag: str,
    clauses: list[Clause],
    today: date,
    between: Callable[[], None] | None = None,
    now: datetime | None = None,
) -> Written:
    """Apply clauses in order to the store, validate the result whole, then write the entries they
    changed and the session's line last. `now`, the clock's UTC time unless a caller injects one,
    stamps what opens and strikes what is reached again (decision 53, a strike is a delayed reach).

    Nothing is written unless everything validates. Just before writing, every entry file the
    clauses change is read again, and one that moved since it was read refuses them: detected
    interference is a failure, never authority to overwrite. The one exception is an id drawn for
    an `opens` that another session took meanwhile: the store is read again and another id
    drawn, up to `OPEN_ATTEMPTS` times, since the other session's entry is untouched either way.
    The rows are outside the recheck, since each session replaces only its own.
    `between` runs after validation and before that last read — the moment another writer may act.
    """
    now = now or datetime.now(timezone.utc)
    attempt = 1
    while True:
        try:
            return _declared(root, tag, clauses, today, now, between if attempt == 1 else None)
        except Taken:
            if attempt == OPEN_ATTEMPTS:
                raise
            attempt += 1


def _declared(
    root: Path,
    tag: str,
    clauses: list[Clause],
    today: date,
    now: datetime,
    between: Callable[[], None] | None,
) -> Written:
    seen: dict[str, bytes] = {}
    entries, _, _ = _entries(root, seen)
    held = sessions.held(root, tag)
    before = {read.identity: read for read in entries if read.identity}
    draft = _Draft(root, before, now)
    for clause in clauses:
        draft.apply(clause)
    position = next((clause.question for clause in clauses if clause.verb == "at"), None)
    if position is not None:
        draft.place(position)
    unmarked = draft.take_off_repeats(before, {clause.question for clause in clauses})
    roles = {identity: (role_of(before, identity), role_of(draft.index, identity)) for identity in sorted(before)}
    if between is not None:
        between()
    draft.recheck(seen)
    written = draft.write()
    moved = sessions.moved(held, position, now)
    if moved is not None:
        try:
            sessions.write_row(root, moved)
        except OSError as error:
            raise WriteInterrupted(written, sessions.ROWS, error) from error
    opened = [identity for identity in draft.changed if identity in draft.new]
    changed = {identity: (was, now_has) for identity, (was, now_has) in roles.items() if was != now_has}
    return Written(written, moved, opened, list(draft.reworded), changed, unmarked)


def seed(root: Path, now: datetime) -> list[str]:
    """A store that holds no entry, live or archived, opens with the roots its shelf words or names
    the declaration of, in the shelf's order and with nothing under them — the questions
    mechanism's *Three roots from the start*. A store holding any entry is the project's: nothing
    is written and nothing returned.

    An install is not a turn, so no session is read or registered, which is why `declare` is not
    the way in; the draft still refuses an id another writer took meanwhile."""
    if _entry_files(root):
        return []
    shelf = root / STORE_ARRIVAL
    if not shelf.is_file():
        raise Refused(f"seed: no shelf at {STORE_ARRIVAL}")

    def read(name: str) -> str | None:
        found = root / name
        return found.read_text(encoding="utf-8") if found.is_file() else None

    draft = _Draft(root, {}, now)
    for question in arrival_roots(shelf.read_text(encoding="utf-8"), read):
        draft.apply(Clause("opens", text=question))
    draft.recheck({})
    return draft.write()


def arrival_roots(shelf: str, read: Callable[[str], str | None] | None = None) -> list[str]:
    """The root questions a shelf's `roots` block says, one to a line, in its order: a line's words,
    or for a line `from <shelf>` the root that shelf declares. Found by the info string and not by
    position, so prose may be written around the block; read from text rather than a path, so the
    installer can ask it of a ref before anything of the ref is written.

    `read` answers a repo-relative path with its text, or None where there is no such file: the
    caller says how it reaches a file, so no path is resolved against the current directory. A
    declaration that cannot be read is a damaged tree and is refused, never skipped, since a store
    seeded short cannot be reseeded."""
    said = _ROOTS_BLOCK.search(shelf.replace("\r\n", "\n"))
    if said is None:
        raise Refused(f"seed: {STORE_ARRIVAL} holds no `roots` block")
    lines = [line.strip() for line in said.group("said").splitlines() if line.strip()]
    if not lines:
        raise Refused(f"seed: {STORE_ARRIVAL}'s `roots` block names no root")
    roots: list[str] = []
    named: set[str] = set()
    for line in lines:
        declared = _DECLARED_BY.match(line)
        root = line if declared is None else _declared_by(line, declared.group("shelf"), named, read)
        if root in roots:
            raise Refused(f"seed: {STORE_ARRIVAL}'s `roots` block says {root!r} twice")
        roots.append(root)
    return roots


def declared_root(shelf: str) -> str:
    """The root a mechanism's arrival shelf declares: the one line of its `root` block, read with
    either line end. The block is the store's grammar; a shelf that does not follow it is refused."""
    said = _ROOT_BLOCK.search(shelf.replace("\r\n", "\n"))
    if said is None:
        raise Refused("holds no `root` block")
    lines = [line.strip() for line in said.group("said").splitlines() if line.strip()]
    if len(lines) != 1:
        raise Refused(f"has a `root` block of {len(lines)} lines, not exactly one")
    return lines[0]


def _declared_by(line: str, shelf: str, named: set[str], read: Callable[[str], str | None] | None) -> str:
    """The root the shelf a `from` line names declares, or the refusal naming the line."""
    where = f"seed: {STORE_ARRIVAL}'s line `{line}`"
    if (
        not shelf.startswith(".agents/")
        or posixpath.normpath(shelf) != shelf
        or any(character in shelf for character in "\\ \t")
    ):
        raise Refused(f"{where} is not a normalised path under `.agents/`")
    if shelf in named:
        raise Refused(f"{where} names a shelf another line names")
    named.add(shelf)
    if read is None:
        raise Refused(f"{where} cannot be read: no reader was given for a declaring shelf")
    text = read(shelf)
    if text is None:
        raise Refused(f"{where}: no shelf at {shelf}")
    try:
        return declared_root(text)
    except Refused as refusal:
        raise Refused(f"{where}: {shelf} {refusal}") from None


def _records_naming_ids(root: Path) -> list[str]:
    """The records the migration rewrites an old id in: the documents under `docs/`, each session's
    row wherever it stands, and the documents and scripts where straw dogs stand outside `docs/`."""
    names = [
        name
        for name in corpus(root)
        if (name.startswith("docs/") and name.endswith(".md")) or (in_straw_dog_scope(name) and not name.startswith("docs/"))
    ]
    return names + sessions.records(root)


def _outside_fences(text: str, change: Callable[[str], str]) -> str:
    """The text with `change` applied to every line outside a fenced block, its line ends kept."""
    lines = text.splitlines(keepends=True)
    inside = False
    for at, line in enumerate(lines):
        if _FENCE.match(line):
            inside = not inside
        elif not inside:
            lines[at] = change(line)
    return "".join(lines)


def _replace(path: Path, text: str) -> None:
    """The file's new text in one rename, so a reader never meets half a file."""
    staging = path.with_name(f".{path.name}.renaming.tmp")
    try:
        staging.write_bytes(text.encode("utf-8"))
        staging.replace(path)
    finally:
        staging.unlink(missing_ok=True)


class _Draft:
    """The store as the clauses leave it, held in memory until all of them validate."""

    def __init__(self, root: Path, index: dict[str, Entry], now: datetime) -> None:
        self.root = root
        self.index = dict(index)
        self.now = now
        self.changed: list[str] = []
        self.new: set[str] = set()
        # The ids whose questions were reworded: the id and the file's name stay, the title alone moves.
        self.reworded: list[str] = []

    def apply(self, clause: Clause) -> None:
        getattr(self, f"_{clause.verb}")(clause)

    def place(self, identity: str) -> None:
        """The position is an open question, and reaching it may strike it."""
        read = self._existing(identity)
        if not read.open:
            state = read.parts["state"].value
            raise Refused(f"`at {identity}`: {_named(self.index, identity)} is {state}; a position is an open question")
        self._reach(read)

    def _reach(self, read: Entry) -> None:
        """A reach twelve hours or more after the last stamp strikes the question; an entry written
        before the count is stamped and not struck, so the old ones do not all strike at once; any
        other reach writes nothing, so a turn that stays does not redraw every window. A stamp the
        check would refuse is left for the check to report."""
        strike = read.strike
        if strike is None and "struck" not in read.parts:
            self._put(_with(read, struck=Strike(0, self.now).text))
        elif strike is not None and self.now - strike.last >= STRIKE_AFTER:
            self._put(_with(read, struck=Strike(strike.count + 1, self.now).text))

    def _at(self, clause: Clause) -> None:
        """Checked once every clause has applied, by `place`."""

    def _opens(self, clause: Clause) -> None:
        """A new question takes an id drawn at random; the recheck finds it still free, or
        `declare` draws again. It carries its parent's rung, where that is in form, which `rung`
        raises where the question reaches higher (Q1); a `rung` another session writes on the parent
        meanwhile is not seen, and costs the child a raise by hand."""
        parent = self._existing(clause.other) if clause.other else None
        identity = self._free_id()
        parts = {"state": "open", "opened": self._opened_under(clause.other), "struck": Strike(0, self.now).text}
        if parent is not None and "rung" in parent.parts and _rung(parent.parts["rung"].value) is not None:
            parts["rung"] = parent.parts["rung"].value
        if clause.role is not None:
            parts[ROLE] = self._admitted(clause.role, f"open --role {clause.role}")
        if clause.other:
            parts = {"part of": clause.other} | parts
        record = f"{STORE}/{entry_name(self.root, identity, clause.text or '')}"
        self._put(Entry(record, identity, clause.text or "", {n: Part(v, 0) for n, v in parts.items()}))
        self.new.add(identity)
        if clause.lower:
            lower = self._existing(clause.lower)
            if lower.parent != clause.other:
                raise Refused(
                    f"`open --between {clause.other} {clause.lower}`: {_named(self.index, clause.lower)} is not part of "
                    f"{_named(self.index, clause.other or '')}"
                )
            self._seat(lower, identity)

    def _free_id(self) -> str:
        """An id no question holds, drawn again on one already taken."""
        while True:
            drawn = draw_id()
            if drawn not in self.index and not _files_holding(self.root, drawn):
                return drawn

    def _opened_under(self, parent: str | None) -> str:
        """The second a new question opens: now, or one after the latest sibling's, so siblings
        never tie and sort as made."""
        latest = max((read.opened for read in self.index.values() if read.parent == parent and read.opened), default=None)
        stamp = self.now.replace(microsecond=0)
        if latest is not None and latest + timedelta(seconds=1) > stamp:
            stamp = latest + timedelta(seconds=1)
        return stamp.strftime(OPENED_FORMAT)

    def _moves(self, clause: Clause) -> None:
        moving = self._existing(clause.question or "")
        if clause.other is not None:
            self._existing(clause.other)
            if moving in _ancestry(self.index, clause.other):
                raise Refused(f"`move {moving.identity} --under {clause.other}` makes a cycle in part of")
        self._seat(moving, clause.other)

    def _rewords(self, clause: Clause) -> None:
        """An open question takes new words and keeps its id, its parts and its body (the user,
        2026-10-05): the same question means the same answers, never the same wording. The file
        keeps the name it was opened under, so every link to it holds. A closed question keeps the
        words it was answered under."""
        read = self._existing(clause.question or "")
        identity = read.identity or ""
        words = " ".join((clause.text or "").split())
        if not words:
            raise Refused(f"`reword {identity}` gives no words")
        if not read.open:
            state = read.parts["state"].value
            raise Refused(f"`reword {identity}`: {_named(self.index, identity)} is {state}; it keeps the words it was answered under")
        if words == read.question:
            raise Refused(f"`reword {identity}`: it already reads so")
        self.reworded.append(identity)
        self._put(dataclasses.replace(read, question=words))

    def _seat(self, read: Entry, parent: str | None) -> None:
        """Give a question its parent: its *part of* and nothing else, so its id, its file and every
        link to it stand (docs/architecture.md: "Question store")."""
        if read.parent != parent:
            self._put(_with(read, **{"part of": parent}))

    def _depends(self, clause: Clause) -> None:
        waiting, awaited = self._existing(clause.question or ""), self._existing(clause.other or "")
        if waiting.identity in self._awaited_by(awaited.identity or ""):
            raise Refused(f"`depend {waiting.identity} --on {awaited.identity}` makes a cycle in depends on")
        if awaited.identity not in waiting.dependencies:
            listed = ", ".join(waiting.dependencies + [awaited.identity or ""])
            self._put(_with(waiting, **{"depends on": listed}))

    def _undepends(self, clause: Clause) -> None:
        """One dependency lifted; the part goes with the last."""
        waiting, awaited = self._existing(clause.question or ""), clause.other or ""
        if awaited not in waiting.dependencies:
            raise Refused(
                f"`undepend {waiting.identity} --on {awaited}`: {waiting.identity} {waiting.question} does not depend on "
                f"{_named(self.index, awaited)}"
            )
        left = [each for each in waiting.dependencies if each != awaited]
        self._put(_with(waiting, **{"depends on": ", ".join(left) or None}))

    def _closes(self, clause: Clause) -> None:
        """A question closes only by a recorded kind with its pointer (decision 35, rule: close); a prune
        leaves no open question under it, so the ones that stand alone are moved out first. One
        asking the person closes only into an open question that takes the wait on: else its mark
        comes off first, by the `unask` that records the person's answer, so no close decides
        what waits on them."""
        closing = self._existing(clause.question or "")
        kind = clause.other or ""
        if "asks" in closing.parts and kind not in ("merged", "superseded"):
            raise Refused(
                f"`close {closing.identity} {kind}`: {closing.identity} {closing.question} asks the person; "
                f"on their answer take the mark off with `unask {closing.identity}` first, or merge or "
                "supersede it into an open question, which takes the wait on"
            )
        if kind == "pruned":
            left = [
                read.identity for read in self.index.values() if read.parent == closing.identity and read.open
            ]
            if left:
                raise Refused(
                    f"`close {closing.identity} pruned` leaves {'; '.join(_named(self.index, each or '') for each in left)} open under it; move out "
                    "the ones that stand alone and close the rest first"
                )
        waiting = waiting_decisions(self.root, closing)
        if waiting:
            successor = f", or to {clause.text}" if kind in ("merged", "superseded") else ""
            raise Refused(
                f'`close {closing.identity} {kind}`: its Decisions list holds a decision with no home yet: '
                f'"{waiting[0]}"; land it, or move it to the nearest open question above that holds '
                f"everyone who needs it{successor}"
            )
        state = f"closed:{kind}" + (", suspect" if closing.suspect else "")
        closed = _with(closing, state=state, answer=clause.text, asks=None)
        problems = _answer_problems(self.root, closed)
        if problems:
            raise Refused(f"`close {closing.identity} {kind}`: {problems[0].problem}")
        if closed.points_to:
            self._existing(closed.points_to)
        if "asks" in closing.parts and kind in ("merged", "superseded"):
            self._carry_asking(closing, kind, closed.points_to or "")
        self._put(closed)

    def _carry_asking(self, closing: Entry, kind: str, target_id: str) -> None:
        """A question that goes on in another takes the person's wait with it, the earlier date
        kept; a closed one cannot take it, so the close refuses."""
        target = self._existing(target_id)
        if not target.open:
            raise Refused(
                f"`close {closing.identity} {kind}`: {closing.identity} {closing.question} asks the person, and "
                f"{target_id} {target.question} is "
                "closed; a decision waiting on the person goes on only in an open question"
            )
        dates = [said.value for said in (closing.parts["asks"], target.parts.get("asks")) if said is not None]
        self._put(_with(target, asks=min(dates, key=lambda value: value.rsplit(", ", 1)[-1])))

    def _suspects(self, clause: Clause) -> None:
        read = self._existing(clause.question or "")
        self._put(_with(read, state=f"{read.state.group(1) if read.state else 'open'}, suspect"))

    def _asks(self, clause: Clause) -> None:
        """An open question marked as asking the person, dated the day of the call; one already
        asking stays as it is."""
        read = self._existing(clause.question or "")
        if not read.open:
            state = read.parts["state"].value
            raise Refused(f"`ask {read.identity}`: {read.identity} {read.question} is {state}; only an open question asks the person")
        if "asks" not in read.parts:
            self._put(_with(read, asks=f"the person, {self.now:%Y-%m-%d}"))

    def _unasks(self, clause: Clause) -> None:
        """The mark taken off a question the person has answered; one asking nobody stays as it is."""
        read = self._existing(clause.question or "")
        if "asks" in read.parts:
            self._put(_with(read, asks=None))

    def _clears(self, clause: Clause) -> None:
        read = self._existing(clause.question or "")
        self._put(_with(read, state=read.state.group(1) if read.state else "open"))

    def _leans(self, clause: Clause) -> None:
        read = self._existing(clause.question or "")
        self._put(_with(read, lean=clause.text))

    def _assigns(self, clause: Clause) -> None:
        """The owner is the record of the work that answers the question — the deliberation is
        the entry's own body — written as a link from the entry, so the mover repairs it when
        either one moves."""
        read = self._existing(clause.question or "")
        owner = (clause.text or "").strip()
        if not (self.root / owner).is_file():
            raise Refused(f"`assign {read.identity} {owner}`: no file {owner} in this tree")
        name = posixpath.splitext(posixpath.basename(owner))[0]
        label = _RECORD_ID.match(name)
        link = posixpath.relpath(owner, posixpath.dirname(read.record))
        self._put(_with(read, owner=f"[{label.group(1) + ' ' + label.group(2) if label else name}]({link})"))

    def _realizes(self, clause: Clause) -> None:
        """The trace link replaces whatever the question carried, on any entry the store holds,
        open or closed, live or archived — coverage reads closed questions too."""
        read = self._existing(clause.question or "")
        link = (clause.text or "").strip()
        if _trace_link(link) is None:
            raise Refused(f"`realize {read.identity} {link}`: {_NOT_A_TRACE_LINK}")
        self._put(_with(read, realizes=link))

    def _rungs(self, clause: Clause) -> None:
        """The highest rungs replace whatever the question carried. Raising is the agent's and
        lowering the person's; the store cannot tell which until a ladder declares its order."""
        read = self._existing(clause.question or "")
        rungs = (clause.text or "").strip()
        if _rung(rungs) is None:
            raise Refused(f"`rung {read.identity} {rungs}`: {_NOT_A_RUNG}")
        self._put(_with(read, rung=rungs))

    def _roles(self, clause: Clause) -> None:
        """The role replaces whatever mark the question carried, open or closed, so a mark the
        check refuses can always be mended; its parent's role leaves no mark."""
        read = self._existing(clause.question or "")
        role = self._admitted(clause.text or "", f"role {read.identity} {clause.text}")
        said = read.parts.get(ROLE)
        marked = _with(read, role=role)
        if _repeats(self.index, marked):
            marked = _with(read, role=None)
        if marked.role_mark != (said.value if said else None):
            self._put(marked)

    def _admitted(self, role: str, call: str) -> str:
        """The role as the tree's table names it, or `none`; else the call is refused. `none` names
        no row, so a wrong table does not stop it."""
        table = sessions.roles(self.root)
        if table is None:
            raise Refused(f"`{call}`: this tree has no roles, {_NO_TABLE}")
        if role == NO_ROLE:
            return role
        if table.faults:
            raise Refused(f"`{call}`: {_what_is_wrong(table)}")
        if role not in table.held:
            raise Refused(f"`{call}`: `{role}` is a role {_NOT_NAMED}; it names {', '.join(table.held)}")
        return role

    def take_off_repeats(self, before: dict[str, Entry], named: set[str | None]) -> list[str]:
        """Every mark the clauses left repeating its parent's role is taken off, so only a
        difference is ever written (docs/architecture.md: "Question store"). One that repeated
        before them is no work of theirs, and stays unless they named its question. Taking one off
        changes no role, so one pass is enough. Returns the ids the clauses did not name."""
        unnamed = []
        for identity, read in list(self.index.items()):
            if not _repeats(self.index, read):
                continue
            if identity in before and identity not in named:
                if _repeats(before, before[identity]):
                    continue
                unnamed.append(identity)
            self._put(_with(read, role=None))
        return unnamed

    def _awaited_by(self, identity: str) -> set[str]:
        """Every question this one waits on, directly or through another."""
        found: set[str] = set()
        waiting = [identity]
        while waiting:
            for awaited in self.index[waiting.pop()].dependencies:
                if awaited not in found and awaited in self.index:
                    found.add(awaited)
                    waiting.append(awaited)
        return found

    def _existing(self, identity: str) -> Entry:
        read = self.index.get(identity)
        if read is None:
            raise Refused(
                f"no entry holds {identity}{now_called(self.root, identity, self.index)} — draw the window again, "
                "`--window --session <tag> --full`"
            )
        return read

    def _put(self, read: Entry) -> None:
        self.index[read.identity or ""] = read
        if read.identity not in self.changed:
            self.changed.append(read.identity or "")

    def recheck(self, seen: dict[str, bytes]) -> None:
        """Every entry the clauses change is as it was read and can be written whole, and every id
        they open is still free — under any slug, since another session names its question in its
        own words."""
        for identity in self.changed:
            if identity in self.new and _files_holding(self.root, identity):
                raise Taken(f"{_named(self.index, identity)} was written by another session since this call read the store")
            if identity in self.new:
                continue
            record = self.index[identity].record
            refuse_a_loss(self.index[identity])
            now = (self.root / record).read_bytes() if (self.root / record).is_file() else None
            if now != seen.get(record):
                raise Refused(f"{record} changed since this call read it; call it again")

    def write(self) -> list[str]:
        """The changed entries, in the order the clauses changed them. A failure stops the run and
        says what was written: nothing is rolled back."""
        written: list[str] = []
        for identity in self.changed:
            read = self.index[identity]
            record = read.record
            try:
                path = self.root / record
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(_entry_text(read), encoding="utf-8", newline="\n")
            except OSError as error:
                raise WriteInterrupted(written, record, error) from error
            written.append(record)
        return written


class WriteInterrupted(Exception):
    """A write that failed after another had succeeded. Nothing was rolled back; `completed` is
    what was written and `failed` where it stopped."""

    def __init__(self, completed: list[str], failed: str, error: Exception) -> None:
        super().__init__(f"writing {failed} failed: {error}")
        self.completed = completed
        self.failed = failed


def _files_holding(root: Path, identity: str) -> list[Path]:
    # TODO q-ubd6uz: `done/` is searched while a tree not yet migrated holds it.
    return [
        path
        for folder in (root / STORE, root / STORE / "done")
        if folder.is_dir()
        for path in (*folder.glob(f"{identity}.md"), *folder.glob(f"{identity}-*.md"))
    ]


def refuse_a_loss(read: Entry) -> None:
    """An entry is written from its parts and its body, so a line among the parts that no part
    holds would be dropped: the first one refuses the write, named."""
    for number, line in read.unheld:
        raise Refused(
            f"{read.record}:{number} holds `{line.strip()}`, which no part of an entry holds and "
            "writing the entry would drop; move it into the body or take it out, and call again"
        )


def _with(read: Entry, **changes: str | None) -> Entry:
    """The same entry, its body untouched, with some parts replaced; a part given as `None` is
    removed."""
    parts = dict(read.parts)
    for name, value in changes.items():
        name = name.replace("_", " ")
        if value is None:
            parts.pop(name, None)
        else:
            parts[name] = Part(value, 0)
    return dataclasses.replace(read, parts=parts)


def _entry_text(read: Entry) -> str:
    """The entry as the store writes it: the parts in the format's order, the mark first and as the
    state calls for, whatever the file carried before; then the body as it was read."""
    kind = _kind(read)
    parts = {**read.parts, MARK: Part(kind, 0)} if kind else read.parts
    bullets = [f"- **{name}** {parts[name].value}" for name in PARTS if name in parts]
    parts = "\n".join([f"# {read.identity} {read.question}", "", *bullets]) + "\n"
    return parts + ("\n" + read.body if read.body else "")


def entry_name(root: Path, identity: str, question: str) -> str:
    """The file a question is opened under: its id, then the words it was opened with, so a link's
    path and a listing say what it is about (docs/architecture.md: "Question store"). Kept for
    good: a reword never renames it."""
    return f"{identity}-{_fitted_slug(root, identity, question)}.md"


def _slug(question: str) -> str:
    """Every word of the question, cut at a word boundary only past `SLUG_LENGTH` characters, so
    whoever reads a listing reads the whole question."""
    slug: list[str] = []
    for word in _words(question):
        if slug and len("-".join(slug + [word])) > SLUG_LENGTH:
            break
        slug.append(word)
    return "-".join(slug) or "question"


def _fitted_slug(root: Path, identity: str, question: str) -> str:
    """The question's slug, cut further while the entry's path would pass `PATH_LIMIT` from this
    tree's root or from a clone's `CLONE_ROOM`, whichever is deeper, or its name `NAME_LIMIT`: at a
    word boundary, and inside the one word left, as a script written without spaces needs. The id
    is never cut."""
    room = PATH_LIMIT - max(len(str(root)), CLONE_ROOM)
    slug = _slug(question)
    while len(slug) > 1 and (
        len(f"/{STORE}/{identity}-{slug}.md") > room or len(f"{identity}-{slug}.md".encode("utf-8")) > NAME_LIMIT
    ):
        slug = slug.rsplit("-", 1)[0] if "-" in slug else slug[:-1]
    return slug


if __name__ == "__main__":
    # The tree this script sits in; anything that imports it names its tree itself.
    sys.exit(main(sys.argv[1:], Path(__file__).resolve().parents[3]))
