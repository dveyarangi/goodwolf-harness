---
name: ticket
description: >-
  Use to decompose a parent work into independently-workable child tickets.
  Use to mint ticket(s), possibly a single one, when planning implementation
  without one.
---

Mechanism: ticket

# Decompose into tickets

Break a parent work into independently-grabbable tickets. The parent is the
**question** the work answers at inception, a **coarse ticket** when zooming
in, or the chunk of work under discussion.

## Layout

The shape of a ticket — its name, its folders, its header and sections, what
finishes it and what removes it — is [TICKET-FORMAT.md](./TICKET-FORMAT.md)'s.
Read it before writing one.

## Process

### 1. Locate the parent

Ask the user for the parent work item's path, unless it is already clear from
context. Read it, and the current state of what it touches. When the parent is
the chunk of work under discussion, there is no parent file: its context is the
body of the question the work answers.

<installed by="ticket">
**P12** Read the live tickets with `tickets.py --list` before minting a ticket.
</installed>

### 2. Draft vertical slices

Break the parent into **tracer bullet** tickets: each a thin vertical slice
through every integration layer end-to-end, NOT a horizontal slice of one
layer. Slice at the parent's own resolution: a coarse ticket's children are
thinner passes through the same territory.

Each slice is HITL or AFK, as the format's `Type` says. Prefer AFK where
possible.

<vertical-slice-rules>
- A completed slice is demoable or verifiable on its own
- Prefer many thin slices over few thick ones
- A chunk that is already ticket-sized yields a single ticket — a valid
  outcome, not a failed decomposition
</vertical-slice-rules>

### 2.1 Impact the proposed split

Run [/impact](../impact/SKILL.md) on the draft split. Record its output in
the parent's question's evidence. If the recommendation is narrow or rethink, revise the draft and
run `/impact` again until the split is what you will present.

<straw-dog question="q-34c7dz">
`/impact` recommends on the split alone; it does not say whether the work is
an align, a ticket, an RFC or a re-slice.
</straw-dog>

### 3. Quiz the user

Present the **post-impact** breakdown as a numbered list, plus the impact
note. For each slice, show:

- **Title**: short descriptive name
- **Interaction**: HITL / AFK
- **Depends on**: which other slices (if any) bring a thing this one uses, named as the format names it

Ask the user:

- Does the granularity feel right? (too coarse / too fine)
- Are the dependency relationships correct?
- Should any slices be merged or split further?
- Are the correct slices marked as HITL and AFK?

A split stands on the rung of what its tickets decide. At or above its
ladder's dial, do not mint until the user approves this presentation, iterating
until they do. That approval is what gets minted. Ask again only if a later
`/impact` would change membership, granularity, or dependencies. Recording the
impact text, or copy-edits, is not a new approval. Below the dial, mint the
post-impact breakdown without waiting.

### 4. Create the ticket files

For each approved slice, write the ticket under `docs/tickets/`, named per
[TICKET-FORMAT.md](./TICKET-FORMAT.md), in dependency order so each
`Depends on` links a real file. `Answers` links the question the slice's goal
answers: open it in the store under the parent's question when the store holds
none, and `assign` it to the slice. Each child carries a one-line pointer to
the parent's recorded `/impact` assessment.

Minted, the work goes on with the ticket — its align or its plan — unless the
person sets it aside. In doubt, say why, and ask one thing: go on, or set it aside.

### Decision-bearing work

A ticket is minted from the body of the question its work answers once the form
of the work is seen and the person has accepted its `Where it stands`, never
before — for decision-bearing work, after its align.

- **Question promotion:** an open question that becomes work is `assign`ed to
  the ticket minted for it; its argument stays in the question's evidence.
- **At resolution:** the ticket is minted at behavior altitude; open a new
  question for separately-scoped residue.
- **If alignment eliminates the feature:** no ticket is minted. <straw-dog question="q-q6xwpv">A
  live ticket minted before 2026-10-11 as an align's working document closes
  as a landed decision.</straw-dog>

### Altitude decides whether a slice is a ticket

Criteria state observable behavior; code shape is the RFC's
(→ [Acceptance criteria](./TICKET-FORMAT.md#acceptance-criteria)).

- Work too large for one RFC is minted as the parent's end-state and split
  into subtickets, one RFC per child.
- A slice whose criteria cannot be written at behavior altitude is not yet a
  ticket → `/align` first.

### 5. Completing a ticket

Do NOT close or modify the parent; a parent ticket completes on its own
acceptance criteria, not by its children emptying out.
