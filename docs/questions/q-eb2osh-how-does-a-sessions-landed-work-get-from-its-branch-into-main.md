# q-eb2osh How does a session's landed work get from its branch into main?

- **record of** what happened
- **part of** q-zxnc6y
- **state** closed:decided
- **answer** [architecture.md](../architecture.md) — whatever stands on the shared main may be published, held-back work on its own branch until released; a branch per session only with a store outside git, waiting with q-ziqx5n — the user, 2026-10-12
- **lean** the user, 2026-10-12: whatever stands on the shared main may be published, held-back work on its own branch, landed in the architecture and /commit; separate branches per session only together with a store outside git, q-ziqx5n
- **opened** 2026-10-11T22:04:59Z
- **struck** 1, last 2026-10-12T14:19Z

## Decisions

- Whatever stands on the shared main may be published; work the person holds back stays on its
  own branch until they release it — the user, 2026-10-12
  → [architecture.md](../architecture.md), and the rule in
  [/commit](../../.agents/skills/commit/SKILL.md)
- Separate branches per session come together with a question store that does not travel through
  git, never before it — the user, 2026-10-12; nothing leaves git now, probably the whole store
  later —
  [q-ziqx5n](q-ziqx5n-how-do-sessions-on-separate-branches-share-one-question-store-that-does-not-travel-through-git.md),
  deferred → [architecture.md](../architecture.md), a straw dog bound there. 2026-11-24: q-ziqx5n
  is superseded by
  [q-7ebz2f](q-7ebz2f-how-do-sessions-on-separate-branches-share-one-question-store-and-one-registry-of-sessions.md#decisions),
  to which the straw dog is bound; its decision 2 has the questions on a branch of their own of
  the project's repository, carried by no code branch, and the architecture's sentence is
  rewritten as [01-0010.0250.0110 the-questions-live-on-a-branch-of-their-own](../tickets/01-0010.0250.0110-the-questions-live-on-a-branch-of-their-own.md) lands
  ([q-4jh6qr](q-4jh6qr-what-do-the-store-decisions-derived-anew-on-2026-11-09-leave-unsaid-of-the-earlier-decisions-they-meet.md)
  item 2)

Evidence: [q-eb2osh](evidence/q-eb2osh.md)
