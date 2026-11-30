# q-dvsn25 Does a first install arrive, while two mechanisms rely on the local file it has not written yet?

- **record of** what it intends to become
- **part of** q-veooj7
- **state** open
- **rung** development: a feature, self-improvement: a rule
- **opened** 2026-11-29T10:41:51Z
- **struck** 0, last 2026-11-29T10:41Z

Found 2026-11-29 by the first test that installs the origin's own core into an empty tree
(`.agents/scripts/gw/test/test_harness.py`, `TheOriginsCoreInAnEmptyTree`): the install reports
`arrived: false`, its shape gate saying `local.rules.md does not resolve` for `debugging` and
for `delivery`. Each names the project's local file in its *Relies on* table, owner `the
project` — `debugging` since 2026-10-23, `delivery` since 2026-11-16 — and the check holds every
row of that table to a path that exists. A fresh tree has no local file until the agent writes
it, the first install's last step; once it is written the gates pass, which the test holds.
The same failure was met earlier, untraced, by a judge in a scratch recipient, recorded in
[q-t5vmk3](q-t5vmk3-how-does-core-reach-a-recipient-tree-and-leave-it-working-at-a-first-install-and-at-each-update.md),
*The migrations of 2026-11-15*.

Not seen in a recipient: every tree that reported an update had its local file. The same check
failed a recipient's update the same day on a row naming the roadmap, mended in its doc.

Three ways, none chosen: the check asks no path of a row the project owns; the install writes
an empty local file, as it writes the store's roots and the product document; the two rows
name what a recipient always holds. The first and second change what core promises a recipient.
