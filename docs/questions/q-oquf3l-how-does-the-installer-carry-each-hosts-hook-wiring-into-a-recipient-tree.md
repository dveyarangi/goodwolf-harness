# q-oquf3l How does the installer carry each host's hook wiring into a recipient tree?

- **record of** what happened
- **part of** q-t5vmk3
- **state** closed:decided
- **owner** [01-0010 a-shared-harness-improves-without-losing-project-conventions](../tickets/01-0010-a-shared-harness-improves-without-losing-project-conventions.md)
- **answer** [architecture — Installing](../architecture.md#installing) — core's hooks merged into each host's file (01-0010.0173) and run through a git-launched wrapper with no uv (01-0010.0174); the user, 2026-10-10
- **lean** the user, 2026-10-09: taken now, from issue 4 — the installer merges core's hooks into each host's shared, committed file and writes no local settings file; every hook runs through a wrapper that reads the interpreter found once per clone from a file of the clone's own; each host's shell on Windows is checked live
- **opened** 2026-10-06T12:22:30Z
- **struck** 2, last 2026-10-09T12:18Z

Evidence: [q-oquf3l](evidence/q-oquf3l.md)
