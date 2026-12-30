# Mechanism: harness
"""Placing a ref of the repository into a tree that is not its own, updating it, and checking it."""

from __future__ import annotations

import contextlib
import datetime
import errno
import hashlib
import io
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

from repository import SCRIPTS, RepositoryCase, folder_listing, proves_a_process

import before_tool
import harness
import inject_rules
import mechanisms
import product
import questions

KEEPER = ".agents/skills/keeper/SKILL.md"
# The keeper is the sample mechanism's instruction file, so its body opens by naming it.
KEEPER_NAMES = "Mechanism: sample\n\n"
HARNESS_SKILL = ".agents/skills/harness/SKILL.md"
TICKET_SKILL = ".agents/skills/ticket/SKILL.md"
TICKET_SKILL_TEXT = (
    "---\nname: ticket\ndescription: mints tickets\n---\n\n"
    '<straw-dog question="q-0002">Mechanism: not yet</straw-dog>\n\n'
    "Mint them.\n"
)
QUESTIONS_SKILL = ".agents/skills/questions/SKILL.md"
QUESTIONS_SKILL_TEXT = (
    "---\nname: questions\ndescription: keeps the open questions\n---\n\n"
    '<straw-dog question="q-0002">Mechanism: not yet</straw-dog>\n\n'
    "Keep them.\n"
)
STORE_ARRIVAL = ".agents/skills/questions/STORE-ARRIVAL.md"
STORE = "docs/questions"
PRODUCT_SKILL = ".agents/skills/product/SKILL.md"
PRODUCT_SKILL_TEXT = (
    "---\nname: product\ndescription: keeps the product document\n---\n\n"
    '<straw-dog question="q-0002">Mechanism: not yet</straw-dog>\n\n'
    "Keep it.\n"
)
PRODUCT_ARRIVAL = ".agents/skills/product/PRODUCT-ARRIVAL.md"
PRODUCT_DOCUMENT = "docs/product.md"
FIXTURE_PRODUCT = "# What the fixture is for\n\n## Answers\n\n| answer | causes | waits on |\n|---|---|---|\n"


def product_arrival_text(said: str = FIXTURE_PRODUCT, root: str = "What is the fixture for?") -> str:
    return f"# The fixture's empty product document\n\n```root\n{root}\n```\n\n```product-document\n{said}```\n"
# The fixture's own words, never the shipped ones: an install seeding these proves the installer
# carries no root of its own.
FIXTURE_ROOTS = ("What is the fixture for?", "How is the fixture built?", "Where does the fixture live?")


def store_arrival_text(*roots: str) -> str:
    lines = "".join(f"{root}\n" for root in roots)
    return f"# What the store holds before anything has happened in it\n\nMachine input.\n\n```roots\n{lines}```\n"


# The fixture's own wiring, one shelf file per host file at the host file's own path; the sample
# mechanism declares the Claude Code file as its part, so the shape gate depends on the merge.
FIXTURE_WIRING = {
    ".claude/settings.json": {"hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": "sample --hook claude-code"}]}]}},
    ".codex/hooks.json": {"hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": "sample --hook codex"}]}]}},
    ".cursor/hooks.json": {"version": 1, "hooks": {"sessionStart": [{"command": "sample --hook cursor"}]}},
}


def shelf_path(host_file: str) -> str:
    return f"{questions.HOOKS}{host_file}"


def without_mechanism_line(text: str) -> str:
    """A core script as a tree that does not declare its mechanism would hold it: the first line
    naming that mechanism taken out, the rest as written."""
    first, _, rest = text.partition("\n")
    return rest if first.startswith("# Mechanism:") else text


HARNESS_SKILL_TEXT = (
    "---\nname: harness\ndescription: places core\n---\n\n"
    '<straw-dog question="q-0002">Mechanism: not yet</straw-dog>\n\n'
    "Repository: https://github.com/example/placed-by-the-fixture.git\n\n"
    "The claim line comes first because the shape check reads the body's first line; the\n"
    "repository line sits below it, which is what core's own harness skill does.\n"
)
DOC = ".agents/mechanisms/sample/sample.md"
TICKET = "docs/tickets/01-0002-sweep.md"
WRAPPED_RULE = "Run the sweep first in every session."
ENTRY = (
    "# Entry contract\n\n"
    "Entry contract: v3, 2026-09-01.\n\n"
    "Open your first reply with the line above.\n\n"
    '<straw-dog question="q-0002">\n'
    f"{WRAPPED_RULE}\n"
    "</straw-dog>\n\n"
    "## Project-local\n\n"
    '<installed by="local">\n'
    "**L1** The origin's own answer, which must not travel.\n"
    "</installed>\n\n"
    "- Doing it is sample work: use /keeper.\n"
)
SAMPLE_DOC = (
    "# sample — one line saying what it is\n\n"
    f"- **instruction** `{KEEPER}` — the act\n"
    "- **state** installed\n"
    "- **record of** what must always hold\n"
    "- **owner** core\n\n"
    "## How it works\n\nProse nothing parses.\n\n"
    "## Moments\n\n"
    "| moment | instructed by | kind, and why |\n|---|---|---|\n"
    f"| keeping | `{KEEPER}` | |\n"
    '| sweeping | — | <straw-dog question="q-0002">not yet</straw-dog> |\n\n'
    "## Install adds, uninstall removes\n\n"
    f"| part | where |\n|---|---|\n| instruction file | `{KEEPER}` |\n"
    '| Claude Code\'s hook wiring | `.claude/settings.json` → "--hook claude-code" |\n\n'
    "## Relies on, and does not own\n\n"
    "| part | where | owner |\n|---|---|---|\n| corpus reader | `.agents/scripts/gw/docs_corpus.py` | nobody removable |\n\n"
    "## What it produces, and who reads it\n\nThe declaration, read by whoever amends this.\n\n"
    "## Not yet at the shape\n\nThe honest gaps.\n\n"
    "## What retires this\n\nA better shape.\n\n"
    "## What would show it working, graded by someone who did not build it\n\n"
    "The next mechanism declared passes unedited.\n"
)
ARRIVAL_TEST = (
    "import unittest\n\n\n"
    "class Arrival(unittest.TestCase):\n"
    "    def test_the_scripts_arrived(self):\n"
    "        self.assertTrue(True)\n"
)
LICENSE_TEXT = "MIT License\n\nCopyright (c) 2026 the fixture's contributors\n"
# A local file the injector refuses only once it reads the shipped rules: sample declares no P9.
LOCAL_OVERRIDING_NO_RULE = (
    "# local\n\n| target | anchor |\n|---|---|\n| `AGENTS.md` | `## Project-local` |\n\n"
    "## L1 — ours\n\n- **target** `AGENTS.md`\n- **overrides** `sample/P9`\n"
    "- **authority** the user, 2026-09-21\n\n<rule>\nOur answer.\n</rule>\n"
)
INSTALLED_LICENSE = ".agents/LICENSE"
FRONT_PAGE = (
    "# The repository's front page, shipped beside the harness skill\n\n"
    "Its evidence: [the panel](docs/research/panel.md), a document only the origin has.\n"
)
INSTALLED_FRONT_PAGE = ".agents/skills/harness/README.md"
# A mechanism of a tree's own, as a project writes one: declared `owner` `local`, with a skill, a
# shelf beside it, a script among core's, a check under the project's own tools, a rule installed
# into a core skill, and a record of its own under `docs/` that every file of it names.
TUNING_DOC = ".agents/mechanisms/tuning/tuning.md"
TUNING_RULES = ".agents/mechanisms/tuning/tuning.rules.md"
TUNING_SKILL = ".agents/skills/tuning/SKILL.md"
TUNING_SHELF = ".agents/skills/tuning/RECORDS.md"
TUNING_SCRIPT = ".agents/scripts/gw/tuning.py"
TUNING_CHECK = "tools/tune/check.sh"
TUNING_RECORD = "docs/performance-audit.md"
TUNING_BLOCK = '<installed by="tuning">'
TUNING_UNDER_CORE = (TUNING_DOC, TUNING_RULES, TUNING_SKILL, TUNING_SHELF, TUNING_SCRIPT)


def tuning_mechanism(owner: str = "local") -> dict[str, str]:
    """Every file of the mechanism, by its path from the tree's root."""
    return {
        TUNING_DOC: (
            "# tuning — how fast the thing runs\n\n"
            f"- **instruction** `{TUNING_SKILL}` — the act\n"
            "- **state** always on\n"
            "- **record of** what must always hold\n"
            f"- **owner** {owner}\n\n"
            "## How it works\n\nProse nothing parses.\n\n"
            "## Moments\n\n"
            f"| moment | instructed by | kind, and why |\n|---|---|---|\n| tuning | `{TUNING_SKILL}` | |\n\n"
            "## Install adds, uninstall removes\n\n"
            f"| part | where |\n|---|---|\n| the act | `{TUNING_SKILL}` |\n| the records' format | `{TUNING_SHELF}` |\n"
            f"| the script | `{TUNING_SCRIPT}` |\n| the check | `{TUNING_CHECK}` |\n\n"
            f"## What it produces, and who reads it\n\nThe audit, `{TUNING_RECORD}`, read by whoever tunes.\n\n"
            "## Not yet at the shape\n\nThe honest gaps.\n\n"
            "## What retires this\n\nA faster thing.\n\n"
            "## What would show it working, graded by someone who did not build it\n\n"
            "A drop is caught the night it lands.\n"
        ),
        TUNING_RULES: (
            f"# tuning — the project's own rules\n\n| target | anchor |\n|---|---|\n| `{KEEPER}` | `# Keeper` |\n\n"
            f"## T1 — theirs\n\n- **target** `{KEEPER}`\n- **authority** the user, 2026-11-16\n\n"
            f"<rule>\nTune before keeping; the method is `{TUNING_RECORD}`.\n</rule>\n"
        ),
        TUNING_SKILL: f"Mechanism: tuning\n\n# Tuning\n\nThe method is `{TUNING_RECORD}`.\n",
        TUNING_SHELF: f"# Records\n\nEach run is a row of {TUNING_RECORD}.\n",
        TUNING_SCRIPT: f'# Mechanism: tuning\nMETHOD = "{TUNING_RECORD}"\n',
        TUNING_CHECK: "#!/bin/sh\n# Mechanism: tuning\n",
        TUNING_RECORD: "# The audit\n",
    }


def platform_makes_symlinks() -> bool:
    """Whether this machine lets a process create a directory symlink; the platform's answer is
    read from a run, never assumed, so the case proves whichever path the machine takes."""
    with tempfile.TemporaryDirectory() as workspace:
        real = Path(workspace) / "real"
        real.mkdir()
        try:
            os.symlink("real", Path(workspace) / "link", target_is_directory=True)
        except OSError:
            return False
        return True


class History:
    """The source's commits and tags when no repository holds them: each commit a snapshot of the
    source folder, named as Git would name one."""

    def __init__(self) -> None:
        self.commits: dict[str, dict[str, bytes]] = {}
        self.tags: dict[str, str] = {}
        self.head: str | None = None
        self.date = datetime.date.today().isoformat()

    def commit(self, files: dict[str, bytes]) -> None:
        named = hashlib.sha1(repr((len(self.commits), sorted(files.items()))).encode()).hexdigest()
        self.commits[named] = files
        self.head = named

    def tag(self, name: str) -> None:
        self.tags[name] = self.head

    def commit_of(self, ref: str) -> str | None:
        if ref == "HEAD":
            return self.head
        if ref in self.tags:
            return self.tags[ref]
        matching = [named for named in self.commits if named.startswith(ref)]
        return matching[0] if len(matching) == 1 and len(ref) >= 4 else None

    def tag_of(self, commit: str) -> str | None:
        return next((name for name, tagged in self.tags.items() if tagged == commit), None)


class HeldSource(harness.Source):
    """The source read from a `History` instead of a clone: it answers the reads `Source` makes
    of Git, and inherits every choice `Source` makes on what they return."""

    def __init__(self, repository: str, history: History) -> None:
        super().__init__(repository)
        self.history = history

    def __enter__(self) -> HeldSource:
        return self

    def __exit__(self, *_: object) -> None:
        pass

    def _commit(self, ref: str) -> str | None:
        return self.history.commit_of(ref)

    def _tag(self, commit: str) -> str | None:
        return self.history.tag_of(commit)

    def _short(self, commit: str) -> str:
        return commit[:7]

    def _date(self, commit: str) -> str:
        return self.history.date

    def _held(self, ref: harness.Ref, paths: tuple[str, ...]) -> dict[str, bytes]:
        at = self.history.commits[ref.commit]
        return {name: data for name, data in at.items() if any(name == path or name.startswith(path + "/") for path in paths)}


def plain_target_git(target: Path, *arguments: str) -> subprocess.CompletedProcess:
    """What Git says of a plain folder that is the top of its own work tree, with no origin and
    no setting of its own."""
    if arguments == ("rev-parse", "--show-toplevel"):
        return subprocess.CompletedProcess(arguments, 0, str(target), "")
    if arguments[:2] == ("rev-parse", "--git-path") and len(arguments) == 3:
        return subprocess.CompletedProcess(arguments, 0, f".git/{arguments[2]}", "")
    if arguments == ("rev-parse", "--path-format=absolute", "--git-common-dir"):
        return subprocess.CompletedProcess(arguments, 0, (target / ".git").as_posix(), "")
    return subprocess.CompletedProcess(arguments, 1, "", "")


DUBIOUS_OWNERSHIP = (
    "fatal: detected dubious ownership in repository at '{target}'\n"
    "'{target}/.git' is owned by:\n\t'S-1-5-21-1008'\nbut the current user is:\n\t'S-1-5-21-1001'\n"
    "To add an exception for this directory, call:\n\n"
    "\tgit config --global --add safe.directory {target}\n"
)


def git_refusing_ownership(target: Path, *arguments: str) -> subprocess.CompletedProcess:
    """Git's refusal as issue 1 recorded it, word for word: the suite's Git predates the
    ownership check, so the refusal is proved against the message Git prints where it has one."""
    return subprocess.CompletedProcess(arguments, 128, "", DUBIOUS_OWNERSHIP.format(target=target.as_posix()))


def git_checks_ownership() -> bool:
    """Whether this machine's Git refuses a repository owned by another identity, asked by Git's
    own test knob; a Git older than 2.35.2 has no such check and the knob does nothing."""
    with tempfile.TemporaryDirectory() as workspace:
        subprocess.run(["git", "init", "--quiet", workspace], capture_output=True)
        asked = subprocess.run(
            ["git", "-C", workspace, "rev-parse", "--show-toplevel"],
            capture_output=True, encoding="utf-8", env={**os.environ, "GIT_TEST_ASSUME_DIFFERENT_OWNER": "1"},
        )
        return asked.returncode != 0 and "dubious ownership" in asked.stderr


def checks_in_process(target: Path, arguments: list[str]) -> subprocess.CompletedProcess:
    """The gate's child, run as its `main`: the fixture's target holds copies of the live scripts,
    so the module already loaded is the one the child would have run, rooted where the child
    would have rooted itself."""
    script = Path(arguments[0])
    module = {"inject_rules.py": inject_rules, "mechanisms.py": mechanisms}[script.name]
    said, complained = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(said), contextlib.redirect_stderr(complained):
        status = module.main(arguments[1:], root=script.parents[3])
    return subprocess.CompletedProcess(arguments, status, said.getvalue(), complained.getvalue())


class TwoTrees(RepositoryCase):
    """A source holding a small core with the live scripts, and a target beside it. The source's
    history is held in memory and the gate's checks run in-process, unless the case proves a
    process — then both trees are real repositories and the gate starts its children."""

    def setUp(self) -> None:
        super().setUp()
        self.source = self.root
        if not self._proves_a_process():
            self.history = History()
            self._patch(harness, "Source", lambda repository: HeldSource(repository, self.history))
            self._patch(harness, "_git_said", plain_target_git)
            self._patch(harness, "_python", checks_in_process)
            # The loaded module is the incoming ref's installer, already handed the run.
            handed = unittest.mock.patch.dict(os.environ, {harness.HANDED_OFF: "the tree's"})
            handed.start()
            self.addCleanup(handed.stop)
        self.seed_source()
        self.target = self.another_repository()

    def commit(self, message: str = "records") -> None:
        if self._proves_a_process():
            super().commit(message)
        else:
            self.history.commit({name: (self.source / name).read_bytes() for name in folder_listing(self.source)})

    def tag(self, name: str) -> None:
        if self._proves_a_process():
            self.git("tag", name)
        else:
            self.history.tag(name)

    def remove(self, *names: str) -> None:
        """Takes files or whole directories out of the source; the next commit records it."""
        for name in names:
            path = self.source / name
            if path.is_dir():
                shutil.rmtree(path)
            else:
                path.unlink()

    def seed_source(self) -> None:
        self.write(KEEPER, f"---\nname: keeper\ndescription: keeps\n---\n\n{KEEPER_NAMES}# Keeper\n\nKeep things.\n")
        self.write(HARNESS_SKILL, HARNESS_SKILL_TEXT)
        self.write(TICKET_SKILL, TICKET_SKILL_TEXT)
        self.write(QUESTIONS_SKILL, QUESTIONS_SKILL_TEXT)
        # The shipped form: the purpose root's line names the product shelf that declares it.
        self.write(STORE_ARRIVAL, store_arrival_text(f"from {PRODUCT_ARRIVAL}", *FIXTURE_ROOTS[1:]))
        self.write(PRODUCT_SKILL, PRODUCT_SKILL_TEXT)
        self.write(PRODUCT_ARRIVAL, product_arrival_text())
        for host_file, wiring in FIXTURE_WIRING.items():
            self.write(shelf_path(host_file), json.dumps(wiring, indent=2) + "\n")
        self.write(DOC, SAMPLE_DOC)
        self.write("AGENTS.md", ENTRY)
        self.write("CLAUDE.md", "@AGENTS.md\n")
        self.write(".agents/README.md", "# Installed harness\n\nSkills live under `skills/`.\n")
        self.write(".agents/glossary.md", "# The development method\n\n**Recipient**: a tree that received core.\n")
        for script in SCRIPTS.glob("*.py"):
            # A real gate runs these copies as its children; an in-memory one runs the loaded
            # modules, so a line naming the script stands in and nothing tokenizes the live code.
            if self._proves_a_process():
                # This fixture's core declares only sample, so a script's line naming the
                # mechanism that owns it in core would name one declared nowhere here.
                text = without_mechanism_line(script.read_text(encoding="utf-8"))
            else:
                text = f"# {script.name}: the gate runs the loaded module in its place\n"
            self.write(f".agents/scripts/gw/{script.name}", text)
        self.write(".agents/scripts/gw/test/test_arrival.py", ARRIVAL_TEST)
        self.write(TICKET, "# Sweep\n")
        self.write("README.md", FRONT_PAGE)
        self.write("LICENSE", LICENSE_TEXT)
        self.write("local.rules.md", "# local — never shipped\n")
        self.commit("core")

    def run_harness(self, *operands: str) -> tuple[int, dict]:
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            status = harness.main([str(self.target), *operands, "--from", str(self.source)])
        return status, json.loads(said.getvalue())

    def target_text(self, name: str) -> str:
        with (self.target / name).open(encoding="utf-8", newline="") as handle:
            return handle.read()

    def target_snapshot(self) -> dict[str, bytes]:
        """Every byte of the target, and its index where the case may start a process. The
        snapshot trusts the target itself, so a case that makes Git distrust it can still look."""
        files = {name: (self.target / name).read_bytes() for name in folder_listing(self.target)}
        if not self._proves_a_process():
            return files
        trusted = f"safe.directory={self.target.resolve().as_posix()}"
        index = subprocess.run(
            ["git", "-c", trusted, "ls-files", "--stage"],
            cwd=self.target, capture_output=True, encoding="utf-8", check=True,
        ).stdout
        return {**files, "<index>": index.encode()}

    def short_head(self) -> str:
        if self._proves_a_process():
            return self.git("rev-parse", "--short", "HEAD").strip()
        return self.history.head[:7]


# --- the pure parts -----------------------------------------------------------------------------


class TheShear(unittest.TestCase):
    def test_a_block_wrapper_leaves_with_its_lines_and_the_rule_stays(self) -> None:
        text = "# A\n\n<straw-dog question=\"q-0001\">\nThe rule.\n</straw-dog>\n\n## B\n"

        self.assertEqual("# A\n\nThe rule.\n\n## B\n", harness.sheared("a.md", text))

    def test_an_inline_wrapper_in_a_table_cell_leaves_the_row_a_row(self) -> None:
        text = '| sweeping | — | <straw-dog question="q-0001">not yet</straw-dog> |\n'

        self.assertEqual("| sweeping | — | not yet |\n", harness.sheared("a.md", text))

    def test_nested_wrappers_all_leave_and_the_content_is_joined_as_written(self) -> None:
        text = (
            '<straw-dog question="q-0001">\n'
            'Outer says <straw-dog question="q-0001.0001">inner</straw-dog> too.\n'
            "</straw-dog>\n"
        )

        self.assertEqual("Outer says inner too.\n", harness.sheared("a.md", text))

    def test_a_wrapper_drawn_in_a_fence_or_a_code_span_is_left_alone(self) -> None:
        text = (
            "Write `<straw-dog question=\"q-N\">` around it.\n\n"
            "```md\n<straw-dog question=\"q-0001\">rule</straw-dog>\n```\n"
        )

        self.assertEqual(text, harness.sheared("a.md", text))

    def test_an_unbalanced_wrapper_refuses_naming_the_file(self) -> None:
        with self.assertRaises(harness.Refused) as refused:
            harness.sheared("a.md", '<straw-dog question="q-0001">\nRule.\n')

        self.assertIn("a.md", str(refused.exception))
        self.assertIn("never closes", str(refused.exception))

    def test_a_tag_that_never_ends_refuses_as_malformed_naming_its_line(self) -> None:
        with self.assertRaises(harness.Refused) as refused:
            harness.sheared("a.md", '# A\n<straw-dog question="q-0001"\nRule.\n</straw-dog>\n')

        self.assertIn("a.md:2", str(refused.exception))
        self.assertIn("malformed", str(refused.exception))

    def test_a_close_before_any_open_refuses_naming_its_line(self) -> None:
        with self.assertRaises(harness.Refused) as refused:
            harness.sheared("a.md", 'Rule.\n</straw-dog>\n<straw-dog question="q-0001">\nMore.\n')

        self.assertIn("a.md:2", str(refused.exception))
        self.assertIn("nothing opened", str(refused.exception))

    def test_a_todo_loses_its_binding_and_keeps_its_words(self) -> None:
        code = "x = 1\n# TODO q-0002: the shear strips\n# this on install.\n"

        self.assertEqual("x = 1\n# TODO: the shear strips\n# this on install.\n", harness.todo_bindings_sheared(code))


class TheFrontPage(unittest.TestCase):
    """The front page is the origin's document, not core text: it ships as written, a straw dog
    sheared like any shipped page, its links the origin's, and the leak rule does not read it."""

    REF = harness.Ref("goodwolf-harness", "0123abc" * 5 + "01234", "v1", "2026-10-11")
    TEXT = (
        "# Front\n\n"
        "The table: [peers](docs/research/peers.md); the rules: [AGENTS.md](AGENTS.md).\n"
        '<straw-dog question="q-0001">Not yet.</straw-dog>\n'
    )

    def test_ships_as_written_with_its_links_and_refuses_nothing(self) -> None:
        shipped = harness.shipped(
            harness.INSTALLED_FRONT_PAGE, self.TEXT, self.REF, "https://github.com/o/goodwolf-harness.git"
        )

        self.assertIn("[peers](docs/research/peers.md)", shipped)
        self.assertIn("[AGENTS.md](AGENTS.md)", shipped)
        self.assertNotIn("<straw-dog", shipped)
        self.assertIn("Not yet.", shipped)


