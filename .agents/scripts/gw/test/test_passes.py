# Mechanism: delivery
"""The judge's passes over one record: what each leaves, when the breaker trips, what resets it."""

from __future__ import annotations

import contextlib
import io
import unittest
from datetime import date

from repository import RepositoryCase

import passes
import tickets

RFC = "docs/rfc/01-0002-a-plan.md"
TICKET = "docs/tickets/01-0002-a-plan.md"
EVIDENCE = "docs/questions/evidence/q-aaaaa2.md"
ANSWERED = "docs/questions/q-aaaaa2-what-is-built.md"
UNDER = "docs/questions/q-bbbbb3-what-form-does-it-take.md"
PLAN = "# A plan — implementation plan\n\n[the ticket](../tickets/01-0002-a-plan.md)\n\nThe plan.\n"
DAY = date(2026, 12, 10)


class Records(RepositoryCase):
    def setUp(self) -> None:
        super().setUp()
        self.write(RFC, PLAN)
        self.write(
            TICKET,
            "# A plan\n\n- **record of** what it intends to become\n- **Status:** Ready\n- **Type:** AFK\n"
            "- **Minted:** 2026-12-09\n- **Plan:** [plan](../rfc/01-0002-a-plan.md)\n"
            "- **Answers:** [q-aaaaa2 what-is-built](../questions/q-aaaaa2-what-is-built.md)\n"
            "- **Outcome:** It lands.\n\n## What to build\n\nIt.\n\n"
            "## Acceptance criteria\n\n- [ ] `/verify` has been run.\n",
        )
        self.write(
            ANSWERED,
            "# q-aaaaa2 What is built?\n\n- **record of** what it intends to become\n- **state** open\n"
            "- **owner** [01-0002 a-plan](../tickets/01-0002-a-plan.md)\n",
        )

    def run_passes(self, *operands: str, on: date = DAY) -> tuple[int, str]:
        said = io.StringIO()
        with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
            status = passes.main(list(operands), self.root, on)
        return status, said.getvalue()

    def recorded(self, *operands: str, record: str = RFC, on: date = DAY) -> None:
        status, said = self.run_passes(record, *operands, on=on)
        self.assertEqual(0, status, said)

    def text(self, record: str = RFC) -> str:
        return (self.root / record).read_text(encoding="utf-8")

    def amend(self, old: str, new: str, record: str = RFC) -> None:
        text = self.text(record)
        self.assertIn(old, text)
        self.write(record, text.replace(old, new))

    def decide(self, said: str = "the user, 2026-12-10", under: str = "q-aaaaa2") -> None:
        self.write(
            UNDER,
            f"# q-bbbbb3 What form does it take?\n\n- **record of** what happened\n- **part of** {under}\n"
            f"- **state** closed:decided\n- **answer** [the plan](../rfc/01-0002-a-plan.md) — {said}\n",
        )

    def refused(self, why: str, *operands: str, record: str = RFC) -> None:
        status, said = self.run_passes(record, *operands)
        self.assertEqual(1, status, said)
        self.assertIn(why, said)


