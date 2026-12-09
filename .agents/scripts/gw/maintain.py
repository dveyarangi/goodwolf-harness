# Mechanism: maintain
"""Which mechanisms are due for a re-check, from marks only a maintenance writes.

    uv run --offline --no-project python .agents/scripts/gw/maintain.py --check
    uv run --offline --no-project python .agents/scripts/gw/maintain.py --mark <mechanism> <level> <outcome>
    uv run --offline --no-project python .agents/scripts/gw/maintain.py --landed
    uv run --offline --no-project python .agents/scripts/gw/maintain.py --mark '*' decisions <outcome> <commit> --findings <file>

A record is due when what it depends on moved, and a mechanism has two dependences, so it is
checked at two levels. At `parts` its doc is due when a part it owns moved since its mark — the
rows of its *Install adds, uninstall removes* table, whole files, the doc itself aside; a part it
only relies on is its owner's doc to watch. At `output` its records are due when its own doc,
rules file or skill moved, and its doc and skill when the mechanism shape's did: every
mechanism's doc and skill are the shape's outputs, read against it one mechanism at a time in
that mechanism's own row (the user, 2026-10-11). A due level names the files that moved, so the
re-check reads in the direction the file gives — a shape file against the doc and skill, an own
file against the records. A mark is the fingerprint of what a maintenance checked, written by `--mark` when the
maintenance finishes and by nothing else: no edit to a doc counts as a re-check. It keeps each
file's fingerprint too, so a level falling due names the files that moved, were added or went,
and the re-check reads those (the user, 2026-10-11). A level is marked only against committed
text: a file of its surface that differs from what HEAD holds, staged or not, refuses the mark,
so no mark fingerprints another session's draft (the person, 2026-12-09). Dueness is derived at
every look and never stored. The marks' format is `/maintain`'s, in the format shelf beside its
skill, `MARKS-FORMAT.md`.

The sweep of a pass with no person is marked only with its findings file, committed as it stands,
every finding the pass met standing in it with what became of it — repaired, told, asked, or no
drift and why; one left without refuses the mark (the person, 2026-12-09). Its form is the marks'
shelf's too.

`--check` never fails on a due mechanism — being due is the news, not a defect — only on marks it
cannot read or a surface it cannot fingerprint. In a recipient the built-in mechanisms are
maintained where core is made, so the clock covers the recipient's own mechanisms alone.
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import inject_rules  # noqa: E402  (path set just above)
from docs_corpus import INSTALLED_OPENING, announced, without_code  # noqa: E402
from mechanisms import CORE_OWNED, Declaration, declarations  # noqa: E402

MARKS = "docs/mechanisms/maintenance.md"
# The mechanism whose outputs every mechanism's doc and skill are.
SHAPE = "mechanism-shape"
EVIDENCE = "EVIDENCE.md"
# TODO q-la5n2i: a third dependence — a mechanism's records changed
# enough since its mark — waits for each mechanism to declare where its records live.
LEVELS = ("parts", "output")
NEVER = "never maintained"
DUE = "due"
CURRENT = "current"
WHY_MOVED = {
    "parts": "a part it owns moved since its mark",
    "output": "what governs its records or its instructions moved since its mark",
}
WHY_UNNAMED = "it moved since a mark that named no files"
WHY_BUILT_IN = "a recipient's built-in mechanisms came with core, maintained where core is made"
# How the due pair came out: the record amended to a landed decision, the thing repaired to the
# record, or nothing the record says touched (the user, 2026-10-11).
OUTCOMES = ("amended", "repaired", "nothing to change")
COLUMNS = ("mechanism", "level", "fingerprint", "date", "outcome")
FILE_COLUMNS = ("mechanism", "level", "file", "fingerprint")
_FINGERPRINT = re.compile(r"^[0-9a-f]{64}$")
_USAGE = (
    "usage: maintain.py --check | --mark <mechanism> <level> <outcome> | --landed"
    " | --mark '*' decisions <outcome> <commit> --findings <file>"
)
# The tree-wide mark of a pass with no person: the commit the decisions were last swept through
# (q-3n54ky, decision 2). `*` is no slug a mechanism can take.
SWEEP = ("*", "decisions")
_COMMIT = re.compile(r"^(?:[0-9a-f]{40}|[0-9a-f]{64})$")
_GIVEN_COMMIT = re.compile(r"^[0-9a-f]{4,64}$")
# A sweep's findings file, in the form the marks' shelf gives: what became of each finding.
FINDINGS_FLAG = "--findings"
FINDINGS_HEADING = "# Sweep through "
FINDING_OUTCOMES = ("repaired", "told", "asked", "no drift")
_FINDINGS_HEADING = re.compile(r"^# Sweep through ([0-9a-f]{40}|[0-9a-f]{64})$")
_FINDING_OUTCOME = re.compile(r"^  \*\*outcome\*\*(.*)$")
_OUTCOME_SAID = re.compile(r"^ (.+?)(?: — (.*))?$")
# What an outcome must go on to say, after ` — `.
_SAYS_MORE = {"told": "whom", "asked": "which question", "no drift": "its why"}
# Where decisions land, the homes a sweep reads; this tuple is the only list of them.
# An entry's evidence beside it holds what happened, never a decision, so the sweep reads past it.
DECISION_HOMES = ("docs/questions", ":(exclude)docs/questions/evidence", ":(glob).agents/mechanisms/*/*.rules.md", "local.rules.md", "AGENTS.md")
_CHANGES = {"A": "added", "M": "modified", "D": "deleted", "R": "renamed", "C": "copied", "T": "modified"}


class Refused(Exception):
    """A mark that must not be written. The message says what to settle first."""


class Unreadable(Exception):
    """A surface that cannot be fingerprinted. Guessed around, it would read as current."""


@dataclass(frozen=True)
class Mark:
    """One row of the marks: what a maintenance checked one mechanism's level against, and when."""

    mechanism: str
    level: str
    fingerprint: str
    date: str
    outcome: str
    files: dict[str, str] = field(default_factory=dict)
    """Each file it was checked against and that file's fingerprint; none in a mark written before
    a mark kept its files."""

    @property
    def row(self) -> str:
        return f"| {self.mechanism} | {self.level} | {self.fingerprint} | {self.date} | {self.outcome} |"

    @property
    def file_rows(self) -> list[str]:
        return [f"| {self.mechanism} | {self.level} | {name} | {each} |" for name, each in sorted(self.files.items())]

    def as_record(self) -> dict:
        return dict(zip(COLUMNS, (self.mechanism, self.level, self.fingerprint, self.date, self.outcome)))


