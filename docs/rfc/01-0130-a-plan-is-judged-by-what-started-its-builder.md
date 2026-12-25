# A plan is judged by what started its builder — implementation plan

- **record of** what it intends to become

**Authored:** 2026-12-25

Implements [01-0130 a-plan-is-judged-by-what-started-its-builder](../tickets/01-0130-a-plan-is-judged-by-what-started-its-builder.md).

## Governing decisions

[q-jmphl2](../questions/q-jmphl2-how-does-passes-py-learn-which-archetype-is-calling-and-in-what-form-does-it-read-that-archetypes.md) decision 1 and its accepted shape;
[q-p4sdnv](../questions/q-p4sdnv-what-is-an-agent-role-and-which-mechanism-keeps-roles.md) decisions 5 and 6: the
archetype alone holds settings, and kin trips the breaker at once in any archetype and is no setting.
[delivery](../../.agents/mechanisms/delivery/delivery.md): the breaker is a script's, since the agent in the
loop is the one it stops. The architecture says nothing of judges and gains nothing here.

| choice | the line it keeps |
|---|---|
| the variable is read in `passes.py`, by one function | "read by one function"; no shared module until a second script reads it |
| unset is `session`; set to anything but the three names, the empty string included, is refused, exit 1 | "Unset reads as a session with its operator; any other name is refused" |
| decision 6's values stand in `passes.py`; a row in `local.rules.md` stands over its own archetype's alone | "`passes.py` holds decision 6's values. A row … stands over them" |
| a row is `<name>: breaker=<n> · judge=<load-bearing or always>`, whole, n from 1 | the form as put to the person |
| a line that opens as a row — a word, a colon, then `breaker=` or `judge=` — and is not one, or names an archetype twice, refuses every call | "Any other name is refused"; a row passed over would be the decided value, unsaid |
| the values are printed with every answer, a refusal's too | "Every answer names the archetype it read and its values" |

## What each reading uses

The section does not say who made a pass, so there are two limits:

- **The next step** — may a judge start, may a pass be written, is a plan with no clear pass refused as
  tripped — is the caller's limit, over the passes since the person's last decision, whoever made them. A
  program's agent that takes up a plan with a session's blocking pass on it is stopped: the stop is a report,
  and errs to the person.
- **What stands in the record** — `check`, and the reading every call begins with — is the laxest limit the
  tree's archetypes have, so the answer does not turn on who asks. A pass a program made past its own limit
  by hand is therefore not found; the script refuses it at the call.

`--build` asks first whether the last line is a clear pass; only where it is not does a trip matter, and it
is said then as now. A plan with no line is refused under `judge=always` and answered as now under
`load-bearing`.

`check` reports a row that cannot be read as a problem of `local.rules.md`, with its line, and reads the
records at the decided limits.

## Stages

1. **The caller's values**, test first, in `test_passes.py`: the archetype by name, unset, empty and unknown;
   a row over one archetype and not another; each unreadable row refused with its line, and found by the
   check; the values in an answer and in a refusal.
2. **The two limits**: one blocking pass stops `program` and `schedule`, three `session`, kin all three; two
   blocking passes and a clear one built by `program`, and found sound by the check with the variable set to
   each name.
3. **`judge=always`**: `--build` with no pass, refused for `program` with the reason that no judge read it,
   let through for the other two; after `--clear`, let through for all three.
4. **The texts**: `/plan`'s two passages take the condition and the count from the script's answer and lose
   their straw dogs; the script's `--help` says the variable, the values, the row; delivery's doc says who
   sets the variable, whose the values are and what the script cannot see — a starter that did not say, and
   landed work of `judge=always` that had no judge.
5. **The trial**, before the skill's text lands: two fresh agents given `/plan`, the entry file and a small
   ticket with its plan in a scratch copy, one started with the variable; each says whether a judge reads the
   plan, and after one blocking pass whether another may start. Then a judge who built none of it reads the
   landed work.

## Limits

An agent can write the variable in its own command; what a host refuses of an agent is q-p4sdnv's. Lowering a
row's limit below a live record's passes makes the check report that record until a decision follows it.
