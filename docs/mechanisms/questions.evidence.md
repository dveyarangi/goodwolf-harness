# questions — evidence

Why [the doc](../../.agents/mechanisms/questions/questions.md) is what it is: what was measured,
what was refuted, and what it replaced. Provenance stays on each decision in its ticket.

Declared by [01-0011.0100.0010 the-store-and-questions-writes-it](../tickets/done/01-0011.0100.0010-the-store-and-questions-writes-it.md),
2026-10-02, the first slice of
[01-0011.0100 the-open-questions-are-kept-by-a-mechanism](../tickets/01-0011.0100-the-open-questions-are-kept-by-a-mechanism.md),
whose decisions 1 to 45 are the shape's reasons.

## The prior corpus

No store existed, so `questions.py --check` had nothing to run over: no prior count, rather than
a manufactured zero. The questions this tree already kept lived in three stores with three
formats, counted 2026-09-28: the three concerns of `concerns.md`, which this slice folds in; 35
open-issue bullets on tickets, left to
[.0020](../tickets/done/01-0011.0100.0020-open-issues-are-entries-of-the-store.md); and 60 distinct
straw-dog conditions, left to
[.0030](../tickets/done/01-0011.0100.0030-a-straw-dog-is-bound-to-the-question-it-waits-on.md). None of the three
said which question the work stood at.

## The window test

[83 trials](../research/window-test-2026-09-28.md) over four renderings at 100 to 30,000
entries: the window placed every near question exactly at constant cost, while reading the whole
store stopped silently at 10,000 entries and answered anyway, and flat, tree and path renderings
were no different where a whole store was readable at all. The written form was therefore decided
by writing and insertion cost — flat files with a parent line — and never by the reader, who never
reads the store. The window as drawn adds each line's state and lean, the other sessions and the
next free id to the rendering measured; a change to its format reruns the test.

**Overturned in part, 2026-11-24.** The constant cost did not hold in this tree's real store, which
came to hold 218 open questions under one root and a window of about 58 KB drawn whole; the window's
form was replaced by
[q-dhrg3r](../questions/q-dhrg3r-what-does-the-window-show-once-the-open-questions-outgrow-what-a-host-puts-in-the-agent-context.md)
what-does-the-window-show-once-the-open-questions-outgrow-what-a-host-puts-in-the-agent-context,
decision 1. Placing a near message held when run again:
[window-test-2026-11-24](../research/window-test-2026-11-24.md) stands now.

[Run again on 2026-11-24](../research/window-test-2026-11-24.md) over this tree's store, for a
window that no longer lists the root's open questions: of fourteen, the 2,000 characters a host had
been showing placed six, the whole window thirteen, the short one with the tree under what it shows
eleven and twelve.

[Run again on 2026-12-27](../research/window-test-2026-12-27.md) for the window that opens with what a
session acts on: what stands near was placed exactly by both readers; what stands elsewhere, two and
three of seven, with the questions hidden from every case, as the runs before had not done. How often
a question came back left the window with that form *(the user, 2026-12-27, q-t7qsuq
what-does-the-window-show-first-so-that-what-a-session-acts-on-stands-inside-what-the-host-shows
decision 1)*, which ends for the window the count on each line that decision 54 had put there; the tree
and the wake keep it.

## What was refuted

- **Candidate search over glossary terms** (decision 28): an *Avoid* list is a reservation of a few
  words, not a synonym map, and it made the search lean on the document most often incomplete.
- **The tickets as the store** (decision 30): tickets are a method's goals and a method can be
  swapped; the substrate cannot live inside it. Also one file for all questions.
- **Nested directories, one file per root** (decision 34): the path would be a second home for the
  parent, and insertion would rewrite a page.
- **A reply mode** checking that the agent declared: a checker the agent runs is forgotten with
  the declaration it checks; the observer of a missing line is outside the agent.
- **A height sweep**: height was meant as an abstraction height, not depth in the structure; held
  as an open question instead.
- **Deleting finished subtrees** (decision 43): one home per fact, but it loses the title search
  and reuses ids without a counter. `done/` is kept, and each closed entry points to its answer.
- **Claude Code alone first** (decision 44): its premise, that Codex and Cursor were not in use
  here, was wrong — all three run in parallel on this tree.
- **The declared line spelled out at tier 1**, some 330 words, and its forms kept in the wake's
  read or a window footer (decision 45): text placed anywhere in a session is carried by every
  later turn, so no other place is cheaper, and a strict grammar cannot be guessed — four example
  lines at tier 1 instead.
- **The declared line itself** (decision 56, 2026-10-02): a grammar of its own was the interface
  while a hook was to read the line from the reply. No hook did; the agent called the script with
  the line as its argument, named the next free id and was refused when another session took it,
  and had a lean holding `; ` refused at the align that dropped it. A subcommand per event
  replaced it, the script drawing ids.
- **Asking whenever two parents can be worded, or a child is in doubt** (the user, 2026-10-05): a
  message had no home below its root. The agent worded a parent the size of the message, which
  one child clearly served, and a wider one, which many did; it asked which, and counted the
  many against the wider.
  The two nest, so neither closes off the other; one child groups nothing; many children are
  the reason for a parent, never against it; a doubted child is settled by leaving it. The
  parent is sized by its children and tested by whether one would look under it for the
  question, and only two parents claiming the same children are put to the user.
- **A resumed conversation found by its transcript** (2026-10-10): the new transcript's first
  message, looked for in the transcripts beside it, named the session a new Claude Code id
  continued. Reopened in the desktop app, a conversation's start hook ran 3 s before its new
  transcript was written, found nothing, and registered a new session. The desktop app names the
  conversation itself in every process it starts, `CLAUDE_CODE_HOST_SESSION_ID`, unchanged across
  the reopening; the terminal keeps the session id on resume. The session is keyed on the app's
  name where it is set *(the user)*, and the transcript match is gone.

## Decided while building

From stages 1 to 3, each a reading of the RFC where it left a detail open: the sessions line
`<tag> running|ended <date> <q-id>|- [<q-id>,…]`; a slug is the question's leading words up to
forty characters, raised by parent decision 55 to the whole question, cut past 160; twins share
at least three content words and half the shorter title's; `nothing` writes nothing, the date
included; a closure keeps an existing suspect flag; the writer refuses a closure the check would
fail; a host's hook never fails the host, and a session whose start no hook saw is registered by
its first message.

From `.0015`'s stages, 2026-10-03: the strike's stamp is UTC to the minute, since the store is
shared through Git between machines in different zones; `struck` is written last among the
parts; a stamp the check would refuse is left for the check, never overwritten by a reach; a
stamp ahead of the clock does not strike; the count shows as `(struck n)` after the question;
the wake lists five most-struck open questions at most, ahead of everything else. A raced strike
is refused like any changed entry, and only a taken id is drawn again.

## The placement replay — 2026-10-05

Four of the seven messages of the session that opened `.0040`'s align, read against Q1 as reworded and
nothing else. As placed then: one of seven showed what the turn stood on.

| message | as shown then | under the reworded rule |
|---|---|---|
| a greeting | the next ticket's question, estimated | `▶ /recall`; the wake stores a position and does not show it |
| end the stale sessions, fix the drift, maintain the tree | the same question, no call made | `▶ /maintain · the whole tree`, and `+` for each of the two questions the pass opened |
| commit the fix | carried | `↳` the same: a process run for a question |
| push, and move on | the next ticket's question | `↳` that question |

None lands on a sibling that resembles it, none against a stale position, none uncharted.