class ABreaker(Records):
    def test_two_unrelated_blocking_passes_leave_room_for_a_third_judge(self) -> None:
        self.recorded("--blocks", "the first hole")
        self.recorded("--blocks", "another hole")

        status, said = self.run_passes(RFC)

        self.assertEqual(0, status)
        self.assertIn("2 of 3", said)

    def test_a_third_blocking_pass_refuses_the_next_judge(self) -> None:
        for hole in ("one", "two", "three"):
            self.recorded("--blocks", hole)

        status, said = self.run_passes(RFC)

        self.assertEqual(1, status)
        self.assertIn("/align", said)

    def test_a_finding_kin_to_an_earlier_one_trips_at_the_second_pass(self) -> None:
        self.recorded("--blocks", "dates go unchecked")
        self.recorded("--blocks", "amounts go unchecked", "--kin", "1")

        self.assertEqual(1, self.run_passes(RFC)[0])

    def test_a_pass_with_nothing_blocking_does_not_reset_the_count(self) -> None:
        for record in (RFC, TICKET):
            for verdict in (("--blocks", "one"), ("--clear",), ("--blocks", "two"), ("--blocks", "three")):
                self.recorded(*verdict, record=record)

            self.assertEqual(1, self.run_passes(record)[0], record)

    def test_tripped_it_records_no_pass_and_leaves_the_record_alone(self) -> None:
        self.recorded("--blocks", "one")
        self.recorded("--blocks", "two", "--kin", "1")
        before = self.text()

        for verdict in (("--clear",), ("--blocks", "three")):
            self.assertEqual(1, self.run_passes(RFC, *verdict)[0])

        self.assertEqual(before, self.text())

    def test_a_decision_resets_the_count_and_what_a_finding_may_be_kin_to(self) -> None:
        self.recorded("--blocks", "one")
        self.recorded("--blocks", "two", "--kin", "1")
        self.recorded("--decided", "the person: one reader for all")

        self.assertEqual(0, self.run_passes(RFC)[0])
        self.assertEqual(1, self.run_passes(RFC, "--blocks", "again", "--kin", "1")[0])
        self.recorded("--blocks", "again")
        self.assertIn("pass 1 · blocking — again", self.text())


class ALine(Records):
    def test_each_pass_is_a_dated_line_under_one_heading(self) -> None:
        self.recorded("--blocks", "a hole")
        self.recorded("--blocks", "the hole again", "--kin", "1")

        self.assertTrue(
            self.text().endswith(
                "\n## Judge's passes\n\n- 2026-12-10 · pass 1 · blocking — a hole\n"
                "- 2026-12-10 · pass 2 · blocking, kin to 1 — the hole again\n"
            ),
            self.text(),
        )
        self.assertTrue(self.text().startswith(PLAN))

    def test_a_line_joins_its_section_where_another_section_follows(self) -> None:
        self.write(RFC, PLAN + "\n## Judge's passes\n\n- 2026-12-09 · pass 1 · blocking — one\n\n## Later\n\nMore.\n")

        self.recorded("--blocks", "two")

        self.assertIn("blocking — one\n- 2026-12-10 · pass 2 · blocking — two\n\n## Later\n", self.text())

    def test_the_records_line_ends_are_kept(self) -> None:
        for plan in (PLAN.replace("\n", "\r\n"), PLAN.rstrip("\n"), "# Mixed\r\n\none\ntwo\u2028\x0b\r\n"):
            (self.root / RFC).write_bytes(plan.encode())

            self.recorded("--blocks", "a hole")

            after = (self.root / RFC).read_bytes()
            self.assertTrue(after.startswith(plan.encode()), after)
            ending = b"\r\n" if "\r\n" in plan else b"\n"
            self.assertTrue(after.endswith("blocking — a hole".encode() + ending), after)

    def test_an_empty_finding_is_refused(self) -> None:
        self.assertEqual(1, self.run_passes(RFC, "--blocks", "  ")[0])
        self.assertEqual(PLAN, self.text())

    def test_a_finding_kin_to_no_blocking_pass_is_refused(self) -> None:
        self.recorded("--clear")

        self.assertEqual(1, self.run_passes(RFC, "--blocks", "a hole", "--kin", "1")[0])

    def test_landed_work_is_counted_in_its_ticket_or_its_questions_evidence(self) -> None:
        self.write(EVIDENCE, "# Evidence of q-aaaaa2\n\n- **record of** what happened\n")
        for record in (TICKET, EVIDENCE):
            self.recorded("--clear", record=record)
            self.assertTrue(self.text(record).endswith("- 2026-12-10 · pass 1 · nothing blocking\n"))

    def test_a_record_that_holds_no_passes_is_refused(self) -> None:
        self.write("docs/notes.md", "# Notes\n")
        for record in ("docs/notes.md", ANSWERED, "docs/rfc/01-0009-none.md", "../outside.md"):
            self.assertEqual(2, self.run_passes(record, "--clear")[0], record)

    def test_a_record_is_named_with_either_separator(self) -> None:
        self.recorded("--clear", record=RFC.replace("/", "\\"))

    def test_kin_without_a_finding_is_no_call(self) -> None:
        self.assertEqual(2, self.run_passes(RFC, "--clear", "--kin", "1")[0])

    def test_a_clear_pass_in_shared_evidence_closes_its_work(self) -> None:
        self.write(EVIDENCE, "# Evidence of q-aaaaa2\n\n- **record of** what happened\n")
        self.recorded("--blocks", "one", record=EVIDENCE)
        self.recorded("--blocks", "two", record=EVIDENCE)
        self.recorded("--clear", record=EVIDENCE)

        self.recorded("--blocks", "another work", record=EVIDENCE)

        self.assertIn("pass 1 · blocking — another work", self.text(EVIDENCE))
        self.assertIn("1 of 3", self.run_passes(EVIDENCE)[1])