@dataclass(frozen=True)
class Standing:
    """Where one mechanism stands at one level: due, current, or never maintained, and why; when
    due, the files that moved, were added or went since its mark."""

    mechanism: str
    level: str
    state: str
    why: str | None
    moved: list[str] = field(default_factory=list)
    added: list[str] = field(default_factory=list)
    gone: list[str] = field(default_factory=list)

    def as_record(self) -> dict:
        changed = {"moved": self.moved, "added": self.added, "gone": self.gone}
        return {
            "mechanism": self.mechanism,
            "level": self.level,
            "state": self.state,
            "why": self.why,
            **{name: files for name, files in changed.items() if files},
        }


@dataclass(frozen=True)
class Checked:
    """What one reading of the marks against the declarations found."""

    standings: list[Standing]
    built_in: list[str]
    """In a recipient, the mechanisms it received with core and does not maintain."""
    undeclared: list[Mark]
    """Rows whose mechanism is no longer declared: dropped at the next mark, so reported, never failed."""
    diagnostics: list[str]

    def as_record(self) -> dict:
        return {
            "mechanisms": [standing.as_record() for standing in self.standings],
            "built in": {"why": WHY_BUILT_IN, "mechanisms": self.built_in},
            "undeclared": [held.as_record() for held in self.undeclared],
            "diagnostics": self.diagnostics,
        }


def main(argv: list[str], root: Path, today: date | None = None) -> int:
    if argv == ["--check"]:
        checked = check(root)
        print(json.dumps(checked.as_record(), indent=2))
        return 1 if checked.diagnostics else 0
    if argv == ["--landed"]:
        report = landed(root)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 1 if report.get("refusals") else 0
    if argv[:1] == ["--mark"] and len(argv) >= 3 and tuple(argv[1:3]) == SWEEP:
        report = mark_sweep(root, argv[3:], today or date.today())
        print(json.dumps(report, indent=2))
        return 1 if report.get("refusals") else 0
    if len(argv) == 4 and argv[0] == "--mark":
        report = mark(root, *argv[1:], today or date.today())
        print(json.dumps(report, indent=2))
        return 1 if report.get("refusals") else 0
    print(_USAGE)
    return 2


