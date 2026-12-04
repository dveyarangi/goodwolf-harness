# q-wjv4mi How does Claude Code refuse an agent's call that names a file on the project's list of secret holders?

- **record of** what happened
- **part of** q-v6bnoz
- **state** closed:decided
- **owner** [01-0120.0010 claude-code-refuses-a-call-that-names-a-listed-file](../tickets/done/01-0120.0010-claude-code-refuses-a-call-that-names-a-listed-file.md)
- **answer** [01-0120.0010 claude-code-refuses-a-call-that-names-a-listed-file](../tickets/done/01-0120.0010-claude-code-refuses-a-call-that-names-a-listed-file.md) - the user's decisions 1 to 6, 2026-11-27 to 2026-11-30; passed by a judge that did not build it, 2026-11-30
- **rung** development: load-bearing, self-improvement: the method
- **lean** 2026-11-30, the user: at a refusal the agent reads the host's own words or the reason, by the way of access and the host - decision 5; a line may name a file beside the tree through .. - decision 6; a helper's own call taken on the host's documentation - decision 4. Closed 2026-11-30 on a judge's pass; the names are kept at q-v6bnoz, and the same question at an upgrade is its decision 5
- **opened** 2026-11-26T22:00:50Z
- **struck** 4, last 2026-11-30T07:00Z

## Where it stands

**The problem.** A project that still keeps secrets in files needs an agent's call that names
such a file stopped before it runs, in Claude Code first: a value once printed into a session's
context stays there. The parent's accepted whole asks it of the host, with no rule in the entry
file.

**Agreed and built.** The project lists its files in `local.closed.txt` beside the entry file,
one path a line; a line may leave the tree by `..` and name a file in a folder beside it
(decision 6). Where the list holds a line, the installer wires two things into the host's
committed settings (decision 1): the host's own deny rule for every line, which is the floor and
keeps a listed file out of a search over its folder; and a call before every tool, which runs the
harness mechanism's script and refuses a call that names a listed file, with a reason. The agent
reads the host's own words or the reason, by the way of access and the host (decision 5). A tree
with no list carries neither and pays nothing. Where the check is reached and cannot decide,
every call is refused and the reason names the step the person runs — on trial under
[q-hqk736](q-hqk736-does-a-check-of-closed-files-that-refuses-every-call-when-it-cannot-run-stop-work-often-enough-to-be.md). The person is asked which files still hold secrets at the first install; the
same at an upgrade has no home until the notes of [q-j2ryiq](q-j2ryiq-how-does-a-recipient-learn-what-a-harness-change-asks-of-it-before-taking-it.md) (decision 2, and the parent's decision 5).

**Seen.** Live in a recipient's tree on 2026-11-29, by its own session, on a decoy, in the
desktop app under one permission mode: every call naming the decoy refused, a search over its
folder printing nothing of it, an unlisted read passing, 0.9 s added to a call (*What the live
check saw, 2026-11-29*). A helper's own call is taken on the host's documentation (decision 4).
Not seen: the terminal, a call under the mode that skips permission prompts, and the host's own
rule for a line that leaves the tree ([q-m743ob](q-m743ob-can-the-list-of-closed-files-name-a-file-outside-the-tree-in-a-repository-beside-it-that-a-session.md)). A judge that did not build it passed
the work on its third pass (*The judge's third pass, 2026-11-30*), and the ticket is closed.

**Open.** Nothing of this question. The names `local.closed.txt` and `before_tool.py`, and the
shelf's place, are shipped and not yet the person's: kept at the parent, where the other hosts'
slices use them too.

## Decisions

1. **Claude Code's refusal is held by both: its own deny rule and the hook** *(the user,
   2026-11-27: "Обоими", of the three put to them after the live try — the hook alone, the
   host's rule alone, both)*. The rule, written from the list, is the floor and holds a search
   over a folder; the hook gives the reason and holds a shell's any command. What the try saw of
   each: [Claude Code's sidecar](../edge/hosts/claude-code.md), **Call refusal**. Its cost, put
   with it: the installer writes a rule for every listed file beside the hook's entry. →
   [the hosts edge](../edge/hosts.md), its Contract.
2. **The person is asked which files still hold secrets, at the first install** *(the user,
   2026-11-28: "Да, с вопросом")* →
   [the harness skill](../../.agents/skills/harness/SKILL.md), *After the first install* and
   *What the person hears*. The same at an upgrade is the parent's decision 5.
3. **The refusal is first seen live in DriftSense** *(the user, 2026-11-28: "давай сразу в
   ДрифтСенс", of the two put to them — a scratch folder of invented secrets, or that tree at
   once)*. Run by that tree's own harness session, which did not build it, on its person's word
   there; every call of the trial names a decoy of invented values listed beside the real files,
   the keeper's bound on it. Asked of that session 2026-11-28; its report, nothing of the
   project's in it, is what the sidecar is written from. **On the decoy alone** *(the user, the
   same day: "Да, на подставном")*: that tree's real files stand in repositories beside it,
   which a line cannot name as built
   ([q-m743ob](q-m743ob-can-the-list-of-closed-files-name-a-file-outside-the-tree-in-a-repository-beside-it-that-a-session.md)).
   That tree closes them by its own means *(the user, 2026-11-29: «вот пусть сам себе и
   закроет»)*; whether a line can name such a file is decision 6. →
   [Claude Code's sidecar](../edge/hosts/claude-code.md), **Call refusal**.
4. **A helper's own call is taken on the host's documentation, not seen live** *(the user,
   2026-11-30: "Да, принять", of the two put to them — take it on the documentation, or try
   again under another permission mode)*. The host documents that its call before a tool fires
   for a helper's calls; both tries to see it were refused by the host's classifier before a
   helper started, and that refusal is not worked round.
   The ticket's criterion says so. →
   [Claude Code's sidecar](../edge/hosts/claude-code.md), **Call refusal**, which keeps it as
   not seen.
5. **At a refusal the agent reads the host's own words or the reason, by the way of access and
   the host** *(the user, 2026-11-30: «при чтении и правке агент видит слова хоста ИЛИ нашу
   причину, в зависимости от способа доступа и хоста же. не надо ничего расписывать особо», of
   the two put to them — the promise says what is so, or a line at a session's start)* →
   [the hosts edge](../edge/hosts.md), its Contract, and the harness skill, *Files closed to
   agents*. Not: a line at every session's start in a tree with a list — every session would
   pay for it, whether or not it touches a closed file.
6. **The script resolves `..`, so a line may name a file in a folder beside the tree** *(the
   user, 2026-11-30: «да, научи скрипт сворачивать»)*. The hook holds such a line at a path
   field and in a shell; whether the host's own rule holds it is unseen —
   [q-m743ob](q-m743ob-can-the-list-of-closed-files-name-a-file-outside-the-tree-in-a-repository-beside-it-that-a-session.md). →
   [the script](../../.agents/scripts/gw/before_tool.py).

Evidence: [q-wjv4mi](evidence/q-wjv4mi.md)
