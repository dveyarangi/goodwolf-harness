# Mechanism: harness
"""Core reaches a tree that is not its own repository, from a fresh clone of that repository at a ref.

    python .agents/scripts/gw/harness.py <target> --install [--from REPOSITORY] [--at REF]
    python .agents/scripts/gw/harness.py <target> --update [--overwrite] [--from REPOSITORY] [--at REF]
    python .agents/scripts/gw/harness.py <target> --check [--from REPOSITORY]
    python .agents/scripts/gw/harness.py <target> --links
    python .agents/scripts/gw/harness.py <target> --pre-push [REMOTE] < <the ref lines Git hands a pre-push hook>

The source is always the repository, its history cloned into a temporary directory without a
checkout, the files' contents left out until they are read through git, so what a recipient
receives is what a commit holds and never a working tree. What ships is every file under the core
directory at the ref plus the entry file, the host stub, the license and the front page,
transformed in memory before a byte is written: the origin's local mechanisms left behind with
every file of theirs, their blocks and the origin's own local blocks removed, every straw-dog
wrapper and every TODO's question binding sheared with its content kept, the entry file's announce
line stamped `<repository>@<ref>, <date>`, and the result held to the leak rule the origin's check
applies. That line is the recipient's only revision record; a check clones the announced ref again
and compares. Every refusal writes nothing. A loader link the platform refuses to create is not a
refusal: everything else lands, and the report carries the exact command for the person. The
contract is the architecture's and the harness mechanism's doc's.
"""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True  # a run from inside a recipient leaves nothing beside its scripts

import io  # noqa: E402
import json  # noqa: E402
import os  # noqa: E402
import re  # noqa: E402
import secrets  # noqa: E402
import shutil  # noqa: E402
import stat  # noqa: E402
import subprocess  # noqa: E402
import tempfile  # noqa: E402
import time  # noqa: E402
from dataclasses import dataclass, field  # noqa: E402
from datetime import datetime, timezone  # noqa: E402
from pathlib import Path  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))

import before_tool  # noqa: E402  (path set just above)
import inject_rules  # noqa: E402
import personal  # noqa: E402
import product  # noqa: E402
import questions  # noqa: E402
from docs_corpus import (  # noqa: E402
    ANNOUNCE,
    ENTRY_FILE,
    RETIRED_TAG,
    SCRIPTS,
    TODO_QUESTION,
    UnreadableCode,
    announced,
    corpus,
    docs_mentioned,
    docs_mentioned_in_code,
    without_code,
)
from mechanisms import (  # noqa: E402
    FRONT_PAGE as INSTALLED_FRONT_PAGE,
    PAINTED_DOORS,
    TESTS,
    declared_by,
    LocalFiles,
    local_files,
    named_files,
    rule_targets,
)
from straw_dogs import TAG  # noqa: E402

CORE = ".agents/"
HOST_STUB = "CLAUDE.md"
LICENSE = "LICENSE"
INSTALLED_LICENSE = f"{CORE}LICENSE"
LOCAL_FILE = inject_rules.LOCAL_FILE
LINKS = (".claude/skills", ".cursor/skills")
# The interpreter every core hook runs under, one line in the clone's Git directory: per clone by
# construction, so no commit carries a path that is true on one machine only.
INTERPRETER_RECORD = "gw-interpreter"
LINK_TARGET = "../.agents/skills"
SKILLS = ".agents/skills"
HARNESS_SKILL = f"{SKILLS}/harness/SKILL.md"
# The harness mechanism's own shelf of hook entries, each file at its host file's path like the
# questions mechanism's: wired only where the target lists files closed to agents, since its one
# entry is a call before every tool.
OWN_HOOKS = f"{SKILLS}/harness/hooks/"
FRONT_PAGE = "README.md"
REPOSITORY = re.compile(r"^Repository: (?P<url>\S+)[ \t]*(?:\r?\n|\Z)", re.M)
MODES = ("--install", "--update", "--check", "--links")
# Set by the installer that hands an install or an update on, so the incoming ref's own runs it
# and hands it on to nobody. Its name keeps UPDATE: an older installer sets it, the incoming one
# reads it.
HANDED_OFF = "GOODWOLF_UPDATE_HANDED_OFF"
# Set beside it: the clone the run is handed with, so the source is cloned once. An installer that
# does not know it clones the source itself.
LENT_CLONE = "GOODWOLF_SOURCE_CLONE"
_USAGE = (
    "usage: harness.py <target> --install [--replace-clone] [--from REPOSITORY] [--at REF]\n"
    "       harness.py <target> --update [--overwrite] [--from REPOSITORY] [--at REF]\n"
    "       harness.py <target> --check [--from REPOSITORY]\n"
    "       harness.py <target> --links [--line]\n"
    "       harness.py <target> --pre-push [REMOTE]  (the ref lines on standard input)"
)


class Refused(Exception):
    """Something that must not be written past. The message says which step and what to settle."""


@dataclass(frozen=True)
class Ref:
    """One commit of the repository, as the announce line will name it."""

    repository: str
    commit: str
    announced: str
    date: str

    @property
    def stamp(self) -> str:
        return f"Entry contract: {self.repository}@{self.announced}, {self.date}."

    def as_record(self) -> dict:
        return {"repository": self.repository, "commit": self.commit, "announced": self.announced, "date": self.date}


@dataclass
class Report:
    """What one run did, in the order it did it. `arrived` is the gate's verdict and nothing else's."""

    target: str
    mode: str
    repository: str
    ref: dict | None = None
    written: list[str] = field(default_factory=list)
    replaced: list[str] = field(default_factory=list)
    deleted: list[str] = field(default_factory=list)
    own: list[str] = field(default_factory=list)
    links: list[dict] = field(default_factory=list)
    pending: list[str] = field(default_factory=list)
    injected: list[dict] = field(default_factory=list)
    gates: dict = field(default_factory=dict)
    excluded: list[str] = field(default_factory=list)
    links_resolve: dict = field(default_factory=dict)
    interpreter: dict = field(default_factory=dict)
    hook: dict = field(default_factory=dict)
    notes: list[str] = field(default_factory=list)
    refusals: list[str] = field(default_factory=list)
    arrived: bool = False

    def as_record(self) -> dict:
        record = dict(self.__dict__)
        if not self.hook:
            del record["hook"]
        if self.mode == "links":
            # No gate ran: a verdict printed false would read as an install that failed.
            for verdict in ("arrived", "gates", "ref"):
                del record[verdict]
        return record


def main(argv: list[str]) -> int:
    if len(argv) in (2, 3) and argv[1] == "--pre-push":
        return pre_push(Path(argv[0]), argv[2] if len(argv) == 3 else "", sys.stdin.read())
    if argv[1:] == ["--links", "--line"]:
        return links_at_start(Path(argv[0]))
    parsed = _parsed(argv)
    if parsed is None:
        print(_USAGE)
        return 2
    target, mode, overwrite, replace_clone, repository, ref = parsed
    report = Report(target, mode[2:], repository or "")
    try:
        if mode == "--links":
            link(Path(target), report)
        else:
            if repository is None:
                repository = report.repository = home()
            with Source(repository) as source:
                handing = mode in ("--install", "--update")
                if handing and HANDED_OFF not in os.environ:
                    return _handed_off(source, source.resolve(ref or "HEAD"), target, mode, overwrite, replace_clone)
                if handing:
                    report.notes.append(
                        f"the {mode[2:]} ran {source.resolve(ref or 'HEAD').announced}'s own installer, "
                        f"handed the run by {os.environ[HANDED_OFF]}"
                    )
                run(Path(target), mode, overwrite, source, ref, report, replace_clone)
    except Refused as refusal:
        report.refusals.append(str(refusal))
    print(json.dumps(report.as_record(), indent=2))
    if mode == "--links":
        return 0 if not report.pending and not report.refusals else 1
    return 0 if report.arrived else 1


def _handed_off(source: Source, wanted: Ref, target: str, mode: str, overwrite: bool, replace_clone: bool) -> int:
    """An install or an update run by the incoming ref's own installer, from that ref's core
    unpacked beside the clone: the running installer is as old as the clone or the tree it came
    from and cannot know what a later ref brings, while the incoming one reads what an earlier one
    left. Pinned to the resolved commit, so both read one ref; its report is the run's."""
    with tempfile.TemporaryDirectory(prefix="harness-incoming-") as scratch:
        incoming = Path(scratch)
        for path, data in source.files(wanted).items():
            (incoming / path).parent.mkdir(parents=True, exist_ok=True)
            (incoming / path).write_bytes(data)
        script = incoming / SCRIPTS / "harness.py"
        if not script.is_file():
            raise Refused(f"{mode[2:]}: {wanted.announced} holds no {SCRIPTS}harness.py to run the {mode[2:]}")
        arguments = [target, mode, "--from", source.repository, "--at", wanted.commit]
        flags = [*(["--overwrite"] if overwrite else []), *(["--replace-clone"] if replace_clone else [])]
        handed = subprocess.run(
            [sys.executable, str(script), *arguments, *flags],
            capture_output=True, encoding="utf-8", errors="replace",
            env={**os.environ, **source.loan(), HANDED_OFF: "the tree's installer" if mode == "--update" else "the clone's installer"},
        )
    print(handed.stdout, end="")
    print(handed.stderr, end="", file=sys.stderr)
    return handed.returncode


def link(target: Path, report: Report) -> None:
    """The per-clone step: a clone of a tree that holds core has no loader links, no interpreter
    record and no `pre-push` until this makes them, from the tree's own copy, with no source and no
    network. The links are the install's link step run alone; a pending one is the same accepted
    state, and the exit says it is left."""
    target = _work_tree_root(target, source=None)
    if not (target / SKILLS).is_dir():
        raise Refused(f"links: {target} holds no {SKILLS} — --install first")
    plan = _link_plan(target)
    _make_links(target, plan, report)
    _exclude_links(target, plan, report)
    _record_interpreter(target, report)
    _write_push_hook(target, report)
    report.links_resolve = _links_resolve(target)


def links_at_start(target: Path) -> int:
    """The link step a session's start runs in a worktree whose host link is missing: the loader
    links and their exclude entries alone — the interpreter record and the `pre-push` hook are the
    clone's, which `--links` writes once — and one line for the wake, or nothing. A host reads its
    skills before its start hook runs, so links made now load from the next session. It never
    fails the hook: a refusal, or a file it cannot write, is its line."""
    report = Report(str(target), "links", "")
    try:
        target = _work_tree_root(target, source=None)
        plan = _link_plan(target)
        _make_links(target, plan, report)
        _exclude_links(target, plan, report)
    except (Refused, OSError) as refusal:
        print(f"links: {refusal}")
        return 0
    line = _start_line(report)
    if line:
        print(line)
    return 0


def _start_line(report: Report) -> str:
    """What the wake says of the links a start made: the commands where the platform refused one,
    joined so the line runs pasted whole in the platform's shell — `cmd` takes `&`, a POSIX shell
    `&&` — the next session where one was made, nothing where all stood."""
    if report.pending:
        joined = (" & " if os.name == "nt" else " && ").join(report.pending)
        where = "in an elevated command prompt" if os.name == "nt" else "in a shell"
        return f"This worktree's skills are not linked; run once, {where}: {joined}"
    if any(entry["state"] in ("made", "repointed") for entry in report.links):
        return "The skills are linked now and load from this worktree's next session."
    return ""


def run(
    target: Path, mode: str, overwrite: bool, source: Source, ref: str | None, report: Report,
    replace_clone: bool = False,
) -> None:
    """The sequence: refuse what cannot be satisfied, copy, stamp, link, inject, then the gate.

    Replacing a clone: what a host makes of *install <url> here* in an empty folder is the
    origin cloned into it, and the agent may not delete what it cloned. A clean clone of the
    repository holds nothing of the person's, so it is turned into an install in place — the
    shipment built first, at the clone's own commit, then the tree emptied, a repository begun
    afresh, and the install run as into an empty folder."""
    if mode == "--install":
        _initialise_if_empty(target.resolve(), report)
    target = _work_tree_root(target, source, replace_clone)
    if mode == "--check":
        wanted = _announced_ref(target, source, required=True)
        shipment = Shipment.earlier(source, wanted)
        report.ref = wanted.as_record()
        _gate(target, shipment, report)
        return
    head = _clean_clone_head(target) if replace_clone else "HEAD"
    wanted = source.resolve(ref or head)
    report.ref = wanted.as_record()
    shipment = Shipment.at(source, wanted)
    if mode == "--install":
        if replace_clone:
            _replace_clone(target, report)
        _refuse_unless_empty(target, shipment)
        previous = None
    else:
        previous = _refuse_unless_updatable(target, source, shipment, overwrite, report)
    _refuse_a_list_under_both_names(target)
    if mode == "--install":
        _refuse_a_file_under_the_lists_name(target)
    plan = _link_plan(target)
    wiring = _wiring_plan(target, shipment, previous)
    _refuse_unless_injectable(target, shipment, previous)
    _carry_the_list(target)
    _write(target, shipment, previous, report)
    _drop_the_former_list(target, report)
    _seed_store(target, report)
    _seed_product_document(target, report)
    report.written += inject_rules.seed_local(target)
    _write_wiring(target, wiring, report)
    _make_links(target, plan, report)
    _exclude_links(target, plan, report)
    _record_interpreter(target, report)
    _inject(target, report)
    _gate(target, shipment, report)


