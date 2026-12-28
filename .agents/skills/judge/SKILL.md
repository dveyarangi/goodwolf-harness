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

## Starting one

- The judge is a subagent you start.
- Give it what is to be judged and where its evidence stands, never your conclusion.
- A rule's behaviour is tried on a fresh subagent that reads only what a session would.

Close on the verdict.