def check(root: Path) -> Checked:
    """Every clocked mechanism at every level, with why it stands where it does."""
    declared = declarations(root)
    clocked = _clocked(root, declared)
    held_marks, unreadable_marks = _read_marks(root)
    standings, unreadable_surfaces = _standings(root, declared, clocked, held_marks)
    return Checked(
        standings,
        built_in=[one.slug for one in _built_in(root, declared)],
        undeclared=[held for held in held_marks if held.mechanism not in _slugs(clocked) and _key(held) != SWEEP],
        diagnostics=unreadable_marks + unreadable_surfaces,
    )


def mark(root: Path, mechanism: str, level: str, outcome: str, today: date) -> dict:
    """Write the one row saying `mechanism` was maintained at `level` against what it reads now.
    Anything it cannot stand behind is refused before a byte is written."""
    declared = declarations(root)
    held_marks, unreadable = _read_marks(root)
    try:
        if unreadable:
            raise Refused(f"the marks do not read — {unreadable[0]}; repair them before marking over them")
        marked = _markable(root, declared, mechanism, level, outcome)
        texts = _authored_surface(root, _surface(root, declared, marked, level))
        drafted = uncommitted(root, [*texts, *_read_from(declared, marked, level)])
        if drafted:
            raise Refused(
                f"a file of the surface differs from what HEAD holds — {', '.join(drafted)}; a level is marked "
                "only against committed text: commit it, or leave the level unmarked where the change is another's"
            )
    except (Refused, Unreadable) as refusal:
        return {"refusals": [str(refusal)]}
    written = Mark(mechanism, level, _fingerprint(texts), today.isoformat(), outcome, _file_fingerprints(texts))
    _write_marks(root, _kept(held_marks, _clocked(root, declared), written) + [written])
    return {"marked": written.row}


def _kept(held_marks: list[Mark], clocked: list[Declaration], written: Mark) -> list[Mark]:
    """Every row a new mark leaves standing: not the one it replaces, and none for a mechanism no
    longer declared, which is how such a row leaves."""
    return [
        held for held in held_marks
        if (held.mechanism in _slugs(clocked) or _key(held) == SWEEP) and _key(held) != _key(written)
    ]


def _key(held: Mark) -> tuple[str, str]:
    return held.mechanism, held.level


def _read_from(declared: list[Declaration], mechanism: Declaration, level: str) -> list[str]:
    """What a level's surface is derived from besides its files: the docs whose tables name the
    parts, and the skill directories whose files it lists — at `output` the shape's too. A surface
    read from the working tree loses a part the doc dropped and a file deleted from a skill's
    directory, so these are held to HEAD as well, a directory catching what went from it."""
    readers = [mechanism]
    if level == "output":
        readers += [one for one in declared if one.slug == SHAPE]
    return [
        *(one.doc for one in readers),
        *(Path(named).parent.as_posix() for one in readers for named in one.instructions),
    ]


def uncommitted(root: Path, names: list[str]) -> list[str]:
    """Each file under `names` — a file or a directory — whose text differs from what HEAD holds:
    changed or deleted, staged or not, untracked or ignored, in Git's words. No optional lock: a
    status that refreshed the index would hold it against another session's commit."""
    if not names:
        return []
    status = subprocess.run(
        ["git", "--no-optional-locks", "-c", "core.quotepath=off", "status", "--porcelain", "-z", "--no-renames",
         "--untracked-files=all", "--ignored=matching", "--", *(f":(literal){name}" for name in names)],
        cwd=root, capture_output=True, encoding="utf-8",
    )
    if status.returncode != 0:
        raise Refused(f"what HEAD holds cannot be read — {status.stderr.strip() or 'git status failed'}")
    return sorted({entry[3:] for entry in status.stdout.split("\0") if entry})


def _held_by(root: Path, commit: str, name: str) -> bool:
    return subprocess.run(["git", "cat-file", "-e", f"{commit}:{name}"], cwd=root, capture_output=True).returncode == 0


def _standings(
    root: Path, declared: list[Declaration], clocked: list[Declaration], held_marks: list[Mark]
) -> tuple[list[Standing], list[str]]:
    """Where each clocked mechanism stands at each level, and each surface that could not be read
    — said once, though every mechanism's `rules` shares one."""
    marks = {(held.mechanism, held.level): held for held in held_marks}
    standings: list[Standing] = []
    unreadable: list[str] = []
    for mechanism in clocked:
        for level in LEVELS:
            try:
                texts = _authored_surface(root, _surface(root, declared, mechanism, level))
            except Unreadable as reason:
                unreadable.append(str(reason))
                continue
            standings.append(_standing(mechanism.slug, level, marks.get((mechanism.slug, level)), texts))
    return standings, list(dict.fromkeys(unreadable))


