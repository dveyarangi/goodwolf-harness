# Mechanism: delivery
"""The judge's passes over one record, and the breaker that stops them.

    uv run --offline --no-project python .agents/scripts/gw/passes.py <record>
    uv run --offline --no-project python .agents/scripts/gw/passes.py <record> --blocks '<what>' [--kin <pass>]
    uv run --offline --no-project python .agents/scripts/gw/passes.py <record> --clear
    uv run --offline --no-project python .agents/scripts/gw/passes.py <record> --decided '<who: what>'
    uv run --offline --no-project python .agents/scripts/gw/passes.py <rfc> --build

The record is a live RFC; for landed work its live ticket, or the evidence of the question it
answers. Alone, the call says whether another judge may start. `--blocks` and `--clear` write what a
pass found, `--kin` naming the earlier pass whose finding this one is kin to; `--decided` writes the
person's decision. `--build` says whether an RFC may be built.

The breaker trips on the third blocking pass since the person's last decision, or on one kin to a pass
since then. Tripped, no judge may start and no pass is written, until a decision is. In a question's
evidence, which several pieces of work share, a clear pass closes its work and the next is counted
from it. An RFC is built where its last line is a clear pass, and neither its text nor an answer to the
questions its ticket answers, and those under them, has changed since that line was written; one no
judge read is built too, since whether the work called for a judge is nothing a record shows. Either
way the call names what was decided since under any question the plan or its ticket links, for the
builder to read; a name refuses nothing.

Each line stands whole under *Judge's passes*. `tickets.py --check` holds the lines to their form and
finds a pass written by hand after a trip, until a decision follows it. Exit: 0 allowed, 1 refused, 2
no such call.
"""

from __future__ import annotations

import argparse
import hashlib
import posixpath
import re
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import questions  # noqa: E402  (path set above)
from docs_corpus import QUESTION_ID  # noqa: E402  (path set above)

RFCS = "docs/rfc"
TICKETS = "docs/tickets"
EVIDENCE = "docs/questions/evidence"
SECTION = "Judge's passes"
# TODO q-jmphl2: one limit whoever calls; the caller's archetype is not read.
LIMIT = 3
_HEADING = re.compile(r"^## ")
_LINE = re.compile(
    r"^- (?P<day>\d{4}-\d\d-\d\d) · (?:"
    r"pass (?P<number>\d+) · (?:(?P<blocks>blocking)(?:, kin to (?P<kin>\d+))? — \S.*"
    r"|nothing blocking(?: · text (?P<text>[0-9a-f]{8}) · answers (?P<answers>[0-9a-f]{8}))?)"
    r"|decided — \S.*)$"
)
# The folder a closed ticket or plan is moved to, in a link to it.
_CLOSED = re.compile(r"(\]\((?:\./|(?:\.\./)+(?:tickets|rfc)/)?)done/(?=[^()/\s]+\))")
_WRITTEN = re.compile(r"^\*\*(?:Authored|Last amended):\*\* (\d{4}-\d\d-\d\d)", re.MULTILINE)
_DAY = re.compile(r"\b\d{4}-\d\d-\d\d\b")
_LINK = re.compile(r"\]\([^)]*\)")
_ANSWERS = re.compile(r"^- \*\*Answers:\*\*(.*(?:\n[ \t]+\S.*)*)", re.MULTILINE)


class Refused(Exception):
    """A call that writes nothing, and why."""


@dataclass(frozen=True)
class Line:
    """One line of the section: a pass, or the person's decision, which has no number."""

    day: str
    number: int | None = None
    blocks: bool = False
    kin: int | None = None
    text: str | None = None
    answers: str | None = None


@dataclass(frozen=True)
class Problem:
    record: str
    line: int
    problem: str
    # A pass made after a trip: what happened stands, and the person's decision answers it.
    past_trip: bool = False


def main(argv: list[str], root: Path, today: date) -> int:
    said = _calls().parse_args(argv)
    try:
        record = _record(root, said.record)
        if said.build and posixpath.dirname(record) != RFCS:
            raise ValueError(f"only an RFC is built from: {record}")
        if said.kin is not None and said.blocks is None:
            raise ValueError("--kin names what a blocking finding is kin to: give it with --blocks")
    except ValueError as wrong:
        print(wrong, file=sys.stderr)
        return 2
    try:
        print(_answered(root, record, said, today))
    except Refused as refused:
        print(f"refused: {refused}", file=sys.stderr)
        return 1
    return 0


