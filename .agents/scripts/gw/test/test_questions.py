# Mechanism: questions
"""The question store read from disk, and the maintainer's verdict on it."""

from __future__ import annotations

import contextlib
import io
import json
import os
import re
import shutil
import tempfile
import unittest
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

from repository import RepositoryCase, folder_listing

import questions
import sessions

STORE = "docs/questions"
DESKTOP_ID = "CLAUDE_CODE_HOST_SESSION_ID"
LOCAL_RULES = "local.rules.md"
ROLES_HEAD = "| role | session | zone |"


def remember_windows_in_the_case(case: unittest.TestCase) -> None:
    """Keep what `--window` remembers inside the case, never in the machine's temp folder."""
    memory = tempfile.TemporaryDirectory()
    case.addCleanup(memory.cleanup)
    patcher = mock.patch.object(sessions, "WINDOW_MEMORY", memory.name)
    patcher.start()
    case.addCleanup(patcher.stop)


OPEN_KIND = "what it intends to become"
CLOSED_KIND = "what happened"


def entry(identity: str, question: str, parts: dict[str, str], marked: bool = True) -> str:
    """An entry in the store's format: the title line, then one bullet per part, in order given —
    opening, unless a test says otherwise, with the mark its state calls for."""
    state = parts.get("state", "")
    if marked and "record of" not in parts and state:
        parts = {"record of": OPEN_KIND if state.startswith("open") else CLOSED_KIND, **parts}
    bullets = [f"- **{name}** {value}" for name, value in parts.items()]
    return "\n".join([f"# {identity} {question}", "", *bullets]) + "\n"


class Store(RepositoryCase):
    """A tree holding a small conforming store: one open root with an open child."""

    def setUp(self) -> None:
        super().setUp()
        remember_windows_in_the_case(self)
        self.seed()

    def seed(self) -> None:
        self.place("q-0001-which-store-holds-the-questions", "Which store holds the questions?", {"state": "open"})
        self.place(
            "q-0001.0001-what-an-entry-holds",
            "What an entry holds?",
            {"part of": "q-0001", "state": "open"},
        )

    def place(self, stem: str, question: str, parts: dict[str, str], folder: str = STORE) -> str:
        """Writes an entry whose id is the stem's own, so the filename agrees with the title."""
        name = f"{folder}/{stem}.md"
        self.write(name, entry(stem[: stem.index("-", 2)], question, parts))
        return name

    def checked(self):
        return questions.check(self.root)

    def problems(self) -> list[str]:
        return [note.problem for note in self.checked().diagnostics]

    def run_check(self) -> tuple[int, dict]:
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            status = questions.main(["--check"], root=self.root)
        return status, json.loads(said.getvalue())


class AConformingStore(Store):
    def test_checks_clean_and_exits_zero(self) -> None:
        status, report = self.run_check()

        self.assertEqual(0, status)
        self.assertEqual([], report["diagnostics"])
        self.assertEqual(2, report["entries"])


class AMalformedEntry(Store):
    def assertReported(self, text: str, fragment: str) -> None:
        self.write(f"{STORE}/q-0003-a-bad-one.md", text)
        problems = self.problems()
        self.assertEqual(1, len(problems), problems)
        self.assertIn(fragment, problems[0])

    def test_without_a_title_line_naming_its_id(self) -> None:
        self.assertReported(f"A bad one?\n\n- **record of** {OPEN_KIND}\n- **state** open\n", "title")

    def test_without_a_state(self) -> None:
        self.assertReported(entry("q-0003", "A bad one?", {"lean": "none"}), "no state")

    def test_with_a_state_outside_the_vocabulary(self) -> None:
        self.assertReported(entry("q-0003", "A bad one?", {"state": "closed:done"}), "state")

    def test_with_a_part_the_format_does_not_have(self) -> None:
        self.assertReported(entry("q-0003", "A bad one?", {"state": "open", "why": "because"}), "why")

    def test_with_a_part_written_twice(self) -> None:
        text = entry("q-0003", "A bad one?", {"state": "open"}) + "- **state** open\n"
        self.assertReported(text, "twice")

    def test_open_but_carrying_an_answer(self) -> None:
        self.assertReported(
            entry("q-0003", "A bad one?", {"state": "open", "answer": "a reason"}), "open"
        )

    def test_every_part_and_the_suspect_flag_are_the_format(self) -> None:
        self.write("docs/record.md", "# A record\n")
        self.place(
            "q-0001.0002-a-full-one",
            "A full one?",
            {
                "part of": "q-0001",
                "depends on": "q-0001, q-0001.0001",
                "state": "closed:decided, suspect",
                "owner": "[the record](../record.md)",
                "answer": "[the record](../record.md) — the user, 2026-09-29",
                "realizes": 'A7 "The question store", A12 "A session resumes, at its step"',
                "lean": "held loosely",
                "struck": "2, last 2026-10-02T19:40Z",
            },
        )

        self.assertEqual([], self.problems())

    def test_with_a_trace_link_that_names_no_answer_by_id_and_name(self) -> None:
        for written in ("A7", 'A7 "The store", A7 "Again"', 'derived, A7 "The store"', '"The store"'):
            with self.subTest(written=written):
                self.assertReported(entry("q-0003", "A bad one?", {"state": "open", "realizes": written}), "realizes")

    def test_carrying_no_mark(self) -> None:
        self.assertReported(entry("q-0003", "A bad one?", {"state": "open"}, marked=False), "names no kind")

    def test_marked_with_the_kind_another_state_calls_for(self) -> None:
        with self.subTest(state="open"):
            self.assertReported(
                entry("q-0003", "A bad one?", {"record of": CLOSED_KIND, "state": "open"}), "an open entry"
            )
        with self.subTest(state="closed"):
            self.assertReported(
                entry("q-0003", "A bad one?", {"record of": OPEN_KIND, "state": "closed:moot", "answer": "gone"}),
                "a closed entry",
            )

    def test_carrying_the_mark_under_its_former_name(self) -> None:
        self.assertReported(
            entry("q-0003", "A bad one?", {"kind": OPEN_KIND, "state": "open"}, marked=False), "`- **kind**`"
        )

    def test_a_strike_without_its_last_time(self) -> None:
        self.assertReported(entry("q-0003", "A bad one?", {"state": "open", "struck": "2"}), "last <YYYY-MM-DDTHH:MMZ>")

    def test_a_strike_whose_time_has_no_zone(self) -> None:
        self.assertReported(
            entry("q-0003", "A bad one?", {"state": "open", "struck": "2, last 2026-10-02T19:40"}), "last <YYYY-MM-DDTHH:MMZ>"
        )

    def test_a_strike_with_a_negative_count(self) -> None:
        self.assertReported(
            entry("q-0003", "A bad one?", {"state": "open", "struck": "-1, last 2026-10-02T19:40Z"}), "last <YYYY-MM-DDTHH:MMZ>"
        )

    def test_a_strike_on_a_day_the_calendar_lacks(self) -> None:
        self.assertReported(
            entry("q-0003", "A bad one?", {"state": "open", "struck": "1, last 2026-13-02T19:40Z"}), "last <YYYY-MM-DDTHH:MMZ>"
        )


ARCHITECTURE = (
    "# Architecture\n\n"
    "## Decisions landed at this ticket's align\n\n"
    "## Impact — 2026-09-28, the inception\n\n"
    "```md\n## Not a heading, an illustration\n```\n"
)


class TheAnswer(Store):
    """A closed question points to its answer and never holds it (decision 43)."""

    def setUp(self) -> None:
        super().setUp()
        self.write("docs/architecture.md", ARCHITECTURE)

    def close(self, kind: str, answer: str | None, folder: str = STORE) -> None:
        parts = {"state": f"closed:{kind}"} | ({"answer": answer} if answer is not None else {})
        self.place("q-0003-a-closed-one", "A closed one?", parts, folder=folder)

    def assertReported(self, fragment: str) -> None:
        problems = self.problems()
        self.assertEqual(1, len(problems), problems)
        self.assertIn(fragment, problems[0])

    def test_is_required_once_the_question_is_closed(self) -> None:
        self.close("pruned", None)
        self.assertReported("no answer")

    def test_decided_is_a_link_not_prose(self) -> None:
        self.close("decided", "we keep the flat directory — the user, 2026-09-29")
        self.assertReported("not a link")

    def test_decided_to_a_file_that_does_not_exist_is_reported(self) -> None:
        self.close("decided", "[the ADR](../adr/0009-never-written.md) — the user, 2026-09-29")
        self.assertReported("does not resolve")

    def test_decided_to_a_heading_that_does_not_exist_is_reported(self) -> None:
        self.close("decided", "[gone](../architecture.md#not-a-heading-an-illustration)")
        self.assertReported("does not resolve")

    def test_decided_to_a_heading_as_written_resolves(self) -> None:
        self.close(
            "decided",
            "[the align](../architecture.md#decisions-landed-at-this-tickets-align), "
            "[the impact](../architecture.md#impact--2026-09-28-the-inception)",
        )
        self.assertEqual([], self.problems())

    def test_decided_elsewhere_on_the_web_is_a_link(self) -> None:
        self.close("decided", "[the RFC](https://example.invalid/rfc) — the user, 2026-09-29")
        self.assertEqual([], self.problems())

    def test_decided_in_done_resolves_from_there(self) -> None:
        self.close(
            "decided",
            "[the align](../../architecture.md#decisions-landed-at-this-tickets-align)",
            folder=f"{STORE}/done",
        )
        self.assertEqual([], self.problems())

    def test_decided_in_done_whose_heading_no_longer_exists_is_reported(self) -> None:
        self.close("decided", "[the align](../../architecture.md#decisions-landed)", folder=f"{STORE}/done")
        self.assertReported("does not resolve")

    def test_deferred_names_its_condition_and_its_default(self) -> None:
        self.close("deferred", "until the listing stops being readable, meanwhile the flat directory")
        self.assertEqual([], self.problems())

    def test_deferred_without_a_default_is_reported(self) -> None:
        self.close("deferred", "until the listing stops being readable")
        self.assertReported("meanwhile")

    def test_merged_points_at_another_question(self) -> None:
        self.close("merged", "q-0001.0001")
        self.assertEqual([], self.problems())

    def test_superseded_by_prose_is_reported(self) -> None:
        self.close("superseded", "the newer one")
        self.assertReported("id")

    def test_moot_gives_its_reason(self) -> None:
        self.close("moot", "the store became the host's")
        self.assertEqual([], self.problems())


class TheFilename(Store):
    def test_whose_id_disagrees_with_the_title_is_reported(self) -> None:
        self.write(f"{STORE}/q-0003-a-question.md", entry("q-0004", "A question?", {"state": "open"}))

        problems = self.problems()

        self.assertEqual(1, len(problems), problems)
        self.assertIn("q-0004", problems[0])

    def test_holds_every_word_of_the_question_an_apostrophe_dropped(self) -> None:
        self.place("q-0003-what-the-tickets-align-holds", "What the ticket's align holds?", {"state": "open"})

        self.assertEqual([], self.problems())

    def test_that_is_not_an_entrys_name_is_reported(self) -> None:
        self.write(f"{STORE}/notes.md", "# Notes\n")

        problems = self.problems()

        self.assertEqual(1, len(problems), problems)
        self.assertIn("`<id>-<words>.md`", problems[0])

    def test_one_id_held_by_two_files_is_reported(self) -> None:
        self.place(
            "q-0001.0001-what-an-entry-holds",
            "What an entry holds?",
            {"part of": "q-0001", "state": "closed:moot", "answer": "gone"},
            folder=f"{STORE}/done",
        )

        problems = self.problems()

        self.assertEqual(1, len(problems), problems)
        self.assertIn("two files", problems[0])


class NestedIds(Store):
    """An id says where its question sits: a root's position, then one per level below it."""

    def test_a_nested_id_reads_in_a_title_a_name_a_relation_and_a_session_line(self) -> None:
        self.place(
            "q-0001.0001.0001-which-parts", "Which parts?", {"part of": "q-0001.0001", "depends on": "q-0001.0001", "state": "open"}
        )
        self.write(f"{STORE}/sessions", "s-alpha running 2026-09-29 q-0001.0001.0001 q-0001.0001,q-0001\n")

        self.assertEqual([], self.problems())

    def test_the_tree_draws_a_child_after_its_parent_and_before_the_next_root(self) -> None:
        self.place("q-0002-a-second-root", "A second root?", {"state": "open"})
        self.place("q-0001.0002-a-second-child", "A second child?", {"part of": "q-0001", "state": "open"})

        self.assertEqual(
            [
                "q-0001 [open] Which store holds the questions?",
                "  q-0001.0001 [open] What an entry holds?",
                "  q-0001.0002 [open] A second child?",
                "q-0002 [open] A second root?",
            ],
            questions.tree(self.root).splitlines(),
        )

    def test_an_orphans_id_is_not_judged_since_its_parent_is_reported_missing(self) -> None:
        self.place("q-0001.0002-an-orphan", "An orphan?", {"part of": "q-0009", "state": "open"})

        problems = self.problems()

        self.assertEqual(1, len(problems), problems)
        self.assertIn("q-0009, which no entry holds", problems[0])


class TheRelations(Store):
    def assertReported(self, fragment: str) -> None:
        problems = self.problems()
        self.assertEqual(1, len(problems), problems)
        self.assertIn(fragment, problems[0])

    def test_a_parent_that_does_not_exist_is_an_orphan(self) -> None:
        self.place("q-0003-an-orphan", "An orphan?", {"part of": "q-0009", "state": "open"})
        self.assertReported("q-0009")

    def test_a_dependency_that_does_not_exist_is_an_orphan(self) -> None:
        self.place("q-0003-an-orphan", "An orphan?", {"depends on": "q-0001, q-0009", "state": "open"})
        self.assertReported("q-0009")

    def test_a_merge_into_a_question_that_does_not_exist_is_an_orphan(self) -> None:
        self.place("q-0003-an-orphan", "An orphan?", {"state": "closed:merged", "answer": "q-0009"})
        self.assertReported("q-0009")

    def test_a_relation_into_done_resolves(self) -> None:
        self.place(
            "q-0003-an-archived-one",
            "An archived one?",
            {"state": "closed:moot", "answer": "no longer asked"},
            folder=f"{STORE}/done",
        )
        self.place("q-0004-a-later-one", "A later one?", {"depends on": "q-0003", "state": "open"})
        self.assertEqual([], self.problems())

    def test_a_parent_line_naming_two_parents_is_reported(self) -> None:
        self.place("q-0003-two-parents", "Two parents?", {"part of": "q-0001, q-0001.0001", "state": "open"})
        self.assertReported("part of")

    def test_a_cycle_in_part_of_is_reported(self) -> None:
        self.place(
            "q-0001-which-store-holds-the-questions", "Which store holds the questions?", {"part of": "q-0001.0001", "state": "open"}
        )
        self.assertTrue(any("cycle" in problem for problem in self.problems()), self.problems())

    def supersede_the_root_and_close_its_child(self, child_state: str) -> None:
        self.place(
            "q-0001-which-store-holds-the-questions",
            "Which store holds the questions?",
            {"state": "closed:superseded", "answer": "q-0003"},
        )
        self.place(
            "q-0001.0001-what-an-entry-holds",
            "What an entry holds?",
            {"part of": "q-0001", "state": child_state, "answer": "the store changed"},
        )
        self.place("q-0003-which-store-now", "Which store now?", {"state": "open"})

    def test_a_closed_child_under_a_superseded_parent_must_be_suspect(self) -> None:
        self.supersede_the_root_and_close_its_child("closed:moot")
        self.assertReported("superseded")

    def test_a_suspect_child_under_a_superseded_parent_is_already_marked(self) -> None:
        self.supersede_the_root_and_close_its_child("closed:moot, suspect")
        self.assertEqual([], self.problems())

    def decide_early(self, state: str) -> None:
        self.place(
            "q-0003-decided-early",
            "Decided early?",
            {"depends on": "q-0001", "state": state, "answer": "overtaken"},
        )

    def test_a_closed_entry_on_an_open_dependency_must_be_suspect(self) -> None:
        self.decide_early("closed:moot")
        self.assertReported("depends on q-0001")

    def test_a_suspect_entry_on_an_open_dependency_says_so_already(self) -> None:
        self.decide_early("closed:moot, suspect")
        self.assertEqual([], self.problems())


# The single file a store from before keeps: a case written into it is carried over by the first
# write, so every such case proves the carry-over too.
SESSIONS = f"{STORE}/sessions"
TODAY = date(2026, 9, 29)


def session_lines(root: Path) -> str:
    """Every session's line as written, wherever it stands — its own file, or the single file not
    carried over yet — in the order the store lists them."""
    lines = []
    for held in sessions.rows(root)[0]:
        with (root / held.record).open(encoding="utf-8", newline="") as handle:
            lines.append(handle.read().splitlines()[held.line - 1])
    return "".join(f"{line}\n" for line in lines)
NOW = datetime(2026, 9, 29, 12, 0, tzinfo=timezone.utc)


class LikelyTwins(Store):
    def findings(self) -> list[str]:
        return [note.finding for note in questions.check(self.root).findings]

    def test_two_live_titles_sharing_most_of_their_words_are_a_finding(self) -> None:
        self.place("q-0003-which-package-manager-do-we-use", "Which package manager do we use?", {"state": "open"})
        self.place(
            "q-0004-what-package-manager-should-we-use-for-builds",
            "What package manager should we use for builds?",
            {"state": "open"},
        )

        found = self.findings()

        self.assertEqual(1, len(found), found)
        self.assertIn("q-0003", found[0])
        self.assertIn("q-0004", found[0])
        self.assertEqual([], self.problems())

    def test_titles_sharing_a_word_or_two_are_not(self) -> None:
        self.place("q-0003-which-store-holds-the-drafts", "Which store holds the drafts?", {"state": "open"})

        self.assertEqual([], self.findings())

    def test_an_archived_title_is_searched_by_a_person_not_paired_here(self) -> None:
        self.place("q-0003-which-package-manager-do-we-use", "Which package manager do we use?", {"state": "open"})
        self.place(
            "q-0004-what-package-manager-should-we-use-for-builds",
            "What package manager should we use for builds?",
            {"state": "closed:moot", "answer": "no builds"},
            folder=f"{STORE}/done",
        )

        self.assertEqual([], self.findings())


class Finished(Store):
    """A subtree is finished when it and everything under it is neither open, deferred nor suspect
    and nothing held open depends on any of it; it stays where it is and the window leaves it out
    (docs/architecture.md: "Question store")."""

    def finished(self) -> set[str]:
        return {identity for identity, read in questions.read_store(self.root).index.items() if read.archived}

    def close(self, stem: str, question: str, state: str = "closed:moot", **parts: str) -> None:
        answer = "until the store grows, meanwhile flat" if "deferred" in state else "overtaken"
        self.place(stem, question, parts | {"state": state, "answer": answer})

    def test_a_closed_subtree_under_an_open_parent_is_finished_where_it_stands(self) -> None:
        self.close("q-0001.0001-what-an-entry-holds", "What an entry holds?", **{"part of": "q-0001"})
        self.close("q-0001.0001.0001-its-parts", "Its parts?", **{"part of": "q-0001.0001"})

        self.assertEqual({"q-0001.0001", "q-0001.0001.0001"}, self.finished())
        self.assertTrue((self.root / STORE / "q-0001.0001-what-an-entry-holds.md").is_file())

    def test_a_finished_subtree_is_left_out_of_the_tree(self) -> None:
        self.close("q-0001.0001-what-an-entry-holds", "What an entry holds?", **{"part of": "q-0001"})

        self.assertEqual([], questions.read_store(self.root).children.get("q-0001", []))

    def test_a_closed_question_with_an_open_child_is_not_finished(self) -> None:
        self.close("q-0001-which-store-holds-the-questions", "Which store holds the questions?")

        self.assertEqual(set(), self.finished())

    def test_a_deferred_leaf_is_never_finished(self) -> None:
        self.close(
            "q-0001.0001-what-an-entry-holds", "What an entry holds?", "closed:deferred", **{"part of": "q-0001"}
        )

        self.assertEqual(set(), self.finished())

    def test_a_subtree_holding_a_suspect_entry_is_never_finished(self) -> None:
        self.close("q-0001.0001-what-an-entry-holds", "What an entry holds?", **{"part of": "q-0001"})
        self.close(
            "q-0001.0001.0001-its-parts", "Its parts?", "closed:moot, suspect", **{"part of": "q-0001.0001"}
        )

        self.assertEqual(set(), self.finished())

    def test_a_subtree_an_open_question_depends_on_is_not_finished(self) -> None:
        self.close("q-0001.0001-what-an-entry-holds", "What an entry holds?", **{"part of": "q-0001"})
        self.place("q-0003-a-later-one", "A later one?", {"depends on": "q-0001.0001", "state": "open"})

        self.assertEqual(set(), self.finished())

    def test_a_cycle_in_part_of_is_read_and_never_finished(self) -> None:
        self.close("q-0003-one", "One?", **{"part of": "q-0004"})
        self.close("q-0004-two", "Two?", **{"part of": "q-0003"})

        self.assertEqual(set(), self.finished() & {"q-0003", "q-0004"})


PATH_NOW = datetime(2026, 9, 29, 12, 0, tzinfo=timezone.utc)
PATH_PRODUCT = (
    "# What the project is for\n\n## Pains\n\n1. **It hurts.**\n\n## Causes\n\n- **C1** A cause.\n\n"
    "## Answers\n\n| answer | causes | 1 | waits on |\n|---|---|---|---|\n| **The first group** | | | |\n"
    "| **A1 The question store** — what it does | C1 | ● | |\n\n## After\n\nProse.\n"
)


def path_ticket(title: str, status: str, answers: str, depends: str = "") -> str:
    """A live ticket's header, enough for the path to read: its title, status and question."""
    lines = [f"# {title}", "", "- **record of** what it intends to become", f"- **Status:** {status}",
             "- **Type:** AFK", "- **Minted:** 2026-09-29"]
    lines += [f"- **Depends on:** {depends}"] if depends else []
    lines += [f"- **Answers:** [{answers}](../questions/{answers}-q.md)", "- **Outcome:** It works.", ""]
    return "\n".join(lines)