def _slugs(mechanisms: list[Declaration]) -> set[str]:
    return {one.slug for one in mechanisms}


def _markable(root: Path, declared: list[Declaration], mechanism: str, level: str, outcome: str) -> Declaration:
    if level not in LEVELS:
        raise Refused(
            f"{level} is not a level; a mark is at {' or '.join(LEVELS)}, and only `*` at `decisions`, "
            "with the commit swept through"
        )
    if outcome not in OUTCOMES:
        raise Refused(f"{outcome} is not an outcome; a maintenance ends {' or '.join(OUTCOMES)}")
    if mechanism in _slugs(_built_in(root, declared)):
        raise Refused(f"{mechanism} came with core and is maintained where core is made")
    clocked = {one.slug: one for one in _clocked(root, declared)}
    if mechanism not in clocked:
        if mechanism in _slugs(declared):
            raise Refused(f"{mechanism} names no owner; its declaration says `owner` `core` or `local` before it is maintained")
        raise Refused(f"{mechanism} is not a declared mechanism")
    return clocked[mechanism]


def _standing(mechanism: str, level: str, held: Mark | None, texts: dict[str, str]) -> Standing:
    """The whole surface's fingerprint alone decides current or due, so a mark written before marks
    kept their files reads as it always did; the files kept say what changed."""
    if held is None:
        return Standing(mechanism, level, NEVER, "no mark")
    if held.fingerprint == _fingerprint(texts):
        return Standing(mechanism, level, CURRENT, None)
    if not held.files:
        return Standing(mechanism, level, DUE, WHY_UNNAMED)
    now = _file_fingerprints(texts)
    return Standing(
        mechanism,
        level,
        DUE,
        WHY_MOVED[level],
        moved=sorted(name for name in now.keys() & held.files.keys() if now[name] != held.files[name]),
        added=sorted(now.keys() - held.files.keys()),
        gone=sorted(held.files.keys() - now.keys()),
    )


def _clocked(root: Path, declared: list[Declaration]) -> list[Declaration]:
    """The mechanisms this tree maintains: all of them where core is made, and in a recipient its
    local ones, which it made; those that came with core are maintained where core is."""
    return [one for one in declared if one.local] if _received_core(root) else declared


def _built_in(root: Path, declared: list[Declaration]) -> list[Declaration]:
    """In a recipient, the mechanisms that came with core: those whose declarations say so. One
    that names no owner is neither core's nor the tree's until it says which, and the shape
    check says so."""
    return [one for one in declared if one.owner == CORE_OWNED] if _received_core(root) else []


def _received_core(root: Path) -> bool:
    return announced(root) is not None


# --- what a level is checked against ----------------------------------------------------------


def _surface(root: Path, declared: list[Declaration], mechanism: Declaration, level: str) -> list[str]:
    """The files a level is checked against: at `parts`, every part the mechanism owns but its
    doc, the record side of that pair; at `output`, what governs its records joined with what
    governs its doc and skill — the mechanism shape's own surface, read here one mechanism at a
    time rather than in a row of the shape's."""
    if level == "parts":
        return sorted(_owned_parts(root, mechanism))
    shape = next((one for one in declared if one.slug == SHAPE), None)
    if shape is None:
        raise Unreadable(f"no {SHAPE} is declared, so what every mechanism's doc is written to has no home to read")
    return sorted({*_governing(root, mechanism), *_governing(root, shape)})


def _governing(root: Path, mechanism: Declaration) -> list[str]:
    """What a mechanism's records are written to: its doc, its rules file and its skill."""
    rules = [mechanism.rules] if mechanism.rules else []
    return [mechanism.doc, *rules, *_skill_files(root, mechanism)]


def _owned_parts(root: Path, mechanism: Declaration) -> list[str]:
    """The files the doc says the mechanism is made of, each a whole file: an owned part is never
    a line in another's file, and a directory would hide what moved inside it."""
    owned = []
    for part in mechanism.parts:
        if part.where == mechanism.doc:
            continue
        if (root / part.where).is_dir():
            raise Unreadable(f"{mechanism.slug}'s part {part.where} is a directory, not a file")
        owned.append(part.where)
    return owned


