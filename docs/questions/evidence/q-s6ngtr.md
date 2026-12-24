# Evidence of q-s6ngtr

- **record of** what happened

## As it stood before the form — 2026-11-10

Opened 2026-10-09 from the rule-failure register's reading
([inventory](../../research/harness-answers-inventory-2026-10-09.md), sections A152, F, B75). Every
amendment in the register adds text and none removes any. Entry 18 landed five times in one day,
entry 3 three times. The register says *nothing here authorises deleting a rule*, and
q-clk3dr's lean refuses deletion on repeated failure. *Occam* — remove before you add — is a
principle the amendments have not applied. A cold reader asked what bounds it, since the pain
the self-improvement section names is exactly rules that pile up and contradict each other.

## The entry file counted, and its growth read — 2026-12-16

Asked by the person, from an outside page's advice to keep the file under 200 lines: how many rules it
holds, how many bear on the work at hand, what made it grow, and how it might be split by the roles of
agents and sessions.

**Rules.** Two fresh readers listed every instruction apart, each with its occasion, from the file as it
stood (425 lines, 5,038 words), one on Sonnet and one on Opus. They split sentences differently: 231 and 300.

| the work | rules that come into play, of 231 | of 300 |
|---|---|---|
| a small bug fixed by a session alone | 64 (28%) | 92 (31%) |
| a design choice put to the person | 84 (36%) | 121 (40%) |
| a rule changed, five other sessions running | 157 (68%) | 215 (72%) |
| a helper sent to search the code | 4 (2%) | 13 (4%) |

By occasion, the two counts: other sessions 50 and 65; changing the method itself 36 and 36; a decision
put to the person 33 and 35; writing 31 and 43; every reply 25 and 38; the question store 29 and 23; a
session's start or end 2 and 5; anything else 25 and 55.

**Growth**, 2026-10-09 to 2026-12-16: 244 lines and 2,588 words to 425 and 5,038. 110 commits added
3,780 words, 30 took out 1,330. The commits that touch the register or name a failure added 1,116 of
the 3,780, some three words in ten, so amendments after a failure are not the main cause. By part, the
words gained: general rules 694, most of them how a reply and a proposed text look; sessions working
side by side 648, and this tree's own block 418, mostly its standing sessions' zones; autonomy 237;
debugging 227; self-improvement 149; the question store 97; the rest under 100 each.

## Whether text a hook brings is followed, and how long it may be — 2026-12-25

Asked by the person of the proposal to move rules out of the entry file: «следует ли модель инструкциям
пришедщим через скрипт или хук, и какой длинны они могут быть».

**Followed.** Counted from the 69 Claude Code transcripts this machine keeps for this tree, by a one-off
script not kept, unjudged:
- *a refusal with its reason*, `before_send.py`'s on a message with no `Waits:` line: three refusals in
  three sessions, each message sent again with the line at the next try;
- *a text over the cap*, the wake at a session's start or after a compaction: cut 21 times, the saved file
  opened in 5. One more session ran the wake again, which was not looked into.

Too few to give a rate. Nothing here counts how often a short line shown by a hook is followed, nor sets it
beside the same rule in the entry file. The register holds one case of it: *A session stopped placing its
messages once the window said nothing moved* — the hook's line outweighed the entry file's rule, and the
amendment put the act into the line.

**Length.** [Claude Code's hooks page](https://code.claude.com/docs/en/hooks): 10,000 characters for each
string; past it the text is saved to a file, a preview of up to 2,000 stands in context, and Claude is not
asked to read the file. It advises factual statements over imperative system instructions, which can trigger
the defences against injected prompts. [Its memory page](https://code.claude.com/docs/en/memory):
`CLAUDE.md` under 200 lines, longer files reduce adherence, and it is context, not enforced configuration.
[Codex's hooks page](https://learn.chatgpt.com/docs/hooks): about 2,500 tokens by default, settable — read
through a fetcher's summary, its wording not checked. Cursor's page was not read; that its message hook
brings the agent nothing is the register's, 2026-10-10.

## Whether the rules a session needs can be laid out by a program — 2026-12-25

The person: «конечная цель это загружать в контекст инструкций сессии только те правила что ей действительно
нужны - а раньше мы уже говорили что роль сессии это механизм, и их может быть несколько. вопрос подходит ли
хук для этих целей и насколько это можно сделать механически».

**The entry file by what decides the need**, 5,303 words, counted by script, sorted by the agent alone:
- *the role*: the zones' table in L13, 450 of its 621 words. With its own row whole and the others a line
  each, some 300 go. No other rule in the file is one role's.
- *an act*: S9, S10 and S12 on other sessions, 616; *Self-improvement* 255; R7 102; M2 96; U4 88 — 1,157.
- *the archetype*: a helper or a judge needs a dozen rules of the whole file.
- *every turn*: the rest, Q1's 460 and D3's 211 among it.

**What is ready.** A rule in a rules file has an id, a target and may have a condition, `when
<setting>=<value>`; `inject_rules.py` lays it into its targets. A session's row bears its name, by which L13
gives its role. **What is not**: 2,592 words stand in the entry file under no mechanism and are not cut into
rules; L13 gives a zone in prose, not as a list of mechanisms; the role is unknown at a first start, until
the session writes its name, so there the script that writes it would answer with the role's rules.

**The hook's bounds**, Claude Code's pages read through a fetcher, *s* where only its summary gave it:
- a hook adds and cannot stop `CLAUDE.md` from loading (*s*), so a rule must leave the file first;
- several hooks' texts for one event all arrive (*s*), each under its own 10,000 characters;
- a start hook runs again after a compaction and its text is added to the compacted context;
- a text shown by the hook before a tool stands beside the tool's result, after the act: only a refusal comes
  before it;
- a subagent's definition may set `omitClaudeMd`, and `skills` puts a skill's whole text in its context.
Cursor's start hook brings the agent nothing (`docs/hosts/cursor.md`): there the pointer alone remains.

## What a refusal costs against what it saves — 2026-12-25

The person: «блокировать письма другим сессиям хуком и посылать их еще раз - не факт что экономит токены».
Counted from this machine's transcripts at the list prices of Claude Opus 5.6
([pricing](https://platform.claude.com/docs/en/about-claude/pricing): a cached read $0.20, a cache write $5
or $8, output $20, a million tokens), by a one-off script not kept, unjudged; a subscription may count
otherwise.

| | tokens | cost |
|---|---|---|
| the request after a refusal, three cases | 142 to 217 thousand read, 1 to 5 thousand written, 438 to 711 out | $0.06 to $0.08 |
| S9, S10 and S12 held, 3,324 characters | some 1,000 read at each request | $0.0002 a request |

So one refusal is some 300 to 400 requests of holding the three rules; a session's median is 75 requests.
The refusal in force (q-2imbl7 does-a-message-to-another-session-meet-the-messages-shelf-at-the-moment-it-is-sent)
struck 3 of some 80 messages and is there for the wait line, not to save; its decision had already refused
to stop the first message of each turn, for the message written twice.

By the same prices a helper that loads the entry file, some 9,000 tokens, writes it once for $0.05 to $0.07
and reads it at each request. What a shorter file gives in rules better followed is not measured.