def _parsed(argv: list[str]) -> tuple[str, str, bool, bool, str | None, str | None] | None:
    """Exactly one target, one mode, and the options each mode admits; anything else is usage.

    An absent `--from` stays absent rather than defaulting here: the default is read from the
    harness skill, and a run that was given a repository must never need a skill to be there.
    """
    words: list[str] = []
    modes: list[str] = []
    overwrite = False
    replace_clone = False
    repository = None
    ref = None
    operands = list(argv)
    while operands:
        operand = operands.pop(0)
        if operand in MODES:
            modes.append(operand)
        elif operand == "--overwrite":
            overwrite = True
        elif operand == "--replace-clone":
            replace_clone = True
        elif operand in ("--from", "--at") and operands:
            value = operands.pop(0)
            if operand == "--from":
                repository = value
            else:
                ref = value
        elif operand.startswith("-"):
            return None
        else:
            words.append(operand)
    if len(words) != 1 or len(modes) != 1:
        return None
    mode = modes[0]
    if overwrite and mode != "--update":
        return None
    if ref is not None and mode == "--check":
        return None
    if mode == "--links" and (repository is not None or ref is not None):
        return None
    if replace_clone and mode != "--install":
        return None
    return words[0], mode, overwrite, replace_clone, repository, ref


# --- the source ------------------------------------------------------------------------------


def home() -> str:
    """Where core comes from, read from the one line that authors it — the harness skill beside
    this script. No constant: the line is the only authored home, so a fork edits it once and
    everything the fork installs names the fork."""
    skill = Path(__file__).resolve().parents[3] / HARNESS_SKILL  # the tree this script sits in
    if not skill.is_file():
        raise Refused(f"source: {HARNESS_SKILL} is not beside this script; name the repository with --from")
    named = REPOSITORY.findall(_read(skill))
    if len(named) != 1:
        found = "no Repository line" if not named else f"{len(named)} Repository lines"
        raise Refused(f"source: {HARNESS_SKILL} holds {found}; name the repository with --from")
    return named[0]


def resolved(repository: str) -> str:
    """What a recipient is told, from what this run was given: a URL verbatim, a path as an
    absolute one, so a recipient installed from a clone on disk holds no path relative to where
    somebody once stood."""
    local = Path(repository)
    return local.resolve().as_posix() if local.exists() else repository


class Source:
    """The repository, cloned without a checkout for one run, read through git only.

    A checkout would let `core.autocrlf` and `core.symlinks` rewrite what ships; reading blobs
    keeps every byte the commit holds. GitHub serves no fetch by a short commit, so the clone
    holds every commit and any ref — branch, tag, short or full commit — resolves locally; the
    files' contents, most of what the repository weighs, are left out and fetched as they are read. A
    source that cannot leave them out sends them, and nothing is fetched after.
    """

    def __init__(self, repository: str) -> None:
        self.repository = repository
        self.name = repository_name(repository)
        self._clone: Path | None = None
        self._lent = False

    def __enter__(self) -> Source:
        # Taken off as it is read: the loan is this run's, never a child's.
        lent = os.environ.pop(LENT_CLONE, "")
        if lent:
            self._clone, self._lent = Path(lent), True
            return self
        self._clone = Path(tempfile.mkdtemp(prefix="harness-")).resolve()
        cloned = subprocess.run(
            ["git", "clone", "--quiet", "--no-checkout", "--filter=blob:none", self.repository, str(self._clone)],
            capture_output=True,
            encoding="utf-8",
        )
        if cloned.returncode != 0:
            raise Refused(f"clone: {self.repository} could not be cloned — {cloned.stderr.strip()}")
        return self

    def __exit__(self, *_: object) -> None:
        if self._clone is not None and not self._lent:
            shutil.rmtree(self._clone, onexc=_writable_then_retry)

    def loan(self) -> dict[str, str]:
        """What a child run reads this clone by instead of making its own."""
        return {LENT_CLONE: str(self._clone)}

    def resolve(self, ref: str) -> Ref:
        commit = self._commit(ref)
        if commit is None:
            raise Refused(f"ref: {ref} does not resolve in {self.repository}")
        return Ref(self.name, commit, self._tag(commit) or self._short(commit), self._date(commit))

    def files(self, ref: Ref) -> dict[str, bytes]:
        """Every file under the core directory at the commit, plus the entry file, the host stub,
        the license and the front page, as the commit holds them: nothing else
        travels — not the local file, not `docs/`.

        The license and the front page are the source's root files, placed under the core
        directory because a recipient's root is its own: the license's notice must go with every
        copy, and the front page beside the harness skill is what an installing agent introduces
        the harness from. A ref from before either lacks it, and ships without."""
        shipped = (CORE.rstrip("/"), ENTRY_FILE, HOST_STUB)
        files = self._held(ref, (*shipped, LICENSE, FRONT_PAGE))
        for path in shipped:
            if path not in files and not any(name.startswith(f"{path}/") for name in files):
                raise Refused(f"read: {self.repository} at {ref.announced} holds no {path}")
        for root_file, installed in ((LICENSE, INSTALLED_LICENSE), (FRONT_PAGE, INSTALLED_FRONT_PAGE)):
            if root_file in files:
                files[installed] = files.pop(root_file)
        return files

    # What follows reads the clone, and is all that does: the choices above are made on what it
    # returns, so a source held some other way answers these and inherits the rest.

    def _commit(self, ref: str) -> str | None:
        return self._git("rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}")

    def _tag(self, commit: str) -> str | None:
        return self._git("describe", "--tags", "--exact-match", commit)

    def _short(self, commit: str) -> str:
        return self._git("rev-parse", "--short", commit) or commit[:7]

    def _date(self, commit: str) -> str:
        return self._git("log", "-1", "--format=%cs", commit) or ""

    def _held(self, ref: Ref, paths: tuple[str, ...]) -> dict[str, bytes]:
        """Every file at or under the paths, as the commit holds them — a blob is never smudged; a
        path the commit lacks gives none. Read by one process: sixty files, one `cat-file` each,
        cost more than the clone."""
        listed = self._git("ls-tree", "-r", "-z", ref.commit, "--", *paths) or ""
        entries = [entry.partition("\t") for entry in listed.split("\0") if entry]
        # A link and a submodule are no files, though one is held as a blob.
        named = {path: kind.split()[2] for kind, _, path in entries if kind.startswith("100")}
        self._bring(ref, paths)
        read = subprocess.run(
            ["git", "-C", str(self._clone), "cat-file", "--batch"],
            input="".join(f"{blob}\n" for blob in named.values()).encode(), capture_output=True,
        )
        files: dict[str, bytes] = {}
        said = io.BytesIO(read.stdout)
        for path, blob in named.items():
            head = said.readline().split()
            if len(head) != 3:
                raise Refused(
                    f"read: {path} of {self.repository} at {ref.announced} could not be read — "
                    f"{read.stderr.decode(errors='replace').strip() or f'{blob} is missing'}"
                )
            files[path] = said.read(int(head[2]))
            said.readline()
        return files

    def _bring(self, ref: Ref, paths: tuple[str, ...]) -> None:
        """What the clone lacks of the paths, fetched in one trip. A trip that fails is not the
        run's end: Git fetches what it still lacks as it is read, one trip a file."""
        # Asked of the commit's tree: a commit that touched none of the paths would list nothing.
        tree = self._git("rev-parse", f"{ref.commit}^{{tree}}") or ref.commit
        walked = self._git("rev-list", "--objects", "--missing=print", tree, "--", *paths) or ""
        lacking = [line[1:] for line in walked.splitlines() if line.startswith("?")]
        if lacking:
            subprocess.run(
                ["git", "-C", str(self._clone), "-c", "fetch.negotiationAlgorithm=noop", "-c", "gc.auto=0", "fetch", "--quiet",
                 "origin", "--no-tags", "--no-write-fetch-head", "--recurse-submodules=no", "--filter=blob:none", "--stdin"],
                input="".join(f"{blob}\n" for blob in lacking).encode(), capture_output=True,
            )

    def _git(self, *arguments: str) -> str | None:
        done = subprocess.run(
            ["git", "-C", str(self._clone), *arguments], capture_output=True, encoding="utf-8"
        )
        return done.stdout.strip() if done.returncode == 0 else None


def repository_name(repository: str) -> str:
    """The last segment of a URL or path, without `.git`: what the announce line calls it."""
    trimmed = repository.replace("\\", "/").rstrip("/")
    name = trimmed.rsplit("/", 1)[-1]
    return name[:-4] if name.endswith(".git") else name


def _writable_then_retry(function, path, _excinfo) -> None:
    # Git leaves its objects read-only; on Windows that alone makes `rmtree` fail.
    os.chmod(path, stat.S_IWRITE)
    function(path)


# --- what ships ------------------------------------------------------------------------------


@dataclass(frozen=True)
class Shipment:
    """The manifest at one ref, transformed — and, when it is about to ship, held to the leak rule —
    before anything is written."""

    ref: Ref
    files: dict[str, str]

    @classmethod
    def at(cls, source: Source, ref: Ref) -> Shipment:
        files = _transformed(source, ref, held=True)
        if HARNESS_SKILL not in files:
            raise Refused(f"ship: {ref.announced} has no {HARNESS_SKILL}; this is not the harness")
        _refuse_unless_the_roots_are_said(files, ref)
        _refuse_unless_the_product_document_is_said(files, ref)
        return cls(ref, files)

    @classmethod
    def earlier(cls, source: Source, ref: Ref) -> Shipment:
        """What a ref a recipient announces shipped, read to compare its copy against and to know
        what has left the manifest since. It is never shipped again, so today's shipping rules —
        the leak rule, the Repository line, the shelves a fresh tree is seeded from — do not hold
        it: a ref installed before a rule existed would otherwise strand every tree that took
        it."""
        return cls(ref, _transformed(source, ref, held=False))


def _transformed(source: Source, ref: Ref, held: bool) -> dict[str, str]:
    held_at_the_ref: dict[str, str] = {}
    not_text: dict[str, UnicodeDecodeError] = {}
    for path, raw in source.files(ref).items():
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError as error:
            not_text[path] = error
            continue
        # Core's text is LF, as its .gitattributes says; a carriage return a Windows tool left in
        # a commit would otherwise stand where the block stripper expects a newline and stop
        # every install. Normalised here, once, for every reader of the shipment.
        held_at_the_ref[path] = text.replace(chr(13) + chr(10), chr(10))
    local = local_files(held_at_the_ref, held_at_the_ref.__getitem__)
    for path, error in not_text.items():
        # Only what ships must be text: a local mechanism's file stays, whatever it holds.
        if not local.owner_of(path):
            raise Refused(f"ship: {path} at {ref.announced} is not UTF-8 — {error}") from error
    staying = _staying(held_at_the_ref, local)
    if held:
        _refuse_what_leans_on_a_local_mechanism(held_at_the_ref, staying)
    told = resolved(source.repository)
    files = {
        path: shipped(path, text, ref, told, held, local.mechanisms)
        for path, text in held_at_the_ref.items()
        if path not in staying
    }
    if ENTRY_FILE not in files:
        raise Refused(f"ship: {ref.announced} has no {ENTRY_FILE}; this is not the harness")
    return files


def _staying(held_at_the_ref: dict[str, str], local: LocalFiles) -> dict[str, str]:
    """The files that do not travel, each with the local mechanism it is of: an origin's own
    mechanism is its project's, as a recipient's is, and reserves nothing in another tree. The
    shape check's reading says which files those are."""
    return {path: slug for path in held_at_the_ref if (slug := local.owner_of(path))}


