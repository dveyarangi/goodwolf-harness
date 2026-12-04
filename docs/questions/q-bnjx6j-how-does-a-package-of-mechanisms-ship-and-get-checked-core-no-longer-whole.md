# q-bnjx6j How does a package of mechanisms ship and get checked, core no longer whole?

- **record of** what it intends to become
- **part of** q-nlec4j
- **state** open
- **owner** [01-0010.0150.0020.0010 a-package-ships-and-is-checked-on-its-own](../tickets/01-0010.0150.0020.0010-a-package-ships-and-is-checked-on-its-own.md)
- **rung** development: a product slice, self-improvement: the method
- **opened** 2026-10-25T22:52:51Z
- **struck** 0, last 2026-10-25T22:48Z

## Where it stands

Core installs, updates and is checked only whole, so a tree that takes the harness a mechanism at
a time has nothing that ships a part of it, or checks that part, on its own.

Agreed on
[q-nlec4j](q-nlec4j-does-every-rule-of-the-entry-file-belong-to-a-mechanism-so-that-an-install-adds-the-method-a-mechanism.md)
*(the user, 2026-10-25)*: the first package is the store, the session and maintain (decision 1),
and they read a unit of work through a seam, never tickets by name (decision 6).

[01-0010.0150.0020.0010 a-package-ships-and-is-checked-on-its-own](../tickets/01-0010.0150.0020.0010-a-package-ships-and-is-checked-on-its-own.md),
Ready since 2026-11-20, answers it: a manifest per package names its files and the scripts it
imports from outside it — `move_doc`, `tickets`, `product`, `inject_rules` and `mechanisms` for
the first — or the seam standing in for them; update and check compare the package's files
against the ref, not core whole; the package's anchors into `align`, `mechanism` and `commit` are
settled. An install of the first package into an empty tree passes its check and runs its wake,
and an update of it touches nothing outside it.

The check over a subset changes the harness's *holds core whole*; the ticket has that change shown
to the person before it lands.

Open: the seam through which an installed method's records reach the path and the counters,
[q-2zouxq](q-2zouxq-how-does-an-installed-method-put-its-own-records-into-the-path-and-the-counters-so-that-the-store-and.md);
whether the store runs without the session,
[q-hpwq4t](q-hpwq4t-can-the-store-run-without-the-session-mechanism-the-session-sitting-on-the-store.md).

Next: the ticket's `/plan`; its rungs, a product slice and the method, are above the dials, so its
decisions are the person's, and nothing waits on the person before then.
