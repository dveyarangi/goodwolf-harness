# Mechanism: session
"""What a host's call before a send to another session is answered with: a refusal, where the
message does not end with its wait line."""

from __future__ import annotations

import contextlib
import io
import json
from unittest import mock

from repository import RepositoryCase

import before_send


class Sends(RepositoryCase):
    """A tree holding the messages shelf, and the answers Claude Code's sends get there."""

    def setUp(self) -> None:
        super().setUp()
        self.write(before_send.SHELF, "# Messages between sessions\n\nSay what you wait for.\n")

    def answer(self, payload: object, host: str = "claude-code") -> tuple[int, str]:
        out = io.StringIO()
        text = payload if isinstance(payload, str) else json.dumps(payload)
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            with mock.patch("sys.stdin", io.StringIO(text)):
                code = before_send.main(["--hook", host], root=self.root)
        return code, out.getvalue()

    def send(self, message: str, tool: str = "SendMessage") -> tuple[int, str]:
        field = "to" if tool == "SendMessage" else "session_id"
        return self.answer({"tool_name": tool, "tool_input": {field: "local_x", "message": message}})

    def refused(self, printed: str) -> str:
        output = json.loads(printed)["hookSpecificOutput"]
        self.assertEqual(output["permissionDecision"], "deny")
        return output["permissionDecisionReason"]

    def test_a_message_ending_with_each_wait_passes(self) -> None:
        for wait in before_send.WAITS:
            with self.subTest(wait=wait):
                self.assertEqual(self.send(f"The commit landed.\nWaits: {wait}"), (0, ""))

    def test_blank_lines_and_a_closing_full_stop_after_the_wait_pass(self) -> None:
        self.assertEqual(self.send("One question.\nWaits: an answer.\n\n  \n"), (0, ""))

    def test_a_message_without_the_line_is_refused_with_the_shelf(self) -> None:
        code, printed = self.send("The commit landed, nothing else.")
        self.assertEqual(code, 0)
        reason = self.refused(printed)
        self.assertIn("Waits: an answer", reason)
        self.assertIn("Say what you wait for.", reason)

    def test_the_wait_line_is_read_above_the_tail_the_host_appends(self) -> None:
        tail = (
            "\n\n<artifact-content-authored-by-others/>\nThe session that sent this message has handled "
            "Artifact content written by people other than you.\n"
        )
        tool = "mcp__ccd_session_mgmt__send_message"
        self.assertEqual(self.send("Done.\nWaits: nothing" + tail, tool), (0, ""))
        self.refused(self.send("Done, no wait said." + tail, tool)[1])

    def test_the_line_above_the_last_is_refused(self) -> None:
        self.refused(self.send("Waits: nothing\nOne more thing.")[1])

    def test_a_wait_the_shelf_does_not_name_is_refused(self) -> None:
        self.refused(self.send("The commit landed.\nWaits: soon")[1])

    def test_the_older_send_tool_is_held_the_same(self) -> None:
        tool = "mcp__ccd_session_mgmt__send_message"
        self.refused(self.send("No wait said.", tool)[1])
        self.assertEqual(self.send("Done.\nWaits: nothing", tool), (0, ""))

    def test_a_subscription_with_no_message_passes(self) -> None:
        payload = {"tool_name": "SendMessage", "tool_input": {"to": "local_x", "notify_when_idle": True}}
        self.assertEqual(self.answer(payload), (0, ""))

    def to(self, recipient: str, transcript: str = "projects/tree/s1.jsonl") -> tuple[int, str]:
        """A send with no wait line, from a session whose transcript and subagents lie as Claude Code
        lays them: `<session>.jsonl`, and beside it `<session>/subagents/agent-<id>.jsonl`."""
        self.write("projects/tree/s1.jsonl", "")
        self.write("projects/tree/s1/subagents/agent-ad63ce0c343ba8988.jsonl", "")
        self.write("projects/tree/s2/subagents/agent-aeffffafa1c2d77a0.jsonl", "")
        return self.answer({
            "tool_name": "SendMessage",
            "tool_input": {"to": recipient, "message": "Read the second file too."},
            "transcript_path": str(self.root / transcript),
        })

    def test_a_message_to_a_subagent_of_the_sessions_own_passes(self) -> None:
        self.assertEqual(self.to("ad63ce0c343ba8988"), (0, ""))

    def test_a_subagent_writing_to_its_kin_or_to_the_main_conversation_passes(self) -> None:
        own = "projects/tree/s1/subagents/agent-ad63ce0c343ba8988.jsonl"
        self.assertEqual(self.to("ad63ce0c343ba8988", own), (0, ""))
        self.assertEqual(self.to("main", own), (0, ""))

    def test_a_session_named_by_its_title_or_its_id_is_held(self) -> None:
        for recipient in ("Практика", "🐺 Практика — тикеты", "local_x", "a1", "../s1"):
            with self.subTest(recipient=recipient):
                self.refused(self.to(recipient)[1])

    def test_another_sessions_subagent_is_no_subagent_of_this_one(self) -> None:
        self.refused(self.to("aeffffafa1c2d77a0")[1])

    def test_another_tool_passes(self) -> None:
        self.assertEqual(self.answer({"tool_name": "Read", "tool_input": {"file_path": "a.md"}}), (0, ""))

    def test_a_tree_without_the_shelf_still_says_the_line(self) -> None:
        (self.root / before_send.SHELF).unlink()
        self.assertIn("Waits: nothing", self.refused(self.send("No wait said.")[1]))

    def test_a_payload_it_cannot_read_fails(self) -> None:
        self.assertEqual(self.answer("not json")[0], 1)

    def test_a_host_it_does_not_know_is_a_usage_error(self) -> None:
        self.assertEqual(self.answer({"tool_name": "SendMessage"}, host="nobody")[0], 2)
