# Mechanism: session
"""The sessions of the tree: each one's row, from its registration to its removal.

    uv run --offline --no-project python .agents/scripts/gw/sessions.py --end --session <tag>
    uv run --offline --no-project python .agents/scripts/gw/sessions.py --hold <q-id> --session <tag>
    uv run --offline --no-project python .agents/scripts/gw/sessions.py --take <q-id> --session <tag>
    uv run --offline --no-project python .agents/scripts/gw/sessions.py --release --session <tag>
    uv run --offline --no-project python .agents/scripts/gw/sessions.py --name <name> --session <tag>
    uv run --offline --no-project python .agents/scripts/gw/sessions.py --drop-name --session <tag>
    uv run --offline --no-project python .agents/scripts/gw/sessions.py --cut <q-id>
    uv run --offline --no-project python .agents/scripts/gw/sessions.py --check

A session is one chat of a host with the tree, from its `/recall` to its `/conclude`, known by the
steadiest id the host gives the chat; a session that holds a role is not concluded, and lives
until the person or a re-cut ends it. Its row is one file under `docs/sessions/rows/`, named by
its tag and holding one line — its tag, whether it runs, when the row was last written, its
current question or `-`, up to four recent ones, the unit it holds or the mark of one taken
from it, and the name of a session that holds a role. Any session writes any row: the mechanism manages every session from any one of them. A
store from before keeps its rows under `docs/questions/sessions.d/`, or every row in the single
file `docs/questions/sessions`; both are carried into the folder at the first write, by links
that never overwrite.

The question script imports this one at module level; this one takes from the store only inside
the functions that use it — its types for what it reports, the id pattern, the store's reading —
or as an argument, as the entry index for a position's check, so neither imports the other at
load.
TODO q-hpwq4t: the direction of this dependency, and so these sentences, change
with its answer — the store may stand without this script, the row on the store.
`--end` is the conclude's last act, refused to a row that bears a name; `--hold`, `--take` and
`--release` take, take over and let go the unit a session works, named by the question it
answers; `--name` writes the name of a session that holds a role on its row, and `--drop-name`
wipes it, on the person's word; `--cut` lists, for a part about to be cut at a question, what
every running session carries — its position, its unit, each wait its window marks — and writes
nothing; `--check` is the rows' maintainer, format never content, and that of the table of the
tree's roles, which `roles` reads for the question script and for the check.
"""

from __future__ import annotations

import dataclasses
import functools
import hashlib
import json
import os
import re
import secrets
import sys
import tempfile
import time
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import TypeVar

sys.path.insert(0, str(Path(__file__).resolve().parent))

# What an act tried patiently returns.
Done = TypeVar("Done")

# The rows' folder, a file per session, shared by every session.
ROWS = "docs/sessions/rows"
# Where a store from before kept the rows, and before that every row in one file; each is read
# until its first write carries it over.
FORMER_ROWS = "docs/questions/sessions.d"
SINGLE_FILE = "docs/questions/sessions"
# A running row whose session nothing has seen for this long is ended by the next wake, quietly
# (the user, 2026-10-10).
SILENT_AFTER = timedelta(hours=3)
# A row that bears no name and has read ended for this long is removed by the next wake: a chat
# the host reopens finds its row under the same id until then, and rarely comes later (the user,
# 2026-10-22).
GONE_AFTER = timedelta(days=7)
# How often an act the machine refuses is tried, and the seconds between two tries.
ATTEMPTS = 100
PAUSE = 0.02
# Where the fingerprint of each session's last window is kept, the session's sign of life; `None`
# is the machine's temp folder.
WINDOW_MEMORY: str | None = None
# A session's name, as a row holds it and as the person gave it: words of letters, digits, hyphens
# and underscores, the role's own language's letters included, one space between each two.
_NAME = r"\w[\w-]*(?: \w[\w-]*)*"
ROW_FORM = "`<tag> running|ended <YYYY-MM-DDTHH:MMZ> <q-id>|- [<q-id>,… up to four] [holds <q-id> | taken <q-id> by <tag>] [as <name>]`"
_USAGE = (
    "usage: sessions.py --end --session <tag> | --hold <q-id> --session <tag> | --take <q-id> --session <tag>"
    " | --release --session <tag> | --name <name> --session <tag> | --drop-name --session <tag> | --cut <q-id> | --check"
)


@dataclass(frozen=True)
class Session:
    """One session's row: where one conversation stands in the store, and when the row was last
    written, in UTC to the minute. `record` is the file it was read from, for the check to name.
    `holds` is the unit the row names, by the question the unit answers, or `None`, held while the
    row runs and the question is open; `taken` and `taken_by`, where `holds` would stand, the unit
    another session took from it and that session's tag, until this session next holds or takes
    over a unit, takes one with a name, releases or ends. `name` is the name of a session that
    holds a role, which keeps its row through any silence, its conclude and time (q-q5i2um and
    q-g6lj7m)."""

    tag: str
    running: bool
    wrote: datetime
    current: str | None
    recent: list[str]
    line: int
    record: str = ROWS
    holds: str | None = None
    taken: str | None = None
    taken_by: str | None = None
    name: str | None = None


