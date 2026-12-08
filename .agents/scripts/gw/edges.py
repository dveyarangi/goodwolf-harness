# Mechanism: edge
"""Whether each live edge record, and each extension's conformance to it, keep the edge format's shape.

    uv run --offline --no-project python .agents/scripts/gw/edges.py --check

The shape is the edge format shelf's, `.agents/skills/edge/EDGE-FORMAT.md`: a record's title and
status, its sections and their order, a validator on every invariant, and every `## Conformance`
section under `docs/` that links a record answering every check the record's `Extending` names. This script rules on form alone. Whether a promise is true, whether an
observation was really made, whether a check is the right one, are judgments it never makes.

A tree with no `docs/edge/` has no records, and that is clean. The script writes nothing; its exit
status is the verdict and its JSON is for the person reading a failure.
"""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

EDGES = "docs/edge"
STATUSES = ("Stub", "Normative", "Normative (tentative)")
DOCS = "docs"
SECTIONS = ("Contract", "Invariants", "Extending", "Concerns", "Roadmap")
REQUIRED = ("Contract", "Invariants", "Concerns", "Roadmap")
RESULTS = ("observed", "documented", "unobserved", "absent")
UNGUARDED = "⚠ unguarded"
_USAGE = "usage: edges.py --check"
_TITLE = re.compile(r"^# Edge — (\S.*)$")
# An extension's own document answers an edge's checks under a heading that links the record.
_CONFORMANCE = re.compile(r"^## Conformance — \[[^\]]*\]\(([^)#\s]+)(?:#[^)]*)?\)\s*$")
_STATUS = re.compile(r"^- \*\*Status:\*\* (.*)$")
_CHECK = re.compile(r"^\d+\. \*\*([^*]+)\*\* — \S")
_NUMBERED = re.compile(r"^\d+\. ")
_RESULT = re.compile(r"^- \*\*([^*]+)\*\* — (.*)$")
_VALIDATED = re.compile(r"\*validated by:\*\s*(.*)$")
_LIVE = re.compile(r"^live — \*\*([^*]+)\*\*")
_CODE = re.compile(r"`([^`]+)`")
_DATE = re.compile(r"^observed \d{4}-\d{2}-\d{2}\b")


@dataclass(frozen=True)
class Section:
    title: str
    line: int
    body: list[tuple[int, str]] = field(default_factory=list)


@dataclass(frozen=True)
class Read:
    """One file read into its title line, its `## ` sections, and the lines before the first."""

    record: str
    title: str
    preamble: list[tuple[int, str]]
    sections: list[Section]

    def section(self, name: str) -> Section | None:
        return next((found for found in self.sections if found.title == name), None)

    def as_record(self) -> dict:
        return {"record": self.record, "sections": [found.title for found in self.sections]}


@dataclass(frozen=True)
class Diagnostic:
    record: str
    line: int | None
    problem: str

    def as_record(self) -> dict:
        return {"record": self.record, "line": self.line, "problem": self.problem}


@dataclass(frozen=True)
class Skipped:
    """A file the check could not read. Reported, never dropped: a narrowed scan is not a pass."""

    record: str
    why: str

    def as_record(self) -> dict:
        return {"record": self.record, "why": self.why}


@dataclass(frozen=True)
class Checked:
    records: list[Read]
    diagnostics: list[Diagnostic]
    skipped: list[Skipped]

    def as_record(self) -> dict:
        return {
            "records": [read.as_record() for read in self.records],
            "diagnostics": [note.as_record() for note in self.diagnostics],
            "skipped": [passed_over.as_record() for passed_over in self.skipped],
        }


def main(argv: list[str], root: Path) -> int:
    if argv != ["--check"]:
        print(_USAGE)
        return 2
    checked = check(root)
    print(json.dumps(checked.as_record(), indent=2, ensure_ascii=False))
    return 1 if checked.diagnostics or checked.skipped else 0


