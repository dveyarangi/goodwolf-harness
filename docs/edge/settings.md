# Edge — Settings

- **Status:** Normative (tentative)

## Contract

A **setting** is a knob a mechanism declares — its name, its values, its default, who may set
it — and a project sets in its local file; a rule of any installed mechanism may be installed only
while a setting holds a value, so a tree carries the method's text its settings call for and no
more ([the format shelf](../../.agents/skills/mechanism/MECHANISM-FORMAT.md), *The rules file*;
[architecture](../architecture.md), *Installed blocks*). The agent is the interface to a tree's
settings, never the file ([product](../product.md), G3).

**Promised to whoever configures a tree:**

- every setting the tree has — its values, its default, the tree's value, who may set it, which
  mechanism declares it — in one table, rendered on request by
  `inject_rules.py --settings` and shown by the agent when a setting is changed or the harness's
  set-up is asked about; the table is never committed;
- a change by one call, `inject_rules.py --set <setting>=<value>`, which refuses before writing —
  an unknown name or value, a local file the row would not be read back from, and what the run
  would refuse of the settings as the change leaves them, another row's or a condition's — then
  writes the local file's row, runs the installer and reports what the tree now carries;
- a setting the local file leaves unset standing at its default;
- a hand edit of the local file, allowed and rare, brought to match by the next session before its
  first reply, which says so.

**Required of a setting:** declared once, by the mechanism it belongs to, in its rules file;
set only in the project's local file; its `set by` a rung of a ladder, read by the dial as every
decision is, or the person — **⚠ pending — [01-0010.0125 the-host-blocks-what-a-rule-forbids](../tickets/01-0010.0125-the-host-blocks-what-a-rule-forbids.md)**: the host refuses an agent's change of a
person's setting as it refuses a dial edit<straw-dog question="q-bsd3ga">; until then the
rule stands in the agent's hands</straw-dog>.

## Invariants

- A rule conditioned on a setting is installed while the tree's value satisfies it and absent
  otherwise, and a changed value moves it both ways without `--overwrite` — *validated by:*
  `.agents/scripts/gw/test/test_inject_rules.py`, the settings cases
- A condition or a local value naming an undeclared setting or value is refused and writes
  nothing — the run before its first source, a change by `--set` before its row — the refusal
  opening with the source it is mended in, and a block out of step with the settings is a
  diagnostic of the check — *validated by:* `.agents/scripts/gw/test/test_inject_rules.py`
- A value the local file sets is in force whatever its rule sections hold — none yet, or one
  that refuses — and a values table that cannot be read refuses every run before anything is
  written, said under the settings table and by the check — *validated by:*
  `.agents/scripts/gw/test/test_inject_rules.py`, the settings cases
- The settings table is rendered on request and never committed — *validated by:*
  `.agents/scripts/gw/test/test_inject_rules.py`, the `--settings` case
- A tree whose installed blocks are out of step with its rules files and settings is told so at a
  session's start — *validated by:* `.agents/scripts/gw/test/test_harness.py`, the wrapper's
  notice case

## Concerns

- [q-ggpx2r what-does-the-practice-mechanism-own](../questions/q-ggpx2r-what-does-the-practice-mechanism-own.md)
  — the dial as a setting waits on the ladder mechanisms' declaring it; until then the dial is
  set as L2 — the dials — and not through the table.
- [q-pbm36t where-does-whoever-sets-up-or-reads-a-tree-see-everything-a-project-may-set-or-answer-of-its-harness](../questions/q-pbm36t-where-does-whoever-sets-up-or-reads-a-tree-see-everything-a-project-may-set-or-answer-of-its-harness.md)
  — the values an archetype holds, how many blocking passes trip the breaker and when a judge is
  needed, are settings the table does not show yet; the promise of every setting stands and the
  table is to show them (the user, 2026-12-27).

## Roadmap

- The dial's two rows in the table, once a ladder's mechanism declares them —
  [q-ggpx2r what-does-the-practice-mechanism-own](../questions/q-ggpx2r-what-does-the-practice-mechanism-own.md),
  deferred from [01-0010.0220 a-tree-carries-the-methods-text-its-settings-call-for](../tickets/done/01-0010.0220-a-tree-carries-the-methods-text-its-settings-call-for.md).
- The host refusing an agent's change of a person's setting —
  [01-0010.0125 the-host-blocks-what-a-rule-forbids](../tickets/01-0010.0125-the-host-blocks-what-a-rule-forbids.md).