def _answered(root: Path, record: str, said: argparse.Namespace, today: date) -> str:
    path = root / record
    try:
        text = path.read_bytes().decode("utf-8")
    except UnicodeDecodeError as unread:
        raise Refused(f"{record} is not UTF-8: {unread}") from unread
    lines, problems = _passes(record, text)
    for found in problems:
        if said.decided is None or not found.past_trip:
            raise Refused(f"{record}:{found.line} {found.problem}")
    if said.build:
        since = _decided_since(root, record, text, lines)
        try:
            return _build(root, record, text, lines) + since
        except Refused as refused:
            raise Refused(f"{refused}{since}") from refused
    if said.decided is not None:
        return _write(path, text, f"decided — {_worded(said.decided)}", today)
    counted = _counted(record, lines)
    _refuse_tripped(counted)
    if said.blocks is None and not said.clear:
        return f"a judge may start: {sum(line.blocks for line in counted)} of {LIMIT} blocking passes"
    number = len(counted) + 1
    if said.clear:
        over = ""
        if posixpath.dirname(record) == RFCS:
            over = f" · text {fingerprint(text)} · answers {_digest(_answers(root, record))}"
        return _write(path, text, f"pass {number} · nothing blocking{over}", today)
    if said.kin is not None and not _blocking(counted, said.kin):
        raise Refused(f"no blocking pass {said.kin} among those this one is counted with")
    kin = f", kin to {said.kin}" if said.kin is not None else ""
    return _write(path, text, f"pass {number} · blocking{kin} — {_worded(said.blocks)}", today)


def _refuse_tripped(counted: list[Line]) -> None:
    if _tripped(counted):
        raise Refused(
            "the breaker is tripped: the plan lacks a decision. Take it to the person at /align, and "
            "write their answer with --decided"
        )


def _tripped(counted: list[Line]) -> bool:
    blocking = [line for line in counted if line.blocks]
    return len(blocking) >= LIMIT or any(line.kin is not None for line in blocking)


def _counted(record: str, lines: list[Line]) -> list[Line]:
    """The passes the next one is counted and compared with."""
    closes = posixpath.dirname(record) == EVIDENCE
    ends = [at for at, line in enumerate(lines) if line.number is None or (closes and not line.blocks)]
    return lines[ends[-1] + 1 :] if ends else lines


# --- building -----------------------------------------------------------------------------------


def _build(root: Path, record: str, text: str, lines: list[Line]) -> str:
    if not lines:
        return (
            "no judge read this plan: build it only where the work takes no load-bearing decision and "
            "could break none"
        )
    last = lines[-1]
    _refuse_tripped(_counted(record, lines))
    if last.number is None or last.blocks:
        raise Refused("the last line is no clear pass: have the plan judged as it now stands")
    if last.text != fingerprint(text):
        raise Refused(f"the plan's text changed after pass {last.number}: have it judged again")
    if last.answers != _digest(_answers(root, record)):
        raise Refused(
            f"a question the plan rests on was answered, or its answer changed, after pass {last.number}: "
            "have the plan judged against it"
        )
    return f"build: pass {last.number}, nothing blocking, was recorded over the plan as it stands"


def _decided_since(root: Path, record: str, text: str, lines: list[Line]) -> str:
    """The questions the plan and its ticket link, and those under them, decided since the plan was
    cleared, or since it was last written where no judge cleared it: named, for whoever goes on to
    read, since a link alone does not say that the plan rests on it."""
    cleared = [line.day for line in lines if line.number is not None and not line.blocks]
    written = _WRITTEN.findall(text)
    if not cleared and not written:
        return ""
    since = cleared[-1] if cleared else max(written)
    ticket = root / TICKETS / posixpath.basename(record)
    linked = text + (ticket.read_bytes().decode("utf-8", "replace") if ticket.is_file() else "")
    index = questions.read_store(root).index
    later = [
        f"\n- {identity} {index[identity].question}"
        for identity in sorted(_with_those_under(index, linked) & index.keys())
        if index[identity].kind == "decided"
        and max(_DAY.findall(_LINK.sub("", index[identity].parts["answer"].value)), default="") >= since
    ]
    return f"\ndecided on or since {since}, read each against the plan:{''.join(later)}" if later else ""


def fingerprint(text: str) -> str:
    """What a pass was written over: everything but the passes' own section."""
    lines = _lines(text)
    start, end = _section(lines)
    return _digest(lines[:start] + lines[end:])


def _answers(root: Path, record: str) -> list[str]:
    """What the questions the plan's ticket answers, and those under them, were decided to be."""
    ticket = root / TICKETS / posixpath.basename(record)
    try:
        named = _ANSWERS.search(ticket.read_bytes().decode("utf-8").replace("\r\n", "\n"))
    except (OSError, UnicodeDecodeError):
        named = None
    if named is None:
        raise Refused(f"{TICKETS}/{ticket.name} does not say which questions the plan rests on")
    index = questions.read_store(root).index
    held = _with_those_under(index, named.group(1))
    return [
        f"{identity} {index[identity].parts['answer'].value}"
        for identity in sorted(held & index.keys())
        if index[identity].kind == "decided" and "answer" in index[identity].parts
    ]


def _with_those_under(index: dict[str, questions.Entry], naming: str) -> set[str]:
    held = set(re.findall(QUESTION_ID, naming))
    under = held
    while under:
        under = {
            identity
            for identity, read in index.items()
            if identity not in held and "part of" in read.parts and read.parts["part of"].value in held
        }
        held = held | under
    return held


