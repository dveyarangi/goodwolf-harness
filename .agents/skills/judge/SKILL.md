---
name: judge
description: >-
  Use to tell whether work needs a judge, and to start one.
---

<straw-dog question="q-7rmmpw">Mechanism: not yet</straw-dog>

## Who needs a judge

Set by what started the agent; `passes.py` prints the setting in force, and the project's local
rules may change it.

- `judge=load-bearing` — a session with its operator, a pass on a schedule: work that takes a
  load-bearing decision or could break one, by the entry file's test on what the work decides,
  never by its question's rung.
- `judge=always` — a program's agent: all its work.

Other work closes unjudged.

<straw-dog question="q-7rmmpw">
## When the person judges

`look`, the project's setting, says who judges work that changes what the person can look at
themselves — a screen, a page, a picture — whether or not the rules above ask a judge for it. Unset,
it is `judge`; `inject_rules.py --settings` prints the value in force. The person's word moves it for
the work at hand; a word that only asks to look is `first`.

- `look=judge` — a judge where the rules above ask one; `look` adds nobody.
- `look=after` — a judge, due by the rules above or not, then the person: show them what it looked at and its verdict, and wait for theirs, which overturns it.
- `look=first` — the person: open the thing to them, start no judge of what they can see, and wait; their verdict closes the work.

A load-bearing decision in the same work keeps its judge.
</straw-dog>

## Starting one

- The judge is a subagent you start.
- Give it what is to be judged and where its evidence stands, never your conclusion.
- A rule's behaviour is tried on a fresh subagent that reads only what a session would.

Close on the verdict.
