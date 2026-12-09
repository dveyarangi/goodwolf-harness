# Mechanism: maintain
"""Which mechanisms are due for a re-check, and the marks only a maintenance writes."""

from __future__ import annotations

import contextlib
import io
import json
import subprocess
import unittest
from datetime import date
from unittest import mock

from repository import RepositoryCase, proves_a_process

import inject_rules
import maintain

MARKS = "docs/mechanisms/maintenance.md"
SHAPE_SKILL = ".agents/skills/mechanism/SKILL.md"
SHAPE_RULES = ".agents/mechanisms/mechanism-shape/mechanism-shape.rules.md"
SAMPLE_DOC = ".agents/mechanisms/sample/sample.md"
SAMPLE_RULES = ".agents/mechanisms/sample/sample.rules.md"
SAMPLE_SKILL = ".agents/skills/sample/SKILL.md"
SAMPLE_SHELF = ".agents/skills/sample/SAMPLE-FORMAT.md"
SAMPLE_SCRIPT = ".agents/scripts/gw/sample.py"
SHAPE_DOC = ".agents/mechanisms/mechanism-shape/mechanism-shape.md"
SHAPE_TOOL = ".agents/scripts/gw/shape_tool.py"
ORIGIN_ENTRY = "# Entry\n\nEntry contract: v1, 2026-09-27.\n\n## General rules\n\n- Be clear.\n"
WHY_PARTS = "a part it owns moved since its mark"
WHY_OUTPUT = "what governs its records or its instructions moved since its mark"


def declaration(slug: str, instruction: str, parts: tuple[str, ...] = (), relied_on: tuple[str, ...] = ()) -> str:
    """A doc as far as the clock reads one: its title, its instruction bullet, and the two tables
    naming the files it owns and the files it only relies on."""
    owned = "".join(f"| a part | `{where}` |\n" for where in parts)
    borrowed = "".join(f"| a part | `{where}` | mechanism-shape |\n" for where in relied_on)
    return (
        f"# {slug} — what it is\n\n- **instruction** `{instruction}` — the act\n- **state** installed\n"
        "- **owner** core\n\n"
        f"## Install adds, uninstall removes\n\n| part | where |\n|---|---|\n{owned}\n"
        f"## Relies on, and does not own\n\n| part | where | owner |\n|---|---|---|\n{borrowed}"
    )


class Clocked(RepositoryCase):
    """A tree with the mechanism shape and one other mechanism, each with a skill, rules and the
    parts it owns; the sample relies on a tool of the shape's it does not own."""

    def setUp(self) -> None:
        super().setUp()
        if not self._proves_a_process():
            # A plain folder has no HEAD for a surface to differ from; the cases that prove a
            # level is marked only against committed text run in a real repository.
            patcher = mock.patch.object(maintain, "uncommitted", lambda root, names: [])
            patcher.start()
            self.addCleanup(patcher.stop)
        self.write("AGENTS.md", ORIGIN_ENTRY)
        self.write(SHAPE_DOC, declaration("mechanism-shape", SHAPE_SKILL, parts=(SHAPE_SKILL, SHAPE_RULES, SHAPE_TOOL)))
        self.write(SHAPE_RULES, "# mechanism-shape — rules\n\n## R1 — a rule\n")
        self.write(SHAPE_SKILL, "# Mechanism\n\nThe shape.\n")
        self.write(SHAPE_TOOL, "print('the shape')\n")
        self.write(SAMPLE_DOC, declaration("sample", SAMPLE_SKILL,
                                           parts=(SAMPLE_DOC, SAMPLE_SKILL, SAMPLE_SHELF, SAMPLE_RULES, SAMPLE_SCRIPT),
                                           relied_on=(SHAPE_TOOL,)))
        self.write(SAMPLE_RULES, "# sample — rules\n\n## S1 — a rule\n")
        self.write(SAMPLE_SKILL, "# Sample\n\nThe act.\n")
        self.write(SAMPLE_SHELF, "# Sample format\n\nA record has a title.\n")
        self.write(SAMPLE_SCRIPT, "print('sample')\n")

    def run_maintain(self, *argv: str, today: str = "2026-09-27") -> tuple[int, dict]:
        printed = io.StringIO()
        with contextlib.redirect_stdout(printed):
            status = maintain.main(list(argv), self.root, date.fromisoformat(today))
        return status, json.loads(printed.getvalue())

    def states(self, report: dict) -> dict[tuple[str, str], str]:
        return {(row["mechanism"], row["level"]): row["state"] for row in report["mechanisms"]}

    def mark_every_level(self) -> None:
        for mechanism in ("mechanism-shape", "sample"):
            for level in ("parts", "output"):
                self.run_maintain("--mark", mechanism, level, "nothing to change")

    def due(self) -> dict[tuple[str, str], str]:
        _, report = self.run_maintain("--check")
        return {(row["mechanism"], row["level"]): row["why"]
                for row in report["mechanisms"] if row["state"] == "due"}

    def standing(self, mechanism: str, level: str) -> dict:
        _, report = self.run_maintain("--check")
        return next(row for row in report["mechanisms"] if (row["mechanism"], row["level"]) == (mechanism, level))

    def mark_rows(self) -> list[str]:
        """The rows of the marks' first table, the one a level's standing is decided by."""
        lines = self.read(MARKS).splitlines()
        rows = []
        for line in lines[lines.index("| mechanism | level | fingerprint | date | outcome |") + 2:]:
            if not line.startswith("|"):
                break
            rows.append(line)
        return rows


class NoMarks(Clocked):
    def test_every_mechanism_is_never_maintained_at_both_levels_and_nothing_fails(self) -> None:
        status, report = self.run_maintain("--check")

        self.assertEqual(0, status)
        self.assertEqual(
            {
                ("mechanism-shape", "parts"): "never maintained",
                ("mechanism-shape", "output"): "never maintained",
                ("sample", "parts"): "never maintained",
                ("sample", "output"): "never maintained",
            },
            self.states(report),
        )
        self.assertEqual([], report["diagnostics"])


class ABareInvocation(Clocked):
    def test_names_the_two_modes_and_exits_two(self) -> None:
        for argv in ([], ["--mark", "sample"], ["--check", "extra"]):
            with self.subTest(argv=argv):
                printed = io.StringIO()
                with contextlib.redirect_stdout(printed):
                    status = maintain.main(argv, self.root)

                self.assertEqual(2, status)
                self.assertIn("--check | --mark <mechanism> <level> <outcome>", printed.getvalue())


