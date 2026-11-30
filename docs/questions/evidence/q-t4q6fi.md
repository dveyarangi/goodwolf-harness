# Evidence of q-t4q6fi

- **record of** what happened

## The case, 2026-10-14

The harness skill prescribes `python <target>/.agents/scripts/gw/harness.py <target> --update`:
the tree's own copy. A recipient at `06a2afd` (meteoscape) updating to `8208fba` was refused by
that copy: its check did not know `docs/questions/sessions.d/`, a kind of record a later ref
brought. The agent ran the incoming ref's script from a clone instead, and the update arrived.

An older script cannot know what a newer ref ships or needs, so a tree's own copy can refuse any
update that brings a new kind of record. Three shapes are open:

- the skill names a fresh clone at the incoming ref as what runs `--update`;
- the tree's copy resolves the ref, then hands the run to the incoming ref's script;
- both: the hand-off, and the skill's line for trees whose copy predates it.

Trees already installed read their own copy of the skill, so neither shape reaches a tree before
its next update; the first update past it still needs the clone.