def main(argv: list[str], root: Path, now: datetime | None = None) -> int:
    now = now or datetime.now(timezone.utc)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    from questions import Refused  # noqa: PLC0415 — the store's types, never at module level

    try:
        if len(argv) == 3 and argv[:2] == ["--end", "--session"]:
            ended = end(root, argv[2], now)
            print(f"ended {ended.tag} at {question_named(_index(root), ended.current) if ended.current else 'no position'}")
            return 0
        if len(argv) == 4 and argv[0] == "--hold" and argv[2] == "--session":
            index = _index(root)
            holding, let_go = hold(root, argv[3], argv[1], index, now)
            print(f"{session_named(holding)} holds {question_named(index, holding.holds)} ({owner_of(index, holding.holds)})")
            _say_let_go(index, let_go)
            return 0
        if len(argv) == 4 and argv[0] == "--take" and argv[2] == "--session":
            index = _index(root)
            holding, holder, let_go = take(root, argv[3], argv[1], index, now)
            print(
                f"{session_named(holding)} holds {question_named(index, holding.holds)} ({owner_of(index, holding.holds)}),"
                f" taken from {session_named(holder)}"
            )
            _say_let_go(index, let_go)
            return 0
        if len(argv) == 4 and argv[0] == "--name" and argv[2] == "--session":
            named, former, let_go, dropped = take_name(root, argv[3], argv[1], now)
            print(f"{named.tag} is {named.name}" + (f", taken from {former}" if former else "") + (f", no longer {dropped}" if dropped else ""))
            _say_let_go(_index(root), let_go)
            return 0
        if len(argv) == 3 and argv[:2] == ["--drop-name", "--session"]:
            unnamed, dropped = drop_name(root, argv[2], now)
            print(f"{unnamed.tag} is no longer {dropped}" if dropped else f"{unnamed.tag} bears no name")
            return 0
        if len(argv) == 3 and argv[:2] == ["--release", "--session"]:
            released = release(root, argv[2], now)
            print(f"{released.tag} holds nothing")
            return 0
        if len(argv) == 2 and argv[0] == "--cut":
            print(cut(root, argv[1]))
            return 0
        if argv == ["--check"]:
            problems, findings, unreadable = check(root, _index(root))
            print(
                json.dumps(
                    {
                        "diagnostics": [note.as_record() for note in problems],
                        "findings": [note.as_record() for note in findings],
                        "skipped": [passed_over.as_record() for passed_over in unreadable],
                    },
                    indent=2,
                )
            )
            return 1 if problems or unreadable else 0
    except Refused as refusal:
        print(f"refused: {refusal}")
        return 2
    print(_USAGE)
    return 2


# --- the rows -----------------------------------------------------------------------------------
# TODO q-2gw24v: one folder in the working tree is how running sessions see each other,
# until that work says how registrations reach sessions that do not share the directory.


def rows(root: Path) -> tuple[list[Session], list, list]:
    """Every session, and every file or line the form does not admit: the folder's, a file per
    session named by its tag; and in a store from before, the rows under the former folder or the
    single file's lines not carried over yet — a session in two places is read from the folder,
    which is newer. Listed by when each last wrote, then by tag. None is no sessions."""
    sessions, problems, unreadable = _rows_in(root, ROWS)
    for former in (FORMER_ROWS,):
        older, older_problems, older_unreadable = _rows_in(root, former)
        filed = {held.tag for held in sessions}
        sessions += [held for held in older if held.tag not in filed]
        problems += older_problems
        unreadable += older_unreadable
    single, single_problems, single_unreadable = _rows_in_single_file(root)
    filed = {held.tag for held in sessions}
    sessions += [held for held in single if held.tag not in filed]
    ordered = sorted(sessions, key=lambda held: (held.wrote, held.tag))
    return ordered, problems + single_problems, unreadable + single_unreadable


def held(root: Path, tag: str) -> Session:
    """The row of a registered session; an unregistered tag is refused with the way to register."""
    found = next((each for each in rows(root)[0] if each.tag == tag), None)
    if found is None:
        from questions import Refused  # noqa: PLC0415

        raise Refused(f"no session {tag} is registered in {ROWS}; `--wake` registers one")
    return found


def _rows_in(root: Path, folder_name: str) -> tuple[list[Session], list, list]:
    """Each file one line, the session its name says. A writer's staging file, its name leading
    with a dot, is not a session yet."""
    from questions import Diagnostic, Skipped  # noqa: PLC0415

    folder = root / folder_name
    sessions: list[Session] = []
    problems: list = []
    unreadable: list = []
    if not folder.is_dir():
        return sessions, problems, unreadable
    for path in sorted(folder.iterdir()):
        if not path.is_file() or path.name.startswith("."):
            continue
        record = f"{folder_name}/{path.name}"
        try:
            lines = [line for line in patiently(path.read_bytes).decode("utf-8").splitlines() if line.strip()]
        except UnicodeDecodeError:
            unreadable.append(Skipped(record, "is not UTF-8, so its session cannot be read"))
            continue
        read = _row(lines[0], 1) if len(lines) == 1 else None
        if read is None:
            problems.append(Diagnostic(record, 1, f"is not one line {ROW_FORM}"))
        elif read.tag != path.name:
            problems.append(Diagnostic(record, 1, f"holds {read.tag}, not the session it is named for"))
        else:
            sessions.append(dataclasses.replace(read, line=1, record=record))
    return sessions, problems, unreadable


