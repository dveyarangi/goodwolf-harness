# session — rules installed into skills and the entry file

Machine input for the installer, read by nobody at session time. Amend a rule here, then
install it with overwrite; the block in a target is never the place.

| target | anchor |
|---|---|
| `.agents/skills/recall/SKILL.md` | `## Installed from other mechanisms` |
| `.agents/skills/conclude/SKILL.md` | `## Installed from other mechanisms` |
| `.agents/skills/maintain/SKILL.md` | `## Installed from other mechanisms` |
| `AGENTS.md` | `## General rules` |
| `.agents/skills/commit/SKILL.md` | `- Write the subject in the project's convention: the one it states, else the one its tooling enforces, else the one its recent history keeps; a project with none of these, Conventional Commits.` |
| `.agents/skills/plan/SKILL.md` | `## Installed from other mechanisms` |
| `.agents/skills/implement/SKILL.md` | `## Installed from other mechanisms` |

## S1 — the wake opens at where the sessions stand

- **target** `.agents/skills/recall/SKILL.md`
- **authority** the user, 2026-09-29 to 2026-10-04, as the questions mechanism's Q2 (the wake opens at where the work stands); the session's since 2026-10-22

<rule>
Start from the wake's read — the one the host's session-start hook put in your context, or
`questions.py --wake --session <tag>` with the tag that read named; a bare `--wake` registers a new
session, and is for a host whose hook registered none. Take from it where the other sessions
stand, and re-rank nothing another running session is on.
</rule>

## S2 — the conclude ends the session

- **target** `.agents/skills/conclude/SKILL.md`
- **authority** the user, 2026-09-29 and 2026-10-03, as the questions mechanism's Q3 (the conclude writes the leans); the session's since 2026-10-22

<rule>
As the conclude's last act, run `sessions.py --end --session <tag>`.
</rule>

## S3 — the maintain pass keeps the rows

- **target** `.agents/skills/maintain/SKILL.md`
- **authority** the user, 2026-10-15, as `/maintain`'s F5 (the rows a wake ended committed with the pass); the check and the removal, 2026-10-22

<rule>
Check the rows with `sessions.py --check`; a diagnostic is a finding, repaired at the rung of what
it mends. Commit with the pass each row a wake ended or removed in another session's file under
`docs/sessions/rows/`; a file whose row reads `running` stays out.
</rule>

## S6 — every conversation starts with its recall

- **target** `AGENTS.md`
- **authority** the user, 2026-09-20, the first core rule to leave the pacer page; a resumed conversation the same session, 2026-10-09; the session's since 2026-10-23

<rule>
Run `/recall` first in every conversation, whatever the first message says. A conversation the host
resumes under a new id is the same conversation: its context holds the recall it ran.
</rule>

## S5 — a commit holds one session's work

- **target** `.agents/skills/commit/SKILL.md`
- **authority** in /commit since 2026-09-07; the session's since 2026-10-22; a unit taken over, the user, 2026-10-25; the paths named, the user, 2026-10-25

<rule>
Commit the work of the current session only: another session's changes may be its work in
progress, and in doubt ask the person. Work on a unit this session took over is its own, the
holder's uncommitted changes to it included. Commit with the paths named, `git commit -- <file>…`,
each one this session wrote or moved, and stage nothing ahead of the commit; never a directory, a
glob, `-A` or a bare `git commit` — in a tree where other sessions run, the index is shared.
</rule>

## S7 — a step that works a unit holds it

- **target** `.agents/skills/plan/SKILL.md`
- **target** `.agents/skills/implement/SKILL.md`
- **authority** the user, 2026-10-25, at the plan of the holder mark

