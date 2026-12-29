# ticket — tracks a unit of work as a record with an outcome and observable criteria, from mint to close

- **instruction** `.agents/skills/ticket/SKILL.md` — the act: sizing, slicing, impacting the split, presenting the breakdown, minting
- **state** installed
- **record of** what must always hold
- **owner** core

## How it works

A ticket is a tracked unit of agreed work: an outcome, observable criteria and the work, held as
one file whose shape is the format shelf's and whose state is a folder. The skill says how work is
sized and sliced into tickets and how a breakdown is approved; the shelf says what a ticket is —
the contract any board must state, and as a file its name, its header, the sections it admits,
what finishes it and what removes it; the mover closes a finished ticket with its RFC, turns the mark of both to
`what happened` and repairs every citation that pointed at them; the maintainer holds every live ticket to the shelf's shape.

**Paired close is a behavior of this mechanism and `/maintain` is its actor.** The duty that a
finished ticket moves is a rule of this mechanism's rules file and reaches `/maintain` as an
installed block; `/maintain` is not a part of this mechanism, it is the target the duty is
installed into. Three other skills act on a ticket rule in their own work and receive it the same
way: `/plan` names an RFC by its ticket, `/align` rewrites the ticket in place to what its landed
decisions make true, and `/ticket` reads the live tickets from the list before a ticket is
minted.

**A ticket holds what is actual for the work** *(the user, 2026-09-08; 2026-10-11)*. It is minted
from the body of the question it answers once the work's form is seen and its `Where it stands` accepted, and keeps the work and its
criteria. A decision lands where it is made, by the questions mechanism's rule; the question's
body holds what has nowhere to land yet, and the session record the align.

<straw-dog question="q-huss2x">
**The seam between the record and delivery.** What is generic in a unit of work — an outcome,
observable criteria, slicing with dependencies, the impact of a split, the question it answers, its
states from minted to closed, evidence at close — is this mechanism's. What is
the ring's — the paired RFC, the ring's step names, Type HITL or AFK, and the names *ticket* and
*RFC* — stands here on one specimen and moves to the delivery mechanism when a second method
manifests a unit of its own *(the user, 2026-10-20; delivery its home, 2026-11-16)*.
</straw-dog>

It is **installed**. A tree without it tracks work some other way; the parts table below is what
an installer adds and an uninstaller removes.

**Who decided each rule.** The skill and the shelf carry their rules with no attribution; this doc
carries it. A rule with a name and date is that person's to amend, through `/align`.

| rule | decided by |
|---|---|
| P1 — finished is every box checked, the verification box included | the user, 2026-09-06 |
| P2, P3 — the pair closes in one invocation; the header is the maintainer's | the install RFC of 2026-09-06, which specified the mover |
| P5 — the records are checked by `tickets.py` | the user, 2026-09-08, owed to `/maintain`'s M1 (what an inceptor hands /maintain) |
| P6 — an RFC is named by its ticket | the user, 2026-09-08 |
| P7 — the ticket is rewritten to what landed | the user, 2026-09-08; narrowed 2026-10-11, the landing the questions mechanism's Q6 (a decision lands as it is made) |
| P9 — a ticket is named by a link carrying its slug, or by a slug and its state | the user, 2026-09-21; the slug in the link text, 2026-09-26; each reply on its own, 2026-10-10; every mention a link, 2026-10-12; the slug in every mention, 2026-12-04 |
| P10 — an align opens with what its work is | the user, 2026-09-27; its work, ticket or not, 2026-10-11 |
| P11 — the question's entry and the ticket are swept when the align ends | `/align`'s own text, moved here 2026-09-29; the body, the user, 2026-10-11; the entry alone, the evidence never rewritten, 2026-12-02 |
| P12 — the live tickets are read from the list | the user, 2026-10-10; before minting alone, the written queue withdrawn, 2026-10-25 |
| the record's shape — one header form, `Type` required, `Kind` gone, `Outcome` one sentence | the user, 2026-09-08 |
| the contract; `Minted` required and the shape read from it; the named sections alone, the stage and the narrative gone | the user, 2026-10-11; `Parent scope addressed` gone, four left, 2026-10-15; `Judge's passes` where a judge read the landed work, 2026-12-15 |
| the status vocabulary, numbering and one basename per work item | with the selected skills, 2026-09-06 |
| check-only, and nothing retires this | the user, 2026-09-08 |
| the shelf's *Out of scope* — a criterion the person sets aside leaves the list for it, with who, when and what it leaves unconfirmed | the user, 2026-11-16 |
| the shelf's *Depends on* — only what the work will use and does not exist yet, named as the thing it brings | the user, 2026-11-16 |
| the skill's impact of a split and a promoted question's argument go to the question's evidence | q-rslc3e (how a question's body keeps serving whoever takes it up) decision 1 (its evidence stands in a file beside its entry), the user, 2026-11-25; carried into the skill 2026-12-02 |

## Moments

