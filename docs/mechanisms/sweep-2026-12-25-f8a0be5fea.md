# Sweep through f8a0be5feae7b4b4219790dc15e4d8e6949eb6f2

- .agents/mechanisms/harness/harness.md:203 — "until a judge has passed it, its install into the
  machine's own place refuses" — against the part it describes, .agents/scripts/gw/delete_guard.py:116:
  the hold is `if argv == ["--install"]`, so `--install --place <the machine's own place>` installs
  there. Reproduced in a scratch folder standing in for the machine's place: the bare call refused and
  wrote nothing, the same folder given by `--place` was written. The test,
  `TheMachinesOwnPlace` in test_delete_guard.py, tries the bare call alone. The machine's own place on
  this machine holds nothing. Sure of the behaviour. The script is the side to mend: refuse an
  `--install` whose place resolves to `_the_machines_place()`, with a test. It is the unit of
  Хранитель local_aa6167bc-b958-466a-bdd3-69e20ec3b0bd, on q-oi2hoi
  how-does-cursor-refuse-an-agents-command-that-deletes-a-folder-outside-its-project-a-helpers-command.
  **outcome** told — Хранитель local_aa6167bc-b958-466a-bdd3-69e20ec3b0bd

- docs/edge/hosts.md:15-17, 53-54 and 94 — "a hook that never fails the host ... save, in a tree that
  lists files closed to agents, the one before its tools"; "this is the one hook that may stop the
  host's work, where every other hook's problem becomes a line of context"; "no hook here fails the
  host, the one before a tool aside" — against decision 2 of q-oi2hoi
  how-does-cursor-refuse-an-agents-command-that-deletes-a-folder-outside-its-project-a-helpers-command
  (the user, 2026-12-24: where the guard cannot decide, a fault of its own included, it refuses), which
  the same file says at 71-72: "where it fails every shell command in the host is refused until it is
  removed". The guard is a second exception and the three older lines name one. Fairly sure; a reader
  who takes "hook" there as a tree's own hook finds no contradiction, but line 15 is the promise to
  whoever works in a host. Words that would settle it, each inside a straw dog of q-oi2hoi: the
  exception at 15-17 also names the deletion guard on a machine whose owner turned it on; 53 reads "the
  one hook of the tree's"; 94, "no hook of the tree's fails the host". Same session's unit.
  **outcome** told — Хранитель local_aa6167bc-b958-466a-bdd3-69e20ec3b0bd

- docs/hosts/cursor.md:23-25 — "its copy and its entry under `beforeShellExecution` stand in the hook
  file the host reads for the whole machine, written there by the owner's `--install`" — a list of what
  exists (E2) saying what does not: the guard is turned on nowhere, and the owner's `--install` refuses
  until a judge passes it (q-oi2hoi
  how-does-cursor-refuse-an-agents-command-that-deletes-a-folder-outside-its-project-a-helpers-command,
  *Where it stands*; delete_guard.py:116-118). The text carries no straw dog, where hosts.md and
  harness.md wrap the same matter. Also loose: the copy stands in `hooks/` beside the hook file, not in
  it. Sure. Repair: say the script exists and is turned on nowhere yet, and, once turned on, where its
  entry and its copy stand, wrapped to q-oi2hoi. Same session's unit.
  **outcome** told — Хранитель local_aa6167bc-b958-466a-bdd3-69e20ec3b0bd

- Rule B4 and E2, read and in agreement, the three items above aside. `harness` at `parts`: the doc
  whole against the diffs of harness.py and test_harness.py (one refusal's wording, which the doc does
  not quote) and delete_guard.py whole; the parts table names both added files, each opens with its
  claim. `harness` at `output`: doc and skill against the shape's doc, rules file and format shelf —
  sections, kinds, absences, claims, R1-R8 — nothing to change. `mechanism-shape` at `parts`: the doc
  whole against the diffs of inject_rules.py and its tests — nothing to change; the format shelf and
  architecture.md, *Installed blocks*, agree too. docs/edge/settings.md agrees with inject_rules.py,
  and the finding of the sweep through a05ac097 on its lines 38-40 is mended in the code. In the host
  documents `HOSTS` did not move, and claude-code.md and codex.md say of the guard what is true. Noted
  and no finding: the harness skill's first install still runs `inject_rules.py local --install` where
  the update's resume now names the run over every source; the skill has the local file filled with no
  setting, for which the narrower run is enough, and `--check` follows it. Not read: test_delete_guard.py
  past its tests' names and its install cases, harness.py past what moved and its injection, MEETING.md,
  the hosts' own documentation on the web. The suite was not run; mechanisms, inject_rules and edges
  `--check` pass.
  **outcome** no drift — what was read agrees, the three items above aside

- mechanism-shape — .agents/skills/mechanism/MECHANISM-FORMAT.md:121-122 and docs/architecture.md:177,
  "the entry file owns the prohibition on editing a block in place": AGENTS.md holds no such
  prohibition. Commit 6121a9f5 (the user, 2026-10-11; q-y23tij
  where-does-the-mechanism-shape-hold-its-meta-rules-owning-in-anothers-file-only-what-it-installs-there)
  moved it into the mechanism skill's description; the skill's body has it at SKILL.md:138-140, "the
  block in a target is never the place". R7 in AGENTS.md speaks of the project's own changes only.
  Older than the mark, met by the reading of rule H4, in no earlier sweep. Sure. Repair: the shelf's
  sentence ends "The contract is the architecture's.", the skill beside it saying the rest; the
  architecture's reads "The mechanism skill owns the prohibition on editing a block in place."
  **outcome** told — Метод local_3957f671-041d-4bdc-87d0-19ec79087cfc

