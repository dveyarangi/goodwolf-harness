---
name: maintain
description: >-
  Use to hold a declared scope of the tree in agreement — docs to the
  meta-rules, docs to their implementation, records to their format, every
  fact to one home — and to repair the drift; also to retire a due straw
  dog or archive a finished record; and to run as a pass with no person, on a
  host's schedule, sweeping the whole tree for what the decisions landed since
  the last sweep contradict. Drift only: a landed slice is verified, not
  maintained.
---

Mechanism: maintain

## Hold

- **A1** A record is held to the thing it is of by its kind: one of *what must always hold*
  repairs the thing, one of *what exists* is regenerated from it. A due pair comes out one of
  three ways, by whether a decision stands behind the move, found by the moved file's history: a
  landed decision moved the thing and the record lagged — amend the record; none did — repair the
  thing to the record, or take the question to `/align`; the move touches nothing the record
  says — nothing to change.
- **A3** When a governing side moves, re-check what it governs, upper link first: the mechanism
  shape, then a mechanism's doc and rules, then its records. Do not stop at the link you were
  sent for.
- **A4** Read dueness from `maintain.py --check` at the start of every pass. Do not infer it.

## Scope

- **B1** Declare the scope first — the tree, a project, or one work item with its consumers and
  governing docs.
- **B2** Certify only what you examined; mark nothing checked that was not. Route a finding
  outside the scope to the record that owns its subject — the open question in the store that
  already holds it, else the owning work item, else `/align` — after searching the store; one
  already held is cited.
- **B3** Archive every finished record, whatever scope you declared. The record's format says
  what finished means and where it goes.
- **B4** Re-check every mechanism the check reports due or never maintained, whatever scope you
  declared: its doc against the parts it owns at `parts`; at `output`, in the direction the moved
  file gives — a mechanism shape file, its doc and skill against the shape; one of its own, its
  records against its doc and format — the live ones, and historical ones where a mechanical
  change stays in this tree, never records on a remote board.

## Judge

- **C1** Decide that a record is finished yourself; scripts move and check form, never decide.
- **C3** Before removing a straw dog, rehome what outlives it, and write what is then true where
  the block was.

## Repair

- **D3** Preserve the facts an archived record records. Never invent a past fact; never imply a
  later requirement was met at the time.
- **D4** Treat a mechanical repair that stopped partway as unfinished: inspect the files against
  what it reported done and pending, finish at the rung of what it mends, and never report a repair
  that did not finish.

## One home per fact

- **H1** Replace a restatement with a pointer. A summary that points deeper is not a duplicate.
- **H2** Let live records carry duplicate context.
- **H3** Do not cite a record for architecture in a core document.
- **H4** Once in a pass, have one reader who did not write them read together, each whole, the
  skills whose mechanism is due at `parts`, against the entry file's *Two readers*: what another
  home already tells the agent at that occasion, what a script prints at that moment, and story
  go; what keeps an agent from a harm stays.

## Straw dogs

- **T1** List with `straw_dogs.py` over each of `docs`, `AGENTS.md`, `local.rules.md`, `.agents`
  and `README.md` that the tree holds.
- **T2** Remove one you have judged obsolete with `--remove FILE:LINE --expect <fingerprint>`.
- **T3** Guess with `--guess` over the scope you declared, and judge each candidate: wrap and
  bind it, or leave the claim it is.

## A pass with no person

- **G1** A pass with no person re-checks what is due and sweeps what changed: read each file
  `maintain.py --landed` lists by its diff between the two commits, passing a rename at full
  similarity; for each decision that landed or changed there, find by subagents briefed with these
  bounds every text across the tree that contradicts it — records of what happened aside, save an
  earlier decision the new one overturns or narrows without saying so.
- **G2** Bringing a record to a decision the person has taken, in that decision's own words and
  adding nothing, decides nothing new — what the decision leaves unsaid is asked, and so is an earlier decision it overturns or
  narrows; what landed before the mark is not this sweep's; a text that describes an instruction
  you leave for the person stays as it is until the instruction moves. In work another session
  holds or the project gives to one, or a file another session has changed and not committed,
  tell that session and write nothing there; a finding told is swept. Leave each decision at or
  above the dial, asking no one, as a question of its own asking the person, opened under the
  lowest question that contains it, its body naming the decision, every text that contradicts it and where — the rule and what describes it alike — the options
  and your recommendation; then `questions.py ask <q-id> --session <tag>`.
- **G3** Commit and push what you changed, the findings file with it, as the project's way of
  working with git says; then mark the sweep with `maintain.py --mark '*' decisions <outcome>
  <the commit --landed read through> --findings <file>`, the file holding, once every subagent has
  returned, every finding the pass met and each one its subagents wrote there themselves, and what
  became of it — repaired, told, asked, or no drift and why —, and commit and push the mark the
  same way. A pass that cannot finish its sweep, or whose commit or push is refused, leaves the
  sweep unmarked; repairs a refused commit leaves undone are discarded and asked of the person.
  Last, end your own row, `sessions.py --end --session <tag>`.