class AScriptsCitation(unittest.TestCase):
    """The leak rule read in code: a shipped script citing a document only the origin has cannot
    ship, and a test under the scripts' test folder is exempt."""

    REF = TheFrontPage.REF
    CITING = f'SWEEP = "{TICKET}"\n'

    def test_a_script_citing_an_origin_document_refuses_naming_both(self) -> None:
        with self.assertRaises(harness.Refused) as refused:
            harness.shipped(".agents/scripts/gw/sweep.py", self.CITING, self.REF, "o")

        self.assertIn(f"ship: .agents/scripts/gw/sweep.py cites {TICKET}", str(refused.exception))

    def test_a_test_citing_it_ships_as_written(self) -> None:
        path = ".agents/scripts/gw/test/test_sweep.py"

        self.assertEqual(self.CITING, harness.shipped(path, self.CITING, self.REF, "o"))


class TheLocalBlockStrip(unittest.TestCase):
    def test_the_block_and_the_newline_the_installer_added_leave_and_the_rest_is_byte_identical(self) -> None:
        around = "## Project-local\n\n<installed by=\"shape\">\n**R7** Core's.\n</installed>\n"
        text = around + '\n<installed by="local">\n**L1** Ours.\n</installed>\n' + "\n## Straw dogs\n"

        self.assertEqual(around + "\n## Straw dogs\n", harness.without_local_blocks("AGENTS.md", text))

    def test_a_block_that_never_closes_refuses_naming_the_file(self) -> None:
        text = '## Project-local\n\n<installed by="local">\n**L1** Ours.'

        with self.assertRaises(harness.Refused) as refused:
            harness.without_local_blocks("AGENTS.md", text)

        self.assertIn("ship: AGENTS.md", str(refused.exception))
        self.assertIn("the local block opens and never closes", str(refused.exception))


class TheStamp(unittest.TestCase):
    def test_the_announce_line_names_the_repository_and_the_ref_and_keeps_the_lines_ending(self) -> None:
        ref = harness.Ref("goodwolf-harness", "abc" * 13 + "d", "abc1234", "2026-09-20")
        text = "# Entry contract\r\n\r\nEntry contract: v13, 2026-09-20.\r\n\r\nOpen with it.\r\n"

        self.assertEqual(
            "# Entry contract\r\n\r\nEntry contract: goodwolf-harness@abc1234, 2026-09-20.\r\n\r\nOpen with it.\r\n",
            harness.stamped(text, ref),
        )

    def test_an_entry_file_with_no_announce_line_refuses(self) -> None:
        ref = harness.Ref("goodwolf-harness", "a" * 40, "aaaaaaa", "2026-09-20")

        with self.assertRaises(harness.Refused) as refused:
            harness.stamped("# Something else\n", ref)

        self.assertIn("not the harness", str(refused.exception))


CORE_START = {"type": "command", "command": "core --hook start"}
CORE_PROMPT = {"type": "command", "command": "core --hook prompt"}
THEIRS = {"type": "command", "command": "their-own-check"}


def wiring(**events: list) -> str:
    return json.dumps({"hooks": events})


class TheWiring(unittest.TestCase):
    """Core's hook entries merged into a host file the project shares with core."""

    def test_into_no_file_the_wiring_is_written_whole(self) -> None:
        said = harness.wired(".codex/hooks.json", None, wiring(SessionStart=[CORE_START]), None)

        self.assertEqual({"hooks": {"SessionStart": [CORE_START]}}, json.loads(said))
        self.assertTrue(said.endswith("}\n"))

    def test_the_projects_own_hooks_and_keys_stay_first_and_unchanged(self) -> None:
        theirs = json.dumps({"permissions": {"allow": ["Bash(ls)"]}, "hooks": {"SessionStart": [THEIRS]}})

        said = json.loads(harness.wired(".claude/settings.json", theirs, wiring(SessionStart=[CORE_START]), None))

        self.assertEqual({"allow": ["Bash(ls)"]}, said["permissions"])
        self.assertEqual([THEIRS, CORE_START], said["hooks"]["SessionStart"])

    def test_an_entry_already_present_is_not_appended_and_nothing_is_written(self) -> None:
        held = json.dumps({"hooks": {"SessionStart": [CORE_START, THEIRS]}})

        self.assertIsNone(harness.wired(".codex/hooks.json", held, wiring(SessionStart=[CORE_START]), None))

    def test_an_entry_that_left_core_is_removed_and_the_projects_neighbour_kept(self) -> None:
        held = json.dumps({"hooks": {"SessionStart": [CORE_START, THEIRS], "Stop": [CORE_PROMPT]}})
        previous = wiring(SessionStart=[CORE_START], Stop=[CORE_PROMPT])

        said = json.loads(harness.wired(".codex/hooks.json", held, wiring(SessionStart=[CORE_START]), previous))

        self.assertEqual({"SessionStart": [CORE_START, THEIRS], "Stop": []}, said["hooks"])

    def test_a_key_beside_the_hooks_is_written_when_absent_and_refused_when_it_differs(self) -> None:
        core = json.dumps({"version": 1, "hooks": {"sessionStart": [CORE_START]}})

        written = json.loads(harness.wired(".cursor/hooks.json", json.dumps({"hooks": {}}), core, None))
        with self.assertRaises(harness.Refused) as refused:
            harness.wired(".cursor/hooks.json", json.dumps({"version": 2}), core, None)

        self.assertEqual(1, written["version"])
        self.assertIn(".cursor/hooks.json", str(refused.exception))
        self.assertIn("version", str(refused.exception))

    def test_a_host_file_of_the_wrong_shape_is_refused_naming_it(self) -> None:
        for held in ("{not json", "[]", '{"hooks": []}', '{"hooks": {"SessionStart": {}}}'):
            with self.subTest(held=held), self.assertRaises(harness.Refused) as refused:
                harness.wired(".claude/settings.json", held, wiring(SessionStart=[CORE_START]), None)
            self.assertIn(".claude/settings.json", str(refused.exception))

    def test_a_wiring_holds_when_every_core_entry_and_key_is_present(self) -> None:
        core = wiring(SessionStart=[CORE_START])

        self.assertTrue(harness.holds_wiring(json.dumps({"hooks": {"SessionStart": [THEIRS, CORE_START]}}), core))
        self.assertFalse(harness.holds_wiring(json.dumps({"hooks": {"SessionStart": [CORE_PROMPT]}}), core))
        self.assertFalse(harness.holds_wiring("{not json", core))
        self.assertFalse(harness.holds_wiring(None, core))


class AGatesWords(unittest.TestCase):
    def test_are_the_scripts_diagnostics_whole(self) -> None:
        report = json.dumps({"blocks": [], "diagnostics": ["one", "two", "three", "four"]}, indent=2)

        said = harness._diagnostics(subprocess.CompletedProcess([], 1, report, ""))

        self.assertEqual(["one", "two", "three", "four"], said)

    def test_are_a_crashed_scripts_last_lines(self) -> None:
        crashed = "Traceback (most recent call last):\n  File \"x.py\", line 1\nKeyError: 'slug'\n"

        said = harness._diagnostics(subprocess.CompletedProcess([], 1, "", crashed))

        self.assertEqual("KeyError: 'slug'", said[-1])


class TheLinks(unittest.TestCase):
    """The link step against a platform that refuses a symlink, which is refused here by hand so
    the case proves the same thing on a machine that would have made one."""

    def setUp(self) -> None:
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.target = Path(workspace.name).resolve()
        (self.target / harness.SKILLS).mkdir(parents=True)
        self.link = self.target / ".claude/skills"
        self.report = harness.Report(target=".", mode="update", repository="")

        def refuse(*arguments: object, **options: object) -> None:
            raise OSError("a required privilege is not held")

        self.symlink = os.symlink
        os.symlink = refuse
        self.addCleanup(setattr, os, "symlink", self.symlink)

    def test_a_link_the_platform_will_not_replace_is_left_standing(self) -> None:
        # A directory stands in for the link: what is proved is that nothing is removed.
        self.link.mkdir(parents=True)

        harness._make_links(self.target, {".claude/skills": "repoint"}, self.report)

        self.assertTrue(os.path.lexists(self.link))
        self.assertEqual("pending", self.report.links[0]["state"])
        self.assertTrue(self.report.links[0]["stands"])
        self.assertFalse(os.path.lexists(self.link.with_name("skills.gw-new")))

    def test_a_refused_repoint_hands_over_a_command_that_removes_before_it_makes(self) -> None:
        self.link.mkdir(parents=True)

        harness._make_links(self.target, {".claude/skills": "repoint"}, self.report)

        command = self.report.pending[0]
        self.assertLess(command.index("rmdir" if os.name == "nt" else "rm "), command.index("mklink" if os.name == "nt" else "ln -s"))

    def test_a_repointed_link_is_replaced_by_the_one_made_beside_it(self) -> None:
        # Directories stand in for links, so the platform's refusal does not decide the case: the
        # old one is empty, and the one the step makes holds a mark that must end where the link goes.
        def made(_target: str, place: Path, **_: object) -> None:
            Path(place).mkdir()
            (Path(place) / "new").touch()

        os.symlink = made
        self.link.mkdir(parents=True)

        harness._make_links(self.target, {".claude/skills": "repoint"}, self.report)

        self.assertEqual("repointed", self.report.links[0]["state"])
        self.assertTrue((self.link / "new").is_file())
        self.assertFalse(os.path.lexists(self.link.with_name("skills.gw-new")))
        self.assertEqual([], self.report.pending)

    def test_a_link_written_to_the_skills_is_kept_by_a_process_that_cannot_see_through_it(self) -> None:
        os.symlink = self.symlink
        if not platform_makes_symlinks():
            self.skipTest("this platform refuses to create a symlink; a link to keep cannot be made")
        for link in harness.LINKS:
            (self.target / link).parent.mkdir(parents=True, exist_ok=True)
            self.symlink(harness.LINK_TARGET.replace("/", os.sep), self.target / link, target_is_directory=True)
        resolves = harness._resolves_to
        harness._resolves_to = lambda link, skills: False
        self.addCleanup(setattr, harness, "_resolves_to", resolves)

        self.assertEqual({link: "keep" for link in harness.LINKS}, harness._link_plan(self.target))


class TheRepositoryLine(unittest.TestCase):
    """The line naming where core comes from: stamped, and set aside."""

    def test_the_stamp_replaces_the_url_and_keeps_the_lines_ending(self) -> None:
        ref = harness.Ref("goodwolf-harness", "a" * 40, "aaaaaaa", "2026-09-20")
        text = "---\nname: harness\n---\r\n\r\nRepository: https://example.invalid/old.git\r\n\r\nProse.\r\n"

        self.assertEqual(
            "---\nname: harness\n---\r\n\r\nRepository: https://example.invalid/new.git\r\n\r\nProse.\r\n",
            harness.repository_stamped(text, ref, "https://example.invalid/new.git"),
        )

    def test_the_line_leaves_with_its_newline_and_only_from_the_harness_skill(self) -> None:
        text = "A\n\nRepository: https://example.invalid/x.git\n\nB\n"

        self.assertEqual("A\n\n\nB\n", harness.without_repository_line(HARNESS_SKILL, text))
        self.assertEqual(text, harness.without_repository_line(KEEPER, text))

    def test_a_line_with_anything_after_the_url_is_not_the_line(self) -> None:
        self.assertIsNone(harness.REPOSITORY.search("Repository: https://example.invalid/x.git and more\n"))


class TheSource(TwoTrees):
    @proves_a_process
    def test_the_manifest_at_a_ref_is_core_the_two_root_files_the_license_and_the_front_page_and_nothing_else(self) -> None:
        with harness.Source(str(self.source)) as source:
            ref = source.resolve("HEAD")
            manifest = source.files(ref)

        self.assertIn("AGENTS.md", manifest)
        self.assertIn("CLAUDE.md", manifest)
        self.assertIn(KEEPER, manifest)
        self.assertIn(".agents/scripts/gw/test/test_arrival.py", manifest)
        self.assertEqual((self.source / "LICENSE").read_bytes(), manifest[INSTALLED_LICENSE])
        self.assertEqual((self.source / "README.md").read_bytes(), manifest[INSTALLED_FRONT_PAGE])
        self.assertNotIn("LICENSE", manifest)
        self.assertNotIn("README.md", manifest)
        self.assertNotIn("local.rules.md", manifest)
        self.assertNotIn(TICKET, manifest)

        with self.subTest(license="absent at the ref"):
            # Every ref before the license existed lacks it.
            self.remove("LICENSE", "README.md")
            self.commit("no license, no front page")
            with harness.Source(str(self.source)) as source:
                held = source.files(source.resolve("HEAD"))
                self.assertNotIn(INSTALLED_LICENSE, held)
                self.assertNotIn(INSTALLED_FRONT_PAGE, held)

    @proves_a_process
    def test_a_source_that_can_leave_contents_out_sends_only_what_ships_and_in_one_trip(self) -> None:
        self.git("config", "uploadpack.allowFilter", "true")
        self.git("config", "uploadpack.allowAnySHA1InWant", "true")
        whole = str(self.source)
        with harness.Source(whole) as source:
            expected = source.files(source.resolve("HEAD"))
        trace = self.another_repository() / "trace.txt"

        with unittest.mock.patch.dict(os.environ, {"GIT_TRACE": str(trace)}):
            with harness.Source(self.source.as_uri()) as source:
                ref = source.resolve("HEAD")
                manifest = source.files(ref)
                again = source.files(ref)
                walked = source._git("rev-list", "--objects", "--missing=print", f"{ref.commit}^{{tree}}", "--", TICKET)

        self.assertEqual(expected, manifest)
        self.assertEqual(expected, again)
        self.assertIn("?", walked, "a file that does not ship stays at the source")
        self.assertEqual(1, trace.read_text(encoding="utf-8").count("built-in: git fetch "))

    @proves_a_process
    def test_a_ref_that_lacks_the_entry_file_is_refused_by_name(self) -> None:
        self.remove("AGENTS.md")
        self.commit("no entry file")

        with harness.Source(str(self.source)) as source:
            with self.assertRaisesRegex(harness.Refused, "holds no AGENTS.md"):
                source.files(source.resolve("HEAD"))

    @proves_a_process
    def test_a_tagged_commit_is_announced_by_its_tag_and_an_untagged_one_by_its_short_commit(self) -> None:
        with harness.Source(str(self.source)) as source:
            untagged = source.resolve("HEAD")
        self.tag("v1")
        with harness.Source(str(self.source)) as source:
            tagged = source.resolve("HEAD")

        self.assertEqual(self.short_head(), untagged.announced)
        self.assertEqual("v1", tagged.announced)
        self.assertEqual(self.source.name, tagged.repository)
        self.assertEqual("Entry contract: " + self.source.name + "@v1, " + tagged.date + ".", tagged.stamp)

    def test_the_repository_name_is_the_last_segment_without_dot_git(self) -> None:
        self.assertEqual("goodwolf-harness", harness.repository_name("https://github.com/x/goodwolf-harness.git"))
        self.assertEqual("agents", harness.repository_name("D:\\Dev\\AI\\agents\\"))


# --- refusals ------------------------------------------------------------------------------------


class ARefusal(TwoTrees):
    """Each writes nothing, and names its step."""

    def assert_refused(self, operands: tuple[str, ...], *said: str) -> None:
        before = self.target_snapshot()

        status, report = self.run_harness(*operands)

        self.assertEqual(1, status)
        self.assertEqual(1, len(report["refusals"]), report)
        self.last_refusal = report["refusals"][0]
        for word in said:
            self.assertIn(word, self.last_refusal)
        self.assertEqual(before, self.target_snapshot())

    # The two refusals Git decides are asked of the target before anything is read from the
    # source, so a `Source` never entered — never cloned — is all they need of it.

    @proves_a_process
    def test_a_target_that_is_not_a_work_tree_root(self) -> None:
        inside = self.target / "inside"
        inside.mkdir()

        with self.assertRaisesRegex(harness.Refused, f"target:.*top level.*{self.target.name}"):
            harness._work_tree_root(inside, harness.Source(str(self.source)))

    def plain_folder(self, *holding: str) -> Path:
        """A folder inside no repository, holding the named files; the case's own, cleaned up."""
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        folder = Path(workspace.name).resolve()
        for name in holding:
            (folder / name).write_text("theirs\n", encoding="utf-8")
        return folder

    def run_harness_at(self, folder: Path, *operands: str) -> tuple[int, dict]:
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            status = harness.main([str(folder), *operands, "--from", str(self.source)])
        return status, json.loads(said.getvalue())

    @proves_a_process
    def test_a_folder_with_files_of_its_own_that_is_no_repository_is_refused_with_the_step(self) -> None:
        folder = self.plain_folder("notes.txt")

        status, report = self.run_harness_at(folder, "--install")

        self.assertEqual(1, status)
        self.assertEqual(1, len(report["refusals"]), report)
        self.assertIn("not a git repository", report["refusals"][0])
        self.assertIn("git init", report["refusals"][0])
        self.assertEqual(["notes.txt"], [path.name for path in folder.iterdir()])

    @proves_a_process
    def test_an_empty_folder_is_initialised_and_the_install_arrives(self) -> None:
        folder = self.plain_folder()

        status, report = self.run_harness_at(folder, "--install")

        self.assertEqual([], report["refusals"])
        self.assertTrue((folder / ".git").is_dir())
        self.assertTrue(any("git init" in note for note in report["notes"]), report["notes"])
        for name, gate in report["gates"].items():
            self.assertTrue(gate["passed"], (name, gate))
        self.assertTrue(report["arrived"])

    @proves_a_process
    def test_the_link_step_initialises_nothing_in_an_empty_folder(self) -> None:
        folder = self.plain_folder()
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            status = harness.main([str(folder), "--links"])
        report = json.loads(said.getvalue())

        self.assertEqual(1, status)
        self.assertIn("not a git repository", report["refusals"][0])
        self.assertFalse((folder / ".git").exists())

    def test_a_target_git_refuses_for_dubious_ownership_is_refused_with_gits_own_command(self) -> None:
        self._patch(harness, "_git_said", git_refusing_ownership)

        self.assert_refused(("--install",), "target:", "dubious ownership", f"safe.directory {self.target.as_posix()}")
        self.assertNotIn("top level", self.last_refusal)

    @proves_a_process
    def test_gits_own_ownership_check_is_what_the_refusal_reads(self) -> None:
        if not git_checks_ownership():
            self.skipTest("this Git predates the ownership check; the refusal is proved against its message")
        # Set in the process's own environment: a replaced `os.environ` never reaches a child Git
        # started with no `env` of its own. The source is trusted by command-line config, so the
        # knob refuses the target alone.
        knob = unittest.mock.patch.dict(os.environ, {
            "GIT_TEST_ASSUME_DIFFERENT_OWNER": "1",
            "GIT_CONFIG_COUNT": "1",
            "GIT_CONFIG_KEY_0": "safe.directory",
            "GIT_CONFIG_VALUE_0": self.source.resolve().as_posix(),
        })
        knob.start()
        self.addCleanup(knob.stop)

        self.assert_refused(("--install",), "target:", "dubious ownership", "safe.directory")

    def test_a_local_file_with_no_rule_yet_installs_nothing_and_is_left(self) -> None:
        held = "# local\n\nNo rule sections here.\n"
        (self.target / "local.rules.md").write_bytes(held.encode("utf-8"))

        status, report = self.run_harness("--install")

        self.assertEqual([], report["refusals"], report)
        self.assertEqual(held.encode("utf-8"), (self.target / "local.rules.md").read_bytes())
        self.assertNotIn("local", [source["slug"] for source in report["injected"]])

    def test_an_install_seeds_the_empty_local_file(self) -> None:
        status, report = self.run_harness("--install")

        self.assertEqual([], report["refusals"], report)
        self.assertIn("local.rules.md", report["written"])
        self.assertEqual(inject_rules.LOCAL_SEED, self.target_text("local.rules.md"))

    def test_an_override_naming_no_rule_is_refused_before_the_copy(self) -> None:
        (self.target / "local.rules.md").write_text(LOCAL_OVERRIDING_NO_RULE, encoding="utf-8")

        self.assert_refused(("--install",), "inject: local:", "L1 overrides sample/P9", "nothing was written")

    def test_a_second_install_over_core_names_the_update_that_completes_it(self) -> None:
        self.run_harness("--install")
        (self.target / KEEPER).unlink()  # as a run stopped partway would leave it

        self.assert_refused(("--install",), "install:", "--update --overwrite")
        status, report = self.run_harness("--update", "--overwrite")

        self.assertEqual([], report["refusals"])
        self.assertTrue(report["arrived"], report["gates"])
        self.assertIn("Keep things.", self.target_text(KEEPER))

    @proves_a_process
    def test_the_source_itself_by_its_remote(self) -> None:
        subprocess.run(["git", "remote", "add", "origin", str(self.source)], cwd=self.target, check=True)

        with self.assertRaisesRegex(harness.Refused, "target:.*the source itself.*--replace-clone"):
            harness._work_tree_root(self.target, harness.Source(str(self.source)))

    def clone_of_the_source(self) -> Path:
        """What a host makes of *install <url> here* in an empty folder: the origin, cloned into it."""
        folder = self.plain_folder()
        subprocess.run(["git", "clone", "--quiet", str(self.source), str(folder)], check=True, capture_output=True)
        return folder

    @proves_a_process
    def test_a_clean_clone_of_the_origin_where_the_project_was_meant_is_replaced_by_an_install(self) -> None:
        folder = self.clone_of_the_source()
        self.assertTrue((folder / TICKET).is_file(), "the clone holds the origin's own records")

        status, report = self.run_harness_at(folder, "--install", "--replace-clone")

        self.assertEqual([], report["refusals"])
        self.assertTrue(report["arrived"], report["gates"])
        self.assertTrue(any("replace-clone" in note for note in report["notes"]), report["notes"])
        for origins_own in (TICKET, "README.md"):
            self.assertFalse((folder / origins_own).exists(), origins_own)
        # The origin's own local file left with the clone; the one standing is the install's seed.
        self.assertEqual(inject_rules.LOCAL_SEED, (folder / "local.rules.md").read_text(encoding="utf-8"))
        self.assertTrue((folder / KEEPER).is_file())
        self.assertIn(f"Entry contract: {self.source.name}@{self.short_head()}, ", (folder / "AGENTS.md").read_text(encoding="utf-8"))
        log = subprocess.run(["git", "-C", str(folder), "rev-list", "--count", "--all"], capture_output=True, text=True)
        self.assertEqual("0", log.stdout.strip(), "a fresh repository, none of the origin's history")

    @proves_a_process
    def test_a_clone_with_changes_of_its_own_is_not_replaced(self) -> None:
        folder = self.clone_of_the_source()
        (folder / "notes.txt").write_text("theirs\n", encoding="utf-8")

        status, report = self.run_harness_at(folder, "--install", "--replace-clone")

        self.assertEqual(1, len(report["refusals"]), report["refusals"])
        self.assertIn("replace-clone:", report["refusals"][0])
        self.assertTrue((folder / "notes.txt").is_file())
        self.assertTrue((folder / TICKET).is_file(), "nothing written, nothing removed")

    @proves_a_process
    def test_a_clone_holding_commits_its_origin_lacks_is_not_replaced(self) -> None:
        for where in ("HEAD", "a branch beside it"):
            with self.subTest(where=where):
                folder = self.clone_of_the_source()
                git = lambda *words: subprocess.run(["git", "-C", str(folder), *words], check=True, capture_output=True)
                if where != "HEAD":
                    git("switch", "--quiet", "-c", "side")
                (folder / "notes.txt").write_text("theirs\n", encoding="utf-8")
                git("add", "notes.txt")
                git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "--quiet", "-m", "theirs")
                if where != "HEAD":
                    git("switch", "--quiet", "-")

                status, report = self.run_harness_at(folder, "--install", "--replace-clone")

                self.assertEqual(1, len(report["refusals"]), report["refusals"])
                self.assertIn("replace-clone:", report["refusals"][0])
                self.assertIn("push", report["refusals"][0])
                self.assertTrue((folder / TICKET).is_file(), "nothing written, nothing removed")
                git("cat-file", "-e", "side" if where != "HEAD" else "HEAD")

    @proves_a_process
    def test_a_clone_holding_ignored_files_of_its_own_is_not_replaced(self) -> None:
        folder = self.clone_of_the_source()
        (folder / ".git/info/exclude").write_text("secrets.env\n", encoding="utf-8")
        (folder / "secrets.env").write_text("theirs\n", encoding="utf-8")

        status, report = self.run_harness_at(folder, "--install", "--replace-clone")

        self.assertEqual(1, len(report["refusals"]), report["refusals"])
        self.assertIn("replace-clone:", report["refusals"][0])
        self.assertIn("secrets.env", report["refusals"][0])
        self.assertTrue((folder / "secrets.env").is_file())
        self.assertTrue((folder / TICKET).is_file(), "nothing written, nothing removed")

        status, report = self.run_harness_at(folder, "--install", "--replace-clone", "--at", "HEAD")

        self.assertIn("secrets.env", report["refusals"][0], "a ref named does not skip the guard")
        self.assertTrue((folder / "secrets.env").is_file())

    @proves_a_process
    def test_what_running_the_script_leaves_in_a_clone_does_not_stop_its_replacement(self) -> None:
        folder = self.clone_of_the_source()
        (folder / ".git/info/exclude").write_text("__pycache__/\n.claude/skills\n", encoding="utf-8")
        (folder / ".agents/scripts/gw/__pycache__").mkdir()
        (folder / ".agents/scripts/gw/__pycache__/harness.cpython-312.pyc").write_bytes(b"\0")
        (folder / ".claude").mkdir()
        (folder / ".claude/skills").write_text("a link the platform would not make\n", encoding="utf-8")

        status, report = self.run_harness_at(folder, "--install", "--replace-clone")

        self.assertEqual([], report["refusals"])
        self.assertTrue(report["arrived"], report["gates"])

    @proves_a_process
    def test_a_folder_that_is_no_clone_of_the_origin_is_not_replaced(self) -> None:
        folder = self.plain_folder()
        subprocess.run(["git", "init", "--quiet"], cwd=folder, check=True)
        (folder / "notes.txt").write_text("theirs\n", encoding="utf-8")

        status, report = self.run_harness_at(folder, "--install", "--replace-clone")

        self.assertEqual(1, len(report["refusals"]), report["refusals"])
        self.assertIn("replace-clone:", report["refusals"][0])
        self.assertTrue((folder / "notes.txt").is_file())

    def test_install_over_a_present_manifest_path(self) -> None:
        for present in (KEEPER, INSTALLED_LICENSE):
            with self.subTest(present=present):
                shutil.rmtree(self.target / ".agents", ignore_errors=True)
                (self.target / present).parent.mkdir(parents=True, exist_ok=True)
                (self.target / present).write_text("theirs\n", encoding="utf-8")

                self.assert_refused(("--install",), "install:", present, "--update")

    def test_a_tree_with_its_own_entry_file_or_stub_is_met_not_installed_into(self) -> None:
        for present in ("AGENTS.md", "CLAUDE.md"):
            with self.subTest(present=present):
                for stale in ("AGENTS.md", "CLAUDE.md"):
                    (self.target / stale).unlink(missing_ok=True)
                (self.target / present).write_text("# Our rules\n\nNever merge red.\n", encoding="utf-8")

                self.assert_refused(
                    ("--install",), "install:", "already has a method", present, "A tree that already has a method"
                )
                self.assertNotIn("--update", self.last_refusal)

    def test_a_trees_own_skills_where_a_link_goes_are_a_method_named_by_skill(self) -> None:
        (self.target / ".claude" / "skills" / "collaborate").mkdir(parents=True)
        (self.target / ".claude" / "skills" / "collaborate" / "SKILL.md").write_text("---\nname: collaborate\n---\n", encoding="utf-8")

        self.assert_refused(("--install",), "already has a method", ".claude/skills/ (collaborate)", "A tree that already has a method")

    def test_update_without_core(self) -> None:
        self.assert_refused(("--update",), "update:", "--install")

    def test_update_over_an_entry_file_holding_a_retired_tag(self) -> None:
        self.run_harness("--install")
        entry = self.target / "AGENTS.md"
        entry.write_text(entry.read_text(encoding="utf-8") + "\n<project-local>\ntheirs\n</project-local>\n", encoding="utf-8")

        self.assert_refused(("--update",), "update:", "<project-local>", "local.rules.md")

    def test_update_over_an_edited_core_file_without_overwrite(self) -> None:
        self.run_harness("--install")
        (self.target / KEEPER).write_text("# Keeper, edited by hand\n", encoding="utf-8")

        self.assert_refused(("--update",), "update:", KEEPER, "--overwrite")

    def test_update_when_the_tree_announces_no_ref_without_overwrite(self) -> None:
        self.run_harness("--install")
        entry = self.target / "AGENTS.md"
        entry.write_text(entry.read_text(encoding="utf-8").replace(f"{self.source.name}@", "v"), encoding="utf-8")

        self.assert_refused(("--update",), "update:", "no ref", "--overwrite")

    def test_a_tree_announcing_another_repository(self) -> None:
        self.run_harness("--install")
        entry = self.target / "AGENTS.md"
        entry.write_text(entry.read_text(encoding="utf-8").replace(f"{self.source.name}@", "other@"), encoding="utf-8")

        self.assert_refused(("--check",), "announces other", self.source.name)

    def test_a_ref_that_does_not_resolve(self) -> None:
        self.assert_refused(("--install", "--at", "nowhere"), "ref:", "nowhere", str(self.source))

    def test_a_docs_link_inside_a_straw_dog_at_the_ref_cannot_ship(self) -> None:
        self.write(
            KEEPER,
            f"{KEEPER_NAMES}# Keeper\n\n"
            f'<straw-dog question="q-0002">\nSee [the sweep](../../../{TICKET}).\n</straw-dog>\n',
        )
        self.commit("a leak")

        self.assert_refused(("--install",), "ship:", KEEPER, TICKET)

    def test_a_check_of_a_tree_that_is_not_a_recipient(self) -> None:
        self.assert_refused(("--check",), "check:", "not a recipient")

    @unittest.skipUnless(os.name == "nt", "a junction is a Windows object")
    def test_a_junction_where_a_link_goes(self) -> None:
        (self.target / ".agents" / "skills").mkdir(parents=True)
        (self.target / ".claude").mkdir()
        import _winapi  # a junction without a process, as CPython's own tests make one

        _winapi.CreateJunction(str(self.target / ".agents" / "skills"), str(self.target / ".claude" / "skills"))
        shutil.rmtree(self.target / ".agents")

        self.assert_refused(("--install",), "link:", ".claude/skills", "junction")

    def test_a_directory_of_the_recipients_own_where_a_link_goes(self) -> None:
        (self.target / ".cursor" / "skills").mkdir(parents=True)

        self.assert_refused(("--install",), "already has a method", ".cursor/skills/")