class ThePathAhead(RepositoryCase):
    """The path read from the records as they are (01-0060.0010): what is in work, what was touched
    lately with no ticket, the candidates with their reasons, and the roots' balance."""

    def setUp(self) -> None:
        super().setUp()
        remember_windows_in_the_case(self)

    def question(self, identity: str, words: str, parent: str | None = None, owner: str | None = None,
                 struck: tuple[int, int] | None = None, realizes: str | None = None) -> None:
        parts = {"part of": parent, "state": "open"}
        parts["owner"] = f"[{owner}](../tickets/{owner}.md)" if owner else None
        parts["realizes"] = realizes
        if struck:
            stamped = PATH_NOW - timedelta(days=struck[1])
            parts["struck"] = f"{struck[0]}, last {stamped:%Y-%m-%dT%H:%MZ}"
        parts = {name: value for name, value in parts.items() if value is not None}
        self.write(f"{STORE}/{identity}-q.md", entry(identity, words, parts))

    def a_tree(self) -> None:
        self.question("q-0001", "What is this project for?", struck=(5, 1))
        self.question("q-0001.0001", "Who is it for?", parent="q-0001", struck=(2, 2))
        self.question("q-0002", "How is it built?")
        self.question("q-0002.0001", "How are the questions kept?", parent="q-0002",
                      owner="01-0010-questions-kept", realizes='A1 "The question store"')
        self.question("q-0002.0001.0001", "How does a question branch?", parent="q-0002.0001",
                      owner="01-0010.0010-a-question-branches")
        self.question("q-0002.0002", "How is a ticket closed?", parent="q-0002", owner="01-0020-a-ticket-closes")
        self.question("q-0002.0003", "Is the cap right?", parent="q-0002", struck=(0, 30))
        self.question("q-0002.0004", "Does the path read?", parent="q-0002", struck=(3, 20))
        self.question("q-0002.0005", "Is the cap read?", parent="q-0002", owner="01-0030-the-cap-is-read",
                      realizes='A1 "The question store"')
        self.question("q-0002.0006", "What follows a close?", parent="q-0002", owner="01-0040-after-close")
        self.question("q-0003", "What landscape does it evolve in?")
        self.write("docs/tickets/01-0010-questions-kept.md", path_ticket("Questions kept", "In progress", "q-0002.0001"))
        self.write("docs/tickets/01-0010.0010-a-question-branches.md",
                   path_ticket("A question branches", "In progress", "q-0002.0001.0001"))
        self.write("docs/tickets/01-0020-a-ticket-closes.md", path_ticket("A ticket closes", "Ready", "q-0002.0002"))
        self.write("docs/tickets/01-0030-the-cap-is-read.md", path_ticket("The cap is read", "Ready", "q-0002.0005"))
        self.write("docs/tickets/01-0040-after-close.md", path_ticket(
            "After close", "Planned", "q-0002.0006", depends="[A ticket closes](./01-0020-a-ticket-closes.md) (the close)"))
        self.write("docs/product.md", PATH_PRODUCT)
        self.write("docs/notes.md", '<straw-dog question="q-0002.0005">one</straw-dog> '
                   '<straw-dog question="q-0002.0005">two</straw-dog>\n')

    def said(self, *argv: str) -> tuple[int, str]:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            status = questions.main(list(argv), root=self.root, today=PATH_NOW.date(), now=PATH_NOW)
        return status, out.getvalue()

    def path(self) -> tuple[int, list[str]]:
        status, text = self.said("--path")
        return status, text.splitlines()

    def under(self, lines: list[str], heading: str) -> list[str]:
        """The lines under one of the path's headings, up to the next line at its depth or less."""
        start = next(index for index, line in enumerate(lines) if line.lstrip().startswith(heading))
        depth = len(lines[start]) - len(lines[start].lstrip())
        rest = lines[start + 1:]
        end = next((index for index, line in enumerate(rest) if len(line) - len(line.lstrip()) <= depth), len(rest))
        return [lines[start], *rest[:end]]

    def test_work_in_hand_is_the_tickets_in_progress_a_parent_counted_through_its_child(self) -> None:
        self.a_tree()

        status, lines = self.path()

        self.assertEqual(0, status)
        work = self.under(lines, "in work:")
        self.assertTrue(work[0].strip().startswith("in work: 1 —"), work[0])
        self.assertIn("sessions are not counted", work[0])
        self.assertEqual(["    A question branches — 01-0010.0010 → q-0002.0001.0001"], work[1:])

    def test_touched_lately_is_an_open_question_with_no_ticket_reached_within_the_week(self) -> None:
        self.a_tree()

        lately = self.under(self.path()[1], "touched lately, no ticket:")

        self.assertEqual("  touched lately, no ticket: 1", lately[0])
        self.assertEqual(["    Who is it for? — q-0001.0001 (struck 2, 2026-09-27)"], lately[1:])

    def test_a_ready_ticket_is_a_candidate_with_its_reasons_and_unread_where_none_is_held(self) -> None:
        self.a_tree()

        ready = self.under(self.path()[1], "ready")

        self.assertEqual(
            [
                "    A ticket closes — 01-0020 → q-0002.0002",
                "      serves unread · struck 0 · 0 straw dogs · unlocks After close",
                "    The cap is read — 01-0030 → q-0002.0005",
                "      serves A1 The question store, in progress, 3 open · struck 0 · 2 straw dogs · unlocks —",
            ],
            ready[1:],
        )

    def test_the_ready_candidates_stand_in_id_order_each_saying_the_open_work_of_its_answer(self) -> None:
        self.a_tree()
        self.question("q-0002.0007", "How is a rule installed?", parent="q-0002",
                      owner="01-0050-a-rule-installs", realizes='A2 "Rules installed"')
        self.write("docs/tickets/01-0050-a-rule-installs.md", path_ticket("A rule installs", "Ready", "q-0002.0007"))

        ready = self.under(self.path()[1], "ready")

        self.assertEqual("  ready, in id order, none ranked above another:", ready[0])
        candidates = [line.strip() for line in ready[1:] if not line.startswith("      ")]
        self.assertEqual(
            ["A ticket closes — 01-0020 → q-0002.0002",
             "The cap is read — 01-0030 → q-0002.0005",
             "A rule installs — 01-0050 → q-0002.0007"],
            candidates,
        )
        self.assertIn("serves A2 Rules installed, unread, 1 open", " ".join(ready))

    def test_a_candidate_names_the_running_session_standing_on_it_by_its_name(self) -> None:
        self.a_tree()
        self.write(SESSIONS, "s-practice running 2026-09-29T11:00Z q-0002.0002 as Практика\n")

        ready = self.under(self.path()[1], "ready")

        self.assertEqual(
            [
                "    A ticket closes — 01-0020 → q-0002.0002",
                "      serves unread · struck 0 · 0 straw dogs · unlocks After close",
                "      beside Практика (on)",
                "    The cap is read — 01-0030 → q-0002.0005",
                "      serves A1 The question store, in progress, 3 open · struck 0 · 2 straw dogs · unlocks —",
            ],
            ready[1:],
        )

    def test_a_candidate_names_a_session_over_it_or_under_it_and_never_one_on_a_root_or_ended(self) -> None:
        self.a_tree()
        self.question("q-0002.0002.0001", "Who closes a ticket?", parent="q-0002.0002", owner="01-0060-who-closes")
        self.write("docs/tickets/01-0060-who-closes.md", path_ticket("Who closes", "Ready", "q-0002.0002.0001"))
        self.write(
            SESSIONS,
            "s-under running 2026-09-29T11:00Z q-0003 holds q-0002.0002.0001\n"
            "s-root running 2026-09-29T11:00Z q-0002\n"
            "s-gone ended 2026-09-29T11:00Z q-0002.0002\n"
            "s-mid running 2026-09-29T11:00Z q-0002.0002\n",
        )

        lines = self.path()[1]

        ready = self.under(lines, "ready")
        closes = ready.index("    A ticket closes — 01-0020 → q-0002.0002")
        who = ready.index("    Who closes — 01-0060 → q-0002.0002.0001")
        self.assertEqual("      beside s-mid (on), s-under (under)", ready[closes + 2])
        self.assertEqual("      beside s-mid (over), s-under (on)", ready[who + 2])
        self.assertNotIn("s-root", "\n".join(lines))
        self.assertNotIn("s-gone", "\n".join(lines))

    def test_a_session_holding_a_closed_unit_is_beside_nothing_by_it(self) -> None:
        self.a_tree()
        self.write(f"{STORE}/q-0002.0002.0001-q.md", entry(
            "q-0002.0002.0001", "Who closes a ticket?",
            {"part of": "q-0002.0002", "state": "closed:moot", "answer": "nobody asks it"},
        ))
        self.write(SESSIONS, "s-done running 2026-09-29T11:00Z q-0003 holds q-0002.0002.0001\n")

        self.assertNotIn("beside", "\n".join(self.under(self.path()[1], "ready")))

    def test_a_struck_question_names_the_session_over_it(self) -> None:
        self.a_tree()
        self.question("q-0002.0004.0001", "Does the path read twice?", parent="q-0002.0004")
        self.write(SESSIONS, "s-path running 2026-09-29T11:00Z q-0002.0004.0001\n")

        struck = self.under(self.path()[1], "most struck, no ticket, past those touched lately:")

        self.assertIn("      beside s-path (under)", struck)

    def test_the_most_struck_question_with_no_ticket_is_a_candidate_and_a_root_never_is(self) -> None:
        self.a_tree()

        struck = self.under(self.path()[1], "most struck, no ticket, past those touched lately:")

        self.assertEqual(
            ["    Does the path read? — q-0002.0004", "      serves unread · struck 3 · 0 straw dogs · unlocks —"],
            struck[1:],
        )

    def test_each_root_counts_its_open_questions_and_those_with_a_ticket_a_root_with_none_thin(self) -> None:
        self.a_tree()

        roots = self.under(self.path()[1], "roots:")

        self.assertEqual(
            [
                "    What is this project for? — q-0001: open 1, with a ticket 0, thin",
                "    How is it built? — q-0002: open 7, with a ticket 5",
                "    What landscape does it evolve in? — q-0003: open 0, with a ticket 0",
            ],
            roots[1:],
        )

    def test_a_tree_with_no_tickets_and_no_product_document_shows_what_exists(self) -> None:
        self.question("q-0001", "What is this project for?")
        self.question("q-0001.0001", "Who is it for?", parent="q-0001", struck=(4, 40))

        status, lines = self.path()

        self.assertEqual(0, status)
        self.assertTrue(self.under(lines, "in work:")[0].strip().startswith("in work: 0 —"))
        self.assertIn("      serves unread · struck 4 · 0 straw dogs · unlocks —", lines)
        self.assertIn("    What is this project for? — q-0001: open 1, with a ticket 0, thin", lines)

    def test_a_list_cut_short_says_how_many_it_left_out(self) -> None:
        self.a_tree()
        for n in range(10, 16):
            self.question(f"q-0002.00{n}", f"Ready {n}?", parent="q-0002", owner=f"01-01{n}-ready")
            self.write(f"docs/tickets/01-01{n}-ready.md", path_ticket(f"Ready {n}", "Ready", f"q-0002.00{n}"))
            self.question(f"q-0003.00{n}", f"Struck {n}?", parent="q-0003", struck=(n, 40))

        lines = self.path()[1]

        self.assertEqual("    and 3 more", self.under(lines, "ready")[-1])
        self.assertEqual("    and 4 more", self.under(lines, "most struck, no ticket, past those touched lately:")[-1])

    def test_tickets_whose_status_is_kept_elsewhere_are_not_counted_as_none(self) -> None:
        self.question("q-0001", "What is this project for?")
        self.write("docs/tickets/01-0010-on-a-board.md", "# On a board\n\n- **Answers:** q-0001\n- **Outcome:** It works.\n")

        lines = self.path()[1]

        self.assertIn("  in work: unread — no ticket here carries a status", lines)
        self.assertEqual(["    unread — no ticket here carries a status"], self.under(lines, "ready")[1:])

    def test_the_roadmaps_rows_stand_first_as_written(self) -> None:
        self.a_tree()
        self.write("docs/roadmap.md", "# Roadmap\n\nThe order | the person gives.\n\n"
                   "| order | what | the person's words | date |\n|---|---|---|---|\n"
                   '| 1 | pain 2 | "cost first"; "a \\| b" | 2026-11-25 |\n| 2 | A3 | "then rules" | 2026-11-26 |\n')

        lines = self.path()[1]

        self.assertEqual(
            ["path:", "  roadmap, the person's order, as written:", '    1 · pain 2 · "cost first"; "a | b" · 2026-11-25',
             '    2 · A3 · "then rules" · 2026-11-26'],
            lines[:4],
        )
        self.assertTrue(lines[4].startswith("  in work:"), lines[4])

    def test_a_roadmap_that_is_missing_empty_or_unreadable_adds_no_row(self) -> None:
        self.a_tree()
        without = self.path()[1]

        self.assertTrue(without[1].startswith("  in work:"), without[1])
        self.write("docs/roadmap.md", "# Roadmap\n\n| order | what | the person's words | date |\n|---|---|---|---|\n")
        self.assertEqual(without, self.path()[1])
        (self.root / "docs/roadmap.md").write_bytes(b"\xff\n| 1 | A1 | x | y |\n")
        self.assertEqual("  roadmap: unread — docs/roadmap.md is not UTF-8", self.path()[1][1])

    def test_a_tree_with_no_store_has_no_path_and_passes(self) -> None:
        status, lines = self.path()

        self.assertEqual(0, status)
        self.assertEqual(["path: no question store here"], lines)

    def test_the_wake_carries_the_path_before_the_window(self) -> None:
        self.a_tree()

        _, text = self.said("--wake")

        self.assertIn("\npath:\n", text)
        self.assertIn("  in work: 1 —", text)
        self.assertLess(text.index("\npath:\n"), text.rindex("\nsession: "), "the path comes before the window")


class RungsInUse(Store):
    """A store that uses the rung part — some question carries one — has every open question carry
    its own (q-0037.0019, decision 2); one without is a finding. A store with no rung anywhere has no
    ladder and is asked nothing."""

    def unrunged(self) -> list[str]:
        return [note.finding for note in questions.check(self.root).findings if "rung" in note.finding]

    def test_a_store_with_no_rung_anywhere_is_asked_nothing(self) -> None:
        self.assertEqual([], self.unrunged())

    def test_once_one_question_carries_a_rung_an_open_one_without_is_a_finding(self) -> None:
        self.place("q-0012-one-with-a-rung", "One with a rung?", {"state": "open", "rung": "development: a feature"})

        found = self.unrunged()

        self.assertIn("q-0001.0001 is open and has no rung", found)
        self.assertNotIn("q-0012 is open and has no rung", found)
        self.assertEqual([], self.problems())

    def test_a_closed_one_is_not(self) -> None:
        self.place("q-0012-one-with-a-rung", "One with a rung?", {"state": "open", "rung": "development: a feature"})
        self.place("q-0013-a-closed-one", "A closed one?", {"state": "closed:decided"})

        self.assertNotIn("q-0013 is open and has no rung", self.unrunged())


class BodyForm(Store):
    """An entry's body holds `Where it stands` and `Decisions`, in that order, and nothing else; last,
    where it has evidence, the line naming its file beside it (q-rslc3e, decisions 1 to 4)."""

    def body(self, text: str) -> None:
        name = f"{STORE}/q-0001-which-store-holds-the-questions.md"
        self.write(name, (self.root / name).read_text(encoding="utf-8") + "\n" + text)

    def evidence(self, identity: str = "q-0001") -> None:
        self.write(f"{STORE}/evidence/{identity}.md", f"# Evidence of {identity}\n\n- **record of** what happened\n")

    def form(self) -> list[str]:
        return [note.problem for note in self.checked().diagnostics if "against the form" in note.problem]

    def test_the_two_sections_in_order_are_the_form(self) -> None:
        self.body("## Where it stands\n\nOne flat folder.\n\n### How it is read\n\nWhole.\n\n## Decisions\n\n1. **Flat** - the user, 2026-11-30.\n")

        self.assertEqual([], self.problems())

    def test_an_empty_body_is_the_form(self) -> None:
        self.assertEqual([], self.form())

    def test_text_before_the_first_section_is_not(self) -> None:
        self.body("A paragraph nobody headed.\n\n## Where it stands\n\nOne flat folder.\n")

        self.assertEqual(["q-0001 holds text before its first section, against the form"], self.form())

    def test_the_finding_names_the_line(self) -> None:
        self.body("## Where it stands\n\nOne.\n\n## Notes\n")

        [note] = [note for note in self.checked().diagnostics if "against the form" in note.problem]
        lines = (self.root / note.record).read_text(encoding="utf-8").splitlines()
        self.assertEqual("## Notes", lines[note.line - 1])

    def test_a_section_the_form_has_none_of_is_named(self) -> None:
        self.body("## Where it stands\n\nOne flat folder.\n\n## 2026-11-25 - the trial\n\nIt ran.\n")

        self.assertEqual(["q-0001 holds `## 2026-11-25 - the trial`, a section against the form"], self.form())

    def test_a_dated_heading_within_a_section_is_evidence(self) -> None:
        self.body("## Where it stands\n\nOne.\n\n### 2026-11-25 - the trial\n\nIt ran.\n")

        self.assertEqual(["q-0001 holds the dated heading `### 2026-11-25 - the trial`, evidence against the form"], self.form())

    def test_a_first_level_heading_is_a_section(self) -> None:
        self.body("## Where it stands\n\nOne.\n\n# Notes\n")

        self.assertEqual(["q-0001 holds `# Notes`, a section against the form"], self.form())

    def test_decisions_before_where_it_stands_are_out_of_order(self) -> None:
        self.body("## Decisions\n\n1. **Flat** - the user.\n\n## Where it stands\n\nOne flat folder.\n")

        self.assertEqual(["q-0001 holds `## Where it stands` after `## Decisions`, against the form"], self.form())

    def test_a_section_twice_is_named(self) -> None:
        self.body("## Where it stands\n\nOne.\n\n## Where it stands\n\nTwo.\n")

        self.assertEqual(["q-0001 holds `## Where it stands` twice, against the form"], self.form())

    def test_a_heading_in_a_fenced_block_is_text_and_one_after_it_is_not(self) -> None:
        self.body("## Where it stands\n\n```md\n~~~\n## Not a section\n```\n\n## Notes\n")

        self.assertEqual(["q-0001 holds `## Notes`, a section against the form"], self.form())

    def test_code_on_one_line_opens_no_fence(self) -> None:
        self.body("## Where it stands\n\n```x``` is code\n\n## Notes\n")

        self.assertEqual(["q-0001 holds `## Notes`, a section against the form"], self.form())

    def test_the_evidence_line_last_with_its_file_is_the_form(self) -> None:
        self.evidence()
        self.body("## Where it stands\n\nOne flat folder.\n\nEvidence: [q-0001](evidence/q-0001.md)\n")

        self.assertEqual([], self.problems())

    def test_the_evidence_line_before_a_section_is_not_last(self) -> None:
        self.evidence()
        self.body("Evidence: [q-0001](evidence/q-0001.md)\n\n## Where it stands\n\nOne.\n")

        self.assertEqual(["q-0001 holds its evidence line before its end, against the form"], self.form())

    def test_the_evidence_line_twice_is_named(self) -> None:
        self.evidence()
        self.body("## Where it stands\n\nOne.\n\nEvidence: [q-0001](evidence/q-0001.md)\nEvidence: [q-0001](evidence/q-0001.md)\n")

        self.assertEqual(["q-0001 names its evidence twice, against the form"], self.form())

    def test_an_evidence_line_labelled_otherwise_is_named_as_such(self) -> None:
        self.evidence()
        self.body("## Where it stands\n\nOne.\n\nEvidence: [the trial](evidence/q-0001.md)\n")

        self.assertEqual(["q-0001 labels its evidence line other than by its id, against the form"], self.form())

    def test_an_evidence_line_whose_file_is_missing_is_named(self) -> None:
        self.body("## Where it stands\n\nOne.\n\nEvidence: [q-0001](evidence/q-0001.md)\n")

        self.assertEqual([f"q-0001 names {STORE}/evidence/q-0001.md, which does not exist, against the form"], self.form())

    def test_an_evidence_file_no_line_names_is_named(self) -> None:
        self.evidence()
        self.body("## Where it stands\n\nOne.\n")

        self.assertEqual(["q-0001 has evidence beside it and no line naming it, against the form"], self.form())

    def test_an_evidence_file_with_no_entry_is_named(self) -> None:
        self.evidence("q-0099")

        self.assertEqual([f"{STORE}/evidence/q-0099.md is evidence of no entry, against the form"], self.form())

    def test_an_evidence_file_is_no_entry(self) -> None:
        self.evidence()
        self.body("## Where it stands\n\nOne.\n\nEvidence: [q-0001](evidence/q-0001.md)\n")

        self.assertEqual([], self.problems())

    def test_a_body_against_the_form_fails_the_run(self) -> None:
        self.body("A paragraph nobody headed.\n")

        status, _ = self.run_check()

        self.assertNotEqual(0, status)


class AnOwnerNamedByItsIdAlone(Store):
    """An owner written by an older `assign` names its ticket by the id alone, against the entry
    file's "Never an id alone"; the check names it, and the store's one-time bringing to the form
    mends it — a finding, since the lines predate the rule's reach into the store's parts."""

    def owned(self, owner: str) -> None:
        self.place("q-0001-which-store-holds-the-questions", "Which store holds the questions?", {"state": "open", "owner": owner})

    def named_alone(self) -> list[str]:
        return [note.finding for note in questions.check(self.root).findings if "by its id alone" in note.finding]

    def test_an_owner_named_by_its_id_alone_is_a_finding_naming_its_slug(self) -> None:
        self.owned("[01-0001](../tickets/01-0001-the-store.md)")

        self.assertEqual(["q-0001's owner names 01-0001 by its id alone, its slug the-store missing; bring_to_form.py mends it"], self.named_alone())
        self.assertEqual([], self.problems())

    def test_an_owner_named_with_its_slug_is_not(self) -> None:
        self.owned("[01-0001 the-store](../tickets/01-0001-the-store.md)")

        self.assertEqual([], self.named_alone())

    def test_an_owner_whose_file_bears_no_record_id_is_not(self) -> None:
        self.write("docs/notes.md", "# Notes\n")
        self.owned("[notes](../notes.md)")

        self.assertEqual([], self.named_alone())

    def test_the_id_and_slug_are_read_from_the_linked_file_and_none_where_nothing_is_to_mend(self) -> None:
        self.assertEqual(("01-0001", "the-store"), questions.owner_named_alone("[01-0001](../tickets/done/01-0001-the-store.md)"))
        self.assertEqual(("01-0040.0060", "seeded-roots"), questions.owner_named_alone("[01-0040.0060](../tickets/01-0040.0060-seeded-roots.md)"))
        self.assertEqual(("01-0001", "the-store"), questions.owner_named_alone("[01-0001](../tickets/01-0001-the-store.md#1.2-a)"))
        self.assertIsNone(questions.owner_named_alone("[01-0001 the-store](../tickets/01-0001-the-store.md)"))
        self.assertIsNone(questions.owner_named_alone("[notes](../notes.md)"))


