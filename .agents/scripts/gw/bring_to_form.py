# Mechanism: questions
"""The question store's one-time bringing of each entry's body to the form the format shelf gives:
`## Where it stands`, then `## Decisions`, and last the line naming the evidence beside it
(.agents/skills/questions/QUESTION-FORMAT.md, *The body*).

No entry's words are rewritten; what the form has no place for is placed where it has one:

- a section whose heading bears a date, and a dated heading within any section with what stands
  under it, move verbatim and in order to the end of `docs/questions/evidence/<id>.md`, opened
  where there is none — the dated evidence the shelf puts there;
- a section the form does not name and that bears no date, and the text before the first section,
  stay in the entry, inside `Where it stands`: the text first, each section after its own text
  under a heading a level lower;
- a form section whose heading carries more than its name, `## Decisions — 2026-11-16` among
  them, is that section under its name alone, the heading's words its first line, in bold; a
  heading opening with `Decided` is `Decisions`; a second of one name joins the first; a dated
  heading among the decisions stays where it stands, as a line of its words in bold;
- `Where it stands` is put before `Decisions`, and the entry ends with the one line naming its
  evidence where it has any.

An owner an older `assign` wrote naming its record by the id alone is named with the slug its file
bears, its line alone rewritten — never an id alone.

Every citation of a heading whose fragment changed — moved to the evidence, or renumbered in the
entry — is re-aimed, in every markdown document of the tree; the moved text's own citations are
re-aimed from the evidence's folder. The run names each section it folded or renamed and each it
moved: what of them holds now, and a missing rung, are the tree's own sessions' to write. Run
once in a tree whose store predates the form; run again, or on a store in form, it changes
nothing.

A file Git holds uncommitted or untracked may be another session's work in a checkout many share,
and the run writes none: an entry whose file or evidence is such is left and named, to be brought
by a run once it is committed; a citation in such a file is left and named with where it answers
now, for whoever holds the file to re-aim — or for a run once the file is committed, which aims a
citation of a heading the entry no longer has and its evidence does at the evidence.

    uv run --offline --no-project python .agents/scripts/gw/bring_to_form.py [--dry-run]
"""

# TODO q-rslc3e: this script leaves once every tree of the person's has been brought to the form.

from __future__ import annotations

import posixpath
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import questions  # noqa: E402  (path set above)
from docs_corpus import cited_record, corpus, target_of, with_citations_retargeted  # noqa: E402

_USAGE = "usage: bring_to_form.py [--dry-run]"
_OPENING_FENCE = re.compile(r"^ {0,3}(?P<run>`{3,}|~{3,})(?P<info>.*)$")
_HEADING = re.compile(r"^ {0,3}(?P<level>#{1,6})(?: +(?P<text>.*?))?(?: +#+)? *$")
_DATED = re.compile(r"\d{4}-\d{2}-\d{2}")
_MARK = "- **record of** what happened"
# A heading's own mark while the run carries it, so its old fragment is known wherever it lands.
_TAG = re.compile(r" ?\x00(\d+)\x00")
# The words a form section's heading opens with, alone or before a separator: `Decisions pending`
# names open items, not decisions, and is no form section.
_FORM_NAMES = {section[3:]: section for section in questions.FORM} | {"Decided": questions.DECISIONS}
# Words that say a section holds what is still open, never a decision taken.
_OPEN = re.compile(r"\b(pending|open|undecided)\b", re.IGNORECASE)
_NAMED_FORM = re.compile(rf"^({'|'.join(re.escape(name) for name in _FORM_NAMES)})(?=$|\s*[—–:(,]|\s+-)")