def _skill_files(root: Path, mechanism: Declaration) -> list[str]:
    """Every file beside each instruction file — its format shelf among them, where a record's
    format is declared. Evidence is story and governs nothing, so an `EVIDENCE.md` a skill still
    carries from before its mechanism was declared is left out, as R2 *a mechanism is compared
    against what governs it* leaves out evidence."""
    if not mechanism.instructions:
        raise Unreadable(f"{mechanism.slug} declares no instruction file")
    files = []
    for named in mechanism.instructions:
        if not (root / named).is_file():
            raise Unreadable(f"{mechanism.slug}'s instruction file {named} does not resolve")
        skill = (root / named).parent
        files += [
            path.relative_to(root).as_posix()
            for path in skill.rglob("*")
            if path.is_file() and path.name != EVIDENCE
        ]
    return files


def _authored_surface(root: Path, surface: list[str]) -> dict[str, str]:
    """Each file of a surface as its author wrote it, in the surface's order."""
    return {name: _authored(name, _text(root, name)) for name in surface}


def _fingerprint(texts: dict[str, str]) -> str:
    """What a surface says, independent of the line endings a checkout gives it and of the rules
    other mechanisms installed into it."""
    digest = hashlib.sha256()
    for name, text in texts.items():
        digest.update(name.encode("utf-8") + b"\0" + text.encode("utf-8") + b"\0")
    return digest.hexdigest()


def _file_fingerprints(texts: dict[str, str]) -> dict[str, str]:
    """What each file of a surface says, read as the whole surface's fingerprint reads it."""
    return {name: hashlib.sha256(text.encode("utf-8")).hexdigest() for name, text in texts.items()}


def _text(root: Path, name: str) -> str:
    try:
        return (root / name).read_bytes().decode("utf-8")
    except FileNotFoundError:
        raise Unreadable(f"{name} does not resolve") from None
    except UnicodeDecodeError:
        raise Unreadable(f"{name} is not UTF-8") from None


def _authored(name: str, text: str) -> str:
    """A file as its own author wrote it: LF line endings, and every installed block taken back out
    by the installer's own inverse, so installing or retracting a rule moves nothing. A block is
    policed as injection drift, not as content (R2 *a mechanism is compared against what governs
    it*); one the inverse refuses was edited by hand, and `inject_rules.py --check` reports the
    same block as drift. The installer writes into markdown alone, so a script or a test among a
    mechanism's parts is read as written: the tag in its text is its own words."""
    text = text.replace("\r\n", "\n")
    if not name.endswith(".md"):
        return text
    for slug in dict.fromkeys(INSTALLED_OPENING.findall(without_code(text))):
        try:
            found = inject_rules.locate(text, slug)
            if found.text is None:
                raise Unreadable(f"{name}: the {slug} block never closes")
            text = inject_rules.without_block(text, found)
        except inject_rules.Refused as refusal:
            raise Unreadable(f"{name}: {refusal}") from None
    return text


# --- the sweep of a pass with no person -------------------------------------------------------


def landed(root: Path) -> dict:
    """Every file in the decisions' homes that changed between the commit last swept through and
    the head of the history — never the working tree — with how it changed. What a change
    decides is the agent's to read; the listing parses nothing, so no format can stop it."""
    held_marks, unreadable = _read_marks(root)
    if unreadable:
        return {"refusals": [f"the marks do not read — {unreadable[0]}; repair them first"]}
    swept = next((held for held in held_marks if _key(held) == SWEEP), None)
    start = "`maintain.py --mark '*' decisions nothing to change <the head> --findings <file>`, its file holding no finding"
    if swept is None:
        return {"refusals": [f"no sweep has been marked; start the record with {start}, sweeping nothing"]}
    if not _is_commit(root, swept.fingerprint):
        return {"refusals": [
            f"the history lacks {swept.fingerprint}, the commit last swept through; whether the gap is "
            f"to be swept is the person's to say — then {start} starts the record again"
        ]}
    through = _git(root, "rev-parse", "HEAD").strip()
    return {"since": swept.fingerprint, "through": through, "changed": _changed(root, swept.fingerprint, through)}


