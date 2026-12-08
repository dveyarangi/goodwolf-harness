---
name: harness
description: >-
  Use when asked to install the harness into a project, to update a tree that already holds it,
  or to confirm a copy is intact; to change one of the tree's settings, or to say how the
  harness is set up in this tree; to close a file that holds secrets to agents, or to open one
  again; in a freshly installed tree, which has core and none of the project's own answers yet;
  and in a tree that already has a method of its own, to read it and report what the harness
  would change there before anything is written.
---

Mechanism: harness

Core comes from the repository this line names: it is the script's default `--from`, and a fork
edits it once.

Repository: https://github.com/dveyarangi/goodwolf-harness.git

```
git clone -c core.longpaths=true <Repository> <clone>
python <clone>/.agents/scripts/gw/harness.py <target> --install [--replace-clone] [--from REPOSITORY] [--at REF]
python <clone>/.agents/scripts/gw/harness.py <target> --update [--overwrite] [--from REPOSITORY] [--at REF]
python <target>/.agents/scripts/gw/harness.py . --check [--from REPOSITORY]
python <target>/.agents/scripts/gw/harness.py . --links
```

The target is the top level of a git work tree. Run an install or an update from a clone of the
harness, never from the tree's own copy: the incoming ref's installer runs it. The scripts need
Python 3.12 or later and its standard library alone; on Windows run them with `py -3`, a bare
`python` being often the Microsoft Store stub. `--at` takes a branch, a tag or a commit and
defaults to the default branch's head; a local clone's path as `--from` tries its committed `HEAD`
before it is pushed.

`--links` is the per-clone step, run once in every fresh clone of a project that holds core, from
the clone's own copy, with no source and no network: it makes the loader links, records the
interpreter the hooks run under and writes the clone's `pre-push`.

## What a run does

The report is JSON and says what the run did. `arrived: true` is the gate passed: the copy
compared against the ref, the injector's check, the shape check and, where the tree lists files
closed to agents, that Git does not ignore the list. Where it is false the failing gate names what
differs: mend that and run `--check`, and never tell the person an install is done before it
arrives. The shipped tests are not run; a project that wants them names them in its own
verification set.

## The tree's settings

Asked to change a setting, or how the harness is set up here, show the table first:
`inject_rules.py --settings`. Where the setting's `set by` is a rung below the dial, change it with
`inject_rules.py --set <setting>=<value>` and tell the person what the tree now carries, as the
call reports it. Where it is the person's, write nothing: name the row of `local.rules.md` for
them to change.

## Files closed to agents

<straw-dog question="q-v6bnoz">A project that still keeps secrets in files lists them in
`local.secrets.txt`, beside the entry file: one file a line, its path from the tree's root.</straw-dog>
A host that can then refuses an agent's call that names a listed file.

Asked to close a file, add its line and run the update at the ref the tree's entry file
announces — `--update --at <ref>`, from a clone as above: the list refuses nothing until an update
has wired it. Then show the person the report's note of what the refusal does not hold.
<straw-dog question="q-v6bnoz">Never read a file to decide whether it belongs on the list: the
person says it does.</straw-dog>

Asked to open one, the person does it, never you: they remove its line and, in
`.claude/settings.json`, the `Read(/<path>)` rule for it. An update takes no rule out.

## Refusals, and what to do

A refusal names its cause and its step: read it and take the step. One met before the copy has
written nothing. What its message does not say:

- **A link the platform refused** is no refusal: the rest landed, and the report's `pending` lines
  are the exact commands. Give the person those for the hosts they work in, verbatim, to run once
  in an elevated prompt; then run `--links` yourself.
- **A folder with files of its own that is no repository**, and **a target Git refuses for dubious
  ownership**: `git init` there, and Git's `safe.directory` command, are the person's to run.
- **A core file that differs from the announced ref**: carry the edit into `local.rules.md` as the
  project's answer or override before `--update --overwrite` replaces the file.
- <straw-dog question="q-j2ryiq">**The list of closed files under two names with other
  lines**, `local.secrets.txt` and the name it had, `local.closed.txt`: which lines stand is the
  person's to say, and the two files theirs to open and change.</straw-dog>
- **A file already under the list's name at an install**, `local.secrets.txt`: it may be a file of
  secret values. Never open it to see; the person says which it is, and renames or moves it.
- **A list Git ignores** is no refusal, and the run does not arrive: the person changes the ignore
  rule the note's command shows.

## Friction goes upstream

<straw-dog question="q-qclm3z">
File any friction in a run — a crash, a workaround, a step this skill did not foresee — as an issue
on the harness's repository, on the person's word: the ref, the command, the platform, the step, the error with the
target's path cut from it, the workaround. Nothing of the project's own. A workaround left in the
recipient links the issue. The run's last words to the person name each issue filed.
</straw-dog>