def _rows_in_single_file(root: Path) -> tuple[list[Session], list, list]:
    """A store from before: one line per session in one file."""
    from questions import Diagnostic, Skipped  # noqa: PLC0415

    path = root / SINGLE_FILE
    try:
        text = path.read_bytes().decode("utf-8")
    except (FileNotFoundError, IsADirectoryError, PermissionError):
        return [], [], []
    except UnicodeDecodeError:
        return [], [], [Skipped(SINGLE_FILE, "is not UTF-8, so no session can be read")]
    sessions: list[Session] = []
    problems: list = []
    for number, line in enumerate(text.splitlines(), start=1):
        if not line.strip():
            continue
        read = _row(line, number)
        if read is None:
            problems.append(Diagnostic(SINGLE_FILE, number, f"line {number} is not {ROW_FORM}"))
        elif any(earlier.tag == read.tag for earlier in sessions):
            problems.append(Diagnostic(SINGLE_FILE, number, f"{read.tag} is registered twice"))
        else:
            sessions.append(dataclasses.replace(read, line=number, record=SINGLE_FILE))
    return sessions, problems, []


@functools.cache
def _form() -> re.Pattern[str]:
    """The row's form, compiled once: the id's form is the store's, read when first needed."""
    from questions import _ID  # noqa: PLC0415

    return re.compile(
        rf"^([A-Za-z0-9][\w.-]*) (running|ended) (\d{{4}}-\d{{2}}-\d{{2}})(?:T(\d{{2}}:\d{{2}})Z)? ({_ID}|-)"
        rf"(?: ({_ID}(?:,{_ID}){{0,3}}))?(?: holds ({_ID})| taken ({_ID}) by ([A-Za-z0-9][\w.-]*))?(?: as ({_NAME}))?$"
    )


def _row(line: str, number: int) -> Session | None:
    """A line read, its time as written; a line from before the time was written holds the date
    alone, read as that day's start, and carries the time from its next write."""
    said = _form().match(line.rstrip())
    if said is None:
        return None
    try:
        wrote = datetime.fromisoformat(f"{said.group(3)}T{said.group(4) or '00:00'}").replace(tzinfo=timezone.utc)
    except ValueError:
        return None
    current = None if said.group(5) == "-" else said.group(5)
    recent = said.group(6).split(",") if said.group(6) else []
    return Session(
        said.group(1),
        said.group(2) == "running",
        wrote,
        current,
        recent,
        number,
        holds=said.group(7),
        taken=said.group(8),
        taken_by=said.group(9),
        name=said.group(10),
    )


def row_line(held_row: Session) -> str:
    recent = f" {','.join(held_row.recent)}" if held_row.recent else ""
    state = "running" if held_row.running else "ended"
    if held_row.holds:
        unit = f" holds {held_row.holds}"
    elif held_row.taken:
        unit = f" taken {held_row.taken} by {held_row.taken_by}"
    else:
        unit = ""
    name = f" as {held_row.name}" if held_row.name else ""
    return f"{held_row.tag} {state} {stamp(held_row.wrote)} {held_row.current or '-'}{recent}{unit}{name}"


def stamp(moment: datetime) -> str:
    return f"{moment:%Y-%m-%dT%H:%MZ}"


def minute(now: datetime) -> datetime:
    """The clock's time as a row holds it: UTC, to the minute."""
    return now.astimezone(timezone.utc).replace(second=0, microsecond=0)


def state(held_row: Session, position: Callable[[str | None], str] | None = None) -> str:
    """One session as the wake's read lists it, its position named by `position` — the question's
    words beside its id where the caller reads the store (never an id alone, the user,
    2026-12-04); the positions it held before are the window's own, not the wake's."""
    running = "running" if held_row.running else "ended"
    name = f" ({held_row.name})" if held_row.name else ""
    at = position(held_row.current) if position else (held_row.current or "no position yet")
    return f"{held_row.tag}{name} {running}, last wrote {stamp(held_row.wrote)}, at {at}"


# --- writing a row ------------------------------------------------------------------------------


def write_row(root: Path, held_row: Session) -> None:
    """Write one session's row to its own file and touch no other. The line replaces the old in one
    rename, so a reader never meets half a file, and nothing is locked: two writes to one row at
    once leave the later. Besides its own session, a wake ending a silent row, a hold or a
    takeover marking a row that names the unit, and a chat taking a name ending the row it leaves
    write it here; the id migration rewrites the old ids it names by a write of its own."""
    replace_whole(folder(root) / held_row.tag, row_line(held_row) + "\n")


def replace_whole(path: Path, text: str) -> None:
    """The file's new text in one rename, so a reader never meets half a file. The staging name is
    short, since a path beside an entry's may reach the machine's limit where the entry's does not."""
    staging = path.with_name(f".{secrets.token_hex(4)}.tmp")
    try:
        staging.write_bytes(text.encode("utf-8"))
        patiently(lambda: staging.replace(path))
    finally:
        staging.unlink(missing_ok=True)