def _refuse_what_leans_on_a_local_mechanism(held_at_the_ref: dict[str, str], staying: dict[str, str]) -> None:
    """A declaration that ships and still names a file that stays, or a rules file that ships
    and installs into one, would arrive pointing at nothing; the origin's shape check says the
    same before a ship does."""
    for path, text in held_at_the_ref.items():
        if path in staying:
            continue
        if declared_by(path) is not None:
            leans_on = named_files(text)
        elif _is_rules_file(path):
            leans_on = rule_targets(text)
        else:
            continue
        for named in leans_on:
            if named in staying:
                raise Refused(
                    f"ship: {path} names {named}, a file of {staying[named]}, a local mechanism, which does not ship"
                )


def shipped(path: str, text: str, ref: Ref, told: str, held: bool = True, local: tuple[str, ...] = ()) -> str:
    """One file as a recipient receives it. The order matters: local blocks, and the blocks of
    the origin's local mechanisms, are found by their tag before the shear could touch a wrapper
    around them, and the leak rule reads the text a recipient will. A stamped source is not a citation, which `docs_corpus` settles for every
    reader of it rather than each one blanking the line for itself. Unheld, the file is read as an
    earlier ref shipped it: the same transformation, and none of today's refusals."""
    if path.endswith(".md"):
        text = without_blocks_of(path, text, (inject_rules.LOCAL, *local))
        text = sheared(path, text)
        if path == ENTRY_FILE:
            text = stamped(text, ref)
        if path == HARNESS_SKILL and (held or REPOSITORY.search(text)):
            text = repository_stamped(text, ref, told)
        # The front page is the origin's own document, not core text: it ships as written, its
        # links the origin's, and the leak rule does not read it.
        if held and path != INSTALLED_FRONT_PAGE:
            _refuse_leaks(path, [seen.path for seen in docs_mentioned(Path("."), path, text) if not seen.instance_owned])
    elif path.endswith(".py"):
        text = todo_bindings_sheared(text)
        if held and not path.startswith(TESTS):
            try:
                _refuse_leaks(path, [seen.path for seen in docs_mentioned_in_code(text)])
            except UnreadableCode as error:
                raise Refused(f"ship: {path} could not be read for citations — {error}") from error
    return text


def without_local_blocks(path: str, text: str) -> str:
    """The origin's own answers do not travel: every local block leaves with the newline the
    installer added, through the installer's own reading of where a block is."""
    return without_blocks_of(path, text, (inject_rules.LOCAL,))


def without_blocks_of(path: str, text: str, owners: tuple[str, ...]) -> str:
    """The same text with every block the named owners installed taken out: the local file's,
    and those of the origin's local mechanisms, which stay with the origin as their rules do."""
    try:
        for owner in owners:
            while (found := inject_rules.locate(text, owner)) is not None:
                if found.text is None:
                    raise inject_rules.Refused(f"the {owner} block opens and never closes")
                text = inject_rules.without_block(text, found)
    except inject_rules.Refused as refusal:
        raise Refused(f"ship: {path}: {refusal}") from refusal
    return text


def without_recipients_blocks(target: Path, path: str, text: str, shipped: dict[str, str]) -> str:
    """What a recipient's installer put in a core file is not an edit in core: the local block
    leaves, and so does the block of every mechanism of the recipient's own — one whose rules
    file stands in the tree and was never shipped. A block no rules file owns stays, and reads
    as the edit it is."""
    text = without_local_blocks(path, text)
    owners = {opening.group(1) for opening in inject_rules.INSTALLED_OPENING.finditer(without_code(text))}
    try:
        for slug in sorted(owners):
            rules = f"{inject_rules.MECHANISMS}/{slug}/{slug}.rules.md"
            if rules in shipped or not (target / rules).is_file():
                continue
            found = inject_rules.locate(text, slug)
            if found.text is None:
                raise inject_rules.Refused(f"the block of {slug} opens and never closes")
            text = inject_rules.without_block(text, found)
    except inject_rules.Refused as refusal:
        raise Refused(f"{path}: {refusal}") from refusal
    return text


def without_settings_blocks(path: str, text: str, shipped: dict[str, str]) -> str:
    """Which of a shipped mechanism's rules a block holds is the tree's settings' doing, not an
    edit in core: the origin ships its blocks as its own settings rendered them, and a
    recipient's installer renders the same rules under the recipient's. So the block of a shipped
    mechanism leaves, on either side of the comparison, where a rule it could hold in this file
    carries a condition and it holds nothing but that file's own rules for this target, unedited
    — the injector's reading of a block that differs by the settings alone. Whether the block is
    the one the settings call for is the injector's gate to say. A block no setting can change,
    one edited or holding a rule of no shipped file, and one the installer's own reading refuses
    — not spaced as it writes a block, cut short, written twice — stay and read as the edit
    they are."""
    for slug in sorted({opening.group(1) for opening in inject_rules.INSTALLED_OPENING.finditer(without_code(text))}):
        held = shipped.get(f"{inject_rules.MECHANISMS}/{slug}/{slug}.rules.md")
        if held is None:
            continue
        try:
            rules = inject_rules.parse_rules_file(slug, held)
            found = inject_rules.locate(text, slug)
            if found is None or found.text is None:
                continue
            # The rows that reach this file as the installer reads them: its own row, or a
            # group's row whose anchor line the file holds.
            rows = tuple(
                row for row, anchor in rules.anchors.items()
                if row == path
                or (inject_rules.is_pattern(row) and inject_rules.wholly_matches(path, row) and inject_rules.holds_anchor(text, anchor))
            )
            settable = any(rule.when for rule in rules.rules if set(rows) & set(rule.targets))
            if settable and inject_rules.differs_by_settings_alone(found.text, rules, rows):
                text = inject_rules.without_block(text, found)
        except inject_rules.Refused:
            continue  # compared as it stands
    return text


def sheared(path: str, text: str) -> str:
    """Every straw-dog wrapper off, its content kept: a recipient gets the rule and never a
    condition it could not observe. A tag alone on its line takes the line; an inline tag leaves
    the text joined as written. Idempotent, so a core already sheared passes unchanged."""
    seen = without_code(text)
    tags = list(TAG.finditer(seen))
    depth = 0
    for tag in tags:
        written = tag.group(0)
        if not written.endswith(">"):
            raise Refused(f"ship: {path}:{_line_at(text, tag.start())} holds a malformed straw-dog tag")
        depth += -1 if written.startswith("</") else 1
        if depth < 0:
            raise Refused(f"ship: {path}:{_line_at(text, tag.start())} closes a straw dog nothing opened")
    if depth:
        raise Refused(f"ship: {path} opens a straw dog it never closes")
    for tag in reversed(tags):
        start, end = _whole_line_if_alone(text, tag.start(), tag.end())
        text = text[:start] + text[end:]
    return text


def todo_bindings_sheared(text: str) -> str:
    """A TODO's question id is its binding, the code form of a straw dog's `question=`; the words
    stay and the id goes, so the recipient reads a note and never an id its store does not hold."""
    lines = []
    for line in text.splitlines(keepends=True):
        named = TODO_QUESTION.match(line)
        lines.append(named.group(1).rstrip() + line[named.end(2) :] if named else line)
    return "".join(lines)


def stamped(text: str, ref: Ref) -> str:
    """The announce line names where core came from."""
    line = ANNOUNCE.search(text)
    if line is None:
        raise Refused(f"ship: {ENTRY_FILE} at {ref.announced} has no announce line; this is not the harness")
    end = line.end("date") + 1  # through the full stop, leaving the line's own ending alone
    return text[: line.start()] + ref.stamp + text[end:]


def repository_stamped(text: str, ref: Ref, told: str) -> str:
    """The harness skill names where this tree's core came from, as the announce line names which
    commit of it. A ref whose skill carries no such line is not the harness, in the same words
    and at the same moment as one whose entry file carries no announce line."""
    line = REPOSITORY.search(text)
    if line is None:
        raise Refused(f"ship: {HARNESS_SKILL} at {ref.announced} has no Repository line; this is not the harness")
    return text[: line.start("url")] + told + text[line.end("url") :]


def _refuse_unless_the_roots_are_said(files: dict[str, str], ref: Ref) -> None:
    """A ref whose store shelf cannot say a fresh store's roots is refused while the shipment is
    built, before anything is written rather than partway through. Where the shelf sits and how
    it is read are the questions mechanism's, asked of its script; a shelf it names that declares a
    root is read from the shipment, never from the tree being written into."""
    shelf = files.get(questions.STORE_ARRIVAL)
    if shelf is None:
        raise Refused(f"ship: {ref.announced} has no shelf at {questions.STORE_ARRIVAL}")
    try:
        questions.arrival_roots(shelf, files.get)
    except questions.Refused as refusal:
        raise Refused(f"ship: {ref.announced}: {refusal}") from refusal


def _refuse_unless_the_product_document_is_said(files: dict[str, str], ref: Ref) -> None:
    """A ref whose product shelf cannot say the empty document is refused while the shipment is
    built, as one whose store shelf cannot say the roots. Where the shelf sits and how it is read
    are the product mechanism's, asked of its script."""
    shelf = files.get(product.ARRIVAL)
    if shelf is None:
        raise Refused(f"ship: {ref.announced} has no shelf at {product.ARRIVAL}")
    try:
        product.arrival_document(shelf)
    except product.Refused as refusal:
        raise Refused(f"ship: {ref.announced}: {refusal}") from refusal


def without_repository_line(path: str, text: str) -> str:
    """The recipient's own `--from`, set aside for the comparison. It is the recipient's fact
    living in a core file, as the announce line is, so a check or an update run from another
    source never reads it as an edit. The line leaves with its own newline, as a local block
    does, so what is compared is the text either tree would hold without it."""
    if path != HARNESS_SKILL:
        return text
    return REPOSITORY.sub("", text, count=1)


def _refuse_leaks(path: str, cited: list[str]) -> None:
    leaks = [seen for seen in cited if seen not in PAINTED_DOORS and seen + "/" not in PAINTED_DOORS]
    if leaks:
        raise Refused(f"ship: {path} cites {leaks[0]}, a document only the origin has; it cannot ship")


def _whole_line_if_alone(text: str, start: int, end: int) -> tuple[int, int]:
    line_start = text.rfind("\n", 0, start) + 1
    line_end = text.find("\n", end)
    line_end = len(text) if line_end == -1 else line_end + 1
    if text[line_start:start].strip() or text[end:line_end].strip():
        return start, end
    return line_start, line_end


# --- the target ------------------------------------------------------------------------------


def _work_tree_root(target: Path, source: Source | None, replacing: bool = False) -> Path:
    """One installation is one tree: the target is the top level of a git work tree, and never
    the repository core comes from — unless a clone of it is being replaced, when that is the
    one thing it must be. The link step names no source and copies nothing, so it asks only the
    first."""
    if not target.is_dir():
        raise Refused(f"target: {target} is not a directory")
    target = target.resolve()
    asked = _git_said(target, "rev-parse", "--show-toplevel")
    if asked.returncode != 0 and "dubious ownership" in asked.stderr:
        raise Refused(
            f"target: Git refuses {target} for dubious ownership — run "
            f"`{_safe_directory_command(asked.stderr, target)}`, then run again"
        )
    if asked.returncode != 0 and "not a git repository" in asked.stderr:
        raise Refused(
            f"target: {target} is not a git repository; run git init there, or install at the root you mean, "
            "then run again"
        )
    top = asked.stdout.strip() if asked.returncode == 0 else None
    if top is None:
        raise Refused(f"target: {target} is not the top level of a git work tree; a workspace of several is refused")
    if Path(top).resolve() != target:
        raise Refused(
            f"target: {target} is not the top level of a git work tree; {Path(top).resolve()} is — install there, "
            "or a workspace of several is refused"
        )
    origin = _git_in(target, "remote", "get-url", "origin") if source is not None else None
    is_origin = origin is not None and _same_repository(origin, source.repository)
    if replacing and not is_origin:
        raise Refused(f"replace-clone: {target} is no clone of {source.repository}; --replace-clone is for one")
    if is_origin and not replacing:
        raise Refused(
            f"target: {target} is the source itself; the origin is never installed into — a clean clone "
            "standing where the project was meant takes --install --replace-clone"
        )
    return target