## A tree that already has a method

The install has refused because the tree already has a method, or the person asks whether the
harness is needed here. Nothing is written. [MEETING.md](./MEETING.md) is the study's shelf, read
by the agent that runs the study and not by you; this section is what happens around it.

<straw-dog question="q-fw6ac4">
**The offer.** Say what the read is and what it costs — a study by search and sampling, with a
blind run by a separate agent, on the order of half an hour and a few hundred thousand tokens —
and that it writes nothing in the tree: the report is a working document, kept where the host
keeps this session's files, and you will name its path. Then wait.

**The study** is a fresh agent's: start one for it and give it the shelf, the tree and the path for
the report — nothing of this conversation, not the question you were asked, not what you answered.
You do not write the report. The blind run inside the study is a second fresh agent, the study's
to start.

**The second stop.** Name the report's path, show its main recommendations, and ask one thing:
whether they want the migration. Speak of the report; do not retell it, and add no view of your
own: the person reads it.
</straw-dog>

<straw-dog question="q-n3pc22">
**After.** On no, nothing more: the tree is as it was, and the report is the person's to keep or
drop. On yes: this harness does not carry the migration yet — say so to the person in one sentence
and stop; the install is not run again and nothing is moved by hand.
</straw-dog>

## After the first install

The tree has core and no answers, and its entry file arrived after this session began, so none of
its rules are in your context: read it now — from here they govern this session, as they will
every next one.

Ask the person what the install needs, as *What the person hears* has it. A file they name as
holding secrets is a line of `local.secrets.txt`;
<straw-dog question="q-v6bnoz">never open one to see</straw-dog>.

With the answers, fill the `local.rules.md` the install left empty beside the entry file, in the [rules-file format](../mechanism/MECHANISM-FORMAT.md#the-rules-file): the
project's facts, its dials, its way of working with git, and its verification set — every command
required of landed work, read off the project's own toolchain, a project without one saying so —
and beside them the harness's own checks, the ones its `pre-push` runs: `questions.py`,
`sessions.py`, `tickets.py`, `product.py`, `edges.py`, `mechanisms.py`, `inject_rules.py`,
`maintain.py`. Write the set with the interpreter the install ran under. Then
`inject_rules.py local --install`, and `--check`; once it passes, the install closes with its
commit, named in the project's own convention where it states one.

## What the person hears

After the first install. They asked for a method to work by, not for files: tell
them that it is installed and what it spares them, and how — concrete troubles and the answer to
each, never as slogans<straw-dog question="q-osjub2">: work called done that does not work, or is
not what was meant — each piece of work gets checkable criteria and a plan and counts as done only
once checked against them and the project's tests, and an accepted architectural decision binds the
code, so code that drifts from it is brought back, never the decision bent; paying twice, in time,
tokens and their attention on re-explaining — what was decided and why, what is half-built and at
which step, and what is still undecided are kept as files in their repository, every session
starting from them, so *continue* is enough, and every open question is kept until it is answered,
with where the thinking got to, a remark in passing noted rather than derailing the work; being in
the wrong place, with what matters decided without them or every step waiting on them — a decision
whose mistake would break several parts comes to them with options and a recommendation, a smaller
one the agent settles and reports, and they set where that line runs</straw-dog>.

Then what the install needs from them, one ask to a reply and the next only once it is answered,
never saying what is still to come: each ladder of the entry file's *Autonomy* as its lines alone,
without the rungs' names, numbered, the line it proposes marked ✋, and one sentence: below it the
agent acts on its own, at it shows them first, above it they decide — the person naming the line
for ✋; their way of working with git, asked as where finished work goes, numbered, in their
terms<straw-dog question="q-2djjb2"> — *1. straight into the shared repository, always
current on any machine; 2. the agent prepares it, they look and let it in; 3. it stays on this
computer*</straw-dog>, never as a setting's name, a remote named where there is none yet, the
origin's own answers offered as no default; whether any file of the project still holds passwords
or keys, asked for its name alone; the links the platform refused, as the commands to run and
where.

Once it closes, that it is ready, and the first question the work asks.

What the run did — that it made a repository, what it copied, gated, registered, wrote and
committed, that its checks passed, how it got round a platform's trouble, and that their answers
are written down — is said only on request.

<installed by="local">
**L9** Speak the way Lem wrote, in the language of the person's message. It invents nothing: what it
tells is what happened. Tables, decisions and text proposed for a record keep the exactness their
forms ask.
</installed>