@dataclass
class Brought:
    """What a run changed: each entry brought to the form, the citations re-aimed by file, and per
    entry the sections folded into `Where it stands`, renamed to a form section, or moved to the
    evidence."""

    entries: list[str] = field(default_factory=list)
    reaimed: dict[str, int] = field(default_factory=dict)
    folded: list[tuple[str, str]] = field(default_factory=list)
    renamed: list[tuple[str, str]] = field(default_factory=list)
    moved: list[tuple[str, str]] = field(default_factory=list)
    dropped: list[str] = field(default_factory=list)
    skipped: list[str] = field(default_factory=list)
    # Per entry left as it stands, the files held: the entry, its evidence, or both.
    held: dict[str, list[str]] = field(default_factory=dict)
    unaimed: list[tuple[str, str, str]] = field(default_factory=list)
    # The entries whose owner named its record by the id alone, now named with its slug.
    owners: list[str] = field(default_factory=list)
    # Those whose owner's line was not where the store read it, left for a hand to mend.
    owners_missed: list[str] = field(default_factory=list)


@dataclass
class _Block:
    """A run of the body's lines: a heading, its mark and what stands under it, or the text before
    any heading."""

    heading: str | None
    level: int
    lines: list[str]
    tag: str = ""

    def said(self) -> str:
        return f"{'#' * self.level} {self.heading}"


@dataclass
class _Result:
    entry: str
    evidence: str | None
    fragments: dict[str, tuple[str, str]]
    folded: list[str]
    renamed: list[str]
    moved: list[str]
    dropped: bool


def main(argv: list[str], root: Path) -> int:
    # A heading may hold any character, and a Windows console's default encoding holds few of them.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if argv not in ([], ["--dry-run"]):
        print(_USAGE)
        return 2
    brought = bring(root, dry_run=bool(argv))
    _report(brought, bool(argv))
    return 0


def bring(root: Path, dry_run: bool = False, unsettled=None) -> Brought:
    """Every entry of the store brought to the form, and every citation of a heading whose fragment
    changed re-aimed — but in a file Git holds uncommitted or untracked, which is left as it stands
    and named: an entry to bring once it is committed, a citation with where it answers now."""
    brought = Brought()
    entries, _, _ = questions._entries(root)
    names = corpus(root)
    left = set((unsettled or _unsettled)(root, [*names, *(f"{questions.EVIDENCE}/{read.identity}.md" for read in entries)]))
    writes: dict[str, str] = {}
    endings: dict[str, str] = {}
    changed: dict[str, dict[str, tuple[str, str]]] = {}
    owners_only: set[str] = set()
    for read in entries:
        if read.identity is None or posixpath.dirname(read.record) != questions.STORE:
            continue
        result = _brought(root, read)
        said = read.parts.get("owner")
        owner = questions.owner_named_alone(said.value) if said else None
        if result is None and owner is None:
            continue
        evidence = f"{questions.EVIDENCE}/{read.identity}.md"
        if left & {read.record, evidence}:
            brought.skipped.append(read.record)
            brought.held[read.record] = sorted(left & {read.record, evidence})
            continue
        if owner is not None:
            # The link's text on the owner's own line alone is rewritten, wherever the line breaks
            # or however it is spaced, so an entry otherwise in form keeps its bytes.
            text = result.entry if result is not None else _read(root / read.record) or ""
            lines = text.splitlines(keepends=True)
            alone, named = f"[{owner[0]}](", f"[{owner[0]} {owner[1]}]("
            at = said.line - 1
            if 0 <= at < len(lines) and alone in lines[at]:
                lines[at] = lines[at].replace(alone, named, 1)
                writes[read.record] = "".join(lines)
                brought.owners.append(read.record)
                if result is None:
                    owners_only.add(read.record)
            else:
                brought.owners_missed.append(read.record)
        if result is None:
            continue
        writes[read.record] = writes.get(read.record, result.entry)
        if result.evidence is not None:
            writes[evidence] = result.evidence
            endings[evidence] = _ending(root / read.record)
        if result.fragments:
            changed[read.record] = result.fragments
        brought.entries.append(read.record)
        brought.folded += [(read.record, heading) for heading in result.folded]
        brought.renamed += [(read.record, heading) for heading in result.renamed]
        brought.moved += [(read.record, heading) for heading in result.moved]
        if result.dropped:
            brought.dropped.append(read.record)
    # A heading an earlier run moved is cited where it stands now as well: what that run left in a
    # file then uncommitted is re-aimed by a run once the file is committed.
    for read in entries:
        if read.identity is None or posixpath.dirname(read.record) != questions.STORE:
            continue
        evidence = f"{questions.EVIDENCE}/{read.identity}.md"
        moved_text = writes.get(evidence) or _read(root / evidence)
        entry_text = writes.get(read.record) or _read(root / read.record)
        if moved_text is None or entry_text is None:
            continue
        kept = set(_fragments(entry_text))
        for fragment in _fragments(moved_text):
            if fragment not in kept:
                changed.setdefault(read.record, {}).setdefault(fragment, (evidence, fragment))
    # A document only cited keeps its bytes but for the citations, its line endings as they were.
    as_found: set[str] = set(owners_only)
    if changed:
        for name in dict.fromkeys([*names, *writes]):
            if not name.endswith(".md"):
                continue
            text = writes.get(name)
            if text is None:
                if (text := _read(root / name)) is None:
                    continue
                as_found.add(name)
            if name in left:
                with_citations_retargeted(text, lambda written: _named(brought.unaimed, name, written, _reaimed(root, name, written, changed)))
                continue
            count = [0]
            again = with_citations_retargeted(text, lambda written: _counted(count, _reaimed(root, name, written, changed)))
            if again != text:
                writes[name] = again
                brought.reaimed[name] = count[0]
    if not dry_run:
        for name, text in writes.items():
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            if name not in as_found:
                newline = _ending(path) if path.exists() else endings.get(name, "\n")
                text = text.replace("\r\n", "\n").replace("\n", newline)
            with path.open("w", encoding="utf-8", newline="") as handle:
                handle.write(text)
    return brought


