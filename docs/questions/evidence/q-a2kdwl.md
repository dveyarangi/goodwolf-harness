# Evidence of q-a2kdwl

- **record of** what happened

## The plan and its judges — 2026-12-09

- **Handed:** the Хранитель session gave the ticket to the Голос session for the night of
  2026-12-09, under the person's word that the sessions move the work while the person sleeps
  *(the person, 2026-12-09T01:06Z, to Хранитель, «пусть остальные сессии двигают работу, сообщают
  тебе и ты тащи дальше - подбирай задания, если есть освободившиеся, закрывай вопросы и тикеты -
  если только не упрутся во что-то что требует моего решения - ты будешь судьей.»)*; asked whether to build past the dial, it answered no: the plan is the person's to see first.
- **Impact, read from the code:** the change is one new mode of `harness.py`, its tests in
  `test_harness.py`, one line of the harness skill and a moment's row in the mechanism's doc. It
  reads the announced ref's shipment as `Shipment.earlier` does for an update and a check, and
  changes no behaviour of install, update, check or links. The product document's straw dog *There
  is no uninstall* is the Продукт session's to rewrite when it lands. 01-0010.0150
  harness-meets-a-tree-with-a-method and its Ready child 01-0010.0150.0020.0010
  a-package-ships-and-is-checked-on-its-own change what a ref shipped; whichever lands second owes
  the other a case.
- **First judge:** three blocking — the host wiring left calling a script that is gone, while the
  tests excluded host files; a stopped run unfinishable once `.agents/` was gone before the entry
  file; Python's bytecode caches keeping `.agents/` from going and misreported. Nine more, among
  them `_prune_empty_directories` never removing its top, links invisible to the test snapshot, and
  a sentinel that could not fail.
- **Second judge:** two blocking — `wired` used for removal keeps emptied events and writes
  `{"hooks": {}}` for an absent file, so the removal needs its own taking-out; the clone's hook,
  record and exclude lines are shared by every worktree. Ten more, among them `.codex/` left
  behind and the read-only probe needed on Windows.
- **Third judge:** nothing blocking. Six more, folded in: a line pasted beside another tool's hook
  fails every push once `hook.sh` is gone; the removal's own prune, since the helper follows links;
  the worktree condition and Git's silence in the flow; what "as it was" means for a host file the
  project had; the skill's line beside check too; a link standing for a folder above a shipped path.
