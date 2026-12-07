# q-dvsn25 Does a first install arrive, while two mechanisms rely on the local file it has not written yet?

- **record of** what happened
- **part of** q-veooj7
- **state** closed:decided
- **answer** [harness.md](../../.agents/mechanisms/harness/harness.md) — the person, 2026-12-06
- **rung** development: a feature, self-improvement: a rule
- **opened** 2026-11-29T10:41:51Z
- **struck** 0, last 2026-11-29T10:41Z

## Where it stands

A first install into an empty tree does not arrive: its shape gate fails for `debugging` and
`delivery`, each naming the project's local file, `local.rules.md`, in its *Relies on* table, owner
the project, while the check holds every row of that table to a path that exists — and the local
file is written only at the first install's last step. Once it is written the gates pass;
`TheOriginsCoreInAnEmptyTree` in `.agents/scripts/gw/test/test_harness.py` holds that, a `TODO`
bound here (evidence: *As it stood before the form — 2026-11-30*). Seen in a recipient on
2026-12-07: a fresh project's first install reported `arrived: false` on these two rows, read by its
session as a failure though the local file is the install's last step.

Decided *(the person, 2026-12-06, «б», of three ways put to them: the check asks no path of a row
the project owns; the install writes an empty local file, as it writes the store's roots and the
product document; the two rows name what a recipient always holds)*: the install writes the local
file empty where none stands, and the injector reads a local file holding no rule section as
nothing to install, in its run and its check alike. Landed in the harness mechanism's doc, its
skill's first close, `inject_rules.py`'s seed and `harness.py`; a first install of the origin's core
into an empty tree arrives with every gate passed, which `TheOriginsCoreInAnEmptyTree` holds.

Next: nothing; the question closes against the harness mechanism's doc.

Evidence: [q-dvsn25](evidence/q-dvsn25.md)