def _brought(root: Path, read: questions.Entry) -> _Result | None:
    """The entry in form and its evidence with what moved appended, each changed fragment of the
    entry's old headings with the file and fragment it answers to now, and what was folded,
    renamed and moved; or `None` where the entry is in form already."""
    identity = read.identity
    whole = (root / read.record).read_text(encoding="utf-8").replace("\r\n", "\n")
    said = read.body.replace("\r\n", "\n")
    head = whole[: len(whole) - len(said)] if said and whole.endswith(said) else whole
    body = whole[len(head) :]
    evidence_path = root / questions.EVIDENCE / f"{identity}.md"
    has_evidence = evidence_path.exists()
    blocks, own_lines = _blocks(_tagged(body), identity)
    kept: dict[str, _Block] = {}
    folded: list[_Block] = []
    renamed: list[str] = []
    before: list[str] = []
    moved: list[_Block] = []
    merged: dict[str, str] = {}
    for block in blocks:
        if block.heading is None:
            stays, dated, _ = _dated_within(block)
            before = stays.lines if any(line.strip() for line in stays.lines) else []
            moved += dated
            continue
        named = _NAMED_FORM.match(block.heading) if block.level <= 2 and not _OPEN.search(block.heading) else None
        form = _FORM_NAMES[named.group(1)] if named else None
        if form is not None:
            if block.said() != form or form in kept:
                renamed.append(block.heading)
            lines = block.lines
            if block.heading != form[3:]:
                # The heading's own words stay, as the section's first line.
                lines = [f"**{block.heading}**\n\n" + "".join(lines).lstrip("\n")]
            # Decisions keep a dated heading among them where it stands, as a line of its own.
            stays, dated, held = _dated_within(_Block(form[3:], 2, lines, block.tag), hold=form == questions.DECISIONS)
            merged |= {tag: kept[form].tag if form in kept else block.tag for tag in held}
            if form in kept:
                joined = "".join(kept[form].lines).rstrip("\n") + "\n\n" + "".join(stays.lines).lstrip("\n")
                kept[form].lines = [joined]
                merged[block.tag] = kept[form].tag
            else:
                kept[form] = stays
            moved += dated
        elif _DATED.search(block.heading):
            moved.append(block)
        else:
            stays, dated, _ = _dated_within(block)
            folded.append(stays)
            moved += dated
    in_order = [block.said() for block in blocks if block.heading is not None and block.level <= 2]
    if (
        not (moved or folded or before or renamed or merged)
        and in_order == [section for section in questions.FORM if section in kept]
        and own_lines == ([f"Evidence: [{identity}](evidence/{identity}.md)"] if has_evidence else [])
        and _ends_with(body, own_lines)
    ):
        return None
    if before or folded:
        where = kept.get(questions.WHERE_IT_STANDS) or _Block(questions.WHERE_IT_STANDS[3:], 2, [])
        pieces = ["".join(before).strip("\n"), "".join(where.lines).strip("\n")]
        pieces += [f"### {block.heading}{block.tag}\n\n" + "".join(_shifted(block.lines, 1)).strip("\n") for block in folded]
        kept[questions.WHERE_IT_STANDS] = _Block(where.heading, 2, ["\n\n".join(piece for piece in pieces if piece) + "\n"], where.tag)
    entry_body = "".join(_rendered(kept[section]) for section in questions.FORM if section in kept).rstrip("\n")
    if moved or has_evidence:
        entry_body = (entry_body + "\n\n" if entry_body else "") + f"Evidence: [{identity}](evidence/{identity}.md)"
    entry = head.rstrip("\n") + ("\n\n" + entry_body if entry_body else "") + "\n"
    existing = evidence_path.read_text(encoding="utf-8").replace("\r\n", "\n") if has_evidence else f"# Evidence of {identity}\n\n{_MARK}\n"
    evidence = existing.rstrip("\n")
    evidence_name = f"{questions.EVIDENCE}/{identity}.md"
    for block in moved:
        promoted = _Block(block.heading, 2, _shifted(block.lines, 2 - block.level), block.tag)
        evidence += "\n\n" + _rendered(promoted, from_entry=read.record, to=evidence_name).rstrip("\n")
    evidence += "\n"
    old = _old_fragments(whole, _tagged(body))
    entry, in_entry = _untagged(entry)
    evidence, in_evidence = _untagged(evidence)
    fragments: dict[str, tuple[str, str]] = {}
    for tag, fragment in old.items():
        if tag in in_evidence:
            fragments[fragment] = (evidence_name, in_evidence[tag])
        elif tag in in_entry and in_entry[tag] != fragment:
            fragments[fragment] = (read.record, in_entry[tag])
        elif tag in merged and in_entry.get(merged[tag]) not in (None, fragment):
            fragments[fragment] = (read.record, in_entry[merged[tag]])
    entry = with_citations_retargeted(entry, lambda written: _own(written, fragments, read.record))
    return _Result(
        entry,
        evidence if moved else None,
        fragments,
        (["text before its first section"] if before else []) + [block.heading for block in folded],
        renamed,
        [block.heading for block in moved],
        bool(own_lines) and not has_evidence and not moved,
    )