def patiently(act: Callable[[], Done]) -> Done:
    """The act, tried again while the machine refuses it: Windows refuses a rename over a file
    another process holds open, and the read of a file being replaced, each for a moment. A
    refusal that lasts is raised."""
    for _ in range(ATTEMPTS - 1):
        try:
            return act()
        except PermissionError:
            time.sleep(PAUSE)
    return act()


def folder(root: Path) -> Path:
    """The folder, made at its first need; a store from before has its former folder and its
    single file carried over first."""
    rows_folder = root / ROWS
    rows_folder.mkdir(parents=True, exist_ok=True)
    if (root / FORMER_ROWS).is_dir():
        _carry_over_folder(root / FORMER_ROWS, rows_folder)
    if (root / SINGLE_FILE).is_file():
        _carry_over_single_file(root / SINGLE_FILE, rows_folder)
    return rows_folder


def _carry_over_folder(former: Path, rows_folder: Path) -> None:
    """Each row of the former folder to its file in the folder unless that file exists — its
    session wrote it since, and it is newer — then the former file removed, and the former folder
    once it holds nothing. Every step may run twice at once and lands the same: a row is placed by
    a link that refuses an existing name, so it is never half-written and never over a newer one."""
    for path in sorted(former.iterdir()):
        if not path.is_file() or path.name.startswith("."):
            continue
        try:
            os.link(path, rows_folder / path.name)
        except FileExistsError:
            pass
        except FileNotFoundError:
            continue  # another writer carried it over meanwhile
        _remove(path)
    try:
        former.rmdir()
    except OSError:
        pass  # a file left for the next write, or a writer still placing one


def _carry_over_single_file(single: Path, rows_folder: Path) -> None:
    """The single file's lines, each to its session's file unless that file exists, then the single
    file removed. A line the form does not admit keeps a name of its own, for the check to report."""
    try:
        lines = [line for line in single.read_text(encoding="utf-8").splitlines() if line.strip()]
    except FileNotFoundError:
        return
    for number, line in enumerate(lines, start=1):
        read = _row(line, number)
        name = read.tag if read is not None else f"unreadable-{number}"
        staging = rows_folder / f".{name}.{secrets.token_hex(4)}.tmp"
        try:
            staging.write_text(line + "\n", encoding="utf-8", newline="\n")
            os.link(staging, rows_folder / name)
        except FileExistsError:
            pass
        finally:
            staging.unlink(missing_ok=True)
    _remove(single)


def _remove(path: Path) -> None:
    """A file removed, or left: Windows will not remove a file another process holds open to read,
    and the next write or wake removes what is left; one already gone — another wake removed it —
    is nothing."""
    try:
        path.unlink(missing_ok=True)
    except PermissionError:
        pass


# --- a session's life ---------------------------------------------------------------------------


def register(root: Path, now: datetime, tag: str | None = None) -> Session:
    """A new session's row, running and with no position yet, under the host's own session id
    where a hook gave one, or else a tag minted here that no session holds."""
    if tag is None:
        taken = {each.tag for each in rows(root)[0]}
        tag = f"s-{now:%m%d}-{secrets.token_hex(2)}"
        while tag in taken:
            tag = f"s-{now:%m%d}-{secrets.token_hex(2)}"
    held_row = Session(tag, True, minute(now), None, [], 0)
    write_row(root, held_row)
    return held_row


def arrive(root: Path, tag: str, now: datetime) -> tuple[Session, bool]:
    """A session starting or resuming: registered once under the host's id, running again if it
    had ended, its position kept. Says whether it was registered now."""
    known = {each.tag: each for each in rows(root)[0]}
    if tag not in known:
        return register(root, now, tag), True
    held_row = known[tag]
    if not held_row.running:
        held_row = dataclasses.replace(held_row, running=True, wrote=minute(now))
        write_row(root, held_row)
    return held_row, False


def tend(root: Path, now: datetime, waking: str) -> None:
    """What a wake does to the other sessions' rows, and says nothing of: a running row of a
    session that bears no name and that nothing has seen for `SILENT_AFTER` reads ended, its position kept and its time the
    moment it was last seen, so the days until it is gone run from the session's end (the user,
    2026-10-10 and 2026-10-22); a row that already read ended for `GONE_AFTER` is removed — ended at
    this wake, gone at a later one. A running row is never removed, and a named one is never ended
    for its silence nor removed, ended or not: a session that holds a role may sleep for days, and
    lives until the person or a re-cut ends it (the user, 2026-11-16 and 2026-11-18, q-q5i2um and
    q-g6lj7m).

    Its writes to rows not its own are safe because a silent session has no write of its own to
    meet. The session's next message turns an ended row running again; a removed one is registered
    anew when its host returns.
    """
    for held_row in rows(root)[0]:
        if held_row.tag == waking:
            continue
        if held_row.name:
            continue
        if held_row.running:
            seen_at = last_seen(root, held_row)
            if now - seen_at >= SILENT_AFTER:
                write_row(root, dataclasses.replace(held_row, running=False, wrote=minute(seen_at)))
        elif now - held_row.wrote >= GONE_AFTER:
            _remove(root / held_row.record)