- mechanism-shape — *Two readers* (AGENTS.md), .agents/skills/mechanism/MECHANISM-FORMAT.md:196-200:
  story. "There is no evidence bullet ... the one check that read such a bullet is replaced by the rule
  that a `not yet` row may not wait on a question already answered, which needs no field" tells of a
  field that is gone; its account stands in docs/mechanisms/mechanism-shape.evidence.md:348-361, and the
  rule on the row at *Moments*. Of the same kind, 186-187 "The bullet's earlier name, `kind`, is
  reported", which the check itself says when it meets one. Strong for the first, middling for the
  second. Proposed, for the whole bullet: "- The doc never names its evidence, a record of the instance
  that a recipient does not have: it is found by the slug ([Records](#the-evidence-is-a-record-of-the-shape)),
  and its first paragraph names the ticket that declared the mechanism *(the user, 2026-09-09)*." The
  sentence at 186-187 goes.
  **outcome** told — Метод local_3957f671-041d-4bdc-87d0-19ec79087cfc

- mechanism-shape — *Two readers* (AGENTS.md), the installer's calls in two homes of one skill:
  .agents/skills/mechanism/SKILL.md:62-64, "`<slug> --install`, with `--overwrite` when the source has
  moved; `<slug> --retract`; `--check` over the tree ... An install also takes the source's block out of
  a file it no longer names", and MECHANISM-FORMAT.md:113-121, which has each call and more, the dropped
  target's block at *What the installer writes*. Middling: the skill is read without the shelf where a
  rule is only amended. Proposed, SKILL.md: "The installer is `inject_rules.py`, `--overwrite` when the
  source has moved; its calls, the grammar and the block form: [MECHANISM-FORMAT.md](./MECHANISM-FORMAT.md#the-rules-file)."
  Likewise weak, SKILL.md:116-118 "naming the parts it owns and the parts it relies on with their
  owners, and its own owner" is the shelf's two tables and **owner** bullet, to which the step sends;
  "`local` unless it is core's to ship" is the skill's alone and stays.
  **outcome** told — Метод local_3957f671-041d-4bdc-87d0-19ec79087cfc

- questions — *Two readers* (AGENTS.md), .agents/skills/questions/SKILL.md:43-46, **A question's role**,
  landed by bab5d171: "One other than its parent's is given at `open`, `--role <role>`, or later by
  `role q-N <role>`; where the call says to tell a session, tell it the question and its record." The
  calls print it at that moment: an `open` without a role answers "has its parent's role ...; where
  another role answers for it, `role <id> <role>`" (questions.py, `_the_role_asked`) and either call
  "tell session ...: <role> is the role it holds" (`_on_a_role_given`); what to tell is S9, "what it is and
  where it is recorded". Middling. Proposed, the judgement kept: "**A question's role**, where the tree's
  local rules hold a table of roles: the role whose zone the answer falls in, read from what the question
  decides, never from who raised it; `none` where no zone takes it. Give it at `open`, `--role <role>`,
  where it is not the parent's, and do what the call then says."
  **outcome** told — Лесник local_641bd2e2-dcf2-4297-bab3-86d88d334815

- session — *Two readers* (AGENTS.md), .agents/skills/recall/MESSAGES.md:24, "**A wait you carry for a
  part cut for it** — what is to be decided, its options, its record" is S12, AGENTS.md:195, word for
  word. Middling: the shelf is the declared home of what a message carries, so the words may go from
  either; the entry file is paid for by every session. Proposed: the shelf's line stays and S12 reads
  "it sends each such wait to the part's session, taking its own mark off with `unask` where nothing else
  waits on it", in session.rules.md, S10 already sending the writer to the shelf. That is a change to an
  instruction, at the dial.
  **outcome** told — Лесник local_641bd2e2-dcf2-4297-bab3-86d88d334815

- Rule H4, still standing from the sweeps of 2026-12-22 and 2026-12-23, not told again. harness: the
  readings of its skill and MEETING.md of 2026-12-22, and the refused link of 2026-12-23.
  mechanism-shape: SKILL.md's *Moments*, *What it produces* and *Records*. questions: the readings of
  SKILL.md and QUESTION-FORMAT.md of 2026-12-22, and Q2 in the recall skill. session: "Receiving" in
  MESSAGES.md, and the row's form in the conclude skill. Gone since: the recall bullet on citing open
  questions (79b64e92).
  **outcome** no drift — told by the sweeps of 2026-12-22 and 2026-12-23, not sent again

- Rule T3, a wrap needed — .agents/skills/questions/QUESTION-FORMAT.md, "**asks** is `the person,
  <date>`", to bind to q-wraf5s
  how-does-a-wait-on-the-person-say-whether-it-wants-their-answer-or-only-their-word-to-close, opened
  2026-12-24, inside this sweep: its ticket 01-0011.0100.0110 a-wait-says-an-answer-or-a-closure has the
  mark say which of the two is wanted, and so changes the field. The line is older than the question; the
  entry file's *Straw dogs* has such text wrapped in the pass that opens the question. `--guess` does not
  name it, no marker word standing there. Fairly sure. Proposed: `<straw-dog question="q-wraf5s">**asks**
  is `the person, <date>`:</straw-dog> an open question ...`. With it, .agents/skills/questions/SKILL.md,
  "`ask` takes no text: what is asked stands in the entry's `Where it stands`, written before the mark",
  middling: the call may come to take the kind.
  **outcome** told — Лесник local_641bd2e2-dcf2-4297-bab3-86d88d334815

- Rule T3, a wrap perhaps needed — .agents/mechanisms/session/session.md:82, landed by bab5d171, "A tree
  with no table has no roles, and nothing here asks for one": q-2besbt
  how-does-a-project-that-already-has-roles-come-to-mark-its-questions-once-an-update-brings-it-the-role-mark
  asks the person whether the check should name a table whose first column is `role` and whose head is
  not the one it reads; today such a tree is told it has no roles. Accepted, that answer changes the
  sentence. Middling, since nothing is decided. `--guess` does not name it. Proposed: the sentence inside
  `<straw-dog question="q-2besbt">`.
  **outcome** told — Лесник local_641bd2e2-dcf2-4297-bab3-86d88d334815

- Rule T3, read and in agreement. `straw_dogs.py --guess` over the 67 files of docs/questions, .agents,
  AGENTS.md and local.rules.md changed in the range names 99 lines; 25 stand on lines the diff added, all
  in docs/questions, and none needs a wrap: *until* as plain time or condition, *by hand* as a fact,
  dated evidence, or a body naming the question its *until* waits on (`/pack` in q-7akriw
  who-marks-a-questions-role-when-and-what-does-a-recut-of-the-roles-do-to-the-marks and q-2besbt; the
  roadmap's row in q-ojs4jd what-is-the-harnesss-product-roadmap). The other 74 stand on lines the diff
  did not add and were not judged. Read besides, in the added lines of .agents: the deletion guard's
  passages are wrapped or carry `TODO q-oi2hoi`, "The window shows no role" is bound to q-kp6t2g, the
  conclude skill's two parts to q-mvd4pi. L13's row Слияние, "Not opened while every session commits to
  main itself", states its own condition and stays true as written; no wrap.
  **outcome** no drift — no candidate the diff added needs a wrap

- Rule H4, read whole: SKILL.md of harness, mechanism, questions, recall and conclude; MEETING.md,
  MECHANISM-FORMAT.md, QUESTION-FORMAT.md, STORE-ARRIVAL.md, MESSAGES.md; the entry file. Of the scripts,
  only the calls' `--help` and the messages the findings needed. What is not named above stands, the
  guards among it. harness/hooks, harness/ci and questions/hooks hold no file. Not read: the mechanisms'
  docs and rules files past what the findings cite.
  **outcome** no drift — what was read stands, the items above aside

- docs/questions/q-mz6gd4…md:34 (q-mz6gd4 where-does-a-session-of-this-tree-read-each-roles-zone-and-brief-and-which-session-holds-it)
  — "**Today.** L13 lists the roles in prose; neither the table nor `/pack` exists." The table stands in
  local.rules.md L13 since 2026-12-25 (the user, «Записать таблицу»), and the session script reads it.
  Lines 17-19 count "eight roles on seven sessions"; L13 holds ten roles, nine held: Метод and Философ
  joined (q-p4sdnv what-is-an-agent-role-and-which-mechanism-keeps-roles, decisions 2, 4 and 7). Sure.
  **outcome** told — Лесник local_641bd2e2-dcf2-4297-bab3-86d88d334815

- docs/questions/q-mz6gd4…md:20-21 and decision 2 at :57, "The cut is never written by hand: it is derived
  by `/pack`'s own rules" (the user, 2026-11-20), against q-7akriw
  who-marks-a-questions-role-when-and-what-does-a-recut-of-the-roles-do-to-the-marks, decision 6 (the user,
  2026-12-24): "the table of roles is written now, by the keeper of the local rules, not once `/pack`
  stands". The later word narrows the earlier, and neither place says so. The same sentence stands as in
  force in q-ziw66h how-is-a-trees-cut-read-against-its-work-and-who-proposes-changing-it :20-21, q-jz3mlm
  how-does-a-project-cut-its-work-into-standing-sessions :29-30, q-wit7by
  what-does-a-fresh-tree-under-the-harness-need :19-20, and tickets 01-0090
  standing-sessions-each-answer-for-an-area :37-38, 01-0090.0010
  each-role-of-this-tree-stands-in-a-mechanism-of-its-own :30-32 and 01-0090.0020
  the-cut-is-read-against-the-work :10 and :43. Sure that they meet; how far the narrowing goes, this one
  table or every cut until `/pack` stands, no word says.
  **outcome** told — Метод local_3957f671-041d-4bdc-87d0-19ec79087cfc, as a decision to put to the person

- docs/rfc/01-0090.0020-the-cut-is-read-against-the-work.md:67 — who holds which is "a table
  `| session | roles |`, one row to a session: its name, and the slugs of the roles' mechanisms it holds";
  its *Decided by the person* (2026-11-21) has "a session by its name and the mechanisms it holds". The table
  the person took on 2026-12-25 is `| role | session | zone |`, a row to a role, and sessions.py reads that
  head alone. q-mz6gd4 decision 5's reading, "written session by session", and q-a3cdyd
  how-does-a-session-learn-that-the-file-it-edits-is-in-another-roles-zone :26-27 and :36 ("Open: the
  table's form") say the old form too. The plan's :223 reads the first run against "eight roles on seven
  sessions", as ticket 01-0090.0010 does at :62. The plan is already to be worked anew, for other reasons.
  Sure.
  **outcome** told — Лесник local_641bd2e2-dcf2-4297-bab3-86d88d334815

- docs/questions/q-mro2st…md:41-45 (q-mro2st how-is-a-question-split-into-the-sub-questions-it-needs-before-anyone-answers-it)
  — "proposed in q-7akriw, not decided, that `open` asks of a child whose role differs from its parent's
  whether it is a part or a dependency". Decided the same day, q-7akriw decision 4 (the user, 2026-12-24),
  and built by 01-0011.0100.0070 a-question-says-which-role-answers-for-it. Sure.
  **outcome** told — Лесник local_641bd2e2-dcf2-4297-bab3-86d88d334815

- docs/questions/q-7ebz2f…md:177-179, decision 17 (q-7ebz2f how-do-sessions-on-separate-branches-share-one-question-store-and-one-registry-of-sessions)
  — "the keeper keeps the rules no zone's mechanism owns". Overturned by q-p4sdnv decision 2 (the user,
  2026-12-24): those rules are Метод's, as L13 says; the decision carries no note of it. Sure.
  **outcome** told — Лесник local_641bd2e2-dcf2-4297-bab3-86d88d334815

- The role Хранилище, renamed Лесник (the user, 2026-12-25), is still named as the one who holds or takes work
  now in q-2cbkvs what-must-a-decision-put-to-the-person-carry :58, q-4fj72c
  how-does-a-starting-agent-pick-an-area-that-does-not-overlap-another-sessions :39, q-huss2x :46 (twice),
  q-k4jtum how-is-what-each-player-takes-next-derived :57, q-nls26i :20 ("L13's Хранилище"), q-p7qw6i :63,
  q-r47ntw :41 and q-ye6gr6 :24. Left out as records of a moment: q-p4sdnv :91, q-2t3ukx :31, q-u3466q :26 and
  :38, q-bwmpw6, the register, the evidence, and test_sessions.py and test_maintain.py, where the word is a
  fixture. Every row, the table and the local rule's own rows agree on Лесник. Sure.
  **outcome** told — Лесник local_641bd2e2-dcf2-4297-bab3-86d88d334815 and Голос local_36fafe93-c929-4706-8994-578ddb7ddf60 and Путь local_1b2487c9-f070-4b08-8fac-288d76644878

- docs/questions/q-4fj72c…md:25-26 and :28-29 — "In this tree, the local rule L13: standing sessions are titled
  by role and each works its title's area; one with no title asks the person for its role." L13 now has a
  session hold the role whose row of the table names it, and one no row names ask. The tension the entry
  draws from it, with q-mvd4pi how-does-a-session-take-on-a-standing-role decision 2, stays. Sure.
  **outcome** told — Лесник local_641bd2e2-dcf2-4297-bab3-86d88d334815

- The breaker and the judge are said for every caller alike, where q-p4sdnv decision 6 (the user, 2026-12-25)
  gives them by archetype: one blocking pass for a pass on a schedule and for a program's agent, and a judge
  always for the latter. The texts: .agents/mechanisms/delivery/delivery.md:19-24 and :70 ("the breaker at
  three passes"), .agents/skills/plan/SKILL.md:87-90 ("other work goes to `/implement` unjudged") and :99
  ("trips on the third blocking pass"), .agents/scripts/gw/passes.py:15 and :49 (`LIMIT = 3`). The gap is
  known, q-jmphl2 how-does-passes-py-learn-which-archetype-is-calling holds the building, but none of these is
  bound to it by a straw dog or a TODO. True as they stand for a session with its operator. Sure.
  **outcome** told — Практика local_5101b5af-28f4-4586-8ee3-2e9967c66fa0

- .agents/mechanisms/questions/questions.md:127-128 — "What a role is, and which mechanism keeps roles, is an
  open question of the store." What a role is was decided: three layers, four archetypes (q-p4sdnv decision
  5, the user, 2026-12-25); which mechanism keeps the roles an agent starts with is still open there. The
  sentence before, "The harness has one role, the HITL session", is wrapped to q-p4sdnv already. Sure.
  **outcome** told — Лесник local_641bd2e2-dcf2-4297-bab3-86d88d334815

- docs/tickets/01-0011.0100-the-open-questions-are-kept-by-a-mechanism.md:585-594, decision 49 (the user,
  2026-10-02): an agent "starts with a role, which grants its permissions … and its skill set", with an
  automated wayfinder and a builder as the roles to come. q-p4sdnv decision 5 calls that layer the archetype,
  names four and neither of those two among them, and says nothing of the earlier decision's list or of the
  skill set. A narrowing nobody states; medium, since decision 49's roles may be read as examples.
  **outcome** told — Метод local_3957f671-041d-4bdc-87d0-19ec79087cfc, as a decision to put to the person

- .agents/mechanisms/session/session.md:85-86 — "A setting at its start may lock it to one method", the user's of
  2026-10-22, outside the straw dog after it. The sweep through a05ac097 met it and left it, because that an
  instance sets nothing was then a proposal; it is decided now (q-p4sdnv decision 5: an instance "sets
  nothing and is only shown"). Medium: a lock to one method may be a session's choice of work and no setting.
  **outcome** told — Метод local_3957f671-041d-4bdc-87d0-19ec79087cfc and Лесник local_641bd2e2-dcf2-4297-bab3-86d88d334815, as a decision to put to the person

- docs/questions/q-pbm36t…md:151-154 and :168 (q-pbm36t where-does-whoever-sets-up-or-reads-a-tree-see-everything-a-project-may-set-or-answer-of-its-harness)
  — "What an archetype is … is proposed and put to the person in q-p4sdnv", "where an archetype's values
  stand … is this question's once that is answered", "The archetypes' values wait on what an archetype is".
  Answered on 2026-12-25: q-p4sdnv decision 5 says what it is and decision 6 gives the values and their home,
  "in the local rules beside the dial". Whether all values later leave that file, and how the table shows
  them, stay this question's. Sure.
  **outcome** told — Хранитель local_aa6167bc-b958-466a-bdd3-69e20ec3b0bd

- docs/questions/q-2in6gl…md:33-34 (q-2in6gl does-passes-py-build-let-a-caller-with-no-person-tell-by-its-exit-a-plan-a-judge-cleared-from-one)
  — "Next: once q-p4sdnv says what an archetype is and where its settings stand, `judge` is set there". It
  says both since 2026-12-25; the work goes on at q-jmphl2. And :23-24, "landed work is judged only where it
  is load-bearing, as before", meets decision 6's *always* for a program's agent. Sure of the first, medium
  of the second, which describes a draft not landed.
  **outcome** told — Практика local_5101b5af-28f4-4586-8ee3-2e9967c66fa0

- The header of q-p4sdnv itself, `lean`: "a role is set when an agent starts and grants its permissions, its
  rights over the store and their scope, and its skill set" — one layer of three since its decision 5. q-t4rec3
  what-does-an-agent-that-runs-with-no-person-take-of-a-tree-that-holds-the-method :22 quotes it as what it
  stands on, and q-4fj72c's own lean (:8, :31) has an area granted by the role at its start, where decision 5
  makes a zone the standing role's. Its `asks` mark, 2026-12-24, has no decision left in the body to answer
  but one that is q-mvd4pi's. Medium; a lean is no decision.
  **outcome** told — Метод local_3957f671-041d-4bdc-87d0-19ec79087cfc

- docs/questions/q-7akriw…md, *Not settled by it*: "Who answers for the questions no role holds in this tree:
  q-p4sdnv's" — settled there the same day by decision 2, Метод. Weak: as a pointer it still leads right.
  **outcome** told — Метод local_3957f671-041d-4bdc-87d0-19ec79087cfc

- docs/tickets/01-0011.0100.0090-every-open-question-is-read-for-its-role.md:19-22 — the reading of 2026-12-24
  is written as marks and only the 77 with no zone are read again, "against the table that holds Метод". That
  reading was made before Философ had a row (q-p4sdnv decisions 4 and 7, 2026-12-25), so a question of the
  landscape or of an unnamed assumption that it gave to another role is read by nobody for Философ. q-7akriw
  decision 2 has the questions of a role a part leaves read again. The reading also names Хранилище, a role
  the check now refuses. Medium: no decision says whose zone Философ's was cut from; the sessions'
  confirmation may catch it.
  **outcome** told — Лесник local_641bd2e2-dcf2-4297-bab3-86d88d334815

- Read, and in agreement: AGENTS.md's L13 with local.rules.md's, word for word; the table with the nine rows'
  names; .agents/mechanisms/session/session.md *The table of roles*, questions.md *Which role answers*, the
  questions skill and QUESTION-FORMAT.md, architecture.md *Question store*, with q-7akriw decision 1;
  .agents/skills/conclude and recall; the glossaries, the edge records, product.md, README.md and .claude by
  search for role, zone, archetype, breaker and the roles' names; the six open tickets of the split with
  q-7akriw decisions 2 to 5, and q-d2ri7o, q-exn6pu, q-2besbt, q-mm32gz, q-kp6t2g, q-t7qsuq, q-6o7mp6,
  q-wraf5s, q-k4jtum but for its line above, and q-mvd4pi, whose decisions did not move. A shared skill edited
  by the keeper (q-p4sdnv decision 3) agrees with q-ja5mp4, q-ziw66h, q-mz6gd4 and q-a3cdyd. Not read whole:
  the evidence files, the register, docs/research, docs/cases, the closed tickets and plans; the scripts by
  search only.
  **outcome** no drift — what was read agrees, the items above aside

- docs/questions/q-bsd3ga-which-forbidden-actions-does-the-host-refuse-instead-of-trusting-the-agent.md:34-37 —
  a deletion outside the project, in Cursor: q-oi2hoi
  how-does-cursor-refuse-an-agents-command-that-deletes-a-folder-outside-its-project-a-helpers-command
  "which waits on their three choices" — against that question's decisions 1 to 3 (the person,
  2026-12-24) and 4 and 5 (2026-12-25). Sure. Repair: "whose choices they took on 2026-12-24 and
  2026-12-25, its decisions 1 to 5; turned on nowhere yet". Clean in git; Хранитель's.
  **outcome** told — Хранитель local_aa6167bc-b958-466a-bdd3-69e20ec3b0bd

- docs/rule-failures.md:50, the entry *An agent's command deleted the user's own folder, and its report
  did not say so*, proposed amendment: "asked for by the person on 2026-12-24 for Cursor alone, and
  waits on their three choices there" — the same staleness against the same decisions of q-oi2hoi
  how-does-cursor-refuse-an-agents-command-that-deletes-a-folder-outside-its-project-a-helpers-command.
  Sure. Same repair. Clean in git; Хранитель's.
  **outcome** told — Хранитель local_aa6167bc-b958-466a-bdd3-69e20ec3b0bd

- docs/tickets/01-0010.0125-the-host-blocks-what-a-rule-forbids.md:47 "It is built in four slices" and
  56-60, which acts, on which hosts, "are that question's still" — the ticket names nowhere its fifth
  slice, 01-0010.0125.0050 cursor-refuses-a-deletion-outside-its-project, which calls itself "its fifth
  slice and the first of its acts off the ladder" (its line 19), one act on one host being decided at
  q-oi2hoi how-does-cursor-refuse-an-agents-command-that-deletes-a-folder-outside-its-project-a-helpers-command.
  Fairly sure, minor: the four are the split approved on 2026-10-26, true as dated. Repair: after "are
  that question's still", add that one act on one host is decided there and built by the fifth slice,
  linked. Clean in git; Хранитель's unit.
  **outcome** told — Хранитель local_aa6167bc-b958-466a-bdd3-69e20ec3b0bd

- docs/questions/q-pkpo3l-what-does-the-harness-cost-and-save-counted-rather-than-guessed.md:38-43, form
  drift in the entry: **Open** still lists "the proxies for what it saves" and names as the settled part
  only q-vb4cfy what-did-each-day-cost-in-tokens-and-what-did-it-produce's, while decision 1 (the person,
  2026-12-25) fixed the main number, the share of the spend that went into results accepted and still
  standing a month later, with the person's corrections beside it. The list does not say what the
  decision took off it. Fairly sure. Which of the align's points are thereby closed is a reading, Путь's
  to make; clean in git.
  **outcome** told — Путь local_1b2487c9-f070-4b08-8fac-288d76644878

- docs/tickets/01-0010.0168-the-harness-measures-what-it-costs-and-saves.md — the Outcome, "the tokens
  and the human turns a unit of work costs", and *The align this ticket owns*, "**The unit of work** the
  costs are counted against" and "**The outcome proxies**", as wholly open: against decision 1 of
  q-pkpo3l what-does-the-harness-cost-and-save-counted-rather-than-guessed, which the ticket nowhere
  names. Sure that it is silent on it. Beside it, a fact and no decision: "a trend that starts at the
  harness's first session" and "it can start from the first session, read back" (41-42) no longer hold
  on this machine, whose Claude Code transcripts begin 2026-12-22. Repair: name decision 1 at the head of
  the align's list and strike what it settled; the trend's start with it. Clean in git; Путь holds the
  question, Практика the tickets. An earlier sweep (2026-12-10) met other lines of this ticket.
  **outcome** told — Путь local_1b2487c9-f070-4b08-8fac-288d76644878

- docs/questions/q-vb4cfy-what-did-each-day-cost-in-tokens-and-what-did-it-produce-by-kind-of-output-drawn-as-charts-one-above.md:102-104
  — "Agreed (the person, 2026-12-04, «Yes, as recommended») and built: a feature is counted as a ticked
  acceptance criterion; ... whose slope is the yield" — narrowed by decision 1 of q-pkpo3l
  what-does-the-harness-cost-and-save-counted-rather-than-guessed, whose *Not* is "output counted per
  token, whose units differ in size and grow by bulk", and q-vb4cfy does not say so. The charts may
  stand; the yield as the measure of efficiency does not. Fairly sure. Repair: one sentence there naming
  decision 1. Clean in git; Путь's.
  **outcome** told — Путь local_1b2487c9-f070-4b08-8fac-288d76644878

- docs/questions/q-ojs4jd-what-is-the-harnesss-product-roadmap-which-of-the-products-answers-come-next-in-what-order-by-whose.md:20
  and decision 4 (102-103), "The first milestone: at least 20% fewer tokens a turn on the harness's own
  text", stand with no note, while the same body (61-65) has the person call it «это же костыль» on
  2026-12-25 and the milestone to be worded anew. docs/roadmap.md:9 carries the row, which the path prints
  at a wake, and is not wrapped. No contradiction: the entry says the row stands until the new wording is
  decided. But both are text an open question will change. Fairly sure. Repair: decision 4 says it is to
  be worded anew, by whom and when; the row is bound to q-ojs4jd as a straw dog, if the table's reader
  takes the wrapper, which I did not try. The new wording itself waits on the person. Clean in git; Путь's.
  **outcome** told — Путь local_1b2487c9-f070-4b08-8fac-288d76644878

- docs/questions/q-u3466q-how-many-tokens-does-the-replys-form-cost-the-rules-every-session-reads-and-what-each-reply-prints-and.md:13
  and 56-66 — the person is still asked for option 1, "the rules side of the milestone", recommended —
  against q-ojs4jd what-is-the-harnesss-product-roadmap, "nothing more is cut for its sake" (65), written
  after the person's word of 2026-12-25. That sentence is no numbered decision and may be the writer's
  inference, so moderately sure. Whether the cut is still wanted on another ground, or the wait is taken
  off, is the person's; Голос is to put it anew or withdraw it. The sweep of 2026-12-23 met option 2 of
  the same wait, since mended. Clean in git.
  **outcome** told — Голос local_36fafe93-c929-4706-8994-578ddb7ddf60

- docs/questions/q-ecxzr5-which-numbers-say-what-the-harness-gives-so-that-the-product-document-carries-them-and-the-front-page.md:24-29
  — the candidate "what a unit of work costs and what it saves" and "q-pkpo3l's ticket is Planned, its
  align not held" lag decision 1 of q-pkpo3l
  what-does-the-harness-cost-and-save-counted-rather-than-guessed, which chose the number, its first
  baseline to be read after 2027-01-28. Moderately sure; that no figure exists yet stays true. The file
  holds another session's uncommitted change: to be told, not written.
  **outcome** told — Продукт local_2f2b7d3e-d41e-4d85-8d1a-a23ae44e60a9

- The breaker's and the judge's values by archetype, decision 6 of q-p4sdnv
  what-is-an-agent-role-and-which-mechanism-keeps-roles (the person, 2026-12-25: three blocking passes for
  a session with its operator, one for a pass on a schedule and for a program's agent, a judge always for
  a program's agent), against texts that give one value to every caller:
  .agents/mechanisms/delivery/delivery.md:19-24 and 70, "A judge reads only load-bearing work", "a third
  such pass", "the breaker at three passes"; .agents/skills/plan/SKILL.md:87-90, "other work goes to
  `/implement` unjudged", and 99, "trips on the third blocking pass"; .agents/scripts/gw/passes.py:15
  and 49, `LIMIT = 3`. Sure. Not built, and q-jmphl2 how-does-passes-py-learn-which-archetype-is-calling
  says so, but none of the three carries a straw dog or a `TODO` naming it. Repair: bind each to q-jmphl2;
  the values are changed when it is built. Clean in git; Практика's. The reader of the decisions on roles
  may have it too.
  **outcome** told — Практика local_5101b5af-28f4-4586-8ee3-2e9967c66fa0

- local.rules.md:83 — L9, the voice, is wrapped `<straw-dog question="q-7gxrgs">`, but q-7gxrgs
  how-does-core-ship-a-default-answer-a-project-may-replace no longer asks of the voice: its title was
  reworded in this range and its body says "The voice is no such default: core holds none, and it stays in
  the project's local rules" (the person, 2026-11-17, q-53jkvy
  is-the-voice-a-reply-speaks-in-its-own-mechanism). No answer to it will change the rule. Fairly sure.
  Repair: take the wrapper off, or bind it to another question if one is still to change it. Clean in git;
  the local rules are Хранитель's, the voice Голос's.
  **outcome** told — Хранитель local_aa6167bc-b958-466a-bdd3-69e20ec3b0bd and Голос local_36fafe93-c929-4706-8994-578ddb7ddf60

- The landed decisions other than those on roles, read and in agreement: q-oi2hoi's five against the
  hosts edge's rows on the guard, cursor.md, claude-code.md, codex.md, its ticket and RFC and the script's
  head (harness.md and the edge's older lines are other items' here); q-s6ngtr
  what-keeps-the-rules-from-only-growing decision 1 against L13, S10 and the tickets of 01-0090; q-32otep
  how-strong-a-model-does-each-kind-of-work-need decision 1; q-2cbkvs
  what-must-a-decision-put-to-the-person-carry against AGENTS.md v159; q-udtp6h
  does-a-plan-show-before-it-is-built, whose rule did not land and `/plan` is unchanged; q-6ezmbo
  does-working-under-the-harness-deliver-software-better. No new decision of the person's was found in
  q-5kuknk, q-hl5hs3, q-sq3owg, q-pbm36t, q-es7irh and q-5jcptm. docs/product.md's A39 was brought to
  q-pkpo3l's decision 1 by 46f6d061, after this sweep's end, and pain 2 with README's "costly or slow"
  is asked at q-5wbvz6 what-is-a-projects-product-document-to-the-method. Not read: the evidence files'
  diffs save those of q-oi2hoi, q-ojs4jd, q-pkpo3l, q-s6ngtr and, in part, q-udtp6h and q-6ezmbo;
  q-5jcptm's own decisions; decision 12 of q-yyr5br; rule-failures.md past a search; done tickets and
  RFCs, docs/research, and earlier sweeps past a search for these questions. No test was run.
  **outcome** no drift — what was read agrees, the items above aside

- session at parts: one row lags. sessions.py now reads the project's local rules (`LOCAL_RULES`, :768;
  `roles`, :789), moved by bab5d171, ticket 01-0011.0100.0070 a-question-says-which-role-answers-for-it,
  and session.md:76 says so in prose, but its table *Relies on, and does not own* (:149-162) names no
  `local.rules.md`. The debugging doc (:52) and the delivery doc (:111) both carry that row for the same
  file. Strong. With it, weaker: the tests of `roles` are `TheRolesTable` in
  .agents/scripts/gw/test/test_questions.py, while session.md:143 gives test_sessions.py alone;
  questions.md:176 names the like case in the other direction. Proposed, in the relied-on table:
  "| the project's local rules, for the table of the tree's roles | `local.rules.md` | the project |";
  and at :143 "`.agents/scripts/gw/test/test_sessions.py`; the table of roles', `TheRolesTable` in
  `.agents/scripts/gw/test/test_questions.py`".
  **outcome** told — Лесник local_641bd2e2-dcf2-4297-bab3-86d88d334815; session at parts is left unmarked until the row is added

- questions.md:125 "An agent's rights over the store come from the role it starts with, which also grants
  its permissions and its skill set", unwrapped, and session.md:86 "a role may grant its skill set and
  rights", under the straw dog of q-p4sdnv what-is-an-agent-role-and-which-mechanism-keeps-roles. That
  question's decision 5 (the person, 2026-12-25) makes the archetype what an agent starts with and the one
  layer that holds settings, what it may read, write and send among them; a standing role "sets no dial and
  no judge"; refused with it, "two senses of one word left". questions.md now holds both senses:
  :59 *Which role answers* is the standing role, :125 the archetype. Middling: the same doc's :126 "The
  harness has one role" is wrapped and still true of what is built. Proposed: "come from the archetype it
  starts with" at :125. Whether an archetype also grants the skill set decision 5 does not say, so that
  half is asked, not written.
  **outcome** told — Лесник local_641bd2e2-dcf2-4297-bab3-86d88d334815

- q-gvq7fs what-does-a-changed-answer-do-to-what-stood-on-it-and-who-judges-which carries `asks` the person,
  2026-12-09, and has no body at all; it is the one asking question with no `Where it stands`. The questions
  skill: "what is asked stands in the entry's `Where it stands`, written before the mark". So the wake puts
  to the person a wait whose options nobody can read. Strong. The mark is an uncommitted line of another
  session's. `questions.py --check` cannot see it: `_unstated` reads only questions with an owner. What is
  asked is not in the store, so the repair is its session's: write it, or `unask`.
  **outcome** told — Лесник local_641bd2e2-dcf2-4297-bab3-86d88d334815

- questions.py --check: no diagnostic; 40 findings. 36 pairs that may be one question, four of them new
  since a05ac097, by the same check run over that commit's files: q-2besbt
  how-does-a-project-that-already-has-roles-come-to-mark-its-questions with q-7akriw
  who-marks-a-questions-role-when-and-what-does-a-recut-of-the-roles-do-to-the-marks; q-7akriw with q-exn6pu
  how-are-a-roles-marks-rewritten-when-the-role-is-renamed-or-merged-into-another; q-6o7mp6
  does-a-session-act-on-the-heads-of-its-role-when-the-window-lists-them with q-kp6t2g
  how-does-the-window-show-a-session-what-is-of-its-own-role; q-kp6t2g with q-t7qsuq
  what-does-the-window-show-first. None is one question: the first two are a child with its parent, the
  last two are children of q-dhrg3r what-does-the-window-show-once-the-open-questions-outgrow, each with a
  ticket of its own. q-vo5njx is-a-judge-at-verify-shown-to-tell-a-right-result-from-a-wrong-one still has no
  rung, told by the pass of 2026-12-17 and changed uncommitted by another session. Three findings are of the
  new kind, 296 open questions no role holds (276, 15 and 5 under the three roots): the doc has the check
  find these and refuse none, and ticket 01-0011.0100.0090 every-open-question-is-read-for-its-role is their
  work.
  **outcome** no drift — the four new pairs are each two questions; the missing rung of q-vo5njx is-a-judge-at-verify-shown-to-tell-a-right-result-from-a-wrong-one was told by earlier passes, and the no-role lines are the work of 01-0011.0100.0090 every-open-question-is-read-for-its-role

- docs/sessions/rows, for the pass to commit under S3 (the maintain pass keeps the rows): the removals of
  local_25fd1ee1-73e8-43e1-b3f1-d2e9780296ec, ended 2026-12-16, and
  local_cf070f1f-475e-40f8-bb61-f9259dc084e5, ended 2026-12-17; and
  local_6c0de9fa-9269-416b-a09b-05412c2e7221, ended 2026-12-23, never committed. The other changed or new
  rows read running and stay out.
  **outcome** repaired — committed with the pass (S3)

- questions at parts and output, session at output: agree. Read: questions.md, session.md, QUESTION-FORMAT.md,
  the questions, conclude, recall and commit skills and pre_commit.sh whole; the diffs since a05ac097 of
  questions.py and sessions.py; MECHANISM-FORMAT.md; the 16 rows. The new role paragraph, moments and format
  line say what the code does: the mark written only as a difference, the refusals, the roles a call prints,
  the session it names. pre_commit.sh now holds S5's words, the last sweep's finding mended. The straw dogs
  the conclude skill gained on q-mvd4pi how-does-a-session-take-on-a-standing-role match its decision 4.
  `sessions.py --check` and `mechanisms.py --check` give no diagnostic. Of the 44 open or changed entries
  moved since the mark, headings and parts were read for all, bodies for eight. Not read:
  mechanism-shape.md and its rules in full, test_questions.py beyond its new test names, the other entries'
  bodies, evidence files, session records (none is new). No test was run.
  **outcome** no drift — the levels agree with what governs them, the items above aside