class WhereItStands(Store):
    """A question a ticket answers carries its `Where it stands` (q-0037.0009.0017, decision 2): the
    top of the work an owner owns, read from the store's own parts, is named while it lacks one."""

    OWNER = "[01-0001](../tickets/01-0001-the-store.md)"

    def unstated(self) -> list[str]:
        return [
            note.finding
            for note in questions.check(self.root).findings
            if "Where it stands" in note.finding
        ]

    def own(self, stem: str, question: str, body: str = "", **parts: str) -> None:
        name = self.place(stem, question, {**parts, "owner": self.OWNER})
        if body:
            self.write(name, (self.root / name).read_text(encoding="utf-8") + "\n" + body)

    def test_an_owned_open_question_without_one_is_a_finding(self) -> None:
        self.own("q-0001-which-store-holds-the-questions", "Which store holds the questions?", state="open")

        found = self.unstated()

        self.assertEqual(["q-0001 is answered by 01-0001 and has no Where it stands"], found)
        self.assertEqual([], self.problems())

    def test_one_that_carries_it_is_not(self) -> None:
        self.own(
            "q-0001-which-store-holds-the-questions",
            "Which store holds the questions?",
            "## Where it stands\n\nOne flat folder.\n",
            state="open",
        )

        self.assertEqual([], self.unstated())

    def test_a_child_its_owner_also_owns_is_held_by_the_parent_picture(self) -> None:
        self.own("q-0001-which-store-holds-the-questions", "Which store holds the questions?", state="open")
        self.own("q-0001.0001-what-an-entry-holds", "What an entry holds?", **{"part of": "q-0001", "state": "open"})

        found = self.unstated()

        self.assertEqual(1, len(found), found)
        self.assertTrue(found[0].startswith("q-0001 "), found)

    def test_a_closed_owned_question_stands_on_its_answer(self) -> None:
        self.own(
            "q-0001.0001-what-an-entry-holds",
            "What an entry holds?",
            **{"part of": "q-0001", "state": "closed:moot", "answer": "gone"},
        )

        self.assertEqual([], self.unstated())

    def test_it_leaves_the_exit_status_at_zero(self) -> None:
        self.own("q-0001-which-store-holds-the-questions", "Which store holds the questions?", state="open")

        status, report = self.run_check()

        self.assertEqual(0, status)
        self.assertTrue(report["findings"])


class TheMaintainer(Store):
    def test_leaves_the_tree_byte_identical_even_with_findings_and_diagnostics(self) -> None:
        self.write(SESSIONS, "s-alpha running 2000-01-01 q-0001.0001\n")
        self.place("q-0003-an-orphan", "An orphan?", {"part of": "q-0009", "state": "open"})
        untouched = self.snapshot()

        self.run_check()

        self.assertEqual(untouched, self.snapshot())

    def test_an_entry_it_cannot_read_fails_the_run_and_is_named(self) -> None:
        (self.root / STORE / "q-0003-unreadable.md").write_bytes(b"# q-0003 Unreadable\n\n- **state** \xff\n")

        status, report = self.run_check()

        self.assertEqual(1, status)
        self.assertEqual([f"{STORE}/q-0003-unreadable.md"], [passed.get("record") for passed in report["skipped"]])

    def test_a_call_without_its_mode_is_refused(self) -> None:
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            status = questions.main([], root=self.root)

        self.assertEqual(2, status)
        self.assertIn("--check", said.getvalue())


class Rendered(Store):
    """A fixed store with two roots of open work, one closed root, and three sessions.

        q-0001 Which store holds the questions?          open
          q-0002 What an entry holds?                    open, lean
            q-0004 Which parts are optional?             open      <- s-alpha
              q-0008 Is the lean optional?               decided, suspect
            q-0005 Is the id a path?                     decided
            q-0006 Is the directory partitioned by root? deferred
          q-0003 How is a subtree archived?              open
            q-0007 Who moves a subtree?                  open
              q-0013 Does the mover repair links?        decided, suspect
            q-0009 Are twins found by embeddings?        deferred
        q-0010 How do sessions reach each other?         open      <- s-beta
        q-0011 Is height depth?                          pruned
        q-0012 (in done/)

    Its children keep the flat ids every store held before an id said where it sits (the user,
    2026-10-03): they still read, and a call that opens or renames under them gives nested ones.
    """

    def seed(self) -> None:
        self.place("q-0001-which-store-holds-the-questions", "Which store holds the questions?", {"state": "open"})
        self.write("docs/record.md", "# A record\n")
        decided = "[the record](../record.md) — the user, 2026-09-29"
        self.question("q-0002-what-an-entry-holds", "What an entry holds?", "q-0001", lean="eight parts")
        self.question("q-0003-how-is-a-subtree-archived", "How is a subtree archived?", "q-0001")
        self.question("q-0004-which-parts-are-optional", "Which parts are optional?", "q-0002")
        self.question("q-0005-is-the-id-a-path", "Is the id a path?", "q-0002", "closed:decided", decided)
        self.question(
            "q-0006-is-the-directory-partitioned-by-root",
            "Is the directory partitioned by root?",
            "q-0002",
            "closed:deferred",
            "until a listing is unreadable, meanwhile flat",
        )
        self.question("q-0007-who-moves-a-subtree", "Who moves a subtree?", "q-0003")
        self.question(
            "q-0008-is-the-lean-optional", "Is the lean optional?", "q-0004", "closed:decided, suspect", decided
        )
        self.question(
            "q-0009-are-twins-found-by-embeddings",
            "Are twins found by embeddings?",
            "q-0003",
            "closed:deferred",
            "until a place to run, meanwhile word match",
        )
        self.question("q-0010-how-do-sessions-reach-each-other", "How do sessions reach each other?")
        self.question("q-0011-is-height-depth", "Is height depth?", None, "closed:pruned", "height was abstraction")
        self.question("q-0012-an-archived-one", "An archived one?", None, "closed:moot", "gone", folder=f"{STORE}/done")
        self.question(
            "q-0013-does-the-mover-repair-links",
            "Does the mover repair links?",
            "q-0007",
            "closed:decided, suspect",
            decided,
        )
        self.write(
            SESSIONS,
            "s-alpha running 2026-09-29T11:30Z q-0004 q-0002,q-0001\n"
            "s-beta running 2026-09-29T11:00Z q-0010\n"
            "s-gamma ended 2026-09-28 q-0003\n",
        )

    def question(
        self,
        stem: str,
        text: str,
        parent: str | None = None,
        state: str = "open",
        answer: str | None = None,
        lean: str | None = None,
        folder: str = STORE,
    ) -> None:
        parts = {"part of": parent, "state": state, "answer": answer, "lean": lean}
        self.place(stem, text, {name: value for name, value in parts.items() if value is not None}, folder)

    def said(self, *argv: str) -> tuple[int, str]:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            status = questions.main(list(argv), root=self.root, today=TODAY, now=NOW)
        return status, out.getvalue()

    def section(self, text: str, heading: str) -> str:
        """The lines under one heading of the rendering, up to the next blank line."""
        after = text.split(heading, 1)[1]
        return after.split("\n\n", 1)[0]


class TheWindow(Rendered):
    """What stands below the head: the rest of the window, titles whole."""

    def drawn(self, tag: str = "s-alpha") -> str:
        return self.said("--window", "--session", tag, "--full")[1]

    def test_in_a_linked_worktree_it_says_the_store_is_that_branchs_own_copy(self) -> None:
        _, in_main = self.said("--window", "--session", "s-alpha")
        shutil.rmtree(self.root / ".git", ignore_errors=True)
        (self.root / ".git").write_text("gitdir: D:/elsewhere/.git/worktrees/side\n", encoding="utf-8")

        _, in_worktree = self.said("--window", "--session", "s-alpha", "--full")

        self.assertNotIn("its own branch's copy of the store", in_main)
        self.assertIn("this worktree reads and writes its own branch's copy of the store", in_worktree)

    def test_what_was_settled_on_the_path_is_shown_and_no_lean_off_it(self) -> None:
        self.place("q-0003-who-writes-it", "Who writes it?", {"part of": "q-0001", "state": "open", "lean": "the script"})

        text = self.drawn()

        self.assertEqual(["  q-0002 eight parts"], self.section(text, "what was last settled on the way here:\n").splitlines())
        self.assertNotIn("the script", text)

    def test_every_child_of_the_path_is_listed_nearest_first_a_closed_one_with_its_kind_a_finished_one_left_out(self) -> None:
        self.assertEqual(
            [
                "  under q-0004: q-0008 Is the lean optional? (decided, suspect)",
                "  under q-0002: q-0006 Is the directory partitioned by root? (deferred)",
                "  under q-0001: q-0003 How is a subtree archived?",
            ],
            self.section(self.drawn(), "questions beside your path:\n").splitlines(),
        )

    def test_those_deeper_are_counted_and_drawn_by_the_tree(self) -> None:
        text = self.drawn()
        _, under = self.said("--tree", "q-0003")

        self.assertNotIn("q-0007", text)
        self.assertIn("open under q-0001: 4; `--tree q-N` draws any part", text)
        self.assertIn("q-0007", under)

    def test_a_root_of_hundreds_of_open_questions_leaves_a_window_a_host_shows_whole(self) -> None:
        for n in range(300):
            self.place(f"q-9{n:03}-one-of-many", f"One of many, the {n}th of them?",
                       {"part of": "q-0003", "state": "open", "lean": "as it was said at length " * 12})

        self.assertLess(len(self.drawn()), 10_000)

    def test_shows_a_suspect_anywhere_under_the_root_and_no_other_closed_entry_off_the_path(self) -> None:
        text = self.drawn()

        self.assertEqual("  q-0013 Does the mover repair links?", self.section(text, "in doubt under this root:\n"))
        self.assertNotIn("q-0009", text)
        self.assertNotIn("q-0012", text)

    def test_gives_one_line_to_each_other_root(self) -> None:
        self.assertEqual("  q-0010 How do sessions reach each other?", self.section(self.drawn(), "other roots:\n"))

    def test_names_where_the_session_stood_lately(self) -> None:
        self.assertIn("you stood lately on: q-0002 What an entry holds?; q-0001 Which store holds the questions?\n", self.drawn())

    def test_a_section_with_no_line_is_not_drawn(self) -> None:
        text = self.drawn("s-beta")

        for heading in ("what was last settled", "questions beside", "in doubt", "you stood lately", "the rest of"):
            self.assertNotIn(heading, text)
        self.assertIn("other roots:", text)


class TheHead(Rendered):
    """What a session acts on stands inside what a host shows of a text past its cap; what does not
    fit there is counted there and listed below."""

    OWNER = "[01-0001 the-work](../tickets/01-0001-the-work.md)"
    END = "cut here? the whole: `questions.py --window --session <tag> --full`"

    def head(self, tag: str = "s-alpha", before: str = "") -> list[str]:
        return self.split(tag, before)[0].splitlines()

    def split(self, tag: str = "s-alpha", before: str = "") -> tuple[str, str]:
        """The window's head with what leads it, its last line included, and the rest."""
        above, below = questions.window(self.root, tag, full=True, before=before).split(self.END)
        return above + self.END, below

    def asking(self, count: int) -> None:
        """Questions under s-alpha's own, each waiting on the person."""
        for n in range(count):
            self.place(f"q-8{n:03}-which-of-the-many-waits", f"Which of the many waits on the person is the one numbered {n} of them all?",
                       {"part of": "q-0004", "state": "open", "asks": "the person, 2026-09-29"})

    def running(self, count: int, holder: int | None = None) -> None:
        """Other sessions beside s-alpha, one of them holding a unit."""
        self.place("q-0007-who-moves-a-subtree", "Who moves a subtree?", {"part of": "q-0003", "state": "open", "owner": self.OWNER})
        rows = "".join(f"s-{n:03}-with-a-tag-as-long-as-a-hosts-own-id running 2026-09-29T11:00Z q-0010{' holds q-0007' if n == holder else ''}\n" for n in range(count))
        self.write(SESSIONS, "s-alpha running 2026-09-29T11:30Z q-0004\n" + rows)

    def counts(self, text: str, heading: str) -> tuple[int, int, int]:
        """How many a heading says there are, how many here and how many further down."""
        said = re.search(rf"^{heading}, (\d+)(?: — (\d+) here, (\d+) further down)?:$", text, re.M)
        self.assertIsNotNone(said, text)
        every = int(said[1])
        return every, int(said[2] or every), int(said[3] or 0)

    def test_it_says_who_the_session_is_the_question_it_is_on_and_the_path_above_nearest_first(self) -> None:
        self.assertEqual(
            [
                "session: s-alpha",
                "on: q-0004 Which parts are optional?",
                "above it, nearest first: q-0002 What an entry holds? › q-0001 Which store holds the questions?",
                "",
                "other running sessions, 1:",
                "  s-beta · q-0010 How do sessions reach each other?",
                "",
                self.END,
            ],
            self.head(),
        )

    def test_a_session_that_bears_a_name_is_named_by_it_beside_its_tag(self) -> None:
        self.write(SESSIONS, "s-alpha running 2026-09-29T11:30Z q-0004 as Keeper\ns-beta running 2026-09-29T11:00Z q-0010 as Voice\n")

        head = self.head()

        self.assertEqual("Keeper · s-alpha", head[0])
        self.assertIn("  Voice s-beta · q-0010 How do sessions reach each other?", head)

    def test_a_closed_position_is_said_under_the_question_and_a_suspect_one_is_to_be_re_read(self) -> None:
        self.write(SESSIONS, "s-alpha running 2026-09-29T11:30Z q-0006\n")
        closed = self.head()
        self.write(SESSIONS, "s-alpha running 2026-09-29T11:30Z q-0008\n")
        suspect = self.head()

        self.assertEqual("    this question is closed: move with `at` before you work", closed[2])
        self.assertEqual("    this question is closed and suspect: re-read its answer, or move with `at` before you work", suspect[2])

    def test_a_closed_question_on_the_path_is_marked_and_a_suspect_one_as_such(self) -> None:
        decided = "[the record](../record.md) — the user, 2026-09-29"
        self.question("q-0002-what-an-entry-holds", "What an entry holds?", "q-0001", "closed:decided", decided)
        self.question("q-0001-which-store-holds-the-questions", "Which store holds the questions?", None, "closed:decided, suspect", decided)

        self.assertIn(
            "above it, nearest first: q-0002 What an entry holds? (closed) › q-0001 Which store holds the questions? (closed, suspect)",
            self.head(),
        )

    def test_the_unit_is_this_same_question_or_named_with_its_parent(self) -> None:
        self.place("q-0004-which-parts-are-optional", "Which parts are optional?", {"part of": "q-0002", "state": "open", "owner": self.OWNER})
        self.running(0)
        for held, said in (
            ("q-0004", "holds: this same question · 01-0001 the-work"),
            ("q-0007", "holds: q-0007 Who moves a subtree?, under q-0003 How is a subtree archived? · 01-0001 the-work"),
        ):
            with self.subTest(held=held):
                self.write(SESSIONS, f"s-alpha running 2026-09-29T11:30Z q-0004 holds {held}\n")

                self.assertEqual(said, self.head()[2])

    def test_the_waits_and_the_sessions_that_do_not_fit_are_counted_there_and_stand_whole_below(self) -> None:
        self.asking(40)
        self.running(30)

        head, below = self.split()
        waits, here, further = self.counts(head, questions.WAITS)
        others, seated, unseated = self.counts(head, questions.ELSEWHERE)

        self.assertLessEqual(len(head), questions.HEAD_ROOM)
        self.assertEqual((40, 30), (waits, others))
        self.assertGreaterEqual(here, 1, "a wait is kept in the head however many sessions run")
        self.assertEqual((40 - here, 30 - seated), (further, unseated))
        self.assertEqual(here, head.count("  q-8"))
        self.assertEqual(further, self.section(below, "the rest of what waits on the person:").count("is the one numbered"))
        self.assertEqual(further, self.section(below, "the rest of what waits on the person:").count("of them all?"), "whole")
        self.assertEqual(unseated, self.section(below, "the rest of the running sessions:").count("How do sessions reach each other?"))

    def test_the_head_is_filled_as_far_as_a_row_still_fits(self) -> None:
        self.asking(40)

        head, _ = self.split()

        self.assertGreater(len(head), questions.HEAD_ROOM - 100)

    def test_where_the_sessions_do_not_all_fit_the_one_holding_a_unit_does(self) -> None:
        self.running(30, holder=29)

        self.assertIn("  s-029-with-a-tag-as-long-as-a-hosts-own-id · q-0010 How do sessions reach each other? · holds q-0007 Who moves a subtree?", self.head())

    def test_the_row_kept_for_a_wait_costs_a_session_with_no_unit_its_place_never_the_one_holding_one(self) -> None:
        self.asking(3)
        for count in range(8, 26):
            with self.subTest(sessions=count):
                self.running(count, holder=count - 1)

                self.assertTrue(any("holds q-0007" in row for row in self.head()))

    def test_where_the_session_stood_lately_is_named_whole(self) -> None:
        long = "Which of the many things a session once stood on is the one whose words run well past sixty characters?"
        self.place("q-0014-which-of-the-many-things", long, {"part of": "q-0010", "state": "open"})
        self.write(SESSIONS, "s-alpha running 2026-09-29T11:30Z q-0004 q-0014\n")

        self.assertIn(f"you stood lately on: q-0014 {long}", self.split()[1])

    def test_what_stands_before_the_window_is_counted_against_the_room(self) -> None:
        self.asking(40)

        head, _ = self.split(before="n" * 400)

        self.assertTrue(head.startswith("n" * 400 + "\n\nsession: s-alpha\n"))
        self.assertLessEqual(len(head), questions.HEAD_ROOM)
        self.assertGreater(len(head), questions.HEAD_ROOM - 100)

    def test_a_long_text_stands_after_the_head_and_the_rest_waits_for_the_next_message(self) -> None:
        self.asking(3)
        long = "n" * 8_000
        questions.window(self.root, "s-alpha")
        self.place("q-0014-one-more", "One more?", {"part of": "q-0010", "state": "open"})
        self.place("q-0015-one-beside", "One beside?", {"part of": "q-0004", "state": "open"})

        said = questions.window(self.root, "s-alpha", before=long)
        head, below = said.split(self.END)

        self.assertTrue(head.startswith("session: s-alpha\non: q-0004 Which parts are optional?\n"))
        self.assertLessEqual(len(head + self.END), questions.HEAD_ROOM)
        self.assertEqual(3, head.count("  q-8"))
        self.assertTrue(below.startswith(f"\n\n{long}\n\n"))
        self.assertNotIn("other roots:", below)
        self.assertRegex(below, r"🎫 \d+ .*❓ \d+")
        self.assertLess(len(said), questions.HOST_ROOM, "the host cuts neither")
        for name in ("q-0014-one-more", "q-0015-one-beside"):
            (self.root / questions.STORE / f"{name}.md").unlink()
        self.assertIn("other roots:", questions.window(self.root, "s-alpha"), "the next is drawn whole though the store is back as the last whole one showed it")

    def test_the_head_gives_way_to_a_text_near_the_hosts_cap_and_counts_what_it_leaves_out(self) -> None:
        self.asking(40)

        said = questions.window(self.root, "s-alpha", before="n" * 8_100)

        self.assertLess(len(said), questions.HOST_ROOM)
        every, here, further = self.counts(said, questions.WAITS)
        self.assertEqual(40, here + further)
        self.assertGreater(here, 0)

    def test_where_there_is_no_store_the_text_is_still_handed_on(self) -> None:
        shutil.rmtree(self.root / questions.STORE)

        self.assertTrue(questions.window(self.root, "s-alpha", before="a notice").startswith("a notice\n\nno store at"))

    def test_an_unchanged_window_is_one_line_led_by_the_same_text(self) -> None:
        questions.window(self.root, "s-alpha")

        self.assertTrue(questions.window(self.root, "s-alpha", before="n" * 8_000).startswith("n" * 8_000 + "\n\nwindow unchanged"))

    def test_a_position_and_a_unit_the_store_does_not_hold_are_none(self) -> None:
        self.write(SESSIONS, "s-alpha running 2026-09-29T11:30Z q-0999 holds q-0998\n")

        head = self.head()

        self.assertEqual("on: no question yet — the first `at` call places you", head[1])
        self.assertFalse(any(line.startswith("holds:") for line in head))

    def test_a_long_title_is_cut_at_a_word_and_stands_whole_below_where_it_is_listed(self) -> None:
        self.asking(1)

        head, below = self.split()

        self.assertIn("  q-8000 Which of the many waits on the person is the one numbered 0 of…", head)
        self.assertIn("under q-0004: q-8000 Which of the many waits on the person is the one numbered 0 of them all?", below)


