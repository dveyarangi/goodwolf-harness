# q-vjv673 How is it seen, for each rule, what it holds — the context it appeared in — so that a cut or a change of it is judged against that?

- **record of** what it intends to become
- **part of** q-tt733j
- **state** open
- **role** Метод
- **rung** development: load-bearing, self-improvement: the method
- **asks** the person, 2026-12-30
- **opened** 2026-12-30T00:24:01Z
- **struck** 0, last 2026-12-30T00:24Z

## Where it stands

The person, 2026-12-30, to the keeper: «нам надо чтобы для каждого правила было видно, что именно оно
держит. где-то параллельно правилам. иначе все эти сокращения судят из текущего или симулированного
контекста, но не знаю про тот, в котором правило появилось... это большая тема, но важная».

The case behind it: a cut of the install skill's words on 2026-12-04 dropped a condition the person
had set on 2026-10-11, and nothing in the skill said the condition was theirs or what it was for (the
rule-failure register: *A cut of a skill's words dropped a condition the person had set, and it was
not put to them — 2026-12-04*).

The person leans to a record written by hand, 2026-12-30: «я склоняюсь к записи вручную. можно извлечь что
можно из коммитов, отставание проверять механически же можно, не?» A lean, not yet a decision.

What history gives, seen 2026-12-30:

- **The case.** `git log -S` on the lost condition's words leads in one call to the commit that wrote them,
  de2df9e4 of 2026-10-11, which names the rule failure they answered.
- **A sample.** Of sixteen passages drawn at random from the entry file and the skills, fourteen led to a commit
  that says what the words are for; two did not.
- **Where a rule was moved, it is silent.** Four rules of the mechanism shape's rules file, R1 records are
  checked by their maintainer script to R4 an index is derived, all lead to one commit of 2026-09-08 that
  brought them there from elsewhere and says nothing of what they are for. The sample read better than the
  rules files do.
- **The last touch does not serve.** By `git blame`, 280 of 1,529 lines were last written by a commit that cut
  or compressed.

So history is what the record is filled from, not what stands in its place; and a recipient's tree holds none of
core's history, while a record in the rules file goes out with the rule.

**The form proposed.** A line `- **holds**` in the rule's section of its rules file, beside `authority`, which
says who decided and when and not what for. It is read at a change of the rule and loaded into no session. It
names each condition, case or exception and what it was put there for, with its source; what no source tells is
written `unknown`, never guessed. S5 a commit holds one session's work, for one: *a new file added in the same
command — `git commit -- <new>` fails on a file git does not know, so without it the rule could not be obeyed
(q-hl5hs3 how-does-a-commit-in-a-tree-several-sessions-share-hold-only-the-lines-its-own-session-wrote)*.

**What a check can hold.** The line carries a fingerprint of the rule's words, as `maintain.py` keeps for its
marks: the words changed and the line not gone over again is refused, and so is a cited source that does not
exist. It cannot tell a true line from a false one, nor a line gone over from one merely stamped anew; that is
seen in the diff.

**What it leaves out.** The entry file's own text and the skills' bodies have no section to carry the line, and
the case itself was in a skill's body. Until they have one, their history is read at the change, by one line of
`/skill-up` amended, drafted, not landed and not tried, −1 +3:

> Weigh the whole skill on every change: say what the change removes before what it adds — each condition,
> case or exception, and what it was put there for, read from the commit that first wrote its words,
> `git log -S'<its words>'` — and compare the body's size before and after.

Waits on the person, 2026-12-30: whether the record by hand is tried first on the mechanism shape's own nine
rules, filled from the commits and the questions and shown to them before a check is written or the other rules
are filled. It would tell how many come out `unknown` and whether the line is worth its reading. The other way
is all eighty rules and the check at once. Recommended: the nine.

Beside it: q-s6ngtr what-keeps-the-rules-from-only-growing, whose cuts this is to keep safe; q-5hrj7z
must-a-rules-file-section-name-its-moment-and-outcome, narrower — a rules-file section's moment and
outcome.