| moment | instructed by | kind, and why |
|---|---|---|
| deciding a chunk is ticket-sized, or needs `/align` first | `.agents/skills/ticket/SKILL.md` | |
| decomposing a parent into slices, and impacting the split | `.agents/skills/ticket/SKILL.md` | |
| presenting the breakdown for approval at or above the dial | `.agents/skills/ticket/SKILL.md` | |
| numbering, naming and placing a ticket | `.agents/skills/ticket/TICKET-FORMAT.md` | |
| writing a ticket to the shape its `Minted` day requires | `.agents/skills/ticket/TICKET-FORMAT.md` | |
| flipping a status | `.agents/skills/ticket/TICKET-FORMAT.md` | |
| rewriting a ticket to what an align landed | `.agents/skills/align/SKILL.md` | |
| opening an align by saying what its work is | `.agents/skills/align/SKILL.md` | |
| sweeping the question's entry and the ticket when an align ends | `.agents/skills/align/SKILL.md` | |
| naming an RFC for a ticket | `.agents/skills/plan/SKILL.md` | |
| deciding a ticket is finished | `.agents/skills/maintain/SKILL.md` | |
| closing a finished ticket with its RFC | `.agents/skills/maintain/SKILL.md` | |
| turning the closed pair's marks and repairing the citations a close breaks | `.agents/scripts/gw/move_doc.py` | |
| checking live records against the shape | `.agents/scripts/gw/tickets.py` | |
| listing the live tickets | `.agents/scripts/gw/tickets.py` | |
| promoting an open question of the store into a ticket | `.agents/skills/ticket/SKILL.md` | |
| verifying a ticket's criteria against landed work | — | elsewhere — landing-time agreement is verification, `.agents/skills/verify/SKILL.md` |
| writing an RFC's contents | — | elsewhere — what an RFC holds is planning's, `.agents/skills/plan/SKILL.md` |
| installing this mechanism into a tree, with the rest of core | `.agents/scripts/gw/harness.py` | |
| removing this mechanism from a tree | — | <straw-dog question="q-qzeuf3">not yet</straw-dog> |
| reading how a ticket reached its decisions | — | unowned by design — the durable home carries the decision with its provenance and the session record the align; looking it up needs no rule |

## Install adds, uninstall removes

| part | where |
|---|---|
| instruction file | `.agents/skills/ticket/SKILL.md` |
| format shelf | `.agents/skills/ticket/TICKET-FORMAT.md` |
| this doc | `.agents/mechanisms/ticket/ticket.md` |
| its rules file | `.agents/mechanisms/ticket/ticket.rules.md` |
| the mover | `.agents/scripts/gw/move_doc.py` |
| the mover's tests | `.agents/scripts/gw/test/test_paired_close.py` |
| the mover's tests | `.agents/scripts/gw/test/test_refusals.py` |
| the mover's tests | `.agents/scripts/gw/test/test_citations.py` |
| the mover's tests | `.agents/scripts/gw/test/test_command_line.py` |
| the mover's tests | `.agents/scripts/gw/test/test_failure_contract.py` |
| the maintainer | `.agents/scripts/gw/tickets.py` |
| the maintainer's tests | `.agents/scripts/gw/test/test_tickets.py` |

## Relies on, and does not own

| part | where | owner |
|---|---|---|
| citation reader | `.agents/scripts/gw/docs_corpus.py` | `mechanism-shape`, the one that cannot leave |
| test harness | `.agents/scripts/gw/test/repository.py` | `mechanism-shape` |
| the installer | `.agents/scripts/gw/inject_rules.py` | `mechanism-shape` |
| the question script, for the store's entries the check and the list read | `.agents/scripts/gw/questions.py` | `questions` |
| the judge's passes a ticket, a plan or a question's evidence carries, and the archetypes' rows in `local.rules.md`, read with the check | `.agents/scripts/gw/passes.py` | `delivery` |
| the method's vocabulary | `.agents/glossary.md` | nobody removable |

## What it produces, and who reads it

- **The tickets** — *what it intends to become, what happened once closed* — read by `/plan` for what to build, by `/implement` for the same, by `/verify`
  for the criteria, by `/maintain` for whether each is finished, by the questions mechanism's
  window, which counts the live ones through `tickets.live_tickets`, by its path, which reads every
  live record through `tickets.check`, by `passes.py` for the questions a plan rests on and the
  judge's passes a ticket carries, and through citations from every record that cites work by its
  slug.
- **The list** — *what exists* — read under P12 (the live tickets are read from the list) by whoever is about to mint a ticket, and by whoever
  orders the work; rendered from the headers on request by `tickets.py --list` and never committed.
- **The maintainer's report** — *what exists* — read by `/verify` through the verification set, by `/maintain`
  under P5 (the records are checked by their maintainer) and by the pre-push check, `harness.py --pre-push`, at a push that carries a file of the method, and by the CI run at every push and pull request where the project holds core's workflow. Its exit status is what the set consumes; its JSON is for the person reading a
  failure. It writes nothing.
- **The mover's report** — *what happened* — read by the maintainer who ran it: what moved, what was repaired, what
  it could not rewrite, and a source edited after the move was derived, which stops the close as
  interference.
- **The rules file** — *what must always hold* — read by the installer alone, and by whoever amends a rule of this mechanism
  that another skill reads. Its blocks sit in `/maintain`, `/plan`, `/align`, `/ticket`
  and the entry file's general rules.

Nothing else. The register of tickets is the folder, which the list renders; nothing commits an
index of it.

## Not yet at the shape

**One `not yet` row**, bound to an open question: removing this mechanism from a tree.

**The maintainer reads names in `done/` and nothing else there.** A half-closed pair is caught by
name; an archived record written under an older shelf is never reported, and that is the
exemption working, not a gap.

## What retires this

Nothing. Tracking work is core to the method: a tracker that held the rows would move where the
record lives and would still need the method to say what a unit of work is, how it is sliced and
when it is done *(the user, 2026-09-08)*. The only condition that would retire it is all work being
done, which never arrives. This section states that so nobody re-investigates it.

## What would show it working, graded by someone who did not build it

One grader, pre-registered at the align that declared this mechanism and its `/plan`; a second,
the session that would have landed an archive listing, went with the listing.

**The session that declared `/plan`**, under delivery, graded the pairing rule and the `Plan`
bullet on 2026-11-16: did they hold against `/plan`'s own record shape, or did this doc claim of an
RFC what `/plan`'s declaration had to take back? They held: the declaration took nothing of the
plan back from this mechanism, and the pairing check stays in `tickets.py`.