class AMark(Clocked):
    def test_makes_that_level_current_and_leaves_the_others_as_they_were(self) -> None:
        status, _ = self.run_maintain("--mark", "sample", "output", "amended")
        self.assertEqual(0, status)

        _, report = self.run_maintain("--check")

        states = self.states(report)
        self.assertEqual("current", states[("sample", "output")])
        self.assertEqual("never maintained", states[("sample", "parts")])
        self.assertEqual("never maintained", states[("mechanism-shape", "output")])

    def test_may_say_the_thing_was_repaired_to_the_record(self) -> None:
        status, report = self.run_maintain("--mark", "sample", "parts", "repaired")

        self.assertEqual(0, status, report)
        self.assertIn("| sample | parts |", report["marked"])
        self.assertTrue(report["marked"].endswith("| repaired |"), report["marked"])

    def test_is_one_row_holding_what_was_checked_the_date_and_the_outcome(self) -> None:
        self.run_maintain("--mark", "sample", "output", "nothing to change", today="2026-09-27")

        rows = [line for line in self.mark_rows() if line.startswith("| sample")]

        self.assertEqual(1, len(rows))
        cells = [cell.strip() for cell in rows[0].strip("|").split("|")]
        self.assertEqual(["sample", "output"], cells[:2])
        self.assertRegex(cells[2], r"^[0-9a-f]{64}$")
        self.assertEqual(["2026-09-27", "nothing to change"], cells[3:])

    def test_rows_stand_sorted_by_mechanism_then_level_whatever_order_they_were_marked_in(self) -> None:
        for mechanism, level in (("sample", "output"), ("mechanism-shape", "output"),
                                 ("sample", "parts"), ("mechanism-shape", "parts")):
            self.run_maintain("--mark", mechanism, level, "amended")

        rows = [line.split("|")[1:3] for line in self.mark_rows()]

        self.assertEqual(
            [["mechanism-shape", "parts"], ["mechanism-shape", "output"], ["sample", "parts"], ["sample", "output"]],
            [[cell.strip() for cell in row] for row in rows],
        )


class AfterEveryLevelIsMarked(Clocked):
    """Each test moves one thing and names what fell due, and why."""

    def setUp(self) -> None:
        super().setUp()
        self.mark_every_level()

    def append(self, name: str, text: str) -> None:
        self.write(name, self.read(name) + text)

    def test_nothing_moved_is_nothing_due(self) -> None:
        self.assertEqual({}, self.due())

    def test_a_part_a_mechanism_owns_moving_makes_its_doc_alone_due_naming_the_part(self) -> None:
        self.append(SAMPLE_SCRIPT, "print('more')\n")

        self.assertEqual({("sample", "parts"): WHY_PARTS}, self.due())
        self.assertEqual([SAMPLE_SCRIPT], self.standing("sample", "parts")["moved"])

    def test_a_part_a_mechanism_relies_on_moving_is_its_owner_s_doc_to_notice(self) -> None:
        self.append(SHAPE_TOOL, "print('more')\n")

        self.assertEqual({("mechanism-shape", "parts"): WHY_PARTS}, self.due())

    def test_a_mechanism_s_own_doc_moving_makes_its_records_due_and_never_the_doc_itself(self) -> None:
        self.append(SAMPLE_DOC, "\nMore about it.\n")

        self.assertEqual({("sample", "output"): WHY_OUTPUT}, self.due())

    def test_a_mechanism_s_rules_file_skill_or_shelf_moving_makes_its_doc_and_its_records_due(self) -> None:
        for moved in (SAMPLE_RULES, SAMPLE_SKILL, SAMPLE_SHELF):
            with self.subTest(moved=moved):
                before = self.read(moved)
                self.append(moved, "One more line.\n")

                self.assertEqual({("sample", "parts"): WHY_PARTS, ("sample", "output"): WHY_OUTPUT}, self.due())
                self.write(moved, before)

    def test_the_shape_s_doc_rules_file_or_skill_moving_makes_every_mechanism_s_output_due_one_row_each(self) -> None:
        """Every mechanism's doc and skill are the shape's outputs, read against it one mechanism
        at a time in that mechanism's own row (the user, 2026-10-11)."""
        for moved, shape_parts_too in ((SHAPE_DOC, False), (SHAPE_RULES, True), (SHAPE_SKILL, True)):
            with self.subTest(moved=moved):
                before = self.read(moved)
                self.append(moved, "A new meta-rule.\n")

                expected = {("mechanism-shape", "output"): WHY_OUTPUT, ("sample", "output"): WHY_OUTPUT}
                if shape_parts_too:
                    expected[("mechanism-shape", "parts")] = WHY_PARTS
                self.assertEqual(expected, self.due())
                self.assertEqual([moved], self.standing("sample", "output")["moved"])
                self.write(moved, before)

    def test_the_entry_file_moving_makes_nothing_due(self) -> None:
        """A meta-principle every session reads governs no doc in particular; the mechanism whose
        part the entry file is watches it at `parts` (the user, 2026-10-11)."""
        self.append("AGENTS.md", "- Be brief.\n")

        self.assertEqual({}, self.due())

    def test_evidence_moving_makes_nothing_due(self) -> None:
        self.write("docs/mechanisms/sample.evidence.md", "# Why sample is what it is\n")
        self.write(".agents/skills/sample/EVIDENCE.md", "# What was tried\n")

        self.assertEqual({}, self.due())

    def test_line_endings_flipping_make_nothing_due(self) -> None:
        for name in ("AGENTS.md", SHAPE_SKILL, SAMPLE_DOC, SAMPLE_SHELF):
            self.write(name, self.read(name).replace("\n", "\r\n"))

        self.assertEqual({}, self.due())