def _tagged(body: str) -> str:
    """The body with each heading outside a fence carrying its own mark, numbered in order."""
    lines: list[str] = []
    number = 0
    for line, heading in _walk(body):
        if heading is not None:
            words = f"{heading.group('level')} {heading.group('text') or ''}".rstrip()
            line = words + f" \x00{number}\x00" + ("\n" if line.endswith("\n") else "")
            number += 1
        lines.append(line)
    return "".join(lines)


def _in_fence(text: str) -> list[bool]:
    """For each line of the text, whether a fence holds it, its own fence lines included."""
    flags: list[bool] = []
    fence: str | None = None
    for line in text.splitlines(keepends=True):
        bare = line.rstrip("\n")
        if fence is not None:
            if re.match(rf"^ {{0,3}}{re.escape(fence[0])}{{{len(fence)},}}\s*$", bare):
                fence = None
            flags.append(True)
            continue
        opening = _OPENING_FENCE.match(bare)
        if opening and not (opening.group("run")[0] == "`" and "`" in opening.group("info")):
            fence = opening.group("run")
            flags.append(True)
            continue
        flags.append(False)
    return flags


def _walk(text: str):
    """Each line of the text with its heading match, `None` for a line that is no heading or
    stands in a fence."""
    fence: str | None = None
    for line in text.splitlines(keepends=True):
        bare = line.rstrip("\n")
        if fence is not None:
            if re.match(rf"^ {{0,3}}{re.escape(fence[0])}{{{len(fence)},}}\s*$", bare):
                fence = None
            yield line, None
            continue
        opening = _OPENING_FENCE.match(bare)
        if opening and not (opening.group("run")[0] == "`" and "`" in opening.group("info")):
            fence = opening.group("run")
            yield line, None
            continue
        yield line, _HEADING.match(bare)


