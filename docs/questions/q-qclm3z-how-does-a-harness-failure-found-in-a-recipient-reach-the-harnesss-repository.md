# q-qclm3z How does a harness failure found in a recipient reach the harness's repository?

- **record of** what it intends to become
- **part of** q-veooj7
- **state** open
- **owner** [01-0010.0205 a-recipient-reports-a-harness-failure-upstream](../tickets/01-0010.0205-a-recipient-reports-a-harness-failure-upstream.md)
- **rung** development: a feature, self-improvement: the method
- **opened** 2026-10-03T10:08:04Z
- **struck** 1, last 2026-10-14T00:06Z

## Where it stands

The entry file's *Self-improvement* rule has an agent register a failed rule in its own tree's
register, so a defect of core found in a recipient stays there unless the person carries it; and a
fix landed at the origin reaches no recipient until it is published, nor can a recipient learn that
what it reported is fixed.

Agreed: a recipient reports the harness failures it detects to the harness repository's board, and
failures of its own local rules stay in its register *(the user, 2026-09-26)*. For the install run
*(the user, 2026-10-14)*: friction in an install or update — a crash, a workaround, a step the skill
did not foresee — is filed by the installing agent as an issue on the harness's repository, without
asking, nothing of the project's in it, a workaround left in the recipient linking the issue; it
stands in the harness skill's *Friction goes upstream*, a straw dog bound here. Which register a
failure belongs to is read from the owner of the block the rule reached the file in.

Proposed only, for the align of
[01-0010.0205 a-recipient-reports-a-harness-failure-upstream](../tickets/01-0010.0205-a-recipient-reports-a-harness-failure-upstream.md):
a report goes to the repository the harness skill's `Repository:` line names; the person approves
each and sees it before it leaves; it carries the rule, why it did not fire and the amendment, never
the project's content.

Open, the align's: whether a switch governs consent; whether the recipient's register keeps a line
pointing at the filed report; how a repeat finds the report already filed; the way back — how a
recipient learns a failure is fixed and in which release, near
[q-66jqtu](q-66jqtu-how-does-a-recipient-learn-which-releases-stand-between-it-and-the-latest.md);
and the *Self-improvement* rule's wording, which
[01-0019 harness-amends-itself-by-explicit-meta-rules](../tickets/01-0019-harness-amends-itself-by-explicit-meta-rules.md) changes too.

Next: the ticket's align, failures of core rules met in ordinary work first; it waits on the person.