class TheCounters(Rendered):
    """The window's last line: open tickets, open questions and straw dogs, each with what came and
    went since the session's previous window, matched by name."""

    TICKET = "docs/tickets/01-0010-a-first-ticket.md"
    DOGS = "docs/note.md"

    def counted(self) -> tuple[str, dict[str, tuple[int, int, int]]]:
        """A window drawn for s-alpha, and its counters as `{glyph: (total, came, went)}`."""
        _, text = self.said("--window", "--session", "s-alpha")
        line = [said for said in text.splitlines() if said.startswith("🎫")][0]
        counts = {}
        for part in line.split(" · "):
            said = re.fullmatch(r"(\S+) (\d+)(?: \((?:\+(\d+))?(?:-(\d+))?\))?", part)
            self.assertIsNotNone(said, f"a counter out of form: {part!r}")
            self.assertNotIn("()", part)
            glyph, total, came, went = said.groups()
            counts[glyph] = (int(total), int(came or 0), int(went or 0))
        return text, counts

    def dogs(self, *questions_bound: str) -> None:
        self.write(self.DOGS, "".join(f'<straw-dog question="{bound}">a claim</straw-dog>\n' for bound in questions_bound))

    def test_the_first_window_gives_the_totals_alone(self) -> None:
        self.write(self.TICKET, "# A first ticket\n")
        self.dogs("q-0001")

        text, counts = self.counted()

        self.assertIn("🎫 1 · ❓ 6 · 🐕 1\n", text + "\n", "nothing to compare, so nothing said of it")
        self.assertEqual({"🎫": (1, 0, 0), "❓": (6, 0, 0), "🐕": (1, 0, 0)}, counts)

    def test_a_move_is_written_in_brackets_and_none_is_written_as_nothing(self) -> None:
        self.write(self.TICKET, "# A first ticket\n")
        self.counted()
        (self.root / self.TICKET).unlink()
        self.write("docs/tickets/01-0020-a-second-ticket.md", "# A second ticket\n")
        self.write("docs/tickets/01-0030-a-third-ticket.md", "# A third ticket\n")

        text, _ = self.counted()

        self.assertIn("🎫 2 (+2-1) · ❓ 6 · 🐕 0\n", text + "\n")

    def test_a_ticket_minted_a_question_opened_and_a_straw_dog_wrapped_each_come(self) -> None:
        self.counted()
        self.write(self.TICKET, "# A first ticket\n")
        self.question("q-0014-who-counts", "Who counts?", "q-0010")
        self.dogs("q-0010")

        _, counts = self.counted()

        self.assertEqual({"🎫": (1, 1, 0), "❓": (7, 1, 0), "🐕": (1, 1, 0)}, counts)

    def test_a_ticket_closed_a_question_decided_and_a_straw_dog_removed_each_go(self) -> None:
        self.write(self.TICKET, "# A first ticket\n")
        self.dogs("q-0010")
        self.counted()
        (self.root / self.TICKET).unlink()
        self.question("q-0007-who-moves-a-subtree", "Who moves a subtree?", "q-0003", "closed:decided", "[the record](../record.md) — the user, 2026-09-29")
        self.dogs()

        _, counts = self.counted()

        self.assertEqual({"🎫": (0, 0, 1), "❓": (5, 0, 1), "🐕": (0, 0, 1)}, counts)

    def test_one_going_as_another_comes_reads_as_both(self) -> None:
        self.write(self.TICKET, "# A first ticket\n")
        self.dogs("q-0001")
        self.counted()
        (self.root / self.TICKET).unlink()
        self.write("docs/tickets/01-0020-a-second-ticket.md", "# A second ticket\n")
        self.dogs("q-0010")

        _, counts = self.counted()

        self.assertEqual((1, 1, 1), counts["🎫"])
        self.assertEqual((1, 1, 1), counts["🐕"])

    def test_a_straw_dog_moved_while_no_entry_did_shows_on_the_unchanged_line(self) -> None:
        self.counted()
        self.dogs("q-0001")

        text, counts = self.counted()

        self.assertTrue(text.startswith("window unchanged"), text)
        self.assertEqual((1, 1, 0), counts["🐕"])

    def test_a_readme_and_an_archived_ticket_are_not_counted(self) -> None:
        self.write("docs/tickets/README.md", "# The project's own notes\n")
        self.write("docs/tickets/done/01-0005-an-old-ticket.md", "# An old ticket\n")

        _, counts = self.counted()

        self.assertEqual(0, counts["🎫"][0])

    def test_a_window_after_a_compaction_still_compares(self) -> None:
        self.counted()
        sessions.forget_window(self.root, "s-alpha")
        self.write(self.TICKET, "# A first ticket\n")

        _, counts = self.counted()

        self.assertEqual((1, 1, 0), counts["🎫"])

    def test_a_record_whose_size_and_time_did_not_move_is_not_read_again(self) -> None:
        self.dogs("q-0001")
        self.counted()
        path = self.root / self.DOGS
        moment = path.stat()
        self.dogs("q-0003")
        os.utime(path, ns=(moment.st_atime_ns, moment.st_mtime_ns))

        _, counts = self.counted()

        self.assertEqual((1, 0, 0), counts["🐕"], "the cache answered for the unmoved record")


class TheCount(Rendered):
    """A struck question carries its count on its line of the tree, and the wake reads the most struck first."""

    def strike(self, stem: str, question: str, count: int, parent: str | None = None, state: str = "open",
               folder: str = STORE) -> None:
        parts = {"part of": parent, "state": state, "answer": "gone" if state != "open" else None}
        parts = {name: value for name, value in parts.items() if value is not None}
        self.place(stem, question, parts | {"struck": f"{count}, last 2026-09-29T12:00Z"}, folder)

    def test_a_struck_line_of_the_tree_shows_its_count_an_unstruck_one_none_and_the_window_neither(self) -> None:
        self.strike("q-0010-how-do-sessions-reach-each-other", "How do sessions reach each other?", 2)

        _, tree = self.said("--tree")
        _, window = self.said("--window", "--session", "s-alpha", "--full")

        self.assertIn("q-0010 [open] How do sessions reach each other? (struck 2)", tree)
        self.assertNotIn("struck", next(line for line in tree.splitlines() if "q-0003" in line))
        self.assertNotIn("struck", window)

    def test_the_wake_reads_the_most_struck_open_questions_first(self) -> None:
        self.strike("q-0007-who-moves-a-subtree", "Who moves a subtree?", 1, parent="q-0003")
        self.strike("q-0010-how-do-sessions-reach-each-other", "How do sessions reach each other?", 3)
        self.strike("q-0011-is-height-depth", "Is height depth?", 9, state="closed:moot")
        self.strike("q-0012-an-archived-one", "An archived one?", 9, state="closed:moot", folder=f"{STORE}/done")

        _, text = self.said("--wake", "--session", "s-alpha")

        ranked = self.section(text, "most struck, open:").splitlines()[1:]
        self.assertEqual(["q-0010", "q-0007"], [line.split()[0] for line in ranked])
        self.assertTrue(text.index("most struck, open:") < text.index("sessions:"), "it opens the read")

    def test_the_wake_and_a_start_after_a_compaction_carry_the_short_window(self) -> None:
        for text in (self.said("--wake", "--session", "s-alpha")[1], questions._started(self.root, "s-alpha", "compact", NOW)):
            self.assertIn("open under q-0001: 4; `--tree q-N` draws any part", text)


class TheTree(Rendered):
    def test_draws_every_live_root_and_everything_under_it_indented_in_the_walks_order(self) -> None:
        status, text = self.said("--tree")

        self.assertEqual(0, status)
        self.assertEqual(
            [
                "q-0001 [open] Which store holds the questions?",
                "  q-0002 [open] What an entry holds?  ~ eight parts",
                "    q-0004 [open] Which parts are optional?",
                "      q-0008 [closed:decided, suspect] Is the lean optional?",
                "    q-0006 [closed:deferred] Is the directory partitioned by root?",
                "  q-0003 [open] How is a subtree archived?",
                "    q-0007 [open] Who moves a subtree?",
                "      q-0013 [closed:decided, suspect] Does the mover repair links?",
                "    q-0009 [closed:deferred] Are twins found by embeddings?",
                "q-0010 [open] How do sessions reach each other?",
            ],
            text.splitlines(),
        )

    def test_under_one_question_draws_that_subtree_alone(self) -> None:
        _, text = self.said("--tree", "q-0003")

        self.assertEqual(
            [
                "q-0003 [open] How is a subtree archived?",
                "  q-0007 [open] Who moves a subtree?",
                "    q-0013 [closed:decided, suspect] Does the mover repair links?",
                "  q-0009 [closed:deferred] Are twins found by embeddings?",
            ],
            text.splitlines(),
        )

    def test_under_a_question_no_live_entry_holds_is_refused(self) -> None:
        status, text = self.said("--tree", "q-0012")

        self.assertEqual(2, status)
        self.assertIn("q-0012", text)


class TheWalk(Rendered):
    """The tree is walked by *part of*, siblings by when they were opened: those that never said
    first, in their old positions, then by `opened`, then by id (01-0010.0250.0100)."""

    def test_siblings_that_say_when_they_opened_follow_those_that_do_not_in_that_order(self) -> None:
        self.question("q-0014-opened-second", "Opened second?", "q-0010")
        self.question("q-0015-opened-first", "Opened first?", "q-0010")
        self.question("q-0016-opened-never", "Opened never?", "q-0010")
        self.write(
            f"{STORE}/q-0014-opened-second.md",
            entry("q-0014", "Opened second?", {"part of": "q-0010", "state": "open", "opened": "2026-09-29T10:00:05Z"}),
        )
        self.write(
            f"{STORE}/q-0015-opened-first.md",
            entry("q-0015", "Opened first?", {"part of": "q-0010", "state": "open", "opened": "2026-09-29T10:00:01Z"}),
        )

        _, text = self.said("--tree", "q-0010")

        self.assertEqual(
            [
                "q-0010 [open] How do sessions reach each other?",
                "  q-0016 [open] Opened never?",
                "  q-0015 [open] Opened first?",
                "  q-0014 [open] Opened second?",
            ],
            text.splitlines(),
        )

    def test_a_question_is_within_another_by_part_of_whatever_its_id_says(self) -> None:
        index = questions.read_store(self.root).index

        self.assertTrue(questions._within(index, "q-0013", "q-0003"))
        self.assertTrue(questions._within(index, "q-0003", "q-0003"))
        self.assertFalse(questions._within(index, "q-0003", "q-0003", strictly=True))
        self.assertFalse(questions._within(index, "q-0013", "q-0002"))

    def test_an_opened_that_cannot_be_read_is_reported(self) -> None:
        self.write(
            f"{STORE}/q-0010-how-do-sessions-reach-each-other.md",
            entry("q-0010", "How do sessions reach each other?", {"state": "open", "opened": "yesterday"}),
        )

        self.assertIn("opened is `yesterday`, not `<YYYY-MM-DDTHH:MM:SSZ>`", [note.problem for note in questions.check(self.root).diagnostics])


class ItsOutput(Rendered):
    def test_is_utf8_whatever_the_consoles_encoding_so_any_title_prints(self) -> None:
        self.place("q-0010-how-do-sessions-reach-each-other", "How do sessions reach each other → remotely?", {"state": "open"})
        raw = io.BytesIO()
        console = io.TextIOWrapper(raw, encoding="cp1252")

        with contextlib.redirect_stdout(console):
            status = questions.main(["--tree", "q-0010"], root=self.root, today=TODAY)
            console.flush()

        self.assertEqual(0, status)
        self.assertIn("each other → remotely?", raw.getvalue().decode("utf-8"))


class Declared(Rendered):
    """The writer over the fixed store, as s-alpha at q-0004 calls it: written whole, or refused
    with its reason and nothing written."""

    def call(self, *argv: str, session: str | None = "s-alpha", now: datetime = NOW) -> tuple[int, str]:
        said, complained = io.StringIO(), io.StringIO()
        tagged = [*argv, "--session", session] if session else list(argv)
        with contextlib.redirect_stdout(said), contextlib.redirect_stderr(complained):
            status = questions.main(tagged, root=self.root, today=TODAY, now=now)
        return status, said.getvalue() + complained.getvalue()

    def called(self, *argv: str) -> str:
        status, said = self.call(*argv)
        self.assertEqual(0, status, said)
        return said

    def assertRefused(self, reason: str, *argv: str, session: str | None = "s-alpha") -> None:
        untouched = self.snapshot()

        status, said = self.call(*argv, session=session)

        self.assertEqual(2, status, said)
        self.assertIn(reason, said)
        self.assertEqual(untouched, self.snapshot())

    def entry_text(self, stem: str) -> str:
        return self.read(f"{STORE}/{stem}.md")

    def part(self, stem: str, name: str) -> str | None:
        found = [line.split("** ", 1)[1] for line in self.entry_text(stem).splitlines() if line.startswith(f"- **{name}** ")]
        return found[0] if found else None

    def own_line(self) -> str:
        return next(line for line in session_lines(self.root).splitlines() if line.startswith("s-alpha "))


class TheId(Store):
    """An id is `q-` and six characters of RFC 4648's base32, lowercase, a letter and a digit among
    them (docs/architecture.md: "Question store")."""

    def test_a_draw_is_six_base32_characters_holding_a_letter_and_a_digit(self) -> None:
        script = iter("aaaaaa" + "222222" + "a2b3c4")

        self.assertEqual("q-a2b3c4", questions._random_id(lambda _: next(script)))

    def test_the_id_pattern_reads_a_new_id_whole_and_no_word_as_one(self) -> None:
        self.assertEqual("q-2345ab", questions._FIRST_ID.search("[q-2345ab](../questions/q-2345ab.md)").group(0))
        self.assertIsNone(questions._IDENTITY.match("q-values"))

    def test_a_todo_naming_a_new_id_is_bound_to_it(self) -> None:
        import docs_corpus  # noqa: PLC0415

        self.assertEqual("q-7f3k2a", docs_corpus.TODO_QUESTION.match("# TODO q-7f3k2a: when it lands").group(2))

    def test_a_file_named_by_its_id_alone_checks_clean(self) -> None:
        self.write(f"{STORE}/q-7f3k2a.md", entry("q-7f3k2a", "Named by its id?", {"state": "open"}))

        self.assertEqual([], self.problems())


class OpenedAt(Declared):
    """`open` says when, to the second, and never ties a sibling (01-0010.0250.0100)."""

    def opened_of(self, question: str) -> str | None:
        for name in self.listing():
            text = self.read(name)
            if question in text.splitlines()[0]:
                return next((line.split("** ", 1)[1] for line in text.splitlines() if line.startswith("- **opened** ")), None)
        return None

    def listing(self) -> list[str]:
        return [f"{STORE}/{path.name}" for path in (self.root / STORE).glob("*.md")]

    def test_open_writes_when_it_opened(self) -> None:
        self.called("open", "Who reads the window?", "--under", "q-0010")

        self.assertEqual("2026-09-29T12:00:00Z", self.opened_of("Who reads the window?"))

    def test_two_opens_in_one_second_are_a_second_apart_in_the_order_made(self) -> None:
        self.called("open", "First of two?", "--under", "q-0010")
        self.called("open", "Second of two?", "--under", "q-0010")

        self.assertEqual("2026-09-29T12:00:00Z", self.opened_of("First of two?"))
        self.assertEqual("2026-09-29T12:00:01Z", self.opened_of("Second of two?"))
        _, text = self.said("--tree", "q-0010")
        self.assertLess(text.index("First of two?"), text.index("Second of two?"))


class TheCalls(Declared):
    """Each event of a turn is its own call."""

    def test_at_places_the_session(self) -> None:
        self.called("at", "q-0010")

        self.assertEqual("s-alpha running 2026-09-29T12:00Z q-0010 q-0004,q-0002,q-0001", self.own_line())

    def test_at_prints_the_question_it_landed_on_and_the_one_it_left(self) -> None:
        said = self.called("at", "q-0010")

        self.assertIn(
            "at q-0010 How do sessions reach each other? (from q-0004 Which parts are optional?)", said
        )

    def test_at_that_stays_prints_the_question_alone(self) -> None:
        said = self.called("at", "q-0004")

        self.assertIn("at q-0004 Which parts are optional?", said)
        self.assertNotIn("(from", said)
        self.assertNotIn("leaving", said)

    def test_leaving_an_open_question_reminds_to_rewrite_where_it_stands(self) -> None:
        """q-rslc3e decision 7: a session rewrites the question it leaves where the work on it
        stopped, and the call that moves it says so."""
        said = self.called("at", "q-0010")

        self.assertIn("leaving q-0004 Which parts are optional?: if the work on it moved, rewrite its `Where it stands`", said)

    def test_open_draws_an_id_names_the_file_by_it_and_the_words_prints_it_and_leaves_the_session_where_it_stands(self) -> None:
        said = self.called("open", "Is the owner optional?", "--under", "q-0004")

        self.assertIn("opened q-open2a", said)
        self.assertEqual(
            "# q-open2a Is the owner optional?\n\n- **record of** what it intends to become\n"
            "- **part of** q-0004\n- **state** open\n- **opened** 2026-09-29T12:00:00Z\n"
            "- **struck** 0, last 2026-09-29T12:00Z\n",
            self.read(f"{STORE}/q-open2a-is-the-owner-optional.md"),
        )
        self.assertEqual("s-alpha running 2026-09-29T11:30Z q-0004 q-0002,q-0001", self.own_line())

    def test_an_id_already_held_is_drawn_again(self) -> None:
        self.write(f"{STORE}/q-open2a-held-already.md", entry("q-open2a", "Held already?", {"state": "open"}))

        said = self.called("open", "Is the owner optional?", "--under", "q-0004")

        self.assertIn("opened q-open3a", said)
        self.assertTrue((self.root / STORE / "q-open3a-is-the-owner-optional.md").is_file())

    def test_open_writes_the_parents_rung_and_a_parent_without_one_gives_none(self) -> None:
        self.called("rung", "q-0004", "development: a feature, self-improvement: a rule")

        self.called("open", "Is the owner optional?", "--under", "q-0004")
        self.called("open", "Is there a third root?")
        self.called("open", "Who keeps the id?", "--under", "q-0002")

        self.assertEqual(
            "development: a feature, self-improvement: a rule", self.part("q-open2a-is-the-owner-optional", "rung")
        )
        self.assertIsNone(self.part("q-open3a-is-there-a-third-root", "rung"))
        self.assertIsNone(self.part("q-open4a-who-keeps-the-id", "rung"))

    def test_open_under_a_question_no_entry_holds_is_refused_and_writes_nothing(self) -> None:
        self.assertRefused("no entry holds q-0099", "open", "Is the owner optional?", "--under", "q-0099")

    def test_open_between_writes_the_upper_ones_rung(self) -> None:
        self.called("rung", "q-0002", "development: load-bearing")

        self.called("open", "What must an entry hold?", "--between", "q-0002", "q-0004")

        self.assertEqual("development: load-bearing", self.part("q-open2a-what-must-an-entry-hold", "rung"))

    def test_open_a_root_has_no_part_of(self) -> None:
        said = self.called("open", "Is there a third root?")

        self.assertIn("opened q-open2a", said)
        self.assertIsNone(self.part("q-open2a-is-there-a-third-root", "part of"))

    def test_open_between_two_questions_reparents_the_lower_and_nothing_else(self) -> None:
        self.called("open", "What must an entry hold?", "--between", "q-0002", "q-0004")

        self.assertEqual("q-0002", self.part("q-open2a-what-must-an-entry-hold", "part of"))
        self.assertEqual("q-open2a", self.part("q-0004-which-parts-are-optional", "part of"))
        self.assertEqual("q-0004", self.part("q-0008-is-the-lean-optional", "part of"))

    def test_move_under_another_and_to_root(self) -> None:
        self.called("move", "q-0007", "--under", "q-0002")
        self.assertEqual("q-0002", self.part("q-0007-who-moves-a-subtree", "part of"))

        self.called("move", "q-0007", "--to-root")
        self.assertIsNone(self.part("q-0007-who-moves-a-subtree", "part of"))

    def test_depend_on_another(self) -> None:
        self.called("depend", "q-0004", "--on", "q-0010")

        self.assertEqual("q-0010", self.part("q-0004-which-parts-are-optional", "depends on"))

    def test_undepend_removes_one_of_two(self) -> None:
        self.called("depend", "q-0004", "--on", "q-0010")
        self.called("depend", "q-0004", "--on", "q-0003")

        self.called("undepend", "q-0004", "--on", "q-0010")

        self.assertEqual("q-0003", self.part("q-0004-which-parts-are-optional", "depends on"))

    def test_undepend_the_last_removes_the_part(self) -> None:
        self.called("depend", "q-0004", "--on", "q-0010")

        self.called("undepend", "q-0004", "--on", "q-0010")

        self.assertIsNone(self.part("q-0004-which-parts-are-optional", "depends on"))

    def test_undepend_on_one_not_awaited_is_refused(self) -> None:
        self.assertRefused("does not depend on q-0010", "undepend", "q-0004", "--on", "q-0010")

    def test_close_with_its_kind_and_pointer(self) -> None:
        self.called("close", "q-0007", "decided", "[the record](../record.md) — the user, 2026-09-29")

        self.assertEqual("closed:decided", self.part("q-0007-who-moves-a-subtree", "state"))
        self.assertEqual("[the record](../record.md) — the user, 2026-09-29", self.part("q-0007-who-moves-a-subtree", "answer"))

    def test_close_turns_the_mark_to_what_happened(self) -> None:
        self.assertEqual(OPEN_KIND, self.part("q-0007-who-moves-a-subtree", "record of"))

        self.called("close", "q-0007", "decided", "[the record](../record.md) — the user, 2026-09-29")

        self.assertEqual(CLOSED_KIND, self.part("q-0007-who-moves-a-subtree", "record of"))

    def test_any_rewrite_writes_the_mark_an_entry_carried_none_of_first(self) -> None:
        self.write(
            f"{STORE}/q-0007-who-moves-a-subtree.md",
            entry("q-0007", "Who moves a subtree?", {"part of": "q-0003", "state": "open"}, marked=False),
        )

        self.called("lean", "q-0007", "the mover")

        self.assertTrue(self.entry_text("q-0007-who-moves-a-subtree").splitlines()[2].startswith("- **record of** "))
        self.assertEqual(OPEN_KIND, self.part("q-0007-who-moves-a-subtree", "record of"))

    def test_suspect_and_clear(self) -> None:
        self.called("suspect", "q-0007")
        self.assertEqual("open, suspect", self.part("q-0007-who-moves-a-subtree", "state"))

        self.called("clear", "q-0007")
        self.assertEqual("open", self.part("q-0007-who-moves-a-subtree", "state"))

    def test_lean_takes_any_text_a_semicolon_included(self) -> None:
        self.called("lean", "q-0007", "the mover; never by hand")

        self.assertEqual("the mover; never by hand", self.part("q-0007-who-moves-a-subtree", "lean"))

    def test_assign_links_the_owner(self) -> None:
        self.called("assign", "q-0007", "docs/record.md")

        self.assertEqual("[record](../record.md)", self.part("q-0007-who-moves-a-subtree", "owner"))

    def test_a_ticket_owner_is_labelled_by_its_id_and_its_slug(self) -> None:
        self.write("docs/tickets/01-0090.0030-the-outcome-it-names.md", "# a ticket\n")
        self.called("assign", "q-0007", "docs/tickets/01-0090.0030-the-outcome-it-names.md")

        self.assertEqual(
            "[01-0090.0030 the-outcome-it-names](../tickets/01-0090.0030-the-outcome-it-names.md)",
            self.part("q-0007-who-moves-a-subtree", "owner"),
        )

    def test_a_call_without_its_session_is_refused_with_its_usage(self) -> None:
        self.assertRefused("--session", "at", "q-0010", session=None)

    def test_a_malformed_id_is_refused(self) -> None:
        self.assertRefused("not a question id", "at", "q-12")

    def test_a_kind_outside_the_vocabulary_is_refused(self) -> None:
        self.assertRefused("invalid choice", "close", "q-0007", "done")

    def test_at_a_closed_question_is_refused(self) -> None:
        self.assertRefused("a position is an open question", "at", "q-0005")

    def test_open_raced_by_another_session_to_its_id_draws_another(self) -> None:
        theirs = entry("q-open2a", "Their question?", {"part of": "q-0004", "state": "open"})

        written = questions.declare(
            self.root,
            "s-alpha",
            [questions.Clause("opens", other="q-0004", text="My question?")],
            TODAY,
            between=lambda: self.write(f"{STORE}/q-open2a-their-question.md", theirs),
        )

        self.assertEqual(["q-open3a"], written.opened)
        self.assertEqual(theirs, self.read(f"{STORE}/q-open2a-their-question.md"))
        self.assertTrue((self.root / STORE / "q-open3a-my-question.md").is_file())