def check(root: Path) -> Checked:
    """Every record under `docs/edge/` against the format, and every conformance section under
    `docs/` against the record it links. The folder's own `README.md` is its page and never a
    record: a record is named by its edge."""
    edges = root / EDGES
    records: list[Read] = []
    diagnostics: list[Diagnostic] = []
    skipped: list[Skipped] = []
    if not edges.is_dir():
        return Checked(records, diagnostics, skipped)
    for path in sorted(edges.glob("*.md")):
        if path.name.lower() == "readme.md":
            continue
        read = _read(root, path)
        if isinstance(read, Skipped):
            skipped.append(read)
            continue
        records.append(read)
        diagnostics += _record_problems(root, read)
    for directory in sorted(found for found in edges.iterdir() if found.is_dir()):
        name = f"{EDGES}/{directory.name}/"
        diagnostics.append(Diagnostic(name, None, "a folder beside the records: what an extension brings stands in its own document"))
    by_path = {(root / read.record).resolve(): read for read in records}
    diagnostics += _conformance_problems(root, by_path, skipped)
    return Checked(records, diagnostics, skipped)


# --- reading ------------------------------------------------------------------------------------


def _read(root: Path, path: Path) -> Read | Skipped:
    name = path.relative_to(root).as_posix()
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError) as error:
        return Skipped(name, str(error))
    title = lines[0] if lines else ""
    preamble: list[tuple[int, str]] = []
    sections: list[Section] = []
    fenced = False
    for number, line in enumerate(lines[1:], start=2):
        if line.startswith("```"):
            fenced = not fenced
        if not fenced and line.startswith("## "):
            sections.append(Section(line[3:].strip(), number))
        elif sections:
            sections[-1].body.append((number, line))
        else:
            preamble.append((number, line))
    return Read(name, title, preamble, sections)


def _checks(read: Read) -> list[str]:
    """The names of the checks the record's `Extending` lists, in its order."""
    extending = read.section("Extending")
    if extending is None:
        return []
    return [found.group(1).strip() for _, line in extending.body if (found := _CHECK.match(line))]


def _bullets(section: Section) -> list[tuple[int, str]]:
    """Top-level bullets, each with its continuation lines joined."""
    joined: list[tuple[int, str]] = []
    for number, line in section.body:
        if line.startswith("- "):
            joined.append((number, line))
        elif joined and line.startswith("  ") and line.strip():
            joined[-1] = (joined[-1][0], f"{joined[-1][1]} {line.strip()}")
    return joined


# --- the record ---------------------------------------------------------------------------------


def _record_problems(root: Path, read: Read) -> list[Diagnostic]:
    problems: list[Diagnostic] = []
    if not _TITLE.match(read.title):
        problems.append(Diagnostic(read.record, 1, "the title is not `# Edge — <Name>`"))
    status = _status(read)
    if status is None:
        problems.append(Diagnostic(read.record, None, "no `- **Status:**` line before the first section"))
    elif status not in STATUSES:
        problems.append(Diagnostic(read.record, None, f"Status `{status}` is not one of {', '.join(STATUSES)}"))
    problems += _section_problems(read)
    problems += _extending_problems(read)
    problems += _invariant_problems(root, read, status)
    return problems


def _extending_problems(read: Read) -> list[Diagnostic]:
    """A numbered line `_checks` cannot read would drop out of every conformance's count unseen."""
    extending = read.section("Extending")
    if extending is None:
        return []
    return [
        Diagnostic(read.record, number, "a numbered line not in the check form `1. **<check>** — <what it observes>`")
        for number, line in extending.body
        if _NUMBERED.match(line) and not _CHECK.match(line)
    ]


def _status(read: Read) -> str | None:
    for _, line in read.preamble:
        if found := _STATUS.match(line):
            return found.group(1).strip()
    return None


def _section_problems(read: Read) -> list[Diagnostic]:
    problems: list[Diagnostic] = []
    titles = [found.title for found in read.sections]
    for found in read.sections:
        if found.title not in SECTIONS:
            problems.append(Diagnostic(read.record, found.line, f"`## {found.title}` is not a section of the format"))
    for name in REQUIRED:
        if name not in titles:
            problems.append(Diagnostic(read.record, None, f"no `## {name}` section"))
    known = [title for title in titles if title in SECTIONS]
    if known != sorted(known, key=SECTIONS.index):
        problems.append(Diagnostic(read.record, None, f"sections out of order: {', '.join(known)}"))
    return problems


