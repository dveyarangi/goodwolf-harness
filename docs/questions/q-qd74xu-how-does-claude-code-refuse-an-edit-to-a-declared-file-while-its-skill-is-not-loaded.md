# q-qd74xu How does Claude Code refuse an edit to a declared file while its skill is not loaded?

- **record of** what it intends to become
- **part of** q-5jcptm
- **state** open
- **owner** [01-0010.0125.0010 an-edit-waits-for-the-skill-that-keeps-its-file](../tickets/01-0010.0125.0010-an-edit-waits-for-the-skill-that-keeps-its-file.md)
- **rung** development: load-bearing, self-improvement: the method
- **opened** 2026-10-26T08:44:45Z
- **struck** 0, last 2026-10-26T08:43Z

## Where it stands

The guard's tracer: in Claude Code an edit to the root README, or to an instruction file — a
skill, a rules file, the entry file — is refused while `/product`, or `/skill-up`, is not loaded in
the session, and the agent is told which skill to load. Its form is the parent's `Where it stands`,
accepted by the user on 2026-10-25
([q-5jcptm](q-5jcptm-which-skill-must-be-read-before-a-file-is-edited-or-a-rule-proposed-and-how-does-the-host-refuse-the.md)).

Agreed: the guard is mechanism-shape's, in `mechanisms.py`, launched by `hook.sh` (decision 1, the
user, 2026-10-26); a guard that cannot check lets the edit through with one line naming the
problem, while a session with no load recorded has nothing loaded and is refused (decision 2, the
user, 2026-10-26). The guard is a reinforcement held back: its ticket,
[01-0010.0125.0010 an-edit-waits-for-the-skill-that-keeps-its-file](../tickets/01-0010.0125.0010-an-edit-waits-for-the-skill-that-keeps-its-file.md),
is Blocked on its parent's trigger — the second reading of
[q-b4um7c](q-b4um7c-do-sessions-load-the-skill-their-act-needs-counted-from-the-hosts-transcripts-before-and-after-a-change.md),
showing sessions still acting without their skill (the user, 2026-11-25). The reading was taken
2026-12-30, the roles standing since 2026-12-25; whether the guard is built on it is the person's
decision.

Open, for its plan: where a load is written, the session rows being tracked in git; whether a
subagent's edit passes on its parent's load, a subagent not seeing its parent's skills; and how the
guard reaches the sessions running and the recipients when it lands.

Next: nothing until the trigger fires, then `/plan` on the ticket; whether the guard is built on the
second reading waits on the person at q-b4um7c do-sessions-load-the-skill-their-act-needs.

## Decisions

1. The guard is mechanism-shape's, in `mechanisms.py`, launched by the hooks' wrapper `hook.sh`,
   which is mechanism-shape's already; it reads the host's row from `HOSTS` in `questions.py`,
   which `mechanisms.py` imports already *(the user, 2026-10-26)*. Not: the store's hook in
   `questions.py`, which the architecture gives the window and registration alone. →
   [mechanism-shape's moments](../../.agents/mechanisms/mechanism-shape/mechanism-shape.md#moments),
   a `not yet` row bound here
2. A guard that cannot check — a declaration unreadable, no interpreter, the script failing —
   lets the edit through and puts one line naming the problem in the agent's context; a session
   with no load recorded is no failure but nothing loaded, and its edit is refused *(the user,
   2026-10-26)*. Not: refusing on a failure — a guard failing closed guards its own repair, every
   declared file refused until the person turns the hook off by hand, and it breaks the promise
   that no hook fails the host. → [hosts edge, Contract](../edge/hosts.md#contract)
