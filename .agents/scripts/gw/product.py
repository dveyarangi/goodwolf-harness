# Mechanism: product
"""The product document held to the question store, and each answer's coverage read from it.

    uv run --offline --no-project python .agents/scripts/gw/product.py --check
    uv run --offline --no-project python .agents/scripts/gw/product.py --coverage
    uv run --offline --no-project python .agents/scripts/gw/product.py --tickets

The document is `docs/product.md`, in the product format, `.agents/skills/product/PRODUCT-FORMAT.md`:
an answer is a row of its answers table whose first cell opens with its bold lead,
`**A<n> <name>**`, and whose last cell, *waits on*, is empty once it is decided and holds a straw
dog bound to a purpose question while it is not. `--check` reports every way the document departs
from its format, and every way it and the store disagree: what is broken fails it; what is missing
is reported and never fails it (the user, 2026-10-13). Which is which, the mechanism's doc lists:
`.agents/mechanisms/product/product.md`.
`--coverage` renders, for a person, each answer's coverage — absent, in progress, present — read
from the questions whose trace links name it, and never written. `--tickets` renders what each
live ticket realizes and the answers no ticket builds, never written either. A tree with no
product document has nothing to check or render, and passes. A document with no answers heading
is not in the format, and fails.

The one write is `seed`, the installer's to call: where no file is at the document's path, the
empty document its shelf words, `.agents/skills/product/PRODUCT-ARRIVAL.md`. Everything else
writes nothing. The same shelf declares the purpose root, which the store seeds and `--check`
finds by the words the shelf declares, read through the store's grammar.
"""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import questions  # noqa: E402  (path set just above)
from docs_corpus import bindings_in  # noqa: E402

DOCUMENT = "docs/product.md"
ANSWERS = "## Answers"
ARRIVAL = ".agents/skills/product/PRODUCT-ARRIVAL.md"
_ARRIVAL_BLOCK = re.compile(r"^```product-document\n(?P<said>.*?)^```", re.M | re.S)
# TODO q-5wbvz6: the store's shelf words the structure root, until the development method
# declares the root it owns.
STRUCTURE_ROOT = "How is this project built?"
_USAGE = "usage: product.py --check | --coverage | --tickets"
_LEAD = re.compile(r"^\*\*(A\d+) +([^*]*[^*\s])\*\*")
_LIST_MARKER = re.compile(r"(?:[-*+]|\d+[.)])\s")
_WRAPPER_TAG = re.compile(r"</?straw-dog\b[^<>]*>")
_CELL_BORDER = re.compile(r"(?<!\\)\|")
_OWNER = re.compile(r"\]\((?P<path>[^)]*tickets/(?P<done>done/)?(?P<basename>[^/)]+)\.md)\)")
_TICKET = re.compile(r"^(\d{2}-\d{4}(?:\.\d{4})*)-(.+)$")
_SEPARATOR = re.compile(r"^\|[\s:|-]+\|$")
_FIXED_COLUMNS = (("first", 0, "answer"), ("second", 1, "causes"), ("last", -1, "waits on"))


@dataclass(frozen=True)
class Part:
    """A part of the document written as a list: the word its heading opens with, what one of its
    entries is called, the form it opens in, and that form as the format states it."""

    heading: str
    entry: str
    opening: re.Pattern[str]
    form: str


_BOLD_WORDS = r"(?P<words>(?:(?!\*\*).)*)\*\*"
_ANY_MARKER = r"(?:(?:[-*+]|\d+[.)]) +)?"
PAINS = Part("pains", "pain", re.compile(r"(?P<id>\d+)\. +\*\*(?=[^\s*])" + _BOLD_WORDS, re.S), "`<n>. **<words>**`")
GOALS = Part("goals", "goal", re.compile(_ANY_MARKER + r"\*\*(?P<id>G\d+)\b" + _BOLD_WORDS, re.S), "`G<n>` in its bold lead")
CAUSES = Part("causes", "cause", re.compile(_ANY_MARKER + r"\*\*(?P<id>C\d+)\b" + _BOLD_WORDS, re.S), "`C<n>` in its bold lead")


class Refused(Exception):
    """A seed that cannot say the document: nothing is written."""


@dataclass(frozen=True)
class Answer:
    """One answer row: its id, never renumbered; its name, which a trace link quotes; what its last
    cell says it waits on, empty once it is decided; and the pain and goal columns it marks."""

    identity: str
    name: str
    line: int
    waits: str = ""
    serves: tuple[str, ...] = ()

    @property
    def decided(self) -> bool:
        return not self.waits

    @property
    def bound_to(self) -> list[str]:
        return [identity for _, identity in bindings_in(DOCUMENT, self.waits)]


