# Mechanism: ticket
"""What a close does when it cannot finish: stop, say what happened, and change nothing further."""

from __future__ import annotations

import errno
import unittest
from pathlib import Path
from unittest import mock

from repository import RepositoryCase

import move_doc

TICKET = "docs/tickets/01-0010.0040-install-plan.md"
RFC = "docs/rfc/01-0010.0040-install-plan.md"
CLOSED_TICKET = "docs/tickets/done/01-0010.0040-install-plan.md"
CLOSED_RFC = "docs/rfc/done/01-0010.0040-install-plan.md"
CITING = "docs/notes.md"


class InterruptedClose(RepositoryCase):
    def setUp(self) -> None:
        super().setUp()
        self.write(TICKET, "# Install /plan\n\n[the RFC](../rfc/01-0010.0040-install-plan.md)\n")
        self.write(RFC, "# Install /plan — plan\n\n[the ticket](../tickets/01-0010.0040-install-plan.md)\n")
        self.write(CITING, "# Notes\n\n[plan](tickets/01-0010.0040-install-plan.md)\n")
        self.pairs = [(TICKET, CLOSED_TICKET), (RFC, CLOSED_RFC)]

    def test_a_failure_on_the_second_record_stops_and_reports_both_halves(self) -> None:
        self.write("docs/rfc/done", "a file where the archive folder should be")
        rfc_before, citing_before = self.read(RFC), self.read(CITING)

        with self.assertRaises(move_doc.CloseInterrupted) as stopped:
            move_doc.perform(self.root, self.pairs)

        self.assertEqual([f"{TICKET} -> {CLOSED_TICKET}"], stopped.exception.completed)
        self.assertIn(f"{RFC} -> {CLOSED_RFC}", stopped.exception.pending)
        self.assertEqual(CLOSED_RFC, stopped.exception.failed)
        self.assertTrue((self.root / CLOSED_TICKET).exists(), "the first record did move")
        self.assertEqual(rfc_before, self.read(RFC))
        self.assertEqual(citing_before, self.read(CITING))

    def test_a_record_whose_write_fails_midway_keeps_its_content(self) -> None:
        # The disk fills after part of the text is out: a write in place would already have
        # truncated the record, so only a staged write keeps it whole.
        citing_before = self.read(CITING)
        opened = Path.open

        def filling_up(path: Path, mode: str = "r", *args, **kwargs):
            handle = opened(path, mode, *args, **kwargs)
            if "w" in mode and path.name.startswith(Path(CITING).name):

                def write_part(text: str) -> int:
                    opened_write(text[: len(text) // 2])
                    raise OSError(errno.ENOSPC, "no space left on device")

                opened_write = handle.write
                handle.write = write_part
            return handle

        with mock.patch.object(Path, "open", filling_up):
            with self.assertRaises(move_doc.CloseInterrupted) as stopped:
                move_doc.perform(self.root, self.pairs)

        self.assertEqual(citing_before, self.read(CITING), "a failed write must not cost content")
        self.assertEqual(CITING, stopped.exception.failed)

    def test_a_destination_that_appears_mid_run_is_a_failure_not_an_overwrite(self) -> None:
        interference = "# written by somebody else, mid-run\n"

        def intrude(_: str) -> None:
            self.write(CLOSED_RFC, interference)

        with self.assertRaises(move_doc.CloseInterrupted) as stopped:
            move_doc.perform(self.root, self.pairs, announce=intrude)

        self.assertEqual(CLOSED_RFC, stopped.exception.failed)
        self.assertEqual(interference, self.read(CLOSED_RFC))

    def test_a_record_edited_mid_run_is_not_overwritten_with_stale_text(self) -> None:
        edited = "# Notes\n\n[plan](tickets/01-0010.0040-install-plan.md)\n\nA note added mid-run.\n"

        def intrude(_: str) -> None:
            self.write(CITING, edited)

        with self.assertRaises(move_doc.CloseInterrupted) as stopped:
            move_doc.perform(self.root, self.pairs, announce=intrude)

        self.assertEqual(edited, self.read(CITING))
        self.assertEqual(CITING, stopped.exception.failed)

    def test_a_record_edited_mid_move_keeps_its_edit_where_it_was(self) -> None:
        # The edit lands after the change set was derived, the interleaving the 2026-09-30 audit
        # showed losing it; a source changed before the run would pass for the wrong reason.
        edited = "# Install /plan — plan\n\n[the ticket](../tickets/01-0010.0040-install-plan.md)\n\nA decision added mid-run.\n"

        def intrude(said: str) -> None:
            if said == f"moved {TICKET} -> {CLOSED_TICKET}":
                self.write(RFC, edited)

        with self.assertRaises(move_doc.CloseInterrupted) as stopped:
            move_doc.perform(self.root, self.pairs, announce=intrude)

        self.assertEqual(edited, self.read(RFC), "the edit stands in the source")
        self.assertFalse((self.root / CLOSED_RFC).exists(), "nothing stale is written in its place")
        self.assertEqual([f"{TICKET} -> {CLOSED_TICKET}"], stopped.exception.completed)
        self.assertIn(RFC, str(stopped.exception.cause), "the failure names the source")


if __name__ == "__main__":
    unittest.main()