class Moving(Declared):
    """A move rewrites the moved question's *part of* and nothing else: its id, its file and every
    link to it stand, and the tree shows it under its new parent (docs/architecture.md: "Question
    store")."""

    def test_a_move_keeps_the_id_the_file_and_every_link(self) -> None:
        self.write("docs/notes.md", "See [who moves](questions/q-0007-who-moves-a-subtree.md), q-0007 and q-0013.\n")

        said = self.called("move", "q-0007", "--under", "q-0002")

        self.assertEqual("q-0002", self.part("q-0007-who-moves-a-subtree", "part of"))
        self.assertEqual("q-0007", self.part("q-0013-does-the-mover-repair-links", "part of"))
        self.assertEqual("See [who moves](questions/q-0007-who-moves-a-subtree.md), q-0007 and q-0013.\n", self.read("docs/notes.md"))
        self.assertNotIn("renamed", said)
        _, text = self.said("--tree", "q-0002")
        self.assertIn("  q-0007 [open] Who moves a subtree?", text.splitlines())

    def test_a_move_writes_the_moved_entry_alone(self) -> None:
        said = self.called("move", "q-0007", "--under", "q-0002")

        self.assertEqual([f"wrote {STORE}/q-0007-who-moves-a-subtree.md"], [line for line in said.splitlines() if line.startswith("wrote ")])

    def test_a_move_to_the_root_takes_its_part_of_away(self) -> None:
        self.called("move", "q-0007", "--to-root")

        self.assertIsNone(self.part("q-0007-who-moves-a-subtree", "part of"))

    def test_a_move_under_its_own_parent_writes_nothing(self) -> None:
        said = self.called("move", "q-0007", "--under", "q-0003")

        self.assertNotIn("wrote ", said)

    def test_a_move_into_its_own_subtree_is_refused(self) -> None:
        self.assertRefused("makes a cycle in part of", "move", "q-0003", "--under", "q-0013")


class Rewording(Declared):
    """A question's words follow the discussion and its id stays (the user, 2026-10-05): the same
    question means the same answers, never the same wording."""

    def test_the_title_takes_the_new_words_and_the_file_and_everything_else_are_kept(self) -> None:
        self.called("lean", "q-0007", "the closer")
        before = self.entry_text("q-0007-who-moves-a-subtree")

        said = self.called("reword", "q-0007", "Who carries a finished subtree away?")

        self.assertIn("reworded q-0007 Who carries a finished subtree away?", said)
        self.assertEqual(
            before.replace("# q-0007 Who moves a subtree?", "# q-0007 Who carries a finished subtree away?"),
            self.entry_text("q-0007-who-moves-a-subtree"),
        )
        self.assertEqual("q-0007", self.part("q-0013-does-the-mover-repair-links", "part of"))

    def test_every_link_to_the_entry_and_every_session_line_are_left_as_they_were(self) -> None:
        self.write("docs/notes.md", "See [q-0007](questions/q-0007-who-moves-a-subtree.md) and q-0007.\n")
        sessions = session_lines(self.root)

        self.called("reword", "q-0007", "Who carries a finished subtree away?")

        self.assertEqual("See [q-0007](questions/q-0007-who-moves-a-subtree.md) and q-0007.\n", self.read("docs/notes.md"))
        self.assertEqual(sessions, session_lines(self.root))
        self.assertEqual([], self.run_check()[1]["diagnostics"])

    def test_it_writes_the_entry_alone(self) -> None:
        said = self.called("reword", "q-0007", "Who carries a finished subtree away?")

        self.assertEqual([f"wrote {STORE}/q-0007-who-moves-a-subtree.md"], [line for line in said.splitlines() if line.startswith("wrote ")])
        self.assertNotIn("moved", said)

    def test_words_that_leave_the_file_name_as_it_is_rewrite_the_title_alone(self) -> None:
        self.called("reword", "q-0007", "Who moves a subtree!")

        self.assertTrue(self.entry_text("q-0007-who-moves-a-subtree").startswith("# q-0007 Who moves a subtree!\n"))

    def test_the_session_standing_on_it_stays_there(self) -> None:
        self.called("reword", "q-0004", "Which parts may an entry leave out?")

        self.assertIn(" q-0004 ", self.own_line())
        self.assertIn("Which parts may an entry leave out?", self.said("--window", "--session", "s-alpha", "--full")[1])

    def test_a_closed_question_keeps_the_words_it_was_answered_under(self) -> None:
        self.assertRefused("is closed", "reword", "q-0005", "Is the id a route?")

    def test_the_same_words_and_no_words_are_refused(self) -> None:
        self.assertRefused("already reads", "reword", "q-0007", "Who moves a subtree?")
        self.assertRefused("no words", "reword", "q-0007", "  ")


class Dueness(Store):
    """A straw dog is due when the answer its text waited on has landed, or its question no longer
    stands; a merge or a supersession hands it to the successor instead (the user, 2026-10-03 and
    2026-10-04)."""

    WORK = "[01-0002](../tickets/01-0002-sweep.md)"

    def seed(self) -> None:
        super().seed()
        self.write("docs/tickets/01-0002-sweep.md", "# Sweep\n\n## Decisions\n\n1. Swept.\n")
        self.write("docs/architecture.md", "# Architecture\n\n## Sweeping\n\nSwept.\n")

    def read_entry(self, parts: dict[str, str]) -> questions.Entry:
        name = self.place("q-0002-is-it-swept", "Is it swept?", parts)
        return questions.read_store(self.root).index["q-0002"] if name else None

    def is_due(self, parts: dict[str, str]) -> bool:
        return questions.due(self.root, self.read_entry(parts))

    def test_a_decision_still_in_the_work_that_owns_it_is_not_due(self) -> None:
        self.assertFalse(
            self.is_due({"state": "closed:decided", "owner": self.WORK, "answer": "[decision 1](../tickets/01-0002-sweep.md#decisions)"})
        )

    def test_a_decision_landed_in_its_home_is_due(self) -> None:
        self.assertTrue(
            self.is_due({"state": "closed:decided", "owner": self.WORK, "answer": "[sweeping](../architecture.md#sweeping)"})
        )

    def test_an_answer_still_citing_the_work_beside_its_home_is_not_due(self) -> None:
        answer = "[sweeping](../architecture.md#sweeping), [decision 1](../tickets/01-0002-sweep.md#decisions)"
        self.assertFalse(self.is_due({"state": "closed:decided", "owner": self.WORK, "answer": answer}))

    def test_a_decision_citing_a_ticket_or_an_rfc_is_not_due_owner_or_not(self) -> None:
        self.write("docs/rfc/01-0002-sweep.md", "# Sweep — implementation plan\n")
        for answer in ("[decision 1](../tickets/01-0002-sweep.md#decisions)", "[the plan](../rfc/01-0002-sweep.md)"):
            with self.subTest(answer=answer):
                self.assertFalse(self.is_due({"state": "closed:decided", "answer": answer}))

    def test_a_decision_waiting_in_a_questions_list_is_not_due_until_it_is_repointed_home(self) -> None:
        self.write(f"{STORE}/q-0001-which-store-holds-the-questions.md", self.read(f"{STORE}/q-0001-which-store-holds-the-questions.md") + "\n## Decisions\n\n- Swept.\n")
        waiting = "[the list](q-0001-which-store-holds-the-questions.md#decisions) — the user, 2026-10-11"
        self.assertFalse(self.is_due({"state": "closed:decided", "answer": waiting}))

        self.assertTrue(self.is_due({"state": "closed:decided", "answer": "[sweeping](../architecture.md#sweeping)"}))

    def test_an_archived_answer_citing_a_questions_list_is_not_due(self) -> None:
        self.place(
            "q-0003-was-it-swept",
            "Was it swept?",
            {"state": "closed:decided", "answer": "[the list](../q-0001-which-store-holds-the-questions.md)"},
            folder=f"{STORE}/done",
        )
        self.assertFalse(questions.due(self.root, questions.read_store(self.root).index["q-0003"]))

    def test_an_archived_entry_reads_its_links_from_where_it_now_stands(self) -> None:
        self.place(
            "q-0003-was-it-swept",
            "Was it swept?",
            {"state": "closed:decided", "owner": "[01-0002](../../tickets/01-0002-sweep.md)", "answer": "[sweeping](../../architecture.md#sweeping)"},
            folder=f"{STORE}/done",
        )
        self.assertTrue(questions.due(self.root, questions.read_store(self.root).index["q-0003"]))

    def test_a_question_no_longer_standing_is_due(self) -> None:
        for kind in ("moot", "pruned"):
            with self.subTest(kind=kind):
                self.assertTrue(self.is_due({"state": f"closed:{kind}", "owner": self.WORK, "answer": "overtaken"}))

    def test_an_open_suspect_deferred_merged_or_superseded_question_is_never_due(self) -> None:
        for state, answer in (
            ("open", None),
            ("closed:decided, suspect", "[sweeping](../architecture.md#sweeping)"),
            ("closed:deferred", "until it rains, meanwhile sweep"),
            ("closed:merged", "q-0001"),
            ("closed:superseded", "q-0001"),
        ):
            with self.subTest(state=state):
                parts = {"state": state} | ({"answer": answer} if answer else {})
                self.assertFalse(self.is_due(parts))

    def test_a_supersession_hands_its_straw_dogs_to_the_end_of_the_chain(self) -> None:
        self.place("q-0002-is-it-swept", "Is it swept?", {"state": "closed:superseded", "answer": "q-0003"})
        self.place("q-0003-is-it-swept-clean", "Is it swept clean?", {"state": "closed:merged", "answer": "q-0004"})
        self.place("q-0004-is-the-floor-clean", "Is the floor clean?", {"state": "open"})
        index = questions.read_store(self.root).index

        self.assertEqual("q-0004", questions.successor(index, index["q-0002"]).identity)
        self.assertIsNone(questions.successor(index, index["q-0004"]))


class TheBody(Declared):
    """An entry holds its own argument after its parts, written by hand and kept by every call as
    it found it (the user, 2026-10-03)."""

    BODY = "The argument, with `code` and\n\n- **lean** a line shaped like a part.\n"

    def argue(self, stem: str, body: str = BODY) -> None:
        self.write(f"{STORE}/{stem}.md", self.entry_text(stem) + "\n" + body)

    def body_of(self, stem: str) -> str:
        return self.entry_text(stem).split("\n\n", 2)[2]

    def test_survives_every_call_that_rewrites_the_entry(self) -> None:
        self.argue("q-0007-who-moves-a-subtree")

        for call in (
            ("lean", "q-0007", "a lean"),
            ("suspect", "q-0007"),
            ("clear", "q-0007"),
            ("assign", "q-0007", "docs/record.md"),
            ("at", "q-0007"),
            ("close", "q-0007", "moot", "the mover does it"),
        ):
            self.called(*call)
            self.assertEqual(self.BODY, self.body_of("q-0007-who-moves-a-subtree"), call)

    def test_survives_a_strike(self) -> None:
        self.argue("q-0007-who-moves-a-subtree")
        self.call("at", "q-0007")

        self.call("at", "q-0007", now=NOW + timedelta(hours=13))

        self.assertIn("- **struck** 1,", self.entry_text("q-0007-who-moves-a-subtree"))
        self.assertEqual(self.BODY, self.body_of("q-0007-who-moves-a-subtree"))

    def test_survives_a_move_as_written(self) -> None:
        self.argue("q-0007-who-moves-a-subtree", "Argued against q-0013.\n\n```\nq-0013 as a sample\n```\n")

        self.called("move", "q-0007", "--under", "q-0002")

        self.assertEqual(
            "Argued against q-0013.\n\n```\nq-0013 as a sample\n```\n", self.body_of("q-0007-who-moves-a-subtree")
        )

    def test_a_line_shaped_like_a_part_in_the_body_is_not_one(self) -> None:
        before = self.problems()
        self.argue("q-0010-how-do-sessions-reach-each-other")

        read = questions.read_store(self.root).index["q-0010"]

        self.assertNotIn("lean", read.parts)
        # The body's own form is BodyForm's; here only what the parts make of the line.
        self.assertEqual(before, [problem for problem in self.problems() if "against the form" not in problem])

    def test_a_line_glued_to_the_parts_is_still_reported(self) -> None:
        self.write(
            f"{STORE}/q-0010-how-do-sessions-reach-each-other.md",
            self.entry_text("q-0010-how-do-sessions-reach-each-other") + "glued to the parts\n",
        )

        self.assertTrue(any("not one of its parts" in problem for problem in self.problems()), self.problems())

    def test_a_call_is_refused_where_writing_would_drop_a_line_the_parts_do_not_hold(self) -> None:
        stem = "q-0007-who-moves-a-subtree"
        whole = self.entry_text(stem)
        state = next(line for line in whole.splitlines() if line.startswith("- **state** "))
        for named, held in (
            ("colour", "- **colour** blue"),
            ("a line wrapped under it", "- **colour** blue\n  and green"),
            ("written twice", "- **state** open"),
            ("glued to the parts", "glued to the parts"),
        ):
            with self.subTest(held=named):
                self.write(f"{STORE}/{stem}.md", whole.replace(state, f"{state}\n{held}", 1))

                self.assertRefused("would drop", "lean", "q-0007", "a lean")

    def test_another_entry_holding_such_a_line_holds_back_nothing(self) -> None:
        stem = "q-0010-how-do-sessions-reach-each-other"
        self.write(f"{STORE}/{stem}.md", self.entry_text(stem) + "glued to the parts\n")

        self.called("lean", "q-0007", "a lean")

        self.assertIn("glued to the parts", self.entry_text(stem))

    def test_a_hand_edit_to_the_body_meanwhile_refuses_the_call_and_keeps_the_edit(self) -> None:
        self.argue("q-0007-who-moves-a-subtree")
        edited = self.entry_text("q-0007-who-moves-a-subtree") + "One more line.\n"

        with self.assertRaises(questions.Refused) as refused:
            questions.declare(
                self.root,
                "s-alpha",
                [questions.Clause("leans", "q-0007", text="mine")],
                TODAY,
                between=lambda: self.write(f"{STORE}/q-0007-who-moves-a-subtree.md", edited),
            )

        self.assertIn("changed since this call read it", str(refused.exception))
        self.assertEqual(edited, self.entry_text("q-0007-who-moves-a-subtree"))


class TheDecisionsList(Declared):
    """A decision with nowhere to land yet waits as an item of the body's `## Decisions` list, and
    a close is refused while one has no home after its `→` (the user, 2026-10-11)."""

    STEM = "q-0007-who-moves-a-subtree"
    HOME = "→ [the record](../record.md)"

    def argue(self, body: str, stem: str = STEM) -> None:
        self.write(f"{STORE}/{stem}.md", self.entry_text(stem) + "\n" + body)

    def test_a_close_is_refused_naming_a_bulleted_decision_with_no_home(self) -> None:
        self.argue("## Decisions\n\n- Sweep by hand — the user, 2026-10-11\n")

        self.assertRefused('"Sweep by hand', "close", "q-0007", "moot", "overtaken")

    def test_a_close_is_refused_naming_a_numbered_decision_with_no_home(self) -> None:
        self.argue(f"## Decisions\n\n1. **Keep the list** {self.HOME}\n2. **Sweep by hand** *(the user)*:\n   as before.\n")

        self.assertRefused('"Sweep by hand', "close", "q-0007", "moot", "overtaken")

    def test_a_refusal_says_where_the_decision_can_go(self) -> None:
        self.argue("## Decisions\n\n- Sweep by hand\n")

        self.assertRefused("land it, or move it to the nearest open question above", "close", "q-0007", "moot", "overtaken")
        self.assertRefused("or to q-0010", "close", "q-0007", "merged", "q-0010")

    def test_a_close_passes_when_every_decision_has_a_home(self) -> None:
        self.argue(f"## Decisions\n\n- Sweep by hand — the user, 2026-10-11\n  {self.HOME}\n1. Keep the list {self.HOME}\n")

        self.called("close", "q-0007", "moot", "overtaken")

        self.assertEqual("closed:moot", self.part(self.STEM, "state"))

    def test_a_close_passes_with_no_list_and_with_an_empty_one(self) -> None:
        self.called("close", "q-0005", "decided", "[the record](../record.md) — the user, 2026-09-29")
        self.argue("An argument.\n\n## Decisions\n\nNothing decided yet.\n")

        self.called("close", "q-0007", "moot", "overtaken")

    def test_an_arrow_to_a_question_a_ticket_an_rfc_or_nowhere_is_no_home(self) -> None:
        self.write("docs/tickets/01-0002-sweep.md", "# Sweep\n")
        self.write("docs/rfc/01-0002-sweep.md", "# Sweep — implementation plan\n")
        for link in (
            "[q-0003](q-0003-how-is-a-subtree-archived.md)",
            "[the ticket](../tickets/01-0002-sweep.md)",
            "[the plan](../rfc/01-0002-sweep.md)",
            "[gone](../gone.md)",
            "the record",
        ):
            with self.subTest(link=link):
                self.write(f"{STORE}/{self.STEM}.md", entry("q-0007", "Who moves a subtree?", {"part of": "q-0003", "state": "open"}))
                self.argue(f"## Decisions\n\n- Sweep by hand → {link}\n")

                self.assertRefused('"Sweep by hand', "close", "q-0007", "moot", "overtaken")

    def test_a_list_inside_a_fence_is_not_read(self) -> None:
        self.argue("An example:\n\n```md\n## Decisions\n\n- Sweep by hand\n```\n")

        self.called("close", "q-0007", "moot", "overtaken")

    def test_prose_between_the_items_and_a_later_heading_hold_no_decision(self) -> None:
        self.argue(
            f"## Decisions\n\n1. Keep the list {self.HOME}\n\n**The user, later:** sweep by hand.\n\n"
            f"2. Sweep by hand\n   {self.HOME}\n\n## Notes\n\n- not a decision\n"
        )

        self.called("close", "q-0007", "moot", "overtaken")

    def test_the_check_reports_a_live_closed_entry_holding_a_decision_with_no_home(self) -> None:
        self.argue("## Decisions\n\n- Sweep by hand\n", stem="q-0008-is-the-lean-optional")

        self.assertTrue(any('no home yet: "Sweep by hand' in problem for problem in self.problems()), self.problems())

    def test_the_check_reads_no_list_in_an_archived_entry(self) -> None:
        before = self.problems()
        name = f"{STORE}/done/q-0012-an-archived-one.md"
        self.write(name, self.read(name) + "\n## Decisions\n\n- Sweep by hand\n")

        self.assertEqual(before, self.problems())

    def test_a_move_and_a_reword_keep_the_list_as_written(self) -> None:
        body = "## Decisions\n\n- Sweep by hand\n"
        self.argue(body)

        self.called("move", "q-0007", "--under", "q-0002")
        self.called("reword", "q-0007", "Who carries a subtree away?")

        self.assertTrue(self.entry_text("q-0007-who-moves-a-subtree").endswith("\n" + body))


class ClosingInPlace(Declared):
    """A `close` moves no file: a question stays where it is, every link to it holds, and the window
    leaves a finished subtree out (docs/architecture.md: "Question store")."""

    def test_a_close_that_finishes_a_subtree_moves_nothing_and_every_link_holds(self) -> None:
        self.write("docs/notes.md", "See [the sessions](questions/q-0010-how-do-sessions-reach-each-other.md).\n")

        said = self.called("close", "q-0010", "moot", "one tree, one directory")

        self.assertNotIn("moved", said)
        self.assertEqual("closed:moot", self.part("q-0010-how-do-sessions-reach-each-other", "state"))
        self.assertEqual(
            "See [the sessions](questions/q-0010-how-do-sessions-reach-each-other.md).\n", self.read("docs/notes.md")
        )
        self.assertTrue(questions.read_store(self.root).index["q-0010"].archived)

    def test_a_close_with_an_open_child_leaves_both_live_until_the_child_closes(self) -> None:
        self.called("open", "Across machines?", "--under", "q-0010")
        self.called("close", "q-0010", "moot", "one tree, one directory")

        self.assertFalse(questions.read_store(self.root).index["q-0010"].archived)
        self.called("close", "q-open2a", "moot", "no second machine")

        index = questions.read_store(self.root).index
        self.assertTrue(index["q-0010"].archived and index["q-open2a"].archived)

    def test_a_deferred_child_keeps_its_subtree_live(self) -> None:
        self.called("open", "Across machines?", "--under", "q-0010")
        self.called("close", "q-open2a", "deferred", "until a second machine, meanwhile one tree")

        self.called("close", "q-0010", "moot", "one tree, one directory")

        self.assertFalse(questions.read_store(self.root).index["q-0010"].archived)


class Strikes(Declared):
    """A held question reached again twelve hours or more after its last stamp is struck; any
    other reach writes nothing to it (decisions 53 and 54, a strike is a delayed reach and the rank shows where a session starts)."""

    def at(self, identity: str, hours: float = 0, session: str = "s-alpha") -> None:
        status, said = self.call("at", identity, session=session, now=NOW + timedelta(hours=hours))
        self.assertEqual(0, status, said)

    def stamped(self, hours: float, count: int = 0) -> str:
        return f"{count}, last {NOW + timedelta(hours=hours):%Y-%m-%dT%H:%M}Z"

    def test_opening_stamps_zero_and_an_at_soon_after_does_not_strike(self) -> None:
        self.called("open", "Is the owner optional?", "--under", "q-0004")
        self.at("q-open2a", hours=0.02)

        self.assertEqual(self.stamped(0), self.part("q-open2a-is-the-owner-optional", "struck"))

    def test_an_entry_older_than_the_count_is_stamped_at_its_first_reach_and_not_struck(self) -> None:
        self.at("q-0007")

        self.assertEqual(self.stamped(0), self.part("q-0007-who-moves-a-subtree", "struck"))

    def test_a_reach_twelve_hours_on_strikes_once_and_restamps(self) -> None:
        self.at("q-0007")
        self.at("q-0007", hours=12)
        self.at("q-0007", hours=12)

        self.assertEqual(self.stamped(12, count=1), self.part("q-0007-who-moves-a-subtree", "struck"))

    def test_a_reach_short_of_twelve_hours_writes_nothing(self) -> None:
        self.at("q-0007")
        before = self.snapshot()

        self.at("q-0007", hours=11 + 59 / 60)

        self.assertEqual(before, self.snapshot())

    def test_a_stamp_ahead_of_the_clock_does_not_strike(self) -> None:
        self.write(
            f"{STORE}/q-0007-who-moves-a-subtree.md",
            entry("q-0007", "Who moves a subtree?", {"part of": "q-0003", "state": "open", "struck": self.stamped(5)}),
        )

        self.at("q-0007")

        self.assertEqual(self.stamped(5), self.part("q-0007-who-moves-a-subtree", "struck"))

    def test_ordinary_reaches_leave_the_store_as_it_was_and_the_window_unchanged(self) -> None:
        self.at("q-0004")
        self.said("--window", "--session", "s-alpha")
        before = self.snapshot()

        for hours in (1, 3, 5, 8, 11):
            self.at("q-0004", hours=hours)
        _, window = self.said("--window", "--session", "s-alpha")

        self.assertEqual(before, self.snapshot())
        self.assertIn("window unchanged", window)

    def test_a_question_struck_is_not_struck_again_by_another_session_soon_after(self) -> None:
        self.at("q-0007")
        self.at("q-0007", hours=12)

        self.at("q-0007", hours=12.5, session="s-beta")

        self.assertEqual(self.stamped(12, count=1), self.part("q-0007-who-moves-a-subtree", "struck"))

    def test_a_strike_raced_by_another_write_to_the_entry_is_refused_and_keeps_theirs(self) -> None:
        self.at("q-0007")
        theirs = entry("q-0007", "Who moves a subtree?", {"part of": "q-0003", "state": "open", "lean": "theirs"})

        with self.assertRaises(questions.Refused):
            questions.declare(
                self.root,
                "s-alpha",
                [questions.Clause("at", "q-0007")],
                TODAY,
                between=lambda: self.write(f"{STORE}/q-0007-who-moves-a-subtree.md", theirs),
                now=NOW + timedelta(hours=12),
            )

        self.assertEqual(theirs, self.entry_text("q-0007-who-moves-a-subtree"))


