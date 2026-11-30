# Evidence of q-rlms4p

- **record of** what happened

## The trial's route, carried out 2026-10-13

6. **The trial runs in frost_map, updated first** *(the user, 2026-10-12)*: frost_map takes the
   core that carries the rule, and the pointers are brought to the form there, in its own code and
   architecture, under its own switches — not on paper from here. The queue's hold on frost_map's
   update until the releases chain is set aside for it; frost_map stood at `6586a6b` already,
   updated by its own session (its `a2d05ca`) while the queue still said `2c733f0`.
7. **A fresh session in frost_map brings the pointers to the form** *(the user, 2026-10-12)*: this
   session writes the rule and updates frost_map; a session opened there is given the task alone and
   works from the installed rule, so the trial shows whether the rule reaches an agent that did not
   write it, and where it stumbles is a finding for the rule. frost_map's own switches hold there,
   `commit=ask` among them.
8. **frost_map takes the rule from the published repository** *(the user, 2026-10-12, at stage 2)*:
   a recipient takes core only from a source of the name it announces, so frost_map updates with no
   `--from` once this session's work is published, its repository line staying the URL.

## Evidence — the trial, 2026-10-13

frost_map took core `goodwolf-harness@f0fae24` in its `cb9072a` *(the user, 2026-10-13)*. A fresh
session there was given the task alone and worked from the installed rule; its report was brought
here by the user, and its diff, uncommitted under frost_map's `commit=ask`, was read here the same
day.

- **What it did.** The 13 comments that pointed at the architecture now carry 15 pointers to seven
  names. Five rules had no name and got one, each by bolding words already opening the paragraph or
  by splitting a paragraph at a bold already in it; one sentence's order turned, *That statement is
  the page's introduction* to *The page's introduction is that statement*. Every name is a bold lead
  the architecture holds word for word, read here with the record's lines joined. Its typecheck,
  build and 83 unit tests passed; the browser suites were not run.
- **Not a rule failure.** The rule arrived with the update and every comment predates it.
- **Where the rule left it guessing**, in its words reduced:
  1. Whether a bold phrase inside a paragraph is a name — read strictly as the paragraph's lead, so
     it split paragraphs; three splits would be unneeded otherwise.
  2. Whether a lead naming a paragraph that holds several rules names each of them.
  3. A phrase two rules back, one in an unnamed paragraph (`App.tsx:260`) — it could not choose,
     and left the phrase with no pointer.
  4. Whole on one line runs one pointer to about 135 characters, past the ~120 the files use; the
     same name wraps in the Markdown, so an exact-text check must join lines first.
  5. The old pointers carried the decision's date; the form has no place for one, so the dates were
     dropped, the architecture still holding them.
  6. A pointer to an RFC — the rule speaks of the architecture and ADRs only; left alone.
  7. Eighteen `(user, date)` comments back rules the architecture also states; outside its brief.
  8. The collector, a second repository: its docs check refuses `docs/` paths in its code, and the
     path from the tree's root is unclear across two repositories; left alone.
