# What the store holds before anything has happened in it

Machine input for the install, read by nobody at session time: a tree that has just received core
has a question store to work from and no question in it. <straw-dog question="q-5wbvz6">The words
are kept here for each root whose mechanism does not declare its own;</straw-dog>
`questions.py --seed` writes them and the install only calls it.

Written only into a store that holds no entry, on an install or an update. From then on the roots
are the project's — nothing reseeds, rewords or removes them.

One root to a line, in the order they take their ids: the purpose, the structure, the landscape.
A line `from <shelf>` stands for the root that shelf declares, the one line of its `root` block.
<straw-dog question="q-o3ps2o">The purpose root's line names the product mechanism's shelf, which
core always ships; a named shelf that is missing is a damaged tree, and the seed refuses it.</straw-dog>

```roots
from .agents/skills/product/PRODUCT-ARRIVAL.md
How is this project built?
What landscape does this project evolve in?
```