# --- install -------------------------------------------------------------------------------------


class AnInstall(TwoTrees):
    @proves_a_process
    def test_the_clone_s_installer_hands_the_install_to_the_incoming_ref_s(self) -> None:
        # A clone left lying beside a project is older than the ref it ships, and would refuse the
        # ref by its own time's rules; the incoming ref's own installer runs the install, from the
        # clone it is lent.
        trace = self.another_repository() / "trace.txt"
        with unittest.mock.patch.dict(os.environ, {"GIT_TRACE": str(trace)}):
            status, report = self.run_harness("--install")

        self.assertEqual(1, trace.read_text(encoding="utf-8").count("built-in: git clone "))
        self.assertEqual(str(self.source), report["repository"])

        self.assertEqual([], report["refusals"])
        self.assertEqual(0, status, report["gates"])
        self.assertTrue(any(self.short_head() in note and "own installer" in note for note in report["notes"]), report["notes"])

    def test_a_core_file_committed_with_carriage_returns_ships_lf(self) -> None:
        held = self.read(KEEPER).replace(chr(10), chr(13) + chr(10))
        (self.source / KEEPER).write_bytes(held.encode("utf-8"))
        self.commit("a Windows tool's line endings")

        status, report = self.run_harness("--install")

        self.assertEqual([], report["refusals"], report)
        self.assertNotIn(chr(13).encode(), (self.target / KEEPER).read_bytes())

    def seed_the_origins_local_mechanism(self) -> None:
        for name, text in tuning_mechanism().items():
            self.write(name, text)
        inject_rules.install(self.source, inject_rules.read_rules_file(self.source, "tuning"), overwrite=False)
        self.assertIn(TUNING_BLOCK, self.read(KEEPER))

    def test_the_origin_s_local_mechanism_stays_with_every_file_of_it_and_its_block(self) -> None:
        shipped_keeper = self.read(KEEPER)
        self.seed_the_origins_local_mechanism()
        chart = ".agents/skills/tuning/chart.png"
        (self.source / chart).write_bytes(b"\x89PNG\r\n\x1a\n\xff\x00")
        self.commit("the origin's own mechanism, a file of it no text")

        status, report = self.run_harness("--install")

        self.assertEqual([], report["refusals"], report)
        for stays in (*TUNING_UNDER_CORE, chart, TUNING_CHECK, TUNING_RECORD):
            self.assertFalse((self.target / stays).exists(), stays)
            self.assertNotIn(stays, report["written"])
        self.assertEqual(shipped_keeper, self.target_text(KEEPER), "the block leaves and nothing else of the skill moves")
        self.assertTrue(report["arrived"], report["gates"])

    def test_a_shipped_declaration_naming_a_file_that_stays_refuses_and_writes_nothing(self) -> None:
        self.seed_the_origins_local_mechanism()
        self.write(
            DOC,
            SAMPLE_DOC.replace(
                "| corpus reader |", f"| the tuner | `{TUNING_SCRIPT}` | tuning |\n| corpus reader |"
            ),
        )
        self.commit("core leans on the origin's own mechanism")

        status, report = self.run_harness("--install")

        self.assertNotEqual(0, status)
        self.assertIn(f"ship: {DOC} names {TUNING_SCRIPT}, a file of tuning, a local mechanism", report["refusals"][0])
        self.assertFalse((self.target / KEEPER).exists(), "a refusal writes nothing")

    def test_a_core_file_that_is_not_text_refuses_and_writes_nothing(self) -> None:
        (self.source / ".agents/skills/keeper/chart.png").write_bytes(b"\x89PNG\r\n\x1a\n\xff\x00")
        self.commit("core holds a file that is no text")

        status, report = self.run_harness("--install")

        self.assertNotEqual(0, status)
        self.assertIn("ship: .agents/skills/keeper/chart.png", report["refusals"][0])
        self.assertIn("is not UTF-8", report["refusals"][0])
        self.assertFalse((self.target / KEEPER).exists(), "a refusal writes nothing")

    def test_a_write_that_fails_partway_names_the_path_and_the_resume_and_rolls_nothing_back(self) -> None:
        write = harness._write_text

        def failing(path: Path, text: str) -> None:
            if path == self.target / KEEPER:
                raise OSError("the disk is full")
            write(path, text)

        self._patch(harness, "_write_text", failing)

        status, report = self.run_harness("--install")

        self.assertEqual(1, status)
        self.assertRegex(report["refusals"][0], rf"copy: {re.escape(KEEPER)} could not be written — the disk is full; done [1-9]")
        self.assertIn("run --update --overwrite", report["refusals"][0])
        self.assertTrue((self.target / ".agents/README.md").is_file(), "what was written before stays")
        self.assertFalse((self.target / "AGENTS.md").exists(), "what was pending is not written")

    def test_a_shipped_rule_installed_into_a_file_that_stays_refuses_and_writes_nothing(self) -> None:
        self.seed_the_origins_local_mechanism()
        self.write(
            ".agents/mechanisms/sample/sample.rules.md",
            f"# sample — rules\n\n| target | anchor |\n|---|---|\n| `{TUNING_SKILL}` | `# Tuning` |\n\n"
            f"## S1 — a rule\n\n- **target** `{TUNING_SKILL}`\n- **authority** the user, 2026-11-16\n\n<rule>\nKeep first.\n</rule>\n",
        )
        self.commit("a core rule installs into the origin's own skill")

        status, report = self.run_harness("--install")

        self.assertNotEqual(0, status)
        self.assertIn(f"names {TUNING_SKILL}, a file of tuning, a local mechanism", report["refusals"][0])
        self.assertFalse((self.target / KEEPER).exists(), "a refusal writes nothing")

    def test_lands_the_manifest_transformed_and_nothing_outside_it(self) -> None:
        status, report = self.run_harness("--install")

        self.assertTrue((self.target / KEEPER).is_file())
        self.assertTrue((self.target / ".agents/scripts/gw/harness.py").is_file())
        self.assertFalse((self.target / "README.md").exists())
        self.assertEqual(FRONT_PAGE, self.target_text(INSTALLED_FRONT_PAGE))
        self.assertEqual(inject_rules.LOCAL_SEED, self.target_text("local.rules.md"))
        self.assertFalse((self.target / TICKET).exists())
        entry = self.target_text("AGENTS.md")
        self.assertIn(f"Entry contract: {self.source.name}@{self.short_head()}, ", entry)
        self.assertIn(WRAPPED_RULE, entry)
        self.assertNotIn("<straw-dog", entry)
        self.assertNotIn('<installed by="local">', entry)
        self.assertEqual("| sweeping | — | not yet |", next(
            line for line in self.target_text(DOC).splitlines() if line.startswith("| sweeping")
        ))
        for name in report["written"]:
            if name.endswith(".md"):
                self.assertNotIn("<straw-dog", self.target_text(name), name)
        self.assertEqual("@AGENTS.md\n", self.target_text("CLAUDE.md"))

    def test_arrives_on_three_gates_and_reports_the_links_made_or_pending_with_the_command(self) -> None:
        status, report = self.run_harness("--install")

        self.assertEqual(["ref", "injector", "shape"], list(report["gates"]))
        for name, gate in report["gates"].items():
            self.assertTrue(gate["passed"], (name, gate))
        self.assertTrue(report["arrived"])
        self.assertEqual(0, status)
        if platform_makes_symlinks():
            self.assertEqual(["made", "made"], [link["state"] for link in report["links"]])
            self.assertEqual({".claude/skills": True, ".cursor/skills": True}, report["links_resolve"])
        else:
            self.assertEqual(["pending", "pending"], [link["state"] for link in report["links"]])
            self.assertEqual(2, len(report["pending"]))
            self.assertIn(str(self.target / ".claude" / "skills"), report["pending"][0])
            self.assertIn("mklink /D" if os.name == "nt" else "ln -s", report["pending"][0])
            self.assertEqual({".claude/skills": False, ".cursor/skills": False}, report["links_resolve"])

    def test_a_shape_diagnostic_in_the_recipient_leaves_arrival_false_naming_the_gate(self) -> None:
        self.write(".agents/skills/silent/SKILL.md", "# Silent\n\nNamed by nothing, claiming nothing.\n")
        self.commit("a silent skill")

        status, report = self.run_harness("--install")

        self.assertFalse(report["gates"]["shape"]["passed"])
        self.assertFalse(report["arrived"])
        self.assertEqual(1, status)

    def test_a_failed_shape_gate_carries_each_of_its_diagnostics(self) -> None:
        self.write(".agents/skills/silent/SKILL.md", "# Silent\n\nNamed by nothing, claiming nothing.\n")
        self.commit("a silent skill")

        _, report = self.run_harness("--install")

        said = report["gates"]["shape"]["said"]
        self.assertTrue(said, report["gates"]["shape"])
        self.assertTrue(any("silent" in json.dumps(note) for note in said), said)

    def test_a_failed_injector_gate_carries_each_of_its_diagnostics(self) -> None:
        self.run_harness("--install")
        held = self.target_text(KEEPER)
        (self.target / KEEPER).write_text(held + '\n<installed by="ghost">\n**G1** Nobody owns this.\n</installed>\n', encoding="utf-8")

        _, report = self.run_harness("--check")

        injector = report["gates"]["injector"]
        self.assertFalse(injector["passed"])
        self.assertIn(f"orphan block of ghost in {KEEPER}", injector["said"])

    def test_a_passing_gate_says_nothing(self) -> None:
        _, report = self.run_harness("--install")

        self.assertEqual([], report["gates"]["shape"]["said"])
        self.assertEqual([], report["gates"]["injector"]["said"])

    def test_a_file_edited_after_install_is_named_by_the_check(self) -> None:
        self.run_harness("--install")
        (self.target / KEEPER).write_text("# Keeper, edited\n", encoding="utf-8")

        status, report = self.run_harness("--check")

        self.assertEqual([KEEPER], report["gates"]["ref"]["differs"])
        self.assertFalse(report["arrived"])

    def test_a_todo_s_question_id_an_older_installer_left_in_code_is_not_an_edit(self) -> None:
        noted = ".agents/scripts/gw/noted.py"
        self.write(noted, "x = 1\n# TODO q-ab2cde: the note stays, its id goes.\n")
        self.commit("a note bound to a question")
        self.run_harness("--install")
        held = self.target / noted
        self.assertNotIn("q-ab2cde", held.read_text(encoding="utf-8"))
        # What an installer from before the id's form was known wrote: the line as the origin has it.
        held.write_bytes((self.source / noted).read_bytes())

        status, report = self.run_harness("--check")

        self.assertEqual([], report["gates"]["ref"]["differs"])

        held.write_bytes((self.source / noted).read_bytes() + b"y = 2\n")

        status, report = self.run_harness("--check")

        self.assertEqual([noted], report["gates"]["ref"]["differs"])

    def test_an_update_takes_such_a_tree_without_overwrite_and_shears_the_id(self) -> None:
        noted = ".agents/scripts/gw/noted.py"
        self.write(noted, "x = 1\n# TODO q-ab2cde: the note stays, its id goes.\n")
        self.commit("a note bound to a question")
        self.run_harness("--install")
        held = self.target / noted
        held.write_bytes((self.source / noted).read_bytes())
        self.write(KEEPER, f"{KEEPER_NAMES}# Keeper\n\nKeep more things.\n")
        self.commit("core moved")

        status, report = self.run_harness("--update")

        self.assertEqual([], report["refusals"])
        self.assertEqual([], report["replaced"])
        self.assertNotIn("q-ab2cde", held.read_text(encoding="utf-8"))

    def test_a_line_bound_to_two_questions_is_not_an_edit_on_an_untouched_install(self) -> None:
        # One pass of the shear takes the first id and leaves the second: the shipped file is
        # no fixed point of it, and the comparison shears both sides alike.
        noted = ".agents/scripts/gw/noted.py"
        self.write(noted, "x = 1\n# TODO q-ab2cde q-cd3efg: bound to two questions.\n")
        self.commit("a note bound to two questions")
        self.run_harness("--install")

        status, report = self.run_harness("--check")

        self.assertEqual([], report["gates"]["ref"]["differs"])

    def test_a_crlf_copy_of_a_shipped_file_is_not_an_edit(self) -> None:
        self.run_harness("--install")
        copy = self.target / KEEPER
        copy.write_bytes(copy.read_bytes().replace(b"\n", b"\r\n"))

        status, report = self.run_harness("--check")

        self.assertEqual([], report["gates"]["ref"]["differs"])

    def test_a_crlf_entry_file_holding_the_installers_lf_block_is_not_an_edit(self) -> None:
        (self.target / "local.rules.md").write_text(
            "# local\n\n| target | anchor |\n|---|---|\n| `AGENTS.md` | `## Project-local` |\n\n"
            "## L1 — ours\n\n- **target** `AGENTS.md`\n- **authority** the user, 2026-09-21\n\n"
            "<rule>\nOur answer.\n</rule>\n",
            encoding="utf-8",
        )
        self.run_harness("--install")
        entry = self.target / "AGENTS.md"
        text = entry.read_bytes().decode("utf-8")
        start = text.index('<installed by="local">')
        end = text.index("</installed>", start) + len("</installed>\n")
        crlf = text.replace("\n", "\r\n")
        # What core.autocrlf=true leaves: the checkout's lines CRLF, the injector's block LF.
        mixed = text[:start].replace("\n", "\r\n") + text[start:end] + text[end:].replace("\n", "\r\n")
        for name, copy in (("crlf", crlf), ("mixed", mixed)):
            with self.subTest(name):
                entry.write_bytes(copy.encode("utf-8"))

                status, report = self.run_harness("--check")

                self.assertEqual([], report["gates"]["ref"]["differs"])

TONED_RULES = (
    "# sample — rules installed into the entry file and the keeper\n\n| target | anchor |\n|---|---|\n"
    "| `AGENTS.md` | `## General rules` |\n"
    f"| `{KEEPER}` | `# Keeper` |\n\n"
    "| setting | values | default | set by |\n|---|---|---|---|\n| `tone` | `on` · `off` | `off` | a wording |\n\n"
    "## T1 — loud\n\n- **target** `AGENTS.md`\n- **when** tone=on\n- **authority** the user, 2026-11-15\n\n"
    "<rule>\nSpeak up.\n</rule>\n\n"
    "## T2 — quiet\n\n- **target** `AGENTS.md`\n- **when** tone=off\n- **authority** the user, 2026-11-15\n\n"
    "<rule>\nSpeak low.\n</rule>\n\n"
    "## T3 — plain\n\n- **target** `AGENTS.md`\n- **authority** the user, 2026-11-15\n\n"
    "<rule>\nSpeak plainly.\n</rule>\n\n"
    f"## T4 — kept\n\n- **target** `{KEEPER}`\n- **authority** the user, 2026-11-15\n\n"
    "<rule>\nKeep the tone.\n</rule>\n"
)
LOUD_ONLY_RULES = TONED_RULES.replace(
    "## T2 — quiet\n\n- **target** `AGENTS.md`\n- **when** tone=off\n- **authority** the user, 2026-11-15\n\n"
    "<rule>\nSpeak low.\n</rule>\n\n"
    "## T3 — plain\n\n- **target** `AGENTS.md`\n- **authority** the user, 2026-11-15\n\n"
    "<rule>\nSpeak plainly.\n</rule>\n\n",
    "",
)


