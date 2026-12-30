# q-p7qw6i What does a drawing of the work show — its groups, their subgroups and which pulls which — and by what instructions is it drawn, so that the roadmap and the server's map reuse them?

- **record of** what it intends to become
- **part of** q-pcnqd5
- **state** open
- **rung** development: the whole product
- **opened** 2026-11-24T22:29:17Z
- **struck** 1, last 2026-12-10T16:21Z

## Where it stands

The person wants to see the work better — not only its areas but the subgroups within them and
which pulls which — and the instructions that make a good drawing are to be reused for updating the
roadmap and, once the web server comes, for the roadmap as a slice of an interactive map of the
project's structure and knowledge (the user, 2026-11-25).

Agreed: the drawing taken is a board, for now and not for good ("ммм ну пока пусть будет такая
доска", the user, 2026-11-25) — a row a group, a column the state, colour repeating it, a pull
named on the card that waits and counted on the card that holds. Its rules are a shelf of
`/pathfinder`, [BOARD.md](../../.agents/skills/pathfinder/BOARD.md) (the user, 2026-11-25,
decision 1). The cards are derived from the store and no list of them is kept (the user,
2026-11-25, decision 2).

What the records do not give: a card's short name in the person's words; a root left to fall by its
majority to a row it has little to do with (evidence: *The cards derived, not kept — 2026-11-25*);
and pulls between questions, of which few are written, so a subgroup with no ticket pulls nothing
on the board (evidence: *The first drawing, 2026-11-25*).

A second form was tried on this tree, 2026-12-10, learned from another tree's board on the person's
word: some twenty boxes, each a piece of work or a wait, run left to right to a goal; what reaches no
goal stands below; four colours say who it waits on (evidence: *The second drawing, rows running to
goals — 2026-12-10*). It shows what the first could not, which work leads where and what holds the
most; its links to goals are the drawer's reading, since the records write none.

Agreed: the second form takes the first's place, and the server is to show it (decision 3); a script
draws it, and where the records lack a mark for it the mark is added, so that nothing on the board is
written by hand (decision 4). No server runs yet: it is
[01-0010.0250.0030 a-session-in-a-worktree-opens-a-question-through-the-coordinator](../tickets/01-0010.0250.0030-a-session-in-a-worktree-opens-a-question-through-the-coordinator.md),
Planned, behind
[01-0010.0250.0110 the-questions-live-on-a-branch-of-their-own](../tickets/01-0010.0250.0110-the-questions-live-on-a-branch-of-their-own.md)
and the work ordered before that; the script's page is what it will show.

Tried, 2026-12-10: a script outside the tree drew the board from the records, two marks fed to it from
a file of its own, and gave nearly the board accepted (evidence: *The board drawn by a script —
2026-12-10*). The records already give a box's content, its colour, the arrows between tickets and what
each holds. Colour needs no mark: of 47 questions asking the person, 14 hold something up — a ticket is
theirs, or other work or a goal depends on them — and those alone are drawn as a wait.

Agreed: the two marks the records lack are added (decision 5) — a name on a question, which makes it a
box every open question under it counts into, down to the next named one; and each milestone a
question of the store, which what leads to it is named under as what it depends on, so every arrow on
the board is one kind of mark. The store's calls already bear the second: an open dependent is marked suspect
by a session's judgement alone, and `--check` reports a milestone closed while a question it
depends on is open.

A box whose open questions have neither a ticket nor a wait is drawn white, *to be unfolded*, never as
free to take: on a trial over all 269 open questions such boxes had read as work (evidence of
[q-ojs4jd what-is-the-harnesss-product-roadmap](evidence/q-ojs4jd.md): *The open questions hung on milestones, 2026-12-11*).

Open: how the same instructions update the roadmap; the language of the names where a tree has none
said.

Next: the name is Лесник's to add to the entry; the script with its tests, BOARD.md's new text and
the roadmap's link to a milestone's question are the path's, once the person has said which
milestones stand. Until then one text contradicts decision 5, a milestone's work still read there from the answers
it serves: the pathfinder skill's *The roadmap*, whose new text waits on the person at
[q-ojs4jd what-is-the-harnesss-product-roadmap](q-ojs4jd-what-is-the-harnesss-product-roadmap-which-of-the-products-answers-come-next-in-what-order-by-whose.md). The trial script stood in a
temporary folder and is gone, 2026-12-23: the script is written anew from the evidence.

## Decisions

1. **The board's rules are a shelf of the pathfinder skill**, for as long as the board is the drawing
   taken — the agent's text, accepted by the user, 2026-11-25: "принимаю правила".
   → [BOARD.md](../../.agents/skills/pathfinder/BOARD.md)
2. **The cards are derived and no list of them is kept** — the user, 2026-11-25: "Карточки выводить,
   списка не хранить - принято". → [BOARD.md](../../.agents/skills/pathfinder/BOARD.md)
3. **The second form is the board, and the server is to show it** — the person, 2026-12-10: «доску
   принимаю, надо сделать чтобы сервер ее умел показывать». Not: the first form, whose rows were the
   product headings its questions reach.
4. **A script draws the board, and marks the records lack are added so that it is derived and not
   written by hand** — the person, 2026-12-10: «нам нужно не только описание, но и скрипт который
   генерит такую борду. однако, если механических меток не хватает, надо подумать какие добавить,
   чтобы ее таки можно было ВЫВОДИТЬ а не писать ручками». Not: the path keeping a record of names
   and goals; waiting for the server.
5. **Two marks are added: a name on a question, and each milestone a question of the store** — the
   agent's proposal, the person, 2026-12-11: «да». Not: the product answers a milestone serves, which
   lead to none of the work the first milestone stands on.

Evidence: [q-p7qw6i](evidence/q-p7qw6i.md)
