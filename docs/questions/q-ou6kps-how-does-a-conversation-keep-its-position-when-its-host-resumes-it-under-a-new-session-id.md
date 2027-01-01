# q-ou6kps How does a conversation keep its position when its host resumes it under a new session id?

- **record of** what it intends to become
- **part of** q-zxnc6y
- **state** open
- **realizes** A3 "A position kept through compaction and resume"
- **rung** development: a feature, self-improvement: a script
- **lean** landed 2026-10-09 for Claude Code: the hook finds the session a new id continues by the new transcript's first message, held as a message of its own in the transcript beside it; the new id takes the position, the old one ends, and the hook says no new recall. Checked read-only on the 2026-10-09 rollback, a9b67b24 found to continue 693642b7. Unseen: whether a resumed transcript is already written when its start hook runs; the next rollback's first hook line, resumes <old id> or not, shows it. Codex and Grok Build carry nothing yet
- **opened** 2026-10-14T21:54:54Z
- **struck** 0, last 2026-10-08T21:29Z