def _split(text: str) -> tuple[str, str]:
    """A heading's text and its mark, apart."""
    found = _TAG.search(text)
    return (text[: found.start()] + text[found.end() :], f" \x00{found.group(1)}\x00") if found else (text, "")


def _blocks(body: str, identity: str) -> tuple[list[_Block], list[str]]:
    """The body cut at each heading of level two or above, a fence's lines never a heading; and
    the lines naming the entry's own evidence, taken out wherever they stand. A line naming
    another file stays where it is, for the check to name."""
    blocks = [_Block(None, 0, [])]
    own: list[str] = []
    for (line, heading), fenced in zip(_walk(body), _in_fence(body)):
        bare = line.rstrip("\n")
        evidence = questions._EVIDENCE_LINE.match(bare)
        if not fenced and evidence and evidence.group("file") == f"{identity}.md":
            own.append(bare)
            continue
        if heading is not None and len(heading.group("level")) <= 2:
            text, tag = _split((heading.group("text") or "").strip())
            blocks.append(_Block(text.strip(), len(heading.group("level")), [], tag))
            continue
        blocks[-1].lines.append(line)
    return blocks, own


def _dated_within(block: _Block, hold: bool = False) -> tuple[_Block, list[_Block], list[str]]:
    """A section without its dated headings, and each dated heading with what stands under it
    until a heading of its level or above; held, each dated heading stays where it stands as a
    line of its own words in bold instead, and its mark is named."""
    stays: list[str] = []
    moved: list[_Block] = []
    held: list[str] = []
    current: _Block | None = None
    for line, heading in _walk("".join(block.lines)):
        if heading is not None:
            level = len(heading.group("level"))
            text, tag = _split((heading.group("text") or "").strip())
            if current is not None and level <= current.level:
                current = None
            if current is None and _DATED.search(text):
                if hold:
                    stays.append(f"**{text.strip()}**\n")
                    held.append(tag)
                    continue
                current = _Block(text.strip(), level, [], tag)
                moved.append(current)
                continue
        (current.lines if current is not None else stays).append(line)
    return _Block(block.heading, block.level, stays, block.tag), moved, held


def _shifted(lines: list[str], by: int) -> list[str]:
    """The lines with each heading outside a fence `by` levels lower, kept within three to six."""
    if by == 0:
        return lines
    result = []
    for line, heading in _walk("".join(lines)):
        if heading is not None:
            level = min(max(len(heading.group("level")) + by, 3), 6)
            line = f"{'#' * level} {heading.group('text') or ''}".rstrip() + ("\n" if line.endswith("\n") else "")
        result.append(line)
    return result


def _rendered(block: _Block, from_entry: str | None = None, to: str | None = None) -> str:
    """A block's text, its heading first; moved from an entry to its evidence, its citations
    re-aimed from the evidence's folder."""
    text = "".join(block.lines).strip("\n")
    if from_entry is not None and to is not None:
        text = with_citations_retargeted(text, lambda written: _rebased(written, from_entry, to))
    heading = f"{'#' * block.level} {block.heading}{block.tag}\n\n" if block.heading is not None else ""
    return heading + (text + "\n\n" if text else "")