class ADueLevelNamesWhatChanged(Clocked):
    """A mark keeps each file it was checked against, so a level falling due says which files to
    read rather than leaving the re-check to guess (the user, 2026-10-11)."""

    def setUp(self) -> None:
        super().setUp()
        self.mark_every_level()

    def test_a_file_that_moved_is_named_and_no_other(self) -> None:
        self.write(SAMPLE_SHELF, self.read(SAMPLE_SHELF) + "And a date.\n")

        standing = self.standing("sample", "output")

        self.assertEqual("due", standing["state"])
        self.assertEqual([SAMPLE_SHELF], standing["moved"])
        self.assertNotIn("added", standing)
        self.assertNotIn("gone", standing)

    def test_a_file_added_beside_the_skill_is_named_as_added(self) -> None:
        self.write(".agents/skills/sample/FRESH-SHELF.md", "# A fresh shelf\n")

        standing = self.standing("sample", "output")

        self.assertEqual([".agents/skills/sample/FRESH-SHELF.md"], standing["added"])
        self.assertNotIn("moved", standing)

    def test_a_file_that_went_is_named_as_gone(self) -> None:
        (self.root / SAMPLE_SHELF).unlink()

        standing = self.standing("sample", "output")

        self.assertEqual([SAMPLE_SHELF], standing["gone"])
        self.assertNotIn("moved", standing)

    def test_a_current_level_names_nothing(self) -> None:
        standing = self.standing("sample", "output")

        self.assertEqual("current", standing["state"])
        self.assertEqual({"mechanism", "level", "state", "why"}, set(standing))


class AScriptAmongTheParts(Clocked):
    """A script or a test is read as written: the installer writes blocks into markdown alone, so
    its tag in a script's text is the script's own words, never a block to take back out."""

    def test_quoting_the_installer_s_tag_twice_reads_clean_and_is_named_when_it_moves(self) -> None:
        self.write(SAMPLE_SCRIPT, 'A = \'<installed by="sample">\'\nB = \'<installed by="sample">\'\n')
        self.mark_every_level()

        status, report = self.run_maintain("--check")
        self.assertEqual(0, status, report["diagnostics"])
        self.assertEqual([], report["diagnostics"])

        self.write(SAMPLE_SCRIPT, self.read(SAMPLE_SCRIPT) + "C = 3\n")
        self.assertEqual([SAMPLE_SCRIPT], self.standing("sample", "parts")["moved"])


class AMarkWrittenBeforeFilesWereKept(Clocked):
    """A marks file holding the first table alone, as every one did before a mark kept its files."""

    def setUp(self) -> None:
        super().setUp()
        self.mark_every_level()
        text = self.read(MARKS)
        self.write(MARKS, text[: text.index("| mechanism | level | file | fingerprint |")].rstrip("\n") + "\n")

    def test_reads_clean_and_current_while_nothing_moved(self) -> None:
        status, report = self.run_maintain("--check")

        self.assertEqual(0, status)
        self.assertEqual([], report["diagnostics"])
        self.assertEqual({"current"}, set(self.states(report).values()))

    def test_falls_due_naming_no_file_and_saying_why(self) -> None:
        self.write(SAMPLE_SHELF, self.read(SAMPLE_SHELF) + "And a date.\n")

        standing = self.standing("sample", "output")

        self.assertEqual("due", standing["state"])
        self.assertIn("named no files", standing["why"])
        self.assertNotIn("moved", standing)

    def test_its_next_mark_keeps_its_files(self) -> None:
        self.run_maintain("--mark", "sample", "output", "nothing to change")
        self.write(SAMPLE_SHELF, self.read(SAMPLE_SHELF) + "And a date.\n")

        self.assertEqual([SAMPLE_SHELF], self.standing("sample", "output")["moved"])


class InstallingABlock(Clocked):
    """A rule reaching a skill as an installed block is policed as injection drift, not content:
    it moves no fingerprint on its way in or out."""

    RULES = (
        "# sample — rules installed into skills\n\n"
        "| target | anchor |\n|---|---|\n"
        f"| `{SHAPE_SKILL}` | `# Mechanism` |\n"
        f"| `{SAMPLE_SKILL}` | `# Sample` |\n"
        "| `AGENTS.md` | `## General rules` |\n\n"
        "## S1 — a rule\n\n"
        f"- **target** `{SHAPE_SKILL}`\n"
        f"- **target** `{SAMPLE_SKILL}`\n"
        "- **target** `AGENTS.md`\n"
        "- **authority** the user\n\n"
        "<rule>\nDo the thing.\n</rule>\n"
    )

    def setUp(self) -> None:
        super().setUp()
        self.write(SAMPLE_RULES, self.RULES)
        self.mark_every_level()

    def test_installing_and_then_retracting_it_makes_nothing_due(self) -> None:
        rules = inject_rules.read_rules_file(self.root, "sample")

        installed = inject_rules.install(self.root, rules, overwrite=False)
        self.assertEqual([], installed["refusals"])
        self.assertIn('<installed by="sample">', self.read(SHAPE_SKILL))
        self.assertIn('<installed by="sample">', self.read("AGENTS.md"))
        self.assertEqual({}, self.due())

        inject_rules.retract(self.root, rules)
        self.assertEqual({}, self.due())