class ABuild(Records):
    def test_a_clear_last_pass_over_the_text_as_it_stands_builds(self) -> None:
        self.recorded("--clear")

        self.assertEqual(0, self.run_passes(RFC, "--build")[0])

    def test_a_blocking_last_pass_does_not_build(self) -> None:
        self.recorded("--clear")
        self.recorded("--blocks", "a hole")

        self.refused("no clear pass", "--build")

    def test_a_decision_no_judge_has_read_the_plan_after_does_not_build(self) -> None:
        self.recorded("--clear")
        self.recorded("--decided", "the person: another way")

        self.refused("no clear pass", "--build")

    def test_a_tripped_plan_does_not_build(self) -> None:
        self.recorded("--blocks", "one")
        self.recorded("--blocks", "two", "--kin", "1")

        self.refused("/align", "--build")

    def test_a_text_changed_after_its_clear_pass_does_not_build(self) -> None:
        plan = PLAN + "\n[the store](../adr/0001-one.md), [x](../tickets/01-0001-x.md), `RETRY[kind](3)`\n"
        for old, new in (
            ("The plan.", "The plan. "), ("The plan.", "the plan."), ("0001-one", "0002-two"), ("../adr/", "../old/"), ("](3)", "](3000)"),
            ("tickets/01-0001", "tickets/done/more/01-0001"), ("The plan.", "The done/plan."), ("adr/0001", "adr/done/0001"),
        ):
            self.write(RFC, plan)
            self.recorded("--clear")
            self.amend(old, new)

            self.refused("changed", "--build")

    def test_a_text_added_after_the_passes_does_not_build(self) -> None:
        self.recorded("--clear")
        self.write(RFC, self.text() + "\n## More\n\nAnd this.\n")

        self.refused("changed", "--build")

    def test_a_link_to_a_ticket_or_a_plan_moved_to_done_is_no_change_of_text(self) -> None:
        for link in ("../tickets/01-0001-x.md", "../rfc/01-0001-x.md#how", "./01-0001-x.md", "01-0001-x.md"):
            folder, name = link.rsplit("/", 1) if "/" in link else ("", link)
            moved = f"{folder}/done/{name}" if folder else f"done/{name}"
            self.write(RFC, f"{PLAN}\n[another]({link})\n")
            self.recorded("--clear")
            self.amend(f"]({link})", f"]({moved})")

            self.assertEqual(0, self.run_passes(RFC, "--build")[0], link)

    def test_a_blank_end_is_no_text(self) -> None:
        for end in ("\n\n\n", "\n \t\n", "\n \t"):
            self.write(RFC, PLAN + end)
            self.recorded("--clear")

            self.assertEqual(0, self.run_passes(RFC, "--build")[0], repr(end))

    def test_a_clear_line_with_nothing_to_compare_does_not_build(self) -> None:
        self.write(RFC, PLAN + "\n## Judge's passes\n\n- 2026-12-10 · pass 1 · nothing blocking\n")

        self.refused("changed", "--build")

    def test_each_question_of_answers_wrapped_on_two_lines_is_read(self) -> None:
        self.amend("(../questions/q-aaaaa2-what-is-built.md)", "(../questions/q-aaaaa2-what-is-built.md),\n"
                   "  [q-eeeee6 and-this](../questions/q-eeeee6-and-this.md)", TICKET)
        self.recorded("--clear")
        self.decide(under="q-eeeee6")

        self.refused("judged against it", "--build")

    def test_a_checkout_with_other_line_ends_is_no_change_of_text(self) -> None:
        self.recorded("--clear")
        (self.root / RFC).write_bytes(self.text().replace("\n", "\r\n").encode())

        self.assertEqual(0, self.run_passes(RFC, "--build")[0])

    def test_a_plan_whose_ticket_cannot_be_read_is_neither_cleared_nor_built(self) -> None:
        self.recorded("--clear")
        for unread in (b"\xff\xfe", None):
            if unread is None:
                (self.root / TICKET).unlink()
            else:
                (self.root / TICKET).write_bytes(unread)

            self.refused(TICKET, "--build")
            self.refused(TICKET, "--clear")

    def test_a_question_closed_undecided_under_its_own_is_no_answer(self) -> None:
        self.recorded("--clear")
        self.decide()
        self.amend("closed:decided", "closed:moot", UNDER)

        self.assertEqual(0, self.run_passes(RFC, "--build")[0])

    def test_a_question_decided_after_the_pass_does_not_build_the_same_day_included(self) -> None:
        self.recorded("--clear")
        self.decide()

        self.refused("judged against it", "--build")

    def test_a_question_two_levels_down_is_one_the_plan_rests_on(self) -> None:
        between = "docs/questions/q-ccccc4-what-lies-between.md"
        self.write(between, "# q-ccccc4 What lies between?\n\n- **record of** what it intends to become\n"
                            "- **part of** q-aaaaa2\n- **state** open\n")
        self.recorded("--clear")
        self.decide(under="q-ccccc4")

        self.refused("judged against it", "--build")

    def test_the_question_the_ticket_answers_is_one_the_plan_rests_on(self) -> None:
        self.recorded("--clear")
        self.amend("- **state** open\n", "- **state** closed:decided\n- **answer** [it](../rfc/x.md) — who\n", ANSWERED)

        self.refused("judged against it", "--build")

    def test_an_answer_changed_after_the_pass_does_not_build(self) -> None:
        self.decide()
        self.recorded("--clear")
        self.decide("the user, 2026-12-10, revised")

        self.refused("judged against it", "--build")

    def test_a_question_decided_before_the_pass_or_elsewhere_builds(self) -> None:
        self.decide()
        self.recorded("--clear")
        self.write("docs/questions/q-ddddd5-elsewhere.md", self.text(UNDER).replace("q-bbbbb3", "q-ddddd5")
                   .replace("- **part of** q-aaaaa2\n", ""))

        self.assertEqual(0, self.run_passes(RFC, "--build")[0])

    def test_a_plan_no_judge_read_builds_and_says_which_plans_may(self) -> None:
        status, said = self.run_passes(RFC, "--build")

        self.assertEqual(0, status)
        self.assertIn("load-bearing", said)

    def test_only_a_plan_is_built_from(self) -> None:
        self.assertEqual(2, self.run_passes(TICKET, "--build")[0])


