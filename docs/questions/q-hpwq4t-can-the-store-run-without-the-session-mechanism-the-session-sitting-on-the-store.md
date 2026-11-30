# q-hpwq4t Can the store run without the session mechanism, the session sitting on the store?

- **record of** what happened
- **part of** q-o3ps2o
- **state** closed:deferred
- **answer** until the store is to be installed without the session, meanwhile the code stays as it is, the store importing the session, and the store, the session and maintain install as one package; the direction in session.md, Delivery — the user, 2026-10-26
- **rung** development: load-bearing, self-improvement: a script
- **opened** 2026-10-25T21:34:09Z
- **struck** 0, last 2026-10-25T21:33Z

## Decisions

1. **One package for now, the dependency to be inverted inside** *(the user, 2026-10-26)*: the
   store can stand without the session, the session never without the store. They are installed
   together, with maintain, since a store left without the session and maintain may drift; the
   inversion is for correctness, not for installing them apart. Not: the three offered apart.
   → [session.md, Delivery](../../.agents/mechanisms/session/session.md)
2. **Each mechanism's hook in its turn** *(the user, 2026-10-26)*: the hooks' wrapper runs the
   hook of each installed mechanism in turn; the store calls no one, and the session's hook reads
   the store. Not: a list of listeners the store calls; not the session taking over the store's
   entry points. → [session.md, Delivery](../../.agents/mechanisms/session/session.md)
3. **The cut deferred** *(the user, 2026-10-26)*: "оставим это на будущее, пока оставим все как
   есть, все равно же устанавливаем пакет целиком". The code stays as it is while the three
   install as one package. → [session.md, Delivery](../../.agents/mechanisms/session/session.md)

Evidence: [q-hpwq4t](evidence/q-hpwq4t.md)