def last_seen(root: Path, held_row: Session) -> datetime:
    """The later of the row's time and its window memory's: a session is seen while its messages
    reach a hook or it writes its row. The memory is kept outside the tree, so the committed file
    does not move with every message."""
    seen_file = memory(root, held_row.tag)
    if not seen_file.is_file():
        return held_row.wrote
    return max(held_row.wrote, datetime.fromtimestamp(seen_file.stat().st_mtime, timezone.utc))


def seen(root: Path, tag: str, now: datetime) -> None:
    """A sign of life from the session: its window memory takes the time, and a row that reads
    ended runs again, its position kept — a wake may have ended it while it sat idle. A tag no row
    holds is nothing to mark."""
    found = next((each for each in rows(root)[0] if each.tag == tag), None)
    if found is None:
        return
    seen_file = memory(root, tag)
    seen_file.parent.mkdir(parents=True, exist_ok=True)
    if not seen_file.is_file():
        seen_file.write_text("", encoding="utf-8")
    os.utime(seen_file, (now.timestamp(), now.timestamp()))
    if not found.running:
        write_row(root, dataclasses.replace(found, running=True, wrote=minute(now)))


def end(root: Path, tag: str, now: datetime) -> Session:
    """The conclude's last act: the session is marked ended and keeps its position, so the wake of
    a chat the host reopens finds where it stopped; the unit it held is let go, and the mark of
    one taken from it cleared. Refused, writing nothing: a row that bears a name, since a role's
    session is not concluded — the person ends it, by its drop of the name, or a re-cut does (the
    user, 2026-11-18 and 2026-11-20, q-g6lj7m)."""
    held_row = held(root, tag)
    if held_row.name:
        _refuse(
            f"{tag} holds the role {held_row.name}, and a role's session is not concluded: the person ends it,"
            " by telling it to drop the role with `--drop-name`, or a re-cut does"
        )
    ended = dataclasses.replace(held_row, running=False, wrote=minute(now), holds=None, taken=None, taken_by=None)
    write_row(root, ended)
    return ended


def drop_name(root: Path, tag: str, now: datetime) -> tuple[Session, str | None]:
    """The session's name leaves its row, as it drops its role on the person's word: its position,
    hold and running or ended kept, and it is then a session like any other, which its conclude
    ends (the user, 2026-11-20, q-g6lj7m). Says the name dropped; bearing none writes nothing."""
    held_row = held(root, tag)
    if held_row.name is None:
        return held_row, None
    unnamed = dataclasses.replace(held_row, wrote=minute(now), name=None)
    write_row(root, unnamed)
    return unnamed, held_row.name


def hold(root: Path, tag: str, unit: str, index: dict, now: datetime) -> tuple[Session, str | None]:
    """The session takes a unit into its row, by the question the unit answers; holding what it
    holds already writes nothing. A unit is an open question with an owner, the record of the work
    that answers it, read from the store and never from that record, whose format is another
    mechanism's. A session holding another unit lets it go, the step that takes the new one being
    the person's word (the user, 2026-10-25), and says which. Refused, writing nothing: a question
    that is no unit, and a unit another running session holds. An ended row still naming the unit
    holds nothing, but its chat reopened would hold it again beside this one, so it is marked taken."""
    held_row = held(root, tag)
    if held_row.holds == unit:
        return held_row, None
    _refuse_unless_a_unit(root, index, unit)
    let_go = held_row.holds
    others = [each for each in rows(root)[0] if each.holds == unit and each.tag != tag]
    holder = next((each for each in others if each.running), None)
    if holder is not None:
        _refuse(f"{question_named(index, unit)} is held by {session_named(holder)}, a running session; `--take` takes it over, by the person's word")
    for ended in others:
        _mark_taken(root, ended, tag)
    return _take_into(root, held_row, unit, now), let_go


def take(root: Path, tag: str, unit: str, index: dict, now: datetime) -> tuple[Session, Session, str | None]:
    """The session takes over a unit another running session holds, by the person's word: the
    unit enters this session's row, and the holder's keeps the mark of who took it in its place,
    so a holder still alive learns its unit is gone. The same word lets go the unit this session
    held, which is then nobody's (the user, 2026-10-25). Says from whom it was taken and what was
    let go. An ended row still naming the unit is marked too, as at a hold. Refused, writing
    nothing: a question that is no unit; a unit this session holds already; and a unit no running
    session holds, which `--hold` takes."""
    held_row = held(root, tag)
    _refuse_unless_a_unit(root, index, unit)
    if held_row.holds == unit:
        _refuse(f"{session_named(held_row)} holds {question_named(index, unit)} already")
    others = [each for each in rows(root)[0] if each.holds == unit and each.tag != tag]
    holder = next((each for each in others if each.running), None)
    if holder is None:
        _refuse(f"no running session holds {question_named(index, unit)}; `--hold` takes it")
    let_go = held_row.holds
    for other in others:
        _mark_taken(root, other, tag)
    return _take_into(root, held_row, unit, now), holder, let_go


