<p align="center">
  <img src="https://github.com/dveyarangi/goodwolf-harness/raw/main/goodwolf.webp" alt="GoodWolf — a wolf amid a web of linked nodes" width="240">
</p>

# GoodWolf Harness

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](https://github.com/dveyarangi/goodwolf-harness/blob/main/LICENSE)
[![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-3776AB?logo=python&logoColor=white)](#use-it-instructions-for-your-agent)
[![Dependencies: standard library only](https://img.shields.io/badge/dependencies-stdlib%20only-brightgreen.svg)](#use-it-instructions-for-your-agent)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-supported-D97757?logo=claude&logoColor=white)](#use-it-instructions-for-your-agent)
[![Codex](https://img.shields.io/badge/Codex-supported-412991?logo=openai&logoColor=white)](#use-it-instructions-for-your-agent)
[![Cursor](https://img.shields.io/badge/Cursor-supported-000000?logo=cursor&logoColor=white)](#use-it-instructions-for-your-agent)
[![Last commit](https://img.shields.io/github/last-commit/dveyarangi/goodwolf-harness)](https://github.com/dveyarangi/goodwolf-harness/commits/main)

GoodWolf develops two things at once: your project, and the way you and your agents work on it.
Work with an agent comes apart over time: the memory fills with clutter, the instructions stop
being followed, the goal slips. GoodWolf keeps one true memory in your own files, brings each
instruction to the moment it is for and amends the ones that fail, holds the goal while it moves,
and puts you where the work needs you or where you choose to be. On it you build your own method —
for code, study, research, a diary. Software development is the first method built on it, and the
one it is tested by.

*The deeper the woods, the meaner the wolves*, says the proverb. Every session makes the woods
deeper, and an agent walks in cold every time. This is the other wolf, the one that knows the
woods. The cost comes in four ways:

- **The agent is ineffective.** It calls work done that isn't, or isn't what you meant.
- **The agent is costly or slow.** Tokens and time go on rediscovering what it already knew, and on
  redoing what it got wrong.
- **You are in the wrong place.** Decisions that matter get made without you, or you end up
  approving every step and babysitting work the agent could carry.
- **You can't tell what works** — neither in your own project nor in what you are offered.

GoodWolf answers all four from your own files: plain Markdown and a few standard-library Python
scripts, in Claude Code, Codex and Cursor. Fewer steps, each more precise: at every step the agent
knows what is needed now — which rule, which record, which question — and does that, not the rest.

## It works, or it seems to work

If your project keeps rules, plans and a memory of its own, the question is whether they work, and
a project rarely checks that about itself. So each strength below ends with a check, in italics,
for your agent to run on your own project; whatever comes back wrong is what GoodWolf is for. The
study under [*Where you start*](#where-you-start) answers in numbers from your own repository —
run it before you decide.

## What sets it apart

**The agent reads by where you are, not by what looks similar.** No vector database, no similarity
search. The open questions form a tree, each kept with where the thinking got to. Before every
reply the agent reads the part of the tree around the question you are on; a session starts from
where the work stopped, at which step and why. "Continue" is enough. Whatever you say in passing
lands under its question and comes back with that topic.
*In your project: start a fresh session and ask where the work stands. How much does it read, and
is its answer right? And your last stalled piece of work — is the reason it stopped written
anywhere?*

**When a document and the code disagree, its kind says which one is fixed.** Every written thing in
the project is one of four kinds:

| the document says | who is right | when they disagree | for example |
|---|---|---|---|
| what it intends to become | the document, until the code gets there | the code moves toward it; the document is done once they match | a ticket (one piece of work and its criteria), a plan, an open question |
| what must always hold | the document, always | the code is fixed; the document changes only by a decision | the architecture, the glossary |
| what exists | the code | the document is brought back to the code: rebuilt by a script where one can, rewritten by hand where none can | the ticket list, a check's report |
| what happened | neither — it is past | nothing is fixed | a session record, a finished ticket |

So an architecture decision binds the code until you decide again: code that drifts is brought
back, never the decision bent to fit. Every fact has one home and every decision links to what it
rests on, so when an answer changes, what stood on it comes up. A disagreement is repaired where a
session meets it; `/maintain`, scheduled with your host, sweeps for the rest.
*In your project: pick a decision your docs record — does the code still follow it? When were the
docs last checked against the code?*

**An instruction has a life, from its writing to its amendment.** A rule is written once and copied
by script to wherever it is read; a check fails the moment a copy drifts. Text written while a
question is open is tied to it and comes up for rewriting when it is answered, so "for now" does
not quietly become "always". A rule the agent ignored becomes a record, and the rule is amended in
the strongest form that will hold — a check, a hook or a gate where one can, a rewording where none
can. Your own overrides go in `local.rules.md`, read after the shipped rules and kept through every
update.
*In your project: when a rule last changed, did every copy of it change? How much of your docs
says "for now", and what would tell you it no longer holds? Do the gates your rules name all run,
and does each check what its rule claims? What share of your fixes did a person find, not a check?*

**You where it matters, and nowhere else.** GoodWolf works for what you and your agents do
together, not for the agent alone. Where the work needs you — a decision whose mistake would break
several parts, one that cannot be undone, what the project is for and what comes next, a change in
the way of working — or where you choose to be. You draw the line once, on a ladder ordered by how
far a decision reaches: below it the agent acts, at it or above it the agent brings you the
options with its recommendation, and you decide.
*In your project: take your last twenty merged changes. Which decisions did an agent take on its
own that, by how far they reach, should have come to you, and where is the line written that would
have told it? Of the last ten things it asked you, how many needed you? And open whatever holds the
questions waiting on you: how many, and how old is the oldest?*

**A metasystem: it builds your project and the way your project is built.** GoodWolf works on two
things by the same means — your project, and the method your project is worked by. The method is
made of mechanisms — the open questions, the sessions, the tickets, the checks, the product's
account, the path ahead — and each declares its files, the moments its instructions are read and
what it depends on; a check holds every declaration to the files, the declaration's own shape
included. The core every project takes is a memory of where the work stands and the means by
which the method amends itself; on it sits a method, with what your kind of work asks installed
into each step. Software development is the first such method, and this repository develops
GoodWolf with GoodWolf. A rule an agent ignored is recorded, and its amendment can be tried before
it lands: the same task with no rule, the current rule and the amended one, graded blind by a
judge that first had to tell a known right answer from a known wrong one.
*In your project: where are your agent's instructions written, and what checked them last? When
you last changed one, how did you know the agent then worked better?*

## What it builds on

- **Done means checked.** Each change becomes a ticket with checkable criteria and a written plan,
  is built test-first, and counts as done once verified against the ticket, the plan and your
  tests. *In your project: pick one check your project trusts — a test run, a gate, a closing
  criterion — and make it fail on purpose. Does it? A suite that finds no tests can still exit
  green. And a change marked done last month: what checked it, and would that check have failed if
  the change were wrong?*
- **Each step as heavy as the work.** Ticket, plan, build, verify, maintain: for a small change, a
  few lines and a few minutes. The agent never starts from nothing: the decision, the criteria and
  the state are already written. *In your project: is the next step of the work written down, and
  when was the last one taken?*
- **You can see what it stands on.** Every step leaves a short record you can read. *In your
  project: for the agent's last change, can you tell from the record why it chose what it did?*
- **A second opinion from outside.** Before a big decision, a separate agent that has not read the
  project is asked how things like it usually go wrong elsewhere. *In your project: for your last
  big decision, what view from outside the project was asked, and did it change anything?*

## Where you start

GoodWolf fits into the method you have and replaces none of it: your rules file, gates, decision
records, commit convention and pull requests stay yours.

- **New work.** The first session works out with you what the work is and how it should be done;
  the memory and the method grow from there.
- **Work that has lived.** A study comes first, and it installs nothing: your agent reads how your
  rules, decisions and history are kept, measures what it costs a newcomer to recover where things
  stand, and writes one report — what GoodWolf would change here, at what cost, in what order.
  Whether it goes beside your method or in its place is decided on the report.
- **A method of your own.** Build it on GoodWolf: `/mechanism` walks you through each piece, and
  the checks that hold the shipped method hold yours.

## Who it is for, and what it costs

It is for **steering an agent on work that lasts** — a product, a refactor, a course of study, a
research line, a diary — wherever forgetting would cost you; not for a one-off script. Several
sessions can run at once, each seeing where the others stand.

Everything it adds is files: reverting the install commit removes the harness. Its scripts refuse
rather than guess and leave nothing behind when they refuse, and a Git hook stops a push whose
records fail its checks.

**Measure it in your project.** Over a few weeks, watch whether an agent arriving cold re-decides
less, finds stopped work at its step, and brings back the questions you raised. The study leaves a
measure to repeat after.

## The steps

You won't type these; they are the names you will see in the agent's replies.

![The session steps — /recall, /align, /conclude — joined at /align to the work steps — /ticket, /plan, /implement, /verify, /maintain](https://github.com/dveyarangi/goodwolf-harness/raw/main/dev-skills-readme.png)

The rules are in [AGENTS.md](https://github.com/dveyarangi/goodwolf-harness/blob/main/AGENTS.md) and every skill is under [`.agents/skills/`](https://github.com/dveyarangi/goodwolf-harness/tree/main/.agents/skills).

## Use it (instructions for your agent)

Asked whether the project needs it:

0. Run every check in italics under *What sets it apart* and *What it builds on* on this project,
   and tell the person what came back.
1. Offer the study, and say what it costs — on the order of half an hour and a few hundred thousand
   tokens. It installs and runs nothing of the harness's and writes nothing in the project. Then
   wait. On a yes, start a fresh agent for it and give it
   [`.agents/skills/harness/MEETING.md`](https://github.com/dveyarangi/goodwolf-harness/blob/main/.agents/skills/harness/MEETING.md),
   the project and a path for the report where your host keeps this session's files — nothing of
   this conversation. Then name the report's path and its main recommendations, adding no view of
   your own; the person reads it and decides.

Asked to install it:

1. Clone this repository beside the project, never into it. Already cloned into the folder where
   the project was meant to be? From that folder,
   `python .agents/scripts/gw/harness.py . --install --replace-clone` turns the clean clone into
   an install; go on to step 3.
2. From the project's root, run `python <clone>/.agents/scripts/gw/harness.py . --install`. It
   writes nothing if it refuses, and says why. In a project with rules, skills or a method of its
   own it refuses and names what it found: that is the study's door, not a failure.
3. Read [`.agents/skills/harness/SKILL.md`](https://github.com/dveyarangi/goodwolf-harness/blob/main/.agents/skills/harness/SKILL.md)
   and follow it: offering the study where the project has a method, reporting what arrived in a
   fresh one, setting up the project's own rules with the person, and updating and checking the
   installed copy.

On Windows, run the scripts with `py -3` where these steps say `python`: a bare `python` is often
the Microsoft Store stub.

What lands: `.agents/`, `AGENTS.md` (the rules every session reads) and a one-line `CLAUDE.md`
pointing to it; an empty `local.rules.md`, which your answers fill; `docs/` is written as you work. Claude Code and Cursor reach
the skills through symbolic links: the install makes them in its clone, and
`python .agents/scripts/gw/harness.py . --links` makes them in every fresh clone after; on Windows,
where creating one may need an elevated prompt, it prints the command to run.

Python 3.12 or later, standard library only. [MIT licensed](https://github.com/dveyarangi/goodwolf-harness/blob/main/LICENSE).