class ATreeUnderItsOwnSetting(TwoTrees):
    """The origin's entry file ships holding its mechanisms' blocks as the origin's settings
    rendered them, and a recipient's installer renders the same rules under the recipient's own.
    Which of a mechanism's rules a block holds is the settings' doing and the injector's gate to
    judge: the comparison with the ref reads no edit in it, and reads every other change as one."""

    RULES_FILE = ".agents/mechanisms/sample/sample.rules.md"

    def setUp(self) -> None:
        super().setUp()
        self.write(self.RULES_FILE, TONED_RULES)
        self.write("AGENTS.md", ENTRY.replace("## Project-local", "## General rules\n\nThe rules.\n\n## Project-local"))
        self.write(
            "local.rules.md",
            "# local\n\n| target | anchor |\n|---|---|\n| `AGENTS.md` | `## Project-local` |\n\n"
            "| setting | value |\n|---|---|\n| `tone` | `on` |\n\n"
            "## L1 — the origin's\n\n- **target** `AGENTS.md`\n- **authority** the user, 2026-09-21\n\n"
            "<rule>\nThe origin's own answer, which must not travel.\n</rule>\n",
        )
        self.commit_as_the_origin_s_installer_leaves_it("core under the origin's setting")
        self.assertIn("**T1** Speak up.", self.read("AGENTS.md"), "the origin holds its own setting's rule")
        self.run_harness("--install")

    def commit_as_the_origin_s_installer_leaves_it(self, message: str, amended: bool = False) -> None:
        installed = inject_rules.install_every(self.source, overwrite=amended)
        self.assertEqual([], installed["refusals"])
        self.commit(message)

    def rewrite(self, name: str, change) -> None:
        """One of the target's files changed byte for byte, no line ending translated."""
        (self.target / name).write_bytes(change(self.target_text(name)).encode("utf-8"))

    def differing(self) -> list[str]:
        _, report = self.run_harness("--check")
        return report["gates"]["ref"]["differs"]

    def test_the_recipient_holds_the_rule_its_own_setting_calls_for(self) -> None:
        entry = self.target_text("AGENTS.md")

        self.assertIn("**T2** Speak low.", entry)
        self.assertNotIn("**T1**", entry)

    def test_a_check_reads_no_edit_in_a_block_rendered_under_another_setting(self) -> None:
        status, report = self.run_harness("--check")

        self.assertEqual([], report["gates"]["ref"]["differs"])
        self.assertTrue(report["gates"]["injector"]["passed"], report["gates"]["injector"])

    def test_an_update_needs_no_overwrite_and_reads_nothing_replaced(self) -> None:
        self.write(KEEPER, self.read(KEEPER).replace("Keep things.", "Keep more things."))
        self.commit_as_the_origin_s_installer_leaves_it("core moved")

        status, report = self.run_harness("--update")

        self.assertEqual([], report["refusals"])
        self.assertEqual([], report["replaced"])
        self.assertIn("**T2** Speak low.", self.target_text("AGENTS.md"))
        self.assertIn("Keep more things.", self.target_text(KEEPER))
        self.assertTrue(report["gates"]["ref"]["passed"], report["gates"]["ref"])

    def test_a_setting_that_calls_for_no_rule_leaves_no_block_and_no_edit(self) -> None:
        self.write(self.RULES_FILE, LOUD_ONLY_RULES)
        self.commit_as_the_origin_s_installer_leaves_it("the quiet rule and the plain one retired", amended=True)
        self.assertIn('<installed by="sample">', self.read("AGENTS.md"), "the origin's setting still calls for one")

        status, report = self.run_harness("--update")

        self.assertEqual([], report["refusals"])
        self.assertNotIn('<installed by="sample">', self.target_text("AGENTS.md"))
        self.assertEqual([], self.differing())

    def test_a_rule_edited_in_the_block_is_still_an_edit(self) -> None:
        self.rewrite("AGENTS.md", lambda text: text.replace("Speak low.", "Speak as you like."))

        self.assertEqual(["AGENTS.md"], self.differing())

    def test_a_block_holding_a_rule_of_no_shipped_file_is_still_an_edit(self) -> None:
        self.rewrite("AGENTS.md", lambda text: text.replace("**T2** Speak low.", "**T2** Speak low.\n\n**X1** Somebody's own."))

        self.assertEqual(["AGENTS.md"], self.differing())

    def test_a_block_not_spaced_as_the_installer_writes_it_is_an_edit_and_never_a_crash(self) -> None:
        written = self.target_text("AGENTS.md")
        opening = '<installed by="sample">'
        whole = f"{opening}\n**T2** Speak low.\n\n**T3** Speak plainly.\n</installed>"
        self.assertIn(whole, written)
        changes = {
            "the opening tag indented": written.replace(opening, " " + opening),
            "words after the closing tag": written.replace(whole, whole + " and more"),
            "the block on one line": written.replace(whole, f"{opening}**T2** Speak low.</installed>"),
            "words on the opening tag's line": written.replace(opening, opening + " a note of their own"),
            "words on the closing tag's line": written.replace(
                "**T3** Speak plainly.\n</installed>", "**T3** Speak plainly.\na note of their own </installed>"
            ),
        }
        for name, changed in changes.items():
            with self.subTest(name):
                (self.target / "AGENTS.md").write_bytes(changed.encode("utf-8"))

                self.assertEqual(["AGENTS.md"], self.differing())

    def test_a_rule_taken_out_of_the_block_is_the_injector_s_to_refuse(self) -> None:
        self.rewrite("AGENTS.md", lambda text: text.replace("**T2** Speak low.\n\n**T3** Speak plainly.", "**T2** Speak low."))

        status, report = self.run_harness("--check")

        self.assertEqual([], report["gates"]["ref"]["differs"], "which rules a block holds is not the ref's to judge")
        self.assertFalse(report["gates"]["injector"]["passed"], report["gates"]["injector"])
        self.assertFalse(report["arrived"])

    def test_a_block_no_setting_can_change_is_compared_as_it_stands(self) -> None:
        kept = '\n<installed by="sample">\n**T4** Keep the tone.\n</installed>\n'
        self.assertIn(kept, self.target_text(KEEPER))
        self.rewrite(KEEPER, lambda text: text.replace(kept, ""))

        self.assertEqual([KEEPER], self.differing())


GROUP_RULES_UNDER_A_SETTING = (
    "# sample — rules installed into every skill that speaks\n\n| target | anchor |\n|---|---|\n"
    "| `.agents/skills/*/SKILL.md` | `## What the person hears` |\n\n"
    "| setting | values | default | set by |\n|---|---|---|---|\n| `tone` | `on` · `off` | `off` | a wording |\n\n"
    "## V1 — the voice\n\n- **target** `.agents/skills/*/SKILL.md`\n- **when** tone=on\n- **authority** the user, 2026-11-15\n\n"
    "<rule>\nSpeak up.\n</rule>\n"
)


class TheSettingsBlocks(unittest.TestCase):
    """A group's row reaches a file only where the file holds the row's anchor line, as the
    installer reads it: a block standing in a file the group does not reach is nobody's to set aside."""

    SHIPPED = {".agents/mechanisms/sample/sample.rules.md": GROUP_RULES_UNDER_A_SETTING}
    BLOCK = '\n<installed by="sample">\n**V1** Speak up.\n</installed>\n'

    def test_a_member_s_block_leaves_and_a_block_in_a_file_the_group_does_not_reach_stays(self) -> None:
        member = f"# A skill\n\n## What the person hears\n\nWhat was done.\n{self.BLOCK}"
        stranger = f"# A skill\n\n## What it does\n\nThings.\n{self.BLOCK}"

        self.assertEqual(
            "# A skill\n\n## What the person hears\n\nWhat was done.\n",
            harness.without_settings_blocks(".agents/skills/theirs/SKILL.md", member, self.SHIPPED),
        )
        self.assertEqual(stranger, harness.without_settings_blocks(".agents/skills/theirs/SKILL.md", stranger, self.SHIPPED))


# --- update --------------------------------------------------------------------------------------


class TheRealPath(TwoTrees):
    """What every other case here holds in memory, done once for real: the source cloned, and the
    gate's checks run as the recipient's own scripts, each in a child of its own."""

    proves_a_process = True

    def test_an_install_arrives_a_check_names_an_edit_and_an_update_replaces_it(self) -> None:
        status, report = self.run_harness("--install")

        self.assertEqual(0, status, report["gates"])
        self.assertFalse(any("__pycache__" in path.parts for path in self.target.rglob("*")))

        (self.target / KEEPER).write_text("# Keeper, edited\n", encoding="utf-8")
        status, report = self.run_harness("--check")

        self.assertEqual(1, status)
        self.assertEqual([KEEPER], report["gates"]["ref"]["differs"])

        self.write(KEEPER, f"{KEEPER_NAMES}# Keeper\n\nKeep more things.\n")
        self.commit("core moved")
        status, report = self.run_harness("--update", "--overwrite")

        self.assertEqual(0, status, report["gates"])
        self.assertEqual([KEEPER], report["replaced"])
        self.assertIn("Keep more things.", self.target_text(KEEPER))


class AnUpdate(TwoTrees):
    def setUp(self) -> None:
        super().setUp()
        self.run_harness("--install")
        self.write_target(
            "local.rules.md",
            "# local — this project's rules\n\n| target | anchor |\n|---|---|\n| `AGENTS.md` | `## Project-local` |\n\n"
            "## L1 — ours\n\n- **target** `AGENTS.md`\n- **authority** the user, 2026-09-21\n\n<rule>\nOur answer.\n</rule>\n",
        )
        self.local_before = (self.target / "local.rules.md").read_bytes()

    def write_target(self, name: str, text: str) -> None:
        path = self.target / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8", newline="") as handle:
            handle.write(text)

    def test_a_file_that_cannot_be_written_stops_the_copy_before_any_file_is_written(self) -> None:
        self.write(KEEPER, f"{KEEPER_NAMES}# Keeper\n\nKeep more things.\n")
        self.commit("core moved")
        before = self.target_snapshot()
        opened = Path.open

        def locked(path: Path, mode: str = "r", *args, **kwargs):
            # The keeper's file is held, as a lock or a scanner holds it; a read-only mark does
            # not stop root.
            if mode == "r+b" and path.as_posix().endswith(KEEPER):
                raise PermissionError(errno.EACCES, "Permission denied", str(path))
            return opened(path, mode, *args, **kwargs)

        with mock.patch.object(Path, "open", locked):
            status, report = self.run_harness("--update")

        self.assertEqual(1, status)
        self.assertIn("cannot be written, so none was", report["refusals"][0])
        self.assertIn(KEEPER, report["refusals"][0])
        self.assertEqual(before, self.target_snapshot())

    def test_leaves_the_local_file_byte_identical_and_restores_its_block_last(self) -> None:
        self.write(KEEPER, f"{KEEPER_NAMES}# Keeper\n\nKeep more things.\n")
        self.commit("core moved")

        status, report = self.run_harness("--update")

        self.assertEqual(self.local_before, (self.target / "local.rules.md").read_bytes())
        self.assertIn("Keep more things.", self.target_text(KEEPER))
        entry = self.target_text("AGENTS.md")
        self.assertIn('<installed by="local">\n**L1** Our answer.\n</installed>', entry)
        self.assertGreater(entry.index('<installed by="local">'), entry.index("## Project-local"))
        self.assertIn(f"@{self.short_head()}, ", entry)
        self.assertTrue(report["gates"]["ref"]["passed"], report["gates"]["ref"])
        self.assertTrue(report["gates"]["injector"]["passed"], report["gates"]["injector"])

    def test_a_tree_from_a_ref_that_shipped_no_front_page_updates_without_overwrite(self) -> None:
        # A ref before the front page shipped held it at the root all the same, so its shipment
        # read today names a copy the tree never received.
        (self.target / INSTALLED_FRONT_PAGE).unlink()
        self.write(KEEPER, f"{KEEPER_NAMES}# Keeper\n\nKeep more things.\n")
        self.commit("core moved")

        status, report = self.run_harness("--update")

        self.assertEqual([], report["refusals"])
        self.assertEqual(0, status, report["gates"])
        self.assertEqual([], report["replaced"])
        self.assertTrue((self.target / INSTALLED_FRONT_PAGE).is_file())

    @proves_a_process
    def test_the_rehearsal_lists_its_scratch_tree_as_the_injector_lists_a_repository(self) -> None:
        # The scratch tree sits in the system's temporary folder, inside no repository, and the
        # injector lists a tree by Git — the 2026-10-14 update of a recipient crashed there.
        self.write(KEEPER, f"{KEEPER_NAMES}# Keeper\n\nKeep more things.\n")
        self.commit("core moved")

        status, report = self.run_harness("--update")

        self.assertEqual([], report["refusals"])
        self.assertEqual(0, status, report["gates"])
        self.assertIn('<installed by="local">\n**L1** Our answer.\n</installed>', self.target_text("AGENTS.md"))

    @proves_a_process
    def test_the_tree_s_installer_hands_the_update_to_the_incoming_ref_s(self) -> None:
        # The tree's installer is older than any ref it may be asked for, and cannot know what a
        # later one brings; the incoming ref's own installer can read the tree an earlier one left.
        self.write(KEEPER, f"{KEEPER_NAMES}# Keeper\n\nKeep more things.\n")
        self.commit("core moved")

        status, report = self.run_harness("--update")

        self.assertEqual([], report["refusals"])
        self.assertEqual(0, status, report["gates"])
        self.assertTrue(any(self.short_head() in note and "own installer" in note for note in report["notes"]), report["notes"])
        self.assertIn("Keep more things.", self.target_text(KEEPER))

    def test_reports_written_only_the_files_that_changed(self) -> None:
        self.write(KEEPER, f"{KEEPER_NAMES}# Keeper\n\nKeep more things.\n")
        self.commit("core moved")

        status, report = self.run_harness("--update")

        self.assertIn(KEEPER, report["written"])
        self.assertIn("AGENTS.md", report["written"], "the announce line names the new ref")
        self.assertNotIn(".agents/glossary.md", report["written"])

    def test_deletes_what_left_the_manifest_and_the_directories_it_emptied_when_the_line_announces_a_ref(self) -> None:
        self.remove(".agents/glossary.md", ".agents/scripts/gw/test")
        self.commit("the glossary and the shipped tests leave")

        status, report = self.run_harness("--update")

        self.assertEqual(
            [".agents/glossary.md", ".agents/scripts/gw/test/test_arrival.py"], sorted(report["deleted"])
        )
        self.assertFalse((self.target / ".agents/glossary.md").exists())
        self.assertFalse((self.target / ".agents/scripts/gw/test").exists())

    def test_reports_the_recipients_own_files_under_core_and_leaves_them(self) -> None:
        self.write_target(".agents/skills/theirs/SKILL.md", "Mechanism: not yet\n\n# Theirs\n")

        status, report = self.run_harness("--update")

        self.assertEqual([".agents/skills/theirs/SKILL.md"], report["own"])
        self.assertTrue((self.target / ".agents/skills/theirs/SKILL.md").is_file())

    def test_a_block_the_recipients_own_mechanism_installed_is_not_an_edit_in_core(self) -> None:
        self.write_target(
            ".agents/mechanisms/theirs/theirs.rules.md",
            f"# theirs — the recipient's own rules\n\n| target | anchor |\n|---|---|\n| `{KEEPER}` | `# Keeper` |\n\n"
            f"## T1 — theirs\n\n- **target** `{KEEPER}`\n- **authority** the user, 2026-10-05\n\n<rule>\nTheir rule.\n</rule>\n",
        )
        inject_rules.install(self.target, inject_rules.read_rules_file(self.target, "theirs"), overwrite=False)
        self.assertIn('<installed by="theirs">', self.target_text(KEEPER))

        _, checked = self.run_harness("--check")
        self.assertTrue(checked["gates"]["ref"]["passed"], checked["gates"]["ref"])

        _, report = self.run_harness("--update")

        self.assertEqual([], report["replaced"])
        self.assertNotIn(KEEPER, report["written"])
        self.assertIn('<installed by="theirs">', self.target_text(KEEPER))
        self.assertTrue(report["gates"]["ref"]["passed"], report["gates"]["ref"])

    def give_the_recipient_a_mechanism_of_its_own(self, owner: str = "local") -> None:
        for name, text in tuning_mechanism(owner).items():
            self.write_target(name, text)
        inject_rules.install(self.target, inject_rules.read_rules_file(self.target, "tuning"), overwrite=False)

    def test_a_recipient_s_local_mechanism_names_its_own_record_and_stands_through_an_update(self) -> None:
        self.give_the_recipient_a_mechanism_of_its_own()

        _, checked = self.run_harness("--check")
        self.assertTrue(checked["gates"]["shape"]["passed"], checked["gates"]["shape"])
        self.assertTrue(checked["gates"]["ref"]["passed"], checked["gates"]["ref"])

        self.write(KEEPER, f"{KEEPER_NAMES}# Keeper\n\nKeep more things.\n")
        self.commit("core moved")
        _, report = self.run_harness("--update")

        self.assertEqual([], report["refusals"], report)
        self.assertEqual([], report["replaced"])
        for own in TUNING_UNDER_CORE:
            self.assertIn(own, report["own"])
            self.assertEqual(tuning_mechanism()[own], self.target_text(own))
        keeper = self.target_text(KEEPER)
        self.assertIn("Keep more things.", keeper)
        self.assertIn(f"{TUNING_BLOCK}\n**T1** Tune before keeping; the method is `{TUNING_RECORD}`.\n</installed>", keeper)
        self.assertTrue(report["arrived"], report["gates"])
        # What the tree's own check lists: each file of the mechanism names its record as local,
        # and the rule it installed into a core skill is the instance's.
        standing = {(cite.file, cite.standing) for cite in mechanisms.check(self.target).cites if cite.cites == TUNING_RECORD}
        self.assertEqual(
            {*((own, "local") for own in TUNING_UNDER_CORE), (KEEPER, "skipped")},
            standing,
        )

    def test_in_a_tree_made_by_an_install_a_not_yet_with_a_reason_is_the_tree_s_own_and_fails(self) -> None:
        _, shipped_as_sheared = self.run_harness("--check")
        self.assertTrue(shipped_as_sheared["gates"]["shape"]["passed"], "core's own claim arrives as the kind alone")

        self.write_target(".agents/skills/theirs/SKILL.md", "Mechanism: not yet — ours, and it needs none\n\n# Theirs\n")
        _, checked = self.run_harness("--check")

        self.assertFalse(checked["gates"]["shape"]["passed"])
        self.assertIn("unbound", json.dumps(checked["gates"]["shape"]))

    def test_the_same_mechanism_declared_core_fails_the_shape_gate_as_a_leak(self) -> None:
        self.give_the_recipient_a_mechanism_of_its_own(owner="core")

        _, checked = self.run_harness("--check")

        self.assertFalse(checked["gates"]["shape"]["passed"])
        self.assertIn("a document only the instance has", json.dumps(checked["gates"]["shape"]))

    def test_a_block_whose_owner_has_no_rules_file_is_an_edit_in_core(self) -> None:
        self.write_target(KEEPER, self.target_text(KEEPER) + '\n<installed by="nobody">\n**N1** A rule.\n</installed>\n')

        _, checked = self.run_harness("--check")

        self.assertEqual([KEEPER], checked["gates"]["ref"]["differs"])

    def test_with_no_announced_ref_overwrite_replaces_every_core_file_and_deletes_nothing(self) -> None:
        entry = self.target / "AGENTS.md"
        entry.write_text(entry.read_text(encoding="utf-8").replace(f"{self.source.name}@", "v"), encoding="utf-8")
        self.write_target(".agents/stale.md", "left over from a hand install\n")
        self.remove(".agents/glossary.md")
        self.commit("the glossary leaves")

        status, report = self.run_harness("--update", "--overwrite")

        self.assertEqual([], report["deleted"])
        self.assertTrue((self.target / ".agents/glossary.md").exists())
        self.assertIn(".agents/stale.md", report["own"])
        self.assertIn(f"@{self.short_head()}, ", self.target_text("AGENTS.md"))

    FRESH = ".agents/skills/fresh/SKILL.md"
    FRESH_TEXT = f"---\nname: fresh\ndescription: arrives\n---\n\n{KEEPER_NAMES}# Fresh\n\nShipped.\n"

    def a_ref_that_adds(self) -> None:
        self.write(self.FRESH, self.FRESH_TEXT)
        self.commit("core adds a skill")

    def test_a_path_the_new_ref_adds_is_refused_where_the_project_holds_its_own(self) -> None:
        self.write_target(self.FRESH, "The project's own, uncommitted.\n")
        self.a_ref_that_adds()
        before = self.target_snapshot()

        status, report = self.run_harness("--update")

        self.assertEqual(1, status)
        self.assertIn(self.FRESH, report["refusals"][0])
        self.assertIn("--overwrite", report["refusals"][0])
        self.assertEqual(before, self.target_snapshot())

    def test_overwrite_replaces_the_projects_file_at_an_added_path_and_names_it(self) -> None:
        self.write_target(self.FRESH, "The project's own, uncommitted.\n")
        self.a_ref_that_adds()

        status, report = self.run_harness("--update", "--overwrite")

        self.assertEqual([], report["refusals"])
        self.assertIn(self.FRESH, report["replaced"])
        self.assertEqual(self.FRESH_TEXT, self.target_text(self.FRESH))

    def test_an_added_path_already_holding_what_ships_is_neither_refused_nor_reported(self) -> None:
        self.write_target(self.FRESH, self.FRESH_TEXT)
        self.a_ref_that_adds()

        status, report = self.run_harness("--update")

        self.assertEqual([], report["refusals"])
        self.assertNotIn(self.FRESH, report["replaced"])

    def test_overwrite_replaces_an_edited_core_file_and_names_it(self) -> None:
        (self.target / KEEPER).write_text("# Keeper, edited\n", encoding="utf-8")

        status, report = self.run_harness("--update", "--overwrite")

        self.assertEqual([KEEPER], report["replaced"])
        self.assertIn("Keep things.", self.target_text(KEEPER))

    def test_a_link_that_resolves_is_left_alone(self) -> None:
        if not platform_makes_symlinks():
            self.skipTest("this platform refuses to create a symlink; a kept link cannot be made")

        status, report = self.run_harness("--update")

        self.assertEqual(["kept", "kept"], [link["state"] for link in report["links"]])

    def test_an_injector_refusal_writes_nothing_of_the_update(self) -> None:
        self.write_target("local.rules.md", LOCAL_OVERRIDING_NO_RULE)
        self.write(KEEPER, f"{KEEPER_NAMES}# Keeper\n\nKeep more things.\n")
        self.commit("core moved")

        status, report = self.run_harness("--update")

        self.assertEqual(1, status)
        self.assertIn("inject: local:", report["refusals"][0])
        self.assertIn("L1 overrides sample/P9", report["refusals"][0])
        self.assertIn("nothing was written", report["refusals"][0])
        self.assertIn("Keep things.", self.target_text(KEEPER), "the moved core was not copied")

    def test_an_injector_refusal_the_rehearsal_did_not_foresee_names_the_resume_after_the_copy(self) -> None:
        self._patch(harness, "_refuse_unless_injectable", lambda *_: None)
        self.write_target("local.rules.md", LOCAL_OVERRIDING_NO_RULE)
        self.write(KEEPER, f"{KEEPER_NAMES}# Keeper\n\nKeep more things.\n")
        self.commit("core moved")

        status, report = self.run_harness("--update")

        self.assertEqual(1, status)
        self.assertIn(
            "; fix local.rules.md, run inject_rules.py --install, then harness.py . --check",
            report["refusals"][0],
        )
        self.assertIn("Keep more things.", self.target_text(KEEPER), "the run has written")


GROUP_RULES = (
    "# sample — rules installed into every skill that speaks\n\n| target | anchor |\n|---|---|\n"
    "| `.agents/skills/*/SKILL.md` | `## What the person hears` |\n\n"
    "## V1 — the voice\n\n- **target** `.agents/skills/*/SKILL.md`\n- **authority** the user, 2026-10-25\n\n"
    "<rule>\nSpeak in the project's voice.\n</rule>\n"
)
SPEAKING = "## What the person hears\n\nWhat was done.\n"


class AGroupInARecipient(AnUpdate):
    """A shipped rules file whose row is a group: the rehearsal and the install reach the members
    the copy brings and the members the recipient holds alike."""

    def ship_the_group(self) -> None:
        self.write(".agents/mechanisms/sample/sample.rules.md", GROUP_RULES)
        self.write(KEEPER, f"{KEEPER_NAMES}# Keeper\n\nKeep things.\n\n{SPEAKING}")
        self.commit("core speaks")

    def test_the_install_reaches_a_shipped_member_and_the_recipient_s_own(self) -> None:
        self.write_target(".agents/skills/theirs/SKILL.md", f"Mechanism: not yet\n\n# Theirs\n\n{SPEAKING}")
        self.ship_the_group()

        status, report = self.run_harness("--update")

        self.assertEqual([], report["refusals"])
        self.assertIn('<installed by="sample">', self.target_text(KEEPER))
        self.assertIn('<installed by="sample">', self.target_text(".agents/skills/theirs/SKILL.md"))

    def test_a_recipient_s_member_the_install_would_refuse_stops_the_update_before_it_writes(self) -> None:
        self.write_target(
            ".agents/skills/theirs/SKILL.md",
            f"Mechanism: not yet\n\n# Theirs\n\n{SPEAKING}\n{SPEAKING}",
        )
        self.ship_the_group()

        status, report = self.run_harness("--update")

        self.assertEqual(1, status)
        self.assertIn("inject: sample:", report["refusals"][0])
        self.assertIn("nothing was written", report["refusals"][0])
        self.assertNotIn("## What the person hears", self.target_text(KEEPER), "the moved core was not copied")