def release(root: Path, tag: str, now: datetime) -> Session:
    """The session lets its unit go, its position kept, and clears the mark of one taken from it;
    holding nothing and marked with nothing, it writes nothing."""
    held_row = held(root, tag)
    if held_row.holds is None and held_row.taken is None:
        return held_row
    released = dataclasses.replace(held_row, running=True, wrote=minute(now), holds=None, taken=None, taken_by=None)
    write_row(root, released)
    return released


def take_name(root: Path, tag: str, name: str, now: datetime) -> tuple[Session, str | None, str | None, str | None]:
    """The session writes its own name on its row, the one the person gave it, never a role's (S11);
    one name stands on one row, and a name it bore before is dropped. A name another row bears
    passes to this chat with that row's
    position and hold, a resume under a new id being the same conversation (S6): a unit this chat
    held is let go for it, where that row held one, and a mark of one taken from that row stays
    with the row it leaves, which ends nameless and holding nothing. Says from whom the name was
    taken, the unit let go and the name dropped. Bearing it already writes nothing. Refused,
    writing nothing: a name out of the row's form, and a name on a running row seen within
    `SILENT_AFTER`, so two live chats never share one name (the user, 2026-11-16, q-q5i2um; the
    session's own name, the user, 2026-11-21)."""
    if not re.fullmatch(_NAME, name):
        _refuse(f"{name!r} is not a name a row can bear: words of letters, digits, hyphens and underscores, one space between each two")
    held_row = held(root, tag)
    if held_row.name == name:
        return held_row, None, None, None
    dropped = held_row.name
    bearer = next((each for each in rows(root)[0] if each.name == name and each.tag != tag), None)
    if bearer is None:
        named = dataclasses.replace(held_row, running=True, wrote=minute(now), name=name)
        write_row(root, named)
        return named, None, None, dropped
    seen_at = last_seen(root, bearer)
    if bearer.running and now - seen_at < SILENT_AFTER:
        _refuse(f"{name} stands on {bearer.tag}, running and seen at {stamp(seen_at)}; a name passes from a row silent three hours")
    holds = bearer.holds or held_row.holds
    let_go = held_row.holds if held_row.holds and held_row.holds != holds else None
    named = dataclasses.replace(
        held_row, running=True, wrote=minute(now), current=bearer.current, recent=bearer.recent,
        holds=holds, taken=None if holds else held_row.taken, taken_by=None if holds else held_row.taken_by, name=name,
    )
    write_row(root, named)
    write_row(root, dataclasses.replace(bearer, running=False, wrote=minute(now), holds=None, name=None))
    return named, bearer.tag, let_go, dropped


def _take_into(root: Path, held_row: Session, unit: str, now: datetime) -> Session:
    """The unit into this session's row, any mark of one taken from it cleared."""
    holding = dataclasses.replace(held_row, running=True, wrote=minute(now), holds=unit, taken=None, taken_by=None)
    write_row(root, holding)
    return holding


def cut(root: Path, part: str) -> str:
    """For a part about to be cut at the question `part`, what every running session carries: where
    it stands, the unit it holds, and each wait its window marks as asking the person, those inside
    the part named so. Whether a wait outside it is the part's is read from what it decides, by the
    one cutting; the listing says nothing of it, and writes nothing."""
    from questions import _ASKS, _branch_asking, _within, now_called, read_store  # noqa: PLC0415  (it imports this module)

    store = read_store(root)
    index = store.index
    if part not in index:
        _refuse(f"no entry holds {part}{now_called(root, part, index)}")

    def inside(identity: str | None) -> str:
        return " — inside" if identity and _within(index, identity, part) else ""

    running = [row for row in store.sessions if row.running]
    lines = [f"cutting at {question_named(index, part)}: what each running session carries, each wait read for what it decides"]
    for row in running:
        lines.append(f"  {session_named(row)} at {question_named(index, row.current) if row.current else 'no position'}{inside(row.current)}")
        if row.holds:
            lines.append(f"    holds {question_named(index, row.holds)}{inside(row.holds)}")
        others = [other for other in running if other.tag != row.tag]
        for read in _branch_asking(store, row.current or "", others):
            lines.append(f"    waits {question_named(index, read.identity)} ({_ASKS.match(read.parts['asks'].value).group(1)}){inside(read.identity)}")
    return "\n".join(lines)


def _mark_taken(root: Path, holder: Session, taker: str) -> None:
    """The holder's row with the unit gone and the mark of who took it in its place; its time stays
    its own, so its silence is measured from its own last write."""
    write_row(root, dataclasses.replace(holder, holds=None, taken=holder.holds, taken_by=taker))


def _say_let_go(index: dict, let_go: str | None) -> None:
    if let_go:
        print(f"let go {question_named(index, let_go)} ({owner_of(index, let_go)}), now nobody's")


def owner_of(index: dict, unit: str | None) -> str:
    """The record of the work a unit's question names as its owner, as the store holds it: a
    link's text, its slug added from the link's file where the text is the record's id alone
    (never an id alone, the user, 2026-12-04), or the part as written."""
    entry = index.get(unit or "")
    owner = entry.parts.get("owner") if entry is not None else None
    if owner is None:
        return "no owner"
    linked = re.match(r"\[([^\]]+)\]\(([^)\s]+)\)", owner.value)
    if not linked:
        return owner.value
    text, target = linked.groups()
    slug = re.search(rf"(?:^|/){re.escape(text)}-([^/]+?)\.md$", target)
    return f"{text} {slug.group(1)}" if slug else text


