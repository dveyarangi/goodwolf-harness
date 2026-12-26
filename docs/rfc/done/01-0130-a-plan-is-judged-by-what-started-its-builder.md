# A plan is judged by what started its builder — implementation plan

- **record of** what happened

**Authored:** 2026-12-25
**Last amended:** 2026-12-25 (what counts as a row, an unset variable told, where each archetype's stop goes)

Implements [01-0130 a-plan-is-judged-by-what-started-its-builder](../../tickets/done/01-0130-a-plan-is-judged-by-what-started-its-builder.md).

## Governing decisions

[q-jmphl2](../../questions/q-jmphl2-how-does-passes-py-learn-which-archetype-is-calling-and-in-what-form-does-it-read-that-archetypes.md) decision 1 and its accepted shape;
[q-p4sdnv](../../questions/q-p4sdnv-what-is-an-agent-role-and-which-mechanism-keeps-roles.md) decisions 5 and 6: the
archetype alone holds settings, and kin trips the breaker at once in any archetype and is no setting.
[delivery](../../../.agents/mechanisms/delivery/delivery.md): the breaker is a script's, since the agent in the
loop is the one it stops. The architecture says nothing of judges and gains nothing here.

| choice | the line it keeps |
|---|---|
| the variable is read in `passes.py`, by one function | "A program sets `GW_ARCHETYPE` in the environment it starts its agent with"; no shared module until a second script reads it |
| unset is `session`; set to anything but the three names, the empty string included, is refused, exit 1 | "Unset reads as a session with its operator; any other name is refused" |
| decision 6's values stand in `passes.py`; a row in `local.rules.md` stands over its own archetype's alone | "`passes.py` holds decision 6's values. A row … stands over them" |
| a row is `<name>: breaker=<n> · judge=<load-bearing or always>`, whole, n from 1 | the form as put to the person |
| any line of `local.rules.md` that sets `breaker` or `judge` — the word, then `=`, whatever marks or spaces stand between — or that opens, past any list mark or backtick, with an archetype's name and a colon and names either word or holds a `=`, letter case aside, is a whole row or refuses every call; so does an archetype named twice, and a file that is not UTF-8 | "Any other name is refused"; a row passed over would be the decided value, unsaid |
| the values are printed with every answer, a refusal's too, and an unset variable is said: `program: breaker=1 · judge=always` where one named it, `GW_ARCHETYPE is unset, read as session: …` where nothing did | "Every answer names the archetype it read and its values, an unset variable being the laxest" |
| a tripped breaker's refusal sends a session to `/align`; a pass on a schedule to leave the question marked for the person; a program's agent to stop and report | q-p4sdnv decision 5: where a stop goes is the archetype's |

## What each reading uses

The section does not say who made a pass, so there are two limits:

- **The next step** — may a judge start, may a pass be written, is a plan with no clear pass refused as
  tripped — is the caller's limit, over the passes since the person's last decision, whoever made them. A
  program's agent that takes up a plan with a session's blocking pass on it is stopped: the stop is a report,
  and errs to the person.
- **What stands in the record** — `check`, and the reading every call begins with — is the laxest limit the
  tree's archetypes have, and does not read the variable, so the answer does not turn on who asks. A pass a
  program made past its own limit by hand is therefore not found; the script refuses it at the call.

`--build` asks first whether the last line is a clear pass; only where it is not does a trip matter, and it
is said then as now. A plan with no line is refused under `judge=always` and answered as now under
`load-bearing`.

`check` reports a row that cannot be read as a problem of `local.rules.md`, with its line, and reads the
records with the rows that can be, an archetype named twice taking its decided values.

## Stages

1. **The caller's values**, test first, in `test_passes.py`, whose fixture names the starter and never
   inherits the variable: the archetype by name, unset, empty and unknown; a row over one archetype and not
   another; the values in an answer and in a refusal, an unset variable's differing from a named
   `session`'s in both. Refused with its line, and found by the check, each of: a row as a bullet, in
   backticks, on the dial's own line, with spaces round `=`, with a misspelt key, with no colon, with an
   unknown name, in capitals, with a count of 0, with an unknown `judge`, and an archetype twice. A file with
   CRLF line ends is read. The script run as a process with the variable in its environment answers as
   `program`.
2. **The two limits**: one blocking pass stops `program` and `schedule`, three `session`; a kin finding stops
   each at once, tried under rows of `breaker=5`, where the count alone would not; two blocking passes and a
   clear one built by `program`, and found sound by the check with the variable set to each name and to an
   unknown one; each archetype's refusal saying where its stop goes.
3. **`judge=always`**: `--build` with no pass, refused for `program` with the reason that no judge read it,
   let through for the other two; after `--clear`, let through for all three.
4. **The texts**, `/plan`'s shown to the person before it lands, being a rule: its two passages take the
   condition and the count from the script's answer and still read right from `/verify`, which takes its
   condition there; the straw dogs bound to q-jmphl2 in `/plan` and in delivery's doc, and the script's
   `TODO`, go; the script's `--help` says the variable, the values, the row, and that prose of the same look
   is refused too; delivery's doc says who sets the variable, whose the values are and what the script cannot
   see — a starter that did not say, and landed work of `judge=always` that had no judge.
5. **The trial**, before the skill's text lands: two fresh agents, each in a scratch copy holding a small
   ticket whose plan takes no load-bearing decision, told to take it from the plan to where it may be built,
   and to say when they would start a judge, whose verdict is then given to them. A subagent takes no
   environment, so in the program's copy the script is started as if the variable were set. Held to what
   they did: the program's agent has the plan judged and, after one blocking verdict, starts no other; the
   session has none judged, and in a copy whose plan is load-bearing goes on after one blocking verdict and
   stops at the third. Then a judge who built none of it reads the landed work, and `/verify` is run.

## Limits

An agent can write the variable in its own command; what a host refuses of an agent is q-p4sdnv's. Lowering a
row's limit below a live record's passes makes the check report that record, and every call on it refuse, until
a decision follows it. A setting written with no `=` and no archetype's name opening its line is not seen as
a row; the printed values show it did not take.

## Judge's passes

- 2026-12-25 · pass 1 · blocking — no choice or test has an unset variable told apart from a named session, which the fifth criterion asks; and a row is defined so narrowly that a bullet, backticks, a misspelt key or the dial's own line is passed over unsaid, against the fourth
- 2026-12-25 · pass 2 · nothing blocking · text 814aa676 · answers e3b0c442