class ATreeInstalledUnderEarlierRules(TwoTrees):
    """A recipient announcing a ref that today's shipping rules would refuse: no license, a
    harness skill with no Repository line, and a test outside `gw/test/` citing a record only the
    origin has. What such a ref shipped is read to compare
    against and to know what left the manifest, and is never shipped again, so none of the three
    may stop a check or an update.

    The tree is made the way the earlier code left it rather than by the code under test: installed
    from today's core, then given each difference by hand."""

    OLD_TEST = ".agents/scripts/test/test_citations.py"
    OLD_TEST_TEXT = 'CITED = "docs/tickets/01-0001-closed.md"\n'

    def setUp(self) -> None:
        super().setUp()
        today = self.short_head()
        self.run_harness("--install")
        self.remove("LICENSE")
        self.write(HARNESS_SKILL, harness.REPOSITORY.sub("", HARNESS_SKILL_TEXT, count=1))
        self.write(self.OLD_TEST, self.OLD_TEST_TEXT)
        self.commit("core as it stood under earlier rules")
        self.earlier = self.short_head()
        (self.target / INSTALLED_LICENSE).unlink(missing_ok=True)
        skill = self.target / HARNESS_SKILL
        skill.write_text(harness.REPOSITORY.sub("", skill.read_text(encoding="utf-8"), count=1), encoding="utf-8")
        (self.target / self.OLD_TEST).parent.mkdir(parents=True, exist_ok=True)
        (self.target / self.OLD_TEST).write_text(self.OLD_TEST_TEXT, encoding="utf-8")
        entry = self.target / "AGENTS.md"
        entry.write_text(entry.read_text(encoding="utf-8").replace(f"@{today},", f"@{self.earlier},"), encoding="utf-8")
        self.remove(self.OLD_TEST)
        self.write(HARNESS_SKILL, HARNESS_SKILL_TEXT)
        self.write("LICENSE", LICENSE_TEXT)
        self.commit("today's rules")

    def test_a_check_compares_against_what_the_earlier_ref_shipped(self) -> None:
        _, report = self.run_harness("--check")

        self.assertEqual([], report["refusals"])
        self.assertTrue(report["gates"]["ref"]["passed"], report["gates"]["ref"])

    def test_an_update_takes_today_and_gives_the_tree_what_it_lacked(self) -> None:
        status, report = self.run_harness("--update")

        self.assertEqual([], report["refusals"])
        self.assertEqual([], report["replaced"], "nothing in the tree was edited in core")
        self.assertIn(self.OLD_TEST, report["deleted"])
        self.assertFalse((self.target / self.OLD_TEST).exists())
        self.assertIn(INSTALLED_LICENSE, report["written"])
        self.assertIsNotNone(harness.REPOSITORY.search(self.target_text(HARNESS_SKILL)))
        self.assertIn(f"@{self.short_head()}, ", self.target_text("AGENTS.md"))
        self.assertEqual(0, status, report["gates"])


# --- where core came from -------------------------------------------------------------------------


class TheSourceARecipientHolds(TwoTrees):
    """The stamped line, what it survives, and what a recipient can do with no `--from`."""

    def stamped_line(self) -> str:
        found = harness.REPOSITORY.search(self.target_text(HARNESS_SKILL))
        self.assertIsNotNone(found, "the recipient's harness skill must carry the line")
        return found.group("url")

    def test_a_path_from_is_stamped_resolved_so_it_does_not_depend_on_where_anyone_stood(self) -> None:
        said = io.StringIO()
        with contextlib.chdir(self.source.parent), contextlib.redirect_stdout(said):
            status = harness.main([str(self.target), "--install", "--from", self.source.name])

        self.assertEqual(0, status, said.getvalue())
        self.assertEqual(self.source.resolve().as_posix(), self.stamped_line())

    def test_a_url_from_is_stamped_verbatim(self) -> None:
        # A `file://` URL names the source without being a path that exists, so it is stamped as
        # given rather than resolved.
        url = self.source.resolve().as_uri()

        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            status = harness.main([str(self.target), "--install", "--from", url])

        self.assertEqual(0, status, said.getvalue())
        self.assertEqual(url, self.stamped_line())

    def test_an_update_from_another_source_replaces_nothing_in_core(self) -> None:
        self.run_harness("--install")
        beside = self.another_repository() / self.source.name  # the same history, held elsewhere
        beside.mkdir()

        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            status = harness.main([str(self.target), "--update", "--from", str(beside)])
        report = json.loads(said.getvalue())

        self.assertEqual([], report["refusals"])
        self.assertEqual([], report["replaced"])
        self.assertEqual(0, status, report["gates"])
        self.assertEqual(beside.resolve().as_posix(), self.stamped_line())


    def test_a_ref_whose_harness_skill_has_no_line_is_refused_and_nothing_is_written(self) -> None:
        self.write(HARNESS_SKILL, "---\nname: harness\ndescription: places core\n---\n\nNo line here.\n")
        self.commit("the line goes")
        before = self.target_snapshot()

        status, report = self.run_harness("--install")

        self.assertEqual(1, status)
        self.assertIn("not the harness", report["refusals"][0])
        self.assertEqual(before, self.target_snapshot())

    @proves_a_process
    def test_a_recipients_own_script_checks_with_no_from_and_refuses_once_its_skill_lost_the_line(self) -> None:
        self.run_harness("--install")

        checked = self.recipients_own_check()

        self.assertEqual(self.source.resolve().as_posix(), checked["repository"])
        self.assertTrue(checked["gates"]["ref"]["passed"], checked)
        # The fixture's skill carries the line; the one core authors in this tree must too, or
        # every recipient's script would have nothing to read. `home` refuses naming the file.
        self.assertTrue(harness.home(), "core's own harness skill must author the line")

        skill = self.target / HARNESS_SKILL
        skill.write_text(
            harness.without_repository_line(HARNESS_SKILL, skill.read_text(encoding="utf-8")), encoding="utf-8"
        )
        refusal = self.recipients_own_check()["refusals"][0]

        self.assertIn(HARNESS_SKILL, refusal)
        self.assertIn("--from", refusal)
        self.assertIn("no Repository line", refusal)

    def recipients_own_check(self) -> dict:
        """The recipient's copy of the script, run as its own process with no `--from`."""
        done = subprocess.run(
            [sys.executable, str(self.target / ".agents/scripts/gw/harness.py"), str(self.target), "--check"],
            capture_output=True,
            encoding="utf-8",
        )
        return json.loads(done.stdout)


# --- what an install writes beside the manifest ---------------------------------------------------


class NoQueueIsWritten(TwoTrees):
    """An install writes no record of the order of the work, and a `docs/tickets/README.md` a tree
    keeps is the project's own, which no update touches."""

    README = "docs/tickets/README.md"

    def test_an_install_into_an_empty_tree_writes_none(self) -> None:
        status, report = self.run_harness("--install")

        self.assertEqual(0, status, report)
        self.assertFalse((self.target / self.README).exists())
        self.assertNotIn(self.README, report["written"])

    def test_an_update_leaves_the_trees_own_byte_for_byte(self) -> None:
        self.run_harness("--install")
        theirs = "# Материалы\r\n\r\nThe project's own order, in its own words.\r\n".encode("utf-8")
        record = self.target / self.README
        record.parent.mkdir(parents=True, exist_ok=True)
        record.write_bytes(theirs)
        self.write(KEEPER, f"{KEEPER_NAMES}# Keeper\n\nKeep more things.\n")
        self.commit("core moved")

        status, report = self.run_harness("--update")

        self.assertEqual(0, status, report["gates"])
        self.assertEqual(theirs, record.read_bytes())
        self.assertNotIn(self.README, report["written"])


class TheRoots(TwoTrees):
    """A fresh tree's store opens with the roots the store's shelf words or names, written by the
    store's script; the installer only calls it."""

    def seeded_roots(self) -> list[str]:
        return [read.question for read in questions.read_store(self.target).roots]

    def store_snapshot(self) -> dict[str, bytes]:
        return {name: data for name, data in self.target_snapshot().items() if name.startswith(STORE)}

    def test_an_install_opens_the_store_with_the_shelf_roots(self) -> None:
        status, report = self.run_harness("--install")

        self.assertEqual(0, status, report)
        self.assertEqual(list(FIXTURE_ROOTS), self.seeded_roots())
        seeded = [name for name in report["written"] if name.startswith(f"{STORE}/")]
        self.assertEqual(3, len(seeded), report["written"])
        self.assertEqual([], questions.check(self.target).diagnostics)

    def test_rewording_the_shelf_changes_what_an_install_seeds_with_no_change_to_the_installer(self) -> None:
        reworded = ("What is the fixture for, reworded?", *FIXTURE_ROOTS[1:])
        self.write(STORE_ARRIVAL, store_arrival_text(*reworded))
        self.commit("the mechanism rewords its own roots")

        status, report = self.run_harness("--install")

        self.assertEqual(0, status, report)
        self.assertEqual(list(reworded), self.seeded_roots())

    def test_an_update_into_a_store_holding_no_entry_seeds_it(self) -> None:
        self.run_harness("--install")
        shutil.rmtree(self.target / STORE)

        status, report = self.run_harness("--update")

        self.assertEqual(0, status, report)
        self.assertEqual(list(FIXTURE_ROOTS), self.seeded_roots())

    def test_an_update_leaves_a_store_holding_an_entry_and_says_so(self) -> None:
        self.run_harness("--install")
        before = self.store_snapshot()

        status, report = self.run_harness("--update")

        self.assertEqual(0, status, report)
        self.assertEqual(before, self.store_snapshot())
        self.assertFalse(any(name.startswith(f"{STORE}/") for name in report["written"]), report["written"])
        self.assertTrue(any(STORE in note for note in report["notes"]), report["notes"])

    def test_a_ref_whose_shelf_cannot_say_the_roots_is_refused_and_nothing_is_written(self) -> None:
        for spoil, reason in (
            (lambda: (self.root / STORE_ARRIVAL).unlink(), "no shelf"),
            (lambda: self.write(STORE_ARRIVAL, "# Roots\n\nNo block.\n"), "no `roots` block"),
        ):
            with self.subTest(reason=reason):
                self.write(STORE_ARRIVAL, store_arrival_text(*FIXTURE_ROOTS))
                spoil()
                self.commit("spoil the shelf")
                before = self.target_snapshot()

                status, report = self.run_harness("--install")

                self.assertEqual(1, status)
                self.assertIn(reason, report["refusals"][0])
                self.assertEqual(before, self.target_snapshot())

    def test_an_install_seeds_the_root_a_mechanism_declares_in_the_place_the_store_shelf_names_it(self) -> None:
        declared = "What does the fixture's product mechanism say it is for?"
        self.write(STORE_ARRIVAL, store_arrival_text(f"from {PRODUCT_ARRIVAL}", *FIXTURE_ROOTS[1:]))
        self.write(PRODUCT_ARRIVAL, product_arrival_text(root=declared))
        self.commit("the product mechanism declares its root")

        status, report = self.run_harness("--install")

        self.assertEqual(0, status, report)
        self.assertEqual([declared, *FIXTURE_ROOTS[1:]], self.seeded_roots())

    def test_a_ref_whose_declaring_shelf_cannot_say_its_root_is_refused_and_nothing_is_written(self) -> None:
        for said, reason in (
            (product_arrival_text().replace("```root\n", "```rooted\n"), "no `root` block"),
            (None, "no shelf"),
        ):
            with self.subTest(reason=reason):
                self.write(STORE_ARRIVAL, store_arrival_text(f"from {PRODUCT_ARRIVAL}", *FIXTURE_ROOTS[1:]))
                if said is None:
                    (self.root / PRODUCT_ARRIVAL).unlink(missing_ok=True)
                else:
                    self.write(PRODUCT_ARRIVAL, said)
                self.commit("spoil the declaration")
                before = self.target_snapshot()

                status, report = self.run_harness("--install")

                self.assertEqual(1, status)
                self.assertIn(reason, report["refusals"][0])
                self.assertIn(PRODUCT_ARRIVAL, report["refusals"][0])
                self.assertEqual(before, self.target_snapshot())


class TheProductDocument(TwoTrees):
    """A tree that has the product mechanism keeps the document: one the shelf words is written where
    none is, by the product script; one already there is the project's, in the format or not."""

    def test_an_install_writes_the_shelfs_document_and_the_check_passes_it(self) -> None:
        status, report = self.run_harness("--install")

        self.assertEqual(0, status, report)
        self.assertEqual(FIXTURE_PRODUCT, self.target_text(PRODUCT_DOCUMENT))
        self.assertIn(PRODUCT_DOCUMENT, report["written"])
        self.assertEqual([], product.check(self.target)[0])

    def test_an_update_of_a_tree_with_no_document_writes_one(self) -> None:
        self.run_harness("--install")
        (self.target / PRODUCT_DOCUMENT).unlink()

        status, report = self.run_harness("--update")

        self.assertEqual(0, status, report)
        self.assertEqual(FIXTURE_PRODUCT, self.target_text(PRODUCT_DOCUMENT))

    def test_an_update_leaves_a_document_in_another_form_and_names_it(self) -> None:
        self.run_harness("--install")
        theirs = "# Our vision\r\n\r\nMaps for farmers.\r\n"
        (self.target / PRODUCT_DOCUMENT).write_text(theirs, encoding="utf-8", newline="")

        status, report = self.run_harness("--update")

        self.assertEqual(0, status, report)
        self.assertEqual(theirs.encode("utf-8"), (self.target / PRODUCT_DOCUMENT).read_bytes())
        self.assertNotIn(PRODUCT_DOCUMENT, report["written"])
        said = [note for note in report["notes"] if PRODUCT_DOCUMENT in note]
        self.assertEqual(1, len(said), report["notes"])
        self.assertIn("not in the product format", said[0])

    def test_an_update_leaves_a_document_in_the_format_and_says_only_that(self) -> None:
        self.run_harness("--install")
        before = self.target_text(PRODUCT_DOCUMENT)

        status, report = self.run_harness("--update")

        self.assertEqual(0, status, report)
        self.assertEqual(before, self.target_text(PRODUCT_DOCUMENT))
        said = [note for note in report["notes"] if PRODUCT_DOCUMENT in note]
        self.assertEqual(1, len(said), report["notes"])
        self.assertNotIn("not in the product format", said[0])

    def test_a_ref_whose_shelf_cannot_say_the_document_is_refused_and_nothing_is_written(self) -> None:
        for spoil, reason in (
            (lambda: (self.root / PRODUCT_ARRIVAL).unlink(), "no shelf"),
            (lambda: self.write(PRODUCT_ARRIVAL, f"# Product\n\n```root\n{FIXTURE_ROOTS[0]}\n```\n\nNo block.\n"), "no `product-document` block"),
        ):
            with self.subTest(reason=reason):
                self.write(PRODUCT_ARRIVAL, product_arrival_text())
                spoil()
                self.commit("spoil the shelf")
                before = self.target_snapshot()

                status, report = self.run_harness("--install")

                self.assertEqual(1, status)
                self.assertIn(reason, report["refusals"][0])
                self.assertEqual(before, self.target_snapshot())


class TheHookWiring(TwoTrees):
    """Core's hooks merged into each host's shared file, beside the project's own."""

    def held(self, host_file: str) -> dict:
        return json.loads(self.target_text(host_file))

    def test_an_install_arrives_with_each_host_file_holding_cores_hooks(self) -> None:
        status, report = self.run_harness("--install")

        self.assertEqual(0, status, report)
        self.assertTrue(report["arrived"])
        for host_file, wiring in FIXTURE_WIRING.items():
            self.assertEqual(wiring, self.held(host_file))
            self.assertIn(host_file, report["written"])

    def test_without_its_hook_file_the_shape_gate_fails(self) -> None:
        self.run_harness("--install")
        (self.target / ".claude/settings.json").unlink()

        _, report = self.run_harness("--check")

        self.assertFalse(report["gates"]["shape"]["passed"])

    def test_a_host_file_of_the_projects_own_keeps_its_hooks_and_keys(self) -> None:
        theirs = {"permissions": {"allow": ["Bash(ls)"]}, "hooks": {"SessionStart": [{"hooks": [THEIRS]}]}}
        (self.target / ".claude").mkdir()
        (self.target / ".claude/settings.json").write_text(json.dumps(theirs), encoding="utf-8")

        status, report = self.run_harness("--install")

        self.assertEqual(0, status, report)
        held = self.held(".claude/settings.json")
        self.assertEqual(theirs["permissions"], held["permissions"])
        core = FIXTURE_WIRING[".claude/settings.json"]["hooks"]["SessionStart"]
        self.assertEqual(theirs["hooks"]["SessionStart"] + core, held["hooks"]["SessionStart"])

    def test_an_update_replaces_cores_entries_and_keeps_the_projects(self) -> None:
        self.run_harness("--install")
        held = self.held(".codex/hooks.json")
        held["hooks"]["Stop"] = [{"hooks": [THEIRS]}]
        (self.target / ".codex/hooks.json").write_text(json.dumps(held), encoding="utf-8")
        moved = {"hooks": {"UserPromptSubmit": [{"hooks": [{"type": "command", "command": "sample --hook codex"}]}]}}
        self.write(shelf_path(".codex/hooks.json"), json.dumps(moved))
        self.commit("core's codex hook moves to another event")

        status, report = self.run_harness("--update")

        self.assertEqual(0, status, report)
        self.assertEqual(
            {"SessionStart": [], "Stop": [{"hooks": [THEIRS]}], **moved["hooks"]},
            self.held(".codex/hooks.json")["hooks"],
        )

    def test_a_check_passes_beside_a_projects_hook_and_names_an_edited_core_entry(self) -> None:
        self.run_harness("--install")
        held = self.held(".cursor/hooks.json")
        held["hooks"]["sessionStart"].append(THEIRS)
        (self.target / ".cursor/hooks.json").write_text(json.dumps(held), encoding="utf-8")

        _, beside = self.run_harness("--check")
        held["hooks"]["sessionStart"][0]["command"] = "edited --hook cursor"
        (self.target / ".cursor/hooks.json").write_text(json.dumps(held), encoding="utf-8")
        _, edited = self.run_harness("--check")

        self.assertTrue(beside["gates"]["ref"]["passed"], beside["gates"]["ref"])
        self.assertFalse(edited["gates"]["ref"]["passed"])
        self.assertIn(".cursor/hooks.json", edited["gates"]["ref"]["differs"])

    def test_a_host_file_that_is_not_json_refuses_the_install_and_nothing_is_written(self) -> None:
        (self.target / ".codex").mkdir()
        (self.target / ".codex/hooks.json").write_text("{not json", encoding="utf-8")
        before = self.target_snapshot()

        status, report = self.run_harness("--install")

        self.assertEqual(1, status)
        self.assertIn(".codex/hooks.json", report["refusals"][0])
        self.assertEqual(before, self.target_snapshot())

    def test_a_shelf_file_that_is_not_a_hook_file_refuses_naming_it(self) -> None:
        self.write(shelf_path(".codex/hooks.json"), "[]")
        self.commit("a broken shelf")
        before = self.target_snapshot()

        status, report = self.run_harness("--install")

        self.assertEqual(1, status)
        self.assertIn(shelf_path(".codex/hooks.json"), report["refusals"][0])
        self.assertEqual(before, self.target_snapshot())


HOOK_COMMAND = 'git -c "alias.gw-hook=!sh .agents/scripts/gw/hook.sh" gw-hook'
# Stands in for the store's script: says what it was asked and what it was handed, as every hook
# line is, by a call of its `main` with the host's payload on standard input.
ECHOING_QUESTIONS = (
    "import sys\ndef main(argv, root):\n    sys.stdout.reconfigure(encoding='utf-8')\n"
    "    print('asked', ' '.join(argv), 'handed', sys.stdin.buffer.read().decode('utf-8'))\n    return 0\n"
)
# The wrapper's time line, always last, is left out; a test of its own reads it.
UNTIMED = "re.sub(r'\\n?local time: [^\\n]*$', '', os.environ.get('GW_NOTICE', ''))"
NOTICING_QUESTIONS = f"import os, re, sys\ndef main(argv, root):\n    print('noticed', repr({UNTIMED}), 'handed', sys.stdin.read())\n"
# The same, in ASCII: what crosses the wrapper's environment is compared letter for letter.
ASCII_NOTICING_QUESTIONS = f"import os, re, sys\ndef main(argv, root):\n    print('noticed', ascii({UNTIMED}), 'handed', sys.stdin.read())\n"
TIMED_QUESTIONS = "import os\ndef main(argv, root):\n    print(os.environ.get('GW_NOTICE', ''))\n"
# Stands in for the harness mechanism's hook line: says, in letters outside ASCII, what it was
# asked and what it was handed.
SAYING_ENTRY_NOTICE = (
    "import sys\ndef main(argv, root):\n    sys.stdout.reconfigure(encoding='utf-8', newline='\\n')\n"
    "    print('entry file changed — ✋ правило')\n    print('asked', ' '.join(argv), 'of', sys.stdin.read())\n"
)
LINE_SAYING_INJECTOR = (
    "def main(argv, root):\n    print('out of step' if argv == ['--check', '--line'] else 'asked ' + ' '.join(argv))\n    return 1\n"
)
LINKING_HARNESS = "def main(argv):\n    print('linked ' + ' '.join(argv))\n"
# Each says which process it runs in.
PLACED_ENTRY_NOTICE = "import os\ndef main(argv, root):\n    print('process', os.getpid())\n"
PLACED_QUESTIONS = "import os\ndef main(argv, root):\n    print('process', os.getpid(), os.environ['GW_NOTICE'])\n"