def _digest(said: list[str]) -> str:
    """Every character counts, save what no one wrote: the line ends of a checkout, the blank end
    the section is set after, and the `done/` a closed record's move adds to links to it."""
    whole = _CLOSED.sub(r"\1", "\n".join(line.removesuffix("\r") for line in said)).rstrip()
    return hashlib.sha256(whole.encode("utf-8")).hexdigest()[:8]


# --- the lines ----------------------------------------------------------------------------------


def check(root: Path, names: list[str]) -> list[Problem]:
    """Every live record's passes against their form and the breaker."""
    problems = []
    for name in sorted(names):
        if _holds_passes(name) and (root / name).is_file():
            problems += _passes(name, (root / name).read_text(encoding="utf-8", errors="replace"))[1]
    return problems


def _passes(record: str, text: str) -> tuple[list[Line], list[Problem]]:
    lines = _lines(text)
    start, end = _section(lines)
    read: list[Line] = []
    problems: list[Problem] = []
    for at, written in enumerate(lines):
        if not start < at < end:
            if _LINE.match(written.strip()):
                problems.append(Problem(record, at + 1, f"a judge's pass outside its one section, `## {SECTION}`"))
            continue
        if not written.strip():
            continue
        line = _line(written.rstrip("\r"))
        if line is None:
            problems.append(Problem(record, at + 1, "a line among the judge's passes is not as passes.py writes it"))
            continue
        problems += _line_problems(record, at + 1, line, _counted(record, read))
        read.append(line)
        if line.number is None:
            problems = [found for found in problems if not found.past_trip]
    return read, problems


def _line(written: str) -> Line | None:
    found = _LINE.match(written)
    if found is None:
        return None
    try:
        date.fromisoformat(found["day"])
    except ValueError:
        return None
    return Line(
        found["day"],
        int(found["number"]) if found["number"] else None,
        found["blocks"] is not None,
        int(found["kin"]) if found["kin"] else None,
        found["text"],
        found["answers"],
    )


def _line_problems(record: str, at: int, line: Line, counted: list[Line]) -> list[Problem]:
    if line.number is None:
        return []
    if _tripped(counted):
        return [Problem(record, at, f"pass {line.number} was made after the breaker tripped", past_trip=True)]
    if line.number != len(counted) + 1:
        return [Problem(record, at, f"pass {line.number} should be pass {len(counted) + 1}")]
    if line.kin is not None and not _blocking(counted, line.kin):
        return [Problem(record, at, f"kin to {line.kin}, which is no blocking pass it is counted with")]
    return []


def _blocking(counted: list[Line], number: int) -> bool:
    return any(line.blocks and line.number == number for line in counted)


def _lines(text: str) -> list[str]:
    """Cut at line feeds alone, so that joining them gives the record back byte for byte."""
    return text.split("\n")


def _section(lines: list[str]) -> tuple[int, int]:
    """Where the section's heading stands and where the next begins; both the text's end where it has
    none."""
    start = next((at for at, line in enumerate(lines) if line.rstrip("\r") == f"## {SECTION}"), len(lines))
    return start, next((at for at in range(start + 1, len(lines)) if _HEADING.match(lines[at])), len(lines))


def _write(path: Path, text: str, said: str, today: date) -> str:
    lines = _lines(text)
    ending = "\r" if lines[0].endswith("\r") else ""
    written = f"- {today.isoformat()} · {said}"
    start, end = _section(lines)
    last = end
    while last and not lines[last - 1].strip():
        last -= 1
    if not lines[last - 1].endswith("\r"):
        lines[last - 1] += ending
    added = [written]
    if start == len(lines):
        added = ["", f"## {SECTION}", "", written]
    elif last - 1 == start:
        added = ["", written]
    rest = lines[last:] or [""]
    path.write_bytes("\n".join(lines[:last] + [line + ending for line in added] + rest).encode("utf-8"))
    return written


def _worded(said: str) -> str:
    worded = " ".join(said.split())
    if not worded:
        raise Refused("the line says nothing")
    return worded


def _record(root: Path, given: str) -> str:
    name = posixpath.normpath(given.replace("\\", "/"))
    if posixpath.dirname(name) == EVIDENCE and not (root / name).is_file():
        raise ValueError(f"{name} does not exist: open it as the question format says, then call again")
    if not _holds_passes(name) or not (root / name).is_file():
        raise ValueError(f"no live RFC, ticket or question's evidence at {given}, read from the tree's root")
    return name


def _holds_passes(name: str) -> bool:
    return posixpath.dirname(name) in (RFCS, TICKETS, EVIDENCE) and name.endswith(".md")


def _calls() -> argparse.ArgumentParser:
    calls = argparse.ArgumentParser(
        prog="passes.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    calls.add_argument("record", help="its path from the tree's root")
    call = calls.add_mutually_exclusive_group()
    call.add_argument("--blocks", metavar="WHAT")
    call.add_argument("--clear", action="store_true")
    call.add_argument("--decided", metavar="WHO: WHAT")
    call.add_argument("--build", action="store_true")
    calls.add_argument("--kin", type=int, metavar="PASS")
    return calls


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:], Path(__file__).resolve().parents[3], date.today()))