def question_named(index: dict, identity: str | None) -> str:
    """A question by its id and its words, as its entry writes them, where the index holds it:
    never an id alone (the user, 2026-12-04)."""
    entry = index.get(identity or "")
    return f"{identity} {entry.question}" if entry is not None else str(identity)


def session_named(held_row: Session) -> str:
    """A session by its name beside its tag, where it bears one."""
    return f"{held_row.name} {held_row.tag}" if held_row.name else held_row.tag


def _refuse_unless_a_unit(root: Path, index: dict, unit: str) -> None:
    entry = index.get(unit)
    if entry is None:
        from questions import now_called  # noqa: PLC0415  (it imports this module)

        _refuse(f"no entry holds {unit}{now_called(root, unit, index)}")
    if not entry.open:
        _refuse(f"{question_named(index, unit)} is closed, and a closed question is no unit")
    if "owner" not in entry.parts:
        _refuse(f"{question_named(index, unit)} has no owner, so it is no unit: a unit is an open question the record of its work answers")


def _refuse(reason: str) -> None:
    from questions import Refused  # noqa: PLC0415

    raise Refused(reason)


def tag_of(identity: str) -> str:
    """A host's session id as a session tag: the characters a row holds, no others."""
    tag = re.sub(r"[^\w.-]", "-", identity.strip())
    if not tag:
        from questions import Refused  # noqa: PLC0415

        raise Refused("the hook's input names no session")
    return tag if tag[0].isalnum() else f"s{tag}"


def memory(root: Path, tag: str) -> Path:
    """Where the fingerprint of a session's last window is kept: outside the tree, so it never
    churns the store, keyed by tree and session. Its time is the session's sign of life."""
    tree = hashlib.sha256(str(root.resolve()).encode()).hexdigest()[:16]
    return Path(WINDOW_MEMORY or Path(tempfile.gettempdir()) / "questions-windows") / tree / tag


def forget_window(root: Path, tag: str) -> None:
    """At a start or a compaction the last window is gone from the conversation, so the next is
    drawn, changed or not. The memory is emptied rather than removed: its time is the session's sign
    of life."""
    seen_file = memory(root, tag)
    if seen_file.is_file():
        seen_file.write_text("", encoding="utf-8")


# --- the row and the store's moves --------------------------------------------------------------


def moved(held_row: Session, position: str | None, now: datetime) -> Session | None:
    """The session's row after an `at`: the old position joins the recent ones, at most four. An
    `at` that leaves a running session where it stood leaves its row as it was, so the committed
    file does not move with every turn; the window memory says the session is alive."""
    if position is None:
        return None
    if held_row.running and position == held_row.current:
        return held_row
    recent = [held_row.current] if held_row.current and held_row.current != position else []
    recent += [identity for identity in held_row.recent if identity != position and identity not in recent]
    return dataclasses.replace(held_row, running=True, wrote=minute(now), current=position, recent=recent[:4])


def records(root: Path) -> list[str]:
    """Every file the id migration reads for the old ids a row names: each session's file, wherever it stands,
    and the single file of a store from before."""
    named = []
    for folder_name in (ROWS, FORMER_ROWS):
        rows_folder = root / folder_name
        if rows_folder.is_dir():
            named += [
                f"{folder_name}/{path.name}"
                for path in sorted(rows_folder.iterdir())
                if path.is_file() and not path.name.startswith(".")
            ]
    if (root / SINGLE_FILE).is_file():
        named.append(SINGLE_FILE)
    return named


# --- the roles ----------------------------------------------------------------------------------

# The tree's own rules, beside its entry file, which hold the table of its roles where it has any.
LOCAL_RULES = "local.rules.md"
_ROLES_HEAD = ["role", "session", "zone"]
# What the session cell of a role no session holds says.
_NO_SESSION = "—"
_DASHES = re.compile(r"^:?-+:?$")


@dataclass(frozen=True)
class RolesTable:
    """The roles of a tree, each with the session its row names, or `None` where none holds it;
    and what is wrong with the table, each fault with its line. A row that is wrong is still read
    for its role; a file that cannot be read holds no role and one fault."""

    held: dict[str, str | None]
    faults: list[tuple[int | None, str]]

    @property
    def readable(self) -> bool:
        return bool(self.held) or not self.faults


