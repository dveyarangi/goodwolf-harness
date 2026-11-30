# Evidence of q-7kimiz

- **record of** what happened

## As it stood before the form — 2026-10-25

Asked by the user, 2026-10-26: what would it cost to keep copies of core's scripts in JavaScript,
side by side, so that whoever installs under Node need not install Python? A proposed answer to
objection 20 of [meeting-run4-objections](../../research/meeting-run4-objections.md), *Python and uv
in a TypeScript repository*, not yet decided in its parent.

**What a copy would copy, 2026-10-26.** Twelve scripts under `.agents/scripts/gw/`, 10,242
lines, the standard library alone; 11,437 lines of tests in seventeen files, which call the
scripts' functions in-process and so would not test a copy. Every rule and skill names its call as
`<script>.py`; `hook.sh` runs the interpreter `harness.py --links` recorded.
