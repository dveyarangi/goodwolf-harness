# q-a2mmjn What does /review-architecture own?

- **record of** what it intends to become
- **part of** q-gbt7cy
- **state** open
- **rung** self-improvement: a rule
- **opened** 2026-10-10T01:53:36Z
- **struck** 0, last 2026-10-04T07:23Z

## Where it stands

`/review-architecture` does one thing today — it finds module-deepening opportunities that raise
testability — and no mechanism owns it: its first line is `Mechanism: not yet`, a straw dog on this
question. The question is what it owns.

Agreed: it stays, for the harness's arrival in a project that already exists — to take its
architecture apart, bring it to the chosen form and fill its holes *(the user, 2026-11-16, decision
1)*; that answer closed
[q-kudh3t](q-kudh3t-does-review-architecture-survive-as-a-skill-beside-impact-and-tdd.md).

Proposed by the practice's session the same day, not decided: the rest of the list the person asked
to be completed, written under decision 1 — map the code's modules, boundaries, data ownership and
flows; tell load-bearing from local; lift a decision found only in code into the architecture or an
ADR; find where documents and code disagree; name each hole as an open question; draw terms into
the glossary; find the seams tests can stand on; offer deepening as refactor tickets; run again as
the project grows. It meets the install at
[01-0010.0175 arrival-describes-what-it-finds](../tickets/01-0010.0175-arrival-describes-what-it-finds.md), Planned, which draws an
architecture skeleton from a tree's code.

Open: which of the list it owns, and so which mechanism owns it; and its own text names `/plan` and
`/ticket` and links `/tdd`'s shelves against R8, left until the skill is reshaped here (evidence:
*R8 met, 2026-11-18*).

Next: the list put to the person, whose decision it waits on.

## Decisions

1. **`/review-architecture` stays, for the harness's arrival in a project that already exists** —
   the user, 2026-11-16, of a proposal to retire it as never used: "все же думаю когда нибудь он
   нам понадобится - при установке харнесс в существующие проекты, чтобы разобрать архитектуру,
   привести ее к выбранному виду, дополнить дыры итд (дополни список сам)". Today it does one
   thing of that list, deepening modules for testability.

The rest of the list, proposed by the practice session the same day, not decided: map the
modules, boundaries, data ownership and flows as the code has them; tell the load-bearing from
the local by the entry file's counter-test; lift a load-bearing decision found only in code into
the architecture or an ADR, in the form the project chose; find where the existing documents and
the code disagree; name each hole as an open question rather than guessing it; draw the domain's
terms from the code's names into the glossary; find the seams tests can stand on and what the
verification set leaves unchecked; offer deepening as refactor tickets; run again as the project
grows. Where it meets the install is
[01-0010.0175 arrival-describes-what-it-finds](../tickets/01-0010.0175-arrival-describes-what-it-finds.md), whose outcome draws an
architecture skeleton from a tree's code.

Evidence: [q-a2mmjn](evidence/q-a2mmjn.md)
