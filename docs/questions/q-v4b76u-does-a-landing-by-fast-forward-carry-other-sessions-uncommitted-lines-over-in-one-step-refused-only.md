# q-v4b76u Does a landing by fast-forward carry other sessions' uncommitted lines over in one step, refused only where a line of theirs is one it changes?

- **record of** what it intends to become
- **part of** q-qlox7i
- **state** open
- **rung** development: load-bearing, self-improvement: the method
- **lean** 2026-11-29: a recipient's clause, sent up as its person asked; nothing decided - no branch is landed by merge in this tree yet
- **opened** 2026-11-28T22:18:12Z
- **struck** 0, last 2026-11-28T22:18Z

Sent up by the orchestrator of game-delta, 2026-11-29, as a clause that tree landed for itself
and its person asked to be passed to core. The person's words stand here as that session gave
them, said to that tree's merging session and not read at their source: «да, и пусть это тоже
ядру передаст».

**What is proposed.** A branch lands on the shared tree by `git merge --ff-only --autostash`:
the other sessions' uncommitted lines are set aside and put back in the one command. Before it,
the overlap is checked by lines, not by files, and the landing is refused only where a line of
theirs is one the landing changes.

**Why, there.** Git refuses a fast-forward over any file that holds an uncommitted change, so one
session's single line in a file the branch touches stopped the landing, and each such stop cost a
round of messages between sessions.

**The sender's cautions.** The lines come back without their place in the index, so what a shared
index held staged returns unstaged. A putting-back that does not come back clean leaves those
lines in the stash, out of the tree, until restored; the check by lines is what keeps that from
happening. A host's own instruction to its agent never to stash does not speak of this form.

**What bears on it here.**

- It is core's work, though this tree lands nothing by merge: the person, 2026-11-29, "бро,
  серьезно? оно же пользуется нами" and "и это механизм появившийся из наших попыток сделать
  мультиагентную работу".
- It moves another session's uncommitted lines. The session mechanism's rule of a commit and the
  maintain mechanism's rule of drift both leave such lines to the session that wrote them.
- The parent question holds the three beside it: a change to a shared file committed in the turn
  that made it, under which fewer uncommitted lines would stand in a landing's way; one test
  run at a time; and a commit refused where it adds or removes a line none of its session's
  calls did, the gate that knows whose lines are whose.

Nothing is decided and nothing built in core.
