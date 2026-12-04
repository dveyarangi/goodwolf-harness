---
name: improve-comments
description: Use when writing or reviewing comments and docstrings in code.
---

Mechanism: practice


# Comment Guide for LLM-Generated Code

## Core Rule

Comments should explain **intent, constraints, and danger** — what the code cannot say by itself, for the maintainer who understands the language but does not yet understand the context. They should not translate code into English.

If the code can be clarified directly — a clearer name, a smaller function, a stronger type, a better boundary — improve the code instead of adding a comment.

If architecture entry/decision/description already exists, point to the docs instead of elaborating on it.

## Public API Comments

Say what the caller may assume, what it must provide, what errors mean, and what is intentionally not guaranteed.

## TODO Comments

Always mark the temporary code, that will be dissolved/changed by some future work, with a comment line beginning `TODO`. Where an open question's answer will change it, the TODO names that question first, its slug beside its id: `# TODO q-N <slug>: <what replaces this>`.

Other than that, TODO should name a concrete missing action.

Bad:
```python
# TODO: clean this horrible mess later
```

Good:
```python
# TODO: split provider normalization from HTTP retry policy.
```

## # @hotpath
Hotpath comment `# @hotpath` may appear at method or code block.
It means that this is important root flow of the program and deserves better comments inside. Do not delete comments inside hotpath blocks, but you can finetune or trim them when overexplaining.

Elsewhere, avoid dense line-by-line comments.

## Final Checklist

Keep a comment only if it explains intent, constraint, or danger the code cannot express, will still be true after small implementation changes, and is more useful than improving the code itself. If not, remove it — inside a hotpath block, trim it instead.