class ADecisionElsewhere(Records):
    """A decision the plan may rest on, made under a question its ticket does not answer."""

    ELSEWHERE = "docs/questions/q-ddddd5-where-is-it-shown.md"

    def decide_elsewhere(self, day: str, under: str = "q-ccccc4") -> None:
        self.write(
            self.ELSEWHERE,
            f"# q-ddddd5 Where is it shown?\n\n- **record of** what happened\n- **part of** {under}\n"
            f"- **state** closed:decided\n- **answer** [a row](../architecture.md) — the user, {day}\n",
        )

    def link(self, record: str) -> None:
        self.write(record, self.text(record) + "\n[how it is shown](../questions/q-ccccc4-how-is-it-shown.md)\n")

    def setUp(self) -> None:
        super().setUp()
        self.write("docs/questions/q-ccccc4-how-is-it-shown.md",
                   "# q-ccccc4 How is it shown?\n\n- **record of** what it intends to become\n- **state** open\n")

    def test_one_under_a_question_the_plan_or_its_ticket_links_is_named_and_the_plan_builds(self) -> None:
        ticket = self.text(TICKET)
        for record in (RFC, TICKET):
            self.write(RFC, PLAN)
            self.write(TICKET, ticket)
            self.link(record)
            self.recorded("--clear")
            self.decide_elsewhere("2026-12-11")

            status, said = self.run_passes(RFC, "--build")

            self.assertEqual(0, status, said)
            self.assertIn("q-ddddd5 Where is it shown?", said)

    def test_it_is_named_where_the_plan_is_refused_too(self) -> None:
        self.link(RFC)
        self.recorded("--clear")
        self.decide_elsewhere("2026-12-11")
        self.amend("The plan.", "Another plan.")

        self.refused("q-ddddd5 Where is it shown?", "--build")

    def test_a_plan_no_judge_read_is_told_what_was_decided_since_it_was_last_amended(self) -> None:
        self.write(RFC, PLAN + "\n**Authored:** 2026-12-01\n**Last amended:** 2026-12-09 (one stage)\n")
        self.link(RFC)
        self.decide_elsewhere("2026-12-08")
        self.assertNotIn("q-ddddd5", self.run_passes(RFC, "--build")[1])

        self.decide_elsewhere("2026-12-10")
        self.assertIn("q-ddddd5", self.run_passes(RFC, "--build")[1])

    def test_one_decided_before_the_pass_or_linked_by_neither_is_not_named(self) -> None:
        self.link(RFC)
        self.recorded("--clear")
        for day, under in (("2026-12-09", "q-ccccc4"), ("2026-12-11", "q-fffff6")):
            self.decide_elsewhere(day, under)

            self.assertNotIn("q-ddddd5", self.run_passes(RFC, "--build")[1])