class Naming(Declared):
    """A question is opened under its id and its words, every one of them, cut only past the
    slug's length and to fit the path; a reword leaves the name as it was (docs/architecture.md:
    "Question store")."""

    def setUp(self) -> None:
        super().setUp()
        self.enterContext(mock.patch.object(questions, "CLONE_ROOM", 0))

    def test_names_a_long_question_with_every_word(self) -> None:
        question = (
            "Does a question whose words run well past the old forty character cut keep every one "
            "of them in its name when the listing shows it?"
        )
        slug = "-".join(questions._words(question))
        self.assertTrue(120 < len(slug) <= questions.SLUG_LENGTH, len(slug))

        self.called("open", question)

        self.assertTrue((self.root / STORE / f"q-open2a-{slug}.md").is_file())

    def test_names_a_question_in_another_script_with_its_own_words(self) -> None:
        """A question asked in Russian keeps its words, lower-cased, in the name a listing shows."""
        self.called("open", "Где хранится Ёлка 2026?")

        self.assertTrue((self.root / STORE / "q-open2a-где-хранится-ёлка-2026.md").is_file())
        self.assertEqual([], [note.problem for note in self.checked().diagnostics if note.record.startswith(f"{STORE}/q-open2a-")])

    def test_keeps_the_marks_a_script_writes_its_words_with(self) -> None:
        self.called("open", "हिन्दी में प्रश्न?")

        self.assertTrue((self.root / STORE / "q-open2a-हिन्दी-में-प्रश्न.md").is_file())

    def test_cuts_a_question_written_without_spaces_to_fit_a_clone_and_a_file_name(self) -> None:
        """Chinese and Japanese write a clause as one word; the fit cuts inside it, and keeps the
        name within the 255 bytes a Linux or macOS filesystem allows."""
        with mock.patch.object(questions, "CLONE_ROOM", 128):
            self.called("open", "问题存储在哪里" * 20 + "？")

        [named] = [name.name for name in (self.root / STORE).glob("q-open2a-*.md")]
        self.assertLessEqual(len(named.encode("utf-8")), 255)
        self.assertLessEqual(128 + len(f"/{STORE}/{named}"), questions.PATH_LIMIT)
        self.assertTrue(named.startswith("q-open2a-问题存储在哪里"), named)
        self.assertEqual([], [note.problem for note in self.checked().diagnostics if note.record.startswith(f"{STORE}/q-open2a-")])

    def test_cuts_a_question_past_the_length_at_a_word_boundary(self) -> None:
        words = [f"word{number:02d}" for number in range(40)]

        self.called("open", f"{' '.join(words)}?")

        [named] = [name.name for name in (self.root / STORE).glob("q-open2a-*.md")]
        slug = named[len("q-open2a-") : -len(".md")]
        self.assertLessEqual(len(slug), questions.SLUG_LENGTH)
        self.assertGreater(len(slug) + len("-word00"), questions.SLUG_LENGTH, "cut no earlier than it must")
        self.assertEqual(words[: len(slug.split("-"))], slug.split("-"), "whole words, the question's first")


    def test_a_reword_leaves_the_name_it_was_opened_under(self) -> None:
        self.called("open", "Is the owner optional?", "--under", "q-0004")

        self.called("reword", "q-open2a", "May an entry go without an owner?")

        self.assertTrue(self.entry_text("q-open2a-is-the-owner-optional").startswith("# q-open2a May an entry go without an owner?\n"))
        self.assertEqual([], [note.problem for note in self.checked().diagnostics if "q-open2a" in note.record])


class ThePath(Store):
    """A path that would pass the platform's limit cuts the slug at a word boundary, never the id;
    the limit is measured in `done/`, the longer of an entry's two homes."""

    def seed(self) -> None:
        super().seed()
        self.write(SESSIONS, "s-alpha running 2026-09-29 q-0001\n")

    def called(self, *argv: str) -> None:
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            status = questions.main([*argv, "--session", "s-alpha"], root=self.root, today=TODAY, now=NOW)
        self.assertEqual(0, status, said.getvalue())

    def limited(self, name: str, slug_room: int):
        """A limit measured from this tree's own root, the clone's room set aside."""
        prefix = str(self.root / STORE / "done" / f"{name}-")
        limit = mock.patch.object(questions, "PATH_LIMIT", len(prefix) + slug_room + len(".md"))
        room = mock.patch.object(questions, "CLONE_ROOM", 0)
        stack = contextlib.ExitStack()
        stack.enter_context(limit)
        stack.enter_context(room)
        return stack

    def test_a_name_an_earlier_fit_cut_from_this_trees_own_root_stays_valid(self) -> None:
        with self.limited("q-0002", 10):
            self.called("open", "Does a long question fit?")

            with mock.patch.object(questions, "CLONE_ROOM", len(str(self.root)) + 5):
                self.assertEqual([], self.problems())

class ClosingByKind(Declared):
    """The kinds `TheCalls` does not close by: each takes its own pointer."""

    def test_deferred_with_its_condition_and_default(self) -> None:
        self.called("close", "q-0007", "deferred", "until the mover exists, meanwhile by hand")

        self.assertEqual("until the mover exists, meanwhile by hand", self.part("q-0007-who-moves-a-subtree", "answer"))

    def test_merged_into_another(self) -> None:
        self.called("close", "q-0007", "merged", "q-0003")

        self.assertEqual("closed:merged", self.part("q-0007-who-moves-a-subtree", "state"))
        self.assertEqual("q-0003", self.part("q-0007-who-moves-a-subtree", "answer"))

    def test_a_suspect_flag_on_a_closed_question_is_set_and_cleared(self) -> None:
        self.called("suspect", "q-0005")
        self.called("clear", "q-0008")

        self.assertEqual("closed:decided, suspect", self.part("q-0005-is-the-id-a-path", "state"))
        self.assertEqual("closed:decided", self.part("q-0008-is-the-lean-optional", "state"))


class TheTraceLink(Declared):
    """A question's trace link to the answers it realizes: kept as written, never resolved, carried
    down to every sub-question that states none of its own, and never drawn."""

    def realized(self, identity: str) -> questions.TraceLink | None:
        return questions.realizes(questions.read_store(self.root).index, identity)

    def test_realize_writes_the_link(self) -> None:
        self.called("realize", "q-0004", 'A7 "The question store", A12 "A session resumes, at its step"')

        self.assertEqual(
            'A7 "The question store", A12 "A session resumes, at its step"',
            self.part("q-0004-which-parts-are-optional", "realizes"),
        )

    def test_a_sub_question_reads_its_ancestors_link_as_its_own(self) -> None:
        self.called("realize", "q-0002", 'A7 "The question store"')

        self.assertEqual((("A7", "The question store"),), self.realized("q-0008").answers)
        self.assertIsNone(self.part("q-0008-is-the-lean-optional", "realizes"))

    def test_a_question_that_states_its_own_link_reads_its_own(self) -> None:
        self.called("realize", "q-0002", 'A7 "The question store"')
        self.called("realize", "q-0004", 'A12 "A session resumes at its step"')

        self.assertEqual((("A12", "A session resumes at its step"),), self.realized("q-0008").answers)

    def test_a_derived_question_reports_derived_and_so_do_its_sub_questions(self) -> None:
        self.called("realize", "q-0004", "derived")

        for identity in ("q-0004", "q-0008"):
            with self.subTest(identity=identity):
                self.assertTrue(self.realized(identity).derived)
                self.assertEqual((), self.realized(identity).answers)

    def test_a_question_with_no_link_up_to_its_root_realizes_nothing(self) -> None:
        self.assertIsNone(self.realized("q-0008"))

    def test_a_closed_question_in_done_takes_a_link(self) -> None:
        self.called("realize", "q-0012", 'A7 "The question store"')

        self.assertIn('- **realizes** A7 "The question store"', self.read(f"{STORE}/done/q-0012-an-archived-one.md"))

    def test_a_malformed_link_is_refused_and_writes_nothing(self) -> None:
        for written in ("A7", 'A7 "The store", A7 "Again"', 'derived, A7 "The store"', ""):
            with self.subTest(written=written):
                self.assertRefused("not a trace link", "realize", "q-0004", written)

    def test_the_window_does_not_draw_the_link(self) -> None:
        self.called("realize", "q-0002", 'A7 "The question store"')

        _, text = self.said("--window", "--session", "s-alpha")

        self.assertIn("q-0002 What an entry holds?", text)
        self.assertNotIn("The question store", text)


class TheRung(Declared):
    """A question's highest rung on each ladder it touches (q-0037.0013.0005, decision 11): the
    store holds its form; the rungs' names and order are each ladder's."""

    def test_rung_writes_the_part(self) -> None:
        self.called("rung", "q-0004", "development: a feature, self-improvement: a rule")

        self.assertEqual(
            "development: a feature, self-improvement: a rule", self.part("q-0004-which-parts-are-optional", "rung")
        )
        self.assertEqual([], [problem for problem in self.problems() if "rung" in problem])

    def test_a_second_call_replaces_it_whole(self) -> None:
        self.called("rung", "q-0004", "development: a feature")
        self.called("rung", "q-0004", "development: load-bearing")

        self.assertEqual("development: load-bearing", self.part("q-0004-which-parts-are-optional", "rung"))

    def test_a_value_out_of_form_is_refused_and_writes_nothing(self) -> None:
        for written in ("development", "development: a feature, development: code", ": a feature", ""):
            with self.subTest(written=written):
                self.assertRefused("not a rung", "rung", "q-0004", written)
                self.assertIsNone(self.part("q-0004-which-parts-are-optional", "rung"))

    def test_a_part_written_out_of_form_is_a_diagnostic(self) -> None:
        self.place("q-0013-a-hand-written-one", "A hand-written one?", {"state": "open", "rung": "load-bearing"})

        problems = [problem for problem in self.problems() if "rung" in problem]

        self.assertEqual(1, len(problems), problems)
        self.assertIn("not a rung", problems[0])


class Roles(Declared):
    """The fixed store in a tree whose local rules hold the table of roles, for the roles' tests."""

    HELD = (("Keeper", "Keeper"), ("Method", "Method"), ("Landing", "—"))

    def table(self, *held: tuple[str, str]) -> None:
        rows = [f"| {role} | {session} | what it works |" for role, session in held]
        self.write(LOCAL_RULES, "\n".join(["# Local", "", "Each role stands once.", "", ROLES_HEAD, "|---|---|---|", *rows, "", "After it."]) + "\n")

    def mark(self, stem: str, role: str) -> None:
        """Writes the mark by hand, as the store's own writer would leave it."""
        text = self.entry_text(stem)
        state = next(line for line in text.splitlines() if line.startswith("- **state** "))
        self.write(f"{STORE}/{stem}.md", text.replace(state, f"{state}\n- **role** {role}"))

    def role(self, identity: str) -> str | None:
        return questions.role_of(questions.read_store(self.root).index, identity)


class TheRoleRead(Roles):
    """A question answers to its parent's role unless it carries its own, and only the difference
    is written (docs/architecture.md: "Question store")."""

    def test_a_question_without_a_mark_has_its_parents_role_and_the_nearer_mark_wins(self) -> None:
        self.mark("q-0001-which-store-holds-the-questions", "Keeper")
        self.mark("q-0002-what-an-entry-holds", "Method")

        self.assertEqual(
            ["Keeper", "Method", "Keeper", "Method", "Method", None],
            [self.role(each) for each in ("q-0001", "q-0002", "q-0003", "q-0004", "q-0008", "q-0010")],
        )

    def test_none_written_under_a_role_is_no_role_for_it_and_its_children(self) -> None:
        self.mark("q-0001-which-store-holds-the-questions", "Keeper")
        self.mark("q-0002-what-an-entry-holds", "none")

        self.assertEqual([None, None, "Keeper"], [self.role(each) for each in ("q-0002", "q-0004", "q-0003")])

    def test_a_mark_written_empty_is_passed_over(self) -> None:
        self.mark("q-0001-which-store-holds-the-questions", "Keeper")
        self.mark("q-0002-what-an-entry-holds", "")

        self.assertEqual("Keeper", self.role("q-0004"))

    def test_a_cycle_in_part_of_ends_with_no_role(self) -> None:
        self.question("q-0014-one-way", "One way?", "q-0015")
        self.question("q-0015-and-back", "And back?", "q-0014")

        self.assertIsNone(self.role("q-0014"))

    def test_another_call_leaves_the_mark_as_it_was(self) -> None:
        self.mark("q-0004-which-parts-are-optional", "Method")
        self.called("lean", "q-0004", "eight")
        written = self.entry_text("q-0004-which-parts-are-optional")

        self.called("lean", "q-0004", "nine")

        self.assertEqual(written.replace("eight", "nine"), self.entry_text("q-0004-which-parts-are-optional"))
        self.assertEqual("Method", self.part("q-0004-which-parts-are-optional", "role"))

    def test_the_tree_says_the_role_where_it_is_drawn_from_and_where_a_mark_stands(self) -> None:
        self.mark("q-0001-which-store-holds-the-questions", "Keeper")
        self.mark("q-0004-which-parts-are-optional", "Method")
        self.mark("q-0003-how-is-a-subtree-archived", "none")

        _, whole = self.said("--tree")
        _, under = self.said("--tree", "q-0002")

        self.assertEqual(
            [
                "q-0001 [open] Which store holds the questions?  (role: Keeper)",
                "  q-0002 [open] What an entry holds?  ~ eight parts",
                "    q-0004 [open] Which parts are optional?  (role: Method)",
            ],
            whole.splitlines()[:3],
        )
        self.assertIn("  q-0003 [open] How is a subtree archived?  (role: none)", whole.splitlines())
        self.assertEqual("q-0010 [open] How do sessions reach each other?", whole.splitlines()[-1])
        self.assertEqual("q-0002 [open] What an entry holds?  ~ eight parts  (role: Keeper)", under.splitlines()[0])

    def test_the_window_and_the_wake_draw_as_without_marks(self) -> None:
        def drawn() -> list[str]:
            return [self.said("--window", "--session", "s-alpha", "--full")[1], self.said("--wake", "--session", "s-alpha")[1]]

        plain = drawn()
        self.mark("q-0001-which-store-holds-the-questions", "Keeper")
        self.mark("q-0004-which-parts-are-optional", "Method")

        self.assertEqual(plain, drawn())


class TheRolesTable(Roles):
    """The table of a tree's roles, found in its local rules by its header alone
    (docs/architecture.md: "Question store")."""

    def faults(self) -> list[str]:
        return [fault for _, fault in sessions.roles(self.root).faults]

    def rows(self, *rows: str) -> None:
        self.write(LOCAL_RULES, "\n".join(["Prose before.", ROLES_HEAD, "|---|---|---|", *rows, "Prose after.", "| not | a | role |"]) + "\n")

    def test_a_tree_with_no_local_rules_or_no_table_in_them_has_none(self) -> None:
        self.assertIsNone(sessions.roles(self.root))
        self.write(LOCAL_RULES, "# Local\n\n| rung | a decision |\n|---|---|\n| code | writing |\n")
        self.assertIsNone(sessions.roles(self.root))

    def test_each_role_with_the_session_that_holds_it_from_between_a_rules_prose(self) -> None:
        self.write(
            LOCAL_RULES,
            '<rule id="L13">\nEach role stands once.\n\n|role |  session| zone |\n| --- | :-: | ---: |\n'
            "| Keeper | Kay | the store, `a \\| b` |\n| Landing | — | main |\nMore prose.\n| Third | row | outside |\n</rule>\n",
        )

        table = sessions.roles(self.root)

        self.assertEqual({"Keeper": "Kay", "Landing": None}, table.held)
        self.assertEqual([], table.faults)

    def test_a_table_whose_first_column_alone_is_role_is_another_table(self) -> None:
        self.write(LOCAL_RULES, "| role | rights | zone |\n|---|---|---|\n| Keeper | all | the store |\n")

        self.assertIsNone(sessions.roles(self.root))

    def test_a_file_the_system_will_not_open_is_one_fault_and_no_role(self) -> None:
        self.rows("| Keeper | Kay | the store |")

        with mock.patch.object(Path, "read_text", side_effect=PermissionError("held by another program")):
            table = sessions.roles(self.root)

        self.assertEqual(({}, False), (table.held, table.readable))
        self.assertIn("held by another program", table.faults[0][1])

    def test_a_table_in_a_fence_is_a_sample(self) -> None:
        self.write(LOCAL_RULES, f"```\n{ROLES_HEAD}\n|---|---|---|\n| Keeper | Kay | the store |\n```\n")

        self.assertIsNone(sessions.roles(self.root))

    def test_each_fault_is_said_with_its_line_and_the_rows_are_still_read(self) -> None:
        for row, fault in (
            ("| Method | Mia |", "2 cells, not 3"),
            ("| Method | Mia | rules | more |", "4 cells, not 3"),
            ("| | Mia | rules |", "names no role"),
            ("| Method | | rules |", "Method names no session"),
            ("| Keeper | Mia | rules |", "Keeper stands on two rows"),
            ("| none | Mia | rules |", "`none` says that a question has no role"),
            (ROLES_HEAD, "a second table of roles"),
        ):
            with self.subTest(row=row):
                self.rows("| Keeper | Kay | the store |", row)

                table = sessions.roles(self.root)

                self.assertEqual("Kay", table.held["Keeper"])
                self.assertEqual([4 + 1], [line for line, _ in table.faults])
                self.assertIn(fault, self.faults()[0])

    def test_a_second_table_further_down_is_a_fault(self) -> None:
        self.rows("| Keeper | Kay | the store |", "", ROLES_HEAD, "|---|---|---|", "| Method | Mia | rules |")

        self.assertEqual(1, len(self.faults()), self.faults())
        self.assertIn("a second table of roles", self.faults()[0])

    def test_a_fault_fails_the_check_and_a_file_not_in_utf_8_is_one(self) -> None:
        self.rows("| Keeper | Kay |")
        status, report = self.run_check()
        self.assertEqual(1, status)
        self.assertEqual([(LOCAL_RULES, 4)], [(note["record"], note["line"]) for note in report["diagnostics"]])

        (self.root / LOCAL_RULES).write_bytes(ROLES_HEAD.encode() + b"\n| \xff | Kay | the store |\n")
        self.mark("q-0004-which-parts-are-optional", "Keeper")
        status, report = self.run_check()
        self.assertEqual(1, status)
        self.assertEqual([LOCAL_RULES], [note["record"] for note in report["diagnostics"]])
        self.assertIn("not UTF-8", report["diagnostics"][0]["problem"])


class TheRolesChecked(Roles):
    """The check refuses a mark the table lacks, and finds the open questions no role holds."""

    def said_of(self, word: str) -> list[str]:
        return [note.finding for note in self.checked().findings if word in note.finding]

    def test_a_mark_the_table_lacks_fails_until_the_row_is_there_on_a_closed_question_too(self) -> None:
        for stem in ("q-0004-which-parts-are-optional", "q-0005-is-the-id-a-path"):
            self.mark(stem, "Method")
        self.table(("Keeper", "Keeper"))

        status, report = self.run_check()

        self.assertEqual(1, status)
        self.assertEqual(2, len(report["diagnostics"]), report["diagnostics"])
        for note in report["diagnostics"]:
            self.assertIn("role is `Method`, which the table of roles in local.rules.md does not name", note["problem"])

        self.table(*self.HELD)
        self.assertEqual([], self.problems())
        self.assertEqual(0, self.run_check()[0])

    def test_a_mark_in_a_tree_with_no_table_fails(self) -> None:
        for role in ("Method", "none"):
            with self.subTest(role=role):
                self.seed()
                self.mark("q-0004-which-parts-are-optional", role)

                self.assertEqual(1, len(self.problems()), self.problems())
                self.assertIn("holds no table of roles", self.problems()[0])

    def test_an_empty_mark_is_a_diagnostic_and_none_is_not(self) -> None:
        self.table(*self.HELD)
        self.mark("q-0001-which-store-holds-the-questions", "Keeper")
        self.mark("q-0002-what-an-entry-holds", "none")
        self.assertEqual([], self.problems())

        self.mark("q-0004-which-parts-are-optional", "")

        self.assertEqual(1, len(self.problems()), self.problems())
        self.assertIn("role is empty", self.problems()[0])

    def test_a_mark_that_repeats_its_parents_role_is_found(self) -> None:
        self.table(*self.HELD)
        self.mark("q-0001-which-store-holds-the-questions", "Keeper")
        self.mark("q-0004-which-parts-are-optional", "Keeper")
        self.mark("q-0010-how-do-sessions-reach-each-other", "none")
        self.mark("q-0003-how-is-a-subtree-archived", "Method")

        found = self.said_of("repeats")

        self.assertEqual(["q-0004", "q-0010"], [line.split()[0] for line in found])
        self.assertEqual(0, self.run_check()[0])

    def test_a_mark_the_table_lacks_is_never_advised_a_call_that_would_be_refused(self) -> None:
        self.table(*self.HELD)
        self.mark("q-0001-which-store-holds-the-questions", "Gone")
        self.mark("q-0004-which-parts-are-optional", "Gone")

        self.assertEqual(2, len(self.problems()), self.problems())
        self.assertEqual([], self.said_of("repeats"))

    def test_the_open_questions_no_role_holds_are_found_by_the_topmost_of_each_stretch(self) -> None:
        self.table(*self.HELD)

        self.assertEqual([("q-0001", "5 open questions"), ("q-0010", "1 open question")], self.stretches())

        self.mark("q-0002-what-an-entry-holds", "Keeper")
        self.assertEqual([("q-0001", "3 open questions"), ("q-0010", "1 open question")], self.stretches())

        self.mark("q-0001-which-store-holds-the-questions", "Method")
        self.mark("q-0010-how-do-sessions-reach-each-other", "Method")
        self.assertEqual([], self.stretches())

        self.mark("q-0003-how-is-a-subtree-archived", "none")
        self.assertEqual([("q-0003", "2 open questions")], self.stretches())

    def stretches(self) -> list[tuple[str, str]]:
        found = [re.match(r"(\S+) .*: (\d+ open questions?)", line) for line in self.said_of("no role")]
        return [(each.group(1), each.group(2)) for each in found]

    def test_a_stretch_runs_through_a_closed_question_it_does_not_count(self) -> None:
        self.table(*self.HELD)
        self.mark("q-0001-which-store-holds-the-questions", "Keeper")
        self.mark("q-0008-is-the-lean-optional", "none")
        self.question("q-0014-still-open-below", "Still open below?", "q-0008")

        self.assertEqual([("q-0008", "1 open question"), ("q-0010", "1 open question")], self.stretches())

    def test_a_tree_with_no_table_is_told_of_no_role(self) -> None:
        self.assertEqual([], self.said_of("role"))