def roles(root: Path) -> RolesTable | None:
    """The table of the tree's roles, or `None` where its local rules hold none. A rule's number
    and title are each tree's own, so the table is found by its header alone, outside a fenced
    block; the first line that is not a row ends it (docs/architecture.md: "Question store"). A
    fault is returned and never raised: a call reads the table after its write too."""
    path = root / LOCAL_RULES
    if not path.is_file():
        return None
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except UnicodeDecodeError:
        return RolesTable({}, [(None, "is not UTF-8, so the table of roles cannot be read")])
    except OSError as error:
        return RolesTable({}, [(None, f"cannot be read for the table of roles: {error}")])
    heads = [at for at, cells in _table_rows(lines) if cells == _ROLES_HEAD]
    if not heads:
        return None
    held: dict[str, str | None] = {}
    faults: list[tuple[int | None, str]] = [
        (at, f"holds a second table of roles, the first at line {heads[0]}") for at in heads[1:]
    ]
    for at, cells in _under_head(lines, heads[0]):
        role, session = (cells + ["", ""])[:2]
        if len(cells) != len(_ROLES_HEAD):
            faults.append((at, f"the row of {role or 'a role'} has {len(cells)} cells, not {len(_ROLES_HEAD)}"))
        elif not role:
            faults.append((at, "a row of the table of roles names no role"))
        elif role in held:
            faults.append((at, f"the role {role} stands on two rows"))
        elif role == "none":
            faults.append((at, "a role is called `none`, and `none` says that a question has no role"))
        elif not session:
            faults.append((at, f"the row of {role} names no session; `{_NO_SESSION}` where none holds it"))
        if role and role != "none":
            held.setdefault(role, None if session in ("", _NO_SESSION) else session)
    return RolesTable(held, sorted(faults, key=lambda fault: fault[0] or 0))


def _table_rows(lines: list[str]) -> list[tuple[int, list[str]]]:
    """Every line outside a fenced block that is a table's row, with its number and its cells. An
    escaped bar ends no cell."""
    from questions import _CELL_END, _FENCE  # noqa: PLC0415

    rows_found = []
    fenced = False
    for at, line in enumerate(lines, 1):
        if _FENCE.match(line):
            fenced = not fenced
        elif not fenced and line.strip().startswith("|"):
            cells = _CELL_END.split(line.strip()[1:])
            if not cells[-1].strip():
                cells.pop()
            rows_found.append((at, [cell.strip().replace("\\|", "|") for cell in cells]))
    return rows_found


def _under_head(lines: list[str], head: int) -> list[tuple[int, list[str]]]:
    """The rows standing unbroken under a header, the line of dashes below it aside, up to the
    next header."""
    found = []
    for at, cells in _table_rows(lines):
        if at <= head:
            continue
        if at != head + 1 + len(found) or cells == _ROLES_HEAD:
            break
        found.append((at, cells))
    if found and found[0][1] and all(_DASHES.match(cell) for cell in found[0][1]):
        found = found[1:]
    return found


# --- the check ----------------------------------------------------------------------------------


def check(root: Path, index: dict) -> tuple[list, list, list]:
    """Every row against its form, and against the store: a position naming no entry is a
    diagnostic; a running session whose question closed under it is a finding, shown in that
    session's next window. A silent session is no finding — the next wake ends it, or it bears a
    name and sleeps. One name borne
    by two rows is a diagnostic, and so is each fault of the table of roles.
    TODO q-jz3mlm: a named row the table of roles does not name is reported too, read by `roles`."""
    from questions import Diagnostic, Finding  # noqa: PLC0415

    sessions, problems, unreadable = rows(root)
    problems += [
        Diagnostic(held_row.record, held_row.line, f"{held_row.tag} stands at {identity}, which no entry holds")
        for held_row in sessions
        for identity in ([held_row.current] if held_row.current else []) + held_row.recent + [unit for unit in (held_row.holds, held_row.taken) if unit]
        if identity not in index
    ]
    problems += [
        Diagnostic(held_row.record, held_row.line, f"{held_row.tag} bears {held_row.name}, which {', '.join(others)} bears too")
        for held_row in sessions
        if held_row.name and (others := [other.tag for other in sessions if other.name == held_row.name and other.tag != held_row.tag])
    ]
    table = roles(root)
    problems += [Diagnostic(LOCAL_RULES, line, fault) for line, fault in (table.faults if table else [])]
    findings = [
        Finding(held_row.record, held_row.line, f"{held_row.tag} stands at {question_named(index, held_row.current)}, which is closed")
        for held_row in sessions
        if held_row.running and (standing := index.get(held_row.current or "")) is not None and not standing.open
    ]
    findings += _held_findings([held_row for held_row in sessions if held_row.running and held_row.holds], index, Finding)
    return problems, findings, unreadable


def _held_findings(holding: list[Session], index: dict, finding: type) -> list:
    """A running session holding a unit whose question closed, which holds it no longer; and one
    unit held by two running sessions. Each writes its own row and nothing locks a hold, so the
    check is what shows two sessions that took one unit at once."""
    closed = [
        finding(held_row.record, held_row.line, f"{held_row.tag} holds {question_named(index, held_row.holds)}, which is closed")
        for held_row in holding
        if (unit := index.get(held_row.holds)) is not None and not unit.open
    ]
    twice = [
        finding(held_row.record, held_row.line, f"{held_row.tag} holds {question_named(index, held_row.holds)}, which {', '.join(others)} holds too")
        for held_row in holding
        if (others := [session_named(other) for other in holding if other.holds == held_row.holds and other.tag != held_row.tag])
    ]
    return closed + twice


def _index(root: Path) -> dict:
    """The store's entry index, for the check and for the questions a call names; a tree with no
    store has an empty one."""
    from questions import STORE, read_store  # noqa: PLC0415

    return read_store(root).index if (root / STORE).is_dir() else {}


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:], Path.cwd()))