def mark_sweep(root: Path, rest: list[str], today: date) -> dict:
    """The sweep's row: the commit a listing read through, resolved to its full hex — a name, a
    commit off the head's history, or one before the commit already marked refused — written only
    with the sweep's findings file, committed as it stands, in its form, naming that commit, and
    holding no finding without what became of it."""
    if len(rest) < 2:
        return {"refusals": [f"`--mark '*' decisions <outcome> <commit> {FINDINGS_FLAG} <file>`: the commit swept through is needed"]}
    if len(rest) != 4 or rest[2] != FINDINGS_FLAG:
        return {"refusals": [
            f"`--mark '*' decisions <outcome> <commit> {FINDINGS_FLAG} <file>`: the sweep is marked only with its "
            "findings file, every finding the pass met standing in it with what became of it"
        ]}
    outcome, given, _, findings = rest
    held_marks, unreadable = _read_marks(root)
    try:
        if unreadable:
            raise Refused(f"the marks do not read — {unreadable[0]}; repair them before marking over them")
        if outcome not in OUTCOMES:
            raise Refused(f"{outcome} is not an outcome; a maintenance ends {' or '.join(OUTCOMES)}")
        commit = _resolved(root, given)
        swept = next((held for held in held_marks if _key(held) == SWEEP), None)
        if swept is not None and _is_commit(root, swept.fingerprint) and swept.fingerprint != commit and _is_ancestor(root, commit, swept.fingerprint):
            raise Refused(f"{given} comes before {swept.fingerprint}, the commit already swept through")
        problems = _findings_problems(root, findings, commit)
    except Refused as refusal:
        return {"refusals": [str(refusal)]}
    if problems:
        return {"refusals": problems}
    written = Mark(SWEEP[0], SWEEP[1], commit, today.isoformat(), outcome)
    _write_marks(root, [held for held in held_marks if _key(held) != SWEEP] + [written])
    return {"marked": written.row}


def _findings_problems(root: Path, given: str, commit: str) -> list[str]:
    """Every place the findings file falls short of what lets the sweep be marked. Whether it
    lies in the tree, exists, is committed as it stands, is new since the commit swept through and
    reads as UTF-8 — a byte-order mark allowed — are refused alone, since a file that fails one is
    not yet this sweep's record to read; its form is read whole, each problem at its line."""
    path = Path(given) if Path(given).is_absolute() else root / given
    try:
        name = path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        raise Refused(f"{given} is not in the tree; a sweep's findings file is a record the tree keeps") from None
    if not path.is_file():
        raise Refused(f"{name} does not exist; write the sweep's findings file and commit it before the mark")
    if uncommitted(root, [name]):
        raise Refused(f"{name} is not committed as it stands; commit the findings file, then mark")
    if _held_by(root, commit, name):
        raise Refused(
            f"{name} already stood in {commit}, the commit swept through; a sweep's findings file is "
            "this sweep's own, written after what it swept"
        )
    try:
        text = path.read_bytes().decode("utf-8-sig").replace("\r\n", "\n")
    except UnicodeDecodeError:
        raise Refused(f"{name} is not UTF-8") from None
    return [f"{name}:{number}: {problem}" for number, problem in _findings_read(text, commit)]


def _findings_read(text: str, commit: str) -> list[tuple[int, str]]:
    """The findings file's form, as the marks' shelf gives it: the heading naming the commit swept
    through, then each finding a top-level item whose lines are indented two spaces, one of them
    its outcome."""
    lines = text.split("\n")
    numbered = [(number, line) for number, line in enumerate(lines, 1) if line.strip()]
    if not numbered:
        return [(1, f"no heading; the file opens `{FINDINGS_HEADING}<the commit swept through>`")]
    first, heading = numbered[0]
    named = _FINDINGS_HEADING.match(heading)
    if not named:
        return [(first, f"the file opens `{FINDINGS_HEADING}<the commit swept through>`, its full hex")]
    problems: list[tuple[int, str]] = []
    if named.group(1) != commit:
        problems.append((first, f"names {named.group(1)}, not the commit swept through, {commit}"))
    findings: list[tuple[int, list[tuple[int, str]]]] = []
    for number, line in numbered[1:]:
        if line.startswith("- ") or line == "-":
            findings.append((number, [(number, line)]))
        elif line.startswith("  ") and findings:
            findings[-1][1].append((number, line))
        else:
            problems.append((number, "neither a finding nor a line of one; a finding opens `- ` and its lines are indented two spaces"))
    for opened, held in findings:
        problems += _finding_problems(opened, held)
    return sorted(problems)