Q1, Q2, Q3, Q4, Q7, Q10 = (
    "q-0001-which-store-holds-the-questions",
    "q-0002-what-an-entry-holds",
    "q-0003-how-is-a-subtree-archived",
    "q-0004-which-parts-are-optional",
    "q-0007-who-moves-a-subtree",
    "q-0010-how-do-sessions-reach-each-other",
)


class TheRoleGiven(Roles):
    """`open --role` and `role` write a question's role, and no call leaves a mark repeating the
    parent's role (docs/architecture.md: "Question store")."""

    def setUp(self) -> None:
        super().setUp()
        self.table(*self.HELD)
        self.mark(Q1, "Keeper")

    def marks(self, *stems: str) -> list[str | None]:
        return [self.part(stem, "role") for stem in stems]

    def test_role_writes_a_mark_only_where_it_differs_from_the_parents_role(self) -> None:
        self.called("role", "q-0004", "Method")
        self.assertEqual("Method", self.part(Q4, "role"))
        self.assertEqual("Method", self.role("q-0008"))

        self.called("role", "q-0004", "Keeper")
        self.assertIsNone(self.part(Q4, "role"))
        self.assertEqual("Keeper", self.role("q-0008"))

    def test_role_none_is_written_under_a_role_and_taken_off_a_root(self) -> None:
        self.called("role", "q-0004", "none")
        self.assertEqual("none", self.part(Q4, "role"))
        self.assertIsNone(self.role("q-0004"))

        self.called("role", "q-0001", "none")
        self.assertEqual([None, None], self.marks(Q1, Q4))

    def test_a_question_that_already_has_the_role_is_said_to_and_nothing_is_written(self) -> None:
        self.mark(Q4, "Method")
        for identity, role in (("q-0002", "Keeper"), ("q-0004", "Method"), ("q-0010", "none")):
            with self.subTest(identity=identity):
                untouched = self.snapshot()

                said = self.called("role", identity, role)

                self.assertEqual(untouched, self.snapshot())
                self.assertIn("nothing written", said)
                self.assertEqual(1, len(said.splitlines()), said)

    def test_a_closed_question_takes_a_role_and_loses_a_bad_mark(self) -> None:
        self.mark("q-0005-is-the-id-a-path", "Gone")
        self.assertEqual(1, self.run_check()[0])

        self.called("role", "q-0005", "Keeper")

        self.assertIsNone(self.part("q-0005-is-the-id-a-path", "role"))
        self.assertEqual(0, self.run_check()[0])

    def test_an_empty_mark_is_taken_off_by_the_parents_role(self) -> None:
        self.mark(Q4, "")

        self.called("role", "q-0004", "Keeper")

        self.assertIsNone(self.part(Q4, "role"))

    def test_open_writes_the_role_given_only_where_it_differs(self) -> None:
        self.called("open", "Another roles?", "--under", "q-0004", "--role", "Method")
        self.called("open", "The parents own?", "--under", "q-0004", "--role", "Keeper")
        self.called("open", "Said nothing?", "--under", "q-0004")
        self.called("open", "Nobodys?", "--under", "q-0004", "--role", "none")
        self.called("open", "A root with a role?", "--role", "Method")

        self.assertEqual(
            ["Method", None, None, "none", "Method"],
            self.marks("q-open2a-another-roles", "q-open3a-the-parents-own", "q-open4a-said-nothing",
                       "q-open5a-nobodys", "q-open6a-a-root-with-a-role"),
        )

    def test_a_parents_role_moves_unmarked_children_and_leaves_a_marked_one_its_role(self) -> None:
        self.mark(Q4, "Method")

        self.called("role", "q-0002", "Landing")

        self.assertEqual(["Landing", "Method"], [self.role("q-0002"), self.role("q-0004")])
        self.assertEqual("Method", self.part(Q4, "role"))

    def test_a_mark_the_parents_new_role_repeats_is_taken_off(self) -> None:
        self.mark(Q4, "Method")

        self.called("role", "q-0002", "Method")

        self.assertEqual(["Method", None], self.marks(Q2, Q4))
        self.assertEqual("Method", self.role("q-0004"))

    def test_a_mark_the_new_parent_repeats_is_taken_off_at_a_move(self) -> None:
        self.mark(Q4, "Method")
        self.mark(Q3, "Method")

        self.called("move", "q-0004", "--under", "q-0003")

        self.assertIsNone(self.part(Q4, "role"))
        self.assertEqual("Method", self.role("q-0004"))

    def test_a_mark_the_question_opened_between_repeats_is_taken_off(self) -> None:
        self.mark(Q4, "Method")

        self.called("open", "Between them?", "--between", "q-0002", "q-0004", "--role", "Method")

        self.assertEqual(["Method", None], self.marks("q-open2a-between-them", Q4))
        self.assertEqual("Method", self.role("q-0004"))

    def test_a_mark_that_repeated_before_the_call_is_left_until_the_call_names_it(self) -> None:
        self.mark(Q4, "Keeper")

        self.called("role", "q-0003", "Method")
        self.assertEqual("Keeper", self.part(Q4, "role"))

        self.called("role", "q-0004", "Keeper")
        self.assertIsNone(self.part(Q4, "role"))

        self.mark(Q4, "Keeper")
        self.called("lean", "q-0004", "eight")
        self.assertIsNone(self.part(Q4, "role"))

    def test_a_child_changed_meanwhile_refuses_the_call_with_its_parent_unwritten(self) -> None:
        self.mark(Q4, "Method")
        parent = self.entry_text(Q2)
        theirs = self.entry_text(Q4).replace("optional?", "mandatory?")

        with self.assertRaises(questions.Refused):
            questions.declare(
                self.root, "s-alpha", [questions.Clause("roles", "q-0002", text="Method")], TODAY,
                between=lambda: self.write(f"{STORE}/{Q4}.md", theirs), now=NOW,
            )

        self.assertEqual([parent, theirs], [self.entry_text(Q2), self.entry_text(Q4)])

    def test_a_role_the_table_lacks_is_refused_naming_those_it_has(self) -> None:
        for argv in (("role", "q-0004", "Metod"), ("open", "Another?", "--under", "q-0004", "--role", "Metod"), ("role", "q-0004", "")):
            with self.subTest(argv=argv):
                self.assertRefused("names Keeper, Method, Landing", *argv)

    def test_a_wrong_table_refuses_a_role_and_not_none(self) -> None:
        self.table(("Keeper", "Keeper"), ("Method", "Method"), ("Method", "Mia"))

        self.assertRefused("line 9: the role Method stands on two rows", "role", "q-0004", "Method")
        self.called("role", "q-0004", "none")

        self.assertEqual("none", self.part(Q4, "role"))

    def test_a_tree_with_no_table_refuses_every_role_and_says_what_makes_one(self) -> None:
        (self.root / LOCAL_RULES).unlink()

        for role in ("Method", "none"):
            for argv in (("role", "q-0004", role), ("open", "Another?", "--under", "q-0004", "--role", role)):
                with self.subTest(argv=argv):
                    self.assertRefused("a table headed `| role | session | zone |`", *argv)


class WhatARoleSays(Roles):
    """A call says each role it changed, whom to tell, and asks where the role or the place is in doubt."""

    def setUp(self) -> None:
        super().setUp()
        self.table(*self.HELD)
        self.mark(Q1, "Keeper")

    def said_of_roles(self, *argv: str) -> list[str]:
        return [line for line in self.called(*argv).splitlines() if not line.startswith(("wrote ", "opened "))]

    def bearing(self, tag: str, name: str) -> None:
        sessions.take_name(self.root, tag, name, NOW)

    def test_a_move_across_roles_names_the_moved_and_the_unmarked_under_it(self) -> None:
        self.mark(Q10, "Method")
        self.mark("q-0013-does-the-mover-repair-links", "Landing")

        self.assertEqual(
            ["role changed: q-0003 How is a subtree archived? — Keeper → Method",
             "role changed: q-0007 Who moves a subtree? — Keeper → Method",
             "role changed: q-0009 Are twins found by embeddings? — Keeper → Method"],
            self.said_of_roles("move", "q-0003", "--under", "q-0010"),
        )

    def test_a_move_within_one_role_says_nothing_of_roles(self) -> None:
        self.assertEqual([], self.said_of_roles("move", "q-0007", "--under", "q-0002"))

    def test_a_move_to_the_root_leaves_no_role(self) -> None:
        self.assertEqual(
            ["role changed: q-0007 Who moves a subtree? — Keeper → none",
             "role changed: q-0013 Does the mover repair links? — Keeper → none"],
            self.said_of_roles("move", "q-0007", "--to-root"),
        )

    def test_open_between_names_the_child_it_seated_under_another_role(self) -> None:
        said = self.said_of_roles("open", "Between them?", "--between", "q-0002", "q-0004", "--role", "Method")

        self.assertEqual(
            ["role changed: q-0004 Which parts are optional? — Keeper → Method",
             "role changed: q-0008 Is the lean optional? — Keeper → Method"],
            said[:2],
        )

    def test_a_mark_taken_off_a_question_the_call_did_not_name_is_said(self) -> None:
        self.mark(Q4, "Method")

        said = self.said_of_roles("role", "q-0002", "Method")

        self.assertIn("mark taken off: q-0004 Which parts are optional?, whose parent now has its role, Method", said)
        self.assertNotIn("role changed: q-0004", "\n".join(said))

        self.assertNotIn("mark taken off", "\n".join(self.said_of_roles("role", "q-0002", "Keeper")))

    def test_the_holder_of_the_role_given_is_named_to_be_told(self) -> None:
        self.bearing("s-beta", "Method")

        for argv in (("role", "q-0004", "Method"), ("open", "Another?", "--under", "q-0002", "--role", "Method")):
            with self.subTest(argv=argv):
                self.assertIn("tell session Method s-beta: Method is the role it holds", self.said_of_roles(*argv))

    def test_a_holder_not_running_and_a_role_no_session_holds_are_said_so(self) -> None:
        self.assertIn(
            "Method is held by session Method, and no running session bears that name", self.said_of_roles("role", "q-0004", "Method")
        )
        self.assertIn("Landing is held by no session", self.said_of_roles("role", "q-0003", "Landing"))

    def test_a_holder_whose_session_ended_is_not_told(self) -> None:
        self.bearing("s-beta", "Method")
        row = next(each.record for each in sessions.rows(self.root)[0] if each.tag == "s-beta")
        self.write(row, self.read(row).replace("running", "ended", 1))

        self.assertIn(
            "Method is held by session Method, and no running session bears that name", self.said_of_roles("role", "q-0004", "Method")
        )

    def test_a_mark_in_a_cycle_is_kept_since_the_parents_role_is_its_own(self) -> None:
        self.write(f"{STORE}/{Q1}.md", self.entry_text(Q1).replace("- **state** ", "- **part of** q-0002\n- **state** ", 1))

        self.assertEqual([], self.said_of_roles("lean", "q-0001", "a lean"))

        self.assertEqual("Keeper", self.part(Q1, "role"))

    def test_the_callers_own_role_is_told_to_nobody(self) -> None:
        self.bearing("s-alpha", "Method")

        self.assertEqual([], [line for line in self.said_of_roles("role", "q-0004", "Method") if "held" in line or "tell" in line])

    def test_a_role_other_than_the_parents_asks_whether_it_is_a_part_or_a_dependency(self) -> None:
        asked = "a part of it, or something it waits on"

        def asks(*argv: str) -> list[str]:
            return [line for line in self.said_of_roles(*argv) if asked in line]

        self.assertEqual(1, len(asks("role", "q-0004", "Method")))
        under = asks("open", "Another?", "--under", "q-0002", "--role", "Method")
        self.assertEqual(1, len(under))
        self.assertIn("q-0002 What an entry holds?", under[0])
        self.assertIn("Keeper", under[0])
        for argv in (
            ("open", "Same?", "--under", "q-0002", "--role", "Keeper"),
            ("open", "Nobodys?", "--under", "q-0002", "--role", "none"),
            ("open", "Under no role?", "--under", "q-0010", "--role", "Method"),
            ("open", "A root?", "--role", "Method"),
            ("open", "Said nothing?", "--under", "q-0002"),
        ):
            with self.subTest(argv=argv):
                self.assertEqual([], asks(*argv))

    def test_open_with_no_role_says_the_one_it_has_and_how_to_give_another(self) -> None:
        self.assertEqual(
            ["q-open2a has its parent's role, Keeper; where another role answers for it, `role q-open2a <role>`"],
            self.said_of_roles("open", "Said nothing?", "--under", "q-0002"),
        )
        self.assertEqual(
            ["q-open3a has no role; `role q-open3a <role>` gives one, of Keeper, Method, Landing"],
            self.said_of_roles("open", "A root?"),
        )

    def test_open_over_a_wrong_table_writes_and_says_the_table_is_wrong(self) -> None:
        self.table(("Method", "Method"), ("Method", "Mia"))

        said = self.said_of_roles("open", "Said nothing?", "--under", "q-0002")

        self.assertTrue((self.root / STORE / "q-open2a-said-nothing.md").is_file())
        self.assertEqual(1, len(said), said)
        self.assertIn("line 8: the role Method stands on two rows", said[0])

    def test_a_tree_with_no_table_hears_nothing_of_roles(self) -> None:
        self.seed()
        (self.root / LOCAL_RULES).unlink()

        for argv in (("open", "Said nothing?", "--under", "q-0002"), ("move", "q-0007", "--under", "q-0002")):
            with self.subTest(argv=argv):
                self.assertEqual([], self.said_of_roles(*argv))


class Refusals(Declared):
    """What the store refuses whatever form the call takes."""

    def test_an_id_no_entry_holds_says_to_draw_the_window_again(self) -> None:
        self.assertRefused("draw the window again", "at", "q-0099")

    def test_a_question_nobody_holds(self) -> None:
        self.assertRefused("no entry holds q-0099", "lean", "q-0099", "a lean")

    def test_a_between_whose_lower_is_not_part_of_the_upper(self) -> None:
        self.assertRefused("q-0004 Which parts are optional? is not part of q-0003 How is a subtree archived?", "open", "Misplaced?", "--between", "q-0003", "q-0004")

    def test_a_move_that_makes_a_cycle(self) -> None:
        self.assertRefused("cycle", "move", "q-0002", "--under", "q-0004")

    def test_a_dependency_that_makes_a_cycle(self) -> None:
        self.called("depend", "q-0004", "--on", "q-0003")

        self.assertRefused("cycle", "depend", "q-0003", "--on", "q-0004")

    def test_a_prune_that_leaves_an_open_child(self) -> None:
        self.assertRefused("leaves q-0007 Who moves a subtree? open", "close", "q-0003", "pruned", "not worth holding")

    def test_a_kind_without_its_pointer(self) -> None:
        self.assertRefused("no answer", "close", "q-0004", "decided")

    def test_a_decided_answer_that_does_not_resolve(self) -> None:
        self.assertRefused("does not resolve", "close", "q-0004", "decided", "[gone](../gone.md)")

    def test_a_session_nobody_registered(self) -> None:
        self.assertRefused("no session s-nobody", "at", "q-0004", session="s-nobody")


class Interference(Declared):
    """What another writer does between a call's validation and its write."""

    def declare_with(self, clauses: list[questions.Clause], meanwhile) -> None:
        questions.declare(self.root, "s-alpha", clauses, TODAY, between=meanwhile, now=NOW)

    def test_an_entry_changed_on_disk_refuses_the_call_and_keeps_the_other_writers_text(self) -> None:
        intruder = entry("q-0004", "Which parts are optional?", {"part of": "q-0002", "state": "open", "lean": "theirs"})
        before = self.snapshot()

        with self.assertRaises(questions.Refused) as refused:
            self.declare_with(
                [questions.Clause("leans", "q-0004", text="mine")],
                lambda: self.write(f"{STORE}/q-0004-which-parts-are-optional.md", intruder),
            )

        self.assertIn("changed since this call read it", str(refused.exception))
        self.assertEqual(intruder, self.entry_text("q-0004-which-parts-are-optional"))
        after = self.snapshot()
        del before[f"{STORE}/q-0004-which-parts-are-optional.md"], after[f"{STORE}/q-0004-which-parts-are-optional.md"]
        self.assertEqual(before, after, "nothing else was written")

    def test_an_open_raced_past_its_attempts_is_refused_and_writes_nothing_of_its_own(self) -> None:
        theirs = entry("q-open2a", "Their question?", {"state": "open"})

        with mock.patch.object(questions, "OPEN_ATTEMPTS", 1), self.assertRaises(questions.Taken):
            self.declare_with(
                [questions.Clause("opens", text="My question?")],
                lambda: self.write(f"{STORE}/q-open2a-their-question.md", theirs),
            )

        self.assertEqual([], [path for path in (self.root / STORE).glob("*.md") if "My question?" in path.read_text(encoding="utf-8")])

    def test_a_sessions_at_changes_its_own_line_and_keeps_one_another_session_wrote_meanwhile(self) -> None:
        def beta_moves() -> None:
            self.write(SESSIONS, session_lines(self.root).replace("s-beta running 2026-09-29T11:00Z q-0010", "s-beta running 2026-09-29T11:59Z q-0001 q-0010"))

        self.declare_with([questions.Clause("at", "q-0002")], beta_moves)

        self.assertEqual(
            "s-gamma ended 2026-09-28 q-0003\n"
            "s-beta running 2026-09-29T11:59Z q-0001 q-0010\n"
            "s-alpha running 2026-09-29T12:00Z q-0002 q-0004,q-0001\n",
            session_lines(self.root),
        )

    def test_an_entry_is_replaced_whole_so_a_reader_never_meets_half_of_it(self) -> None:
        """A second name of the file keeps the text it had: a write in place would show there."""
        entry_path = self.root / STORE / "q-0004-which-parts-are-optional.md"
        before = self.entry_text(entry_path.stem)
        os.link(entry_path, self.root / "as-it-was.md")

        self.declare_with([questions.Clause("leans", "q-0004", text="mine")], None)

        self.assertIn("mine", self.entry_text(entry_path.stem))
        self.assertEqual(before, self.read("as-it-was.md"))
        self.assertEqual([], [name for name in folder_listing(self.root / STORE) if name.endswith(".tmp")])

    def test_a_write_that_fails_partway_stops_and_reports_what_it_wrote(self) -> None:
        def sessions_folder_becomes_a_file() -> None:
            self.write(sessions.ROWS, "not a folder\n")

        with self.assertRaises(questions.WriteInterrupted) as stopped:
            self.declare_with(
                [questions.Clause("at", "q-0004"), questions.Clause("leans", "q-0004", text="written first")],
                sessions_folder_becomes_a_file,
            )

        self.assertEqual([f"{STORE}/q-0004-which-parts-are-optional.md"], stopped.exception.completed)
        self.assertEqual(sessions.ROWS, stopped.exception.failed)
        self.assertIn("written first", self.entry_text("q-0004-which-parts-are-optional"))


class InOrder(Declared):
    def test_clauses_apply_in_order_and_at_is_checked_against_the_result(self) -> None:
        """The writer's front door takes a list, as a judge's typed value will reach it."""
        written = questions.declare(
            self.root,
            "s-alpha",
            [
                questions.Clause("at", "q-open3a"),
                questions.Clause("opens", other="q-0004", text="Is the owner optional?"),
                questions.Clause("opens", other="q-0004", text="Is the owner required at birth?"),
                questions.Clause("closes", "q-open2a", other="merged", text="q-open3a"),
            ],
            TODAY,
        )

        self.assertEqual(["q-open2a", "q-open3a"], written.opened)
        self.assertIn(
            "- **state** closed:merged\n- **answer** q-open3a",
            self.read(f"{STORE}/q-open2a-is-the-owner-optional.md"),
            "the merge finished its subtree, which stays where it is",
        )
        self.assertIn("- **state** open", self.entry_text("q-open3a-is-the-owner-required-at-birth"))
        self.assertEqual("q-open3a", self.own_line().split()[3])

    def test_a_prune_goes_through_once_the_child_that_stands_alone_is_moved_out_first(self) -> None:
        self.called("move", "q-0007", "--to-root")
        self.called("close", "q-0003", "pruned", "archiving is the mover's")

        self.assertIn("closed:pruned", self.entry_text("q-0003-how-is-a-subtree-archived"))


class ARoundTrip(Declared):
    def test_opens_attaches_closes_and_prunes_and_leaves_no_problem_behind(self) -> None:
        before = self.problems()

        for call in (
            ("open", "Is the owner optional?", "--under", "q-0004"),
            ("at", "q-open2a"),
            ("open", "Must an owner exist at birth?", "--under", "q-open2a"),
            ("close", "q-open3a", "decided", "[the record](../record.md) — the user, 2026-09-29"),
            ("at", "q-0004"),
            ("close", "q-open2a", "pruned", "the store keeps no owner rule"),
        ):
            self.called(*call)

        self.assertEqual(before, self.problems(), "the fixture's flat ids are reported as before, and nothing more")
        self.assertIn("closed:pruned", self.read(f"{STORE}/q-open2a-is-the-owner-optional.md"))
        self.assertNotIn("q-open2a", self.said("--tree", "q-0004")[1], "the finished subtree left the live tree")


