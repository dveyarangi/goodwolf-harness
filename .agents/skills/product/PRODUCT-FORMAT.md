# Product document format

One document per project, at `docs/product.md`. Tier 2: read when the
project is told from it or an answer lands. Kept by design; its history is git's.

Its kind is *what must always hold*; it carries it as `- **record of** what must always hold`,
the line after its title.

Above its sections it opens with two statements: what the project is for; then, in one line, what
it does — whom it serves and which of their pains it relieves.

## Sections

- **Pains** — what goes wrong for those the project serves, as they feel it, at the outcome they
  meet: few and broad, a numbered list, each `<n>. **<words>**`, the words a name that explains
  itself; where none does, one sentence follows it. Why it goes wrong is a cause; one user's
  situation is a case of a pain; a trouble with the project itself is no root pain. A pain has no
  closed state: answers are added to it, and none of them closes it.
- **Goals** — what must not be lost though nothing guarantees it yet, each `G<n>` in its bold lead.
- **Causes** — why the pains happen, down to the mechanism, each `C<n>` in its bold lead.
- **Answers** — a table, one row per answer: the first table under `## Answers`, the one heading
  the check requires.

## The answers table

The first cell of an answer row opens with its bold lead, `**A<n> <name>**`, and may go on to say
what the answer is:

```
| answer | causes | 1 | 2 | G1 | waits on |
|---|---|---|---|---|---|
| **<words>** | | | | | |
| **A1 <name>** — <what the answer is> | C3, C4 | ● | ● | | |
```

- **The id** is `A` and a number, never renumbered and never given twice. Nothing removes an
  answer: a retired or replaced one keeps its row and its id; a new answer takes the next.
- **The name** is what a trace link quotes, word for word: renaming an answer means re-quoting
  every link that names it.
- **A group heading** is a row whose first cell alone is filled and opens with no lead; it is no
  answer. A row that opens with a lead is an answer, whatever else it holds.
- **Causes**, the second column, names the causes the answer acts on.
- **The pain and goal columns**, each headed by a pain's number or a goal's `G<n>`, mark with `●`
  what the answer serves; a pain or a goal an answer serves that has no column yet gets one,
  before *waits on*, with a cell in every row.
- **Waits on**, the last column, is empty once the answer is decided; until then it holds a straw
  dog bound to the purpose question it waits on.

No column holds a status: coverage is never written.