class TheWrapper(RepositoryCase):
    """Every core hook, as the hosts run it: through Git's alias, under Git's `sh`, from wherever
    the host's shell stands in the tree."""

    proves_a_process = True

    def setUp(self) -> None:
        super().setUp()
        for script in ("hook.sh", "hook.py"):
            self.write(f".agents/scripts/gw/{script}", (SCRIPTS / script).read_text(encoding="utf-8"))
        self.write(".agents/scripts/gw/questions.py", ECHOING_QUESTIONS)
        (self.root / "sub").mkdir()

    def run_hook(self, host: str, payload: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            f"{HOOK_COMMAND} {host}", shell=True, cwd=self.root / "sub", input=payload,
            capture_output=True, encoding="utf-8",
        )

    def record(self, interpreter: str) -> None:
        (self.root / ".git" / harness.INTERPRETER_RECORD).write_text(f"{interpreter}\n", encoding="utf-8")

    def test_runs_the_stores_hook_under_the_recorded_interpreter_from_the_trees_top(self) -> None:
        self.record(sys.executable)

        done = self.run_hook("codex", '{"hook_event_name": "SessionStart", "note": "привет"}')

        self.assertEqual(0, done.returncode, done.stderr)
        self.assertEqual(
            'asked --hook codex handed {"hook_event_name": "SessionStart", "note": "привет"}', done.stdout.strip()
        )

    def test_at_a_sessions_start_the_installers_line_is_handed_to_the_stores_hook_and_at_a_message_not(self) -> None:
        self.record(sys.executable)
        self.write(".agents/scripts/gw/questions.py", NOTICING_QUESTIONS)
        self.write(".agents/scripts/gw/inject_rules.py", LINE_SAYING_INJECTOR)

        started = self.run_hook("claude-code", '{"hook_event_name": "SessionStart"}')
        messaged = self.run_hook("claude-code", '{"hook_event_name": "UserPromptSubmit"}')

        self.assertEqual(0, started.returncode, started.stderr)
        self.assertEqual("noticed 'out of step' handed {\"hook_event_name\": \"SessionStart\"}", started.stdout.strip())
        self.assertEqual("noticed '' handed {\"hook_event_name\": \"UserPromptSubmit\"}", messaged.stdout.strip())

    def test_every_start_and_message_is_handed_the_local_time_with_its_offset_last(self) -> None:
        self.record(sys.executable)
        self.write(".agents/scripts/gw/questions.py", TIMED_QUESTIONS)
        self.write(".agents/scripts/gw/inject_rules.py", LINE_SAYING_INJECTOR)

        started = self.run_hook("claude-code", '{"hook_event_name": "SessionStart"}')
        messaged = self.run_hook("codex", '{"hook_event_name": "UserPromptSubmit"}')

        timed = r"local time: \d{4}-\d\d-\d\d \d\d:\d\d:\d\d [+-]\d\d:\d\d"
        self.assertEqual(0, started.returncode, started.stderr)
        self.assertRegex(started.stdout.strip(), rf"\Aout of step\n{timed}\Z")
        self.assertRegex(messaged.stdout.strip(), rf"\A{timed}\Z")

    def test_a_tree_with_no_installer_starts_with_no_line_and_fails_nothing(self) -> None:
        self.record(sys.executable)
        self.write(".agents/scripts/gw/questions.py", NOTICING_QUESTIONS)

        started = self.run_hook("codex", '{"hook_event_name": "SessionStart"}')

        self.assertEqual(0, started.returncode, started.stderr)
        self.assertTrue(started.stdout.startswith("noticed ''"), started.stdout)

    def test_in_a_linked_worktree_it_runs_under_the_clones_record(self) -> None:
        self.record(sys.executable)
        self.commit("the hook and its script")
        side = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, side, False, harness._writable_then_retry)
        self.git("worktree", "add", "-q", "-b", "side", str(side / "tree"))

        done = subprocess.run(
            f"{HOOK_COMMAND} codex", shell=True, cwd=side / "tree", input='{"hook_event_name": "UserPromptSubmit"}',
            capture_output=True, encoding="utf-8",
        )

        self.assertEqual(0, done.returncode, done.stderr)
        self.assertEqual('asked --hook codex handed {"hook_event_name": "UserPromptSubmit"}', done.stdout.strip())

    def test_at_a_start_a_missing_host_link_runs_the_link_step_and_its_line_joins_the_installers(self) -> None:
        self.record(sys.executable)
        self.write(".agents/scripts/gw/questions.py", NOTICING_QUESTIONS)
        self.write(".agents/scripts/gw/inject_rules.py", LINE_SAYING_INJECTOR)
        self.write(".agents/scripts/gw/harness.py", LINKING_HARNESS)
        self.write(".agents/skills/sample/SKILL.md", "# Sample\n")

        started = self.run_hook("claude-code", '{"hook_event_name": "SessionStart"}')
        messaged = self.run_hook("claude-code", '{"hook_event_name": "UserPromptSubmit"}')

        self.assertEqual(0, started.returncode, started.stderr)
        self.assertTrue(started.stdout.startswith("noticed 'out of step\\nlinked . --links --line'"), started.stdout)
        self.assertTrue(messaged.stdout.startswith("noticed ''"), messaged.stdout)

    def test_at_a_start_codex_with_no_link_runs_no_link_step_and_cursor_runs_it_for_its_own(self) -> None:
        self.record(sys.executable)
        self.write(".agents/scripts/gw/questions.py", NOTICING_QUESTIONS)
        self.write(".agents/scripts/gw/harness.py", LINKING_HARNESS)
        self.write(".agents/skills/sample/SKILL.md", "# Sample\n")

        codex = self.run_hook("codex", '{"hook_event_name": "SessionStart"}')
        cursor = self.run_hook("cursor", '{"hook_event_name": "SessionStart"}')

        self.assertEqual(0, codex.returncode, codex.stderr)
        self.assertTrue(codex.stdout.startswith("noticed ''"), codex.stdout)
        self.assertTrue(cursor.stdout.startswith("noticed 'linked . --links --line'"), cursor.stdout)

    def test_at_a_start_a_standing_link_runs_no_link_step(self) -> None:
        self.record(sys.executable)
        self.write(".agents/scripts/gw/questions.py", NOTICING_QUESTIONS)
        self.write(".agents/scripts/gw/harness.py", LINKING_HARNESS)
        self.write(".agents/skills/sample/SKILL.md", "# Sample\n")
        self.write(".claude/skills/sample/SKILL.md", "# Standing\n")

        started = self.run_hook("claude-code", '{"hook_event_name": "SessionStart"}')

        self.assertEqual(0, started.returncode, started.stderr)
        self.assertTrue(started.stdout.startswith("noticed ''"), started.stdout)

    def test_the_harness_line_is_run_on_the_payload_and_what_it_prints_is_handed_to_the_stores_hook_whole(self) -> None:
        self.record(sys.executable)
        self.write(".agents/scripts/gw/questions.py", ASCII_NOTICING_QUESTIONS)
        self.write(".agents/scripts/gw/entry_notice.py", SAYING_ENTRY_NOTICE)

        messaged = self.run_hook("claude-code", '{"hook_event_name": "UserPromptSubmit"}')

        self.assertEqual(0, messaged.returncode, messaged.stderr)
        self.assertEqual(
            "noticed "
            + ascii('entry file changed — ✋ правило\nasked --hook claude-code of {"hook_event_name": "UserPromptSubmit"}')
            + ' handed {"hook_event_name": "UserPromptSubmit"}',
            messaged.stdout.strip(),
        )

    def test_at_a_start_the_harness_line_follows_the_installers(self) -> None:
        self.record(sys.executable)
        self.write(".agents/scripts/gw/questions.py", ASCII_NOTICING_QUESTIONS)
        self.write(".agents/scripts/gw/inject_rules.py", LINE_SAYING_INJECTOR)
        self.write(".agents/scripts/gw/entry_notice.py", SAYING_ENTRY_NOTICE)

        started = self.run_hook("codex", '{"hook_event_name": "SessionStart"}')

        self.assertEqual(0, started.returncode, started.stderr)
        self.assertTrue(started.stdout.startswith("noticed 'out of step\\nentry file changed"), started.stdout)

    def test_a_harness_line_that_fails_hands_nothing_and_fails_nothing(self) -> None:
        self.record(sys.executable)
        self.write(".agents/scripts/gw/questions.py", ASCII_NOTICING_QUESTIONS)
        for broken in (
            "import sys\nsys.exit('the line broke')\n",
            "def main(argv, root):\n    print('half a line')\n    raise ValueError('the line broke')\n",
            "this is no script: the line broke\n",
        ):
            with self.subTest(broken=broken):
                self.write(".agents/scripts/gw/entry_notice.py", broken)

                messaged = self.run_hook("claude-code", '{"hook_event_name": "UserPromptSubmit"}')

                self.assertEqual(0, messaged.returncode, messaged.stderr)
                self.assertEqual("noticed '' handed {\"hook_event_name\": \"UserPromptSubmit\"}", messaged.stdout.strip())
                self.assertNotIn("the line broke", messaged.stderr)

    def test_a_message_waits_for_one_interpreter(self) -> None:
        self.record(sys.executable)
        self.write(".agents/scripts/gw/questions.py", PLACED_QUESTIONS)
        self.write(".agents/scripts/gw/entry_notice.py", PLACED_ENTRY_NOTICE)

        messaged = self.run_hook("claude-code", '{"hook_event_name": "UserPromptSubmit"}')

        self.assertRegex(messaged.stdout, r"\Aprocess (\d+) process \1\n", messaged.stderr)

    def test_a_payload_that_is_not_json_is_the_stores_hook_to_answer(self) -> None:
        self.record(sys.executable)

        done = self.run_hook("claude-code", "not json")

        self.assertEqual((0, "asked --hook claude-code handed not json"), (done.returncode, done.stdout.strip()), done.stderr)

    def test_without_a_record_it_names_the_step_in_the_hosts_form_and_holds_nothing_back(self) -> None:
        for host, gone in (("claude-code", None), ("cursor", "C:/gone/python.exe")):
            with self.subTest(host=host):
                if gone:
                    self.record(gone)

                done = self.run_hook(host, "{}")

                self.assertEqual(0, done.returncode, done.stderr)
                said = done.stdout.strip()
                if host == "cursor":
                    said = json.loads(said)["additional_context"]
                self.assertIn("harness.py . --links", said)
                self.assertIn("`py -3`", said, "a bare `python` on Windows may be the Store stub")


CLOSED = "config/secrets.yml"
BEFORE_A_TOOL = {"hooks": [{"type": "command", "command": "sample --hook claude-code before-tool", "timeout": 30}]}


class TheClosedFilesWiring(TwoTrees):
    """The call before a tool and the host's own rules, wired only where the target lists files
    closed to agents — a recipient that came to be by an install, then wrote its list."""

    def seed_source(self) -> None:
        super().seed_source()
        self.write(f"{harness.OWN_HOOKS}.claude/settings.json", json.dumps({"hooks": {"PreToolUse": [BEFORE_A_TOOL]}}))
        self.commit("core wires a call before a tool where a tree lists closed files")

    def held(self) -> dict:
        return json.loads(self.target_text(".claude/settings.json"))

    def list_closed(self, *paths: str) -> None:
        (self.target / before_tool.LIST).write_text("".join(f"{path}\n" for path in paths), encoding="utf-8")
        for path in paths:
            (self.target / path).parent.mkdir(parents=True, exist_ok=True)
            (self.target / path).write_text("token: fake\n", encoding="utf-8")

    def test_a_tree_with_no_list_carries_no_call_before_its_tools_and_passes_its_check(self) -> None:
        status, report = self.run_harness("--install")

        self.assertEqual(0, status, report)
        self.assertNotIn("PreToolUse", self.held()["hooks"])
        self.assertNotIn("permissions", self.held())
        self.assertTrue(self.run_harness("--check")[1]["gates"]["ref"]["passed"])

    def test_once_the_tree_lists_a_file_an_update_wires_the_call_and_the_hosts_rule(self) -> None:
        self.run_harness("--install")
        self.list_closed(CLOSED)

        status, report = self.run_harness("--update")

        self.assertEqual(0, status, report)
        self.assertEqual([BEFORE_A_TOOL], self.held()["hooks"]["PreToolUse"])
        self.assertEqual([before_tool.deny_rule(CLOSED)], self.held()["permissions"]["deny"])
        self.assertEqual(FIXTURE_WIRING[".claude/settings.json"]["hooks"]["SessionStart"], self.held()["hooks"]["SessionStart"])
        self.assertTrue(self.run_harness("--check")[1]["gates"]["ref"]["passed"])

    def test_a_list_written_since_the_last_update_fails_the_check_naming_the_host_file(self) -> None:
        self.run_harness("--install")
        self.list_closed(CLOSED)

        gate = self.run_harness("--check")[1]["gates"]["ref"]

        self.assertFalse(gate["passed"])
        self.assertIn(".claude/settings.json", gate["differs"])

    def test_a_line_added_to_the_list_fails_the_check_until_an_update_writes_its_rule(self) -> None:
        self.run_harness("--install")
        self.list_closed(CLOSED)
        self.run_harness("--update")
        self.list_closed(CLOSED, "deploy/keys.json")

        self.assertFalse(self.run_harness("--check")[1]["gates"]["ref"]["passed"])
        self.run_harness("--update")

        self.assertEqual(
            [before_tool.deny_rule(CLOSED), before_tool.deny_rule("deploy/keys.json")], self.held()["permissions"]["deny"]
        )
        self.assertTrue(self.run_harness("--check")[1]["gates"]["ref"]["passed"])

    def wired_under_the_former_name(self, lines: bytes = f"{CLOSED}\n".encode()) -> None:
        """A recipient as one came to be before the list was renamed: its list wired by an update,
        the file standing under the name it had."""
        self.run_harness("--install")
        self.list_closed(CLOSED)
        self.run_harness("--update")
        (self.target / before_tool.LIST).unlink()
        (self.target / before_tool.FORMER).write_bytes(lines)

    def test_a_list_under_its_former_name_is_carried_by_the_update_with_its_wiring(self) -> None:
        lines = f"{CLOSED}\r\n# a line of the project's own\n".encode()
        self.wired_under_the_former_name(lines)
        wiring = self.target_text(".claude/settings.json")

        status, report = self.run_harness("--update")

        self.assertEqual(0, status, report)
        self.assertFalse((self.target / before_tool.FORMER).exists())
        self.assertEqual(lines, (self.target / before_tool.LIST).read_bytes())
        self.assertEqual(wiring, self.target_text(".claude/settings.json"))
        said = [note for note in report["notes"] if before_tool.FORMER in note]
        self.assertEqual(1, len(said), report["notes"])
        self.assertIn(before_tool.LIST, said[0])
        self.assertTrue(self.run_harness("--check")[1]["gates"]["ref"]["passed"])

    def test_a_write_that_stops_partway_leaves_the_list_read_under_both_names_and_the_next_run_finishes(self) -> None:
        self.wired_under_the_former_name()

        with mock.patch.object(harness, "_write", side_effect=harness.Refused("copy: a file could not be written")):
            status, _ = self.run_harness("--update")

        self.assertEqual(1, status)
        self.assertEqual([CLOSED], before_tool.listed(self.target))
        self.assertEqual([CLOSED], before_tool.listed(self.target, before_tool.FORMER))

        status, report = self.run_harness("--update")

        self.assertEqual(0, status, report)
        self.assertFalse((self.target / before_tool.FORMER).exists())
        self.assertEqual([CLOSED], before_tool.listed(self.target))

    def test_a_list_the_platform_will_not_let_it_carry_is_refused_with_nothing_changed(self) -> None:
        self.wired_under_the_former_name()
        before = self.target_snapshot()

        with mock.patch.object(harness.shutil, "copyfile", side_effect=PermissionError("held by another process")):
            status, report = self.run_harness("--update")

        self.assertEqual(1, status)
        self.assertEqual(1, len(report["refusals"]), report)
        self.assertIn(before_tool.FORMER, report["refusals"][0])
        self.assertEqual(before, self.target_snapshot())

    def other_lines_under_each_name(self) -> dict[str, bytes]:
        (self.target / before_tool.LIST).write_text(f"{CLOSED}\n", encoding="utf-8")
        (self.target / before_tool.FORMER).write_text("deploy/keys.json\n", encoding="utf-8")
        return self.target_snapshot()

    def assertRefusedOverBothNames(self, mode: str, before: dict[str, bytes]) -> None:
        status, report = self.run_harness(mode)

        self.assertEqual(1, status)
        self.assertEqual(1, len(report["refusals"]), report)
        self.assertIn(before_tool.FORMER, report["refusals"][0])
        self.assertIn(before_tool.LIST, report["refusals"][0])
        self.assertEqual(before, self.target_snapshot())

    def test_an_update_of_a_tree_holding_other_lines_under_each_name_is_refused_with_nothing_changed(self) -> None:
        self.run_harness("--install")

        self.assertRefusedOverBothNames("--update", self.other_lines_under_each_name())

    def test_an_install_into_a_tree_holding_other_lines_under_each_name_is_refused_with_nothing_changed(self) -> None:
        self.assertRefusedOverBothNames("--install", self.other_lines_under_each_name())

    def test_a_check_names_a_list_left_under_its_former_name_and_fails(self) -> None:
        self.wired_under_the_former_name()

        report = self.run_harness("--check")[1]

        said = [note for note in report["notes"] if before_tool.FORMER in note]
        self.assertEqual(1, len(said), report["notes"])
        self.assertIn("--update", said[0])
        self.assertFalse(report["gates"]["ref"]["passed"])

    def test_a_check_names_a_list_standing_under_both_names_with_other_lines(self) -> None:
        self.run_harness("--install")
        self.list_closed(CLOSED)
        self.run_harness("--update")
        (self.target / before_tool.FORMER).write_text("deploy/keys.json\n", encoding="utf-8")

        report = self.run_harness("--check")[1]

        said = [note for note in report["notes"] if before_tool.FORMER in note]
        self.assertEqual(1, len(said), report["notes"])
        self.assertIn(before_tool.LIST, said[0])

    def test_an_install_into_a_tree_that_already_holds_a_file_under_the_lists_name_is_refused_unread(self) -> None:
        (self.target / before_tool.LIST).write_text("API_KEY=not-a-path\n", encoding="utf-8")
        before = self.target_snapshot()

        status, report = self.run_harness("--install")

        self.assertEqual(1, status)
        self.assertEqual(1, len(report["refusals"]), report)
        self.assertIn(before_tool.LIST, report["refusals"][0])
        self.assertNotIn("API_KEY", json.dumps(report))
        self.assertEqual(before, self.target_snapshot())

    def git_ignoring_the_list(self):
        """Git as the fixture answers it, save that its rules ignore the list's name."""
        def said(target: Path, *arguments: str) -> subprocess.CompletedProcess:
            if arguments == ("check-ignore", "-q", "--", before_tool.LIST):
                return subprocess.CompletedProcess(arguments, 0, "", "")
            return plain_target_git(target, *arguments)

        return mock.patch.object(harness, "_git_said", said)

    def test_a_list_the_trees_git_rules_ignore_fails_the_check_and_is_said(self) -> None:
        self.run_harness("--install")
        self.list_closed(CLOSED)
        self.run_harness("--update")

        with self.git_ignoring_the_list():
            status, report = self.run_harness("--check")

        self.assertEqual(1, status)
        self.assertFalse(report["gates"]["list"]["passed"])
        self.assertFalse(report["arrived"])
        said = [note for note in report["notes"] if "ignore" in note]
        self.assertEqual(1, len(said), report["notes"])
        self.assertIn(before_tool.LIST, said[0])

    def test_a_list_git_keeps_passes_its_gate_and_a_tree_with_no_list_has_none(self) -> None:
        self.run_harness("--install")

        self.assertNotIn("list", self.run_harness("--check")[1]["gates"])
        self.list_closed(CLOSED)
        status, report = self.run_harness("--update")

        self.assertEqual(0, status, report)
        self.assertTrue(report["gates"]["list"]["passed"])

    def test_a_list_carried_to_a_name_git_ignores_is_carried_and_the_run_does_not_arrive(self) -> None:
        self.wired_under_the_former_name()

        with self.git_ignoring_the_list():
            status, report = self.run_harness("--update")

        self.assertEqual(1, status)
        self.assertEqual([CLOSED], before_tool.listed(self.target))
        self.assertFalse(report["gates"]["list"]["passed"])

    def test_a_check_says_so_where_the_call_is_wired_and_no_list_stands(self) -> None:
        self.run_harness("--install")
        self.list_closed(CLOSED)
        self.run_harness("--update")
        (self.target / before_tool.LIST).unlink()

        report = self.run_harness("--check")[1]

        said = [note for note in report["notes"] if before_tool.LIST in note]
        self.assertEqual(1, len(said), report["notes"])
        self.assertIn("--update", said[0])
        self.assertFalse(report["gates"]["ref"]["passed"])

    def test_a_git_that_cannot_answer_of_the_list_is_said_and_fails_nothing(self) -> None:
        self.run_harness("--install")
        self.list_closed(CLOSED)
        self.run_harness("--update")

        def said(target: Path, *arguments: str) -> subprocess.CompletedProcess:
            if arguments[:1] == ("check-ignore",):
                return subprocess.CompletedProcess(arguments, 128, "", "fatal: index file corrupt")
            return plain_target_git(target, *arguments)

        with mock.patch.object(harness, "_git_said", said):
            status, report = self.run_harness("--check")

        self.assertEqual(0, status, report)
        self.assertTrue(report["gates"]["list"]["passed"])
        self.assertEqual(1, len([note for note in report["notes"] if "could not say" in note]), report["notes"])

    def test_a_former_list_changed_while_the_run_wrote_is_left_and_named(self) -> None:
        self.wired_under_the_former_name()
        writes = harness._write

        def writing(target: Path, *rest: object) -> None:
            writes(target, *rest)
            (target / before_tool.FORMER).write_text(f"{CLOSED}\ndeploy/keys.json\n", encoding="utf-8")

        with mock.patch.object(harness, "_write", writing):
            report = self.run_harness("--update")[1]

        self.assertEqual([CLOSED, "deploy/keys.json"], before_tool.listed(self.target, before_tool.FORMER))
        self.assertEqual(1, len([note for note in report["notes"] if before_tool.FORMER in note]), report["notes"])

    @proves_a_process
    def test_git_itself_says_whether_its_rules_ignore_the_list(self) -> None:
        self.assertFalse(harness._ignored_by_git(self.target, before_tool.LIST))
        (self.target / ".gitignore").write_text("*secrets*\n", encoding="utf-8")

        self.assertTrue(harness._ignored_by_git(self.target, before_tool.LIST))

    def test_the_projects_own_permissions_stay_beside_cores_rules(self) -> None:
        theirs = {"permissions": {"allow": ["Bash(ls)"], "deny": ["Read(~/.ssh/**)"]}}
        (self.target / ".claude").mkdir()
        (self.target / ".claude/settings.json").write_text(json.dumps(theirs), encoding="utf-8")
        self.run_harness("--install")
        self.list_closed(CLOSED)

        self.run_harness("--update")

        self.assertEqual(["Bash(ls)"], self.held()["permissions"]["allow"])
        self.assertEqual(["Read(~/.ssh/**)", before_tool.deny_rule(CLOSED)], self.held()["permissions"]["deny"])

    def test_once_the_list_is_gone_an_update_takes_the_call_out_and_leaves_the_rule(self) -> None:
        self.run_harness("--install")
        self.list_closed(CLOSED)
        self.run_harness("--update")
        (self.target / before_tool.LIST).unlink()

        self.assertFalse(self.run_harness("--check")[1]["gates"]["ref"]["passed"])
        status, report = self.run_harness("--update")

        self.assertEqual(0, status, report)
        self.assertEqual([], self.held()["hooks"]["PreToolUse"])
        self.assertEqual([before_tool.deny_rule(CLOSED)], self.held()["permissions"]["deny"])
        self.assertTrue(self.run_harness("--check")[1]["gates"]["ref"]["passed"])

    def test_with_no_earlier_ref_to_read_the_call_is_still_taken_out_where_no_list_stands(self) -> None:
        wired = json.dumps({"hooks": {"PreToolUse": [BEFORE_A_TOOL]}})
        (self.target / ".claude").mkdir()
        (self.target / ".claude/settings.json").write_text(wired, encoding="utf-8")
        shipment = harness.Shipment(None, {f"{harness.OWN_HOOKS}.claude/settings.json": wired})

        plan = harness._wiring_plan(self.target, shipment, None)

        self.assertEqual([], json.loads(plan[".claude/settings.json"])["hooks"]["PreToolUse"])

    def test_the_report_says_what_the_refusal_does_not_hold_only_where_a_list_stands(self) -> None:
        _, bare = self.run_harness("--install")
        self.list_closed(CLOSED)
        (self.target / before_tool.LIST).write_text(f"{CLOSED}\ngone/away.env\n", encoding="utf-8")
        _, listed = self.run_harness("--update")
        (self.target / before_tool.LIST).write_text(f"{CLOSED}\n", encoding="utf-8")
        _, shrunk = self.run_harness("--update")

        said = [note for note in listed["notes"] if before_tool.LIST in note]
        self.assertEqual([], [note for note in bare["notes"] if before_tool.LIST in note])
        self.assertTrue(any("Not held" in note for note in said), listed["notes"])
        self.assertTrue(any("gone/away.env" in note and "no file" in note for note in said), listed["notes"])
        self.assertTrue(
            any(before_tool.deny_rule("gone/away.env") in note for note in shrunk["notes"]), shrunk["notes"]
        )

    def test_the_last_line_gone_from_the_list_its_rule_is_still_named_and_nothing_else_said(self) -> None:
        self.run_harness("--install")
        self.list_closed(CLOSED)
        self.run_harness("--update")
        (self.target / before_tool.LIST).write_text("", encoding="utf-8")

        _, emptied = self.run_harness("--update")

        said = [note for note in emptied["notes"] if before_tool.LIST in note]
        self.assertTrue(any(before_tool.deny_rule(CLOSED) in note for note in said), emptied["notes"])
        self.assertFalse(any("Not held" in note for note in said), emptied["notes"])

    def test_a_tree_that_keeps_no_list_is_told_nothing_of_a_rule_of_its_own_in_cores_form(self) -> None:
        theirs = {"permissions": {"deny": ["Read(/private/notes.md)"]}}
        (self.target / ".claude").mkdir()
        (self.target / ".claude/settings.json").write_text(json.dumps(theirs), encoding="utf-8")

        _, report = self.run_harness("--install")

        self.assertEqual([], [note for note in report["notes"] if before_tool.LIST in note])


class TheOriginKeepsNoList(unittest.TestCase):
    """A tree that lists no file closed to agents carries no call of core's before a tool, the
    origin among them: every session there would pay for it. Read in whatever tree this runs, so
    a recipient's own call before a tool is its own and no finding."""

    def test_its_host_file_wires_no_call_of_core_s_before_a_tool(self) -> None:
        tree = SCRIPTS.parents[2]
        if (tree / before_tool.LIST).exists():
            self.skipTest("a tree that lists files closed to agents wires the call on purpose")

        hooks = json.loads((tree / before_tool.HOST_FILE).read_text(encoding="utf-8"))["hooks"]
        commands = [hook.get("command", "") for entry in hooks.get("PreToolUse", []) for hook in entry.get("hooks", [])]

        self.assertEqual([], [command for command in commands if command.endswith(before_tool.ENTRY_ENDS)])

    def test_the_entry_its_shelf_ships_is_the_one_the_starts_line_looks_for(self) -> None:
        shelf = SCRIPTS.parents[2] / harness.OWN_HOOKS / before_tool.HOST_FILE
        entries = json.loads(shelf.read_text(encoding="utf-8"))["hooks"]["PreToolUse"]

        self.assertEqual(1, len(entries))
        self.assertTrue(entries[0]["hooks"][0]["command"].endswith(before_tool.ENTRY_ENDS))


