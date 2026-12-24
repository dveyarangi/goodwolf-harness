# q-7ebz2f How do sessions on separate branches share one question store and one registry of sessions?

- **record of** what it intends to become
- **part of** q-2gw24v
- **state** open
- **owner** [01-0010.0250 every-session-shares-one-store-through-the-coordinator](../tickets/01-0010.0250-every-session-shares-one-store-through-the-coordinator.md)
- **rung** development: load-bearing, self-improvement: the method
- **lean** the user, 2026-11-09 to 2026-11-20: nineteen decisions derived from what the store rests on — one server, the questions on a branch of their own linked read-only at docs/q, random ids, a write committed before its answer; one machine built first, the other machines at q-56s4ar; the /impact and the re-cut of 01-0010.0250 done 2026-11-09; next .0110, the questions on a branch of their own, built after /pack as the person ordered
- **opened** 2026-10-25T20:22:01Z
- **struck** 3, last 2026-11-15T17:36Z

## Where it stands

Sessions run at once — in worktrees, on branches, on several machines — and each must see one
tree of questions and one list of sessions, current at every step; but a branch carries its own
copy of every tracked file, so a question or a row written in one copy is unseen in another, and
ids minted from local files collide.

**Agreed.** The shape the user accepted on 2026-11-09, derived from what the store rests on
(decision 1). A tree has one server, raised on demand and found across machines by an address the
person sets; every write and id, the sessions' rows in its `gw.sqlite`, the window and the web page
go through it (5, 9, 10). The questions are files on a branch of their own, checked out once in
the clone's common Git directory and seen in every worktree at `docs/q/` through a symlink or a
junction (the user, 2026-11-17), read-only — writable until .0070, a hand change committed by the
next write (the user, 2026-11-18); a write is checked and committed before its answer and pushed
after, and no code branch carries a question (2, 3, 12, 13, 19). An id is six random characters of
base32 and a file keeps `<id>-<slug>.md` for good, a move rewriting only its `part of` (6; the
user, 2026-11-09 and 2026-11-10). Where the server cannot be reached, a temporary server writes to
a branch of its own, which the server alone merges, the rest going to the person (7, 8). One
machine is built first, the other machines' part a seam only (16); a second clone on one machine
is not provided for (15).

