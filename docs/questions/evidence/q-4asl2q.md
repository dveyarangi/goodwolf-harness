# Evidence of q-4asl2q

- **record of** what happened

## Two recipients' restructurings, read from their git and records, 2026-12-09

Read by two read-only subagents, one tree each, briefed with the person's account and asked for
what contradicts it too. Citations are the recipients' paths and commits.

**The person's account** *(the person, 2026-12-09)*: fimonitor and game-delta went the same way —
a quick prototype, then the work bogged down, then the person called for a refactoring, and a
storm of problems began; not because the problems were new, but because the agents dug in
everywhere at once instead of laying out a roadmap. A guess, not a decision: lay a refactoring out
so it advances beside the product's path and is led by it; a stage needs safety and robustness
when it comes, and at the start a seam marked in the architecture is enough; perhaps noticed
automatically when its time comes; perhaps `/review-architecture` revived for it.

### fimonitor (D:\Dev\AI\fimonitor)

- **Prototype**, 11-15 to 11-18: 14 tickets closed; the harness installed in the first commit
  (88393b3), 164 of 210 commits on 11-16/17 records. Code at f408fbf: ~11.0k lines, 23 flat files.
  Six tickets of that time still read In progress.
- **Before the call**, 11-19 to 12-05: 39 commits, 3 of them code, no ticket closed — the records
  are operations (the strap dropping off Bluetooth, keeping collectors alive, the machine's
  health). No complaint of slowness is recorded. Delivery was speeding up just before the call:
  five tickets closed on 12-06/07, 21 code commits. Code at b033277 (12-07): ~24.8k lines, 37
  files, four over 1000 lines.
- **A seam marked and never built**: the collector writes only through the back end, in
  architecture.md since 11-16; 01-0120 collector-sends-to-back-end Planned since 11-16,
  `collector.py:27` still imports the store.
- **The call**, 12-07T22:17Z, opened as q-af5u7j (an app made of a module per device): the app is
  to be passed on to others, so it must be modular — paraphrased in
  `docs/questions/evidence/q-af5u7j.md:7`. The word *refactor* stands nowhere in its records; it
  was framed as generalising for other people.
- **What opened in ~24 h**: 16 load-bearing questions, 12 still open; five tickets (01-0370 to
  01-0410), none implemented; zones 10 → 12; 11 session rows running; 266 commits, product work
  going on beside it throughout. 01-0370 adapter-half-derives-in-the-service went through 17 judge
  passes (24 commits to its RFC) and is still unbuilt. An edge withdrawn five minutes after it
  landed (a6cd13a, ab45237); a settled place for devices flipped three times; the vocabulary
  renamed mid-flight.
- **What surfaced**: mostly defects already there, found by four `/impact` passes in one day
  (`docs/questions/evidence/q-tz2d3x.md` :38, :71, :124, :227 — agents open the store directly,
  the route guarded by a Host check alone, the starter's fixed list serving six uses, the strap's
  adapter buried in the collector), and scope grown through review; little new breakage.
- **The person's objection**, recorded at `docs/questions/evidence/q-tz2d3x.md:259-264`:
  «почему вдруг щитшторм проблем? у нас же работала система, и ты вдруг лезешь во все крайности.
  нужен инкрементальный план», then «а инфраструктура адаптеров уже готова? и трей это вообще не
  твоя работа». The record's own diagnosis: the cut had pulled the whole end state into its first
  tickets. An ordered roadmap landed only after it, 7b7af7d (`docs/edge/adapters.md:146`), and
  q-33gytj asks for steps that each leave the system running. No roadmap in `docs/product.md`;
  `local.rules.md:100` reads "the roadmap, none yet"; no cap on work in progress.
- **Rule failures of 12-08** (`docs/rule-failures.md:337-551`): nine, most of friction between
  sessions; two of planning — an RFC shown ready while its last judge pass still found holes, and
  one family of gaps patched alone pass after pass; the person's addition at :519: a decision that
  breaks something else, or a hole that comes back, hints at a missing load-bearing decision.

### game-delta (D:\Dev\workspaces\games_workspace\game-delta)

- **Prototype**, 11-05 to ~11-10: the flight prototype in three slices
  (`docs/questions/q-74syfw-what-gets-built-first.md:19`); ~9.0k lines at f13c5c3. Then ~19.5k by
  11-14, tunnel.gd 1620 lines, after nine standing sessions started on 11-11 (178 commits a day).
- **Signals before the first restructuring**, `docs/sessions/orchestration-report-2026-11-15.md`:
  68 of 231 paths written by two or more sessions, architecture.md under 12 session ids (:143);
  master red 5–6 times (:76); 13 of 25 closed tickets without an RFC (:68); local rules 46 → 175+
  lines (:102); the suite ~40 minutes (:113); a session: most of its turn goes to coordination
  (:180). Twelve rule failures 11-10 to 11-15. The phone at ~1 FPS (11-10, 11-13).
- **Restructuring A — the code's cut**, 11-15 to 11-20, *(the person, 11-15, «да»)*: every file
  sessions write together cut to one owner, one file at a time, the suite after each; laid out as
  five ordered steps in `q-y446pq`; finished 11-20 (48fb3c1, 52abd11, e0d303c); architecture.md
  split by owner (a9d7b99). Rule 97edc01: two sessions writing one file is the sign to refactor
  the boundary between them. Product work nearly stopped during it; tunnel.gd did not shrink
  (1638 → 1830 in the working tree now).
- **Restructuring B — the frame**, 11-28, five decisions accepted whole (`q-frcyd7`:31) and split
  across five sessions at once (:18-27): 01-0550 work-that-can-wait-never-lengthens-a-frame, RFC
  in six stages, one landed (6ffa354), the ticket still Planned; 01-0530
  the-tunnel-ahead-is-grown-off-the-frame not started; 14 questions opened on 11-28, eight
  load-bearing or feature questions still open; all nine sessions running. Product work went on
  (35 product commits on 11-28/29). What surfaced: old performance debts measured for the first
  time, a profiler hang from worker threads, two test runs at once, a level added to the frame
  check unasked, the shared tree against worktrees, roles reshuffled. Session work stopped on
  11-30; since then only the nightly sweep commits, with 24 game files uncommitted.
- **Seams**: architecture.md on 11-07 named no module seams inside the game; seams between areas
  appeared only during the cut (3359baf). No roadmap anywhere in the tree.

### Across the two

- The staged restructuring finished (game-delta's cut: five ordered steps, the suite after each);
  the two laid out as an end state handed to many sessions at once did not (fimonitor's modules,
  game-delta's frame).
- The storm was mostly the method's own review — `/impact` and the judge passes — run over the
  whole end state at once, each hole it found becoming a question, a rule or a ticket, with
  friction between many sessions on top; little was breakage in running code.
- In neither tree did a roadmap order the restructuring; product work ran beside it, not leading
  it.
- A seam was marked once and left unbuilt for three weeks (fimonitor's collector through the back
  end); where none was marked (game-delta), the seams were drawn under pressure.
- What preceded each call, and could be read by a machine: files written by two or more sessions
  (game-delta already treats this as the sign); files past a thousand lines and growing; a seam in
  the architecture with no code behind it; a suite growing past what a session waits for. In
  fimonitor the call came from a product need — passing the app to others — not from a slowdown.
- `/review-architecture` was used in neither tree.

Thin: why each tree went quiet (fimonitor 11-19 to 12-05, game-delta 11-17 to 11-27 and since
11-30); fimonitor's call is kept only paraphrased.