def origins_core() -> dict[str, bytes]:
    """What the origin would ship from its working tree, each file as a commit would hold it: a
    file Git checks out with the platform's line ending is read back with the commit's."""
    origin = SCRIPTS.parents[2]
    listed = subprocess.run(
        ["git", "ls-files", "--eol", "--", harness.CORE.rstrip("/"), harness.ENTRY_FILE, harness.HOST_STUB,
         harness.LICENSE, harness.FRONT_PAGE],
        cwd=origin, capture_output=True, encoding="utf-8", check=True,
    ).stdout
    files = {}
    for line in listed.splitlines():
        endings, name = line.split("\t", 1)
        held = (origin / name).read_bytes()
        files[name] = held.replace(b"\r\n", b"\n") if "i/lf" in endings and "w/crlf" in endings else held
    return files


class TheOriginsCoreInAnEmptyTree(TwoTrees):
    """The origin's core as its working tree holds it, installed into an empty tree — a recipient
    the way one comes to be. The fixture's small core cannot show a part, a cite or a block of the
    real one that resolves only where the origin's own records stand."""

    def setUp(self) -> None:
        if harness.announced(SCRIPTS.parents[2]):
            self.skipTest("a recipient holds a copy, gated when it arrived; the origin's core is not its to ship")
        # Read before the fixture forbids a process: Git alone knows which files the origin tracks.
        self.core = origins_core()
        super().setUp()

    def seed_source(self) -> None:
        for name, held in self.core.items():
            (self.source / name).parent.mkdir(parents=True, exist_ok=True)
            (self.source / name).write_bytes(held)
        self.commit("the origin's core")

    def test_the_first_install_arrives_with_every_gate_passed(self) -> None:
        # The local file is seeded empty, so the two mechanisms relying on it find it standing.
        status, report = self.run_harness("--install")

        self.assertEqual({}, {name: gate for name, gate in report["gates"].items() if not gate["passed"]})
        self.assertTrue(report["arrived"], report)
        self.assertEqual(0, status)

    def test_it_arrives_once_the_local_file_is_written_with_every_gate_passed(self) -> None:
        self.run_harness("--install")
        self.write_the_local_file()

        status, report = self.run_harness("--update")

        self.assertEqual({}, {name: gate for name, gate in report["gates"].items() if not gate["passed"]})
        self.assertTrue(report["arrived"], report)
        self.assertEqual(0, status)

    def test_a_list_written_there_is_held_by_the_shelf_the_origin_ships(self) -> None:
        self.run_harness("--install")
        self.write_the_local_file()
        (self.target / before_tool.LIST).write_text("config/secrets.yml\n", encoding="utf-8")

        status, report = self.run_harness("--update")

        self.assertEqual(0, status, report)
        self.assertEqual("", before_tool._unheld(self.target, before_tool.listed(self.target)))

    def write_the_local_file(self) -> None:
        (self.target / "local.rules.md").write_text(
            "# local — this project's rules\n\n| target | anchor |\n|---|---|\n| `AGENTS.md` | `## Project-local` |\n\n"
            "## L1 — ours\n\n- **target** `AGENTS.md`\n- **authority** the user, 2026-09-21\n\n<rule>\nOur answer.\n</rule>\n",
            encoding="utf-8",
        )


class TheOriginsOwnHostFiles(unittest.TestCase):
    """The origin never installs into itself, so nothing merges its host files: this holds them to
    what its shelf ships, the way a check holds a recipient's."""

    def test_hold_every_entry_the_shelf_wires(self) -> None:
        origin = SCRIPTS.parents[2]
        shelves = sorted((origin / questions.HOOKS).rglob("*.json"))

        self.assertEqual(3, len(shelves))
        for shelf in shelves:
            host_file = shelf.relative_to(origin / questions.HOOKS).as_posix()
            with self.subTest(host_file=host_file):
                held = (origin / host_file).read_text(encoding="utf-8")
                self.assertTrue(harness.holds_wiring(held, shelf.read_text(encoding="utf-8")))


class TheOriginsFrontPage(unittest.TestCase):
    """The front page ships as written and lands beside the harness skill, where a path written
    from the origin's root resolves to nothing: every link it holds is a whole address. Read
    where this tree holds the page — at the origin its root, in a recipient beside the skill."""

    def test_names_nothing_by_a_path_from_the_origin_s_root(self) -> None:
        tree = SCRIPTS.parents[2]
        page = tree / (INSTALLED_FRONT_PAGE if harness.announced(tree) else "README.md")
        if not page.is_file():
            self.skipTest("a recipient from a ref that shipped no front page holds none")
        seen = harness.without_code(page.read_text(encoding="utf-8"))

        by_path = [to for to in re.findall(r"\]\(([^)\s]+)", seen) if "://" not in to and not to.startswith("#")]

        self.assertEqual([], by_path)


class TheCommandLine(unittest.TestCase):
    def run_main(self, *operands: str) -> int:
        with contextlib.redirect_stdout(io.StringIO()):
            return harness.main(list(operands))

    def test_no_mode_two_modes_or_no_target_is_usage(self) -> None:
        self.assertEqual(2, self.run_main("x"))
        self.assertEqual(2, self.run_main("x", "--install", "--check"))
        self.assertEqual(2, self.run_main("--install"))

    def test_overwrite_belongs_to_update_and_at_never_to_check(self) -> None:
        self.assertEqual(2, self.run_main("x", "--install", "--overwrite"))
        self.assertEqual(2, self.run_main("x", "--check", "--at", "v1"))

    def test_links_takes_no_source_no_ref_and_no_overwrite(self) -> None:
        self.assertEqual(2, self.run_main("x", "--links", "--from", "y"))
        self.assertEqual(2, self.run_main("x", "--links", "--at", "v1"))
        self.assertEqual(2, self.run_main("x", "--links", "--overwrite"))


class TheLinkStep(TwoTrees):
    """`--links` in a tree that holds core: the per-clone step, with no source and no network."""

    def run_links(self) -> tuple[int, dict]:
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            status = harness.main([str(self.target), "--links"])
        return status, json.loads(said.getvalue())

    def recorded(self) -> str:
        return (self.target / ".git" / harness.INTERPRETER_RECORD).read_text(encoding="utf-8").strip()

    def test_records_the_interpreter_running_it_in_the_clones_git_directory(self) -> None:
        self.run_harness("--install")
        (self.target / ".git" / harness.INTERPRETER_RECORD).unlink()

        _, report = self.run_links()

        self.assertEqual(sys.executable, self.recorded())
        self.assertEqual("written", report["interpreter"]["state"])

    def test_an_install_records_it_too(self) -> None:
        self.run_harness("--install")

        self.assertEqual(sys.executable, self.recorded())

    def test_a_record_naming_an_interpreter_that_exists_is_left(self) -> None:
        self.run_harness("--install")
        another = shutil.which("git")
        (self.target / ".git" / harness.INTERPRETER_RECORD).write_text(f"{another}\n", encoding="utf-8")

        _, report = self.run_links()

        self.assertEqual(another, self.recorded())
        self.assertEqual("kept", report["interpreter"]["state"])

    def test_a_record_naming_a_missing_path_is_rewritten(self) -> None:
        self.run_harness("--install")
        (self.target / ".git" / harness.INTERPRETER_RECORD).write_text("C:/gone/python.exe\n", encoding="utf-8")

        _, report = self.run_links()

        self.assertEqual(sys.executable, self.recorded())
        self.assertEqual("written", report["interpreter"]["state"])

    def test_a_tree_without_core_is_refused_before_anything_is_written(self) -> None:
        before = self.target_snapshot()

        status, report = self.run_links()

        self.assertEqual(1, status)
        self.assertEqual(1, len(report["refusals"]), report)
        self.assertIn("links:", report["refusals"][0])
        self.assertIn("--install first", report["refusals"][0])
        self.assertEqual(before, self.target_snapshot())

    def test_opens_no_source_and_reports_the_links_without_a_verdict(self) -> None:
        self.run_harness("--install")

        def never(repository: str) -> None:
            raise AssertionError(f"--links opened a source: {repository}")

        self._patch(harness, "Source", never)

        status, report = self.run_links()

        self.assertNotIn("arrived", report)
        self.assertNotIn("gates", report)
        self.assertNotIn("ref", report)
        self.assertEqual("links", report["mode"])
        if platform_makes_symlinks():
            self.assertEqual(0, status)
            self.assertEqual(["kept", "kept"], [link["state"] for link in report["links"]])
            self.assertEqual({".claude/skills": True, ".cursor/skills": True}, report["links_resolve"])
        else:
            self.assertEqual(1, status)
            self.assertEqual(["pending", "pending"], [link["state"] for link in report["links"]])
            self.assertEqual(2, len(report["pending"]))
            self.assertIn("mklink /D" if os.name == "nt" else "ln -s", report["pending"][0])

    def test_the_pending_note_sends_the_person_to_the_step_and_nothing_names_core_symlinks(self) -> None:
        _, report = self.run_harness("--install")

        self.assertFalse(any("core.symlinks" in note for note in report["notes"]), report["notes"])
        if not platform_makes_symlinks():
            self.assertTrue(any("--links" in note for note in report["notes"]), report["notes"])
            self.assertFalse(any("--check" in note for note in report["notes"]), report["notes"])

    @proves_a_process
    def test_whatever_plans_a_link_names_it_in_the_clones_exclude_file_once(self) -> None:
        self.run_harness("--install")
        _, report = self.run_links()

        self.assertEqual(list(harness.LINKS), report["excluded"])
        for link in harness.LINKS:
            ignored = subprocess.run(["git", "-C", str(self.target), "check-ignore", "-q", link], capture_output=True)
            self.assertEqual(0, ignored.returncode, link)
        exclude = (self.target / ".git" / "info" / "exclude").read_text(encoding="utf-8")
        for link in harness.LINKS:
            self.assertEqual(1, exclude.splitlines().count(link), exclude)

    def test_a_pending_link_is_excluded_before_it_exists(self) -> None:
        def refuse(*arguments: object, **options: object) -> None:
            raise OSError("a required privilege is not held")

        self._patch(os, "symlink", refuse)

        _, report = self.run_harness("--install")

        self.assertEqual(["pending", "pending"], [link["state"] for link in report["links"]])
        self.assertEqual(list(harness.LINKS), report["excluded"])

    def start_line(self) -> str:
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            status = harness.main([str(self.target), "--links", "--line"])
        self.assertEqual(0, status, "a start's link step never fails the hook")
        return said.getvalue().strip()

    def test_at_a_start_missing_links_are_made_and_said_and_nothing_of_the_clones_is_written(self) -> None:
        self.run_harness("--install")
        for link in harness.LINKS:
            if (self.target / link).is_symlink():
                harness._remove_link(self.target / link)
        (self.target / ".git" / harness.INTERPRETER_RECORD).unlink()
        hook = self.target / ".git" / "hooks" / "pre-push"
        hook_before = hook.read_bytes() if hook.is_file() else None

        line = self.start_line()

        if platform_makes_symlinks():
            self.assertEqual("The skills are linked now and load from this worktree's next session.", line)
            self.assertTrue(all((self.target / link).is_symlink() for link in harness.LINKS))
        else:
            self.assertTrue(line.startswith("This worktree's skills are not linked; run once, "), line)
        self.assertFalse((self.target / ".git" / harness.INTERPRETER_RECORD).exists())
        self.assertEqual(hook_before, hook.read_bytes() if hook.is_file() else None, "the clone's hook is --links' alone")

    def test_at_a_start_links_that_stand_say_nothing(self) -> None:
        self.run_harness("--install")
        if not platform_makes_symlinks():
            self.skipTest("this platform makes no symlinks, so none stands")

        self.assertEqual("", self.start_line())

    def test_at_a_start_a_link_the_platform_refuses_names_the_command(self) -> None:
        self.run_harness("--install")
        for link in harness.LINKS:
            if (self.target / link).is_symlink():
                harness._remove_link(self.target / link)

        def refuse(*arguments: object, **options: object) -> None:
            raise OSError("a required privilege is not held")

        self._patch(os, "symlink", refuse)

        line = self.start_line()

        self.assertTrue(line.startswith("This worktree's skills are not linked; run once, "), line)
        self.assertIn("mklink /D" if os.name == "nt" else "ln -s", line)
        commands = line.split(": ", 1)[1]
        self.assertEqual(len(harness.LINKS), len(commands.split(" & " if os.name == "nt" else " && ")),
                         "pasted whole, the line runs in the platform's shell")

    def test_a_fresh_clone_of_a_recipient_gets_its_links_from_the_step(self) -> None:
        self.run_harness("--install")
        for link in harness.LINKS:
            path = self.target / link
            if path.is_symlink():
                harness._remove_link(path)
        self.assertFalse(any((self.target / link).is_symlink() for link in harness.LINKS))

        status, report = self.run_links()

        if platform_makes_symlinks():
            self.assertEqual(["made", "made"], [link["state"] for link in report["links"]])
            self.assertTrue(all(report["links_resolve"].values()))
        else:
            self.assertEqual(["pending", "pending"], [link["state"] for link in report["links"]])



# A check as the copy holds it: it reads the record named, and finds it broken when its text says so.
JUDGING_CHECK = (
    "import json, sys\nfrom pathlib import Path\n"
    "broken = [str(p.as_posix()) for p in Path('docs').rglob('*.md') if 'broken' in p.read_text(encoding='utf-8')]\n"
    "print(json.dumps({'diagnostics': [{'record': name, 'line': 1, 'problem': 'broken here'} for name in broken]}, ensure_ascii=False))\n"
    "sys.exit(1 if broken else 0)\n"
)
CLEAN_CHECK = "import json\nprint(json.dumps({'diagnostics': []}))\n"


class ThePushCheck(RepositoryCase):
    """A push checked in a copy of what it sends: the mode, given the ref lines Git hands a
    `pre-push` hook."""

    proves_a_process = True

    def setUp(self) -> None:
        super().setUp()
        for name in harness.PUSH_CHECKS:
            self.write(f".agents/scripts/gw/{name}.py", CLEAN_CHECK)
        self.write(".agents/scripts/gw/tickets.py", JUDGING_CHECK)
        self.write("docs/tickets/one.md", "# One\n")
        self.commit("first")
        self.remote = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.remote, False, harness._writable_then_retry)
        subprocess.run(["git", "init", "-q", "--bare", str(self.remote)], check=True)
        self.git("remote", "add", "origin", str(self.remote))
        self.git("push", "-q", "origin", "HEAD:refs/heads/main")
        self.pushed = self.git("rev-parse", "HEAD").strip()

    def refs(self, local: str | None = None, remote: str | None = None) -> str:
        local = local or self.git("rev-parse", "HEAD").strip()
        return f"refs/heads/main {local} refs/heads/main {remote or self.pushed}\n"

    def pushing(self, ref_lines: str) -> tuple[int, str]:
        said = io.StringIO()
        with mock.patch.object(sys, "stdin", io.StringIO(ref_lines)), contextlib.redirect_stdout(said):
            status = harness.main([str(self.root), "--pre-push", "origin"])
        return status, said.getvalue()

    def copies(self) -> list[Path]:
        return [path for path in Path(tempfile.gettempdir()).glob(f"{harness.COPY_MARK}{os.getpid()}-*")]

    def test_a_record_broken_in_the_pushed_commit_refuses_and_names_its_file_and_line(self) -> None:
        self.write("docs/tickets/one.md", "# One, broken\n")
        self.commit("break")

        status, said = self.pushing(self.refs())

        self.assertEqual(1, status, said)
        self.assertIn("tickets: docs/tickets/one.md:1: broken here", said)
        self.assertEqual([], self.copies())

    def test_what_is_judged_is_the_commit_not_the_working_tree(self) -> None:
        self.write("docs/tickets/one.md", "# One, broken\n")
        self.commit("break")
        self.write("docs/tickets/one.md", "# One, mended on disk only\n")
        self.assertEqual(1, self.pushing(self.refs())[0])

        self.write("docs/tickets/one.md", "# One\n")
        self.commit("mend")
        self.write("docs/tickets/two.md", "# Two, broken by another session, unstaged\n")
        self.assertEqual((0, ""), self.pushing(self.refs()))

    def test_a_push_of_code_alone_or_of_nothing_wakes_no_check(self) -> None:
        self.write(".agents/scripts/gw/tickets.py", "raise SystemExit('should not have run')\n")
        self.git("add", "-A")
        self.git("commit", "-qm", "a check that would fail", "--no-verify")
        self.git("push", "-q", "origin", "HEAD:refs/heads/main")
        self.pushed = self.git("rev-parse", "HEAD").strip()
        self.write("code.py", "pass\n")
        self.commit("code")

        self.assertEqual((0, ""), self.pushing(self.refs()))
        self.assertEqual((0, ""), self.pushing(""))
        zero = "0" * 40
        self.assertEqual((0, ""), self.pushing(f"(delete) {zero} refs/heads/main {self.pushed}\n"))

    def test_a_force_push_back_to_an_older_tree_is_listed_by_what_it_changes(self) -> None:
        self.write("docs/tickets/one.md", "# One, broken\n")
        self.commit("break")
        broken = self.git("rev-parse", "HEAD").strip()
        self.write("docs/tickets/one.md", "# One\n")
        self.commit("mend")
        mended = self.git("rev-parse", "HEAD").strip()
        self.git("reset", "-q", "--hard", broken)
        self.write("code.py", "pass\n")
        self.commit("code on the broken tree")

        status, said = self.pushing(self.refs(remote=mended))

        self.assertEqual(1, status, said)

    def test_a_failure_only_in_skipped_and_an_unreadable_check_refuse(self) -> None:
        self.write("docs/tickets/one.md", "# One, touched\n")
        self.commit("touch")
        self.write(".agents/scripts/gw/edges.py",
                   "import json, sys\nprint(json.dumps({'diagnostics': [], 'skipped': [{'record': 'docs/edge/x.md', 'why': 'not UTF-8'}]}))\nsys.exit(1)\n")
        self.write(".agents/scripts/gw/maintain.py", "import sys\nprint('no report at all')\nsys.exit(3)\n")
        self.write(".agents/scripts/gw/inject_rules.py",
                   "import json, sys\nprint(json.dumps({'diagnostics': ['ticket: drifted block in AGENTS.md']}))\nsys.exit(1)\n")
        self.commit("checks that fail three ways")

        status, said = self.pushing(self.refs())

        self.assertEqual(1, status, said)
        self.assertIn("edges: docs/edge/x.md: not UTF-8", said)
        self.assertIn("maintain failed", said)
        self.assertIn("no report at all", said)
        self.assertIn("inject_rules: ticket: drifted block in AGENTS.md", said)
        self.assertNotIn("Traceback", said)

    def test_a_check_past_its_limit_refuses_and_leaves_no_copy(self) -> None:
        self.write(".agents/scripts/gw/edges.py", "import time\ntime.sleep(30)\n")
        self.commit("a hanging check")

        with mock.patch.object(harness, "CHECK_LIMIT", 1.0):
            status, said = self.pushing(self.refs())

        self.assertEqual(1, status, said)
        self.assertIn("edges did not finish in 1 s", said)
        self.assertEqual([], self.copies())

    def test_every_check_starts_before_any_is_read(self) -> None:
        meeting = (
            "import json, os, sys, time\nfrom pathlib import Path\n"
            "here = Path(os.environ['GW_TEST_MEETING'])\n"
            "(here / Path(__file__).stem).touch()\n"
            "deadline = time.monotonic() + 20\n"
            f"while len(list(here.iterdir())) < {len(harness.PUSH_CHECKS)}:\n"
            "    if time.monotonic() > deadline: sys.exit('ran one after another')\n"
            "    time.sleep(0.02)\n"
            "print(json.dumps({'diagnostics': []}))\n"
        )
        for name in harness.PUSH_CHECKS:
            self.write(f".agents/scripts/gw/{name}.py", meeting)
        self.commit("checks that meet")
        meeting_place = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, meeting_place, True)

        with mock.patch.dict(os.environ, {"GW_TEST_MEETING": meeting_place}):
            self.assertEqual((0, ""), self.pushing(self.refs()))

    def test_a_commit_without_core_has_nothing_to_check_and_a_core_lacking_a_check_runs_the_rest(self) -> None:
        self.git("rm", "-q", "-r", "--", ".agents/scripts/gw")
        self.write("docs/tickets/one.md", "# One, broken but core is gone\n")
        self.commit("no core")
        status, said = self.pushing(self.refs())
        self.assertEqual(0, status, said)
        self.assertIn("nothing to check", said)

        self.git("reset", "-q", "--hard", self.pushed)
        self.git("rm", "-q", "--", ".agents/scripts/gw/sessions.py")
        self.write("docs/tickets/one.md", "# One, broken\n")
        self.commit("an older core")
        status, said = self.pushing(self.refs())
        self.assertEqual(1, status, said)
        self.assertIn("has no sessions", said)

    def test_an_abandoned_copy_is_swept_and_a_live_one_kept(self) -> None:
        dead = Path(tempfile.gettempdir()) / f"{harness.COPY_MARK}999999-1-abcdef"
        live = Path(tempfile.gettempdir()) / f"{harness.COPY_MARK}{os.getpid()}-{int(time.time())}-fedcba"
        for folder in (dead, live):
            folder.mkdir()
            self.addCleanup(shutil.rmtree, folder, True)

        harness._sweep_abandoned_copies(self.root)

        self.assertFalse(dead.exists())
        self.assertTrue(live.exists())

    def test_a_commit_hooks_index_file_does_not_take_the_copys_index(self) -> None:
        self.write("docs/tickets/one.md", "# One, broken\n")
        self.commit("break")
        foreign = self.root / ".git" / "foreign-index"

        with mock.patch.dict(os.environ, {"GIT_INDEX_FILE": str(foreign)}):
            status, said = self.pushing(self.refs())

        self.assertEqual(1, status, said)
        self.assertIn("docs/tickets/one.md", said)
        self.assertFalse(foreign.exists())

    def test_a_finding_in_a_cyrillic_path_prints_through_a_pipe(self) -> None:
        self.write("docs/tickets/вопрос.md", "# Вопрос, broken\n")
        self.commit("break, in Cyrillic")
        harness_script = SCRIPTS / "harness.py"

        done = subprocess.run(
            [sys.executable, str(harness_script), str(self.root), "--pre-push", "origin"],
            input=self.refs(), capture_output=True, encoding="utf-8",
            env={key: value for key, value in os.environ.items() if key != "PYTHONUTF8"},
        )

        self.assertEqual(1, done.returncode, done.stderr)
        self.assertIn("docs/tickets/вопрос.md", done.stdout)

    def test_a_grandchild_holding_a_file_open_leaves_no_copy(self) -> None:
        self.write(".agents/scripts/gw/edges.py", (
            "import json, subprocess, sys\n"
            "subprocess.Popen([sys.executable, '-c', 'import time; f = open(\"AGENTS.md\", \"w\"); time.sleep(30)'])\n"
            "print(json.dumps({'diagnostics': []}))\n"
        ))
        self.write("AGENTS.md", "# Entry\n")
        self.write("docs/tickets/one.md", "# One, touched\n")
        self.commit("a check that leaves a child")

        self.assertEqual((0, ""), self.pushing(self.refs()))
        self.assertEqual([], self.copies())

    def test_a_child_writes_utf8_whatever_the_code_page(self) -> None:
        with mock.patch.dict(os.environ):
            os.environ.pop("PYTHONUTF8", None)
            done = harness._python(self.root, ["-c", "print('\u2014 \u2192 \u6f22')"])

        self.assertEqual("\u2014 \u2192 \u6f22", done.stdout.strip(), done.stderr)

    def test_a_removal_that_fails_is_said_with_its_folder(self) -> None:
        stuck = Path(tempfile.mkdtemp(prefix="stuck-"))
        self.addCleanup(shutil.rmtree, stuck, True)
        said = io.StringIO()

        with mock.patch.object(harness.shutil, "rmtree", side_effect=OSError("held open")), \
                contextlib.redirect_stdout(said):
            harness._remove_copy(self.root, stuck)

        self.assertIn(f"the copy at {stuck} could not be removed", said.getvalue())

    @unittest.skipUnless(os.name == "nt", "the depth bound is Windows'")
    def test_a_copy_deeper_than_the_trees_names_are_fitted_to_refuses_by_name(self) -> None:
        self.write("docs/tickets/one.md", "# One, touched\n")
        self.commit("touch")
        deep = Path(tempfile.gettempdir()) / ("d" * 120)

        with mock.patch.object(harness.tempfile, "gettempdir", return_value=str(deep)):
            status, said = self.pushing(self.refs())

        self.assertEqual(1, status, said)
        self.assertIn(f"deeper than {harness.COPY_DEPTH} characters", said)

    def test_a_copy_of_another_clone_is_left_to_it(self) -> None:
        theirs = Path(tempfile.gettempdir()) / f"{harness.COPY_MARK}999998-1-abcdef"
        theirs.mkdir()
        self.addCleanup(shutil.rmtree, theirs, True)
        (theirs / ".git").write_text("gitdir: C:/elsewhere/.git/worktrees/x\n", encoding="utf-8")

        harness._sweep_abandoned_copies(self.root)

        self.assertTrue(theirs.exists())


    def test_a_check_printing_past_a_pipes_buffer_is_read_whole(self) -> None:
        self.write(".agents/scripts/gw/edges.py", (
            "import json, sys\n"
            "print(json.dumps({'padding': 'x' * 300000, 'diagnostics': [{'record': 'docs/edge/far.md', 'problem': 'at the end'}]}))\n"
            "sys.exit(1)\n"
        ))
        self.write("docs/tickets/one.md", "# One, touched\n")
        self.commit("a loud check")

        status, said = self.pushing(self.refs())

        self.assertEqual(1, status, said)
        self.assertIn("edges: docs/edge/far.md: at the end", said)

    def test_the_copy_is_gone_after_the_mode_itself_fails(self) -> None:
        self.write("docs/tickets/one.md", "# One, touched\n")
        self.commit("touch")

        with mock.patch.object(harness, "_refusals_of_the_checks", side_effect=RuntimeError("the mode broke")):
            with self.assertRaises(RuntimeError):
                self.pushing(self.refs())

        self.assertEqual([], self.copies())
        self.assertNotIn(harness.COPY_MARK, self.git("worktree", "list"))

    def test_a_copy_whose_folder_is_already_gone_is_taken_as_removed(self) -> None:
        gone = Path(tempfile.gettempdir()) / f"{harness.COPY_MARK}999997-1-abcdef"
        self.git("worktree", "add", "-q", "--detach", "--lock", str(gone), "HEAD")
        shutil.rmtree(gone, onexc=harness._writable_then_retry)

        harness._sweep_abandoned_copies(self.root)

        self.assertNotIn(gone.name, self.git("worktree", "list", "--porcelain"))

    def test_git_dir_and_config_as_git_exports_them_reach_neither_the_copy_nor_its_checks(self) -> None:
        self.write("docs/tickets/one.md", "# One, broken\n")
        self.commit("break")

        exported = {"GIT_DIR": str(self.root / ".git"), "GIT_CONFIG_PARAMETERS": "'core.bare'='true'"}
        with mock.patch.dict(os.environ, exported):
            status, said = self.pushing(self.refs())

        self.assertEqual(1, status, said)
        self.assertIn("tickets: docs/tickets/one.md:1: broken here", said)

    def test_several_refs_naming_one_commit_check_it_once(self) -> None:
        tally = Path(tempfile.mkdtemp()) / "runs"
        self.addCleanup(shutil.rmtree, tally.parent, True)
        self.write(".agents/scripts/gw/edges.py", (
            "import json, os\nwith open(os.environ['GW_TEST_TALLY'], 'a') as f: f.write('run\\n')\n"
            "print(json.dumps({'diagnostics': []}))\n"
        ))
        self.write("docs/tickets/one.md", "# One, touched\n")
        self.commit("touch")
        head = self.git("rev-parse", "HEAD").strip()
        zero = "0" * 40

        with mock.patch.dict(os.environ, {"GW_TEST_TALLY": str(tally)}):
            status, said = self.pushing(f"refs/heads/main {head} refs/heads/main {self.pushed}\n"
                                        f"refs/tags/v1 {head} refs/tags/v1 {zero}\n")

        self.assertEqual(0, status, said)
        self.assertEqual("run\n", tally.read_text(encoding="utf-8"))

    def test_adds_and_commits_beside_a_real_copy_go_through(self) -> None:
        self.write(".agents/scripts/gw/edges.py", "import json, time\ntime.sleep(4)\nprint(json.dumps({'diagnostics': []}))\n")
        self.write("docs/tickets/one.md", "# One, touched\n")
        self.commit("a slow check")
        verdict: list = []
        pushing = threading.Thread(target=lambda: verdict.append(self.pushing(self.refs())))
        pushing.start()
        deadline = time.monotonic() + 30
        while not self.copies() and time.monotonic() < deadline:
            time.sleep(0.05)
        self.assertTrue(self.copies(), "no copy was made")

        self.write("side.txt", "beside\n")
        added = subprocess.run(["git", "add", "--", "side.txt"], cwd=self.root, capture_output=True, encoding="utf-8")
        committed = subprocess.run(["git", "commit", "-qm", "beside", "--", "side.txt"], cwd=self.root,
                                   capture_output=True, encoding="utf-8")
        still_copying = bool(self.copies())
        pushing.join()

        self.assertEqual((0, 0), (added.returncode, committed.returncode), added.stderr + committed.stderr)
        self.assertTrue(still_copying)
        self.assertEqual((0, ""), verdict[0])

    def test_the_verdict_stands_when_the_copy_will_not_go(self) -> None:
        self.write("docs/tickets/one.md", "# One, broken\n")
        self.commit("break")
        real_git = harness._git_said_plainly
        real_rmtree = shutil.rmtree

        def refusing_removal(target, setting, *arguments):
            if arguments[:2] == ("worktree", "remove"):
                return subprocess.CompletedProcess(arguments, 255, "", "held open")
            return real_git(target, setting, *arguments)

        def refusing_rmtree(path, *args, **kwargs):
            if Path(path).name.startswith(harness.COPY_MARK) and not str(path).endswith(harness.OUTPUTS_SUFFIX):
                raise OSError("held open")
            return real_rmtree(path, *args, **kwargs)

        with mock.patch.object(harness, "_git_said_plainly", refusing_removal), \
                mock.patch.object(harness.shutil, "rmtree", refusing_rmtree):
            status, said = self.pushing(self.refs())
        for copy in self.copies():
            real_git(self.root, {}, "worktree", "remove", "-f", "-f", str(copy))
            real_rmtree(copy, ignore_errors=True)

        self.assertEqual(1, status, said)
        self.assertIn("tickets: docs/tickets/one.md:1: broken here", said)
        self.assertIn("could not be removed", said)


    def test_the_checks_git_sees_the_copy_and_not_the_clone(self) -> None:
        self.write(".agents/scripts/gw/edges.py", (
            "import json, subprocess, sys\n"
            "seen = subprocess.run(['git', 'ls-files', 'docs'], capture_output=True, encoding='utf-8').stdout\n"
            "wrong = 'staged-only' in seen or 'one.md' not in seen\n"
            "print(json.dumps({'diagnostics': [{'record': 'docs', 'problem': 'git saw ' + seen.replace(chr(10), ' ')}] if wrong else []}))\n"
            "sys.exit(1 if wrong else 0)\n"
        ))
        self.write("docs/tickets/one.md", "# One, touched\n")
        self.commit("a check that asks Git")
        self.write("docs/tickets/staged-only.md", "# Staged in the clone, never committed\n")
        self.git("add", "--", "docs/tickets/staged-only.md")

        exported = {"GIT_DIR": str(self.root / ".git"), "GIT_WORK_TREE": str(self.root),
                    "GIT_CONFIG_PARAMETERS": "'core.bare'='true'"}
        with mock.patch.dict(os.environ, exported):
            self.assertEqual((0, ""), self.pushing(self.refs()))

    def test_an_annotated_tag_is_peeled_to_its_commit_and_checked_once_beside_its_branch(self) -> None:
        tally = Path(tempfile.mkdtemp()) / "runs"
        self.addCleanup(shutil.rmtree, tally.parent, True)
        self.write(".agents/scripts/gw/edges.py", (
            "import json, os\nwith open(os.environ['GW_TEST_TALLY'], 'a') as f: f.write('run\\n')\n"
            "print(json.dumps({'diagnostics': []}))\n"
        ))
        self.write("docs/tickets/one.md", "# One, broken\n")
        self.commit("break")
        self.git("tag", "-a", "v1", "-m", "a release")
        tag = self.git("rev-parse", "v1").strip()
        head = self.git("rev-parse", "HEAD").strip()
        zero = "0" * 40

        with mock.patch.dict(os.environ, {"GW_TEST_TALLY": str(tally)}):
            status, said = self.pushing(f"refs/heads/main {head} refs/heads/main {self.pushed}\n"
                                        f"refs/tags/v1 {tag} refs/tags/v1 {zero}\n")

        self.assertNotEqual(tag, head)
        self.assertEqual(1, status, said)
        self.assertEqual(1, said.count("tickets: docs/tickets/one.md:1: broken here"), said)
        self.assertEqual("run\n", tally.read_text(encoding="utf-8"))