class MalformedMarks(Clocked):
    """A row the check cannot read would make its mechanism silently ineligible; it is reported
    instead, the file left as it is, and no mark is written over it."""

    GOOD = "| sample | parts | " + "a" * 64 + " | 2026-09-27 | amended |\n"
    BAD_ROWS = {
        "a row of four cells": "| sample | parts | 2026-09-27 | amended |\n",
        "a level that is not one": GOOD.replace("| parts |", "| records |"),
        "the retired level": GOOD.replace("| parts |", "| rules |"),
        "a fingerprint that is not one": GOOD.replace("a" * 64, "abc"),
        "a date that is not one": GOOD.replace("2026-09-27", "2026-13-40"),
        "an outcome that is not one": GOOD.replace("amended", "fixed"),
        "a second row for one level": GOOD + GOOD,
    }

    def marks_holding(self, rows: str) -> str:
        return ("# Maintenance marks\n\n"
                "| mechanism | level | fingerprint | date | outcome |\n|---|---|---|---|---|\n" + rows)

    def test_each_bad_row_is_a_diagnostic_naming_its_line_and_the_file_is_untouched(self) -> None:
        for kind, rows in self.BAD_ROWS.items():
            with self.subTest(kind=kind):
                self.write(MARKS, self.marks_holding(rows))
                before = self.snapshot()

                status, report = self.run_maintain("--check")

                self.assertEqual(1, status)
                self.assertEqual(1, len(report["diagnostics"]), report["diagnostics"])
                self.assertTrue(report["diagnostics"][0].startswith(f"{MARKS}:"), report["diagnostics"][0])
                self.assertEqual(before, self.snapshot())

    def test_a_bad_file_row_is_a_diagnostic_and_refuses_a_mark(self) -> None:
        files = "\n| mechanism | level | file | fingerprint |\n|---|---|---|---|\n"
        bad_rows = {
            "a row of three cells": f"| sample | parts | {SAMPLE_SKILL} |\n",
            "a fingerprint that is not one": f"| sample | parts | {SAMPLE_SKILL} | abc |\n",
            "a level with no mark": f"| sample | output | {SAMPLE_SKILL} | {'b' * 64} |\n",
        }
        for kind, row in bad_rows.items():
            with self.subTest(kind=kind):
                self.write(MARKS, self.marks_holding(self.GOOD) + files + row)
                before = self.snapshot()

                status, report = self.run_maintain("--check")
                self.assertEqual(1, status)
                self.assertEqual(1, len(report["diagnostics"]), report["diagnostics"])
                self.assertTrue(report["diagnostics"][0].startswith(f"{MARKS}:"), report["diagnostics"][0])

                status, report = self.run_maintain("--mark", "sample", "output", "amended")
                self.assertEqual(1, status)
                self.assertIn("the marks do not read", report["refusals"][0])
                self.assertEqual(before, self.snapshot())

    def test_a_table_under_another_header_is_a_diagnostic(self) -> None:
        self.write(MARKS, "# Maintenance marks\n\n| mechanism | when |\n|---|---|\n| sample | today |\n")

        status, report = self.run_maintain("--check")

        self.assertEqual(1, status)
        self.assertIn("header", report["diagnostics"][0])

    def test_a_conforming_file_is_left_byte_identical_by_the_check(self) -> None:
        self.mark_every_level()
        before = self.snapshot()

        status, _ = self.run_maintain("--check")

        self.assertEqual(0, status)
        self.assertEqual(before, self.snapshot())

    def test_no_mark_is_written_over_marks_that_do_not_read(self) -> None:
        self.write(MARKS, self.marks_holding(self.BAD_ROWS["an outcome that is not one"]))
        before = self.snapshot()

        status, report = self.run_maintain("--mark", "sample", "output", "amended")

        self.assertEqual(1, status)
        self.assertIn("the marks do not read", report["refusals"][0])
        self.assertEqual(before, self.snapshot())


class AnUnreadableSurface(Clocked):
    """What cannot be fingerprinted is said, never guessed around: a guess would read as current."""

    def assert_unreadable_naming(self, words: str, level: str = "output") -> None:
        status, report = self.run_maintain("--check")

        self.assertEqual(1, status)
        self.assertTrue(any(words in note for note in report["diagnostics"]), report["diagnostics"])
        self.assertNotIn(("sample", level), self.states(report))

        before = self.snapshot()
        status, report = self.run_maintain("--mark", "sample", level, "amended")
        self.assertEqual(1, status)
        self.assertIn(words, report["refusals"][0])
        self.assertEqual(before, self.snapshot())

    def test_a_block_spaced_by_hand(self) -> None:
        self.write(SHAPE_SKILL, 'The shape. <installed by="sample">\n**S1** Do it.\n</installed>\n')

        self.assert_unreadable_naming(f"{SHAPE_SKILL}: the block is not spaced as the installer writes it")

    def test_a_block_that_never_closes(self) -> None:
        self.write(SHAPE_SKILL, '# Mechanism\n\n<installed by="sample">\n**S1** Do it.\n')

        self.assert_unreadable_naming(f"{SHAPE_SKILL}: the sample block never closes")

    def test_a_file_that_is_not_utf_8(self) -> None:
        (self.root / SAMPLE_SHELF).write_bytes("A record has a naïve title.\n".encode("latin-1"))

        self.assert_unreadable_naming(f"{SAMPLE_SHELF} is not UTF-8", level="output")

    def test_an_instruction_file_that_does_not_resolve(self) -> None:
        (self.root / SAMPLE_SKILL).unlink()

        self.assert_unreadable_naming(f"{SAMPLE_SKILL} does not resolve", level="output")

    def test_a_tree_declaring_no_mechanism_shape(self) -> None:
        (self.root / SHAPE_DOC).unlink()

        self.assert_unreadable_naming("no mechanism-shape is declared")

    def test_a_part_that_does_not_resolve(self) -> None:
        (self.root / SAMPLE_SCRIPT).unlink()

        self.assert_unreadable_naming(f"{SAMPLE_SCRIPT} does not resolve", level="parts")

    def test_a_part_that_is_a_directory(self) -> None:
        (self.root / SAMPLE_SCRIPT).unlink()
        (self.root / SAMPLE_SCRIPT).mkdir()

        self.assert_unreadable_naming(f"sample's part {SAMPLE_SCRIPT} is a directory", level="parts")


class AMarkForAMechanismNoLongerDeclared(Clocked):
    def setUp(self) -> None:
        super().setUp()
        self.run_maintain("--mark", "sample", "parts", "amended")
        (self.root / SAMPLE_DOC).unlink()

    def test_is_reported_by_the_check_without_failing_it(self) -> None:
        status, report = self.run_maintain("--check")

        self.assertEqual(0, status)
        self.assertEqual([("sample", "parts")],
                         [(row["mechanism"], row["level"]) for row in report["undeclared"]])
        self.assertNotIn("sample", {row["mechanism"] for row in report["mechanisms"]})

    def test_is_dropped_by_the_next_mark(self) -> None:
        self.run_maintain("--mark", "mechanism-shape", "output", "amended")

        self.assertNotIn("| sample", self.read(MARKS))
        self.assertIn("| mechanism-shape | output", self.read(MARKS))


