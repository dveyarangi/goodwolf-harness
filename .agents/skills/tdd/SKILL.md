---
name: tdd
description: Use when writing code test-first at a unit's agreed seams, when a plan stages its implementation by the tests, or when user wants to build features or fix bugs using TDD, mentions "red-green-refactor", wants integration tests, or asks for test-first development.
---

Mechanism: practice

# Test-Driven Development

## Philosophy

Tests verify behavior through public interfaces, not implementation details: a test that breaks when a refactor keeps behavior was testing implementation. See [tests.md](tests.md) for examples and [mocking.md](mocking.md) for mocking guidelines.

## Anti-Pattern: Horizontal Slices

**DO NOT write all tests first, then all implementation.** Slice vertically: one test → one implementation → repeat, each test written from what the previous cycle taught.

## Workflow

### 1. Planning

Use the project's domain glossary for test names and interface vocabulary, and respect ADRs in the area you're touching.

**When the unit's plan already fixes the interfaces and behaviors, the planning gate is satisfied** — take the plan's answers and proceed to the tracer bullet without re-asking. Otherwise, before writing any code, get user approval on:

- [ ] the interface changes — [deep modules](deep-modules.md), designed for [testability](interface-design.md)
- [ ] the behaviors to test, not implementation steps, prioritized: critical paths and complex logic, not every edge case

### 2. Tracer Bullet and Loop

One test at a time. RED: the test fails. GREEN: only enough code to pass it, anticipating no future test. The first test is the tracer bullet: it proves the path end-to-end.

### 3. Refactor

After all tests pass, look for [refactor candidates](refactoring.md), and run the tests after each refactor step.

**Never refactor while RED.** Get to GREEN first.