def _clean_clone_head(target: Path) -> str:
    """The commit a clean clone stands at, which the install then ships. A clone holding anything
    of its own is somebody's work, and is refused: a change, an ignored file other than what
    running the harness from it leaves, or a commit on any ref that no remote-tracking branch of
    its origin holds. The remote-tracking branches are read as last fetched, so a stale one can
    only refuse more."""
    somebodys = (
        f"{target} is somebody's work, not a fresh clone; install into the project's own folder "
        "instead, or push what it holds and move the rest out, then run again"
    )
    changed = _git_said(target, "status", "--porcelain", "--ignored=matching")
    if changed.returncode != 0:
        raise Refused(f"replace-clone: git status in {target} failed — {changed.stderr.strip()}")
    own = [line[3:] for line in changed.stdout.splitlines() if not (line.startswith("!! ") and _left_by_running(line[3:]))]
    if own:
        raise Refused(f"replace-clone: {own[0]} is not the origin's — {somebodys}")
    unpushed = _git_said(target, "rev-list", "--count", "--all", "--not", "--remotes=origin")
    if unpushed.returncode != 0 or unpushed.stdout.strip() != "0":
        raise Refused(f"replace-clone: it holds commits its origin's branches lack — {somebodys}")
    head = _git_in(target, "rev-parse", "HEAD")
    if head is None:
        raise Refused(f"replace-clone: {target} has no commit to install from")
    return head


def _left_by_running(ignored: str) -> bool:
    """What a clone of the origin gains by the harness being run from it: the loader links of the
    link step and Python's bytecode caches. Anything else ignored there is the person's."""
    path = ignored.strip('"').rstrip("/")
    return path in LINKS or Path(path).name in ("__pycache__", ".pytest_cache") or path.endswith(".pyc")


def _replace_clone(target: Path, report: Report) -> None:
    """The clone's whole content leaves, its repository with it, and a repository begins afresh:
    the person's folder was empty before the host cloned, so nothing of theirs is here."""
    for child in target.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child, onexc=_writable_then_retry)
        else:
            os.chmod(child, stat.S_IWRITE)
            child.unlink()
    made = _git_said(target, "init", "--quiet")
    if made.returncode != 0:
        raise Refused(f"replace-clone: git init in {target} failed — {made.stderr.strip()}")
    report.notes.append(f"replace-clone: {target} held a clean clone of the origin and is now a fresh repository")


def _initialise_if_empty(target: Path, report: Report) -> None:
    """An install into an empty folder inside no repository makes the repository first: the root
    is not in question there, and the person asked for an install. A folder holding anything is
    left for the work-tree check to refuse with the step, since where the root goes is then the
    person's decision. The init is the run's one write outside the manifest, so it is reported."""
    if not target.is_dir() or any(target.iterdir()):
        return
    asked = _git_said(target, "rev-parse", "--show-toplevel")
    if asked.returncode == 0 or "not a git repository" not in asked.stderr:
        return
    made = _git_said(target, "init", "--quiet")
    if made.returncode != 0:
        raise Refused(f"target: git init in {target} failed — {made.stderr.strip()}")
    report.notes.append(f"git init: {target} was not a repository and is now one")


def _safe_directory_command(git_said: str, target: Path) -> str:
    """Git's own command to trust the directory, as it printed it; composed only where Git's
    message does not carry it."""
    for line in git_said.splitlines():
        if line.strip().startswith("git config --global --add safe.directory"):
            return line.strip()
    return f"git config --global --add safe.directory {target.as_posix()}"


def _same_repository(one: str, other: str) -> bool:
    def normalised(named: str) -> str:
        trimmed = named.strip().replace("\\", "/").rstrip("/")
        trimmed = trimmed[:-4] if trimmed.endswith(".git") else trimmed
        local = Path(trimmed)
        if local.exists():
            return str(local.resolve()).replace("\\", "/").lower()
        return trimmed.lower()

    return normalised(one) == normalised(other)


def _refuse_unless_empty(target: Path, shipment: Shipment) -> None:
    """Before anything is written. A tree that already has a method of its own — an entry file, a
    host stub, skills standing where a loader link goes — is met, not installed into: the refusal
    names what it found and sends the agent to the skill's meeting, which writes nothing until the
    person has decided. A file of the project's at a path core writes is a collision, and core
    already here is an install to complete."""
    present = [path for path in shipment.files if (target / path).exists()]
    if present and (target / HARNESS_SKILL).is_file():
        raise Refused(
            f"install: core is already here — an install, whole or stopped partway; "
            "--update --overwrite completes it"
        )
    method = _signs_of_a_method(target)
    if method:
        raise Refused(
            f"install: the tree already has a method — {', '.join(method)}; nothing is written. "
            "The harness skill says how it meets one, under *A tree that already has a method*: "
            "read the tree and report what the harness would change, and write nothing until the "
            "person has decided"
        )
    if present:
        raise Refused(
            f"install: {present[0]} already exists in the target; a previous install takes --update, "
            "anything else is the recipient's to move first"
        )


def _signs_of_a_method(target: Path) -> list[str]:
    """What shows a tree works by a method of its own: its entry file or host stub, and a directory
    or a file of its own standing where a loader link goes, with the names of the skills under it.
    A symlink or a junction there is the link plan's, not a sign."""
    signs: list[str] = []
    for name in (ENTRY_FILE, HOST_STUB):
        if (target / name).is_file():
            signs.append(name)
    for link in LINKS:
        path = target / link
        if path.is_symlink() or _is_junction(path) or not os.path.lexists(path):
            continue
        if path.is_dir():
            skills = sorted(child.name for child in path.iterdir() if (child / "SKILL.md").is_file())
            signs.append(f"{link}/ ({', '.join(skills)})" if skills else f"{link}/")
        else:
            signs.append(link)
    return signs


def _refuse_unless_updatable(
    target: Path, source: Source, shipment: Shipment, overwrite: bool, report: Report
) -> Shipment | None:
    """What an update must find: core present, no retired tag holding the project's facts, and
    every core file as the announced ref shipped it — or `--overwrite`, which replaces and reports."""
    if not (target / CORE).is_dir():
        raise Refused(f"update: {target} holds no {CORE}; a first install takes --install")
    entry = target / ENTRY_FILE
    if entry.is_file() and RETIRED_TAG in without_code(_read(entry)):
        raise Refused(
            f"update: {ENTRY_FILE} holds a {RETIRED_TAG} block, which is the project's; "
            f"move its content into {LOCAL_FILE} first"
        )
    announced_ref = _announced_ref(target, source, required=False)
    if announced_ref is None:
        if not overwrite:
            raise Refused("update: the tree announces no ref to compare against; --overwrite is required")
        report.notes.append("the tree announced no ref: nothing is deleted, every core file is replaced")
        return None
    previous = Shipment.earlier(source, announced_ref)
    edited = [path for path in previous.files if _differs(target, path, previous.files)]
    if edited and not overwrite:
        raise Refused(
            f"update: {edited[0]} differs from {announced_ref.announced} as installed — an edit in core; "
            "--overwrite replaces it and reports it, or keep the edit in the local file"
        )
    taken = _projects_files_at_added_paths(target, shipment, previous)
    if taken and not overwrite:
        raise Refused(
            f"update: {taken[0]} is the project's own, and {shipment.ref.announced} ships a file there; "
            "--overwrite replaces it and reports it, or move it first"
        )
    report.replaced = edited + taken
    return previous


def _projects_files_at_added_paths(target: Path, shipment: Shipment, previous: Shipment) -> list[str]:
    """The paths this ref adds where the tree already holds something else: the project's own
    files, which the copy would otherwise write over unseen."""
    return [
        path for path in shipment.files
        if path not in previous.files and (target / path).is_file() and not _holds(target, path, shipment.files)
    ]


def _announced_ref(target: Path, source: Source, required: bool) -> Ref | None:
    told = announced(target)
    if told is None:
        if required:
            raise Refused(f"check: {target} announces no <repository>@<ref>; it is not a recipient")
        return None
    if told.repository != source.name:
        raise Refused(f"the tree announces {told.repository}; --from names {source.name}")
    return source.resolve(told.ref)


def _differs(target: Path, path: str, shipped: dict[str, str]) -> bool:
    """Whether the recipient's copy is what the ref shipped, the blocks its own installer put
    there and its own repository line set aside and line endings normalised, as the injector
    compares what it installed. Both sides lose the line, so a check or an update run from
    another `--from` reads no edit in core. A missing copy of a root file placed beside core — the
    license, the front page — is no edit: a ref from before either shipped held it at its root all
    the same, so its shipment read today names a copy the tree never received, and the next write
    restores it."""
    copy = target / path
    if not copy.is_file():
        return path not in (INSTALLED_LICENSE, INSTALLED_FRONT_PAGE)
    # Normalised before the blocks are read: a checkout under core.autocrlf=true holds CRLF lines
    # around the LF block its installer wrote, which the block reader would refuse as an edit.
    text = _normalised(_read(copy))
    shipped_text = _normalised(shipped[path])
    if path.endswith(".md"):
        try:
            text = without_recipients_blocks(target, path, text, shipped)
        except Refused:
            return True
        text = without_repository_line(path, text)
        shipped_text = without_repository_line(path, shipped_text)
        text = without_settings_blocks(path, text, shipped)
        shipped_text = without_settings_blocks(path, shipped_text, shipped)
    elif path.endswith(".py"):
        # A tree written by an installer older than the ref it installed holds the ids that
        # installer did not know for ids. Both sides are sheared here, the shipment a second time,
        # since one pass leaves the second of two ids a line names: lines that differ by a
        # `TODO`'s question id alone are no edit, and the next write shears them.
        text = todo_bindings_sheared(text)
        shipped_text = todo_bindings_sheared(shipped_text)
    return text != shipped_text


def _normalised(text: str) -> str:
    return text.replace("\r\n", "\n")


# --- copy, links, inject ---------------------------------------------------------------------


def _holds(target: Path, path: str, shipped: dict[str, str]) -> bool:
    """Whether the copy already holds exactly what ships, the blocks its own installer put there
    set aside: such a
    file is left alone and not reported written, so an update's report names only what changed."""
    copy = target / path
    if not copy.is_file():
        return False
    current = _read(copy)
    if path.endswith(".md"):
        try:
            current = without_recipients_blocks(target, path, current, shipped)
        except Refused:
            return False
    return current == shipped[path]


def _write(target: Path, shipment: Shipment, previous: Shipment | None, report: Report) -> None:
    """Every manifest file, then what left the manifest since the previous ref. Every file already
    there is first opened for writing, and one that refuses — a lock, a read-only mark, a virus
    scanner holding it — stops the copy before any file is written, all of them named: a
    recipient was left with 27 files of the new ref and the rest of the old. A failure partway past
    that is reported in the mover's form — done, pending, the failed path — and nothing is rolled
    back."""
    planned = list(shipment.files.items())
    blocked = []
    for path, _ in planned:
        place = target / path
        if not place.is_file() or _holds(target, path, shipment.files):
            continue
        try:
            with place.open("r+b"):
                pass
        except OSError as failure:
            blocked.append(f"{path} ({failure.strerror or failure})")
    if blocked:
        raise Refused(
            f"copy: {len(blocked)} file(s) cannot be written, so none was: {'; '.join(blocked)}; "
            "free them and run again"
        )
    done: list[str] = []
    for path, text in planned:
        if _holds(target, path, shipment.files):
            continue
        try:
            _write_text(target / path, text)
        except OSError as failure:
            pending = [other for other, _ in planned if other not in done and other != path]
            raise Refused(
                f"copy: {path} could not be written — {failure}; done {len(done)}, pending {len(pending)}; "
                "fix the cause and run --update --overwrite"
            ) from failure
        done.append(path)
    report.written = done
    if previous is not None:
        for path in previous.files:
            if path not in shipment.files and (target / path).is_file():
                (target / path).unlink()
                report.deleted.append(path)
        _prune_empty_directories(target / CORE)
    report.own = sorted(
        name for name in corpus(target) if name.startswith(CORE) and name not in shipment.files
    )


def _seed_store(target: Path, report: Report) -> None:
    """A store holding no entry opens with its roots, on an install or an update alike: whenever
    it holds none. The words, the entries and the rule of when are the store script's; the
    installer only calls it (the user, 2026-10-09: no constants in the installer). A store
    holding any entry is the project's and is left."""
    try:
        written = questions.seed(target, datetime.now(timezone.utc))
    except (questions.Refused, questions.WriteInterrupted) as stopped:
        raise Refused(f"{stopped}; run questions.py --seed, then harness.py . --check") from stopped
    report.written += written
    if not written:
        report.notes.append(f"{questions.STORE} holds entries, so it is the project's: left as it stands")


def _seed_product_document(target: Path, report: Report) -> None:
    """A tree with no product document gets the empty one the product shelf words, on an install or
    an update alike; the words and the rule of when are the product script's. One already there is
    the project's, in the format or not, and is left — named when it is not in the format, so the
    first check failing it is no surprise (the user, 2026-10-14)."""
    try:
        written = product.seed(target)
    except product.Refused as stopped:
        raise Refused(f"{stopped}; then harness.py . --check") from stopped
    report.written += written
    if written:
        return
    held = (target / product.DOCUMENT).read_text(encoding="utf-8", errors="replace")
    if product.in_format(held):
        report.notes.append(f"{product.DOCUMENT} is the project's: left as it stands")
    else:
        report.notes.append(
            f"{product.DOCUMENT} is the project's and not in the product format: left as it stands, "
            "and its check fails until it is brought in"
        )


