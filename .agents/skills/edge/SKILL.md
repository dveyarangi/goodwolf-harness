---
name: edge
description: Maintain Edge records — one per edge where the system meets those who consume it or extend it. Use when establishing or populating an Edge record; when adding an extension such as a host, or re-checking one after it changes; when checking changes or code against an edge; or when deriving consumer- or extender-facing text from a record.
---

Mechanism: edge

# Edge records

The shape of a record and of an extension's conformance, the statuses and the words of a result are
[EDGE-FORMAT.md](./EDGE-FORMAT.md)'s: read it before writing either.

## Goals

1. **Establish** — create an edge's record, or populate it from the existing docs, tests and
   code. Start `Status: Stub`; a record graduates to `Normative` only when every stated invariant
   either names a passing validator or is consciously dropped.
2. **Extend** — attach a new extension, such as a host. Build its integration in its own home —
   code and configuration, never the record — to the record's `Contract`; pass each of the
   record's `Extending` checks in a live session; then write its conformance section in the
   extension's own document.
   A check nobody watched is never `observed`: it is `documented`, with its source, or
   `unobserved`. Pass the checks again for an extension that changed upstream or whose integration
   moved, rewriting only the results they touch.
3. **Monitor** — when asked, check recent changes (a diff, a branch) against the affected records.
   A change that alters a promise is a finding until a decision changes the promise: name it
   **breaking or compatible** and align with the user before the record is touched.
4. **Validate** — once `edges.py --check` holds the record's form, audit the code, tests, docs and
   derived text against it: a named validator must still assert its promise, and a derivation
   claiming what the record does not means the record is behind. Report a contradiction with its
   evidence (test, code path, doc line), never silently fixing either side — which side is wrong
   is the user's call.
5. **Derive** — produce or refresh text for a consumer or an extender — tool descriptions, public
   API docs, an install guide — as a subset of the record, never the other way around.