class InARecipient(Clocked):
    """A tree whose entry file announces the core it received: its built-in mechanisms were
    maintained where core is made, so they are not this tree's to re-check."""

    def setUp(self) -> None:
        super().setUp()
        self.write("AGENTS.md", ORIGIN_ENTRY.replace("v1,", "goodwolf-harness@abc1234,"))

    def test_the_check_derives_no_built_in_mechanism_says_why_and_passes(self) -> None:
        status, report = self.run_maintain("--check")

        self.assertEqual(0, status)
        self.assertEqual([], report["mechanisms"])
        self.assertEqual(["mechanism-shape", "sample"], report["built in"]["mechanisms"])
        self.assertIn("where core is made", report["built in"]["why"])

    def test_a_local_mechanism_is_the_tree_s_own_to_maintain_and_one_that_came_with_core_is_not(self) -> None:
        # The tree made `sample` itself and says so; the shape came with core.
        self.write(SAMPLE_DOC, self.read(SAMPLE_DOC).replace("- **owner** core\n", "- **owner** local\n"))

        status, report = self.run_maintain("--check")

        self.assertEqual(0, status, report)
        self.assertEqual({"sample"}, {row["mechanism"] for row in report["mechanisms"]})
        self.assertEqual(["mechanism-shape"], report["built in"]["mechanisms"])

    def test_a_mechanism_that_names_no_owner_is_neither_clocked_nor_come_with_core(self) -> None:
        self.write(SAMPLE_DOC, self.read(SAMPLE_DOC).replace("- **owner** core\n", ""))

        status, report = self.run_maintain("--check")

        self.assertEqual([], report["mechanisms"])
        self.assertEqual(["mechanism-shape"], report["built in"]["mechanisms"])

        status, report = self.run_maintain("--mark", "sample", "output", "nothing to change")

        self.assertEqual(1, status)
        self.assertIn("sample names no owner", report["refusals"][0])

    def test_a_local_mechanism_takes_a_mark(self) -> None:
        self.write(SAMPLE_DOC, self.read(SAMPLE_DOC).replace("- **owner** core\n", "- **owner** local\n"))

        status, report = self.run_maintain("--mark", "sample", "output", "nothing to change")

        self.assertEqual(0, status, report)
        self.assertIn("| sample | output", self.read(MARKS))

    def test_a_mark_on_a_built_in_mechanism_is_refused_and_writes_nothing(self) -> None:
        before = self.snapshot()

        status, report = self.run_maintain("--mark", "sample", "output", "amended")

        self.assertEqual(1, status)
        self.assertIn("sample came with core", report["refusals"][0])
        self.assertEqual(before, self.snapshot())


class ARefusedMark(Clocked):
    def setUp(self) -> None:
        super().setUp()
        self.run_maintain("--mark", "sample", "parts", "amended")
        self.before = self.snapshot()

    def assert_refused_naming(self, words: str, *argv: str) -> None:
        status, report = self.run_maintain("--mark", *argv)

        self.assertEqual(1, status)
        self.assertEqual(1, len(report["refusals"]))
        self.assertIn(words, report["refusals"][0])
        self.assertEqual(self.before, self.snapshot())

    def test_names_a_mechanism_the_tree_does_not_declare(self) -> None:
        self.assert_refused_naming("elsewhere is not a declared mechanism", "elsewhere", "parts", "amended")

    def test_names_a_level_that_is_not_one(self) -> None:
        self.assert_refused_naming("records is not a level", "sample", "records", "amended")

    def test_names_the_retired_level(self) -> None:
        self.assert_refused_naming("rules is not a level", "sample", "rules", "amended")

    def test_names_an_outcome_that_is_not_one(self) -> None:
        self.assert_refused_naming("fixed is not an outcome", "sample", "parts", "fixed")


RECIPIENT_ENTRY = "# Entry\n\nEntry contract: goodwolf-harness@0e3233f, 2026-10-18.\n\n## General rules\n\n- Be clear.\n"
ENTRY = "docs/questions/q-0001-what-is-it.md"
ARCHIVED = "docs/questions/done/q-0001-what-is-it.md"
LOCAL = "local.rules.md"


class ASweptTree(Clocked):
    """A real repository holding a decision, a rule and a ticket, committed: the tree a pass with
    no person sweeps."""

    proves_a_process = True

    def setUp(self) -> None:
        super().setUp()
        self.write(ENTRY, "# q-0001 What is it?\n\n- **state** open\n\n## Decisions\n\n1. It is a thing.\n")
        self.write(LOCAL, "# local — rules\n\n## L1 — a rule\n")
        self.write("docs/tickets/01-0010-a-ticket.md", "# A ticket\n")
        self.commit("the start")

    def commit(self, message: str) -> str:
        self.git("add", "-A")
        self.git("commit", "-q", "-m", message)
        return self.head()

    def head(self) -> str:
        return self.git("rev-parse", "HEAD").strip()

    def sweep_row(self) -> str | None:
        return next((row for row in self.mark_rows() if row.startswith("| * |")), None)

    def landed(self) -> tuple[int, dict]:
        return self.run_maintain("--landed")

    def findings(self, through: str, body: str = "", *, commit: bool = True) -> str:
        """A sweep's findings file for the commit swept through, committed unless told not to."""
        name = f"docs/mechanisms/sweep-2026-09-27-{through[:10]}.md"
        self.write(name, f"# Sweep through {through}\n\n{body}")
        if commit:
            self.commit(f"findings through {through[:10]}")
        return name

    def sweep(self, outcome: str, given: str, findings: str | None = None) -> tuple[int, dict]:
        """Mark the sweep through `given` as a pass does: its findings file, holding none, written
        and committed first, unless one is given."""
        if findings is None:
            resolved = subprocess.run(["git", "rev-parse", "--verify", "--quiet", f"{given}^{{commit}}"],
                                      cwd=self.root, capture_output=True, encoding="utf-8").stdout.strip()
            findings = self.findings(resolved or self.head())
        return self.run_maintain("--mark", "*", "decisions", outcome, given, "--findings", findings)