def _refuse_a_list_under_both_names(target: Path) -> None:
    """A tree that holds other lines under the list's former name than under its present one: which
    stand is the person's to say, so nothing is carried and nothing written. The same bytes under
    both names is a carry a stopped run left, and the run finishes it."""
    former, present = target / before_tool.FORMER, target / before_tool.LIST
    if not former.is_file() or not present.exists():
        return
    if _hold_the_same(former, present):
        return
    raise Refused(
        f"list: {target} holds both `{before_tool.FORMER}` and `{before_tool.LIST}`, with other lines; the "
        f"list is `{before_tool.LIST}` — move the lines to keep into it, delete `{before_tool.FORMER}`, "
        "then run this again"
    )


def _hold_the_same(former: Path, present: Path) -> bool:
    """Whether the list stands under both names with the same bytes; a file that cannot be read
    holds something else."""
    try:
        return present.is_file() and present.read_bytes() == former.read_bytes()
    except OSError:
        return False


def _calls_before_a_tool(target: Path) -> bool:
    """Whether the host's committed settings hold core's call before a tool; a file that is not
    there or cannot be read holds none."""
    try:
        settings = json.loads(_read(target / before_tool.HOST_FILE))
        hooks = [hook for entry in settings["hooks"]["PreToolUse"] for hook in entry.get("hooks", [])]
        return any(str(hook.get("command", "")).endswith(before_tool.ENTRY_ENDS) for hook in hooks)
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return False


def _refuse_a_file_under_the_lists_name(target: Path) -> None:
    """A tree core has never been in that already holds a file under the list's name: it may hold
    secret values and no paths, and reading it as the list would print its lines and write each into
    the host's committed settings. Refused unread; the person says what the file is."""
    if (target / before_tool.LIST).exists():
        raise Refused(
            f"install: {target} already holds `{before_tool.LIST}`, and core reads a file of that name as "
            "its list of the files closed to agents, a path a line, printing its lines and writing each into "
            "the host's settings — if it holds anything else, rename it; if it is that list, move it out of "
            "the tree, install, put it back and run --update"
        )


def _carry_the_list(target: Path) -> None:
    """The list of closed files copied from its former name to its present one, its bytes untouched,
    before any script is written: whichever of the old scripts and the new a host's call meets
    while the run writes, the name it reads holds the list. The former name goes once the run has
    written."""
    former, present = target / before_tool.FORMER, target / before_tool.LIST
    if not former.is_file() or present.exists():
        return
    try:
        shutil.copyfile(former, present)
    except OSError as error:
        present.unlink(missing_ok=True)
        raise Refused(
            f"list: `{before_tool.FORMER}` could not be carried to `{before_tool.LIST}` — {error}"
        ) from error


def _drop_the_former_list(target: Path, report: Report) -> None:
    """The former name removed once the scripts that read the present one stand, and the rename
    reported. A name the platform will not let go is left, since both hold the same lines; one
    changed while the run wrote is left too, and the check names it."""
    former = target / before_tool.FORMER
    if not former.is_file() or not _hold_the_same(former, target / before_tool.LIST):
        return
    try:
        former.unlink()
    except OSError as error:
        report.notes.append(
            f"{before_tool.FORMER}: its lines stand in `{before_tool.LIST}` now, and it could not be "
            f"removed — {error}; delete it by hand"
        )
        return
    report.notes.append(
        f"{before_tool.LIST}: the list of files closed to agents was `{before_tool.FORMER}`; this run "
        f"renamed the file, its lines untouched — commit the rename with the new file in it, `git add "
        f"{before_tool.LIST}`: a commit of the deletion alone leaves every other clone with no list"
    )


def _wiring_plan(target: Path, shipment: Shipment, previous: Shipment | None) -> dict[str, str]:
    """Each host file's merged text, planned before anything is written so a host file that cannot
    be merged refuses the run with no file changed. A host whose wiring left core since the
    previous ref is planned too: its entries are taken out. A list still under its former name is
    planned for as it will stand, the one place a run reads that name's lines."""
    closed = before_tool.listed(target) or before_tool.listed(target, before_tool.FORMER)
    shelves = _shelves(shipment, bool(closed))
    # An entry wired by the list's presence left no ref, so what may stand in the target from
    # before is read with the harness mechanism's shelf whole, the previous ref's and this one's.
    whole = _shelves(shipment, True)
    before = _shelves(previous, True) if previous is not None else {}
    plan: dict[str, str] = {}
    for host_file in sorted({*whole, *before}):
        held = target / host_file
        held_text = _read(held) if held.is_file() else None
        left = _joined(host_file, before.get(host_file), whole.get(host_file))
        text = wired(host_file, held_text, shelves.get(host_file, "{}"), left)
        if host_file == before_tool.HOST_FILE and closed:
            text = _with_rules(host_file, text if text is not None else held_text, closed) or text
        if text is not None:
            plan[host_file] = text
    return plan


def _shelves(shipment: Shipment, closed: bool) -> dict[str, str]:
    """Core's wiring per host file, read off the shipment: a shelf file's destination is its path
    beneath a hooks directory — the questions mechanism's always, the harness mechanism's own where
    the target lists files closed to agents, the two joined event by event. A shelf that is not a
    hook file is a fault of the ref, refused naming it."""
    shelves: dict[str, str] = {}
    for shelf in (questions.HOOKS, OWN_HOOKS) if closed else (questions.HOOKS,):
        for path, text in shipment.files.items():
            if path.startswith(shelf):
                _hook_document(path, text)
                host_file = path[len(shelf):]
                shelves[host_file] = _joined(host_file, shelves.get(host_file), text) or text
    return shelves


def _joined(host_file: str, first: str | None, second: str | None) -> str | None:
    """Two wirings of one host file as one: the first's keys, and every event's entries from both,
    each once."""
    if first is None or second is None:
        return first if second is None else second
    joined = _hook_document(host_file, first)
    events = joined.setdefault("hooks", {})
    for event, entries in _hook_document(host_file, second).get("hooks", {}).items():
        listed = events.setdefault(event, [])
        listed.extend(entry for entry in entries if entry not in listed)
    return json.dumps(joined)


def _with_rules(host_file: str, held: str | None, closed: list[str]) -> str | None:
    """The host file with the host's own rule for every listed file beside whatever the project
    keeps there, or None where every rule already stands. A rule is never taken out here: one
    whose line has left the list cannot be told from the project's own."""
    document = _hook_document(host_file, held)
    permissions = document.setdefault("permissions", {})
    deny = permissions.setdefault("deny", []) if isinstance(permissions, dict) else None
    if not isinstance(deny, list):
        raise Refused(f"wire: {host_file} holds permissions that are not the host's form; settle it by hand")
    lacking = [rule for rule in map(before_tool.deny_rule, closed) if rule not in deny]
    if not lacking:
        return None
    deny.extend(lacking)
    return json.dumps(document, indent=2, ensure_ascii=False) + "\n"


def _write_wiring(target: Path, plan: dict[str, str], report: Report) -> None:
    for host_file, text in plan.items():
        _write_text(target / host_file, text)
        report.written.append(host_file)


def wired(host_file: str, held: str | None, wiring: str, previous: str | None) -> str | None:
    """A host file with core's hook wiring merged in, or None when it already holds exactly that,
    so an unchanged file is never rewritten.

    The file is shared: the project's own hooks and keys stay where they are. What is core's is
    what the wiring says, compared as JSON values — nothing is written into the file to mark it,
    since JSON has no comments and a marker key is a field the host may reject. An entry the
    previous ref wired and this one does not is taken out; one this ref wires and the file lacks is
    appended; one already present stays where it is, so hooks a person copied by hand count once."""
    current = _hook_document(host_file, held)
    core = _hook_document(f"core's wiring for {host_file}", wiring)
    left = _hook_document(f"the previous wiring for {host_file}", previous).get("hooks", {})
    merged = json.loads(json.dumps(current))
    for key, value in core.items():
        if key == "hooks":
            continue
        if key not in merged:
            merged[key] = value
        elif merged[key] != value:
            raise Refused(f"wire: {host_file} sets {key} to {merged[key]!r} and core's hooks need {value!r}; settle it by hand")
    hooks = merged.setdefault("hooks", {})
    for event, entries in left.items():
        gone = [entry for entry in entries if entry not in core.get("hooks", {}).get(event, [])]
        if event in hooks:
            hooks[event] = [entry for entry in hooks[event] if entry not in gone]
    for event, entries in core.get("hooks", {}).items():
        listed = hooks.setdefault(event, [])
        listed.extend([entry for entry in entries if entry not in listed])
    if held is not None and merged == current:
        return None
    return json.dumps(merged, indent=2, ensure_ascii=False) + "\n"


def holds_wiring(held: str | None, wiring: str) -> bool:
    """Whether a host file holds every entry and key core's wiring names; the project's own are
    never read, so a hook of its own is not drift."""
    try:
        current = _hook_document("the host file", held)
    except Refused:
        return False
    core = json.loads(wiring)
    keys_held = all(current.get(key) == value for key, value in core.items() if key != "hooks")
    hooks = current.get("hooks", {})
    return keys_held and all(
        entry in hooks.get(event, []) for event, entries in core.get("hooks", {}).items() for entry in entries
    )


def _hook_document(name: str, text: str | None) -> dict:
    """A hook file as the hosts read it: an object whose `hooks`, if any, maps each event to a list.
    No text is an empty file; anything else is refused naming it, never rewritten."""
    if text is None:
        return {}
    try:
        document = json.loads(text)
    except json.JSONDecodeError as error:
        raise Refused(f"wire: {name} is not JSON — {error}; fix it by hand and run again") from error
    hooks = document.get("hooks", {}) if isinstance(document, dict) else None
    if not isinstance(hooks, dict) or not all(isinstance(entries, list) for entries in hooks.values()):
        raise Refused(f"wire: {name} is not a hook file — an object whose hooks map each event to a list")
    return document


def _link_plan(target: Path) -> dict[str, str]:
    """Per loader link, before anything is written: `keep`, `make` or `repoint`. A junction, a
    directory or a file where the link goes is the recipient's own and refuses the run."""
    plan: dict[str, str] = {}
    skills = (target / SKILLS).resolve()
    for link in LINKS:
        path = target / link
        # Asked of the link itself, never through it: a dangling junction or symlink has no
        # `exists()` and is still something standing where the link goes.
        if _is_junction(path):
            raise Refused(f"link: {link} is a junction, which nothing sees through; remove it, a symlink goes there")
        if path.is_symlink():
            plan[link] = "keep" if _resolves_to(path, skills) or _written_to(path, skills) else "repoint"
        elif not os.path.lexists(path):
            plan[link] = "make"
        else:
            raise Refused(f"link: {link} is a {'directory' if path.is_dir() else 'file'} of the recipient's own; move it first")
    return plan


def _make_links(target: Path, plan: dict[str, str], report: Report) -> None:
    """A symlink, or the exact command for the person: the platform's refusal is the one step of an
    install that may be left to a hand, and it does not stop the rest. A link being repointed is
    removed only once its replacement exists: one the platform will not replace stays standing."""
    for link, action in plan.items():
        path = target / link
        if action == "keep":
            report.links.append({"link": link, "state": "kept"})
            continue
        made = path.with_name(f"{path.name}.gw-new") if action == "repoint" else path
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            os.symlink(LINK_TARGET.replace("/", os.sep), made, target_is_directory=True)
        except OSError as failure:
            pending = {"link": link, "state": "pending", "error": str(failure)}
            if action == "repoint":
                pending |= {"stands": True, "was": _link_text(path)}
            report.links.append(pending)
            report.pending.append(_link_command(path, replacing=action == "repoint"))
            continue
        if action == "repoint":
            was = _link_text(path)
            _remove_link(path)
            os.replace(made, path)
            report.links.append({"link": link, "state": "repointed", "was": was})
            continue
        report.links.append({"link": link, "state": "made"})
    if report.pending:
        report.notes.append(
            "run the pending command(s) once in an elevated prompt, then `harness.py . --links`, which reports whether each resolves"
        )


