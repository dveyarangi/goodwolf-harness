# q-3fds32 How do sessions running at once in one tree keep from overwriting each other's writes?

- **record of** what happened
- **state** closed:decided
- **answer** [architecture.md](../architecture.md) — locks are the host's responsibility, each session in its own worktree; the harness locks nothing — the user, 2026-10-11
- **lean** the user, 2026-10-08: locks are needed; the architecture disclaiming safe simultaneous writers no longer holds
- **opened** 2026-10-10T12:19:55Z
- **struck** 0, last 2026-10-08T07:13Z

Evidence: [q-3fds32](evidence/q-3fds32.md)