**Standing until the server runs.** `questions.py` writes, commits and pushes the store itself,
and the session holding the shared state's role does the server's work with judgement (17, the
user, 2026-11-16). A clone's rows are one set in its main working tree, read and written from
every worktree ([architecture](../architecture.md#question-store), the user, 2026-11-20). Built:
the ids converted in this tree ([.0100](../tickets/done/01-0010.0250.0100-a-questions-id-never-changes.md))
and the harness in a worktree ([.0020](../tickets/done/01-0010.0250.0020-the-harness-runs-in-a-worktree.md)).

**Proposed only.** Which kinds of record go through the server and which travel with the code:
the agent's line, not decided, at q-cn7gef.

**Open.** How a machine meets the one server, q-56s4ar. How ticket, RFC, session-record and ADR
numbers are given once across branches, q-6up5fc. The web page, q-pcnqd5. When a branch counts as
abandoned, q-5keo3z. Whether the server ever starts `/maintain`, q-3n54ky (14). When the harness
stops reading the old dotted ids, q-ubd6uz.

Next: [.0110](../tickets/01-0010.0250.0110-the-questions-live-on-a-branch-of-their-own.md), whose
stage 0 lands these decisions in the architecture, built after
[`/pack`](../tickets/01-0090.0020-the-cut-is-read-against-the-work.md) as the person ordered;
nothing here waits on the person.

## Decisions

*Derived anew from decision 1 by the user's word, 2026-11-09; the list before stands in git's
history at a8923621.*

1. **What the store rests on** *(the user, 2026-10-26, restated 2026-11-09)*:
   1. Many sessions run at once — in worktrees of their own, on branches, on several machines, in
      the cloud — and every one sees one tree of questions and one list of sessions, current at
      each step, a read taking tens of milliseconds.
   2. A tree has one holder of the truth, a server: every write and every id it takes, the rows,
      the window and the web page go through it. One mode, and nothing two ways of working would each do is
      written twice.
   3. Work does not stop when the server cannot be reached; no write is lost, and a conflict is
      shown, never lost.
   4. The questions are files inside the project's folder, with no folder beside it to go to;
      agents edit them, the person seldom; a file links to a question, and a question to a file.
      A question reads easily to an agent and to the person wherever it is cited.
   5. History is kept in git: who changed what, and when. A question outlives the branch it was
      opened on; an id never changes once the cut-over has converted today's ids.
   6. Python's standard library only; nothing to set up on one machine.
2. **The server keeps the questions as files on a branch of their own** *(1.2, 1.5)*: a branch of
   the project's own repository sharing no history with `main`, checked out once in the clone's
   common Git directory. The server writes there and commits by Git's plumbing, with the
   session's tag and the machine's hash in each message and no commit hook of the project's; it
   pushes through the project's own `pre-push`. No code branch and
   no pull request carries a question, so no copy drifts with the code.
3. **`docs/q/` is a link to that checkout** *(1.4)*: in every code worktree, a symbolic link, or
   a junction where Windows refuses one, and no script walks into a link of either kind (the user,
   2026-11-17, in place of the symlink alone chosen 2026-11-16 on an agent not seeing through a
   junction: tried 2026-11-17, an agent reads, edits and searches `docs/q` through one, and git
   lists nothing beneath it, its target a checkout of its own and the path excluded;
   [ADR-0003](../adr/0003-one-physical-home-for-skills-reached-by-link.md) keeps the loader
   links symlinks) — ignored by the code branches, at a path no commit has ever
   held — a checkout of a commit that tracks the path writes its files through the link into the
   store, and leaving it deletes them and the link, as tried below; `docs/questions/` stays in the
   history. The files are read-only, the server alone writing them — until
   [.0070](../tickets/01-0010.0250.0070-a-body-is-edited-on-its-fingerprint.md) they stay
   writable, and a hand change is committed by the next write as by an unknown hand (the user,
   2026-11-18); the server makes it where a
   worktree has none, the harness's hook in a cloud session. A link to a question,
   `docs/q/<id>-<slug>.md` (decision 6), is the same everywhere, and nothing is rewritten when a question
   moves. A link out of a question is resolved by its text against the main checkout, never
   through the link. On the remote's web view, links into the store from a code branch and out of
   it from the store's branch lead nowhere: the price.
4. **Another machine holds a copy kept fresh by the session's hook** *(1.1, 1.4)*: its own checkout of the same branch behind the same link; at each step the server says
   where its branch stands, and the hook brings the copy there when it moved. No process of its
   own.
5. **Every change goes through a call** *(1.2)*: a body is edited through the server, on the
   fingerprint of the version it began from; a body changed meanwhile is refused, the three
   versions returned — the one begun from, the other's, this one's — for the session to bring
   together. The person's edit of a file, its read-only flag lifted, is a change too: the
   server finds the file changed and takes it on the version it last wrote, by the same rule.
6. **An id is six random characters of base32** *(1.2, 1.3, 1.5; the tree and the migration, the
   user, 2026-11-09; the file's name, the user, 2026-11-10)*: `q-7f3k2a`, given by whoever writes,
   the server or not; about a billion values, so a clash needs no rule of its own and the store's
   check reports one. A file is named by its id and the question's words as it was opened,
   `<id>-<slug>.md`, and keeps that name for good, a reword changing the title alone: an agent
   reads what a question is about in every link's path and every listing, which the name by the
   id alone took away (decision 55 of 01-0011.0100, the user, 2026-10-02), and no rename reaches a
   link on another branch. Its place is only in its `part of`. The tree's structure stays visible wherever
   the store is shown, drawn from the `part of` headers; no address is kept or derived, today's
   dotted ones included. No `done/` folder. Every link, binding, `Answers` and lean names the id.
   Today's ids are converted once, by a migration run in each of the person's trees — the harness
   lives in no one else's yet — a frozen table reading history. At this tree's conversion
   (910eec4d, `migrate_ids.py --words`) each entry's title as it then was stood in for the
   words it was opened with *(the person, 2026-11-22, option (a) of q-4jh6qr item 7)*. Not: a
   short count from the server, which asks who the counting server is at every turn.
7. **Where the server cannot be reached, a temporary server takes the writes** *(1.3)*: the same
   code, raised on that machine; it writes its own copy and commits to a branch of its own,
   `gw/questions-<machine hash>`, pushed when it can be. Its rows are its machine's and expire,
   never merged. `questions.py` runs the server's code directly only where no process can be
   kept. Not: every write refused while the server is away.
8. **Only the server merges; what the rules do not settle goes to the window** *(1.2, 1.3; the
   user, 2026-11-09)*: finding a temporary branch, it merges it by git's own merge, git's history
   the log, no log kept apart; a header by field — `struck` the larger, `rung` the higher,
   `depends on` both, `lean` the later; the store's check runs before the merge's commit. Any other
   field changed on both sides, a body changed on both, and a close on one side against a body
   changed on the other are shown in a session's window, for the person, both versions kept. The
   temporary branch is deleted once merged. One judge, so two machines never merge differently.
   Not: an agent the server calls to read what was decided — a dependency the server would carry
   for a case the person settles at once.
9. **The server is raised on demand; across machines the person sets its address** *(1.2, 1.6)*:
   on one machine the first call that finds none starts it as a process of its own, stopping by
   itself when nobody has called for a while, its address, lock, log and `gw.sqlite` in the
   clone's common Git directory, every session's window showing that it runs. Each session's row
   and record carry its machine's hash; the harness, finding another machine's, offers to set the
   address, and the person decides. A server raised elsewhere before that finds its push refused
   and acts as a temporary one.
10. **The rows live in the server's `gw.sqlite`** *(1.1)*: registering, seen, silence, the end, a
    hold, a take, a release and the sign of life are calls into it; the rows leave
    `docs/sessions/rows/` and git, and the session record, committed at `/conclude`, keeps what
    is kept.
11. **The server runs the main checkout's scripts, and restarts when they change** *(1.2)*: so a
    branch's unfinished code never serves the other sessions; a client and the server share only
    argument lists.
12. **A write is checked and committed before the answer; the push follows** *(1.1, 1.3, 1.5)*:
    the server checks the entries a write touches before taking it, refusing a bad one plainly,
    and commits by plumbing, tens of milliseconds, before it answers; the push never holds a call.
    A crash or a restart then loses no answered write, and no failed check holds later writes
    back.
13. **The store's check is the server's** *(1.2)*: on request and before each commit. CI checks the
    questions from the fetched store branch, and not the rows, which never reach it; a commit to
    the store's branch starts no CI of the code. An answer link into a branch not yet merged is a
    finding naming that branch; once the branch is gone with the doc never on `main`, it is a
    diagnostic — the abandoned branch of q-5keo3z.
14. **The server starts no `/maintain`, for now** *(the user, 2026-10-26)*: whether it ever does is
    q-3n54ky's.
15. **A second clone on one machine is not provided for** *(the user, 2026-10-30)*: worktrees of one
    clone run many agents with no setup; the sibling clones seen beside xuanxue-cabinet were
    temporary folders.
16. **One machine is built first; across machines only the seam** *(the user, 2026-11-09)*:
    decisions 4, 7, 8 and 9's address stand as the seam, and how a machine meets the one server is
    settled before they are built, at q-56s4ar.
17. **Until the server runs, the scripts write and a session holds the server's role** *(1.2; the
    user, 2026-11-16)*: `questions.py` writes, commits and pushes the store itself, as decision 7
    lets it where no process is kept; one session, given the role, does what a server would do with
    judgement — watches the store and its push, brings diverging copies together and shows the
    person what the rules leave, repairs links a move breaks, makes a worktree's link, and
    coordinates the sessions. When the process comes, its mechanical part goes into code and the
    session keeps the coordinating. Not: every write sent to that session as a message, which no
    step of every session could wait on. The role is the shared state's — the questions, where each
    session stands, what it holds, where two collide — and its coordination; the method's — rules,
    the failure register, core and its delivery to other trees — stays the keeper's; a collision
    that repeats is handed to the keeper as a rule's failure *(the user, 2026-11-16: held by the
    session that built the store's ids, local_641bd2e2)*. Narrowed the same day by L13 (75659e76): a mechanism's rules,
    skills and scripts are the session's whose zone holds it, so the session and question
    mechanisms' rules are this role's; the keeper keeps the rules no zone's mechanism owns.
    *(Those pass to Метод, the user, 2026-12-24, [q-p4sdnv](q-p4sdnv-what-is-an-agent-role-and-which-mechanism-keeps-roles.md) decision 2.)*
18. **A record's move repairs the links in the questions through the store's writer** *(1.2, 3;
    the user, 2026-11-16)*: the mover finds which links in the store a move breaks — an `owner` or
    `answer` to a ticket going to `done/` — and the writer rewrites and commits them, so the
    store keeps one writer.
19. **The store is pushed after every write, checked before its commit** *(12, 13; the user,
    2026-11-16: the questions are a moving status, not a deployment)*: no code push carries it;
    a broken entry is refused before its commit, so no check of the store's push is needed.

Evidence: [q-7ebz2f](evidence/q-7ebz2f.md)
