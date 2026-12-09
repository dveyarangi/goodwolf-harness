# Mechanism: questions
"""The store's one-time bringing of each entry's body to the form (q-rslc3e
how-is-a-questions-body-kept-serving-whoever-takes-it-up-as-its-argument-grows, decisions 1 to 3)."""

from __future__ import annotations

import unittest

from repository import proves_a_process
from test_questions import Store

import bring_to_form
import questions

STORE = "docs/questions"
ENTRY = f"{STORE}/q-0001-which-store-holds-the-questions.md"
CHILD = f"{STORE}/q-0001.0001-what-an-entry-holds.md"
EVIDENCE = f"{STORE}/evidence/q-0001.md"


class BringingToTheForm(Store):
    # The files a case holds as uncommitted, read in place of Git's status.
    left: frozenset[str] = frozenset()

    def body(self, text: str, name: str = ENTRY) -> None:
        self.write(name, (self.root / name).read_text(encoding="utf-8") + "\n" + text)

    def run_it(self, dry_run: bool = False) -> bring_to_form.Brought:
        return bring_to_form.bring(self.root, dry_run=dry_run, unsettled=lambda _, names: sorted(self.left & set(names)))

    def read(self, name: str) -> str:
        return (self.root / name).read_text(encoding="utf-8")

    def form(self) -> list[str]:
        return [note.problem for note in questions.check(self.root).diagnostics]

    def test_a_section_against_the_form_moves_verbatim_to_new_evidence_and_the_check_passes(self) -> None:
        self.body(
            "## Where it stands\n\nOne flat folder.\n\n## Evidence — 2026-11-15\n\nIt ran.\n\n"
            "### What it showed\n\nAll.\n\n## Decisions\n\n1. **Flat** - the user, 2026-11-30.\n"
        )

        self.run_it()

        self.assertEqual([], self.form())
        self.assertTrue(
            self.read(ENTRY).endswith(
                "## Where it stands\n\nOne flat folder.\n\n## Decisions\n\n1. **Flat** - the user, 2026-11-30.\n\n"
                "Evidence: [q-0001](evidence/q-0001.md)\n"
            )
        )
        self.assertEqual(
            "# Evidence of q-0001\n\n- **record of** what happened\n\n"
            "## Evidence — 2026-11-15\n\nIt ran.\n\n### What it showed\n\nAll.\n",
            self.read(EVIDENCE),
        )

    def test_text_before_the_first_section_opens_where_it_stands(self) -> None:
        self.body("A paragraph nobody headed.\n\n## Where it stands\n\nOne.\n")

        brought = self.run_it()

        self.assertEqual([], self.form())
        self.assertTrue(self.read(ENTRY).endswith("## Where it stands\n\nA paragraph nobody headed.\n\nOne.\n"))
        self.assertFalse((self.root / EVIDENCE).exists())
        self.assertEqual([(ENTRY, "text before its first section")], brought.folded)

    def test_an_entry_with_no_where_it_stands_is_given_one_for_what_it_keeps(self) -> None:
        self.body("A paragraph nobody headed.\n\n## Notes — 2026-11-15\n\nIt ran.\n")

        self.run_it()

        self.assertEqual([], self.form())
        self.assertIn("## Where it stands\n\nA paragraph nobody headed.\n\nEvidence: [q-0001]", self.read(ENTRY))

    def test_an_undated_section_stays_in_the_entry_under_where_it_stands(self) -> None:
        self.body(
            "## Where it stands\n\nOne.\n\n## Decisions\n\n1. **Flat**.\n\n## What remains open\n\nThe rest.\n\n"
            "### Its parts\n\nTwo.\n"
        )

        brought = self.run_it()

        self.assertEqual([], self.form())
        self.assertTrue(
            self.read(ENTRY).endswith(
                "## Where it stands\n\nOne.\n\n### What remains open\n\nThe rest.\n\n#### Its parts\n\nTwo.\n\n"
                "## Decisions\n\n1. **Flat**.\n"
            )
        )
        self.assertEqual([(ENTRY, "What remains open")], brought.folded)

    def test_an_entry_with_windows_line_endings_is_brought_and_keeps_them(self) -> None:
        text = (self.root / ENTRY).read_text(encoding="utf-8") + "\n## Where it stands\n\nOne.\n\n## Notes — 2026-11-15\n\nIt ran.\n"
        self.write(ENTRY, text.replace("\n", "\r\n"))

        self.run_it()

        self.assertEqual([], self.form())
        raw = (self.root / ENTRY).read_bytes()
        self.assertNotIn(b"Notes", raw)
        self.assertEqual(raw.count(b"\n"), raw.count(b"\r\n"))

    def test_a_dated_heading_within_where_it_stands_moves_with_what_stands_under_it(self) -> None:
        self.body("## Where it stands\n\nOne.\n\n### 2026-11-25 - the trial\n\nIt ran.\n\n#### Its numbers\n\nTen.\n\n## Decisions\n\n1. **Flat**.\n")

        self.run_it()

        self.assertEqual([], self.form())
        self.assertIn("## Where it stands\n\nOne.\n\n## Decisions", self.read(ENTRY))
        self.assertIn("## 2026-11-25 - the trial\n\nIt ran.\n\n### Its numbers\n\nTen.\n", self.read(EVIDENCE))

    def test_decisions_before_where_it_stands_are_put_after_it(self) -> None:
        self.body("## Decisions\n\n1. **Flat**.\n\n## Where it stands\n\nOne.\n")

        self.run_it()

        self.assertEqual([], self.form())
        self.assertTrue(self.read(ENTRY).endswith("## Where it stands\n\nOne.\n\n## Decisions\n\n1. **Flat**.\n"))
        self.assertFalse((self.root / EVIDENCE).exists())

    def test_evidence_already_beside_it_is_appended_to_and_named_once_last(self) -> None:
        self.write(EVIDENCE, "# Evidence of q-0001\n\n- **record of** what happened\n\n## Older — 2026-11-01\n\nBefore.\n")
        self.body("## Where it stands\n\nOne.\n\nEvidence: [q-0001](evidence/q-0001.md)\n\n## Tried — 2026-11-17\n\nTwo ways.\n")

        self.run_it()

        self.assertEqual([], self.form())
        self.assertTrue(self.read(EVIDENCE).endswith("## Older — 2026-11-01\n\nBefore.\n\n## Tried — 2026-11-17\n\nTwo ways.\n"))
        self.assertTrue(self.read(ENTRY).endswith("One.\n\nEvidence: [q-0001](evidence/q-0001.md)\n"))
        self.assertEqual(1, self.read(ENTRY).count("Evidence: "))

    def test_a_citation_of_a_moved_heading_is_aimed_at_the_evidence_and_one_of_a_kept_heading_is_not(self) -> None:
        self.body("## Where it stands\n\nOne; see [the run](#evidence--2026-11-15).\n\n## Evidence — 2026-11-15\n\nIt ran.\n")
        self.write(
            "docs/notes.md",
            "[run](questions/q-0001-which-store-holds-the-questions.md#evidence--2026-11-15) and "
            "[now](questions/q-0001-which-store-holds-the-questions.md#where-it-stands)\n",
        )

        brought = self.run_it()

        self.assertEqual(
            "[run](questions/evidence/q-0001.md#evidence--2026-11-15) and "
            "[now](questions/q-0001-which-store-holds-the-questions.md#where-it-stands)\n",
            self.read("docs/notes.md"),
        )
        self.assertIn("[the run](evidence/q-0001.md#evidence--2026-11-15)", self.read(ENTRY))
        self.assertEqual({"docs/notes.md": 1}, brought.reaimed)

    def test_an_entry_brought_to_the_form_that_cites_another_entrys_moved_heading_is_aimed_at_its_evidence(self) -> None:
        child = f"{STORE}/q-0001.0001-what-an-entry-holds.md"
        self.body("## Where it stands\n\nOne.\n\n## Evidence — 2026-11-15\n\nIt ran.\n")
        self.body(
            "## Where it stands\n\nSee [the run](q-0001-which-store-holds-the-questions.md#evidence--2026-11-15).\n\n"
            "## Tried — 2026-11-16\n\nAs [the run](q-0001-which-store-holds-the-questions.md#evidence--2026-11-15) did.\n",
            name=child,
        )

        self.run_it()

        self.assertIn("See [the run](evidence/q-0001.md#evidence--2026-11-15).", self.read(child))
        self.assertIn("As [the run](q-0001.md#evidence--2026-11-15) did.", self.read(f"{STORE}/evidence/q-0001.0001.md"))

    def test_the_moved_texts_own_citations_are_aimed_from_the_evidences_folder(self) -> None:
        self.body(
            "## Where it stands\n\nOne.\n\n## Impact — 2026-11-16\n\n"
            "Read [the child](q-0001.0001-what-an-entry-holds.md) and [now](#where-it-stands).\n"
        )

        self.run_it()

        self.assertIn(
            "Read [the child](../q-0001.0001-what-an-entry-holds.md) and "
            "[now](../q-0001-which-store-holds-the-questions.md#where-it-stands).",
            self.read(EVIDENCE),
        )

    def test_a_store_in_form_and_a_second_run_change_nothing(self) -> None:
        self.body("## Where it stands\n\nOne.\n\n## Notes — 2026-11-15\n\nIt ran.\n")
        self.run_it()
        entry, evidence = self.read(ENTRY), self.read(EVIDENCE)

        brought = self.run_it()

        self.assertEqual([], brought.entries)
        self.assertEqual((entry, evidence), (self.read(ENTRY), self.read(EVIDENCE)))

    def test_a_dry_run_writes_nothing(self) -> None:
        self.body("## Where it stands\n\nOne.\n\n## Notes — 2026-11-15\n\nIt ran.\n")
        before = self.read(ENTRY)

        brought = self.run_it(dry_run=True)

        self.assertEqual([ENTRY], brought.entries)
        self.assertEqual(before, self.read(ENTRY))
        self.assertFalse((self.root / EVIDENCE).exists())

    def test_a_heading_in_a_fence_stays_where_it_is(self) -> None:
        self.body("## Where it stands\n\nOne.\n\n```\n## Not a section — 2026-11-15\n```\n")

        before = self.read(ENTRY)

        brought = self.run_it()

        self.assertEqual([], brought.entries)
        self.assertEqual(before, self.read(ENTRY))

    def test_a_dry_run_leaves_a_citing_file_as_it_was(self) -> None:
        self.body("## Where it stands\n\nOne.\n\n## Notes — 2026-11-15\n\nIt ran.\n")
        self.write("docs/notes.md", "[run](questions/q-0001-which-store-holds-the-questions.md#notes--2026-11-15)\n")

        self.run_it(dry_run=True)

        self.assertEqual("[run](questions/q-0001-which-store-holds-the-questions.md#notes--2026-11-15)\n", self.read("docs/notes.md"))

    def test_two_headings_of_one_text_are_each_cited_where_they_land(self) -> None:
        self.body("## Where it stands\n\nOne.\n\n### Result\n\nKept.\n\n## Run — 2026-11-15\n\n### Result\n\nMoved.\n")
        self.write(
            "docs/notes.md",
            "[kept](questions/q-0001-which-store-holds-the-questions.md#result) "
            "[moved](questions/q-0001-which-store-holds-the-questions.md#result-1)\n",
        )

        self.run_it()

        self.assertEqual(
            "[kept](questions/q-0001-which-store-holds-the-questions.md#result) "
            "[moved](questions/evidence/q-0001.md#result)\n",
            self.read("docs/notes.md"),
        )

    def test_a_kept_heading_renumbered_by_the_move_is_cited_by_its_new_number(self) -> None:
        self.body("## Where it stands\n\nOne.\n\n## Run — 2026-11-15\n\n### Detail\n\nMoved.\n\n## Notes\n\n### Detail\n\nKept.\n")
        self.write("docs/notes.md", "[kept](questions/q-0001-which-store-holds-the-questions.md#detail-1)\n")

        self.run_it()

        self.assertEqual("[kept](questions/q-0001-which-store-holds-the-questions.md#detail)\n", self.read("docs/notes.md"))

    def test_headings_reordered_keep_their_citations(self) -> None:
        self.body("## Decisions\n\n### Why\n\nFlat.\n\n## Where it stands\n\n### Why\n\nOne.\n")
        self.write(
            "docs/notes.md",
            "[decided](questions/q-0001-which-store-holds-the-questions.md#why) "
            "[stands](questions/q-0001-which-store-holds-the-questions.md#why-1)\n",
        )

        self.run_it()

        self.assertEqual(
            "[decided](questions/q-0001-which-store-holds-the-questions.md#why-1) "
            "[stands](questions/q-0001-which-store-holds-the-questions.md#why)\n",
            self.read("docs/notes.md"),
        )

    def test_a_dated_heading_in_the_text_before_the_first_section_moves(self) -> None:
        self.body("Intro.\n\n### Run — 2026-11-15\n\nIt ran.\n\n## Where it stands\n\nOne.\n")

        self.run_it()

        self.assertEqual([], self.form())
        self.assertTrue(self.read(ENTRY).endswith("## Where it stands\n\nIntro.\n\nOne.\n\nEvidence: [q-0001](evidence/q-0001.md)\n"))
        self.assertIn("## Run — 2026-11-15\n\nIt ran.\n", self.read(EVIDENCE))
        self.assertEqual([], self.run_it().entries)

    def test_a_line_naming_another_entrys_evidence_stays_for_the_check_to_name(self) -> None:
        self.body("## Where it stands\n\nOne.\n\nEvidence: [q-0009](evidence/q-0009.md)\n\n## Notes — 2026-11-15\n\nIt ran.\n")

        self.run_it()

        self.assertIn("Evidence: [q-0009](evidence/q-0009.md)", self.read(ENTRY))

    def test_a_form_section_whose_heading_carries_a_date_stays_under_its_name(self) -> None:
        self.body("## Where it stands — 2026-11-20\n\nOne.\n\n## Decisions — 2026-11-16\n\n1. **Flat**.\n")

        brought = self.run_it()

        self.assertEqual([], self.form())
        self.assertTrue(
            self.read(ENTRY).endswith(
                "## Where it stands\n\n**Where it stands — 2026-11-20**\n\nOne.\n\n"
                "## Decisions\n\n**Decisions — 2026-11-16**\n\n1. **Flat**.\n"
            )
        )
        self.assertEqual([(ENTRY, "Where it stands — 2026-11-20"), (ENTRY, "Decisions — 2026-11-16")], brought.renamed)

    def test_a_section_headed_decided_is_the_decisions(self) -> None:
        self.body("## Where it stands\n\nOne.\n\n## Decided — the person, 2026-12-07\n\n1. **Flat**.\n")

        self.run_it()

        self.assertEqual([], self.form())
        self.assertTrue(self.read(ENTRY).endswith("## Decisions\n\n**Decided — the person, 2026-12-07**\n\n1. **Flat**.\n"))
        self.assertFalse((self.root / EVIDENCE).exists())

    def test_decisions_still_open_are_no_decisions(self) -> None:
        self.body("## Where it stands\n\nOne.\n\n## Decisions\n\n1. A.\n\n## Decisions — pending\n\n- what of X.\n")

        self.run_it()

        self.assertEqual([], self.form())
        self.assertTrue(
            self.read(ENTRY).endswith("## Where it stands\n\nOne.\n\n### Decisions — pending\n\n- what of X.\n\n## Decisions\n\n1. A.\n")
        )

    def test_a_dated_heading_among_the_decisions_stays_as_a_line_of_its_own(self) -> None:
        self.body("## Where it stands\n\nOne.\n\n## Decisions\n\n1. A.\n\n### Decision 2 — 2026-11-20\n\n2. B.\n")
        self.write("docs/notes.md", "[b](questions/q-0001-which-store-holds-the-questions.md#decision-2--2026-11-20)\n")

        self.run_it()

        self.assertEqual([], self.form())
        self.assertTrue(self.read(ENTRY).endswith("## Decisions\n\n1. A.\n\n**Decision 2 — 2026-11-20**\n\n2. B.\n"))
        self.assertEqual("[b](questions/q-0001-which-store-holds-the-questions.md#decisions)\n", self.read("docs/notes.md"))

    def test_an_empty_heading_leaves_no_mark_behind(self) -> None:
        self.body("##\n\nStuff.\n\n## Where it stands\n\nOne.\n\n## Run — 2026-11-15\n\n###\n\nIt ran.\n")

        self.run_it()

        for name in (ENTRY, EVIDENCE):
            self.assertNotIn(b"\x00", (self.root / name).read_bytes())

    def test_a_heading_closed_by_hashes_is_cited_as_before(self) -> None:
        self.body("## Where it stands\n\n### Foo ###\n\nOne, [self](#foo).\n\n## Run — 2026-11-15\n\n### Bar ###\n\nIt ran.\n")
        self.write(
            "docs/notes.md",
            "[foo](questions/q-0001-which-store-holds-the-questions.md#foo) "
            "[bar](questions/q-0001-which-store-holds-the-questions.md#bar)\n",
        )

        self.run_it()

        self.assertEqual(
            "[foo](questions/q-0001-which-store-holds-the-questions.md#foo) [bar](questions/evidence/q-0001.md#bar)\n",
            self.read("docs/notes.md"),
        )
        self.assertIn("One, [self](#foo).", self.read(ENTRY))

    def test_a_heading_holding_a_link_is_cited_by_the_links_words(self) -> None:
        self.body("## Where it stands\n\nOne.\n\n## Run [ref](https://example.invalid) — 2026-11-15\n\nIt ran.\n")
        self.write("docs/notes.md", "[run](questions/q-0001-which-store-holds-the-questions.md#run-ref--2026-11-15)\n")

        self.run_it()

        self.assertEqual("[run](questions/evidence/q-0001.md#run-ref--2026-11-15)\n", self.read("docs/notes.md"))

    def test_a_second_decisions_section_joins_the_first(self) -> None:
        self.body("## Where it stands\n\nOne.\n\n## Decisions\n\n1. A.\n\n## Decisions — 2026-11-20\n\n2. B.\n")
        self.write("docs/notes.md", "[b](questions/q-0001-which-store-holds-the-questions.md#decisions--2026-11-20)\n")

        self.run_it()

        self.assertEqual([], self.form())
        self.assertTrue(self.read(ENTRY).endswith("## Decisions\n\n1. A.\n\n**Decisions — 2026-11-20**\n\n2. B.\n"))
        self.assertEqual("[b](questions/q-0001-which-store-holds-the-questions.md#decisions)\n", self.read("docs/notes.md"))

    def test_an_evidence_line_in_a_fence_is_an_example_and_stays(self) -> None:
        self.write(EVIDENCE, "# Evidence of q-0001\n\n- **record of** what happened\n")
        self.body("## Where it stands\n\n```\nEvidence: [q-0001](evidence/q-0001.md)\n```\n\n## Notes — 2026-11-15\n\nIt ran.\n")

        self.run_it()

        self.assertIn("```\nEvidence: [q-0001](evidence/q-0001.md)\n```", self.read(ENTRY))
        self.assertEqual([], self.form())

    def test_a_line_naming_evidence_that_is_not_there_is_taken_out_and_named(self) -> None:
        self.body("## Where it stands\n\nOne.\n\nEvidence: [q-0001](evidence/q-0001.md)\n")

        brought = self.run_it()

        self.assertEqual([], self.form())
        self.assertEqual([ENTRY], brought.dropped)

    def test_a_cited_document_keeps_its_line_endings_as_they_were(self) -> None:
        self.body("## Where it stands\n\nOne.\n\n## Run — 2026-11-15\n\nIt ran.\n")
        self.write("docs/notes.md", "line1\nline2\r\n[r](questions/q-0001-which-store-holds-the-questions.md#run--2026-11-15)\n")

        self.run_it()

        self.assertEqual(b"line1\nline2\r\n[r](questions/evidence/q-0001.md#run--2026-11-15)\n", (self.root / "docs/notes.md").read_bytes())

    def test_new_evidence_takes_the_line_endings_of_its_entry(self) -> None:
        text = (self.root / ENTRY).read_text(encoding="utf-8") + "\n## Where it stands\n\nOne.\n\n## Notes — 2026-11-15\n\nIt ran.\n"
        self.write(ENTRY, text.replace("\n", "\r\n"))

        self.run_it()

        raw = (self.root / EVIDENCE).read_bytes()
        self.assertEqual(raw.count(b"\n"), raw.count(b"\r\n"))

    def test_an_uncommitted_entry_is_left_as_it_stands_and_named(self) -> None:
        self.body("## Where it stands\n\nOne.\n\n## Notes — 2026-11-15\n\nIt ran.\n")
        self.body("## Where it stands\n\nTwo.\n\n## Notes — 2026-11-16\n\nIt ran too.\n", name=CHILD)
        before = self.read(CHILD)
        self.left = frozenset({CHILD})

        brought = self.run_it()

        self.assertEqual(before, self.read(CHILD))
        self.assertFalse((self.root / f"{STORE}/evidence/q-0001.0001.md").exists())
        self.assertEqual([ENTRY], brought.entries)
        self.assertEqual([CHILD], brought.skipped)

    def test_an_entry_whose_evidence_is_uncommitted_is_left_as_it_stands(self) -> None:
        self.write(EVIDENCE, "# Evidence of q-0001\n\n- **record of** what happened\n\n## Run — 2026-11-14\n\nOnce.\n")
        self.body("## Where it stands\n\nOne.\n\n## Notes — 2026-11-15\n\nIt ran.\n\nEvidence: [q-0001](evidence/q-0001.md)\n")
        before = self.read(ENTRY), self.read(EVIDENCE)
        self.left = frozenset({EVIDENCE})

        brought = self.run_it()

        self.assertEqual(before, (self.read(ENTRY), self.read(EVIDENCE)))
        self.assertEqual([ENTRY], brought.skipped)
        self.assertEqual({ENTRY: [EVIDENCE]}, brought.held)

    def test_a_citation_in_an_uncommitted_file_is_left_and_named_with_where_it_answers_now(self) -> None:
        self.body("## Where it stands\n\nOne.\n\n## Run — 2026-11-15\n\nIt ran.\n")
        cited = "[r](questions/q-0001-which-store-holds-the-questions.md#run--2026-11-15)\n"
        self.write("docs/notes.md", cited)
        self.left = frozenset({"docs/notes.md"})

        brought = self.run_it()

        self.assertEqual(cited, self.read("docs/notes.md"))
        self.assertEqual({}, brought.reaimed)
        self.assertEqual(
            [("docs/notes.md", "questions/q-0001-which-store-holds-the-questions.md#run--2026-11-15", "questions/evidence/q-0001.md#run--2026-11-15")],
            brought.unaimed,
        )

    def test_a_dry_run_names_what_it_would_leave(self) -> None:
        self.body("## Where it stands\n\nOne.\n\n## Notes — 2026-11-15\n\nIt ran.\n", name=CHILD)
        self.left = frozenset({CHILD})

        self.assertEqual([CHILD], self.run_it(dry_run=True).skipped)

    def owned(self, owner: str, lead: str = "- **owner** ") -> None:
        text = self.read(ENTRY).replace("- **state** open\n", f"- **state** open\n{lead}{owner}\n")
        self.write(ENTRY, text)

    def test_an_owner_spaced_or_broken_over_two_lines_is_mended_on_its_own_line(self) -> None:
        self.write("docs/tickets/01-0001-the-store.md", "# The store\n")
        self.owned("[01-0001](../tickets/01-0001-the-store.md)\n  since 2026", lead="- **owner**  ")

        brought = self.run_it()

        self.assertIn("- **owner**  [01-0001 the-store](../tickets/01-0001-the-store.md)\n  since 2026\n", self.read(ENTRY))
        self.assertEqual(([ENTRY], []), (brought.owners, brought.owners_missed))

    def test_a_dry_run_names_the_owners_it_would_mend_and_writes_none(self) -> None:
        self.write("docs/tickets/01-0001-the-store.md", "# The store\n")
        self.owned("[01-0001](../tickets/01-0001-the-store.md)")
        before = self.read(ENTRY)

        brought = self.run_it(dry_run=True)

        self.assertEqual(before, self.read(ENTRY))
        self.assertEqual([ENTRY], brought.owners)

    def test_a_second_run_finds_no_owner_to_mend(self) -> None:
        self.write("docs/tickets/01-0001-the-store.md", "# The store\n")
        self.owned("[01-0001](../tickets/01-0001-the-store.md)")
        self.run_it()
        after = self.read(ENTRY)

        again = self.run_it()

        self.assertEqual((after, []), (self.read(ENTRY), again.owners))

    def test_an_owner_named_by_its_id_alone_is_named_with_its_slug_and_nothing_else_moves(self) -> None:
        self.write("docs/tickets/01-0001-the-store.md", "# The store\n")
        self.owned("[01-0001](../tickets/01-0001-the-store.md)")
        before = self.read(ENTRY)

        brought = self.run_it()

        self.assertEqual(before.replace("[01-0001](", "[01-0001 the-store]("), self.read(ENTRY))
        self.assertEqual([ENTRY], brought.owners)
        self.assertEqual([], brought.entries)
        self.assertEqual([], [note for note in questions.check(self.root).findings if "id alone" in note.finding])

    def test_an_owner_mended_in_an_entry_brought_to_the_form_keeps_both(self) -> None:
        self.write("docs/tickets/01-0001-the-store.md", "# The store\n")
        self.owned("[01-0001](../tickets/01-0001-the-store.md)")
        self.body("## Where it stands\n\nOne.\n\n## Notes — 2026-11-15\n\nIt ran.\n")

        brought = self.run_it()

        self.assertIn("- **owner** [01-0001 the-store](../tickets/01-0001-the-store.md)\n", self.read(ENTRY))
        self.assertTrue((self.root / EVIDENCE).exists())
        self.assertEqual(([ENTRY], [ENTRY]), (brought.owners, brought.entries))

    def test_an_uncommitted_entry_keeps_its_owner_as_written(self) -> None:
        self.write("docs/tickets/01-0001-the-store.md", "# The store\n")
        self.owned("[01-0001](../tickets/01-0001-the-store.md)")
        before = self.read(ENTRY)
        self.left = frozenset({ENTRY})

        brought = self.run_it()

        self.assertEqual(before, self.read(ENTRY))
        self.assertEqual(([], [ENTRY]), (brought.owners, brought.skipped))

    def test_a_crlf_entry_whose_owner_is_mended_keeps_its_line_endings(self) -> None:
        self.write("docs/tickets/01-0001-the-store.md", "# The store\n")
        self.owned("[01-0001](../tickets/01-0001-the-store.md)")
        self.write(ENTRY, self.read(ENTRY).replace("\n", "\r\n"))

        self.run_it()

        raw = (self.root / ENTRY).read_bytes()
        self.assertIn(b"[01-0001 the-store]", raw)
        self.assertEqual(raw.count(b"\n"), raw.count(b"\r\n"))

    @proves_a_process
    def test_what_git_holds_as_uncommitted_or_untracked_is_left(self) -> None:
        self.body("## Where it stands\n\nOne.\n\n## Notes — 2026-11-15\n\nIt ran.\n")
        self.commit()
        self.body("## Where it stands\n\nTwo.\n\n## Notes — 2026-11-16\n\nIt ran too.\n", name=CHILD)
        self.write("docs/notes.md", "[r](questions/q-0001-which-store-holds-the-questions.md#notes--2026-11-15)\n")

        brought = bring_to_form.bring(self.root)

        self.assertEqual([ENTRY], brought.entries)
        self.assertEqual([CHILD], brought.skipped)
        self.assertEqual(["docs/notes.md"], [name for name, _, _ in brought.unaimed])

    @proves_a_process
    def test_a_citation_left_in_an_uncommitted_file_is_re_aimed_by_a_run_once_it_is_committed(self) -> None:
        self.body("## Where it stands\n\nOne.\n\n## Notes — 2026-11-15\n\nIt ran.\n")
        self.commit()
        self.write("docs/notes.md", "[r](questions/q-0001-which-store-holds-the-questions.md#notes--2026-11-15)\n")
        bring_to_form.bring(self.root)
        self.commit()

        again = bring_to_form.bring(self.root)

        self.assertEqual([], again.entries)
        self.assertEqual("[r](questions/evidence/q-0001.md#notes--2026-11-15)\n", self.read("docs/notes.md"))

    @proves_a_process
    def test_git_status_is_read_from_a_root_below_the_repositorys_top_staged_and_renamed_included(self) -> None:
        for name in ("sub/a.md", "sub/b.md", "sub/c.md", "sub/d.md", "e.md"):
            self.write(name, f"{name}\n")
        self.commit()
        self.write("sub/a.md", "changed\n")
        self.write("sub/b.md", "staged\n")
        self.git("add", "sub/b.md")
        self.git("mv", "sub/c.md", "sub/c moved é.md")
        self.write("sub/f.md", "untracked\n")
        self.write("e.md", "above the root\n")

        held = bring_to_form._unsettled(self.root / "sub", ["a.md", "b.md", "c.md", "c moved é.md", "d.md", "f.md", "e.md"])

        self.assertEqual(["a.md", "b.md", "c moved é.md", "c.md", "f.md"], held)


if __name__ == "__main__":
    unittest.main()
