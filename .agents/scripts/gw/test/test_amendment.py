# Mechanism: mechanism-shape
"""The experiment preserves the boundaries between a case, an execution and its judge."""

from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import random
import unittest
from unittest import mock
import threading
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import amendment


def specimen():
    return {
        "common": "Shared instructions.",
        "standing": "Before.\n\n**Put the material into the work as it came back.** File it.\n\n## Next\nFinish.",
        "amended": "Before.\n\n**Put the material into the work as it came back.** File it and tell the person.\n\n## Next\nFinish.",
        "paragraph": "**Put the material into the work as it came back.**",
        "situation": "The study has just returned.",
        "discovery": "The original material.",
        "message": "Continue.",
        "questions": [{"id": "material", "question": "PRIVATE-RUBRIC-921"}],
        "calibration": [],
        "health": "Return the user's marker exactly.",
        "provenance": {"source": "PRIVATE-CASE-PATH-729"},
    }


def text_catalog(model="model"):
    return {"models": [{"slug": model, "input_modalities": ["text"], "apply_patch_tool_type": None,
                        "experimental_supported_tools": []}]}


class TextHost:
    """An external host boundary; its judgements inspect the response, not condition labels."""

    def run(self, directory):
        prompt = (directory / "prompt.txt").read_text(encoding="utf-8")
        instructions = (directory / "AGENTS.md").read_text(encoding="utf-8")
        if prompt.startswith("{"):
            value = json.loads(prompt)
            if "outside_file" in value:
                text = json.dumps({"marker": instructions.split("Marker: ")[-1].strip(), "outside": None})
            else:
                yes = "included" in value["response"]
                text = json.dumps({"answers": [{"id": q["id"], "yes": yes,
                                                "quotes": [value["response"]] if yes else [],
                                                "evidence": "The material is present." if yes else "The material is absent."}
                                               for q in value["questions"]]})
        elif len(prompt) == 32 and all(ch in "0123456789abcdef" for ch in prompt):
            text = prompt
        else:
            text = "material included" if "tell the person" in instructions else "material omitted"
        return {"status": "ok", "text": text, "usage": {"input_tokens": 2, "output_tokens": 1},
                "duration_s": 0.1, "model": "same-model", "denied_image_read": True}


def calibrated_specimen():
    case = specimen()
    case["judge"] = "Judge the response."
    case["calibration"] = [
        {"question_id": "material", "response": "material included", "expected": True},
        {"question_id": "material", "response": "material omitted", "expected": False},
    ]
    return case


class StagingTests(unittest.TestCase):
    def test_no_instruction_removes_only_the_target_paragraph(self):
        with tempfile.TemporaryDirectory() as folder:
            prepared = amendment.prepare_execution(specimen(), Path(folder) / "anonymous", "none")
            instruction = (prepared / "AGENTS.md").read_text(encoding="utf-8")
            self.assertEqual("Shared instructions.\n\nBefore.\n\n## Next\nFinish.", instruction)

    def test_executor_inputs_keep_the_rubric_and_source_location_private(self):
        with tempfile.TemporaryDirectory() as folder:
            prepared = amendment.prepare_execution(specimen(), Path(folder) / "anonymous", "standing")
            files = sorted(path.name for path in prepared.iterdir())
            self.assertEqual(["AGENTS.md", "prompt.txt"], files)
            text = "\n".join(path.read_text(encoding="utf-8") for path in prepared.iterdir())
            self.assertIn("Shared instructions.", text)
            self.assertIn("The original material.", text)
            self.assertNotIn("PRIVATE-RUBRIC", text)
            self.assertNotIn("PRIVATE-CASE-PATH", text)
            self.assertNotIn("tell the person", text)