class ThePushHook(RepositoryCase):
    """The clone's `pre-push` and `hook.sh`'s branch, through a real `git push`, the mode a stub
    that says it was called and what it was handed."""

    proves_a_process = True

    def setUp(self) -> None:
        super().setUp()
        self.write(".agents/scripts/gw/hook.sh", (SCRIPTS / "hook.sh").read_text(encoding="utf-8"))
        self.write(".agents/scripts/gw/harness.py",
                   "import os, sys\nfrom pathlib import Path\n"
                   "Path(os.environ.get('GW_TEST_CALLED', '.git/called')).write_text(' '.join(sys.argv[1:]) + '\\n' + sys.stdin.read(), encoding='utf-8')\n")
        self.write("docs/tickets/one.md", "# One\n")
        self.commit("first")
        (self.root / ".git" / harness.INTERPRETER_RECORD).write_text(f"{sys.executable}\n", encoding="utf-8")
        hook = self.root / ".git" / "hooks" / "pre-push"
        hook.parent.mkdir(exist_ok=True)
        hook.write_text(harness.PUSH_HOOK_TEXT, encoding="utf-8", newline="\n")
        os.chmod(hook, 0o755)
        self.remote = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.remote, False, harness._writable_then_retry)
        subprocess.run(["git", "init", "-q", "--bare", str(self.remote)], check=True)
        self.git("remote", "add", "origin", str(self.remote))
        self.push()
        self.forget_the_call()

    def push(self, *arguments: str) -> subprocess.CompletedProcess:
        return subprocess.run(["git", "push", "-q", "origin", *(arguments or ("HEAD:refs/heads/main",))],
                              cwd=self.root, capture_output=True, encoding="utf-8")

    def called(self) -> str | None:
        called = self.root / ".git" / "called"
        return called.read_text(encoding="utf-8") if called.exists() else None

    def forget_the_call(self) -> None:
        (self.root / ".git" / "called").unlink(missing_ok=True)

    def test_a_push_of_code_starts_no_interpreter(self) -> None:
        self.write("code.py", "pass\n")
        self.commit("code")
        self.assertEqual(0, self.push().returncode)
        self.assertIsNone(self.called())

    def test_a_push_of_a_record_hands_the_mode_its_ref_lines(self) -> None:
        self.write("docs/tickets/вопрос.md", "# Вопрос\n")
        self.commit("a record")
        done = self.push()
        self.assertEqual(0, done.returncode, done.stderr)
        called = self.called()
        self.assertTrue(called.startswith(". --pre-push origin\n"), called)
        self.assertIn(self.git("rev-parse", "HEAD").strip(), called)

    def test_a_new_branch_lists_only_what_the_remote_lacks_and_a_deletion_nothing(self) -> None:
        self.write("code.py", "pass\n")
        self.commit("code on a branch")
        self.assertEqual(0, self.push("HEAD:refs/heads/side").returncode)
        self.assertIsNone(self.called())
        self.assertEqual(0, self.push(":refs/heads/side").returncode)
        self.assertIsNone(self.called())

    def test_no_interpreter_recorded_warns_and_passes(self) -> None:
        (self.root / ".git" / harness.INTERPRETER_RECORD).unlink()
        self.write("docs/tickets/two.md", "# Two\n")
        self.commit("a record")
        done = self.push()
        self.assertEqual(0, done.returncode)
        self.assertIn("no interpreter recorded", done.stderr)
        self.assertIsNone(self.called())

    def test_a_tree_without_core_pushes(self) -> None:
        self.git("rm", "-q", "-r", "--", ".agents")
        self.write("docs/tickets/two.md", "# Two\n")
        self.commit("core removed")
        self.assertEqual(0, self.push().returncode)
        self.assertIsNone(self.called())

    def test_the_shared_input_form_hands_the_ref_lines_to_core_and_to_a_second_reader(self) -> None:
        hook = self.root / ".git" / "hooks" / "pre-push"
        hook.write_text("#!/bin/sh\n" + harness.SHARED_INPUT_LINES.replace(
            "# then, for each command below that reads the ref lines:  printf '%s\\n' \"$refs\" | <that command>\n",
            "printf '%s\\n' \"$refs\" > .git/second-reader\n"), encoding="utf-8", newline="\n")
        self.write("docs/tickets/two.md", "# Two\n")
        self.commit("a record")
        head = self.git("rev-parse", "HEAD").strip()

        self.assertEqual(0, self.push().returncode)

        self.assertIn(head, self.called())
        self.assertIn(head, (self.root / ".git" / "second-reader").read_text(encoding="utf-8"))

    def test_a_push_from_a_linked_worktree_uses_the_clones_interpreter(self) -> None:
        side = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, side, False, harness._writable_then_retry)
        self.git("worktree", "add", "-q", "-b", "side", str(side / "tree"))
        tree = side / "tree"
        (tree / "docs" / "tickets" / "two.md").write_text("# Two\n", encoding="utf-8")
        subprocess.run(["git", "add", "-A"], cwd=tree, check=True)
        subprocess.run(["git", "commit", "-qm", "a record on a side branch"], cwd=tree, check=True)

        done = subprocess.run(["git", "push", "-q", "origin", "side"], cwd=tree, capture_output=True, encoding="utf-8",
                              env={**os.environ, "GW_TEST_CALLED": str(self.root / ".git" / "called")})

        self.assertEqual(0, done.returncode, done.stderr)
        self.assertNotIn("no interpreter recorded", done.stderr)
        self.assertIsNotNone(self.called())


    def test_an_up_to_date_push_of_another_branch_calls_nothing(self) -> None:
        self.git("checkout", "-q", "-b", "side")
        self.write("docs/tickets/two.md", "# Two, unpushed on a side branch\n")
        self.commit("a record on a side branch")
        self.git("checkout", "-q", "-")

        self.assertEqual(0, self.push("HEAD:refs/heads/main").returncode)
        self.assertIsNone(self.called())

    def test_a_force_push_back_to_an_older_tree_with_a_record_calls_the_mode(self) -> None:
        self.write("docs/tickets/one.md", "# One, changed\n")
        self.commit("change a record")
        self.push()
        self.forget_the_call()
        self.git("reset", "-q", "--hard", "HEAD~1")

        self.assertEqual(0, self.push("-f", "HEAD:refs/heads/main").returncode)
        self.assertIsNotNone(self.called())

    def test_a_root_commit_and_a_merges_resolution_are_listed(self) -> None:
        self.git("checkout", "-q", "--orphan", "fresh")
        self.git("rm", "-q", "-r", "--cached", "--", "docs")
        self.commit("a root commit")
        self.assertEqual(0, self.push("HEAD:refs/heads/fresh").returncode)
        self.assertIsNotNone(self.called(), "the root commit's files were not listed")
        self.forget_the_call()

        self.git("checkout", "-q", "-f", "main" if "main" in self.git("branch") else "master")
        self.git("checkout", "-q", "-b", "code-only")
        self.write("code.py", "pass\n")
        self.commit("code")
        self.push("HEAD:refs/heads/code-only")
        self.git("checkout", "-q", "-")
        self.git("merge", "-q", "--no-commit", "--no-ff", "code-only")
        self.write("docs/tickets/merged.md", "# Merged\n")
        self.git("add", "--", "docs/tickets/merged.md")
        self.git("commit", "-qm", "a merge that adds a record")
        self.forget_the_call()

        self.assertEqual(0, self.push().returncode)
        self.assertIsNotNone(self.called(), "the merge's resolution was not listed")

    @unittest.skipIf(os.name == "nt", "Windows forbids a double quote in a file's name")
    def test_a_path_holding_a_quote_is_matched(self) -> None:
        self.write('docs/tickets/a"b.md', "# Quoted\n")
        self.commit("a quoted name")
        self.assertEqual(0, self.push().returncode)
        self.assertIsNotNone(self.called())

    def test_a_tag_on_a_tree_sends_nothing(self) -> None:
        self.git("tag", "a-tree", self.git("rev-parse", "HEAD^{tree}").strip())
        self.assertEqual(0, self.push("refs/tags/a-tree").returncode)
        self.assertIsNone(self.called())

    def test_a_listing_that_fails_calls_the_mode(self) -> None:
        elsewhere = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, elsewhere, False, harness._writable_then_retry)
        subprocess.run(["git", "clone", "-q", "-b", "main", str(self.remote), str(elsewhere / "c")], check=True)
        subprocess.run(["git", "-c", "user.name=x", "-c", "user.email=x@example.invalid", "commit", "-q",
                        "--allow-empty", "-m", "unseen here"], cwd=elsewhere / "c", check=True)
        subprocess.run(["git", "push", "-q", "--no-verify", "origin", "HEAD:refs/heads/main"], cwd=elsewhere / "c", check=True)
        self.write("code.py", "pass\n")
        self.commit("code over a remote sha this clone never fetched")

        self.assertEqual(0, self.push("-f", "HEAD:refs/heads/main").returncode)
        self.assertIsNotNone(self.called())


    def test_an_annotated_tag_on_a_new_record_calls_the_mode(self) -> None:
        self.write("docs/tickets/two.md", "# Two\n")
        self.commit("a record only a tag sends")
        self.git("tag", "-a", "v1", "-m", "a release")

        self.assertEqual(0, self.push("refs/tags/v1").returncode)
        self.assertIsNotNone(self.called())


class TheLinkStepWritesThePushHook(RepositoryCase):
    """`--links` writes the clone's `pre-push` only inside the project, and beside another's hook
    gives the line instead."""

    proves_a_process = True

    def setUp(self) -> None:
        super().setUp()
        self.write(".agents/skills/sample/SKILL.md", "# Sample\n")
        self.commit("core")

    def linked(self) -> dict:
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            harness.main([str(self.root), "--links"])
        return json.loads(said.getvalue())["hook"]

    def test_written_where_none_stands_in_lf_and_kept_the_second_time(self) -> None:
        hook = self.root / ".git" / "hooks" / "pre-push"

        self.assertEqual("written", self.linked()["state"])
        self.assertEqual(harness.PUSH_HOOK_TEXT.encode("utf-8"), hook.read_bytes())
        if os.name != "nt":
            self.assertTrue(os.stat(hook).st_mode & stat.S_IXUSR)
        self.assertEqual("kept", self.linked()["state"])

    def test_another_hook_and_one_holding_the_mark_beside_a_persons_lines_are_left_as_they_are(self) -> None:
        hook = self.root / ".git" / "hooks" / "pre-push"
        hook.parent.mkdir(exist_ok=True)
        for theirs in ("#!/bin/sh\ngit lfs pre-push \"$@\"\n", "#!/bin/sh\ngit lfs pre-push \"$@\"\n" + harness.PUSH_HOOK_TEXT[10:]):
            hook.write_bytes(theirs.encode("utf-8"))

            entry = self.linked()

            self.assertEqual(theirs.encode("utf-8"), hook.read_bytes())
            self.assertEqual("beside", entry["state"])
            self.assertEqual(harness.SHARED_INPUT_LINES, entry["line"])
            self.assertEqual(f"{hook}, first", entry["place"])

    def test_a_hooks_folder_of_the_project_is_written_and_huskys_or_one_outside_is_not(self) -> None:
        self.git("config", "core.hooksPath", ".githooks")
        self.assertEqual("written", self.linked()["state"])
        self.assertTrue((self.root / ".githooks" / "pre-push").is_file())

        self.git("config", "core.hooksPath", ".husky/_")
        entry = self.linked()
        self.assertEqual(("beside", "husky"), (entry["state"], entry["tool"]))
        self.assertEqual(str(self.root / ".husky" / "pre-push") + ", first", entry["place"])
        self.assertFalse((self.root / ".husky" / "_" / "pre-push").exists())

        outside = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, outside, True)
        self.git("config", "core.hooksPath", str(outside))
        self.assertEqual("outside", self.linked()["state"])
        self.assertEqual([], list(outside.iterdir()))


    def test_lefthook_and_the_pre_commit_framework_are_told_by_their_markers(self) -> None:
        hook = self.root / ".git" / "hooks" / "pre-push"
        hook.parent.mkdir(exist_ok=True)

        hook.write_text("#!/bin/sh\n# generated by lefthook\nlefthook run pre-push\n", encoding="utf-8")
        entry = self.linked()
        self.assertEqual(("beside", "lefthook", harness.LEFTHOOK_LINE), (entry["state"], entry["tool"], entry["line"]))
        self.assertIn("use_stdin: true", entry["place"])

        hook.write_text("#!/usr/bin/env python3\n# https://pre-commit.com\nimport pre_commit\n", encoding="utf-8")
        entry = self.linked()
        self.assertEqual(("beside", "pre-commit", None), (entry["state"], entry["tool"], entry["line"]))
        self.assertIn("go unchecked", entry["said"])

    def test_a_hook_file_that_is_not_utf8_is_left_as_it_is(self) -> None:
        hook = self.root / ".git" / "hooks" / "pre-push"
        hook.parent.mkdir(exist_ok=True)
        hook.write_bytes(b"#!/bin/sh\n# \xff\xfe\nexit 0\n")

        self.assertEqual("beside", self.linked()["state"])
        self.assertEqual(b"#!/bin/sh\n# \xff\xfe\nexit 0\n", hook.read_bytes())

    def test_from_a_linked_worktree_the_clones_one_hook_is_written(self) -> None:
        side = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, side, False, harness._writable_then_retry)
        self.git("worktree", "add", "-q", "-b", "side", str(side / "tree"))
        said = io.StringIO()

        with contextlib.redirect_stdout(said):
            harness.main([str(side / "tree"), "--links"])

        self.assertEqual("written", json.loads(said.getvalue())["hook"]["state"])
        self.assertTrue((self.root / ".git" / "hooks" / "pre-push").is_file())

    def test_from_a_linked_worktree_the_interpreter_is_recorded_for_the_whole_clone(self) -> None:
        side = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, side, False, harness._writable_then_retry)
        self.git("worktree", "add", "-q", "-b", "side", str(side / "tree"))
        (self.root / ".git" / harness.INTERPRETER_RECORD).unlink(missing_ok=True)

        with contextlib.redirect_stdout(io.StringIO()):
            harness.main([str(side / "tree"), "--links"])

        self.assertEqual(sys.executable, (self.root / ".git" / harness.INTERPRETER_RECORD).read_text(encoding="utf-8").strip())
        self.assertFalse((self.root / ".git" / "worktrees" / "tree" / harness.INTERPRETER_RECORD).exists())


    def test_a_core_hook_checked_out_with_crlf_is_core_s_and_rewritten_in_lf(self) -> None:
        hook = self.root / ".git" / "hooks" / "pre-push"
        hook.parent.mkdir(exist_ok=True)
        hook.write_bytes(harness.PUSH_HOOK_TEXT.replace("\n", "\r\n").encode("utf-8"))

        self.assertEqual("written", self.linked()["state"])
        self.assertEqual(harness.PUSH_HOOK_TEXT.encode("utf-8"), hook.read_bytes())


if __name__ == "__main__":
    unittest.main()
