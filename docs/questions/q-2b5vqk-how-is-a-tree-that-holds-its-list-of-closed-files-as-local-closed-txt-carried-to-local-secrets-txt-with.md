# q-2b5vqk How is a tree that holds its list of closed files as local.closed.txt carried to local.secrets.txt, with no moment in which the list is read by nothing?

- **record of** what it intends to become
- **part of** q-v6bnoz
- **state** open
- **owner** [01-0120.0050](../tickets/01-0120.0050-the-list-of-closed-files-is-named-local-secrets-txt.md)
- **rung** development: load-bearing, self-improvement: the method
- **opened** 2026-12-02T11:13:01Z
- **struck** 0, last 2026-12-02T11:13Z

## Where it stands

The person renamed the list of closed files, `local.closed.txt` to `local.secrets.txt`, and chose
that the update carries a tree across itself *(the user, 2026-12-02: «Да, обновлением», of the two
put to them — the update moving the file, or the script reading both names)*.

Built by
[01-0120.0050 the-list-of-closed-files-is-named-local-secrets-txt](../tickets/01-0120.0050-the-list-of-closed-files-is-named-local-secrets-txt.md),
not committed: the lines are copied to the present name before any script is written and the
former name removed after, so a call meets the list under whichever name its script reads; a run
stopped partway is finished by the next; other lines under each name are refused; a list the
present name does not hold is told at a session's start and by the check.

A judge that did not build it did not pass the first form, 2026-12-02: the rename before the
write left a moment, lasting where the write failed, in which the call before a tool read
nothing. Mended as above; its second pass is owed.

Open, the person's, raised by the judge: the new name is one a project may already give a file of
secret values, and one that common ignore patterns hide from Git.

Next: the person's word on those two; then the judge's second pass, the hosts edge's line, and
the commit.
