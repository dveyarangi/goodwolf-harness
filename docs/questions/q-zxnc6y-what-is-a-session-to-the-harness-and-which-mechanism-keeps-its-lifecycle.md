# q-zxnc6y What is a session to the harness, and which mechanism keeps its lifecycle?

- **record of** what happened
- **part of** q-fjlob4
- **state** closed:decided
- **owner** [01-0050 a-session-is-kept-by-a-mechanism-of-its-own](../tickets/done/01-0050-a-session-is-kept-by-a-mechanism-of-its-own.md)
- **answer** [01-0050 a-session-is-kept-by-a-mechanism-of-its-own](../tickets/done/01-0050-a-session-is-kept-by-a-mechanism-of-its-own.md) — the user, 2026-10-22
- **realizes** A41 "Sessions collaborate"
- **rung** development: load-bearing, self-improvement: the method
- **lean** the user, 2026-10-22: Where it stands accepted — a session is a chat from its /recall to its /conclude, kept by a mechanism of its own with the two skills, the row gone seven days after its end and the session record, a script of its own, every rule on how sessions interact; next the inception ticket
- **opened** 2026-10-09T23:15:03Z
- **struck** 4, last 2026-10-22T00:05Z

## Where it stands

**The problem.** A session's row lived in the question store because it holds a position there,
and everything about the session rather than the question landed on it for want of a home: rows of
ended sessions accumulate and nothing removes them, a row another session's wake changed has no
owner to commit it, the question format holds session instructions, and the resume and silence
rules sit in the question script under a TODO. Neither glossary defined a session.

**The shape agreed.** A *session* is one chat of a host with the tree, from its `/recall` to its
`/conclude`, known by the steadiest id the host gives the chat. A mechanism of its own, `session`,
keeps it — machinery, not method: that a chat exists, is seen, is silent, is reopened, ends, and
what it leaves. It owns two skills, `/recall` and `/conclude`, the two ends of every session
whatever method runs between them; a method's rules reach them as installed blocks. It keeps two
records: the row, one file per session in the sessions folder, gone seven days after its session
ended; and the session record under `docs/sessions/`, written at the conclude and kept. Its code
leaves the question script for a script of its own, which the hook calls at start beside the
question script. A session is free unless locked: the question it stands on names its root, the
root its method, and a free session runs whichever ring that is; a setting at its start may lock
it to one. The row admits that setting, and a role's, as a seam, neither built.

**Its moments.** A session starts — the hook registers the row and reads the wake; is seen at each
message; falls silent, ended by the next wake after three hours; is reopened, running again under
the same id with its position; concludes, its record written and its row ended; is gone, its row
removed by a wake seven days after its end. The rows a wake changed in other sessions' files are
committed by the maintain pass under a rule from this mechanism's rules file; the row's part of
the rules the questions mechanism installs into `/recall` and `/conclude` today moves to this
mechanism's, the position's part stays. Every rule on how sessions interact is this
mechanism's — the 🪢 Tangle block of the reply's layout under debug, the silent row ended at a
wake, one checkout and one main shared with a commit holding only its own session's work, the
maintain pass's commit of rows another wake changed, a recall re-ranking nothing another
session is on — authored in its rules file and installed where read. The row is tier 1 through
the window and the wake's read; the session record tier 2. Always on: nothing retires it. All of it the agent's; a lock and a role
are the person's when they come.

**What is open.** How a session keeps its position when its host resumes it under a new id, and
how sessions reach each other beyond one working directory, gathered here as q-ou6kps and
q-2gw24v; whose commit carries a row another wake wrote, q-75eghy, closes when the
maintain rule moves. The single-file carry-over from before the folder, and the hook wiring's
owner, are the plan's. Next: the inception ticket — doc, rules file, script, check and tests —
then the row removal and the sessions section's exit from the question format.

## Decisions