@dataclass(frozen=True)
class Note:
    """A diagnostic or a finding, at the record and line it stands on."""

    record: str
    line: int | None
    says: str

    def as_record(self, key: str) -> dict:
        return {"record": self.record, "line": self.line, key: self.says}


def main(argv: list[str], root: Path) -> int:
    if argv == ["--check"]:
        diagnostics, findings, answers = check(root)
        report = {
            "document": DOCUMENT if (root / DOCUMENT).is_file() else None,
            "answers": len(answers),
            "diagnostics": [note.as_record("problem") for note in diagnostics],
            "findings": [note.as_record("finding") for note in findings],
        }
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 1 if diagnostics else 0
    if argv in (["--coverage"], ["--tickets"]):
        for line in (coverage if argv == ["--coverage"] else tickets_beside)(root):
            print(line)
        return 0
    print(_USAGE)
    return 2


def check(root: Path) -> tuple[list[Note], list[Note], list[Answer]]:
    """What is broken, what is missing, and the answers read: the document's form, then the
    document and the store against each other."""
    path = root / DOCUMENT
    if not path.is_file():
        return [], [], []
    text = path.read_text(encoding="utf-8")
    answers, diagnostics = read_answers(text)
    # The table is read by position, so under a header that departs nothing read through its
    # columns is said: its pain and goal columns, what a row waits on, and what is missing by
    # that, wait for a header in its form.
    departures = _header_problems(text)
    if in_format(text):
        diagnostics = _entry_problems(text) + (departures or _column_problems(text)) + diagnostics
    store = questions.read_store(root)
    words, shelf_problems = _purpose_root_words(root)
    purpose, structure = _root(store, words) if words else None, _root(store, STRUCTURE_ROOT)
    diagnostics += shelf_problems + _link_problems(store, answers)
    findings = _orphans(store, structure)
    if not departures:
        diagnostics += _binding_problems(store, answers, purpose)
        findings += _unrealized(root, answers) + _unnamed_purpose_questions(store, answers, purpose)
    return diagnostics, findings, answers


def coverage(root: Path) -> list[str]:
    """One line per answer, in the document's order: its id and name, its coverage, and the
    questions that realize it."""
    path = root / DOCUMENT
    if not path.is_file():
        return []
    answers, _ = read_answers(path.read_text(encoding="utf-8"))
    realizing = _questions_realizing(root)
    return [_coverage_line(found, realizing.get(found.identity, [])) for found in answers]


# TODO q-2zouxq: tickets beside the product are the method's rendering, not this mechanism's;
# `--tickets` goes with it, here, in this file's opening and in the skill's description.
def tickets_beside(root: Path) -> list[str]:
    """For the person choosing the work: what each live ticket realizes, then the answers no ticket
    realizes — neither present nor realized by a ticket — under every pain and goal their row
    serves. It ranks nothing (q-5wbvz6, decision 7)."""
    path = root / DOCUMENT
    if not path.is_file():
        return []
    text = path.read_text(encoding="utf-8")
    answers, _ = read_answers(text)
    index = questions.read_store(root).index
    items = _items(index)
    built_by_items = {reference for item in items for reference, _ in item.answers}
    realizing = _questions_realizing(root)
    left = [
        found for found in answers
        if found.identity not in built_by_items and not _present(realizing.get(found.identity, []))
    ]
    lines = ["Items", *(_item_line(item) for item in items), "", "Left out"]
    for column, words in _served(text):
        lines.append(f"{column} {words}".rstrip())
        lines += _left_lines([found for found in left if column in found.serves], realizing)
    lines.append("Serving no stated pain or goal")
    lines += _left_lines([found for found in left if not found.serves], realizing)
    return lines


def seed(root: Path) -> list[str]:
    """The empty document the shelf words, written where no file is at the document's path, on an
    install or an update alike; what was written. A file already there is the project's from its
    first line, in the format or not, and is left as it stands (the user, 2026-10-14)."""
    path = root / DOCUMENT
    if path.exists():
        return []
    shelf = root / ARRIVAL
    if not shelf.is_file():
        raise Refused(f"seed: no shelf at {ARRIVAL}")
    said = arrival_document(shelf.read_text(encoding="utf-8"))
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        handle.write(said)
    return [DOCUMENT]