def _finding_problems(opened: int, held: list[tuple[int, str]]) -> list[tuple[int, str]]:
    """One finding: something said, and exactly one outcome among the four, each but `repaired`
    saying more — `told` whom, `asked` which question, `no drift` why."""
    problems: list[tuple[int, str]] = []
    if not held[0][1][2:].strip():
        problems.append((opened, "a finding that says nothing; say what was found and where"))
    outcomes = [(number, _FINDING_OUTCOME.match(line).group(1)) for number, line in held if _FINDING_OUTCOME.match(line)]
    if not outcomes:
        return problems + [(opened, "the finding stands without an outcome; add `  **outcome** repaired | "
                                    "told — <whom> | asked — <which question> | no drift — <why>`")]
    if len(outcomes) > 1:
        return problems + [(opened, "the finding holds two outcomes; it takes one")]
    number, said = outcomes[0]
    read = _OUTCOME_SAID.match(said)
    word, why = (read.group(1), read.group(2)) if read else (said.strip(), None)
    if word not in FINDING_OUTCOMES:
        problems.append((number, f"{word or 'nothing'} is not an outcome; a finding ends {', '.join(FINDING_OUTCOMES)}"))
    elif word in _SAYS_MORE and not (why or "").strip():
        problems.append((number, f"{word} without {_SAYS_MORE[word]}; write `{word} — <{_SAYS_MORE[word]}>`"))
    return problems


def _resolved(root: Path, given: str) -> str:
    if not _GIVEN_COMMIT.match(given):
        raise Refused(f"{given} is not a commit's hex; give the commit the listing read through")
    found = subprocess.run(
        ["git", "rev-parse", "--verify", "--quiet", f"{given}^{{commit}}"],
        cwd=root, capture_output=True, encoding="utf-8",
    )
    if found.returncode != 0:
        raise Refused(f"{given} names no single commit")
    commit = found.stdout.strip()
    if not _is_ancestor(root, commit, "HEAD"):
        raise Refused(f"{given} is not in the head's history")
    return commit


def _is_commit(root: Path, commit: str) -> bool:
    return subprocess.run(
        ["git", "cat-file", "-e", f"{commit}^{{commit}}"], cwd=root, capture_output=True
    ).returncode == 0


def _is_ancestor(root: Path, older: str, newer: str) -> bool:
    return subprocess.run(
        ["git", "merge-base", "--is-ancestor", older, newer], cwd=root, capture_output=True
    ).returncode == 0


def _changed(root: Path, since: str, through: str) -> list[dict]:
    """Git's name-status between two commits over the homes, NUL-separated so a path in any script
    stays whole; a rename carries where it came from and its similarity."""
    fields = _git(root, "diff", "-z", "--name-status", "--find-renames", since, through, "--", *DECISION_HOMES).split("\0")
    rows: list[dict] = []
    at = 0
    while at < len(fields) and fields[at]:
        status = fields[at]
        kind = _CHANGES.get(status[0], status)
        if status[0] in ("R", "C"):
            rows.append({"path": fields[at + 2], "change": kind, "from": fields[at + 1], "similarity": int(status[1:] or 0)})
            at += 3
        else:
            rows.append({"path": fields[at + 1], "change": kind})
            at += 2
    return rows


def _git(root: Path, *arguments: str) -> str:
    return subprocess.run(
        ["git", "-c", "core.quotepath=off", *arguments], cwd=root, capture_output=True, encoding="utf-8", check=True
    ).stdout


# --- the marks --------------------------------------------------------------------------------


def _read_marks(root: Path) -> tuple[list[Mark], list[str]]:
    """The rows as the format in `/maintain`'s skill declares them, and every place one does not
    read. A tree with no marks has none and nothing wrong with it."""
    path = root / MARKS
    if not path.is_file():
        return [], []
    tables = _tables(path.read_text(encoding="utf-8").splitlines())
    if not tables or _cells(tables[0][0][1]) != list(COLUMNS):
        at = tables[0][0][0] if tables else 1
        return [], [f"{MARKS}:{at}: the table's header is not | {' | '.join(COLUMNS)} |"]
    marks: list[Mark] = []
    problems: list[str] = []
    for number, line in tables[0][2:]:
        read, problem = _row(_cells(line), {(held.mechanism, held.level) for held in marks})
        if problem:
            problems.append(f"{MARKS}:{number}: {problem}")
        else:
            marks.append(read)
    if len(tables) > 1:
        problems += _read_files(tables[1], {(held.mechanism, held.level): held for held in marks})
    if len(tables) > 2:
        problems.append(f"{MARKS}:{tables[2][0][0]}: a third table; the marks hold two")
    return marks, problems