1. **A session is a chat, from its `/recall` to its `/conclude`** *(the user, 2026-10-21)*: one chat
   of a host with the tree, known by the steadiest id the host gives the chat — the desktop app's
   conversation id, which outlives the process ids it starts. Not: a host process, which the
   desktop app renames on every reopen; a person's stint across chats, which nothing holds.
   Narrowed by the user, 2026-11-18: a session that holds a role does not end at a `/conclude`;
   the person, or the harness carrying out a re-cut, ends it —
   [q-g6lj7m](q-g6lj7m-who-ends-the-session-of-a-role-if-not-its-conclude.md).
   → [the method's glossary](../../.agents/glossary.md#language), *Session*.
2. **`/recall` and `/conclude` are the session mechanism's** *(the user, 2026-10-22)*: the two
   ends of every session, whatever method runs between them; each acts on a record the session
   leaves — the wake registers the row, the conclude ends it and writes the session record. A
   method's rules reach them as installed blocks, as the questions mechanism's do today. Not: the
   pacer taking `/recall` — the pacer is method and owns no machinery (q-awqz6b). Closes
   q-72bbcs and q-d4pypx.
   → [the session mechanism's doc](../../.agents/mechanisms/session/session.md), its instruction bullets.
3. **A session is free unless locked** *(the user, 2026-10-22)*: a session is not of one method;
   the question it stands on drives the method running at each step. A session may be locked to
   one method by a setting at its start. The row admits that setting, and a role's, as a seam;
   neither is built here.
   → [the session mechanism's doc](../../.agents/mechanisms/session/session.md#how-it-works), *Free unless locked*.
4. **The session mechanism keeps two records** *(the user, 2026-10-22)*: the row, one file per
   session in the sessions folder, gone seven days after its session ended, since a chat the host
   reopens finds its row under the same id until then; and the session record under
   `docs/sessions/`, written at the conclude and kept. The question format declares neither: the
   row's form and lifetime are the session mechanism's to declare, and leave
   `QUESTION-FORMAT.md` with the mechanism's inception.
   Narrowed by the user, 2026-11-18: the row of a session that holds a role is not ended by a
   `/conclude` — [q-g6lj7m](q-g6lj7m-who-ends-the-session-of-a-role-if-not-its-conclude.md).
   → [the conclude skill](../../.agents/skills/conclude/SKILL.md), where both records are declared.
5. **The session code moves into a script of its own** *(the user, 2026-10-22)*: the folder, the
   row, registering, seen, silence, end, resume under the host's steadiest id and the seven-day
   removal leave the question script for the session mechanism's script, which the hook calls at
   start beside the question script, and which the question script asks for the other sessions'
   positions. Not: left embedded and declared so — a part is checked by the mechanism's name at
   its head, which a shared file cannot carry.
   → [the session mechanism's doc](../../.agents/mechanisms/session/session.md#install-adds-uninstall-removes), the rows' script.
6. **The rules on how sessions interact are the session mechanism's** *(the user, 2026-10-22)*: the
   🪢 Tangle block of the reply's layout under debug; the wake's ending of silent rows; one
   checkout and one main shared, a commit holding only its own session's work; the maintain pass's
   commit of rows another wake changed; a recall re-ranking nothing another session is on. Each
   lands in the mechanism's rules file at its inception and is installed where it is read; until
   then each stands where it is, as a straw dog bound here.
   → [the session mechanism's rules](../../.agents/mechanisms/session/session.rules.md), S1 to S5.
7. **The rows' folder moves under `docs/sessions/`** *(the user, 2026-10-22)*: the session
   mechanism's records share its one directory under `docs/`, the rows in a folder of their own
   beside the session records, carried from `docs/questions/sessions.d/` by the step that carried
   the single file. Named `rows` *(the user, 2026-10-22)*: a row is one entry of a record, and the
   folder holds nothing else.
   → [the conclude skill](../../.agents/skills/conclude/SKILL.md), the row's declaration.
8. **A silent row ended by the wake takes the time it was last seen** *(the user, 2026-10-22)*: the
   later of the row's own time and its sign of life, so the seven days run from the session's end
   and not from its last `at`. Not: the time kept, as the silence rule had it since 2026-10-10 —
   a long session that never moved would be gone at the wake that ended it.
   → [the session mechanism's doc](../../.agents/mechanisms/session/session.md#how-it-works), *A session's life*.

Evidence: [q-zxnc6y](evidence/q-zxnc6y.md)