def arrival_document(shelf: str) -> str:
    """The document a shelf's `product-document` block words. Read from text rather than a path,
    so the installer can ask it of a ref before anything of the ref is written; found by the info
    string, so prose may be written around it."""
    said = _ARRIVAL_BLOCK.search(shelf.replace("\r\n", "\n"))
    if said is None:
        raise Refused(f"seed: {ARRIVAL} holds no `product-document` block")
    return said.group("said")


# --- what is broken -----------------------------------------------------------------------------


def _entry_problems(text: str) -> list[Note]:
    """Each listed pain, goal and cause that does not open in its form. A part is known by its
    heading's first word; the format leaves headings free, so under other words its entries are
    not checked. Nor is a paragraph: it may be an entry or the part's own prose."""
    return [
        Note(DOCUMENT, number, f"a {part.entry} that does not open with {part.form}")
        for part in (PAINS, GOALS, CAUSES)
        for number, said in _entries(text, part.heading)
        if _LIST_MARKER.match(said) and part.opening.match(said) is None
    ]


def _header_problems(text: str) -> list[Note]:
    """Each fixed column of the answers table headed by another word than the format puts there,
    its capitals aside."""
    table = _answer_table(text)
    if table.line is None:
        return []
    problems = []
    for place, at, word in _FIXED_COLUMNS:
        found = table.header[at] if at < len(table.header) else None
        if found is not None and found.casefold() == word:
            continue
        seen = f"has no {place} column" if found is None else f'heads its {place} column "{found}"'
        problems.append(Note(DOCUMENT, table.line, f'the answers table {seen}, where the format puts "{word}"'))
    return problems


def _column_problems(text: str) -> list[Note]:
    """Each pain or goal column headed by no pain's number and no goal's id the document holds."""
    table, held = _answer_table(text), _pains_and_goals(text)
    return [
        Note(DOCUMENT, table.line, f'a column headed "{column}", which is no pain or goal the document holds')
        for column in table.served
        if column not in held
    ]


def _link_problems(store: questions.Store, answers: list[Answer]) -> list[Note]:
    """Each live question's own link held to the answers: a reference no answer holds, or a name
    its answer no longer has. Only the link a question writes is held, so one broken link is
    reported once, where it is written; a finished question is history."""
    names = {found.identity: found.name for found in answers}
    notes = []
    for read in _live(store):
        link = read.trace_link
        if link is None:
            continue
        line = read.parts["realizes"].line
        for reference, name in link.answers:
            if reference not in names:
                notes.append(Note(read.record, line, f"realizes {reference}, which no answer holds"))
            elif name != names[reference]:
                notes.append(Note(read.record, line, f'quotes {reference} as "{name}", and it is "{names[reference]}"'))
    return notes


def _binding_problems(store: questions.Store, answers: list[Answer], purpose: str | None) -> list[Note]:
    """An undecided row waits on a purpose question, bound to it: one bound to nothing, to a
    question the store does not hold, or to one outside the purpose root, is broken."""
    notes = []
    for found in answers:
        if found.decided:
            continue
        if not found.bound_to:
            notes.append(Note(DOCUMENT, found.line, f"answer {found.identity} waits on something and binds no question"))
        for identity in found.bound_to:
            if identity not in store.index:
                notes.append(Note(DOCUMENT, found.line, f"answer {found.identity} binds {identity}, which no entry holds"))
            elif purpose and not _under(store.index, identity, purpose):
                notes.append(Note(DOCUMENT, found.line, f"answer {found.identity} binds {identity}, outside the purpose root"))
    return notes


# --- what is missing ----------------------------------------------------------------------------


def _orphans(store: questions.Store, structure: str | None) -> list[Note]:
    """An open question under the structure root that realizes nothing and says it is derived
    nowhere: its link is missing."""
    if structure is None:
        return []
    return [
        Note(read.record, None, f"{read.identity} is an orphan: no trace link, and not derived")
        for read in _live(store)
        if read.open and _under(store.index, read.identity or "", structure)
        and questions.realizes(store.index, read.identity or "") is None
    ]


def _unrealized(root: Path, answers: list[Answer]) -> list[Note]:
    """A decided answer no question realizes: declared, and nobody builds it."""
    realizing = _questions_realizing(root)
    return [
        Note(DOCUMENT, found.line, f"answer {found.identity} {found.name} is unrealized")
        for found in answers
        if found.decided and not realizing.get(found.identity)
    ]