class TheCheck(Records):
    def problems(self, record: str = RFC) -> list[str]:
        return [note.problem for note in tickets.check(self.root).diagnostics if note.record == record]

    def section(self, *lines: str, record: str = RFC) -> None:
        self.write(record, self.text(record) + "\n## Judge's passes\n\n" + "".join(f"{line}\n" for line in lines))

    def test_the_lines_the_script_writes_pass(self) -> None:
        for record in (RFC, TICKET):
            self.recorded("--blocks", "one", record=record)
            self.recorded("--blocks", "two", "--kin", "1", record=record)
            self.recorded("--decided", "the person: so", record=record)
            self.recorded("--clear", record=record)

            self.assertEqual([], self.problems(record))

    def test_a_pass_written_after_the_breaker_tripped_is_found_in_every_record_that_holds_passes(self) -> None:
        self.write(EVIDENCE, "# Evidence of q-aaaaa2\n\n- **record of** what happened\n")
        for record in (RFC, TICKET, EVIDENCE):
            self.section(*(f"- 2026-12-10 · pass {n} · blocking — hole {n}" for n in (1, 2, 3, 4)), record=record)

            self.assertEqual(1, len(self.problems(record)), record)
            self.assertIn("tripped", self.problems(record)[0])

    def test_a_pass_written_after_a_kin_finding_is_found(self) -> None:
        self.section("- 2026-12-10 · pass 1 · blocking — one", "- 2026-12-10 · pass 2 · blocking, kin to 1 — two",
                     "- 2026-12-10 · pass 3 · blocking — three")

        self.assertIn("tripped", self.problems()[0])

    def test_the_persons_decision_answers_a_pass_made_after_a_trip(self) -> None:
        self.section(*(f"- 2026-12-10 · pass {n} · blocking — hole {n}" for n in (1, 2, 3, 4)))
        self.refused("tripped")
        self.write(EVIDENCE, "# Evidence of q-aaaaa2\n\n- **record of** what happened\n")
        self.section("- 2026-12-10 · pass 1 · blocking — one", "- 2026-12-10 · pass 2 · blocking, kin to 1 — two",
                     "- 2026-12-10 · pass 3 · nothing blocking", record=EVIDENCE)
        self.refused("tripped", record=EVIDENCE)

        self.recorded("--decided", "the person: one reader for all")

        self.assertEqual([], self.problems())
        self.assertIn("hole 4", self.text())

    def test_passes_under_any_other_heading_are_found(self) -> None:
        line = "- 2026-12-10 · pass 1 · blocking — a hole\n"
        for heading in ("## Judge's passes — landed work", "## Judge’s passes", "### Judge's passes", "## Notes"):
            self.write(RFC, f"{PLAN}\n{heading}\n\n{line}")

            self.assertEqual(1, len(self.problems()), heading)
            self.refused("outside its one section")

    def test_a_line_not_in_the_form_is_found_and_stops_every_call(self) -> None:
        for line in ("- 2026-12-10, first pass: two blocking", "  Also drop the table.",
                     " - 2026-12-10 · pass 1 · blocking — a hole", "- 2026-99-99 · pass 1 · blocking — a hole"):
            self.write(RFC, PLAN)
            self.section(line)

            self.assertEqual(1, len(self.problems()), line)
            for call in ((), ("--clear",), ("--decided", "the person: so"), ("--build",)):
                self.refused("as passes.py writes it", *call)

    def test_an_indented_pass_outside_the_section_is_found(self) -> None:
        self.write(RFC, PLAN + "\n  - 2026-12-10 · pass 1 · blocking — a hole\n")

        self.assertEqual(1, len(self.problems()))

    def test_a_decision_answers_no_fault_of_form(self) -> None:
        self.section("- 2026-12-10 · pass 2 · blocking — a hole", "- 2026-12-10 · decided — the person: so")

        self.assertEqual(1, len(self.problems()))

    def test_no_code_fence_hides_a_pass_or_a_change(self) -> None:
        for fenced in ("- ```py\n  x\n```\n", "````\n```\n````\n", "```one``` said\n", "```\nnever closed\n"):
            self.write(RFC, PLAN + fenced)
            self.recorded("--blocks", "one")
            self.recorded("--blocks", "two", "--kin", "1")

            self.refused("/align")
            self.assertEqual(1, self.text().count("## Judge's passes"))

        self.write(RFC, PLAN)
        self.recorded("--clear")
        self.write(RFC, self.text() + "\n```\nDROP TABLE users;\n```\n")
        self.refused("as passes.py writes it", "--build")
        self.assertTrue(self.problems())

    def test_a_plan_showing_the_form_is_found(self) -> None:
        self.write(RFC, PLAN + "\n```\n## Judge's passes\n\n- 2026-12-09 · pass 1 · blocking — shown\n```\n")

        self.assertTrue(self.problems())

    def test_a_record_that_is_not_utf_8_is_refused(self) -> None:
        (self.root / RFC).write_bytes(b"# \xff\n")

        self.refused("UTF-8", "--clear")

    def test_a_kin_number_that_names_no_pass_is_found(self) -> None:
        self.section("- 2026-12-10 · pass 1 · blocking, kin to 4 — a hole")

        self.assertEqual(1, len(self.problems()))

    def test_a_pass_out_of_its_number_is_found(self) -> None:
        self.section("- 2026-12-10 · pass 2 · blocking — a hole")

        self.assertEqual(1, len(self.problems()))

    def test_an_archived_plan_is_not_read(self) -> None:
        archived = "docs/rfc/done/01-0001-old.md"
        self.write(archived, "# Old\n\n## Judge's passes\n\n- as it was\n")

        self.assertFalse([said for said in self.problems(archived) if "judge's passes" in said])


if __name__ == "__main__":
    unittest.main()