class TheSweep(ASweptTree):
    """The tree-wide mark of a pass with no person: the commit the decisions were last swept
    through, and the files in the decisions' homes that changed since
    (01-0011.0110.0100 a-pass-with-no-person-sweeps-new-decisions)."""

    def test_the_mark_writes_the_commits_full_hex_and_a_level_mark_keeps_it_after_the_mechanisms(self) -> None:
        start = self.head()

        status, report = self.sweep("amended", start[:10])
        self.run_maintain("--mark", "sample", "parts", "nothing to change")

        self.assertEqual(0, status, report)
        self.assertEqual(f"| * | decisions | {start} | 2026-09-27 | amended |", self.sweep_row())
        self.assertEqual(self.sweep_row(), self.mark_rows()[-1])

    def test_the_check_reads_the_row_lists_it_nowhere_and_passes(self) -> None:
        self.sweep("nothing to change", self.head())

        status, report = self.run_maintain("--check")

        self.assertEqual(0, status, report)
        self.assertEqual([], report["undeclared"])
        self.assertNotIn("*", {row["mechanism"] for row in report["mechanisms"]})

    def test_the_mark_refuses_what_is_no_commit_of_the_heads_past_or_goes_back(self) -> None:
        first = self.head()
        self.git("checkout", "-q", "-b", "aside")
        self.write("aside.md", "aside\n")
        aside = self.commit("aside")
        self.git("checkout", "-q", "main")
        self.write(ENTRY, self.read(ENTRY) + "2. It is two things.\n")
        second = self.commit("a decision")
        self.sweep("amended", second)

        cases = {
            "HEAD": "HEAD is not a commit's hex",
            "main": "main is not a commit's hex",
            aside: f"{aside} is not in the head's history",
            first: f"{first} comes before {second}",
            "zz": "zz is not a commit's hex",
        }
        for given, words in cases.items():
            with self.subTest(given=given):
                status, report = self.sweep("amended", given)
                self.assertEqual(1, status, report)
                self.assertEqual(1, len(report["refusals"]), report)
                self.assertIn(words, report["refusals"][0])
        self.assertIn(second, self.sweep_row())

    def test_the_star_takes_no_other_level_no_mechanism_takes_decisions_and_the_commit_is_needed(self) -> None:
        for argv in (("*", "parts", "amended", self.head()), ("sample", "decisions", "amended"), ("*", "decisions", "amended")):
            with self.subTest(argv=argv):
                printed = io.StringIO()
                with contextlib.redirect_stdout(printed):
                    status = maintain.main(["--mark", *argv], self.root, date.fromisoformat("2026-09-27"))
                self.assertNotEqual(0, status, printed.getvalue())
        self.assertIsNone(self.sweep_row() if (self.root / MARKS).is_file() else None)

    def test_a_malformed_row_fails_the_check(self) -> None:
        swept = self.head()
        self.sweep("amended", swept)
        self.write(MARKS, self.read(MARKS).replace(swept, "not-a-commit"))

        status, report = self.run_maintain("--check")

        self.assertEqual(1, status)
        self.assertTrue(report["diagnostics"])

    def test_with_no_row_the_listing_refuses_and_names_the_call_that_starts_the_record(self) -> None:
        status, report = self.landed()

        self.assertEqual(1, status, report)
        self.assertIn("--mark '*' decisions", report["refusals"][0])

    def test_a_row_whose_commit_the_history_lacks_refuses_too_and_the_check_still_passes(self) -> None:
        swept = self.head()
        self.sweep("amended", swept)
        self.write(MARKS, self.read(MARKS).replace(swept, "0" * 40))

        status, report = self.landed()

        self.assertEqual(1, status, report)
        self.assertIn("history", report["refusals"][0])
        self.assertEqual(0, self.run_maintain("--check")[0])

    def test_the_listing_names_each_changed_file_in_the_homes_and_nothing_else(self) -> None:
        start = self.head()
        self.sweep("nothing to change", start)
        self.write(ENTRY, self.read(ENTRY) + "2. It is two things.\n")
        self.write("docs/questions/q-0002-а-это-что.md", "# q-0002 А это что?\n\n- **state** open\n")
        self.write(SAMPLE_RULES, "# sample — rules\n\n## S1 — a rule, changed\n")
        self.write(LOCAL, "# local — rules\n")
        self.write("AGENTS.md", ORIGIN_ENTRY + "- Be brief.\n")
        self.write("docs/tickets/01-0010-a-ticket.md", "# A ticket, edited\n")
        through = self.commit("decisions and a ticket")
        self.write("docs/questions/q-0003-uncommitted.md", "# q-0003 Uncommitted?\n")

        status, report = self.landed()

        self.assertEqual(0, status, report)
        self.assertEqual((start, through), (report["since"], report["through"]))
        changed = {row["path"]: row["change"] for row in report["changed"]}
        self.assertEqual(
            {
                ENTRY: "modified",
                "docs/questions/q-0002-а-это-что.md": "added",
                SAMPLE_RULES: "modified",
                LOCAL: "modified",
                "AGENTS.md": "modified",
            },
            changed,
        )

    def test_an_archive_is_listed_as_a_rename_with_its_similarity_or_as_a_deletion_and_an_addition(self) -> None:
        self.sweep("nothing to change", self.head())
        (self.root / "docs/questions/done").mkdir(parents=True, exist_ok=True)
        self.git("mv", ENTRY, ARCHIVED)
        self.commit("archived")

        _, report = self.landed()

        rows = report["changed"]
        renamed = [row for row in rows if row["change"] == "renamed"]
        if renamed:
            self.assertEqual([(ENTRY, ARCHIVED, 100)], [(row["from"], row["path"], row["similarity"]) for row in renamed])
        else:
            self.assertEqual({ENTRY: "deleted", ARCHIVED: "added"}, {row["path"]: row["change"] for row in rows})

    def test_the_listing_writes_nothing_and_repeats_until_the_sweep_is_marked(self) -> None:
        self.sweep("nothing to change", self.head())
        self.write(ENTRY, self.read(ENTRY) + "2. It is two things.\n")
        self.commit("a decision")
        marks = self.read(MARKS)

        first, second = self.landed()[1], self.landed()[1]

        self.assertEqual(first, second)
        self.assertEqual(marks, self.read(MARKS))

    def test_a_decision_committed_between_the_listing_and_the_mark_is_listed_next_time(self) -> None:
        self.sweep("nothing to change", self.head())
        self.write(ENTRY, self.read(ENTRY) + "2. It is two things.\n")
        self.commit("a decision")
        read_through = self.landed()[1]["through"]
        self.write(SAMPLE_RULES, "# sample — rules\n\n## S1 — a rule, meanwhile\n")
        self.commit("meanwhile")

        self.sweep("amended", read_through)

        self.assertEqual([SAMPLE_RULES], [row["path"] for row in self.landed()[1]["changed"]])

    def test_in_a_recipient_the_row_is_its_own(self) -> None:
        self.write("AGENTS.md", RECIPIENT_ENTRY)
        head = self.commit("a recipient")

        status, report = self.sweep("nothing to change", head)

        self.assertEqual(0, status, report)
        self.assertEqual(0, self.run_maintain("--check")[0])