def _old_fragments(whole: str, tagged_body: str) -> dict[str, str]:
    """Each body heading's mark with the fragment it answered to in the entry as it stood."""
    plain = _fragments(whole)
    head_count = len(plain) - sum(1 for _, heading in _walk(tagged_body) if heading is not None)
    marks = [_split((heading.group("text") or "").strip())[1] for _, heading in _walk(tagged_body) if heading is not None]
    return {mark: plain[head_count + index] for index, mark in enumerate(marks)}


def _untagged(text: str) -> tuple[str, dict[str, str]]:
    """The text with every mark taken off, and each mark with the fragment its heading answers to
    there."""
    seen: dict[str, int] = {}
    found: dict[str, str] = {}
    lines: list[str] = []
    for line, heading in _walk(text):
        if heading is not None:
            words, mark = _split((heading.group("text") or "").strip())
            slug = _slug(words)
            count = seen.get(slug, 0)
            seen[slug] = count + 1
            if mark:
                found[mark] = slug if count == 0 else f"{slug}-{count}"
        lines.append(line)
    # No mark outlives the run, whatever line it stands on.
    return _TAG.sub("", "".join(lines)), found


def _fragments(text: str) -> list[str]:
    """Each heading's fragment in order, as the host renders them, a repeat numbered from its
    second."""
    seen: dict[str, int] = {}
    result: list[str] = []
    for _, heading in _walk(text):
        if heading is None:
            continue
        slug = _slug((heading.group("text") or "").strip())
        count = seen.get(slug, 0)
        seen[slug] = count + 1
        result.append(slug if count == 0 else f"{slug}-{count}")
    return result


def _slug(text: str) -> str:
    """A heading's fragment as the host renders it: a link's words in place of the link, lower
    case, punctuation dropped, each space a hyphen."""
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return re.sub(r"[^\w\- ]", "", text.strip().lower()).replace(" ", "-")


def _rebased(written: str, source: str, destination: str) -> str | None:
    """A relative citation carried from the entry to its evidence, aimed at the same file; a
    fragment alone, at the entry it was written in."""
    if written.startswith("#"):
        return posixpath.relpath(source, posixpath.dirname(destination)) + written
    target = target_of(written)
    if target.elsewhere or target.absolute or not target.path:
        return None
    resolved = posixpath.normpath(posixpath.join(posixpath.dirname(source), target.path))
    return target.aimed_at(posixpath.relpath(resolved, posixpath.dirname(destination)))


def _own(written: str, fragments: dict[str, tuple[str, str]], record: str) -> str | None:
    """The entry's own citation of one of its headings whose fragment changed, aimed anew."""
    if not written.startswith("#") or written[1:] not in fragments:
        return None
    where, fragment = fragments[written[1:]]
    return f"#{fragment}" if where == record else f"{posixpath.relpath(where, posixpath.dirname(record))}#{fragment}"


def _reaimed(root: Path, citing: str, written: str, changed: dict[str, dict[str, tuple[str, str]]]) -> str | None:
    """A citation of an entry's heading whose fragment changed, aimed at where it answers now."""
    target = target_of(written)
    if target.elsewhere or not target.fragment:
        return None
    record = cited_record(root, citing, target)
    if record not in changed or target.fragment[1:] not in changed[record]:
        return None
    where, fragment = changed[record][target.fragment[1:]]
    if target.absolute:
        aimed = target.aimed_at(target.path[: len(target.path) - len(record)] + where)
    else:
        aimed = target.aimed_at(posixpath.relpath(where, posixpath.dirname(citing) or "."))
    return aimed[: len(aimed) - len(target.fragment)] + "#" + fragment


def _counted(count: list[int], written: str | None) -> str | None:
    if written is not None:
        count[0] += 1
    return written