def _unnamed_purpose_questions(store: questions.Store, answers: list[Answer], purpose: str | None) -> list[Note]:
    """An open question under the purpose root that no row binds, neither it nor an ancestor below
    the root: a product question asked off the document."""
    if purpose is None:
        return []
    bound = {identity for found in answers for identity in found.bound_to}
    return [
        Note(read.record, None, f"{read.identity} is a purpose question no answer row names")
        for read in _live(store)
        if read.open and _under(store.index, read.identity or "", purpose)
        and not bound.intersection(_lineage(store.index, read.identity or "", purpose))
    ]


# --- coverage -----------------------------------------------------------------------------------


def coverage_words(root: Path) -> dict[str, str]:
    """Each answer's id and its coverage word, as `--coverage` reads it; nothing in a tree with no
    product document."""
    path = root / DOCUMENT
    if not path.is_file():
        return {}
    answers, _ = read_answers(path.read_text(encoding="utf-8"))
    realizing = _questions_realizing(root)
    return {found.identity: _coverage_word(realizing.get(found.identity, [])) for found in answers}


def _coverage_line(found: Answer, realizing: list[questions.Entry]) -> str:
    word = _coverage_word(realizing)
    if not realizing:
        return f"{found.identity} {found.name} — {word}"
    return f"{found.identity} {found.name} — {word}: {', '.join(read.identity or '' for read in realizing)}"


def _coverage_word(realizing: list[questions.Entry]) -> str:
    """Absent while no question realizes the answer, in progress while one that does is open,
    present once every one is decided; a question closed otherwise built nothing (settled at the
    plan, 2026-10-13)."""
    if not realizing:
        return "absent"
    return "present" if _present(realizing) else "in progress"


def _present(realizing: list[questions.Entry]) -> bool:
    return bool(realizing) and not any(_counts_as_open(read) for read in realizing)


# --- the tickets beside it ----------------------------------------------------------------------


@dataclass(frozen=True)
class Item:
    """A live ticket that owns open questions: its topmost ones — those no question of its own
    holds — and what all of them realize."""

    ticket: str
    questions: tuple[str, ...]
    links: tuple[questions.TraceLink | None, ...]

    @property
    def answers(self) -> list[tuple[str, str]]:
        seen: dict[str, str] = {}
        for link in self.links:
            for reference, name in link.answers if link else ():
                seen.setdefault(reference, name)
        return list(seen.items())


def _items(index: dict[str, questions.Entry]) -> list[Item]:
    """Each live ticket that owns an open question, in ticket-id order. The store's owner part
    names the ticket, so the ticket mechanism's reader is never asked; the ticket check holds the
    ticket's own `Answers` to agree."""
    owned: dict[str, list[questions.Entry]] = {}
    for read in index.values():
        owner = _OWNER.search(read.parts["owner"].value) if "owner" in read.parts else None
        if read.open and not read.archived and owner is not None and not owner.group("done"):
            owned.setdefault(owner.group("basename"), []).append(read)
    items = []
    for basename in sorted(owned):
        mine = {read.identity for read in owned[basename]}
        topmost = sorted(read.identity or "" for read in owned[basename] if not _held_by(index, read, mine))
        links = tuple(questions.realizes(index, read.identity or "") for read in owned[basename])
        items.append(Item(_ticket_label(basename), tuple(topmost), links))
    return items


def _held_by(index: dict[str, questions.Entry], read: questions.Entry, mine: set[str | None]) -> bool:
    at = index.get(read.parent or "")
    while at is not None:
        if at.identity in mine:
            return True
        at = index.get(at.parent or "")
    return False


def _ticket_label(basename: str) -> str:
    named = _TICKET.match(basename)
    return f"{named.group(1)} {named.group(2)}" if named else basename


def _item_line(item: Item) -> str:
    if item.answers:
        realized = ", ".join(f"{reference} {name}" for reference, name in item.answers)
    elif any(link and link.derived for link in item.links):
        realized = "derived"
    else:
        realized = "no trace link"
    return f"{item.ticket} — {', '.join(item.questions)}: {realized}"


def _left_lines(left: list[Answer], realizing: dict[str, list[questions.Entry]]) -> list[str]:
    if not left:
        return ["  nothing left out"]
    return [
        f"  {found.identity} {found.name} — not decided" if not found.decided
        else f"  {_coverage_line(found, realizing.get(found.identity, []))}"
        for found in left
    ]