class TheSweepIsMarkedOnlyWithItsFindings(ASweptTree):
    """The sweep is marked only with a committed findings file in its form, every finding in it
    standing with what became of it (the person, 2026-12-09, on
    q-hh7trc how-does-a-pass-with-no-person-sweep-the-tree-for-what-the-decisions-landed-since-its-last-sweep)."""

    def setUp(self) -> None:
        super().setUp()
        self.through = self.head()

    def mark(self, *rest: str) -> tuple[int, dict]:
        return self.run_maintain("--mark", "*", "decisions", "amended", self.through, *rest)

    def assert_refused(self, words: list[str], *rest: str, refusals: int = 1) -> list[str]:
        """Refused for the reason the words give, and the sweep left unmarked."""
        status, report = self.mark(*rest)

        self.assertEqual(1, status, report)
        self.assertEqual(refusals, len(report["refusals"]), report["refusals"])
        for each in words:
            self.assertTrue(any(each in refusal for refusal in report["refusals"]), (each, report["refusals"]))
        self.assertFalse((self.root / MARKS).is_file(), "a refused sweep wrote a mark")
        return report["refusals"]

    def written(self, name: str, text: str) -> str:
        self.write(name, text)
        self.commit(f"{name} written")
        return name

    def test_without_the_flag_it_is_refused_naming_the_findings_file_it_needs(self) -> None:
        self.assert_refused(["--findings <file>", "the sweep is marked only with its findings file"])

    def test_a_flag_with_no_file_after_it_is_refused_the_same(self) -> None:
        self.assert_refused(["--findings <file>", "the sweep is marked only with its findings file"], "--findings")

    def test_a_findings_file_that_does_not_exist_is_refused_by_its_name(self) -> None:
        self.assert_refused(["docs/mechanisms/sweep-none.md does not exist"], "--findings", "docs/mechanisms/sweep-none.md")

    def test_a_findings_file_outside_the_tree_is_refused(self) -> None:
        outside = self.another_repository() / "sweep.md"
        outside.write_text(f"# Sweep through {self.through}\n", encoding="utf-8")

        self.assert_refused(["is not in the tree"], "--findings", str(outside))

    def test_a_findings_file_not_committed_as_it_stands_is_refused_by_its_name(self) -> None:
        name = f"docs/mechanisms/sweep-{self.through[:10]}.md"
        whole = f"# Sweep through {self.through}\n\n- a finding\n  **outcome** repaired\n"
        for how in ("untracked", "changed", "staged"):
            with self.subTest(how=how):
                if how == "untracked":
                    self.write(name, whole)
                else:
                    self.written(name, whole)
                    self.write(name, whole + "- a finding added after\n  **outcome** told — Голос\n")
                    if how == "staged":
                        self.git("add", name)

                self.assert_refused([f"{name} is not committed as it stands"], "--findings", name)
                (self.root / name).unlink()
                self.git("add", "-A")
                self.git("commit", "-q", "--allow-empty", "-m", f"{how} cleared")

    def test_a_findings_file_out_of_its_form_is_refused_naming_the_line_and_the_form(self) -> None:
        heading = f"# Sweep through {self.through}\n\n"
        cases = {
            "no heading": ("- a finding\n  **outcome** repaired\n", ":1: ", "# Sweep through <the commit swept through>"),
            "prose between the findings": (heading + "- a finding\n  **outcome** repaired\n\nSome prose.\n", ":6: ", "neither a finding nor a line of one"),
            "an outcome that is not one": (heading + "- a finding\n  **outcome** fixed\n", ":4: ", "fixed is not an outcome"),
            "two outcomes": (heading + "- a finding\n  **outcome** repaired\n  **outcome** told\n", ":3: ", "two outcomes"),
            "a finding that says nothing": (heading + "-\n  **outcome** repaired\n", ":3: ", "says nothing"),
        }
        for kind, (text, at, words) in cases.items():
            with self.subTest(kind=kind):
                name = self.written(f"docs/mechanisms/sweep-{kind.replace(' ', '-')}.md", text)

                self.assert_refused([f"{name}{at}", words], "--findings", name)

    def test_a_findings_file_of_another_sweep_is_refused(self) -> None:
        before = self.through
        self.write(ENTRY, self.read(ENTRY) + "2. It is two things.\n")
        self.through = self.commit("a decision")
        earlier = self.written("docs/mechanisms/sweep-earlier.md", f"# Sweep through {before}\n\n- a finding\n  **outcome** repaired\n")

        self.assert_refused([f"{earlier}:1: ", f"names {before}, not the commit swept through, {self.through}"],
                            "--findings", earlier)

    def test_a_findings_file_the_commit_swept_through_already_held_is_refused(self) -> None:
        """An old sweep's file reused, its heading alone rewritten to this sweep."""
        old = self.findings(self.through, "- a finding\n  **outcome** repaired\n")
        self.write(ENTRY, self.read(ENTRY) + "2. It is two things.\n")
        self.through = self.commit("a decision")
        heading = self.read(old).splitlines()[0]
        self.written(old, self.read(old).replace(heading, f"# Sweep through {self.through}"))

        self.assert_refused([f"{old} already stood in {self.through}"], "--findings", old)

    def test_a_findings_file_with_a_byte_order_mark_reads_as_its_text(self) -> None:
        name = "docs/mechanisms/sweep-bom.md"
        (self.root / "docs/mechanisms").mkdir(parents=True, exist_ok=True)
        (self.root / name).write_bytes(("\ufeff" + f"# Sweep through {self.through}\n\n- a finding\n  **outcome** repaired\n").encode("utf-8"))
        self.commit("a findings file with a byte-order mark")

        status, report = self.mark("--findings", name)

        self.assertEqual(0, status, report)

    def test_told_without_whom_and_asked_without_which_question_are_refused(self) -> None:
        cases = {"told": "told without whom", "told — ": "told without whom",
                 "asked": "asked without which question", "asked — ": "asked without which question"}
        for said, words in cases.items():
            with self.subTest(said=said):
                name = self.written(f"docs/mechanisms/sweep-{said.strip(' —')}-{len(said)}.md",
                                    f"# Sweep through {self.through}\n\n- A finding\n  **outcome** {said}\n")

                self.assert_refused([f"{name}:4: ", words], "--findings", name)

    def test_each_finding_left_without_an_outcome_is_refused_naming_its_line(self) -> None:
        name = self.findings(self.through, (
            "- Four lines of the hosts edge record still say which hosts exist\n"
            "  docs/edge/hosts.md:12\n"
            "- A glossary entry names a question by its id alone\n"
            "  **outcome** told — Хранитель\n"
            "- q-xmk75m which-of-the-agents-acts-need-the-persons-yes, named beside the glossary\n"
        ))

        refusals = self.assert_refused([f"{name}:3: ", f"{name}:7: ", "stands without an outcome"],
                                       "--findings", name, refusals=2)
        self.assertFalse(any(f"{name}:5: " in refusal for refusal in refusals), refusals)

    def test_no_drift_without_its_why_is_refused(self) -> None:
        for said in ("no drift", "no drift — ", "**outcome**no drift"):
            with self.subTest(said=said):
                line = said if said.startswith("**") else f"**outcome** {said}"
                name = self.written(f"docs/mechanisms/sweep-{len(said)}.md",
                                    f"# Sweep through {self.through}\n\n- A sentence reads against the decision\n  {line}\n")

                self.assert_refused([f"{name}:4: ", "no drift without its why"], "--findings", name)

    def test_a_file_holding_every_finding_with_what_became_of_it_marks_the_sweep(self) -> None:
        name = self.findings(self.through, (
            "- The maintain doc said a level is marked against the surface as it stands\n"
            "  .agents/mechanisms/maintain/maintain.md:39\n"
            "  **outcome** repaired\n"
            "\n"
            "- The hosts edge record, in work Хранилище holds\n"
            "  **outcome** told — Хранилище\n"
            "- A rule contradicts the decision, at the self-improvement dial\n"
            "  **outcome** asked — q-open2a does-the-rule-still-stand\n"
            "- The glossary's entry reads against the decision\n"
            "  **outcome** no drift — it describes the earlier decision as overturned, with its date\n"
        ))

        status, report = self.mark("--findings", name)

        self.assertEqual(0, status, report)
        self.assertIn(self.through, self.sweep_row())

    def test_a_file_holding_no_finding_marks_a_sweep_that_met_none(self) -> None:
        name = self.findings(self.through)

        status, report = self.mark("--findings", name)

        self.assertEqual(0, status, report)
        self.assertIn(self.through, self.sweep_row())

    def test_a_file_written_with_crlf_line_endings_reads_as_its_text(self) -> None:
        name = self.written("docs/mechanisms/sweep-crlf.md",
                            f"# Sweep through {self.through}\r\n\r\n- a finding\r\n  **outcome** repaired\r\n")

        status, report = self.mark("--findings", name)

        self.assertEqual(0, status, report)


