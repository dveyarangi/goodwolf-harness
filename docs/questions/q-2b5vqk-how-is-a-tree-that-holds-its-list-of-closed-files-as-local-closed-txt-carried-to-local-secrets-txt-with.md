# q-2b5vqk How is a tree that holds its list of closed files as local.closed.txt carried to local.secrets.txt, with no moment in which the list is read by nothing?

- **record of** what happened
- **part of** q-v6bnoz
- **state** closed:decided
- **owner** [01-0120.0050 the-list-of-closed-files-is-named-local-secrets-txt](../tickets/done/01-0120.0050-the-list-of-closed-files-is-named-local-secrets-txt.md)
- **answer** [01-0120.0050 the-list-of-closed-files-is-named-local-secrets-txt](../tickets/done/01-0120.0050-the-list-of-closed-files-is-named-local-secrets-txt.md) - the user's decisions of 2026-12-02; passed by a judge that did not build it, 2026-12-02
- **rung** development: load-bearing, self-improvement: the method
- **opened** 2026-12-02T11:13:01Z
- **struck** 0, last 2026-12-02T11:13Z

## Where it stands

The person renamed the list of closed files, `local.closed.txt` to `local.secrets.txt`, chose that
the update carries a tree across itself, and kept the name with two guards *(the user,
2026-12-02: «Да, обновлением», «secrets с защитой»)*.

Built and landed by
[01-0120.0050 the-list-of-closed-files-is-named-local-secrets-txt](../tickets/done/01-0120.0050-the-list-of-closed-files-is-named-local-secrets-txt.md):
the lines are copied to the present name before any script is written and the former name removed
after, so a call meets the list under whichever name its script reads; a run stopped partway is
finished by the next; other lines under each name are refused; a list the present name does not
hold is told at a session's start and by the check; an install refuses, unread, a tree that
already holds a file under the list's name; a list Git ignores fails the check.

A judge that did not build it looked three times and passed it on what stands; what it left open
is kept at the parent,
[q-v6bnoz](q-v6bnoz-how-is-a-secrets-value-kept-out-of-what-a-session-prints-into-its-context.md)
(evidence there: *The judge's three looks at the list's rename, 2026-12-02*).
