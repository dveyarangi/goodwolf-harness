# Evidence of q-fv755c

- **record of** what happened

## As it stood before the form — 2026-10-11

Opened 2026-10-12 at 01-0011.0110.0050's `/verify`. The test base fails a case after which this
tree's own question store differs from before it, on the premise that the store is written *only
by a session working in it — never by a test*. With several sessions working the tree at once,
their writes land while a case runs, and the case fails for a write it never made: across five
full runs on 2026-10-11 and 2026-10-12 one harness test failed each time, a different one each
time, every one green alone; the one traceback read *ARefusal changed this tree's own question
store* and *TheRoots changed this tree's own question store*, in a run of the harness file alone,
green on the two runs after it.