def _exclude_links(target: Path, plan: dict[str, str], report: Report) -> None:
    """Every planned link is named in the clone's exclude file, the pending ones too, so the
    person's later command makes a link `git add -A` never stages. The links are never committed;
    the origin's ignore file does not ship, and the exclude file is the clone's as the links are.
    Git names the file, since a work tree made by `git worktree` keeps its `.git` elsewhere."""
    named = _git_in(target, "rev-parse", "--git-path", "info/exclude")
    if named is None:
        report.notes.append("git named no exclude file: the links may show as untracked")
        return
    exclude = target / named if not Path(named).is_absolute() else Path(named)
    present = _read(exclude).splitlines() if exclude.is_file() else []
    missing = [link for link in plan if link not in present]
    if missing:
        text = "".join(f"{line}\n" for line in present + missing)
        _write_text(exclude, text)
    report.excluded = list(plan)


def _record_interpreter(target: Path, report: Report) -> None:
    """The interpreter running this step, which runs by that fact, recorded for the hooks: a bare
    `python` may be the Windows Store stub, macOS and Linux may carry only `python3`, and `uv` is
    one machine's habit. It is the clone's, written in its common Git directory, so a session in any
    worktree of the clone finds it, as the pre-push hook already looks. A record naming an
    interpreter that still exists is the person's choice and stays; one naming a missing path is
    rewritten."""
    common = _git_in(target, "rev-parse", "--path-format=absolute", "--git-common-dir")
    if common is None:
        report.notes.append("git named no directory for the interpreter record: the hooks will say so")
        return
    record = Path(common) / INTERPRETER_RECORD
    held = _read(record).strip() if record.is_file() else ""
    if held and Path(held).is_file():
        report.interpreter = {"record": held, "state": "kept"}
        return
    _write_text(record, f"{sys.executable}\n")
    report.interpreter = {"record": sys.executable, "state": "written"}


def _write_push_hook(target: Path, report: Report) -> None:
    """The clone's `pre-push`, written where Git names it and only inside the project — its Git
    directory, or a hooks folder of its own work tree — and only where none stands or the one
    standing is core's. Beside another's hook, in husky's folder, or where Git names a folder
    outside the project, nothing is written and the report gives the line and its place: husky
    writes its folder anew at each install, and a folder outside the project serves every
    repository of the machine."""
    named = _git_in(target, "rev-parse", "--path-format=absolute", "--git-path", f"hooks/{PUSH_HOOK}")
    common = _git_in(target, "rev-parse", "--path-format=absolute", "--git-common-dir")
    if named is None or common is None:
        report.notes.append("git named no place for the pre-push hook: pushes from this clone go unchecked")
        return
    hook = Path(named)
    inside = _within(hook, Path(common)) or _within(hook, target)
    if not inside:
        report.hook = {"path": str(hook), "state": "outside",
                       "said": "a hooks folder outside the project: pushes from this clone go unchecked until a person places the line",
                       "line": SHARED_INPUT_LINES}
        return
    if _within(hook, target / ".husky"):
        report.hook = {"path": str(hook), "state": "beside", "tool": "husky",
                       "place": str(target / ".husky" / PUSH_HOOK) + ", first", "line": SHARED_INPUT_LINES}
        return
    held = hook.read_bytes().decode("utf-8", "replace").replace("\r\n", "\n") if hook.is_file() else None
    if held is not None and held not in CORE_PUSH_HOOKS:
        report.hook = {"path": str(hook), "state": "beside", **_beside(held, hook)}
        return
    if hook.is_file() and hook.read_bytes() == PUSH_HOOK_TEXT.encode("utf-8"):
        report.hook = {"path": str(hook), "state": "kept"}
        return
    _write_text(hook, PUSH_HOOK_TEXT)
    os.chmod(hook, os.stat(hook).st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    report.hook = {"path": str(hook), "state": "written"}


def _beside(held: str, hook: Path) -> dict:
    """Another tool's hook, told by what it holds: lefthook and the pre-commit framework write the
    hook file themselves, and the framework hands a hook no ref lines."""
    if "lefthook" in held:
        return {"tool": "lefthook", "place": "lefthook.yml, a pre-push command with use_stdin: true",
                "line": LEFTHOOK_LINE}
    if "pre-commit.com" in held or "pre_commit" in held:
        return {"tool": "pre-commit", "place": None,
                "said": "it hands a hook no ref lines: pushes from this clone go unchecked", "line": None}
    return {"tool": None, "place": f"{hook}, first", "line": SHARED_INPUT_LINES}


def _within(path: Path, folder: Path) -> bool:
    try:
        path.resolve().relative_to(folder.resolve())
    except ValueError:
        return False
    return True


def _remove_link(path: Path) -> None:
    # Windows removes a directory symlink through rmdir, not unlink; the link itself goes, never its target.
    try:
        path.unlink()
    except OSError:
        os.rmdir(path)


def _link_text(path: Path) -> str | None:
    try:
        return os.readlink(path)
    except OSError:
        return None


def _link_command(path: Path, replacing: bool = False) -> str:
    if os.name == "nt":
        make = f'mklink /D "{path}" "{LINK_TARGET.replace("/", os.sep)}"'
        return f'rmdir "{path}" && {make}' if replacing else make
    make = f'ln -s {LINK_TARGET} "{path}"'
    return f'rm "{path}" && {make}' if replacing else make


def _inject(target: Path, report: Report) -> None:
    """The rules files installed into the copy. The preflight asked the same of a rehearsal, so a
    refusal here is one it could not foresee; the run has written, and the resume is the local
    file, the injector, then --check."""
    refused = _install_rules(target, report.injected)
    if refused:
        slug, reason = refused
        raise Refused(
            f"inject: {slug}: {reason}; fix {LOCAL_FILE}, run inject_rules.py --install, "
            "then harness.py . --check"
        )


def _refuse_unless_injectable(target: Path, shipment: Shipment, previous: Shipment | None) -> None:
    """The injection rehearsed before a byte of the target is written, over a scratch tree holding
    the rules files and the files they target as the copy will leave them: a refusal the injector
    would give after the copy is the run's refusal now. The scratch tree is a repository of its
    own, as the target is: the injector lists a tree by Git, and the system's temporary folder is
    inside none."""
    with tempfile.TemporaryDirectory(prefix="harness-rehearsal-") as scratch:
        rehearsal = Path(scratch)
        _git_said(rehearsal, "init", "--quiet")
        for path, text in _injection_inputs(target, shipment, previous).items():
            _write_text(rehearsal / path, text)
        refused = _install_rules(rehearsal, [])
    if refused:
        slug, reason = refused
        raise Refused(f"inject: {slug}: {reason}; nothing was written — fix {LOCAL_FILE}, then run again")


def _install_rules(root: Path, injected: list[dict]) -> tuple[str, str] | None:
    """The installer's own run — every mechanism's rules file, then the recipient's local file
    last, each under the tree's settings — recorded in `injected` as each lands; the first
    refusal, by the slug of the file refused, ends it."""
    run = inject_rules.install_every(root, overwrite=False)
    injected.extend(run["sources"])
    if not run["refusals"]:
        return None
    slug, _, reason = run["refusals"][0].partition(": ")
    return slug, reason


def _injection_inputs(target: Path, shipment: Shipment, previous: Shipment | None) -> dict[str, str]:
    """What the injection will read once the copy is done: every rules file — shipped, the
    recipient's own mechanisms' that stay, the local file — and every file their anchor tables
    name, each as the copy leaves it. A file the target holds as shipped stays as it stands, its
    installed blocks with it; a file leaving the manifest is gone."""
    leaving = set(previous.files) - set(shipment.files) if previous else set()

    def after_copy(path: str) -> str | None:
        if path in shipment.files:
            return _read(target / path) if _holds(target, path, shipment.files) else shipment.files[path]
        if path in leaving or not (target / path).is_file():
            return None
        return _read(target / path)

    held_rules = (path.relative_to(target).as_posix() for path in (target / inject_rules.MECHANISMS).glob("*/*.rules.md"))
    rules_files = {path for path in [*shipment.files, *held_rules] if _is_rules_file(path)} | {LOCAL_FILE}
    inputs = {}
    for path in sorted(rules_files):
        text = after_copy(path)
        if text is None:
            continue
        inputs[path] = text
        slug = inject_rules.LOCAL if path == LOCAL_FILE else path.split("/")[2]
        try:
            anchored = inject_rules.parse_rules_file(slug, text).anchors
        except inject_rules.Refused:
            continue  # the rehearsal reads it again, and its refusal is the run's
        for row, anchor in anchored.items():
            for anchored_path in _rows_files(row, anchor, after_copy, [*shipment.files, *corpus(target)]):
                held = after_copy(anchored_path)
                if held is not None:
                    inputs[anchored_path] = held
    return inputs


def _rows_files(row: str, anchor: str, after_copy, candidates: list[str]) -> list[str]:
    """The files an anchor-table row reaches once the copy is done: an explicit row its own file, a
    group's pattern every shipped or held file it wholly matches that holds its anchor then — the
    members the installer will reach, so the rehearsal refuses what the install would."""
    if not inject_rules.is_pattern(row):
        return [row]
    return [
        path for path in sorted(set(candidates))
        if inject_rules.wholly_matches(path, row)
        and (text := after_copy(path)) is not None and inject_rules.holds_anchor(text, anchor)
    ]


def _is_rules_file(path: str) -> bool:
    """A mechanism's rules file: `<mechanisms>/<slug>/<slug>.rules.md`."""
    parts = path.split("/")
    return path.startswith(inject_rules.MECHANISMS + "/") and len(parts) == 4 and parts[3] == f"{parts[2]}.rules.md"


# --- the gate --------------------------------------------------------------------------------


def _gate(target: Path, shipment: Shipment, report: Report) -> None:
    """Arrival, and any later day's question, are one function: the ref compared, the injector's
    check, the shape check — the target's own scripts, run as subprocesses, so what is checked
    is what arrived, in seconds. The loader links are reported beside the verdict, resolving or
    not, and never decide it: a link the platform refused is the person's one remaining step,
    and the command for it is already in the report. The shipped suite is not run here; a
    recipient that wants it names it in its own verification set."""
    gates = {
        "ref": _ref_gate(target, shipment),
        "injector": _script_gate(target, "inject_rules.py"),
        "shape": _script_gate(target, "mechanisms.py"),
    }
    if (target / before_tool.LIST).is_file():
        gates["list"] = _list_gate(target, report)
    report.gates = gates
    report.links_resolve = _links_resolve(target)
    report.arrived = all(gate["passed"] for gate in gates.values())
    report.notes.append("whether a host reads the loader link is not observable from inside a tree")
    report.notes.extend(_what_the_closed_list_holds(target))


def _list_gate(target: Path, report: Report) -> dict:
    """The list of closed files reaches other clones only where Git does not ignore it: one the
    tree's own rules ignore closes nothing there, and nobody would be told. Asked of Git at every
    run that finds a list; a Git that cannot answer fails nothing and is said."""
    ignored = _ignored_by_git(target, before_tool.LIST)
    if ignored is None:
        report.notes.append(
            f"{before_tool.LIST}: Git could not say whether this tree's rules ignore the list; a list they "
            "ignore reaches no other clone"
        )
    if not ignored:
        return {"passed": True}
    report.notes.append(
        f"{before_tool.LIST}: this tree's Git rules ignore the list, so it reaches no other clone and the "
        f"files it closes stand open there; `git check-ignore -v {before_tool.LIST}` names the rule to change"
    )
    return {"passed": False, "ignored": before_tool.LIST}


def _ignored_by_git(target: Path, name: str) -> bool | None:
    """Git's own answer of a path: ignored, or not — a path it tracks is not — and `None` where
    it could not answer."""
    answered = _git_said(target, "check-ignore", "-q", "--", name).returncode
    return {0: True, 1: False}.get(answered)


# Said wherever a tree lists files closed to agents, by every run: the refusal's limits belong
# before whoever relies on it, and nowhere else tells them.
# TODO q-hqk736: its sentence on every call refused where the check cannot decide is on trial.
NOT_HELD = (
    f"{before_tool.LIST}: an agent's call that names a listed file is refused in Claude Code, and its own rule keeps "
    "the file out of a search. Not held: a read that never names the file to the host — a script, a pattern, a link, "
    "a program that loads it; a copy in a file no line names, another worktree's or clone's among them; a value "
    "already printed; a file the person hands over with @. Where the check is reached and cannot decide, every tool "
    "call is refused until it is mended; a hook the host cannot start lets the call through, and the host's rule "
    "holds the file meanwhile."
)
_CORE_RULE = re.compile(r"Read\(/(.+)\)")


def _what_a_former_list_holds(target: Path) -> list[str]:
    """The note of a list under the former name that the present name does not hold; and, where
    neither name stands and the host still calls before a tool, of a list that went — which a
    rename committed without its new file leaves in every other clone."""
    former, present = target / before_tool.FORMER, target / before_tool.LIST
    if not former.is_file():
        if present.exists() or not _calls_before_a_tool(target):
            return []
        return [
            f"{before_tool.LIST}: the host's file calls before a tool and no list stands here; if the list "
            f"was not meant to go, restore `{before_tool.LIST}` — a rename committed without the new file "
            "leaves a clone so — else run `harness.py . --update --at <ref>`, which takes the call out"
        ]
    if not present.exists():
        return [
            f"{before_tool.FORMER}: no call before a tool reads a list under this name — it is "
            f"`{before_tool.LIST}` now; run `harness.py . --update --at <ref>`, which renames the file"
        ]
    if _hold_the_same(former, present):
        return []
    return [
        f"{before_tool.FORMER}: this tree holds a list under this name too, with other lines, and only "
        f"`{before_tool.LIST}` is read; move the lines to keep into it and delete `{before_tool.FORMER}`"
    ]


def _what_the_closed_list_holds(target: Path) -> list[str]:
    """The notes of a tree that keeps a list of files closed to agents: where it lists any, what
    the refusal does not hold and each line that is no file on disk; and each rule of core's form
    whose line has left the list, its last line's included — which the installer never removes,
    since it cannot tell it from the project's own. A tree with no list's file is told nothing:
    there every such rule is the project's. A list under the list's former name is told first:
    alone there, that no call before a tool reads it; beside a present list of other lines, which
    of the two is read."""
    notes = _what_a_former_list_holds(target)
    if not (target / before_tool.LIST).is_file():
        return notes
    closed = before_tool.listed(target)
    notes += [NOT_HELD] if closed else []
    notes += [
        f"{before_tool.LIST}: no file at {path}; a line closes one file, and a folder is closed by listing its files"
        for path in closed if not (target / path).is_file()
    ]
    try:
        deny = json.loads(_read(target / before_tool.HOST_FILE)).get("permissions", {}).get("deny", [])
    except (OSError, ValueError, AttributeError):
        deny = []
    for rule in deny if isinstance(deny, list) else []:
        named = _CORE_RULE.fullmatch(rule) if isinstance(rule, str) else None
        if named and named.group(1) not in closed:
            notes.append(
                f"{before_tool.HOST_FILE}: the rule {rule} stands for no line of {before_tool.LIST}; "
                "remove it by hand once the file is no longer closed"
            )
    return notes


def _ref_gate(target: Path, shipment: Shipment) -> dict:
    differing = [path for path in shipment.files if _differs(target, path, shipment.files)]
    closed = before_tool.listed(target)
    wanted, whole = _shelves(shipment, bool(closed)), _shelves(shipment, True)
    for host_file in sorted(whole):
        held = _read(target / host_file) if (target / host_file).is_file() else None
        if not _holds_the_wiring_the_list_calls_for(host_file, held, wanted.get(host_file, "{}"), whole[host_file], closed):
            differing.append(host_file)
    own =sorted(name for name in corpus(target) if name.startswith(CORE) and name not in shipment.files)
    return {"passed": not differing, "ref": shipment.ref.announced, "differs": differing, "own": own}


def _holds_the_wiring_the_list_calls_for(
    host_file: str, held: str | None, wanted: str, whole: str, closed: list[str]
) -> bool:
    """Whether a host file holds every entry core wires in this tree and none it wires only where
    a list of closed files stands and none does here; and, where one stands, the host's own rule
    for every line. Core's entries and rules alone are read, never the project's."""
    if not holds_wiring(held, wanted):
        return False
    document = _hook_document(host_file, held)
    kept = _hook_document(host_file, wanted).get("hooks", {})
    for event, entries in _hook_document(host_file, whole).get("hooks", {}).items():
        only_with_a_list = [entry for entry in entries if entry not in kept.get(event, [])]
        if any(entry in document.get("hooks", {}).get(event, []) for entry in only_with_a_list):
            return False
    if host_file != before_tool.HOST_FILE or not closed:
        return True
    deny = document.get("permissions", {}).get("deny", [])
    return all(before_tool.deny_rule(path) in deny for path in closed)


def _script_gate(target: Path, script: str) -> dict:
    """A gate is the script's own verdict, and what it says is the script's diagnostics — the
    reason, whole, so the person never runs the check again to find it. A script that printed no
    report, having crashed, is quoted by its last lines instead."""
    done = _python(target, [str(target / SCRIPTS / script), "--check"])
    return {"passed": done.returncode == 0, "exit": done.returncode, "said": _diagnostics(done)}


def _diagnostics(done: subprocess.CompletedProcess) -> list:
    try:
        report = json.loads(done.stdout or "")
    except json.JSONDecodeError:
        report = None
    if isinstance(report, dict) and isinstance(report.get("diagnostics"), list):
        return report["diagnostics"]
    return _last_lines(done.stdout or done.stderr)


def _links_resolve(target: Path) -> dict[str, bool]:
    """Per loader link, whether a symlink stands there and reaches a directory of skill files."""
    return {
        link: (target / link).is_symlink() and (target / link).is_dir() and any((target / link).glob("*/SKILL.md"))
        for link in LINKS
    }


def _python(target: Path, arguments: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, *arguments], cwd=target, capture_output=True, encoding="utf-8", env=_child_environment()
    )


