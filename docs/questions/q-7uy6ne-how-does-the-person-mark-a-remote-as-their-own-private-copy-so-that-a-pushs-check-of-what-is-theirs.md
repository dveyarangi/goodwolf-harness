# q-7uy6ne How does the person mark a remote as their own private copy, so that a push's check of what is theirs guards only what is published?

- **record of** what it intends to become
- **part of** q-fjlob4
- **state** open
- **realizes** derived
- **rung** development: a feature
- **asks** the person, 2026-12-08
- **opened** 2026-12-08T18:13:04Z
- **struck** 0, last 2026-12-08T18:13Z

## Where it stands

The pre-push hook reads every commit a push sends for what is the person's own — their home
folder as a path, the lines of their `gw-personal` list — whatever the remote, every remote read
as publication. fimonitor's person decided on 2026-12-08 that the tree pushes to a private GitHub
copy of its own, `origin`, and that a separate public repository gets only what one of its zones
copies and checks. The home path stands in three of its past commits, so the check refuses every
push to `origin`, and no mend of the file clears it (fimonitor's orchestrator, 2026-12-08).

fimonitor asks for a mark the person sets on a remote, `git config remote.<name>.gw-private true`,
under which the hook skips the check of what is the person's own and keeps the method's form checks.
What the mark exposes: a private copy made public later, or shared with someone, shows what the
check would have stopped. The other way, history rewritten in fimonitor and force-pushed, removes
the path but rewrites its sessions' commits under them.

Next: the person decides whether the mark exists, and whether the host refuses an agent's command
that sets it, as it refuses an edit of the dial.