def _named(unaimed: list[tuple[str, str, str]], citing: str, written: str, aimed: str | None) -> None:
    """A citation left as it stands in a file not the run's to write, named with where it answers
    now; the text is not rewritten."""
    if aimed is not None:
        unaimed.append((citing, written, aimed))


def _unsettled(root: Path, names: list[str]) -> list[str]:
    """The files among `names` Git holds changes of, or does not track: another session's work,
    perhaps, in a checkout many share."""
    # No optional lock: a status that refreshed the index would hold it against another session's commit.
    said = subprocess.run(
        ["git", "--no-optional-locks", "status", "--porcelain", "-z", "--untracked-files=all", "--", "."],
        cwd=root, capture_output=True, encoding="utf-8", check=True,
    )
    # Status names paths from the repository's top; the run names them from its root, which may stand below.
    prefix = subprocess.run(
        ["git", "rev-parse", "--show-prefix"], cwd=root, capture_output=True, encoding="utf-8", check=True
    ).stdout.strip()
    fields = iter(said.stdout.split("\0"))
    held: set[str] = set()
    for entry in fields:
        if len(entry) > 3:
            held.add(entry[3:])
            # A rename or a copy names the path it came from in the field after.
            if "R" in entry[:2] or "C" in entry[:2]:
                held.add(next(fields, ""))
    return sorted({path[len(prefix):] for path in held if path.startswith(prefix)} & set(names))


def _ends_with(body: str, own: list[str]) -> bool:
    """The body's last line is the one naming its evidence, where it names any."""
    lines = [line for line in body.split("\n") if line.strip()]
    return not own or lines[-1] == own[-1]


def _ending(path: Path) -> str:
    """The file's line ending where every line ends alike in CRLF; a newline otherwise."""
    raw = path.read_bytes() if path.exists() else b""
    return "\r\n" if raw.count(b"\n") and raw.count(b"\n") == raw.count(b"\r\n") else "\n"


def _read(path: Path) -> str | None:
    try:
        with path.open(encoding="utf-8", newline="") as handle:
            return handle.read()
    except (OSError, UnicodeDecodeError):
        return None


def _report(brought: Brought, dry_run: bool) -> None:
    print(f"{'would bring' if dry_run else 'brought'} {len(brought.entries)} entries to the form")
    for record in brought.entries:
        print(f"  {record}")
    if brought.reaimed:
        print(f"citations re-aimed: {sum(brought.reaimed.values())} in {len(brought.reaimed)} files")
    for title, rows in (
        ("folded into `Where it stands` as written, for the tree's sessions to write it whole:", brought.folded),
        ("renamed to the form section its heading opens with, a second one joined to the first:", brought.renamed),
        ("moved to the evidence beside the entry, for the tree's sessions to say in `Where it stands` what of it holds now:", brought.moved),
    ):
        if rows:
            print(title)
            for record, heading in rows:
                print(f"  {record}: {heading}")
    if brought.dropped:
        print("the line naming the evidence taken out, no file standing beside the entry:")
        for record in brought.dropped:
            print(f"  {record}")
    if brought.owners:
        print("an owner named by its record's id alone, given its slug:")
        for record in brought.owners:
            print(f"  {record}")
    if brought.owners_missed:
        print("an owner named by its record's id alone, its line not found where the store read it; mend it by hand:")
        for record in brought.owners_missed:
            print(f"  {record}")
    if brought.skipped:
        print("left as they stand, they or their evidence uncommitted or untracked; run again once they are committed:")
        for record in brought.skipped:
            print(f"  {record}, held: {', '.join(brought.held.get(record, []))}")
    if brought.unaimed:
        print("citations left as they stand in files uncommitted or untracked, for whoever holds each to re-aim:")
        for citing, written, aimed in brought.unaimed:
            print(f"  {citing}: {written} -> {aimed}")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:], Path(__file__).resolve().parents[3]))