def _python_started(target: Path, arguments: list[str], output, errors, environment: dict) -> subprocess.Popen:
    """A check started and left running, writing to the files it is handed; on POSIX it leads a
    session of its own, so its whole group can be ended."""
    return subprocess.Popen(
        [sys.executable, *arguments], cwd=target, stdout=output, stderr=errors,
        env=_child_environment(environment), start_new_session=os.name != "nt",
    )


def _child_environment(base: dict | None = None) -> dict:
    """A child writes UTF-8 whatever the platform's code page: on Windows a piped stdout otherwise
    takes the code page, and a check printing a character outside it gave its reader nothing."""
    return {**(os.environ if base is None else base), "PYTHONDONTWRITEBYTECODE": "1", "PYTHONUTF8": "1"}


def _last_lines(text: str | None, keep: int = 3) -> list[str]:
    return [line for line in (text or "").strip().splitlines() if line][-keep:]


# --- the push's check ------------------------------------------------------------------------

# The method's roots: a push that carries a path under one of them wakes the checks, one that
# carries none runs nothing. `hook.sh` matches the same roots before an interpreter starts.
# TODO q-5jcptm: the roots stand here and in `hook.sh` until each mechanism's table of
# its records carries them.
METHOD_DIRECTORIES = ("docs/", ".agents/")
METHOD_FILES = (ENTRY_FILE, HOST_STUB, LOCAL_FILE)
PUSH_CHECKS = ("questions", "sessions", "tickets", "product", "edges", "mechanisms", "inject_rules", "maintain")
# Seconds a check may run, counted from its start. Every check starts at once, and a tree several
# sessions work in runs several pushes and suites beside them: a check that takes twenty seconds
# alone was seen past sixty there, so the limit is what ends a hang, never a measure of a check.
CHECK_LIMIT = 300.0
COPY_MARK = "gw-push-"
OUTPUTS_SUFFIX = "-out"  # beside each copy, the files its checks write
# The tree's names are fitted to a clone 128 deep: on Windows a copy no deeper than that holds every
# name the tree carries.
COPY_DEPTH = 128
PUSH_HOOK = "pre-push"
PUSH_HOOK_MARK = "# goodwolf: written by harness.py --links; the checks of the method's records at push"
PUSH_HOOK_TEXT = (
    "#!/bin/sh\n"
    f"{PUSH_HOOK_MARK}\n"
    "[ -f .agents/scripts/gw/hook.sh ] && [ -f .agents/scripts/gw/harness.py ] || exit 0\n"
    'exec sh .agents/scripts/gw/hook.sh pre-push "$@"\n'
)
# Every form a link step has written; a hook holding exactly one of them is core's to rewrite.
CORE_PUSH_HOOKS = (PUSH_HOOK_TEXT,)
# Beside another's hook: read the ref lines once, and hand them to every command that reads them.
SHARED_INPUT_LINES = (
    "refs=$(cat)\n"
    'printf \'%s\\n\' "$refs" | sh .agents/scripts/gw/hook.sh pre-push "$@" || exit 1\n'
    "# then, for each command below that reads the ref lines:  printf '%s\\n' \"$refs\" | <that command>\n"
)
LEFTHOOK_LINE = "sh .agents/scripts/gw/hook.sh pre-push {1}"


def pre_push(target: Path, remote: str, ref_lines: str) -> int:
    """A push is checked in a copy of what it sends: each commit it sends that carries a path under
    the method's roots is checked out on its own, the checks its core has run there side by side,
    and any finding refuses the push. What is checked is what is sent, and no other session's
    unfinished write is in it. What is the person's own is read in every commit sent, not in the
    last alone."""
    _speak_utf8()
    target = _work_tree_root(target, source=None)
    if not (target / SCRIPTS).is_dir():
        print(f"pre-push: {target} holds no {SCRIPTS}; nothing to check")
        return 0
    _sweep_abandoned_copies(target)
    refusals = _personal_refusals(target, remote, ref_lines, Path.home())
    for commit in _woken_commits(target, remote, ref_lines):
        refusals += _refusals_in_a_copy(target, commit)
    for refusal in refusals:
        print(f"refused: {refusal}")
    return 1 if refusals else 0


def _personal_refusals(target: Path, remote: str, ref_lines: str, home: Path) -> list[str]:
    """What is the person's own, in every commit a push the hook hands over sends, whatever its
    paths: the copies
    check each ref's last commit alone, and a commit that carries the home path is published by the
    push though a later one takes the path out. What cannot be listed refuses the push."""
    commits: list[str] = []
    for line in ref_lines.splitlines():
        fields = line.split()
        if len(fields) != 4 or _is_zero(fields[1]):
            continue
        held = not _is_zero(fields[3]) and _git_in(target, "cat-file", "-e", f"{fields[3]}^{{commit}}") is not None
        bound = [f"^{fields[3]}"] if held else ["--not", f"--remotes={remote}" if remote else "--remotes"]
        listing = _git_said(target, "rev-list", fields[1], *bound)
        if listing.returncode != 0:
            return [f"the commits {fields[2]} sends could not be listed for what is the person's own"]
        commits += [commit for commit in listing.stdout.split() if commit not in commits]
    if not commits:
        return []
    try:
        kept = personal.listed(target)
    except personal.Unreadable:
        return [personal.UNREADABLE]
    checked = personal.in_commits(target, home, kept, commits)
    return [f"{note.where} {note.problem}, {note.places} place{'' if note.places == 1 else 's'}"
            for note in checked.diagnostics]


def _woken_commits(target: Path, remote: str, ref_lines: str) -> list[str]:
    """Each distinct commit a pushed ref sends whose listing carries a path under the method's
    roots, or cannot be listed: what cannot be listed is checked. A deletion, and a ref that names
    no commit, send nothing to check."""
    woken: list[str] = []
    for line in ref_lines.splitlines():
        fields = line.split()
        if len(fields) != 4 or _is_zero(fields[1]):
            continue
        commit = _git_in(target, "rev-parse", "--verify", "--quiet", f"{fields[1]}^{{commit}}")
        if commit is None or commit in woken:
            continue
        paths = _carried_paths(target, commit, fields[3], remote)
        if paths is None or any(_under_the_method(path) for path in paths):
            woken.append(commit)
    return woken


def _carried_paths(target: Path, commit: str, remote_sha: str, remote: str) -> list[str] | None:
    """What lands: for a ref the remote has, its tree moved to this one, so a force push back to an
    older tree is listed by what it changes; for a ref it lacks, every commit it does not have, a
    root commit's files and a merge's resolution counted. None when Git cannot list it."""
    if _is_zero(remote_sha):
        listing = ["log", "--root", "--no-renames", "--diff-merges=first-parent", "--name-only",
                   "-z", "--format=", commit, "--not", f"--remotes={remote}" if remote else "--remotes"]
    else:
        listing = ["diff", "--no-renames", "--name-only", "-z", remote_sha, commit]
    done = _git_said(target, *listing)
    if done.returncode != 0:
        return None
    return [path for path in done.stdout.split("\0") if path]


def _under_the_method(path: str) -> bool:
    return path.startswith(METHOD_DIRECTORIES) or path in METHOD_FILES


def _is_zero(sha: str) -> bool:
    return set(sha) == {"0"}


