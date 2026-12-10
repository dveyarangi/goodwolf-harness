# q-7uy6ne How does the person mark a remote as their own private copy, so that a push's check of what is theirs guards only what is published?

- **record of** what it intends to become
- **part of** q-fjlob4
- **state** open
- **realizes** derived
- **rung** development: a feature
- **opened** 2026-12-08T18:13:04Z
- **struck** 1, last 2026-12-10T17:32Z

## Where it stands

The pre-push hook reads every commit a push sends for what is the person's own — their home
folder as a path, the lines of their `gw-personal` list — whatever the remote, every remote read
as publication.

No tree needs a mark today. fimonitor asked for one on 2026-12-08, the home path standing in past
commits it pushes to a private GitHub copy. Offered the mark or a cleaned history, the person chose
the cleaning (2026-12-10, as fimonitor's orchestrator reported it): the history was rewritten and
pushed, and the check passed with no exception.

Were one needed: `git config remote.<name>.gw-private true`, set by the person, under which the hook
skips the check of what is theirs and keeps the method's form checks. What it exposes: a private
copy made public later, or shared, shows what the check would have stopped. Open with it: whether
the host refuses an agent's command that sets it, as it refuses an edit of the dial.

Next: nothing, until a tree must push to a private copy what it cannot clean.
