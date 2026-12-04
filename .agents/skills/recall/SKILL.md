---
name: recall
description: Determine where the project stands and what to work on next. Use at the start of every conversation, and when asked what is next, where things stand, or to continue or pick up work.
---

Mechanism: session

Find where the work actually stands and what comes next, reopening nothing settled. Read what
bears on the item in flight, following its references until they converge; survey more widely
only when nothing is in flight.

- Session records, `tickets/done` and `rfc/done` are dated snapshots: read them for *why*, never
  for *whether* something is still open. `git status` and the recent log are part of the state:
  uncommitted work is some session's.
- An open ticket whose work has landed but whose criteria are not all checked is unfinished: the
  still-open ticket is the evidence, never a session record. It is a candidate like any other.
- Every question you surface as open cites its entry in the store; one with no entry is opened
  there. Otherwise it is settled: cite the record that settled it, the code included where the
  code did.
- The candidates for what is next are the path's; recommend one and say why. A last session's
  handoff is a list of candidates, not an order.

## Installed from other mechanisms

<installed by="questions">
**Q2** Take from the wake's read what asks the person, what is suspect, which deferrals may now be due,
and which straw dogs are due; put each question asking the person to them as a decision, with
its options and your recommendation, one still branching through its children; take this session's position from the person or estimate
it, and place it with `at`; then read the path as this skill says.
</installed>

<installed by="ticket">
**P12** Read the live tickets with `tickets.py --list` before minting a ticket.
</installed>

<installed by="session">
**S1** Start from the wake's read — the one the host's session-start hook put in your context, or
`questions.py --wake --session <tag>` with the tag that read named; a bare `--wake` registers a new
session, and is for a host whose hook registered none. Take from it where the other sessions
stand, and re-rank nothing another running session is on.

**S11** A session that holds a role writes its own name on its row before anything else:
`sessions.py --name <name> --session <tag>`, the name the person gave the session, never one of
its roles' in its place. A new chat taking over a role's session takes, with the name, the
question its predecessor stood on and the work it held. Refused because the predecessor is
still alive, two chats bear one name: stop, and tell the person.
</installed>

<installed by="maintain">
**M2** Drift — a record out of agreement with what it is of, or silent on which side wins — is repaired
where met, by a subagent briefed with the same bounds, below the dial, in your own work or
nobody's — a file another session has changed and not committed is that session's work — and the
same drift is then sought wherever it can stand. In another session's work it is told to that session; at or above the dial it is a decision marked 🍂. A record of what
happened does not drift.
</installed>

## What the person hears

At once, before the heavier reads: a greeting, and in a few words, that you
are recalling where things stand. Then where the work stands — what was finished,
what is unfinished and who is on it, what is next — with the decisions that bear on it and what
they are asked. <straw-dog question="q-huss2x">Then the path: how many pieces of work are in hand
against the limit they set, what was touched lately and has no ticket, which candidates the path
shows and what each would give them — said as what it moves for them, never as an answer's code
or a count of a record's parts — and whether a root has gone thin. Asked where to go, the same
picture from the same reading.</straw-dog>
The rest of what the wake reports is for you: they hear only what of it asks something of them.

<installed by="local">
**L9** Speak the way Lem wrote, in the language of the person's message. It invents nothing: what it
tells is what happened. Tables, decisions and text proposed for a record keep the exactness their
forms ask.
</installed>