def _questions_realizing(root: Path) -> dict[str, list[questions.Entry]]:
    """Each answer's reference, and the questions that realize it, in the store's order. Only an
    open question, a deferred one with it, or a decided one realizes."""
    index = questions.read_store(root).index
    found: dict[str, list[questions.Entry]] = {}
    for identity in sorted(index):
        read = index[identity]
        link = questions.realizes(index, identity)
        if link is None or not (_counts_as_open(read) or read.kind == "decided"):
            continue
        for reference, _ in link.answers:
            found.setdefault(reference, []).append(read)
    return found


def _counts_as_open(read: questions.Entry) -> bool:
    return read.open or read.kind == "deferred"


# --- the store ----------------------------------------------------------------------------------


def _purpose_root_words(root: Path) -> tuple[str | None, list[Note]]:
    """The purpose root's words as this mechanism's shelf declares them, or the problem with the
    shelf: a tree whose shelf cannot declare the root is damaged, and the check names the shelf."""
    shelf = root / ARRIVAL
    if not shelf.is_file():
        return None, [Note(ARRIVAL, None, f"no shelf at {ARRIVAL} to declare the purpose root")]
    try:
        return questions.declared_root(shelf.read_text(encoding="utf-8")), []
    except questions.Refused as refusal:
        return None, [Note(ARRIVAL, None, f"{ARRIVAL} {refusal}, so the purpose root is not declared")]


def _root(store: questions.Store, words: str) -> str | None:
    """The live root whose question is these words, or `None` where the store holds none."""
    return next((read.identity for read in store.roots if read.question == words and read.parent is None), None)


def _live(store: questions.Store) -> list[questions.Entry]:
    return sorted((read for read in store.index.values() if not read.archived), key=questions.tree_order)


def _lineage(index: dict[str, questions.Entry], identity: str, root: str) -> list[str]:
    """The question and each question it is part of, up to the root and without it."""
    found: list[str] = []
    at = index.get(identity)
    while at is not None and at.identity != root and at.identity not in found:
        found.append(at.identity or "")
        at = index.get(at.parent or "")
    return found


def _under(index: dict[str, questions.Entry], identity: str, root: str) -> bool:
    """Whether a question stands below the root — never the root itself."""
    at = index.get(identity)
    seen: set[str] = set()
    while at is not None and at.parent and at.identity not in seen:
        seen.add(at.identity or "")
        if at.parent == root:
            return True
        at = index.get(at.parent)
    return False


# --- reading the document -----------------------------------------------------------------------


def read_answers(text: str) -> tuple[list[Answer], list[Note]]:
    """The answers the document's answers table holds, and whatever in it the format does not
    admit. A row whose first cell alone is filled, and opens with no answer's lead, is a group
    heading, no answer; one that opens with a lead is an answer whatever else it holds, a decided
    answer with no cause named being such a row (the user, 2026-12-30). A row whose cells
    are not the header's is a problem and still an answer, so that a link naming it is not
    reported beside it. A document with no answers heading is not in the format at all: read as
    holding no answer, it would pass in silence (the user, 2026-10-14)."""
    if not in_format(text):
        return [], [Note(DOCUMENT, None, f"the document is not in the product format: it has no `{ANSWERS}` heading")]
    answers: list[Answer] = []
    problems: list[Note] = []
    table = _answer_table(text)
    width = len(table.header)
    for number, cells in table.rows:
        lead = _LEAD.match(cells[0])
        if lead is None and not any(cells[1:]):
            continue
        if lead is None:
            problems.append(Note(DOCUMENT, number, "an answer row whose first cell does not open with `**A<n> <name>**`"))
            continue
        if len(cells) != width:
            counted = f"{len(cells)} cell{'' if len(cells) == 1 else 's'}"
            problems.append(Note(DOCUMENT, number, f"answer {lead.group(1)} has {counted} for the header's {width} columns"))
        if any(seen.identity == lead.group(1) for seen in answers):
            problems.append(Note(DOCUMENT, number, f"answer {lead.group(1)} is written twice"))
            continue
        waits = cells[width - 1] if 1 < width <= len(cells) else ""
        serves = tuple(column for column, cell in zip(table.header, cells) if cell == "●")
        answers.append(Answer(lead.group(1), lead.group(2), number, waits, serves))
    return answers, problems


