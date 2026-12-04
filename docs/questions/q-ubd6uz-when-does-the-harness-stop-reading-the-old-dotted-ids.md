# q-ubd6uz When does the harness stop reading the old dotted ids?

- **record of** what it intends to become
- **part of** q-7ebz2f
- **state** open
- **rung** development: load-bearing, self-improvement: the method
- **opened** 2026-11-15T18:18:28Z
- **struck** 0, last 2026-11-15T18:18Z

## Where it stands

Core still reads a question's old dotted id beside its six-character one, kept while a tree of the
person's might hold the dotted form, since `migrate_ids.py` reads another tree's store through the store's
own reader. The `TODO`s bound here, in `questions.py`, `tickets.py`, `mechanisms.py`,
`docs_corpus.py` and `migrate_ids.py`, mark what leaves.

**Agreed.** This is stage 6 of
[01-0010.0250.0100 a-questions-id-never-changes](../tickets/done/01-0010.0250.0100-a-questions-id-never-changes.md),
set apart so that ticket closed without waiting on every tree *(the user, 2026-11-15: "давай не
будем ждать остальных, продолжаем работу")*. It closes when the waiting trees have run the
migration, or the person lets them go, and the dotted half of the id pattern, its `TODO`s and the
reading of `docs/questions/done/` have left. The table of former ids stays for good.

**Where the trees stand**: every tree that was to migrate has. This tree and six others had by
the evidence's *Where the trees stand, 2026-11-16*; the two then waiting have since — DriftSense's
`agents` tree at e2ebea3, 2026-11-25, and frost_map at ad182f9, 2026-12-01, which leaves it no
dotted id and no `done/` folder; the rest are not migrated, by the person's word.

**What leaving must keep** (evidence: *What stage 6 must keep in mind*): `at` answers an old id with
its new one only after the id pattern accepts it, so the lookup moves ahead of the pattern in
`_question_id` and in `--hold` and `--take`; the dotted half has no closing lookahead, and the
all-digit test comes in when it leaves.

Next: stage 6 is unblocked and is the agent's work — the dotted half of the id pattern, its
`TODO`s and the reading of `docs/questions/done/` leave, keeping what is above; nothing waits on
the person.

Evidence: [q-ubd6uz](evidence/q-ubd6uz.md)