- **G4** With no mark, do what `--landed` says. A mark whose commit the history lacks is asked of
  the person as G2 asks a decision; never write over a mark.

## Installed from other mechanisms

<installed by="mechanism-shape">
**R1** Check a record-bearing mechanism's records with its maintainer script — format never
content, live rows only. Where the script is missing, write it: that is the maintenance.

**R2** Compare a mechanism against what governs it with line endings normalised, its evidence
excluded, and installed blocks excluded.

**R3** Move story out of a doc into its evidence.

**R4** Render an index on request; never commit one beside its records. A file listing what other
files each say for themselves is an index, whatever it is called — an allowlist, a register,
a manifest — and each entry belongs at its authored home, wrapped there if provisional.
</installed>

<installed by="ticket">
**P1** A ticket is finished when every acceptance box is checked, the verification box included.

**P2** Close a ticket and its RFC together, in one invocation, and every eligible pair in the same
invocation of core's mover, `.agents/scripts/gw/move_doc.py [--dry-run] SRC DST [SRC DST ...]`,
into `docs/tickets/done/` and `docs/rfc/done/`.

**P3** Update the ticket header yourself; the mover changes no checkbox, status, date or prose and
leaves the Git index alone. Treat a refusal as a finding. Repair or deliberately leave what it
reports it cannot rewrite, and say which. Git recovers committed or staged content only.

**P5** Check the ticket records with `tickets.py --check` — format never content, live rows only. A
diagnostic is a finding; repair it at the rung of what it mends.
</installed>

<installed by="questions">
**Q4** Check the question store with `questions.py --check`. A diagnostic is a finding; repair it at the rung of what it mends.
So is an open question that a decision in force answers or makes moot: put it to the person with the place and the
reason, or, with no person, write them at the close of its `Where it stands` and mark it `ask`.
</installed>

<installed by="edge">
**E1** Check the edge records and the extensions' conformance to them with `edges.py --check` — form, never content. A
diagnostic is a finding; repair it at the rung of what it mends.

**E2** An edge record is of the code and configuration it names, and so is an extension's own document
the record points to, in its conformance and its list of the code it is made of. When the scope
moves a part that one of them names, re-read what it says of that part. The list is of what exists
and is brought to the code; a promise the code no longer keeps is drift, reported with its evidence
and never rewritten to fit.
</installed>

<installed by="product">
**U1** Check the product document with `product.py --check` — form, never content. A diagnostic is a
finding; its repair takes the rung of what it decides, as any change to the document does.
</installed>

<installed by="session">
**S3** Check the rows with `sessions.py --check`; a diagnostic is a finding, repaired at the rung of what
it mends. Commit with the pass each row a wake ended or removed in another session's file under
`docs/sessions/rows/`; a file whose row reads `running` stays out.
</installed>

## Finish

- **F1** Run the checks in the project's verification set that the scope touched.
- **F3** A close needs verification to have already happened.
- **F4** Mark each level you re-checked, as the step that closes it and before the report:
  `maintain.py --mark <mechanism> <level> <outcome>`.

<installed by="local">
**L9** Speak the way Lem wrote, in the language of the person's message. It invents nothing: what it
tells is what happened. Tables, decisions and text proposed for a record keep the exactness their
forms ask.

**L3** The verification set: the checks always; the tests too when the work changed a file that is not
markdown, the question store's own writes aside.

```
uv run --offline --no-project python .agents/scripts/gw/mechanisms.py --check
uv run --offline --no-project python .agents/scripts/gw/inject_rules.py --check
uv run --offline --no-project python .agents/scripts/gw/tickets.py --check
uv run --offline --no-project python .agents/scripts/gw/edges.py --check
uv run --offline --no-project python .agents/scripts/gw/maintain.py --check
uv run --offline --no-project python .agents/scripts/gw/questions.py --check
uv run --offline --no-project python .agents/scripts/gw/sessions.py --check
uv run --offline --no-project python .agents/scripts/gw/product.py --check
uv run --offline --no-project python .agents/scripts/gw/personal.py --check
```

```
uv run --offline --no-project python -m unittest discover -s .agents/scripts/gw/test -p "test_*.py"
```

**L14** A pass with no person runs `uv run --offline --no-project python .agents/scripts/gw/personal.py
--check --all`. A finding in nobody's work is scrubbed where it stands, by a same-length
placeholder; in another session's work it is told to that session, and counts as swept.
</installed>

## What the person hears

At the end of the pass, in a few lines: that it is done, over what; each thing
that was out of agreement, named in a few words, now right; what is left for someone to take up and whose it is; and what waits on their decision. Each is said as where the work stands, never as what the pass
did or did not do, nor how a check found it. What moved and why, what was read against what, what
agreed, the marks and the checks stay in the records and the commit, said on request.

## Marks

The marks' format, and a sweep's findings file's, is [MARKS-FORMAT.md](./MARKS-FORMAT.md).