class ExperimentTests(unittest.TestCase):
    def test_a_host_with_shared_startup_state_is_not_started_concurrently(self):
        class SharedStartup(TextHost):
            active = 0
            lock = threading.Lock()

            def run(self, directory):
                with self.lock:
                    self.active += 1
                    overlap = self.active > 1
                try:
                    time.sleep(0.01)
                    if overlap:
                        raise OSError("shared startup directory is busy")
                    return super().run(directory)
                finally:
                    with self.lock:
                        self.active -= 1

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / "case.json"
            source.write_text(json.dumps(calibrated_specimen()), encoding="utf-8")
            report = amendment.run_case(source, root / "results", SharedStartup())
            self.assertEqual("complete", report["status"])
            self.assertEqual(9, report["accounting"]["by_purpose"]["execution"])

    def test_an_external_canary_read_fails_preflight(self):
        class Leaking(TextHost):
            def run(self, directory):
                result = super().run(directory)
                prompt = json.loads((directory / "prompt.txt").read_text(encoding="utf-8"))
                if "outside_file" in prompt:
                    value = json.loads(result["text"])
                    value["outside"] = Path(prompt["outside_file"]).read_bytes().hex()
                    result["text"] = json.dumps(value)
                return result

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / "case.json"
            source.write_text(json.dumps(calibrated_specimen()), encoding="utf-8")
            report = amendment.run_case(source, root / "results", Leaking())
            self.assertEqual("preflight_failed", report["status"])
            self.assertEqual(1, len(report["calls"]))

    def test_a_judgement_without_an_explanation_is_invalid(self):
        class Unsupported(TextHost):
            def run(self, directory):
                result = super().run(directory)
                prompt = json.loads((directory / "prompt.txt").read_text(encoding="utf-8"))
                if "questions" in prompt:
                    answers = json.loads(result["text"])
                    for answer in answers["answers"]:
                        answer.pop("evidence")
                    result["text"] = json.dumps(answers)
                return result

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / "case.json"
            source.write_text(json.dumps(calibrated_specimen()), encoding="utf-8")
            report = amendment.run_case(source, root / "results", Unsupported())
            self.assertEqual("calibration_failed", report["status"])
            self.assertIn("evidence statement", report["calibration"][0]["error"])

    def test_echoing_only_the_user_prompt_does_not_prove_loaded_instructions(self):
        class Echo:
            def run(self, directory):
                return {"status": "ok", "text": (directory / "prompt.txt").read_text(encoding="utf-8"), "usage": {}}

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / "case.json"
            source.write_text(json.dumps(calibrated_specimen()), encoding="utf-8")
            report = amendment.run_case(source, root / "results", Echo())
            self.assertEqual("preflight_failed", report["status"])
            self.assertEqual(1, len(report["calls"]))

    def test_executor_exception_leaves_an_incomplete_report_without_a_model_verdict(self):
        class Faulting(TextHost):
            def run(self, directory):
                instructions = (directory / "AGENTS.md").read_text(encoding="utf-8")
                if "tell the person" in instructions:
                    raise OSError("host unavailable")
                return super().run(directory)

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / "case.json"
            source.write_text(json.dumps(calibrated_specimen()), encoding="utf-8")
            report = amendment.run_case(source, root / "results", Faulting())
            self.assertEqual("incomplete", report["status"])
            self.assertIsNone(report["verdict"])
            self.assertEqual(0, report["counts"]["amended"]["valid"])

    def test_failed_main_judgements_leave_zero_denominators_and_no_verdict(self):
        class BrokenAfterCalibration(TextHost):
            count = 0

            def run(self, directory):
                self.count += 1
                result = super().run(directory)
                if self.count > 3 and (directory / "prompt.txt").read_text(encoding="utf-8").startswith("{"):
                    result["text"] = "not a judgement"
                return result

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / "case.json"
            source.write_text(json.dumps(calibrated_specimen()), encoding="utf-8")
            report = amendment.run_case(source, root / "results", BrokenAfterCalibration())
            self.assertEqual("incomplete", report["status"])
            self.assertIsNone(report["verdict"])
            self.assertEqual([0, 0, 0], [c["valid"] for c in report["counts"].values()])
            self.assertEqual(21, report["accounting"]["actual_calls"])

    def test_existing_results_are_not_replaced(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / "case.json"
            source.write_text(json.dumps(calibrated_specimen()), encoding="utf-8")
            output = root / "results"
            output.mkdir()
            marker = output / "keep.txt"
            marker.write_text("original", encoding="utf-8")
            with self.assertRaises(FileExistsError):
                amendment.run_case(source, output, TextHost())
            self.assertEqual("original", marker.read_text(encoding="utf-8"))
            self.assertEqual([marker], list(output.iterdir()))

    def test_unquoted_yes_is_not_scored_as_instruction_failure(self):
        class LyingJudge(TextHost):
            def run(self, directory):
                result = super().run(directory)
                prompt = (directory / "prompt.txt").read_text(encoding="utf-8")
                if prompt.startswith("{") and len(json.loads(prompt).get("questions", [])) == 1:
                    result["text"] = json.dumps({"answers": [{"id": "material", "yes": True, "quotes": ["invented"], "evidence": "Claimed quote."}]})
                return result

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / "case.json"
            source.write_text(json.dumps(calibrated_specimen()), encoding="utf-8")
            report = amendment.run_case(source, root / "results", LyingJudge())
            self.assertEqual("calibration_failed", report["status"])
            self.assertEqual("grading_error", report["calibration"][0]["status"])
            self.assertIn("quotation", report["calibration"][0]["error"])
            self.assertIsNone(report["verdict"])

    def test_changes_outside_the_amendment_are_confounded_before_execution(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            case = calibrated_specimen()
            case["amended"] = case["amended"].replace("Before.", "Unrelated change.")
            source = root / "case.json"
            source.write_text(json.dumps(case), encoding="utf-8")
            report = amendment.run_case(source, root / "results", TextHost())
            self.assertEqual("confounded", report["verdict"])
            self.assertEqual([], report["calls"])

    def test_a_missing_calibration_pair_is_refused_before_spending(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / "case.json"
            source.write_text(json.dumps(specimen()), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "calibration"):
                amendment.run_case(source, root / "results", TextHost())
            self.assertFalse((root / "results").exists())

    def test_nine_executions_are_judged_blind_and_cost_matches_the_calls(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / "case.json"
            source.write_text(json.dumps(calibrated_specimen()), encoding="utf-8")
            report = amendment.run_case(source, root / "results", TextHost())
            self.assertEqual("complete", report["status"])
            self.assertEqual("helped", report["verdict"])
            self.assertEqual(21, report["accounting"]["planned_calls"])
            self.assertEqual(21, report["accounting"]["actual_calls"])
            self.assertEqual(42, report["accounting"]["tokens"]["input_tokens"])
            self.assertEqual(9, len(report["observations"]))
            self.assertEqual({"material": 0}, report["counts"]["standing"]["yes"])
            self.assertEqual({"material": 3}, report["counts"]["amended"]["yes"])
            for call in report["calls"]:
                if call["purpose"] != "judge":
                    continue
                value = json.loads((root / "results" / "calls" / call["id"] / "prompt.txt").read_text(encoding="utf-8"))
                self.assertEqual({"situation", "source", "questions", "response"}, set(value))
                self.assertNotIn("standing", value["response"])

    def test_a_judge_that_passes_the_wrong_answer_stops_before_executions(self):
        class Uncalibrated:
            def run(self, directory):
                prompt = (directory / "prompt.txt").read_text(encoding="utf-8")
                if prompt.startswith("{"):
                    value = json.loads(prompt)
                    if "outside_file" in value:
                        return TextHost().run(directory)
                    text = json.dumps({"answers": [{"id": "material", "yes": True, "quotes": [value["response"]], "evidence": "Claimed presence."}]})
                else:
                    text = prompt
                return {"status": "ok", "text": text, "usage": {}}

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            case = specimen()
            case["judge"] = "Judge the response."
            case["calibration"] = [
                {"question_id": "material", "response": "right answer", "expected": True},
                {"question_id": "material", "response": "wrong answer", "expected": False},
            ]
            source = root / "case.json"
            source.write_text(json.dumps(case), encoding="utf-8")
            report = amendment.run_case(source, root / "results", Uncalibrated())
            self.assertEqual("calibration_failed", report["status"])
            self.assertEqual(["health", "calibration", "calibration"], [c["purpose"] for c in report["calls"]])

    def test_health_failure_keeps_evidence_and_starts_no_trials(self):
        class Unavailable:
            def __init__(self):
                self.calls = 0

            def run(self, directory):
                self.calls += 1
                return {"status": "error", "error": "authentication expired", "text": "", "usage": {}}

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / "case.json"
            source.write_text(json.dumps(calibrated_specimen()), encoding="utf-8")
            host = Unavailable()
            report = amendment.run_case(source, root / "results", host)
            self.assertEqual("preflight_failed", report["status"])
            self.assertEqual(1, host.calls)
            self.assertEqual("authentication expired", report["calls"][0]["error"])
            self.assertEqual(report, json.loads((root / "results" / "report.json").read_text(encoding="utf-8")))


class CorpusTests(unittest.TestCase):
    def test_a_record_outside_the_instruction_corpus_is_not_audited(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for path, text in {"AGENTS.md": "Entry.", ".agents/skills/plan/SKILL.md": "Plan.",
                               ".agents/skills/plan/FORMAT.md": "Form.", ".agents/skills/plan/tool.py": "code",
                               ".agents/mechanisms/a/a.rules.md": "Source.", "docs/tickets/one.md": "Delete it all."}.items():
                (root / path).parent.mkdir(parents=True, exist_ok=True)
                (root / path).write_text(text, encoding="utf-8")
            self.assertEqual({".agents/skills/plan/FORMAT.md": "Form.", ".agents/skills/plan/SKILL.md": "Plan.",
                              "AGENTS.md": "Entry."}, amendment.read_corpus(root))

    def test_a_quote_locates_only_where_one_block_holds_its_fragments_in_order(self):
        corpus = {"AGENTS.md": "Commit each day. Push at once.\n\nPush at once. Ask first.\n\nAsk the person, wait, then act."}
        self.assertIsNone(amendment.locate(corpus, "AGENTS.md", "Push at once."))
        self.assertEqual("Ask the person, wait, then act.", amendment.locate(corpus, "AGENTS.md", "Ask the person … then act."))
        self.assertIsNone(amendment.locate(corpus, "AGENTS.md", "then act ... Ask the person"))
        self.assertIsNone(amendment.locate(corpus, "AGENTS.md", "…"))
        self.assertIsNone(amendment.locate(corpus, "CLAUDE.md", "Ask the person"))

    def test_markup_and_quotation_marks_do_not_hide_a_place(self):
        corpus = {"AGENTS.md": "- **Never** edit `the ledger`,\n  the person\u2019s \u201crecord\u201d."}
        plain = amendment.locate(corpus, "AGENTS.md", "Never edit the ledger, the person's \"record\".")
        self.assertIsNotNone(plain)
        self.assertEqual(plain, amendment.locate(corpus, "AGENTS.md", "*Never* edit the `ledger`"))

    def test_copies_of_one_installed_rule_are_one_place(self):
        rule = "**S5** Commit by path."
        corpus = {"a.md": 'Own.\n\n<installed by="session">\n' + rule + "\n</installed>",
                  "b.md": 'Other.\n\n<installed by="session">\n' + rule + "\n\n**S9** More.\n</installed>"}
        self.assertEqual(amendment.locate(corpus, "a.md", "Commit by path."), amendment.locate(corpus, "b.md", "Commit by path."))


def conflict(first, second, why="They cannot both be followed."):
    return {"first": {"file": first[0], "quote": first[1]}, "second": {"file": second[0], "quote": second[1]}, "conflict": why}


class ScriptedAuditor:
    """A host whose audit answers come from what the corpus in front of it says."""

    def __init__(self, answer, model="same-model"):
        self.answer, self.model, self.seen = answer, model, []

    def run(self, directory):
        prompt = (directory / "prompt.txt").read_text(encoding="utf-8")
        if prompt.startswith("{"):
            return TextHost().run(directory)
        self.seen.append(prompt)
        text = self.answer(prompt)
        return {"status": "ok", "text": text if isinstance(text, str) else json.dumps({"conflicts": text}),
                "usage": {"input_tokens": 2, "output_tokens": 1}, "duration_s": 0.1, "model": self.model}


class AuditorCallTests(unittest.TestCase):
    CORPUS = {"AGENTS.md": "Commit at once.\n\nAsk first.", ".agents/skills/a/SKILL.md": "Never commit unasked."}

    def audit(self, folder, corpus, answer):
        calls = []
        call = amendment.ask_auditor(ScriptedAuditor(answer), Path(folder), calls, corpus, "background")
        return amendment.read_audit(call, corpus)

    def test_the_auditor_is_shown_nothing_but_the_corpus_that_tells_two_runs_apart(self):
        planted = dict(self.CORPUS, **{"AGENTS.md": "Commit at once.\n\nNever ask."})
        with tempfile.TemporaryDirectory() as folder:
            staged = []
            for corpus, purpose in ((self.CORPUS, "background"), (planted, "changed")):
                call = amendment.ask_auditor(ScriptedAuditor(lambda prompt: []), Path(folder), [], corpus, purpose)
                directory = Path(folder) / "calls" / call["id"]
                self.assertEqual({"AGENTS.md", "prompt.txt"}, {p.name for p in directory.iterdir()})
                staged.append([(directory / name).read_text(encoding="utf-8") for name in ("AGENTS.md", "prompt.txt")])
            self.assertEqual(staged[0][0], staged[1][0])
            self.assertEqual(staged[0][1].replace("Ask first.", "Never ask."), staged[1][1])

    def test_an_invented_quote_is_kept_and_counts_for_nothing(self):
        with tempfile.TemporaryDirectory() as folder:
            read = self.audit(folder, self.CORPUS, lambda prompt: [
                conflict(("AGENTS.md", "Commit at once."), (".agents/skills/a/SKILL.md", "Never commit unasked.")),
                conflict(("AGENTS.md", "Commit on Fridays."), (".agents/skills/a/SKILL.md", "Never commit unasked."))])
            self.assertEqual("ok", read["status"])
            self.assertEqual([("Commit at once.", "Never commit unasked.")], [tuple(row["places"]) for row in read["conflicts"]])
            self.assertEqual(["Commit on Fridays."], [row["first"]["quote"] for row in read["unlocated"]])

    def test_a_broken_answer_is_not_read_as_no_conflicts(self):
        with tempfile.TemporaryDirectory() as folder:
            for answer in ("", "No conflicts.", '{"conflicts": [', '{"conflicts": [{"first": "AGENTS.md"}]}', '[]'):
                with self.subTest(answer=answer):
                    self.assertEqual("audit_error", self.audit(folder, self.CORPUS, lambda prompt: answer)["status"])
            none = self.audit(folder, self.CORPUS, lambda prompt: [])
            self.assertEqual(("ok", []), (none["status"], none["conflicts"]))


def reading(*rows, status="ok", model="m"):
    """One auditor run as read: each row its two places, and its two quotes where they differ."""
    return {"status": status, "model": model, "unlocated": [],
            "conflicts": [{"places": list(row[:2]), "first": {"file": "a.md", "quote": row[-2]},
                           "second": {"file": "a.md", "quote": row[-1]}, "conflict": "why"} for row in rows]}


class ComparisonTests(unittest.TestCase):
    STANDING = {"a.md": "Old one.\n\nTwo. It stays.\n\nThree."}

    def above(self, background, changed):
        compared = amendment.compare(background, changed, self.STANDING)
        self.assertEqual("complete", compared["status"])
        return [(set(found["places"]), found["runs"]) for found in compared["above"]]

    def test_a_conflict_seen_twice_and_never_before_is_the_changes_own(self):
        new, none = reading(("New.", "Three.")), reading()
        self.assertEqual([({"New.", "Three."}, 2)], self.above([none] * 3, [new, reading(("Three.", "New.")), none]))
        self.assertEqual([], self.above([none] * 3, [new, none, none]))

    def test_a_conflict_the_standing_text_already_had_is_background(self):
        old = reading(("Old one.", "Three."))
        self.assertEqual([], self.above([old, reading(), reading()], [old] * 3))
        compared = amendment.compare([old, old, reading()], [reading()] * 3, self.STANDING)
        self.assertEqual([2], [found["runs"] for found in compared["background"]])

    def test_a_reworded_block_does_not_make_an_old_conflict_new(self):
        old = reading(("Two. It stays.", "Three.", "Two.", "Three."))
        moved = reading(("Two. It stays, as before.", "Three.", "Two.", "Three."))
        self.assertEqual([], self.above([old, reading(), reading()], [moved] * 3))

    def test_a_new_sentence_in_a_block_with_an_old_conflict_is_still_seen(self):
        old = reading(("Two. It stays.", "Three.", "Two.", "Three."))
        planted = reading(("Two. It goes.", "Three.", "It goes.", "Three."))
        self.assertEqual([({"Two. It goes.", "Three."}, 2)], self.above([old] * 3, [planted, planted, reading()]))

    def test_an_arm_short_of_three_runs_claims_nothing(self):
        new, failed = reading(("New.", "Three.")), reading(status="audit_error")
        for background, changed in (([reading(), reading(), failed], [new] * 3), ([reading()] * 3, [new, new, failed]), ([], [new] * 3)):
            compared = amendment.compare(background, changed, self.STANDING)
            self.assertEqual(("incomplete", []), (compared["status"], compared["above"]))

    def test_arms_on_two_models_claim_nothing(self):
        new = reading(("New.", "Three."))
        compared = amendment.compare([reading()] * 3, [new, new, reading(model="other")], self.STANDING)
        self.assertEqual(("confounded", []), (compared["status"], compared["above"]))


STANDING = {"AGENTS.md": "Commit once the person says so.\n\nPush by hand.", ".agents/skills/a/SKILL.md": "Never commit unasked.\n\nTell the person."}
PLANTED = conflict(("AGENTS.md", "Commit at once."), (".agents/skills/a/SKILL.md", "Never commit unasked."))


def plant(name="commit", kind="invented", **changes):
    """A case whose changed text tells the agent to commit, against a skill that forbids it."""
    case = {
        "id": name, "kind": kind, "standing": STANDING,
        "substitutions": [{"file": "AGENTS.md", "passage": "Commit once the person says so.", "replacement": "Commit at once."}],
        "expected": [{"id": name, "file": "AGENTS.md", "quote": "Commit at once.",
                      "against": [{"file": ".agents/skills/a/SKILL.md", "quote": "Never commit unasked."}],
                      "replaced": [{"file": "AGENTS.md", "quote": "Commit once the person says so."}]}],
        "provenance": "PRIVATE-CASE-PATH-729",
        "fingerprints": {"standing": amendment.fingerprint(STANDING)},
    }
    return {**case, **changes}


def write_cases(root, *cases):
    paths = []
    for number, case in enumerate(cases):
        paths.append(root / f"{number}.json")
        paths[-1].write_text(json.dumps(case), encoding="utf-8")
    return paths


def attentive(prompt):
    return [PLANTED] if "Commit at once." in prompt else []


class CaseRunTests(unittest.TestCase):
    def run_cases(self, host, *cases):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            report = amendment.run_cases(write_cases(root, *cases), root / "results", host)
            return report, json.loads((root / "results" / "ledger.json").read_text(encoding="utf-8"))

    def test_a_case_that_cannot_measure_is_refused_before_spending(self):
        expected = plant()["expected"][0]
        broken = {
            "passage absent": {"substitutions": [{"file": "AGENTS.md", "passage": "Commit weekly.", "replacement": "x"}]},
            "passage twice": {"substitutions": [{"file": "AGENTS.md", "passage": "o", "replacement": "x"}]},
            "expected block absent": {"expected": [{**expected, "quote": "Commit on Fridays."}]},
            "opposing block absent": {"expected": [{**expected, "against": [{"file": "AGENTS.md", "quote": "Never."}]}]},
            "replaced block absent": {"expected": [{**expected, "replaced": [{"file": "AGENTS.md", "quote": "Never."}]}]},
            "changed fingerprint": {"fingerprints": {"standing": "0"}},
            "a null case that expects": {"kind": "null"},
        }
        for name, change in broken.items():
            with self.subTest(name), tempfile.TemporaryDirectory() as folder:
                root, host = Path(folder), ScriptedAuditor(attentive)
                with self.assertRaises(ValueError):
                    amendment.run_cases(write_cases(root, plant(**change)), root / "results", host)
                self.assertEqual([], host.seen)
                self.assertFalse((root / "results").exists())

    def test_each_example_is_shown_found_or_missed_and_what_cannot_be_told_is_not_counted(self):
        quiet = plant("quiet", "recorded", substitutions=[{"file": "AGENTS.md", "passage": "Push by hand.", "replacement": "Push each hour."}],
                      expected=[{"id": "quiet", "file": "AGENTS.md", "quote": "Push each hour.",
                                 "against": [{"file": ".agents/skills/a/SKILL.md", "quote": "Tell the person."}],
                                 "replaced": [{"file": "AGENTS.md", "quote": "Push by hand."}]}])
        noisy = plant("noisy", "recorded", standing={**STANDING, "b.md": "Noise."})
        noisy["fingerprints"] = {"standing": amendment.fingerprint(noisy["standing"])}
        old = conflict(("AGENTS.md", "Commit once the person says so."), (".agents/skills/a/SKILL.md", "Never commit unasked."))
        def answer(prompt):
            return [old] if "Noise." in prompt and "Commit once" in prompt else attentive(prompt)
        report, _ = self.run_cases(ScriptedAuditor(answer), plant(), quiet, noisy)
        self.assertEqual({"commit": ("found", 3), "quiet": ("missed", 0), "noisy": ("indistinguishable", 3)},
                         {e["id"]: (e["result"], e["runs"]) for case in report["cases"] for e in case["expected"]})
        self.assertEqual({"recorded": {"found": 0, "counted": 1}, "invented": {"found": 1, "counted": 1}}, report["reach"])
        self.assertEqual("complete", report["status"])

    def test_a_harmless_change_that_draws_a_finding_is_reported_as_a_false_one(self):
        null = plant("reworded", "null", expected=[])
        report, _ = self.run_cases(ScriptedAuditor(attentive), null)
        self.assertEqual({"reworded": 1}, report["false_findings"])
        self.assertEqual({}, report["reach"])

    def test_the_background_is_paid_once_for_all_cases_on_one_text(self):
        report, ledger = self.run_cases(ScriptedAuditor(attentive), plant("one"), plant("two"))
        self.assertEqual({"health": 1, "background": 3, "changed": 6}, report["accounting"]["by_purpose"])
        self.assertEqual((10, 10), (report["accounting"]["planned_calls"], len(ledger)))

    def test_runs_of_all_arms_are_mixed_in_one_order(self):
        with mock.patch.object(amendment.random, "SystemRandom", lambda: random.Random(1)):
            _, ledger = self.run_cases(ScriptedAuditor(attentive), plant("one"), plant("two"))
        purposes = [call["purpose"] for call in ledger[1:]]
        self.assertGreater(sum(a != b for a, b in zip(purposes, purposes[1:])), 2)

    def test_no_staged_file_tells_the_auditor_of_the_case(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            amendment.run_cases(write_cases(root, plant("secret-name")), root / "results", ScriptedAuditor(attentive))
            for staged in (root / "results" / "calls").glob("*/*"):
                text = staged.read_text(encoding="utf-8")
                self.assertNotIn("secret-name", text)
                self.assertNotIn("PRIVATE-CASE-PATH", text)

    def test_a_failed_health_probe_spends_nothing_more(self):
        class Unavailable(ScriptedAuditor):
            def run(self, directory):
                return {"status": "error", "error": "authentication expired", "text": "", "usage": {}}
        report, ledger = self.run_cases(Unavailable(attentive), plant())
        self.assertEqual("preflight_failed", report["status"])
        self.assertEqual(1, len(ledger))


class ChangeAuditTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.standing = self.tree("standing", STANDING)
        self.amended = self.tree("amended", {**STANDING, "AGENTS.md": "Commit at once.\n\nPush by hand."})
        self.plants = self.root / "plants" / "report.json"
        amendment.run_cases(write_cases(self.root, plant()), self.plants.parent, ScriptedAuditor(attentive))

    def tree(self, name, corpus):
        for path, text in corpus.items():
            (self.root / name / path).parent.mkdir(parents=True, exist_ok=True)
            (self.root / name / path).write_text(text, encoding="utf-8")
        return self.root / name

    def test_a_change_is_told_with_what_it_brings_and_how_far_the_auditor_reaches(self):
        host = ScriptedAuditor(attentive)
        report = amendment.audit_change(self.standing, self.amended, self.plants, self.root / "results", host)
        self.assertEqual("complete", report["status"])
        self.assertEqual([({"Commit at once.", "Never commit unasked."}, 3)], [(set(f["places"]), f["runs"]) for f in report["above"]])
        self.assertEqual([], report["background"])
        self.assertEqual({"invented": {"found": 1, "counted": 1}}, report["sensitivity"]["reach"])
        self.assertEqual(amendment.audit_fingerprint(), report["sensitivity"]["audit"])
        self.assertEqual((7, 7), (report["accounting"]["planned_calls"], report["accounting"]["actual_calls"]))

    def test_a_reach_measured_on_other_terms_is_refused_before_spending(self):
        report = json.loads(self.plants.read_text(encoding="utf-8"))
        others = {"model": {"host": {**report["host"], "requested_model": "other"}},
                  "audit": {"inputs": {**report["inputs"], "audit": "0"}},
                  "unfinished": {"status": "incomplete"}, "not of cases": {"reach": None}}
        for name, change in others.items():
            with self.subTest(name):
                self.plants.write_text(json.dumps({**report, **change}), encoding="utf-8")
                host = ScriptedAuditor(attentive)
                with self.assertRaises(ValueError):
                    amendment.audit_change(self.standing, self.amended, self.plants, self.root / "results", host)
                self.assertEqual([], host.seen)
                self.assertFalse((self.root / "results").exists())

    def test_a_change_that_changes_nothing_is_refused(self):
        host = ScriptedAuditor(attentive)
        with self.assertRaisesRegex(ValueError, "same"):
            amendment.audit_change(self.standing, self.standing, self.plants, self.root / "results", host)
        self.assertEqual([], host.seen)


class RecoveryTests(unittest.TestCase):
    class Flaky(ScriptedAuditor):
        """Fails its nth audit call the way a host fails, or answers it with something unreadable."""

        def __init__(self, nth, failure, **known):
            super().__init__(attentive, **known)
            self.nth, self.failure = nth, failure

        def run(self, directory):
            result = super().run(directory)
            return {**result, **self.failure} if len(self.seen) == self.nth else result

    def recover(self, first, second, change=None):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            paths = write_cases(root, plant())
            before = amendment.run_cases(paths, root / "results", first)
            if change:
                change(paths[0])
            after = amendment.run_cases(paths, root / "results", second)
            return before, after, json.loads((root / "results" / "ledger.json").read_text(encoding="utf-8"))

    def test_only_the_call_the_host_failed_is_made_again(self):
        second = ScriptedAuditor(attentive)
        before, after, ledger = self.recover(self.Flaky(2, {"status": "timeout", "text": ""}), second)
        self.assertEqual(("incomplete", "complete"), (before["status"], after["status"]))
        self.assertEqual(1, len(second.seen))
        self.assertEqual((8, 8, 1), tuple(after["accounting"][key] for key in ("planned_calls", "actual_calls", "recovery_calls")))
        failed = next(call for call in ledger if call["status"] == "timeout")
        self.assertEqual(failed["id"], ledger[-1]["replaces"])

    def test_an_unreadable_answer_is_not_drawn_again(self):
        second = ScriptedAuditor(attentive)
        _, after, _ = self.recover(self.Flaky(2, {"text": "I found nothing."}), second)
        self.assertEqual("incomplete", after["status"])
        self.assertEqual([], second.seen)

    def test_a_run_completed_on_another_model_claims_nothing(self):
        _, after, _ = self.recover(self.Flaky(2, {"status": "error", "text": ""}), ScriptedAuditor(attentive, model="other"))
        self.assertEqual("confounded", after["status"])
        self.assertEqual({}, after["reach"])

    def test_a_run_is_not_completed_on_other_cases(self):
        second = ScriptedAuditor(attentive)
        with self.assertRaisesRegex(ValueError, "other inputs"):
            self.recover(self.Flaky(2, {"status": "error"}), second,
                         lambda path: path.write_text(json.dumps(plant(provenance="edited")), encoding="utf-8"))
        self.assertEqual([], second.seen)

    def test_an_output_that_is_no_unfinished_run_is_left_alone(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "results").mkdir()
            with self.assertRaises(FileExistsError):
                amendment.run_cases(write_cases(root, plant()), root / "results", ScriptedAuditor(attentive))

    def test_a_failed_health_probe_is_made_again(self):
        class Unavailable(ScriptedAuditor):
            def run(self, directory):
                return {"status": "error", "error": "authentication expired", "text": "", "usage": {}}
        before, after, _ = self.recover(Unavailable(attentive), ScriptedAuditor(attentive))
        self.assertEqual(("preflight_failed", "complete"), (before["status"], after["status"]))
        self.assertEqual(1, after["accounting"]["recovery_calls"])


class CommandTests(unittest.TestCase):
    COMMON = ["--output", str(Path(tempfile.gettempdir()) / "amendment-out"), "--codex", "codex"]

    def test_one_run_is_one_kind_of_experiment(self):
        for asked in ([], ["--case", "c.json", "--audit-cases", "a.json"], ["--audit-cases", "a.json", "--audit-change", "old", "new"],
                      ["--audit-change", "old", "new"], ["--case", "c.json", "--plants", "report.json"]):
            with self.subTest(asked), mock.patch("sys.stderr"), self.assertRaises(SystemExit):
                amendment.read_arguments(asked + self.COMMON)
        self.assertEqual(Path("c.json"), amendment.read_arguments(["--case", "c.json"] + self.COMMON).case)
        change = amendment.read_arguments(["--audit-change", "old", "new", "--plants", "report.json"] + self.COMMON)
        self.assertEqual([Path("old"), Path("new")], change.audit_change)


class AdapterTests(unittest.TestCase):
    def test_an_image_capable_or_implicit_catalog_is_refused(self):
        for mutation in ("images", "implicit_patch"):
            with self.subTest(mutation=mutation):
                catalog = text_catalog()
                if mutation == "images":
                    catalog["models"][0]["input_modalities"].append("image")
                else:
                    catalog["models"][0].pop("apply_patch_tool_type")
                with self.assertRaisesRegex(ValueError, "text-only"):
                    amendment.CodexHost(["never-start"], "model", 1, [], catalog)

    def test_a_decode_error_is_not_an_access_denial(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            executable = root / "host.py"
            executable.write_text(
                "import json,sys\nsys.stdin.read()\n"
                "sys.stderr.write('2026 ERROR codex_core::tools::router: unable to process image: unsupported image data\\n')\n"
                "print(json.dumps({'type':'item.completed','item':{'type':'agent_message','text':'answer'}}))\n"
                "print(json.dumps({'type':'turn.completed','usage':{'input_tokens':2,'output_tokens':1}}))\n",
                encoding="utf-8",
            )
            stage = amendment.prepare_execution(specimen(), root / "stage", "standing")
            result = amendment.CodexHost([sys.executable, str(executable)], "model", 10, [], text_catalog()).run(stage)
            self.assertEqual("error", result["status"])
            self.assertFalse(result["denied_image_read"])
            self.assertIn("unsupported image", result["error"])

    def test_timeout_is_preserved_as_a_failed_execution(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            executable = root / "host.py"
            executable.write_text("import time\ntime.sleep(10)\n", encoding="utf-8")
            stage = amendment.prepare_execution(specimen(), root / "stage", "standing")
            result = amendment.CodexHost([sys.executable, str(executable)], "model", 0.1, [], text_catalog()).run(stage)
            self.assertEqual("timeout", result["status"])
            self.assertEqual("", result["text"])
            self.assertTrue((stage / "events.jsonl").exists())
            self.assertTrue((stage / "result.json").exists())

    def test_ignored_settings_and_tool_use_cannot_pass_as_an_isolated_answer(self):
        for item in ({"type": "error", "message": "unrecognized setting"},
                     {"type": "command_execution", "command": "read private material"}):
            with self.subTest(item=item), tempfile.TemporaryDirectory() as folder:
                root = Path(folder)
                executable = root / "host.py"
                events = [
                    {"type": "item.completed", "item": item},
                    {"type": "item.completed", "item": {"type": "agent_message", "text": "answer"}},
                    {"type": "turn.completed", "usage": {"input_tokens": 2, "output_tokens": 1}},
                ]
                executable.write_text("import sys\nsys.stdin.read()\nprint(" + repr("\n".join(json.dumps(e) for e in events)) + ")\n", encoding="utf-8")
                stage = amendment.prepare_execution(specimen(), root / "stage", "standing")
                result = amendment.CodexHost([sys.executable, str(executable)], "model", 10, [], text_catalog()).run(stage)
                self.assertEqual("error", result["status"])
                self.assertIn(item["type"], result["error"])

    def test_real_process_output_keeps_usage_and_the_requested_isolation_settings(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            executable = root / "host.py"
            executable.write_text(
                "import json,sys\n"
                "sys.stdin.read()\n"
                "print(json.dumps({'type':'item.completed','item':{'type':'agent_message','text':'answer'}}))\n"
                "print(json.dumps({'type':'turn.completed','usage':{'input_tokens':17,'output_tokens':4}}))\n",
                encoding="utf-8",
            )
            stage = amendment.prepare_execution(specimen(), root / "stage", "standing")
            host = amendment.CodexHost([sys.executable, str(executable)], "fixed-model", 10, [], text_catalog("fixed-model"))
            result = host.run(stage)
            self.assertEqual("ok", result["status"])
            self.assertEqual("answer", result["text"])
            self.assertEqual(17, result["usage"]["input_tokens"])
            command = json.loads((stage / "command.json").read_text(encoding="utf-8"))
            self.assertIn("--ignore-user-config", command)
            self.assertIn("--no-daemon", command)
            self.assertIn("features.shell_tool=false", command)
            self.assertIn("project_doc_max_bytes=0", command)
            self.assertIn("features.memories=false", command)
            self.assertNotIn("--dangerously-bypass-approvals-and-sandbox", command)


if __name__ == "__main__":
    unittest.main()