def _invariant_problems(root: Path, read: Read, status: str | None) -> list[Diagnostic]:
    invariants = read.section("Invariants")
    if invariants is None:
        return []
    problems: list[Diagnostic] = []
    checks = _checks(read)
    for number, bullet in _bullets(invariants):
        if UNGUARDED in bullet:
            # A tentative record is held to the same standard; only a Stub may promise unguarded.
            if status is not None and status.startswith("Normative"):
                problems.append(Diagnostic(read.record, number, f"a promise marked unguarded in a {status} record"))
            continue
        validated = _VALIDATED.search(bullet)
        if validated is None:
            problems.append(Diagnostic(read.record, number, "a promise naming no validator and not marked unguarded"))
            continue
        validator = validated.group(1).strip()
        live = _LIVE.match(validator)
        if live:
            if live.group(1).strip() not in checks:
                problems.append(Diagnostic(read.record, number, f"live check `{live.group(1)}` is not a check of `## Extending`"))
            continue
        path = _CODE.match(validator)
        if path is None:
            problems.append(Diagnostic(read.record, number, "a validator neither a backticked path nor `live —` a check"))
        elif not (root / path.group(1)).exists():
            problems.append(Diagnostic(read.record, number, f"validator `{path.group(1)}` does not exist"))
    return problems


# --- an extension's conformance -----------------------------------------------------------------


def _conformance_problems(root: Path, records: dict[Path, Read], skipped: list[Skipped]) -> list[Diagnostic]:
    """Each `## Conformance — [<edge>](<record>)` section of a document under `docs/`, outside
    the records themselves, against the checks of the record it links."""
    problems: list[Diagnostic] = []
    docs = root / DOCS
    if not docs.is_dir():
        return problems
    for path in sorted(docs.rglob("*.md")):
        if path.resolve() in records:
            continue
        try:
            raw = path.read_bytes()
        except OSError as error:
            skipped.append(Skipped(path.relative_to(root).as_posix(), str(error)))
            continue
        if b"## Conformance" not in raw:
            continue
        read = _read(root, path)
        if isinstance(read, Skipped):
            skipped.append(read)
            continue
        for found in read.sections:
            heading = _CONFORMANCE.match(f"## {found.title}")
            if heading is None:
                if found.title.startswith("Conformance"):
                    problems.append(Diagnostic(read.record, found.line, "a conformance heading not `## Conformance — [<edge>](<its record>)`"))
                continue
            target = (path.parent / heading.group(1)).resolve()
            record = records.get(target)
            if record is None:
                problems.append(Diagnostic(read.record, found.line, f"`{heading.group(1)}` is not an edge record"))
                continue
            if record.section("Extending") is None:
                problems.append(Diagnostic(read.record, found.line, f"`{record.record}` has no `## Extending` to answer"))
                continue
            problems += _answers(read.record, found, _checks(record))
    return problems


def _answers(name: str, conformance: Section, checks: list[str]) -> list[Diagnostic]:
    problems: list[Diagnostic] = []
    answered: list[str] = []
    for number, bullet in _bullets(conformance):
        found = _RESULT.match(bullet)
        if found is None:
            problems.append(Diagnostic(name, number, "a conformance bullet not `- **<check>** — <result>`"))
            continue
        check, result = found.group(1).strip(), found.group(2).strip()
        if check in answered:
            problems.append(Diagnostic(name, number, f"check `{check}` answered twice"))
        answered.append(check)
        if check not in checks:
            problems.append(Diagnostic(name, number, f"`{check}` is not a check of the record's `## Extending`"))
        word = re.split(r"[\s,;:.]", result, maxsplit=1)[0]
        if word not in RESULTS:
            problems.append(Diagnostic(name, number, f"the result opens with `{word}`, not one of {', '.join(RESULTS)}"))
        elif word == "observed" and not _DATE.match(result):
            problems.append(Diagnostic(name, number, "an observation without its date, `observed YYYY-MM-DD`"))
    for check in checks:
        if check not in answered:
            problems.append(Diagnostic(name, conformance.line, f"check `{check}` of the record's `## Extending` has no result"))
    return problems


if __name__ == "__main__":
    # A Windows console or pipe defaults to a code page that holds few characters: a title or a
    # document in another script, printed as-is, would end the run with nothing shown.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    # The tree this script sits in; anything that imports it names its tree itself.
    sys.exit(main(sys.argv[1:], Path(__file__).resolve().parents[3]))
