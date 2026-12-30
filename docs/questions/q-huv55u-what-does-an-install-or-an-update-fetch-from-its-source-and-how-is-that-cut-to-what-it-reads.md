# q-huv55u What does an install or an update fetch from its source, and how is that cut to what it reads?

- **record of** what it intends to become
- **part of** q-t5vmk3
- **state** open
- **role** Хранитель
- **rung** development: a product slice, self-improvement: a rule
- **opened** 2026-12-30T10:36:53Z
- **struck** 0, last 2026-12-30T10:36Z

## Where it stands

Opened 2026-12-30 from an outside audit, its claims read against the code by the role Философ.
Nothing is decided and nothing built.

Read: `Source.__enter__` in `harness.py` clones the source whole, without a checkout, and
`_handed_off` hands the inner installer `--from <the address>`, so the source is cloned a second
time. Measured on this repository: the pack is 50.9 MB whole and 3.28 MB under
`--filter=blob:none`; the core directory is 2.2 MB.

What a cut must keep: under a partial clone `Source.files` fetches the license and the front page
by two more trips, since it reads them apart from the archive; and an inner run handed the local
clone must still record the source's real address.

Next: weighed with its parent's release flow. What is built of it is the person's to decide.
