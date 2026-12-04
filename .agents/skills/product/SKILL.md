---
name: product
description: Keep the project's product document — the pains it relieves, its goals, the causes and the answers — and see how much of each answer is built. Use when a decision about what the project is for lands as an answer, when writing or reading the product document, when about to say what the project is or what sets it apart by its own account, or when asked which answers are built, being built, or not started, or what each live ticket builds and which answers no ticket does.
---

Mechanism: product

# The product document

The project's account of what it is for lives in `docs/product.md`, written to
[PRODUCT-FORMAT.md](./PRODUCT-FORMAT.md): read it before writing a row. An answer's id is never
renumbered.

## Goals

1. **Keep the document.** A decided answer lands as a new row with the next id, or empties the
   *waits on* cell of the row that waited on its question.
2. **Link the work.** A question that builds an answer carries its trace link:
   `questions.py realize q-N 'A7 "<name>"' --session <tag>`, or `derived` for one that realizes
   none. Its sub-questions carry it without writing it.
3. **See coverage**: `product.py --coverage`.
<straw-dog question="q-2zouxq">
4. **See the tickets beside it**: `product.py --tickets` — what each live ticket realizes, and the
   answers no ticket builds under the pains and goals they serve. It ranks nothing.
</straw-dog>
5. **Tell the project from it**: by the pains it relieves and the answers it gives, never by its
   mechanisms.

After a write, run `product.py --check`.