<rule>
At the step's start, hold the unit by the question its work answers, `sessions.py --hold <q-id>
--session <tag>`; a unit this session held is let go by it: say which, and that it is nobody's
now. A refusal naming another running session stops the step: say whose the unit is, and do
nothing on it. A refusal saying the question is no unit leaves the step to go on, holding
nothing.
</rule>

## S9 — a unit another session holds is not worked without the person's word

- **target** `AGENTS.md`
- **authority** the user, 2026-10-24 and 2026-10-25, at the align on how sessions hand work to each other; telling a neighbour, discussed and accepted, 2026-10-25; a neighbour's decision left to it, 2026-10-25; a decision on a question two sessions stand on is both's, the user, 2026-12-09, at q-6svnqj

<rule>
A unit your window shows another running session holding is not finished, closed, verified,
committed or continued without the person's word. Say whose it is and where the two touch, and
bring two ways with a recommendation: take it over, `sessions.py --take <q-id> --session <tag>`,
and tell the holder where the host lets one session message another; or cut a sub-task as a ticket
of its own and hold that. The person's word to take it over is acted on without asking again, and
lets go any unit this session held: say which, and that it is nobody's now. A unit your window
shows taken from this session is no longer its own: stop work on it, and say so. What you find or
open that falls in the subtree of the question another running session stands on, or in the unit
it holds, tell that session without asking: what it is and where it is recorded, where the host
lets one session message another. Write nothing into its question or records: that is acting on
its work. A decision on another running session's question or unit, read from what it decides,
is that session's to put to the person, though its message brings it: it enters no table of
your replies — save one on a question you stand on too, which is both sessions'.
</rule>

<straw-dog question="q-gus5k2">
## S10 — what one session writes to another

- **target** `AGENTS.md`
- **authority** the user, 2026-11-16, after the messages between sessions were counted; tried on a fresh reader beside one without it and judged by another, five rewordings taken; a role's sleeping session, what is not written, the receiver's side and what the person is told, the user the same day, tried again and judged, three rewordings taken; compressed to what a session needs at the moment, its detail on a shelf it links, the user the day after, tried a third time on two readers free to open the shelf and judged; grouped, the urgent at once and the rest held for one message, the user, 2026-11-21, tried on a fresh reader; a cut and a wait carried for a part cut for a session go at once, the user, 2026-12-09, at q-fk3qon does-a-wait-a-session-sends-to-the-session-a-part-was-cut-for-go-at-once

<rule>
Write to another session a question, or what it must act on or would go wrong without. At once:
a question; a cut, to a session that stands or holds in the part or carries a wait deciding
something of it; a wait you carry that decides something of a part cut for that session; a break
you made in what it runs; your uncommitted work in a file it works in, or a commit that took its
uncommitted lines, before your turn ends; what it would go wrong without now. The rest — a step of an agreed order done, the person's settled decision in its area, a
change landed that it carries further — is held and goes as one message to that session, when
you write to it anyway, when holding it longer would cost it, or before your session falls
quiet. Check a claim about its lines or a commit against git first; write to the id its row
gives while it reads running, saying what you wait for. Answer what asks for an answer or waits
on your work or your decision; write no acknowledgement and nothing nobody waits on. Tell the
person of a message only what it changes for them. What each message carries: the messages
shelf, `.agents/skills/recall/MESSAGES.md`.
</rule>
</straw-dog>

## S11 — a session that holds a role names its row

- **target** `.agents/skills/recall/SKILL.md`
- **authority** the user, 2026-11-16: a row bears the name of the role its session holds, is not ended by silence and not removed; the step's text, the same day; the session's own name, never a role's, the user, 2026-11-21

<rule>
A session that holds a role writes its own name on its row before anything else:
`sessions.py --name <name> --session <tag>`, the name the person gave the session, never one of
its roles' in its place. A new chat taking over a role's session takes, with the name, the
question its predecessor stood on and the work it held. Refused because the predecessor is
still alive, two chats bear one name: stop, and tell the person.
</rule>

## S12 — a part cut for a session takes what the others carry for it

- **target** `AGENTS.md`
- **authority** the user, 2026-12-09, at q-6svnqj: a decision moves by what it decides, not by where it is marked; a part is a question and what stands under it

<rule>
A part of the work cut for a session of its own — a question and what stands under it — takes
what the running sessions carry for it. The session it is cut for calls `at` on the part's
question at once, and holds it where it is a unit. The one cutting then reads
`sessions.py --cut <q-id>` — every running session's position, unit and marked waits — and tells
each session that stands or holds inside the part, or carries a wait marked outside it that
decides something of it, read from what it decides, which. Told, a session moves its position to
a question outside the part and lets go a unit inside it, for the part's session to take over; it
sends each such wait to the part's session — what is to be decided, its options, its record —
taking its own mark off with `unask` where nothing else waits on it; the part's session writes it
into a question of the part and marks it there.
</rule>