class ALevelIsMarkedOnlyAgainstCommittedText(Clocked):
    """A level's mark fingerprints what HEAD holds or nothing: a file of its surface that differs
    from its commit refuses it, named (the person, 2026-12-09)."""

    proves_a_process = True

    def setUp(self) -> None:
        super().setUp()
        self.commit("the start")

    def assert_refused_naming(self, names: list[str], mechanism: str, level: str) -> None:
        status, report = self.run_maintain("--mark", mechanism, level, "nothing to change")

        self.assertEqual(1, status, report)
        self.assertEqual(1, len(report["refusals"]), report["refusals"])
        for name in names:
            self.assertIn(name, report["refusals"][0])
        self.assertIn("differs from what HEAD holds", report["refusals"][0])
        self.assertFalse((self.root / MARKS).is_file(), "a refused mark was written")

    def test_a_surface_file_changed_and_not_staged_refuses_naming_it(self) -> None:
        self.write(SAMPLE_SCRIPT, self.read(SAMPLE_SCRIPT) + "print('more')\n")

        self.assert_refused_naming([SAMPLE_SCRIPT], "sample", "parts")

    def test_a_staged_change_refuses_the_same(self) -> None:
        self.write(SAMPLE_SKILL, self.read(SAMPLE_SKILL) + "One more line.\n")
        self.git("add", SAMPLE_SKILL)

        self.assert_refused_naming([SAMPLE_SKILL], "sample", "output")

    def test_a_file_added_to_the_surface_and_never_committed_refuses_naming_it(self) -> None:
        self.write(".agents/skills/sample/FRESH-SHELF.md", "# A fresh shelf\n")

        self.assert_refused_naming([".agents/skills/sample/FRESH-SHELF.md"], "sample", "output")

    def test_a_committed_skill_folder_file_deleted_and_not_staged_refuses_naming_it(self) -> None:
        (self.root / SAMPLE_SHELF).unlink()

        self.assert_refused_naming([SAMPLE_SHELF], "sample", "output")

    def test_the_doc_dropping_a_part_uncommitted_refuses_naming_the_doc(self) -> None:
        self.write(SAMPLE_DOC, self.read(SAMPLE_DOC).replace(f"| a part | `{SAMPLE_SCRIPT}` |\n", ""))
        self.write(SAMPLE_SCRIPT, self.read(SAMPLE_SCRIPT) + "print('more')\n")

        self.assert_refused_naming([SAMPLE_DOC], "sample", "parts")

    def test_every_such_file_is_named(self) -> None:
        self.write(SAMPLE_SHELF, self.read(SAMPLE_SHELF) + "And a date.\n")
        self.write(SHAPE_RULES, self.read(SHAPE_RULES) + "## R2 — another\n")

        self.assert_refused_naming([SAMPLE_SHELF, SHAPE_RULES], "sample", "output")

    def test_a_committed_surface_marks_though_files_outside_it_and_the_marks_themselves_are_not(self) -> None:
        self.write("notes.md", "another session's draft\n")

        for level in ("parts", "output"):
            with self.subTest(level=level):
                status, report = self.run_maintain("--mark", "sample", level, "nothing to change")

                self.assertEqual(0, status, report)
        self.assertEqual(2, len([row for row in self.mark_rows() if row.startswith("| sample |")]))


class TheCheckWithASweepRow(Clocked):
    """The check reads the row's form alone and starts no process."""

    def test_passes_on_a_well_formed_row_with_no_process_run(self) -> None:
        self.write(MARKS, "# Maintenance marks\n\n| mechanism | level | fingerprint | date | outcome |\n|---|---|---|---|---|\n"
                          f"| * | decisions | {'a' * 40} | 2026-09-27 | amended |\n")

        status, report = self.run_maintain("--check")

        self.assertEqual(0, status, report)


if __name__ == "__main__":
    unittest.main()