def _served(text: str) -> list[tuple[str, str]]:
    """Each pain and goal column of the answers table in its order, with the words the document
    gives it. A column the document does not name keeps its header alone."""
    held = _pains_and_goals(text)
    return [(column, held.get(column, "")) for column in _answer_table(text).served]


def _pains_and_goals(text: str) -> dict[str, str]:
    """Each pain's number and each goal's id the document holds, with the words of its bold lead.
    Where no heading opens with the part's word, they are looked for everywhere but among the
    answers, whose prose may name a goal without holding it."""
    held = {}
    for part in (PAINS, GOALS):
        for _, said in _entries(text, part.heading) if _has_part(text, part) else _entries(text, None):
            opening = part.opening.match(said)
            if opening is not None:
                words = " ".join(opening.group("words").split())
                held[opening.group("id")] = re.sub(r"^[.:] ", "", words).rstrip(".")
    return held


def _has_part(text: str, part: Part) -> bool:
    return any(_heading_word(line) == part.heading for line in text.splitlines())


def _entries(text: str, heading: str | None) -> list[tuple[int, str]]:
    """The entries under the headings that open with this word, or with `None` everywhere but
    among the answers: each list item that stands in no other item, and each paragraph that opens
    in bold, with its line. An entry is read to the end of its paragraph, its straw-dog tags left
    out."""
    entries: list[tuple[int, str]] = []
    inside = heading is None
    reading, after_blank = False, True
    margin: int | None = None
    unwrapped = _WRAPPER_TAG.sub(lambda tag: "\n" * tag.group().count("\n"), text)
    for number, line in enumerate(unwrapped.splitlines(), start=1):
        if line.startswith("## "):
            inside = _heading_word(line) == heading if heading else line.strip() != ANSWERS
        if line.startswith("#"):
            margin = None
        if not line.strip() or line.startswith("#"):
            reading, after_blank = False, True
            continue
        said = line.lstrip()
        if _LIST_MARKER.match(said):
            indent = len(line[: -len(said)].expandtabs(4))
            margin = indent if margin is None else min(margin, indent)
            # One space more than the list's own margin still opens an item of that list.
            opens = indent < margin + 2
        else:
            opens = after_blank and line.startswith("**")
        if opens or _LIST_MARKER.match(said):
            reading = inside and opens
            if reading:
                entries.append((number, said))
        elif reading:
            entries[-1] = (entries[-1][0], f"{entries[-1][1]}\n{line}")
        after_blank = False
    return entries


def _heading_word(line: str) -> str | None:
    """The first word of a section's heading, in lower case."""
    said = re.match(r"## +(\w+)", line)
    return said.group(1).lower() if said else None


def in_format(text: str) -> bool:
    """Whether a document is in the product format at all: it has the answers heading."""
    return any(line.strip() == ANSWERS for line in text.splitlines())


@dataclass(frozen=True)
class Table:
    """The answers table: its header's cells and line, and each body row's cells with its line."""

    line: int | None
    header: list[str]
    rows: list[tuple[int, list[str]]]

    @property
    def served(self) -> list[str]:
        """The pain and goal columns: those between *causes* and *waits on*."""
        return self.header[2:-1]


def _answer_table(text: str) -> Table:
    """The first table under the answers heading."""
    header: list[str] = []
    header_line: int | None = None
    rows: list[tuple[int, list[str]]] = []
    inside = False
    for number, line in enumerate(text.splitlines(), start=1):
        if line.startswith("## "):
            if inside:
                break
            inside = line.strip() == ANSWERS
            continue
        if not inside or not line.startswith("|"):
            if inside and rows and not line.strip():
                break
            continue
        if header_line is None:
            header, header_line = _cells(_WRAPPER_TAG.sub("", line)), number
        elif not _SEPARATOR.match(line.strip()):
            rows.append((number, _cells(line)))
    return Table(header_line, header, rows)


def _cells(line: str) -> list[str]:
    """A table line's cells: one border is taken off each end, so that an empty cell beside it is
    still a cell, and an escaped pipe is a cell's own text."""
    cells = [cell.strip() for cell in _CELL_BORDER.split(line.strip().removeprefix("|"))]
    return cells[:-1] if len(cells) > 1 and not cells[-1] else cells


if __name__ == "__main__":
    # A Windows console or pipe defaults to a code page that holds few characters: a title or a
    # document in another script, printed as-is, would end the run with nothing shown.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    # The tree this script sits in; anything that imports it names its tree itself.
    sys.exit(main(sys.argv[1:], Path(__file__).resolve().parents[3]))
