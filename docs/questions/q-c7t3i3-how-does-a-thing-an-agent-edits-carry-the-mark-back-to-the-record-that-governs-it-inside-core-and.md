# q-c7t3i3 How does a thing an agent edits carry the mark back to the record that governs it, inside core and instance?

- **record of** what happened
- **part of** q-7ld3wt
- **state** closed:decided
- **owner** [01-0011.0110.0050 an-agentic-thing-carries-its-mark-back](../tickets/done/01-0011.0110.0050-an-agentic-thing-carries-its-mark-back.md)
- **answer** [A part's claim](../../.agents/skills/mechanism/MECHANISM-FORMAT.md#a-parts-claim) for core, by [01-0011.0110.0050 an-agentic-thing-carries-its-mark-back](../tickets/done/01-0011.0110.0050-an-agentic-thing-carries-its-mark-back.md); [/implement](../../.agents/skills/implement/SKILL.md) for a project's code, by [01-0011.0110.0055 a-projects-code-names-what-governs-it](../tickets/done/01-0011.0110.0055-a-projects-code-names-what-governs-it.md) — the user, 2026-10-12/13
- **realizes** A32 "An edited thing carries its mark back"
- **lean** 2026-10-12: the core half landed by 01-0011.0110.0050 — every skill, script, test and hook a mechanism owns names it, held both ways; the project-code half is q-rlms4p, 01-0011.0110.0055's, its align next
- **opened** 2026-10-08T05:36:36Z
- **struck** 2, last 2026-10-13T08:39Z

## Decisions

1. **The mark back is the `Mechanism:` line** *(the user, 2026-10-11)*: every file a mechanism
   declares as its part — a skill, a script, a test, a hook — opens with `Mechanism: <slug>`, in a
   skill as its first body line where an unclaimed one already says `Mechanism: not yet`, in code
   as the first line of its module docstring or header comment; the slug resolves to the
   mechanism's doc by the format's directory rule, so core never names a path under `docs/`. A
   file whose format holds no comment carries none; a record carries `record of`, an installed
   block its owner, a straw dog its binding, and what a script writes carries nothing.
   `mechanisms.py` holds the line equal to the parts table. Stated in the mechanism format, its
   *A skill's claim* becoming *A part's claim*. → [A part's claim](../../.agents/skills/mechanism/MECHANISM-FORMAT.md#a-parts-claim),
   landed by 01-0011.0110.0050.
2. **No text names the three existing marks as one** *(the user, 2026-10-11)*: the installed
   block's owner and the straw dog's binding already work and are checked, and a paragraph naming
   them together gives a reader nothing to act on; 01-0011.0110.0050's first criterion is
   rewritten to the line and its check. → [A part's claim](../../.agents/skills/mechanism/MECHANISM-FORMAT.md#a-parts-claim),
   which names the other marks only as what the line is not, landed by 01-0011.0110.0050.
3. **A project's own code is a slice of its own** *(the user, 2026-10-11)*: first agreed as
   deferred on the agent's premise that no second shape exists, which looked at this tree alone;
   the user pointed at the recipients — eight on this machine hold their own code under their own
   architecture, almost none of it naming what governs it. Its record names a section of an
   architecture or an ADR, not a mechanism, so its form and check differ; tried first on
   frost_map, under q-rlms4p, which supersedes the deferral → [/implement](../../.agents/skills/implement/SKILL.md),
   landed by 01-0011.0110.0055.
