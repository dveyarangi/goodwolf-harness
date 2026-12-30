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

The record is written by hand, filled from what the sources tell (decision 1), and each reason is the person's to
judge (decision 2). It holds more than the reason (decision 5). Open is where it stands and in what form.

**What the record holds beside the reason**, proposed 2026-12-30, waits on the person:

- `- **holds**`: what the words were put there for, with the source. By hand, the person's to judge.
- `- **held by**`: the script, hook or check that stands behind the rule today, and how: it does the work itself,
  it refuses, it finds the breach afterwards, it reminds at the moment; or nothing. By hand; a check can tell that
  what it names exists.
- `- **could be held by**`: whether a mechanism could take the rule whole, in part, or not at all — the mark for
  work to come.
- A rule's failures are read from the rule-failure register on request, never written beside the rule: every entry
  there names the rules in play. That a rule fired is recorded nowhere, and nothing is proposed for it.
- How reliable a rule is, is read from these and written nowhere of its own: how it is held, and how often the
  register names it.

**Rules that say what a script does.** The person, 2026-12-30: a rule should not hold that a checkout changes line
endings. The survey of the eighty rules found one rule that is a script's work whole, R2 *a mechanism is compared
against what governs it*, five rules with a clause of that kind, and ten with a mechanism behind them or one that
could be: [evidence](evidence/q-vjv673.md#which-rules-a-script-already-holds--the-survey-of-2026-12-30). R2 is cut
whole (decision 6); the mechanism shape's rules are R1 and R3 to R9. The clauses in other zones go to their
sessions on the person's word, not yet given.

**What the sources give.** Nine rules of the mechanism shape were restored, 2026-12-30: nearly every condition
has its reason written somewhere, in tickets, the mechanism spec and the rule-failure register, and seldom in
the commit. Git leads to a rule's words and not to its reason where the rule was moved: R1 to R4 all lead to one
commit of 2026-09-08 that says nothing of them. One condition's reason was not found; four are the agent's
reading. The drafts:
[evidence](evidence/q-vjv673.md#the-reasons-of-the-mechanism-shapes-nine-rules-restored--2026-12-30).

**What is already decided of the place.** The mechanism's folder holds why its instruction is what it is: *the doc
is the instruction's why, the evidence is the doc's why*; who decided a rule and when stays beside the rule (the
person, 2026-09-06). Some docs already tell a rule's reason in prose, tied to no rule. A core file links to no
file under `docs/`, so a reason states itself and names its source in words.

Waits on the person, 2026-12-30: where a reason stands.

1. **In the rules file, beside its rule** — `- **holds**`, one per condition: the rule's words, what they were put
   there for, the source, and the person's word with its date. Whoever changes the rule has it before them, one
   diff shows both, and a rule moved to another file takes its reasons along. A reason the doc tells today
   moves here and leaves the doc.
2. **In the mechanism's doc**, a section for all its reasons. Nothing new in the rules file's form; but a rule is
   changed in one file and its reason in another, which is how they part.
3. **In a file of its own** in the mechanism's folder. Rules and passages alike, read apart as a whole; a third
   file to open at each change, and parted as in 2.

Recommended: the first.

In any of the three: a reason not yet judged stands beside no rule, so a rule with none is one still to be done,
and the count of those is how far the move has come; a check refuses a rule whose words changed while its
reasons were not gone over again. It cannot tell a true reason from a false one.

**A skill's own text is cut into rules too** (decision 3), so that each has its reasons. How is open. Proposed: a
skill's rules are written in its mechanism's rules file as every other rule is, whole and with their reasons, and
the installer puts each into the skill under the heading it names; by hand the skill keeps its frontmatter, its
`Mechanism:` line and its headings. The other way, an id written before each passage in the skill and its reasons
kept elsewhere, needs no installer and parts the rule from its reason. What the proposed way changes in
`inject_rules.py`: a target names its heading, a file holds one block of a mechanism under each such heading
where today it holds one in all, and a rule with one target may carry a link, which every body is refused today.

**The move**, whichever the place: the mechanism shape's rules first, then the other rules, each session
restoring its own zone's; then the skills. The entry file's own 47 passages and the 156 of eleven
skills no mechanism owns have no rules file to stand in until they have an owner.

***Live rows only*, the person's to settle with R1's reasons.** A live record is one not yet archived, a ticket or
an RFC not under `done/`; the person, 2026-12-30, could not tell what the words mean. The mechanism spec wrote the
clause with *archived history is exempt*, 2026-09-07; two days before, the person had refused that exemption:
*anything that can be done mechanically should be fixed mechanically, including history*, which `/mechanism` keeps
as *archived records are not exempt*. Today a check of form skips archived records and a move repairs the
citations in them. Waits on the person: whether that is what they meant — then R1 says it in plain words — or the
archive is checked too.

Until a passage has its reasons, they are read from its sources at the change, by one line of `/skill-up` amended.
The draft of it named the commit alone, and is to name the tickets and the register too; not landed, not tried.

Beside it: q-s6ngtr what-keeps-the-rules-from-only-growing, whose cuts this is to keep safe; q-5hrj7z
must-a-rules-file-section-name-its-moment-and-outcome, narrower — a rules-file section's moment and
outcome.

## Decisions

1. **What a rule holds is written by hand, filled from the sources, and its lag is checked mechanically; it starts
   with the mechanism shape's rules and comes to all of them in the end** *(the person, 2026-12-30: «я склоняюсь к
   записи вручную. можно извлечь что можно из коммитов, отставание проверять механически же можно, не?»;
   then «можем начать с твоих, но надо мигрировать все евенчуалли»)*. Not: read from history at each change
   alone, nor a page rendered from it.
2. **Every rule's reason is put to the person to judge, one restored by the agent included; which way at another
   dial, the dial says** *(the person, 2026-12-30: «все причины правил должны (в текущей автономии) выноситься мне
   на суд, включая те, что еще не написаны и надо восстанавливать»)*. The agent's reading of it: a reason is on the rung *a rule*.
3. **A skill's text is cut into rules as well, so that each can be joined with its reason** *(the person, 2026-12-30:
   «по хорошему скилы тоже должны быть нарезаны на правила, чтобы можно было соединять с причиной»)*.
4. **A reason is put to the person beside its rule whole, never beside a phrase of it** *(the person, 2026-12-30: «мне
   нужен полный контекст, увидеть файлы, а не вырванные из контекста предложения»; then «мне нужно увидеть все
   правило чтобы решить о причине», «но формат и лайаут файлов тоже покажи»)*.
5. **The record of a rule holds more than its reason: how reliable the rule is, whether a mechanism supports it,
   whether one could replace it whole — a mark for work to come — and perhaps its failures and firings** *(the
   person, 2026-12-30: «речь же не только о том что правило держит... еще о том насколько оно надежно, например, и
   есть ли у него механическая поддержка и возможна ли его заменить ею полностью - как отметка для будущей работы
   (например line endings normalised), возможно ссылки на историю провалов или срабатываний»)*. In what form: open.
6. **R2 *a mechanism is compared against what governs it* is cut whole: what it said, `maintain.py` does** *(the
   person, 2026-12-30: «"Windows меняет концы строк" не должно держаться правилом в принципе, мне кажется», then,
   shown the rule whole and its cut, «Вычеркнуть»)*. Its id is not given to another rule.

Evidence: [q-vjv673](evidence/q-vjv673.md)
