# q-wdgdg7 How long does the hook hold each message, and what of that can go?

- **record of** what happened
- **part of** q-pkpo3l
- **state** closed:decided
- **role** Аудит и обслуживание
- **answer** [mechanism-shape](../../.agents/mechanisms/mechanism-shape/mechanism-shape.md) — the user gave the work, 2026-12-30
- **rung** development: a product slice
- **opened** 2026-12-30T10:37:03Z
- **struck** 0, last 2026-12-30T10:37Z

## Where it stands

The user, 2026-12-30, gave the work to the role Аудит и обслуживание, and it is built: a hook now
starts one Python, which runs every mechanism's line and the store's hook in one process
(`.agents/scripts/gw/hook.py`); the shell only finds the interpreter.

Most of the old wait was starting processes. Old and new code timed turn about on one machine
under heavy load, the same text printed: a message 9.1 s before and 3.5 s after (four runs), a
turn's end 15.0 s and 2.8 s (two runs), a session's start 25.2 s and 15.7 s (one run). No idle
machine was timed.

Three more cuts, each leaving what is told as it was: the store asks Git for its own folder rather
than the whole tree; a turn's end whose reply names no waiting decision reads no entry; and a
session's start no longer blanks the code of every document that holds no installed block, which
took that check from 4.9 s to 3.2 s (five runs each).

The largest part left of a message's wait is the reading of every question's file, 1.4 s in one
timing. It goes only by keeping a digest of the store beside it, a second copy that can
disagree with the first: not taken.
