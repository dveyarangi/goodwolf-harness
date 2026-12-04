# q-dmvmf2 How are the open questions of this tree kept, so that none is lost?

- **record of** what it intends to become
- **part of** q-fjlob4
- **state** open
- **owner** [01-0011.0100 the-open-questions-are-kept-by-a-mechanism](../tickets/01-0011.0100-the-open-questions-are-kept-by-a-mechanism.md)
- **realizes** A1 "The question store"
- **rung** development: load-bearing, self-improvement: the method
- **lean** 2026-10-25: a question's home is read from what it asks, not the mechanism named to carry it out, and its words are kept short — Q1 amended so (v106), rule failure 59 striking 57; the case q-b55e5r, moved and reworded, since decided
- **opened** 2026-10-02T00:09:30Z
- **struck** 4, last 2026-10-22T19:23Z

## Where it stands

A discussion opens a question, splits it, dives into one branch and moves on, and what it left
open above was carried in nobody's record. The answer is a mechanism: every open question of the
tree written in one store with its relations and its state, and every skill that opens, splits or
closes one working from it
([01-0011.0100 the-open-questions-are-kept-by-a-mechanism](../tickets/01-0011.0100-the-open-questions-are-kept-by-a-mechanism.md), Partial,
HITL).

Agreed at the ticket's align (the user, 2026-09-28 to 2026-09-29, its decisions in the ticket): a
file per question in `docs/questions/`; *part of* and *depends on* kept apart; a question closed
only by a recorded kind with its pointer; the turn placed on its question at every message and
shown the window; the tickets' open issues and the straw dogs folded into the store. A question's
home is read from what it asks, never from the mechanism named to carry it out, and its words are
kept short (Q1, amended 2026-10-25).

Built: the `questions` mechanism with `questions.py`, the window and the wake, slices `.0010` to
`.0045` and `.0060` done. Landed 2026-11-30: the entry's body form,
[q-rslc3e](q-rslc3e-how-is-a-questions-body-kept-serving-whoever-takes-it-up-as-its-argument-grows.md),
held by the store's check, and every open entry brought to it.

Open: branching a question before it is answered,
[q-mro2st](q-mro2st-how-is-a-question-split-into-the-sub-questions-it-needs-before-anyone-answers-it.md),
slice `.0050`, Planned; who puts a question that asks the person,
[q-2ng6nb](q-2ng6nb-which-session-puts-a-question-that-asks-the-person-and-how-is-it-known-that-it-was-put.md);
how a changed answer reaches what stood on it,
[q-2t2gi2](q-2t2gi2-how-does-a-change-in-one-answer-reach-what-stood-on-it.md); the strike count's
place, [q-ievl2w](q-ievl2w-do-a-question-strike-count-and-last-time-stay-in-its-file.md); which
questions the store takes at all,
[q-sa75ul](q-sa75ul-which-questions-does-the-store-take-and-which-are-settled-in-the-turn-and-written-where-the-work-keeps.md).
The ticket's acceptance criteria are all unchecked; its `/verify` has not run.

Next: `.0050`, HITL, taken up after q-rslc3e's cleanup; nothing waits on the person until then.