class NoStoreToDraw(RepositoryCase):
    def test_the_window_says_there_is_no_store_and_exits_zero(self) -> None:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            status = questions.main(["--window", "--session", "s-alpha"], root=self.root)

        self.assertEqual(0, status)
        self.assertIn("no store", out.getvalue())


class NoStore(RepositoryCase):
    def test_a_tree_without_a_store_says_so_and_exits_zero(self) -> None:
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            status = questions.main(["--check"], root=self.root)

        self.assertEqual(0, status)
        self.assertEqual("absent", json.loads(said.getvalue())["store"])


SHELF = ".agents/skills/questions/STORE-ARRIVAL.md"
# The fixture's own words, never the shipped ones, so a seed that carried words of its own would
# be caught writing them.
FIXTURE_ROOTS = ("What is the fixture for?", "How is the fixture built?", "Where does the fixture live?")


def shelf(*roots: str) -> str:
    lines = "".join(f"{root}\n" for root in roots)
    return f"# What the store holds before anything has happened in it\n\nMachine input.\n\n```roots\n{lines}```\n"


class Seeding(RepositoryCase):
    """A store that holds no entry opens with the roots its shelf words or names the declaration of;
    one that holds any is the project's and is left."""

    def setUp(self) -> None:
        super().setUp()
        remember_windows_in_the_case(self)
        self.write(SHELF, shelf(*FIXTURE_ROOTS))

    def seeded(self) -> list[str]:
        return questions.seed(self.root, NOW)

    def snapshot(self) -> dict[str, bytes]:
        return {name: (self.root / name).read_bytes() for name in folder_listing(self.root)}

    def test_an_empty_store_opens_with_the_shelf_roots_in_order_and_nothing_under_them(self) -> None:
        written = self.seeded()

        store = questions.read_store(self.root)
        self.assertEqual(3, len(written))
        self.assertEqual(["q-open2a", "q-open3a", "q-open4a"], [read.identity for read in store.roots])
        self.assertEqual(list(FIXTURE_ROOTS), [read.question for read in store.roots])
        self.assertTrue(all(read.open and read.parent is None for read in store.roots))
        self.assertEqual({}, store.children)
        checked = questions.check(self.root)
        self.assertEqual([], checked.diagnostics)
        self.assertEqual(3, checked.entries)

    def test_seeding_registers_no_session(self) -> None:
        self.seeded()

        self.assertFalse((self.root / SESSIONS).exists())

    def test_a_store_holding_a_live_entry_is_left_as_it_stands(self) -> None:
        self.write(f"{STORE}/q-0001-whose-store-is-this.md", entry("q-0001", "Whose store is this?", {"state": "open"}))
        untouched = self.snapshot()

        self.assertEqual([], self.seeded())
        self.assertEqual(untouched, self.snapshot())

    def test_a_store_holding_only_an_archived_entry_is_left_as_it_stands(self) -> None:
        self.write(
            f"{STORE}/done/q-0001-whose-store-was-this.md",
            entry("q-0001", "Whose store was this?", {"state": "closed:pruned", "answer": "nobody asked"}),
        )
        untouched = self.snapshot()

        self.assertEqual([], self.seeded())
        self.assertEqual(untouched, self.snapshot())

    def test_a_sessions_file_alone_is_no_entry_and_the_store_is_seeded(self) -> None:
        self.write(SESSIONS, "s-alpha running 2026-09-29 -\n")

        self.assertEqual(3, len(self.seeded()))
        self.assertEqual("s-alpha running 2026-09-29 -\n", session_lines(self.root))

    def test_a_shelf_that_cannot_say_the_roots_is_refused_with_nothing_written(self) -> None:
        for said, reason in (
            (None, "no shelf"),
            ("# What the store holds\n\nNo block here.\n", "no `roots` block"),
            ("# What the store holds\n\n```roots\n\n```\n", "names no root"),
        ):
            with self.subTest(reason=reason):
                if said is None:
                    (self.root / SHELF).unlink(missing_ok=True)
                else:
                    self.write(SHELF, said)
                with self.assertRaises(questions.Refused) as refused:
                    self.seeded()
                self.assertIn(reason, str(refused.exception))
                self.assertFalse((self.root / STORE).exists())

    def test_the_command_says_what_it_wrote_then_that_the_store_was_left(self) -> None:
        first, second = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(first):
            seeded = questions.main(["--seed"], root=self.root, today=TODAY, now=NOW)
        with contextlib.redirect_stdout(second):
            left = questions.main(["--seed"], root=self.root, today=TODAY, now=NOW)

        self.assertEqual(0, seeded)
        self.assertEqual(3, first.getvalue().count("wrote docs/questions/q-open"))
        self.assertEqual(0, left)
        self.assertIn("holds entries; left as it stands", second.getvalue())

    def test_the_command_refuses_a_shelf_with_no_roots(self) -> None:
        (self.root / SHELF).unlink()
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            status = questions.main(["--seed"], root=self.root, today=TODAY, now=NOW)

        self.assertEqual(2, status)
        self.assertIn("refused: seed:", said.getvalue())


DECLARING = ".agents/skills/fixture/FIXTURE-ARRIVAL.md"
# Words found nowhere on the store's shelf, so a seed that kept the shelf's line would be caught.
DECLARED = "What does the fixture's own mechanism say it is for?"


def declaring_shelf(*lines: str) -> str:
    said = "".join(f"{line}\n" for line in lines)
    return f"# What the fixture's mechanism puts into a fresh tree\n\nMachine input.\n\n```root\n{said}```\n"


class DeclaredRoots(RepositoryCase):
    """A root a mechanism declares is read from that mechanism's shelf, in the place the store's
    shelf names it; a declaration that cannot be read is a damaged tree, and nothing is written."""

    def setUp(self) -> None:
        super().setUp()
        remember_windows_in_the_case(self)
        self.write(SHELF, shelf(f"from {DECLARING}", *FIXTURE_ROOTS[1:]))
        self.write(DECLARING, declaring_shelf(DECLARED))

    def seeded(self) -> list[str]:
        return questions.seed(self.root, NOW)

    def refused(self, reason: str) -> None:
        with self.assertRaises(questions.Refused) as refused:
            self.seeded()
        self.assertIn(reason, str(refused.exception))
        self.assertFalse((self.root / STORE).exists())

    def test_a_declared_root_named_between_worded_ones_is_seeded_between_them(self) -> None:
        self.write(SHELF, shelf(FIXTURE_ROOTS[1], f"from {DECLARING}", FIXTURE_ROOTS[2]))

        self.seeded()

        self.assertEqual(
            [FIXTURE_ROOTS[1], DECLARED, FIXTURE_ROOTS[2]],
            [read.question for read in questions.read_store(self.root).roots],
        )

    def test_a_declared_root_is_seeded_in_the_place_the_store_shelf_names_it(self) -> None:
        written = self.seeded()

        store = questions.read_store(self.root)
        self.assertEqual(3, len(written))
        self.assertEqual([DECLARED, *FIXTURE_ROOTS[1:]], [read.question for read in store.roots])
        self.assertEqual(["q-open2a", "q-open3a", "q-open4a"], [read.identity for read in store.roots])
        self.assertEqual([], questions.check(self.root).diagnostics)

    def test_the_command_seeds_a_declared_root(self) -> None:
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            status = questions.main(["--seed"], root=self.root, today=TODAY, now=NOW)

        self.assertEqual(0, status, said.getvalue())
        self.assertIn(DECLARED, [read.question for read in questions.read_store(self.root).roots])

    def test_a_declaration_read_with_windows_line_ends_is_its_words(self) -> None:
        self.write(DECLARING, declaring_shelf(DECLARED).replace("\n", "\r\n"))

        self.seeded()

        self.assertEqual(DECLARED, questions.read_store(self.root).roots[0].question)

    def test_a_declaration_that_cannot_be_read_is_refused_naming_its_shelf(self) -> None:
        for said, reason in (
            (None, "no shelf"),
            ("# A shelf\n\nNo block here.\n", "no `root` block"),
            ("# A shelf\n\n```roots\nWhat is this for?\n```\n", "no `root` block"),
            (declaring_shelf(), "exactly one"),
            (declaring_shelf(DECLARED, "And what else?"), "exactly one"),
        ):
            with self.subTest(reason=reason, said=said):
                if said is None:
                    (self.root / DECLARING).unlink(missing_ok=True)
                else:
                    self.write(DECLARING, said)
                self.refused(reason)
                self.refused(DECLARING)

    def test_a_from_line_that_names_no_shelf_under_agents_is_refused_naming_the_line(self) -> None:
        # Each names a file that is there, so the refusal is the path's form and never a missing shelf.
        spaced = ".agents/skills/fixture/FIXTURE ARRIVAL.md"
        self.write(spaced, declaring_shelf(DECLARED))
        self.write("docs/FIXTURE-ARRIVAL.md", declaring_shelf(DECLARED))
        for path in (
            ".agents/skills/../skills/fixture/FIXTURE-ARRIVAL.md",
            "./.agents/skills/fixture/FIXTURE-ARRIVAL.md",
            ".agents\\skills\\fixture\\FIXTURE-ARRIVAL.md",
            spaced,
            ".agents//skills/fixture/FIXTURE-ARRIVAL.md",
            "docs/FIXTURE-ARRIVAL.md",
            "/.agents/skills/fixture/FIXTURE-ARRIVAL.md",
        ):
            with self.subTest(path=path):
                self.write(SHELF, shelf(f"from {path}", *FIXTURE_ROOTS[1:]))
                self.refused("not a normalised path under `.agents/`")
                self.refused(f"from {path}")

    def test_two_lines_naming_one_shelf_are_refused(self) -> None:
        self.write(SHELF, shelf(f"from {DECLARING}", f"from {DECLARING}", FIXTURE_ROOTS[2]))

        self.refused(f"from {DECLARING}")

    def test_a_declared_root_worded_as_another_root_is_refused(self) -> None:
        self.write(DECLARING, declaring_shelf(FIXTURE_ROOTS[1]))

        self.refused(FIXTURE_ROOTS[1])

    def test_a_from_line_read_with_no_reader_is_refused(self) -> None:
        with self.assertRaises(questions.Refused) as refused:
            questions.arrival_roots(shelf(f"from {DECLARING}", *FIXTURE_ROOTS[1:]))

        self.assertIn(f"from {DECLARING}", str(refused.exception))

    def test_a_shelf_of_words_alone_reads_as_its_words_with_no_reader(self) -> None:
        self.assertEqual(list(FIXTURE_ROOTS), questions.arrival_roots(shelf(*FIXTURE_ROOTS)))

    def test_a_store_holding_an_entry_is_left_though_a_shelf_declares_a_root(self) -> None:
        self.write(f"{STORE}/q-0001-whose-store-is-this.md", entry("q-0001", "Whose store is this?", {"state": "open"}))
        untouched = {name: (self.root / name).read_bytes() for name in folder_listing(self.root)}

        self.assertEqual([], self.seeded())
        self.assertEqual(untouched, {name: (self.root / name).read_bytes() for name in folder_listing(self.root)})

        # The store is the project's before any shelf is read, so a declaration gone bad is not met.
        self.write(DECLARING, "# A shelf\n\nNo block.\n")
        untouched = {name: (self.root / name).read_bytes() for name in folder_listing(self.root)}
        self.assertEqual([], self.seeded())
        self.assertEqual(untouched, {name: (self.root / name).read_bytes() for name in folder_listing(self.root)})

    def test_the_shipped_shelves_seed_the_three_roots_of_today_in_their_order(self) -> None:
        core = Path(__file__).resolve().parents[4]
        for name in (SHELF, ".agents/skills/product/PRODUCT-ARRIVAL.md"):
            self.write(name, (core / name).read_text(encoding="utf-8"))

        self.seeded()

        self.assertEqual(
            ["What is this project for?", "How is this project built?", "What landscape does this project evolve in?"],
            [read.question for read in questions.read_store(self.root).roots],
        )

    def test_the_store_reads_a_declaration_by_its_own_grammar(self) -> None:
        self.assertEqual(DECLARED, questions.declared_root(declaring_shelf(DECLARED)))
        self.assertEqual(DECLARED, questions.declared_root(f"Prose.\r\n\r\n```root\r\n  {DECLARED}  \r\n```\r\n"))
        for said in ("No block.\n", "```roots\nWhat?\n```\n", declaring_shelf(), declaring_shelf("One?", "Two?")):
            with self.subTest(said=said), self.assertRaises(questions.Refused):
                questions.declared_root(said)


class AQuestionAskingThePerson(Declared):
    """A decision left for the person is an open question carrying `asks`: every wake shows it
    until the person's answer takes its mark off; a close refuses while it stands, save a merge or
    a supersession, which carries it on (01-0011.0110.0090)."""

    SECTION = "asking the person, each to put to them as a decision:"

    def asks(self, question: str) -> str | None:
        """The part on the live entry whose question reads so, wherever a write moved it."""
        store = questions.read_store(self.root)
        found = [read for read in store.index.values() if read.question == question and not read.archived]
        self.assertEqual(1, len(found), question)
        said = found[0].parts.get("asks")
        return said.value if said else None

    def wake(self) -> str:
        return self.said("--wake", "--session", "s-alpha")[1]

    def test_ask_marks_an_open_question_as_asking_the_person(self) -> None:
        self.called("ask", "q-0007")

        self.assertEqual("the person, 2026-09-29", self.asks("Who moves a subtree?"))
        self.assertNotIn("asks", self.said("--check")[1], "the fixture's flat ids fail the check; no finding names the part")

    def test_ask_on_a_closed_question_is_refused_and_writes_nothing(self) -> None:
        self.assertRefused("closed", "ask", "q-0005")

    def test_ask_on_a_question_already_asking_writes_nothing_and_says_so(self) -> None:
        self.called("ask", "q-0007")
        written = self.snapshot()

        status, said = self.call("ask", "q-0007", now=NOW + timedelta(days=2))

        self.assertEqual(0, status, said)
        self.assertIn("already asks", said)
        self.assertEqual(written, self.snapshot())

    def test_every_other_write_of_the_entry_keeps_it(self) -> None:
        self.called("ask", "q-0007")
        later = NOW
        for argv in (
            ("at", "q-0007"),
            ("lean", "q-0007", "the mover"),
            ("rung", "q-0007", "development: a feature"),
            ("suspect", "q-0007"),
            ("clear", "q-0007"),
            ("depend", "q-0007", "--on", "q-0010"),
            ("undepend", "q-0007", "--on", "q-0010"),
            ("assign", "q-0007", "docs/record.md"),
            ("realize", "q-0007", "derived"),
        ):
            later += timedelta(hours=13)
            status, said = self.call(*argv, now=later)
            self.assertEqual(0, status, (argv, said))
            self.assertEqual("the person, 2026-09-29", self.asks("Who moves a subtree?"), argv)
        self.called("reword", "q-0007", "Who moves a subtree, and when?")
        self.assertEqual("the person, 2026-09-29", self.asks("Who moves a subtree, and when?"))

    def test_a_move_of_it_or_of_its_parent_keeps_it(self) -> None:
        self.called("ask", "q-0007")

        self.called("move", "q-0003", "--under", "q-0010")
        self.assertEqual("the person, 2026-09-29", self.asks("Who moves a subtree?"))
        moved = next(read.identity for read in questions.read_store(self.root).index.values() if read.question == "Who moves a subtree?")
        self.called("move", moved, "--to-root")
        self.assertEqual("the person, 2026-09-29", self.asks("Who moves a subtree?"))

    def test_a_close_that_carries_it_nowhere_is_refused_while_it_asks(self) -> None:
        self.called("ask", "q-0007")

        for kind, pointer in (
            ("decided", "[the record](../record.md) — the user, 2026-09-29"),
            ("deferred", "until the mover exists, meanwhile by hand"),
            ("pruned", "nobody moves a subtree"),
            ("moot", "nobody asks it any more"),
        ):
            self.assertRefused("`unask q-0007`", "close", "q-0007", kind, pointer)
        self.assertEqual("the person, 2026-09-29", self.asks("Who moves a subtree?"))

    def test_unask_then_a_decided_close_ends_it_and_the_wake_shows_it_no_more(self) -> None:
        self.called("ask", "q-0007")
        self.assertIn(self.SECTION, self.wake())

        self.called("unask", "q-0007")
        self.called("close", "q-0007", "decided", "[the record](../record.md) — the user, 2026-09-29")

        self.assertNotIn(self.SECTION, self.wake())

    def test_a_merge_carries_it_to_an_open_target_the_earlier_date_kept(self) -> None:
        self.called("ask", "q-0007")
        self.call("ask", "q-0010", now=NOW + timedelta(days=3))

        self.called("close", "q-0007", "merged", "q-0010")

        self.assertEqual("the person, 2026-09-29", self.asks("How do sessions reach each other?"))
        self.assertNotIn("asks", self.said("--check")[1], "the closed one no longer carries it")

    def test_a_merge_carries_it_to_an_open_target_that_asked_nothing(self) -> None:
        self.called("ask", "q-0007")

        self.called("close", "q-0007", "superseded", "q-0010")

        self.assertEqual("the person, 2026-09-29", self.asks("How do sessions reach each other?"))

    def test_a_merge_into_a_closed_target_is_refused_while_it_asks(self) -> None:
        self.called("ask", "q-0007")

        self.assertRefused("asks", "close", "q-0007", "merged", "q-0005")

    def test_a_closed_entry_carrying_it_fails_the_check(self) -> None:
        self.place(
            "q-0005-is-the-id-a-path",
            "Is the id a path?",
            {
                "part of": "q-0002",
                "state": "closed:decided",
                "answer": "[the record](../record.md) — the user, 2026-09-29",
                "asks": "the person, 2026-09-29",
            },
        )

        status, said = self.said("--check")

        self.assertEqual(1, status)
        self.assertIn("asks the person and is closed", said)

    def test_a_value_not_of_its_form_fails_the_check(self) -> None:
        self.place(
            "q-0007-who-moves-a-subtree",
            "Who moves a subtree?",
            {"part of": "q-0003", "state": "open", "asks": "someone, soon"},
        )

        status, said = self.said("--check")

        self.assertEqual(1, status)
        self.assertIn("asks is `someone, soon`", said)

    def test_the_wake_lists_every_one_after_the_most_struck_by_date_then_in_the_trees_order(self) -> None:
        for identity in ("q-0010", "q-0004", "q-0003", "q-0002", "q-0001"):
            self.called("ask", identity)
        self.call("ask", "q-0007", now=NOW - timedelta(days=1))

        text = self.wake()

        listed = [line.split()[0] for line in self.section(text, self.SECTION).splitlines()[1:]]
        self.assertEqual(["q-0007", "q-0001", "q-0002", "q-0004", "q-0003", "q-0010"], listed)
        self.assertTrue(text.index("most struck, open:") < text.index(self.SECTION) < text.index("sessions:"))

    def test_one_in_another_running_sessions_work_carries_its_tag(self) -> None:
        self.write(
            SESSIONS,
            "s-alpha running 2026-09-29T11:30Z q-0004 q-0002,q-0001\n"
            "s-beta running 2026-09-29T11:00Z q-0010 holds q-0003\n"
            "s-gamma ended 2026-09-28 q-0011\n",
        )
        self.place(
            "q-0010.0001-who-answers-first", "Who answers first?", {"part of": "q-0010", "state": "open"}
        )
        for identity in ("q-0010", "q-0010.0001", "q-0007", "q-0001", "q-0004"):
            self.called("ask", identity)

        lines = {line.split()[0]: line for line in self.section(self.wake(), self.SECTION).splitlines()[1:]}

        for theirs in ("q-0010", "q-0010.0001", "q-0007"):
            self.assertIn("s-beta", lines[theirs], theirs)
        for none in ("q-0001", "q-0004"):
            self.assertNotIn("s-beta", lines[none], none)

    def test_with_none_asking_the_wake_has_no_such_heading(self) -> None:
        self.assertNotIn(self.SECTION, self.wake())

    def test_unask_takes_the_mark_off_and_the_wake_shows_it_no_more(self) -> None:
        self.called("ask", "q-0007")

        said = self.called("unask", "q-0007")

        self.assertIn("wrote", said)
        self.assertIsNone(self.asks("Who moves a subtree?"))
        self.assertNotIn(self.SECTION, self.wake())

    def test_unask_on_a_question_asking_nobody_writes_nothing_and_says_so(self) -> None:
        written = self.snapshot()

        said = self.called("unask", "q-0007")

        self.assertIn("asks nobody", said)
        self.assertEqual(written, self.snapshot())

    def test_unask_on_a_closed_question_writes_nothing(self) -> None:
        written = self.snapshot()

        self.called("unask", "q-0005")

        self.assertEqual(written, self.snapshot())


class TheBranchAsking(Declared):
    """The window shows every mark of the branch the session stands on — its question and all
    under it — which the reply's decisions table shows (q-2cbkvs decision 3)."""

    HEADING = "questions on your branch that wait on the person, 1:"

    def drawn(self) -> str:
        return self.said("--window", "--session", "s-alpha", "--full")[1]

    def test_a_mark_under_the_position_is_shown(self) -> None:
        self.called("at", "q-0002")
        self.called("ask", "q-0004")

        listed = self.section(self.drawn(), self.HEADING)

        self.assertIn("q-0004 Which parts are optional?", listed)

    def test_the_position_itself_is_of_its_branch(self) -> None:
        self.called("ask", "q-0004")

        self.assertIn("q-0004", self.section(self.drawn(), self.HEADING))

    def test_a_mark_in_another_running_sessions_work_is_not(self) -> None:
        self.write(SESSIONS, "s-alpha running 2026-09-29T11:30Z q-0002 q-0001\ns-beta running 2026-09-29T11:00Z q-0004\n")
        self.called("ask", "q-0004")

        self.assertNotIn(self.HEADING, self.drawn())

    def test_a_mark_outside_the_branch_is_not(self) -> None:
        self.called("ask", "q-0007")

        self.assertNotIn(self.HEADING, self.drawn())

    def test_a_mark_is_shown_to_the_session_standing_nearest_it(self) -> None:
        self.write(SESSIONS, "s-alpha running 2026-09-29T11:30Z q-0002 q-0001\ns-beta running 2026-09-29T11:00Z q-0004\n")
        self.called("ask", "q-0004")

        beta = self.said("--window", "--session", "s-beta", "--full")[1]

        self.assertIn("q-0004", self.section(beta, self.HEADING))

    def test_a_mark_two_sessions_stand_on_is_shown_to_both(self) -> None:
        self.write(SESSIONS, "s-alpha running 2026-09-29T11:30Z q-0004 q-0001\ns-beta running 2026-09-29T11:00Z q-0004\n")
        self.called("ask", "q-0004")

        self.assertIn("q-0004", self.section(self.drawn(), self.HEADING))


if __name__ == "__main__":
    unittest.main()
