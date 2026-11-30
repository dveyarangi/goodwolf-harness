# Evidence of q-2bhjm6

- **record of** what happened

## As it stood before the form — 2026-11-11

~~**Group targets.**~~ **Moved out 2026-09-10, the user: broader than the glossary and not part
of it right now.** Filed as concern 2, now [q-2bhjm6](../q-2bhjm6-how-does-a-group-install-target-resolve-to-a-file-and-an-anchor-in-each-member.md), with the design gap the user named —
a group name is not an address, so membership must be declared from both ends, the rules file
naming the group and each member declaring what file and anchor the group means *in it*. This
ticket ships on explicit targets and does not wait for it.

## Impact of the split, 2026-10-25

The split: two tickets, one per accepted picture — group install targets, answering this question,
then the voice, q-53jkvy, depending on it.

**Impact.** Must change: the installer — the anchor table read with a pattern row, a group's members
resolved from the tree's own files before anything is written, each member installed, retracted and
checked as an explicit target; the rules-file format's anchor table, the mechanism skill's two
lines and the architecture's *Installed blocks*, the five straw dogs bound here; the installer's
tests. Must verify: every rules file of this tree installs as before and `inject_rules.py --check`
stays green with no group row in it; a first install and an update into a recipient run the same
installer and meet a group the same way.

**Hidden edges.** A file both named explicitly and matched as a member would have two places in one
target: refused, as a target named twice is. Members are read from the files on disk, not from
git's listing — a skill written this session and not yet committed is a member. A pattern sees only
where it looks: a recipient keeping its own skills elsewhere needs its own row.

**Leave alone.** The local file's block and its last place; settings and `when` conditions; the
debugging mechanism.

**Recommendation.** Proceed: one ticket, AFK — its shape is decided and its criteria observable.
