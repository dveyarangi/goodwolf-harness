# q-mky2xr How does a second host run the same cases?

- **record of** what it intends to become
- **part of** q-7f4anv
- **state** open
- **owner** [01-0019.0060 a-second-host-runs-the-same-cases](../tickets/01-0019.0060-a-second-host-runs-the-same-cases.md)
- **rung** self-improvement: the method
- **lean** 2026-10-24: minted as its slice of 01-0019, Planned
- **opened** 2026-10-26T15:07:47Z
- **struck** 0, last 2026-10-23T22:57Z

## Where it stands

An amendment's tests reach a host through an adapter. The question is whether the same cases run on
a second host unchanged, only the adapter differing
([01-0019.0060 a-second-host-runs-the-same-cases](../tickets/01-0019.0060-a-second-host-runs-the-same-cases.md), Ready 2026-11-20,
AFK).

Agreed: the adapter's shape — lay the harness out as the host's files, run, read the record back
into one form, check health before anything is spent
([q-7f4anv](q-7f4anv-how-is-an-amendment-to-an-instruction-tested-before-it-lands-against-which-cases-chosen-how-run-with-no.md#decisions),
the user, 2026-10-20); the tracer's host is Codex (the user, 2026-10-26), and
[01-0019.0020 one-amendment-is-tested-end-to-end](../tickets/done/01-0019.0020-one-amendment-is-tested-end-to-end.md) ran rule failure
53's case on it in all three modes, verdict *helped*, done 2026-10-26. Both `claude` and `codex`
are installed on this machine.

The ticket disagrees with that: written 2026-10-24, before Codex was chosen for the tracer, it names
Codex as the adapter's second shape, while its criterion asks for the verdict "in the same form as
on Claude Code". With Codex built first, the second host is Claude Code.

Proposed in the ticket: nothing in a case's checks, expected behaviour or judge questions names a
host.

Open: the ticket's host, mended to Claude Code at its plan; the ticket has no RFC.

Next: the ticket's `/plan`, then its build; it is AFK, and nothing waits on the person.
