# Mechanism: mechanism-shape
"""The hooks' wrapper's call before a send, as a host makes it: through Git's alias, the session
mechanism's script behind it."""

from __future__ import annotations

import json
import subprocess
import sys

from repository import SCRIPTS, RepositoryCase

import before_send
import harness

HOOK_COMMAND = 'git -c "alias.gw-hook=!sh .agents/scripts/gw/hook.sh" gw-hook'


class BeforeASend(RepositoryCase):
    proves_a_process = True

    def setUp(self) -> None:
        super().setUp()
        for script in ("hook.sh", "before_send.py"):
            self.write(f".agents/scripts/gw/{script}", (SCRIPTS / script).read_text(encoding="utf-8"))
        self.write(before_send.SHELF, "# Messages between sessions\n\nSay what you wait for.\n")
        (self.root / ".git" / harness.INTERPRETER_RECORD).write_text(f"{sys.executable}\n", encoding="utf-8")

    def call(self, payload: object) -> subprocess.CompletedProcess:
        text = payload if isinstance(payload, str) else json.dumps(payload)
        return subprocess.run(
            f"{HOOK_COMMAND} claude-code before-send", shell=True, cwd=self.root, input=text,
            capture_output=True, encoding="utf-8",
        )

    def sending(self, message: str) -> dict:
        return {"tool_name": "SendMessage", "tool_input": {"to": "local_x", "message": message}}

    def test_a_message_without_its_wait_line_is_refused_and_one_with_it_passes(self) -> None:
        refused = self.call(self.sending("The commit landed."))
        self.assertEqual(0, refused.returncode, refused.stderr)
        self.assertEqual("deny", json.loads(refused.stdout)["hookSpecificOutput"]["permissionDecision"])

        passed = self.call(self.sending("The commit landed.\nWaits: nothing"))
        self.assertEqual((0, ""), (passed.returncode, passed.stdout))

    def test_a_script_that_cannot_answer_lets_the_send_pass(self) -> None:
        done = self.call("not json")

        self.assertEqual((0, ""), (done.returncode, done.stdout))

    def test_a_clone_with_no_interpreter_lets_the_send_pass(self) -> None:
        (self.root / ".git" / harness.INTERPRETER_RECORD).unlink()

        done = self.call(self.sending("The commit landed."))

        self.assertEqual((0, ""), (done.returncode, done.stdout))