def _tables(lines: list[str]) -> list[list[tuple[int, str]]]:
    """Each run of lines opening `|`, with its line numbers: the marks, then the files they kept."""
    tables: list[list[tuple[int, str]]] = []
    for number, line in enumerate(lines, 1):
        if not line.startswith("|"):
            continue
        if tables and tables[-1][-1][0] == number - 1:
            tables[-1].append((number, line))
        else:
            tables.append([(number, line)])
    return tables


def _read_files(table: list[tuple[int, str]], marks: dict[tuple[str, str], Mark]) -> list[str]:
    """Each file a mark kept, filled into that mark; every row that does not read is a problem."""
    if _cells(table[0][1]) != list(FILE_COLUMNS):
        return [f"{MARKS}:{table[0][0]}: the files' header is not | {' | '.join(FILE_COLUMNS)} |"]
    problems: list[str] = []
    for number, line in table[2:]:
        cells = _cells(line)
        if len(cells) != len(FILE_COLUMNS):
            problems.append(f"{MARKS}:{number}: a file row holds {len(cells)} cells, not {len(FILE_COLUMNS)}")
            continue
        mechanism, level, name, fingerprint = cells
        held = marks.get((mechanism, level))
        if held is None:
            problems.append(f"{MARKS}:{number}: a file kept for {mechanism} at {level}, which has no mark")
        elif not _FINGERPRINT.match(fingerprint):
            problems.append(f"{MARKS}:{number}: {fingerprint} is not a fingerprint — 64 lowercase hex")
        elif name in held.files:
            problems.append(f"{MARKS}:{number}: {name} is kept twice for {mechanism} at {level}")
        else:
            held.files[name] = fingerprint
    return problems


def _row(cells: list[str], seen: set[tuple[str, str]]) -> tuple[Mark | None, str | None]:
    if len(cells) != len(COLUMNS):
        return None, f"a row holds {len(cells)} cells, not {len(COLUMNS)}"
    read = Mark(*cells)
    if read.mechanism == SWEEP[0] or read.level == SWEEP[1]:
        if _key(read) != SWEEP:
            return None, "`*` is marked at `decisions` alone, and no mechanism is"
        if not _COMMIT.match(read.fingerprint):
            return None, f"{read.fingerprint} is not a commit — its full lowercase hex"
    elif read.level not in LEVELS:
        return None, f"{read.level} is not a level"
    elif not _FINGERPRINT.match(read.fingerprint):
        return None, f"{read.fingerprint} is not a fingerprint — 64 lowercase hex"
    if not _is_date(read.date):
        return None, f"{read.date} is not a date — YYYY-MM-DD"
    if read.outcome not in OUTCOMES:
        return None, f"{read.outcome} is not an outcome"
    if (read.mechanism, read.level) in seen:
        return None, f"a second row for {read.mechanism} at {read.level}"
    return read, None


def _cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def _is_date(written: str) -> bool:
    try:
        return date.fromisoformat(written).isoformat() == written
    except ValueError:
        return False


def _write_marks(root: Path, marks: list[Mark]) -> None:
    ordered = sorted(marks, key=lambda held: (_key(held) == SWEEP, held.mechanism, LEVELS.index(held.level) if held.level in LEVELS else 0))
    kept = [row for held in ordered for row in held.file_rows]
    text = (
        "# Maintenance marks\n\n"
        "One row per mechanism per level, then each file that level was checked against, written by\n"
        "`maintain.py --mark` when a maintenance finishes; the format is `/maintain`'s, in\n"
        "`.agents/skills/maintain/MARKS-FORMAT.md`.\n\n"
        + _header(COLUMNS)
        + "".join(held.row + "\n" for held in ordered)
        + ("\n" + _header(FILE_COLUMNS) + "".join(row + "\n" for row in kept) if kept else "")
    )
    path = root / MARKS
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def _header(columns: tuple[str, ...]) -> str:
    return "| " + " | ".join(columns) + " |\n" + "|" + "---|" * len(columns) + "\n"


if __name__ == "__main__":
    # A Windows console or pipe defaults to a code page that holds few characters: a title or a
    # document in another script, printed as-is, would end the run with nothing shown.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    # The tree this script sits in; anything that imports it names its tree itself.
    sys.exit(main(sys.argv[1:], Path(__file__).resolve().parents[3]))