def _refusals_in_a_copy(target: Path, commit: str) -> list[str]:
    """The commit checked out on its own, its checks run there, and the copy removed whatever they
    did. On Windows a copy deeper than the tree's names are fitted to refuses by name: a push that
    cannot be checked is never passed as clean."""
    copy = Path(tempfile.gettempdir()) / f"{COPY_MARK}{os.getpid()}-{int(time.time())}-{secrets.token_hex(3)}"
    if os.name == "nt" and len(str(copy)) > COPY_DEPTH:
        return [f"the copy of {commit[:12]} would stand at {copy}, deeper than {COPY_DEPTH} characters"]
    outputs = copy.with_name(f"{copy.name}{OUTPUTS_SUFFIX}")
    outputs.mkdir()
    try:
        made = _git_said_plainly(
            target, {"GIT_LFS_SKIP_SMUDGE": "1"}, "-c", f"core.hooksPath={outputs}",
            "worktree", "add", "--detach", "--lock", str(copy), commit,
        )
        if made.returncode != 0:
            return [f"the copy of {commit[:12]} could not be made: {' / '.join(_last_lines(made.stderr))}"]
        try:
            return _refusals_of_the_checks(copy, commit, outputs)
        finally:
            _remove_copy(target, copy)
    finally:
        shutil.rmtree(outputs, ignore_errors=True)


def _refusals_of_the_checks(copy: Path, commit: str, outputs: Path) -> list[str]:
    """The checks the copy's core has, every one started before any is read; a commit with no
    core has nothing to check, and one whose core lacks a check runs the others and says which."""
    present = [name for name in PUSH_CHECKS if (copy / SCRIPTS / f"{name}.py").is_file()]
    if not present:
        print(f"pre-push: {commit[:12]} holds no {SCRIPTS}; nothing to check")
        return []
    lacking = [name for name in PUSH_CHECKS if name not in present]
    if lacking:
        print(f"pre-push: {commit[:12]}'s core has no {', '.join(lacking)}; the others run")
    environment = _checks_environment(copy)
    with _ProcessTrees() as trees:
        running = [(name, _started_check(copy, name, outputs, environment, trees)) for name in present]
        return [refusal for name, run in running for refusal in _refusals_of(name, run, commit)]


@dataclass
class _Run:
    process: subprocess.Popen
    started: float
    output: Path
    errors: Path


def _started_check(copy: Path, name: str, outputs: Path, environment: dict, trees: "_ProcessTrees") -> _Run:
    """A check writes to a file of its own: `tickets` and `mechanisms` print past a pipe's buffer,
    and a check blocked on a full pipe would spend its limit waiting to be read."""
    output, errors = outputs / f"{name}.out", outputs / f"{name}.err"
    with output.open("wb") as said, errors.open("wb") as complained:
        process = _python_started(copy, [str(copy / SCRIPTS / f"{name}.py"), "--check"], said, complained, environment)
    trees.add(process)
    return _Run(process, time.monotonic(), output, errors)


def _refusals_of(name: str, run: _Run, commit: str) -> list[str]:
    """Any check that exits non-zero refuses, its entries named; one that cannot be read, or runs
    past its limit, refuses with its last lines — a check that cannot be read is never clean."""
    try:
        status = run.process.wait(timeout=max(0.0, run.started + CHECK_LIMIT - time.monotonic()))
    except subprocess.TimeoutExpired:
        last = _last_lines(run.output.read_bytes().decode("utf-8", "replace"))
        return [f"{name} did not finish in {CHECK_LIMIT:.0f} s at {commit[:12]}" + (f": {' / '.join(last)}" if last else "")]
    said = run.output.read_bytes()
    if status == 0:
        return []
    try:
        text = said.decode("utf-8")
        report = json.loads(text)
    except (UnicodeDecodeError, json.JSONDecodeError):
        text, report = said.decode("utf-8", "replace"), None
    entries = (report.get("diagnostics") or []) + (report.get("skipped") or []) if isinstance(report, dict) else []
    if not entries:
        last = _last_lines(text) or _last_lines(run.errors.read_bytes().decode("utf-8", "replace"))
        return [f"{name} failed at {commit[:12]}: {' / '.join(last) or f'exit {status}'}"]
    return [f"{name}: {_entry(entry)}" for entry in entries]


def _entry(entry: object) -> str:
    """A check's entry as the person reads it: its file and line where it has them, then the
    problem. `inject_rules` and `maintain` report strings, `mechanisms` a mechanism."""
    if not isinstance(entry, dict):
        return str(entry)
    place = entry.get("record") or entry.get("mechanism") or ""
    if place and entry.get("line"):
        place = f"{place}:{entry['line']}"
    problem = entry.get("problem") or entry.get("why") or json.dumps(entry, ensure_ascii=False)
    return f"{place}: {problem}" if place else str(problem)


def _checks_environment(copy: Path) -> dict:
    """What Git exports to its hooks would send a check's own Git calls to the clone, not the copy:
    `GIT_DIR` from a linked worktree, `GIT_INDEX_FILE` from a commit hook. Git's own list of them is
    cleared."""
    environment = dict(os.environ)
    for name in _local_git_variables(copy):
        environment.pop(name, None)
    return environment


def _local_git_variables(where: Path) -> list[str]:
    done = subprocess.run(["git", "rev-parse", "--local-env-vars"], cwd=where, capture_output=True, encoding="utf-8")
    return done.stdout.split() if done.returncode == 0 else ["GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"]


def _git_said_plainly(target: Path, setting: dict, *arguments: str) -> subprocess.CompletedProcess:
    """A Git call that makes or removes a copy: `GIT_INDEX_FILE`, as a commit hook exports it, would
    have the copy's index written into that file and leave the copy none."""
    environment = {key: value for key, value in os.environ.items() if key != "GIT_INDEX_FILE"}
    environment.update(setting)
    return subprocess.run(["git", "-C", str(target), *arguments], capture_output=True, encoding="utf-8", env=environment)


def _remove_copy(target: Path, copy: Path) -> None:
    """Git deletes its own record of a copy even when the folder will not go, so the folder is then
    deleted here; a removal that still fails is said, with the folder, and the verdict stands."""
    _git_said_plainly(target, {}, "worktree", "remove", "-f", "-f", str(copy))
    if copy.exists():
        try:
            shutil.rmtree(copy, onexc=_writable_then_retry)
        except OSError:
            pass
    if copy.exists():
        print(f"pre-push: the copy at {copy} could not be removed")


def _sweep_abandoned_copies(target: Path) -> None:
    """Copies a killed push left: each named by this mode's mark, whose process is no longer alive,
    in the temporary directory and in Git's own list. A copy a live push holds is never touched, and
    no other worktree of the clone is pruned."""
    common = _git_in(target, "rev-parse", "--path-format=absolute", "--git-common-dir")
    marked = {path for path in Path(tempfile.gettempdir()).glob(f"{COPY_MARK}*") if _of_this_clone(path, common)}
    listed = _git_in(target, "worktree", "list", "--porcelain") or ""
    marked |= {Path(line[len("worktree "):]) for line in listed.splitlines()
               if line.startswith("worktree ") and Path(line[len("worktree "):]).name.startswith(COPY_MARK)}
    for copy in marked:
        owner = _copy_owner(copy.name)
        if owner is None or _alive(*owner):
            continue
        if copy.name.endswith(OUTPUTS_SUFFIX):
            shutil.rmtree(copy, ignore_errors=True)
        else:
            _remove_copy(target, copy)


def _of_this_clone(folder: Path, common: str | None) -> bool:
    """A copy names the clone it was made from in its `.git` file; one of another clone is left to
    that clone's next push. An output folder, or a copy whose checkout never finished, names none
    and is anyone's to sweep."""
    pointer = folder / ".git"
    if not pointer.is_file():
        return True
    try:
        named = pointer.read_text(encoding="utf-8").strip().removeprefix("gitdir:").strip()
    except OSError:
        return False
    return common is not None and _within(Path(named), Path(common))


def _copy_owner(name: str) -> tuple[int, float] | None:
    match = re.fullmatch(rf"{re.escape(COPY_MARK)}(\d+)-(\d+)-[0-9a-f]+(?:{re.escape(OUTPUTS_SUFFIX)})?", name)
    return (int(match.group(1)), float(match.group(2))) if match else None


def _alive(pid: int, made_at: float) -> bool:
    """Whether the push that made a copy still runs. On Windows a pid is soon reused, so the
    process must also have started before the copy was made."""
    if os.name != "nt":
        try:
            os.kill(pid, 0)
        except ProcessLookupError:
            return False
        except PermissionError:
            return True
        return True
    import ctypes
    from ctypes import wintypes

    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel.OpenProcess.restype = wintypes.HANDLE
    kernel.OpenProcess.argtypes = (wintypes.DWORD, wintypes.BOOL, wintypes.DWORD)
    handle = kernel.OpenProcess(0x1000, False, pid)  # PROCESS_QUERY_LIMITED_INFORMATION
    if not handle:
        return ctypes.get_last_error() == 5  # access denied: someone's process, alive
    try:
        code = wintypes.DWORD()
        kernel.GetExitCodeProcess(handle, ctypes.byref(code))
        if code.value != 259:  # STILL_ACTIVE
            return False
        times = [wintypes.FILETIME() for _ in range(4)]
        kernel.GetProcessTimes(handle, *(ctypes.byref(each) for each in times))
        started = ((times[0].dwHighDateTime << 32) | times[0].dwLowDateTime) / 1e7 - 11644473600
        return started <= made_at + 1
    finally:
        kernel.CloseHandle(handle)


class _ProcessTrees:
    """Every check started in a copy is ended with every process it started before the copy goes:
    a grandchild holding a file open keeps Windows from deleting the copy. On Windows each check
    is put in one Job Object, terminated on leaving; elsewhere each leads a session of its own,
    whose group is ended."""

    def __enter__(self) -> "_ProcessTrees":
        self.processes: list[subprocess.Popen] = []
        self.outside: list[subprocess.Popen] = []  # those the job would not take, ended by `taskkill`
        self.job = None
        if os.name == "nt":
            import ctypes

            self.kernel = ctypes.WinDLL("kernel32", use_last_error=True)
            self.kernel.CreateJobObjectW.restype = ctypes.c_void_p
            self.job = self.kernel.CreateJobObjectW(None, None)
        return self

    def add(self, process: subprocess.Popen) -> None:
        self.processes.append(process)
        if self.job:
            import ctypes

            if not self.kernel.AssignProcessToJobObject(ctypes.c_void_p(self.job), ctypes.c_void_p(int(process._handle))):
                self.outside.append(process)

    def __exit__(self, *_: object) -> None:
        if self.job:
            import ctypes

            self.kernel.TerminateJobObject(ctypes.c_void_p(self.job), 1)
            self.kernel.CloseHandle(ctypes.c_void_p(self.job))
            for process in self.outside:
                subprocess.run(["taskkill", "/F", "/T", "/PID", str(process.pid)], capture_output=True)
        else:
            import signal

            for process in self.processes:
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except (ProcessLookupError, PermissionError):
                    pass
        for process in self.processes:
            try:
                process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                pass


def _speak_utf8() -> None:
    """The mode prints the paths its checks name through the pipe an agent's tool reads; on Windows
    that pipe's default code page cannot hold them all."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")


# --- helpers ---------------------------------------------------------------------------------


def _git_said(target: Path, *arguments: str) -> subprocess.CompletedProcess:
    """Git's whole answer: a refusal names its cause on stderr, and one caller reads it."""
    return subprocess.run(["git", "-C", str(target), *arguments], capture_output=True, encoding="utf-8")


def _git_in(target: Path, *arguments: str) -> str | None:
    done = _git_said(target, *arguments)
    return done.stdout.strip() if done.returncode == 0 else None


def _resolves_to(link: Path, skills: Path) -> bool:
    try:
        return link.resolve() == skills and link.is_dir()
    except OSError:
        return False


def _written_to(link: Path, skills: Path) -> bool:
    """Whether the link's own text names the skills directory, asked without following it: a
    process that cannot see through a link, as inside a sandbox, still reads where it points."""
    text = _link_text(link)
    if text is None:
        return False
    pointed = os.path.normpath(os.path.join(link.parent.resolve(), text.removeprefix("\\\\?\\")))
    return os.path.normcase(pointed) == os.path.normcase(str(skills))


def _is_junction(path: Path) -> bool:
    try:
        return os.lstat(path).st_reparse_tag == stat.IO_REPARSE_TAG_MOUNT_POINT
    except (AttributeError, OSError):
        return False


def _prune_empty_directories(top: Path) -> None:
    for directory in sorted((path for path in top.rglob("*") if path.is_dir()), reverse=True):
        if not any(directory.iterdir()):
            directory.rmdir()


def _line_at(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def _read(path: Path) -> str:
    with path.open(encoding="utf-8", newline="") as handle:
        return handle.read()


def _write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
