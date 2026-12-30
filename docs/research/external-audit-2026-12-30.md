# An outside audit of the harness, in two rounds — 2026-12-30

A pass over the whole tree by a reviewer outside it, Google Antigravity, brought by the user on
2026-12-30 into the session Философ, which checked it claim by claim and answered; the reviewer
took four corrections and sent a second round. Both rounds are kept below as they were given, in
Russian. By its own account it cloned the public repository at `fb37bbf` and read it: the entry
file, the local rules, the architecture, the product document, the scripts, the hooks and the
skills. It ran no test and no check. It follows
[the audit of 2026-11-20](./external-audit-2026-11-20.md). Kept so its findings are given homes and
its claims can be re-checked against a later tree.

## What the sessions checked

Read in the code by Философ at `e0a3edec`, and again by the session Аудит и обслуживание at
`22a4462a`. Every row is a reading: no race was reproduced and no hook was timed for this table.

| Claim | Found |
|---|---|
| An install clones the source whole, and twice | holds — `Source.__enter__` in [harness.py](../../.agents/scripts/gw/harness.py) clones with no filter, and `_handed_off` gives the inner run the source's address, not the clone. Mended 2026-12-30: one clone, contents left out |
| Under a partial clone the license and the front page cost two more trips | holds — `Source.files` reads each with a call of its own. Mended 2026-12-30: one trip for all |
| Every message starts two Pythons and reads the interpreter's path through processes that `recorded` does without | holds — [hook.sh](../../.agents/scripts/gw/hook.sh); 12 processes by Философ's count, up to 14 by the reviewer's; the payload's temporary file has no `trap`. Mended 2026-12-30: one Python, no temporary file |
| `GW_NOTICE` can overflow the environment on Windows | does not hold — the notice is cut long before 32 KB; the reviewer took the correction |
| The front page gives three hosts equal badges, the records do not | holds — the badges of the root README against [cursor.md](../hosts/cursor.md), *reached in part*, and [codex.md](../hosts/codex.md), four lines unobserved |
| A42 says the sessions' rows refuse a write made on a stale read | holds as a fault of the words — the question store refuses one, `write_row` in [sessions.py](../../.agents/scripts/gw/sessions.py) does not; two sessions can take one unit or one name in the same moment, and a double unit is a finding that leaves the check's exit code 0 |
| A question's file is written in place, `_replace` standing unused | holds — `_Draft.write` in [questions.py](../../.agents/scripts/gw/questions.py); told already by the audit of 2026-11-20 |
| Of two or three decisions told out under one heading, only the first is marked as asking | holds by reading, with no test on it — `_named_under_the_table` stops at the first question found, and the first link of a line wins, so a parent named for context takes the mark |
| A local row that names `breaker=` or `judge=` in any other form fails the ticket check | holds, and is meant so — [passes.py](../../.agents/scripts/gw/passes.py); the gap is in the judge skill, which says the local rules may change its dial and never gives the row's form |
| Another session's `open` or `close` redraws every window | holds — the count of open questions under the root stands inside what `_fingerprint` hashes |
| An archive is read to any depth and size | holds — `_with_members` in [personal.py](../../.agents/scripts/gw/personal.py); the archives it reads are the tree's own |
| The check of closed files follows no link, passes a wildcard and a search from a parent folder | holds, and is said in the record that decided it |
| The pre-commit script leans on names Git does not document | holds, and is said at the head of the script |
| The voice of the local rule L9 is shipped to other trees | does not hold — the rule is local; the reviewer took the correction. That the English of the skills and the front page is heavy stands apart from it |
| The entry file keeps growing | does not hold for December — 28,511 bytes on 2026-12-01, 29,843 on 2026-12-30. That nothing takes rules away holds |
| Names of the person's other projects stand in public files | holds — outside the cases, by a count of tracked text files: DriftSense 88, frost_map 93, the xuanxue trees 84, fimonitor 56, game-delta 48; three of them were files core ships, all naming fimonitor. Mended 2026-12-30: no file core ships names one |

Not checked: the sizes and line counts of the first round, the time `pre_push` takes over its
worktree, the reviewer's count of straw dogs in the first round beyond the correction it took.
Not looked at by the reviewer: whether working under the harness helps at all, which
[q-6ezmbo-does-working-under-the-harness-deliver-software-better-than-working-without-it-measured-on-the-same](../questions/q-6ezmbo-does-working-under-the-harness-deliver-software-better-than-working-without-it-measured-on-the-same.md) asks.

## Where each finding went

| Finding | Home |
|---|---|
| The double clone; the two extra trips | [q-huv55u-what-does-an-install-or-an-update-fetch-from-its-source-and-how-is-that-cut-to-what-it-reads](../questions/q-huv55u-what-does-an-install-or-an-update-fetch-from-its-source-and-how-is-that-cut-to-what-it-reads.md) |
| The hook's processes on every message; the missing `trap` | [q-wdgdg7-how-long-does-the-hook-hold-each-message-and-what-of-that-can-go](../questions/q-wdgdg7-how-long-does-the-hook-hold-each-message-and-what-of-that-can-go.md) |
| The order of two mends: the push hook at an update, and the push checks reading a tree's overrides | [q-t5vmk3-how-does-core-reach-a-recipient-tree-and-leave-it-working-at-a-first-install-and-at-each-update](../questions/q-t5vmk3-how-does-core-reach-a-recipient-tree-and-leave-it-working-at-a-first-install-and-at-each-update.md) and [q-veooj7-how-do-projects-share-one-development-method-without-losing-their-own-conventions](../questions/q-veooj7-how-do-projects-share-one-development-method-without-losing-their-own-conventions.md), by the session Хранитель |
| The hosts' badges; the front page's English | [q-osjub2-what-is-the-harness-said-to-a-reader-who-arrives-cold-and-what-of-it-does-the-front-page-carry](../questions/q-osjub2-what-is-the-harness-said-to-a-reader-who-arrives-cold-and-what-of-it-does-the-front-page-carry.md), the session Продукт |
| A42 and the sessions' rows | [q-7xob27-do-the-sessions-rows-refuse-a-write-made-on-a-stale-read-as-the-product-document-says-or-does-the-check](../questions/q-7xob27-do-the-sessions-rows-refuse-a-write-made-on-a-stale-read-as-the-product-document-says-or-does-the-check.md) |
| The question's file written in place | mended the same day by the session Лесник, `dbbf7d5c`: the file is replaced whole in one rename |
| The marks of the second and third decision | [q-2cbkvs-what-must-a-decision-put-to-the-person-carry-so-that-it-can-be-decided-from-the-reply-alone](../questions/q-2cbkvs-what-must-a-decision-put-to-the-person-carry-so-that-it-can-be-decided-from-the-reply-alone.md): nothing built for now, by the session Лесник: two such replies of 218, and no mark lost |
| The form of a local row, in the judge skill | not taken, by the session Практика: the person alone writes the row, and the script gives its form where it refuses one |
| The count inside the window's fingerprint | [q-dhrg3r-what-does-the-window-show-once-the-open-questions-outgrow-what-a-host-puts-in-the-agent-context](../questions/q-dhrg3r-what-does-the-window-show-once-the-open-questions-outgrow-what-a-host-puts-in-the-agent-context.md) |
| Rules only added, never taken away; the entry file's size | [q-s6ngtr-what-keeps-the-rules-from-only-growing-when-every-amendment-adds-text-and-none-removes-any](../questions/q-s6ngtr-what-keeps-the-rules-from-only-growing-when-every-amendment-adds-text-and-none-removes-any.md), waiting on the person; the cost in tokens, [q-u3466q-how-many-tokens-does-the-replys-form-cost-the-rules-every-session-reads-and-what-each-reply-prints-and](../questions/q-u3466q-how-many-tokens-does-the-replys-form-cost-the-rules-every-session-reads-and-what-each-reply-prints-and.md) |
| Archives of any depth | not taken, by the session Метод: the tree tracks one archive, and the check reads only what the person's own working tree holds |
| The skills' English | [q-3xquij-is-the-dense-inverted-english-the-skills-and-rules-are-written-in-misread-by-a-model-more-often-than](../questions/q-3xquij-is-the-dense-inverted-english-the-skills-and-rules-are-written-in-misread-by-a-model-more-often-than.md) |
| The other projects' names | [q-bsvbx7-may-the-names-of-the-persons-other-projects-and-what-is-told-of-them-stand-in-this-repositorys-public](../questions/q-bsvbx7-may-the-names-of-the-persons-other-projects-and-what-is-told-of-them-stand-in-this-repositorys-public.md), the person's decision |
| Closed files reached by a link, a wildcard or a parent folder | nowhere new: [q-v6bnoz-how-is-a-secrets-value-kept-out-of-what-a-session-prints-into-its-context](../questions/q-v6bnoz-how-is-a-secrets-value-kept-out-of-what-a-session-prints-into-its-context.md) holds it |
| The guard against deletions inside core | nowhere new: [q-oi2hoi-how-does-cursor-refuse-an-agents-command-that-deletes-a-folder-outside-its-project-a-helpers-command](../questions/q-oi2hoi-how-does-cursor-refuse-an-agents-command-that-deletes-a-folder-outside-its-project-a-helpers-command.md) holds it, waiting on the person |
| The pre-commit script's footing | nowhere: known and said in the script |
| The size of `questions.py` and `harness.py`, the import cycle with `sessions.py` | told to Лесник and Хранитель; Философ's reading is that a split is not worth its cost now |
| `docs/cases` in the same repository | nowhere: with the clone filtered it costs an install nothing, and the reviewer dropped the proposal |

## The audit, as given

Both rounds whole, word for word. The one change: the address of the reviewer's own checkout on the
person's disk is written `[checkout]/`, in 32 links of the first round.

### The first round

```text
Ran clone goodwolf-harness repository · Exited with code 1
Searched "github.com/dveyarangi/goodwolf-harness" OR "dveyarangi/goodwolf-harness"
Ran clone goodwolf-harness repository

Клонирую репозиторий `dveyarangi/goodwolf-harness` (в нём ~3,6k файлов) — как только загрузка завершится, проведу разбор структуры, кода и архитектуры.

Ran inspect repository structure and file counts
Analyzed README.md:L1-201
Analyzed AGENTS.md:L1-419
Analyzed local.rules.md:L1-238
Analyzed CLAUDE.md:L1
Ran list files in .agents, dotfiles, and docs
Ran run verification checks and unit tests
Analyzed architecture.md:L1-245
Analyzed glossary.md:L1-264
Analyzed goodwolf.yml:L1-57
Analyzed settings.json:L1-49
Ran check Python runtime and measure script and skill sizes
Analyzed hook.sh:L1-193
Analyzed pre_commit.sh:L1-41
Analyzed hooks.json:L1-39
Analyzed hooks.json:L1-14
Ran run verification checks and unit tests with uv
Analyzed before_tool.py:L1-239
Analyzed before_send.py:L1-122
Analyzed personal.py:L1-302
Analyzed product.md:L1-245
Ran check uv Python availability with local cache directory · Exited with code 1
Analyzed harness.py:L1-350
Analyzed questions.py:L1-300
Analyzed inject_rules.py:L1-300
Analyzed mechanisms.py:L1-250
Ran measure repository metrics, sizes, and counts
Analyzed SKILL.md:L1-176
Analyzed SKILL.md:L1-57
Analyzed SKILL.md:L1-149
Analyzed SKILL.md:L1-42
Analyzed sessions.py:L1-200
Analyzed delete_guard.py:L1-200
Analyzed amendment.py:L1-200
Analyzed MEETING.md:L1-128
Analyzed rule-failures.md:L1-150
Ran analyze largest files, script structure, and open records
Analyzed harness.py:L750-1200
Analyzed harness.py:L1850-2308
Analyzed SKILL.md:L1-207
Analyzed SKILL.md:L1-65
Analyzed harness.py:L380-600
Analyzed docs_corpus.py:L1-250
Analyzed entry_notice.py:L1-200
Ran check research measurements, hosts, roadmap, and .agents README
Analyzed codex.md:L1-68
Analyzed cursor.md:L1-78
Analyzed claude-code.md:L1-120
Analyzed test_harness.py:L1-120
Analyzed harness.md:L1-392

Провёл статический разбор репозитория `dveyarangi/goodwolf-harness` (коммит `fb37bbf`): структуру, документацию, `AGENTS.md`, `local.rules.md`, скиллы, механизмы, CI, shell-хуки и Python-скрипты (локально тесты/чеки не запускал, так как `uv`/Python находятся вне песочницы).

---

## Краткий итог

**GoodWolf Harness** — это нетипично глубокая и концептуально зрелая метасистема для управления AI-агентами на долгоживущих проектах (17.1 тыс. строк stdlib-only Python, 21.7 тыс. строк тестов, 27 скиллов, 12 механизмов). По уровню инженерной мысли она на порядок серьёзнее типичных коллекций `CLAUDE.md` / `.cursorrules`.

Главная системная проблема сейчас — **вес самого аппарата начинает обгонять его пользу**:
- репозиторий весит **110+ МБ** (3 518 файлов в `docs/`), и установщик гоняет полный `git clone` (причём **дважды** на один `--install`/`--update`);
- система научилась плодить правила, но почти не умеет их удалять (141 запись / 336 инцидентов в `docs/rule-failures.md`, 487 активных `straw-dog`/`TODO q-`, ~7.5k токенов в `AGENTS.md`);
- есть ощутимый разрыв между обещанной кросс-хостовостью в README и реальной поддержкой Codex/Cursor, а также ряд конкретных инженерных проблем в `harness.py`, `hook.sh`, `before_tool.py` и `personal.py`.

---

## Что сделано сильно

1. **Четырёхвидовая таксономия документов** ([README.md]([checkout]/README.md#L48-L55), [glossary.md]([checkout]/.agents/glossary.md#L220)) — *what it intends to become / what must always hold / what exists / what happened*. Это очень точная и практичная модель, снимающая вечный спор «код или доку чинить при расхождении».
2. **Дерево открытых вопросов + `<straw-dog question="q-...">`** — превращать временные допущения («пока что», «до тех пор») в механически отслеживаемые привязки к вопросам, которые протухают при закрытии вопроса — отличная находка.
3. **Single-source-of-truth для правил + локальный слой переопределений** ([inject_rules.py]([checkout]/.agents/scripts/gw/inject_rules.py), [local.rules.md]([checkout]/local.rules.md)) — правила пишутся в одном месте, инжектятся в нужные скиллы с учётом `settings`, проверяются на дрейф, а локальные переопределения выживают при обновлениях.
4. **Дисциплина скриптов и покрытие тестами** — zero third-party deps (только stdlib Python 3.12+), строгий принцип «отказ до записи ничего не меняет», 29 тестовых файлов на **21 704 строки** (соотношение тесты/код **1.27:1**).
5. **Остроумные системные решения**:
   - кроссплатформенный запуск хуков через `git -c "alias.gw-hook=!sh ..."` ([hook.sh]([checkout]/.agents/scripts/gw/hook.sh#L1-L16)) — решает проблему путей и `sh` под Windows;
   - `pre_push` в [harness.py]([checkout]/.agents/scripts/gw/harness.py#L1904-L2240) проверяет изолированную копию отправляемых коммитов через временный `git worktree` с Windows Job Objects (`_ProcessTrees`), чтобы не ломаться о чужой грязный working tree;
   - [amendment.py]([checkout]/.agents/scripts/gw/amendment.py) — честный научный дизайн A/B/none-испытания правок инструкций со слепым судьёй, калибровкой и canary-файлом на изоляцию;
   - [MEETING.md]([checkout]/.agents/skills/harness/MEETING.md) — не навязывает установку в живой проект, а сначала делает замер «вслепую».

---

## Критические и архитектурные проблемы

### 1. Репозиторий раздут dogfooding-артефактами (110 МБ), и это напрямую бьёт по установщику

Цифры по дереву:
- `.agents/` (собственно core): **130 файлов, 2.16 МБ**
- `docs/` (внутренняя история разработки самого харнеса): **3 518 файлов, 110.38 МБ**, из них:
  - `docs/cases/` — **88.04 МБ** (1 262 файла, сырые `api-input.json` / `source.json` до 3.27 МБ каждый);
  - `docs/research/` — **15.17 МБ** (включая архив `2026-10-26-raw.zip` на **8.55 МБ**);
  - `dev-skills.png` в корне — **2.93 МБ**.
- Даже shallow-клон (`--depth 1`) тянет **30.86 МБ** в `.git`.

**Как это бьёт по коду:**
- В [harness.py]([checkout]/.agents/scripts/gw/harness.py#L407-L415) `Source.__enter__` делает **полный** `git clone --quiet --no-checkout` всей истории без `--filter=blob:none` на каждый `--install`, `--update` и `--check`.
- В [harness.py]([checkout]/.agents/scripts/gw/harness.py#L180-L220) (`_handed_off`) при `--install`/`--update` внешний процесс сначала клонирует весь репо с GitHub, распаковывает входящий `harness.py` и запускает его с `--from source.repository` (то есть опять URL, а не локальный `source._clone`). Внутренний процесс **клонирует весь 110+ МБ репозиторий второй раз**.
- `pre_push` создаёт временный `git worktree` на все 3 663 файла на диске — отсюда в [harness.py]([checkout]/.agents/scripts/gw/harness.py#L1877-L1879) уже появился таймаут `CHECK_LIMIT = 300.0` и комментарий, что проверки занимают по 60+ секунд.
- **Публичность/приватность**: в публичном репозитории в [rule-failures.md]([checkout]/docs/rule-failures.md#L130-L145) и [cursor.md]([checkout]/docs/hosts/cursor.md#L18-L21) фигурируют названия других ваших проектов (`fimonitor`, `DriftSense`), рабочие цитаты на русском и 88 МБ сырых API-дампов в `docs/cases/`. Стоит проверить, всё ли там намеренно публично.

### 2. Спираль усложнения метасистемы (нагрузка на контекст и «эпициклы правил»)

- [AGENTS.md]([checkout]/AGENTS.md) — **29.8 КБ (~7 500 токенов)** в Tier 1 на каждый старт сессии (у реципиента без `local` — всё равно ~22 КБ / ~5.5k токенов).
- Все скиллы `.agents/skills/` — **187 КБ (~47k токенов)**, механизмы `.agents/mechanisms/` — **224 КБ (~56k токенов)**.
- Открытых вопросов: **306 из 538**, активных `<straw-dog>` / `TODO q-` вне архивов: **487**.
- [docs/rule-failures.md]([checkout]/docs/rule-failures.md) — **6 000 строк, 397 КБ, 141 уникальная запись, 336 инцидентов**.

Свежие записи от 30.12.2026 наглядно показывают замкнутый круг: правило не сработало → предлагается дописать новый гейт или вывод в скрипт → система становится ещё тяжелее → сильные модели всё равно промахиваются мимо нужного правила в огромном графе инструкций. При этом в `rule-failures.md` прямо зафиксирована асимметрия: *"Nothing here authorises deleting a rule"*. Без механизма **списания и консолидации правил** и жёсткого потолка на Tier-1 бюджет энтропия будет только расти.

### 3. Литературно-архаичный стиль вредит и онбордингу, и качеству следования LLM

В [local.rules.md]([checkout]/local.rules.md#L97-L110) (`L9`) задан голос «как писал Лем», и характерный стилизованный синтаксис с инверсиями и плотными причастными оборотами пропитал вообще всё — от README до докстрингов и `SKILL.md` (примеры: *"What a host's call before a tool is answered with: a refusal, where the call names a file the project's list closes to agents"*, *"a finding in nobody's work is scrubbed where it stands"*).
- **Для внешнего читателя** README и скиллы читаются как философский трактат, а не как инженерная документация: трудно быстро понять «что именно ставить, как оно работает за 2 минуты и какие ограничения».
- **Для моделей** нестандартный, синтаксически перегруженный английский в императивных инструкциях повышает вероятность двусмысленного толкования — последний коммит `fb37bbf` прямо это подтверждает (*"two wordings two fresh readers found unclear"*). Стиль отлично подходит для диалогового голоса, но системные спецификации и README выиграют от простого, прямого технического английского.

### 4. Конкретные инженерные проблемы в скриптах и хуках

- **Двойной старт Python и риск переполнения env в [hook.sh]([checkout]/.agents/scripts/gw/hook.sh#L130-L176):**
  - На **каждый** `UserPromptSubmit` запускается: `git` → `sh` → `interpreter()` (ещё 2 вызова `git rev-parse`, хотя выше в файле уже написан быстрый `recorded()` без форков — но в основной ветке он не используется!) → `mktemp` → `cat` → Python #1 ([entry_notice.py]([checkout]/.agents/scripts/gw/entry_notice.py#L28-L32), который в комментарии гордится, что не импортирует `mechanisms.py` ради скорости, но **импортирует 3 564-строчный `questions.py` и `sessions.py`**) → Python #2 (`questions.py --hook`, импортирующий всё то же самое второй раз). На Windows это ощутимые секунды на каждом сообщении.
  - Нет `trap 'rm -f "$payload"' EXIT` — при прерывании или 30-секундном таймауте хука временные файлы утекают.
  - `GW_NOTICE="$notice"` прокидывает до **8 000+ байт** диффа `AGENTS.md` через переменную окружения. На Windows суммарный блок окружения `CreateProcess` ограничен 32 КБ — при крупном `PATH`/окружении это потенциальная точка падения. Вызов `entry_notice` прямо внутри `questions.py --hook` убивает сразу обе проблемы (и удваивает скорость хука).
- **Монолитные «божественные» модули и скрытый цикл импортов:**
  - [questions.py]([checkout]/.agents/scripts/gw/questions.py) — **3 564 строки, 178 функций/классов** в одном файле.
  - [harness.py]([checkout]/.agents/scripts/gw/harness.py) — **2 308 строк**.
  - [inject_rules.py]([checkout]/.agents/scripts/gw/inject_rules.py) (1 261) и [mechanisms.py]([checkout]/.agents/scripts/gw/mechanisms.py) (1 178).
  - Между `questions.py` и [sessions.py]([checkout]/.agents/scripts/gw/sessions.py#L25-L30) — циклическая зависимость, замаскированная ленивыми `from questions import ...` внутри функций. Поскольку скрипты уже используют `sys.path.insert` на каталог `gw/`, ничего не мешает разнести логику по внутренним подмодулям, оставив тонкие CLI-точки входа.
- **Нет лимитов распаковки ZIP в [personal.py]([checkout]/.agents/scripts/gw/personal.py#L163-L171):** `_with_members` рекурсивно читает `archive.read(member)` в память на произвольную глубину без ограничения на глубину вложенности и суммарный объём байт — на большом архиве или zip-бомбе `--all` упадёт по памяти.
- **Хрупкость [pre_commit.sh]([checkout]/.agents/scripts/gw/pre_commit.sh#L1-L20):** опора на недокументированные внутренние имена `GIT_INDEX_FILE` (`index`, `index.lock`, `next-index-...`) и переменную `CLAUDE_CODE_CHILD_SESSION=1` (честно задокументировано в шапке, но не работает в других хостах и может молча сломаться на новом Git).

### 5. Разрыв в поддержке хостов и границы безопасности

- **README vs реальность по хостам**: в [README.md]([checkout]/README.md#L10-L12) стоят равнозначные бейджи `Claude Code`, `Codex`, `Cursor`. Но по вашим же матрицам соответствия:
  - в [cursor.md]([checkout]/docs/hosts/cursor.md#L1-L78) не работают `wake`, `window`, `entry_notice`, а регистрация плодит дубликаты строк;
  - в [codex.md]([checkout]/docs/hosts/codex.md#L1-L68) не проверены `Messaging`, `Entry notice`, `Call refusal`;
  - [before_tool.py]([checkout]/.agents/scripts/gw/before_tool.py#L229) и [before_send.py]([checkout]/.agents/scripts/gw/before_send.py#L112) вообще поддерживают только `"claude-code"`.
  Фактически Claude Code — Tier 1, Codex — partial, Cursor — degraded. Это стоит честно вынести в таблицу в README.
- **Пробелы в [before_tool.py]([checkout]/.agents/scripts/gw/before_tool.py#L140-L195):**
  - `_is_listed` сравнивает пути строково без резолвинга симлинков (*"no link followed"*);
  - для `Grep`/`Glob` любое значение с вайлдкардом пропускается (`_WILDCARD.search(value)` → `continue`), а `Grep(path=".")` по родительской папке не блокируется хуком вообще (вся надежда только на `Read(/path)` в Claude Code);
  - для `Bash`/`PowerShell` (`_is_held`) проверяется только **basename** — это даёт ложные блокировки (нельзя упомянуть `.env` даже в сообщении коммита) и одновременно легко обходится глобом `cat .en*` или строковой конкатенацией.
- **[delete_guard.py]([checkout]/.agents/scripts/gw/delete_guard.py) (969 строк):** понятная реакция на болезненный инцидент с `$home` в PowerShell (23.12.2026), и границы честно описаны. Но почти 1 000 строк эвристического парсинга PowerShell/cmd/bash регулярками внутри core — это бесконечная гонка, которая стратегически не лечит класс проблем (его решает OS-песочница/контейнер). Лучше держать этот скрипт отдельным опциональным инструментом вне core.

---

## Приоритетный план улучшений

**P0 — максимальный эффект при минимальном риске:**
1. **Отделить дистрибуцию core от 110 МБ dogfooding-истории**: либо вынести `docs/cases/` и `docs/research/case-runs/` в отдельный артефактный репозиторий / релизную ветку без `docs/`, либо минимум перевести `Source` на `git clone --filter=blob:none --no-checkout` и передавать в `_handed_off` уже склонированный локальный путь, чтобы не качать репозиторий дважды.
2. **Оптимизировать `hook.sh`**: объединить `entry_notice` внутрь одного вызова `questions.py --hook` (уберёт второй запуск Python и опасную передачу 8 КБ через `GW_NOTICE`), использовать `recorded` перед `interpreter`, добавить `trap 'rm -f "$payload"' EXIT`.
3. **Привести README в соответствие с реальностью**: добавить честную матрицу поддержки хостов (Claude Code / Codex / Cursor) и упростить язык в README и `SKILL.md` (оставив стиль Лема только для диалогового голоса `L9`).

**P1 — архитектурная устойчивость:**
4. **Ввести «правило убывания» и токен-бюджет**: разрешить удалять/сливать правила в `rule-failures.md`, поставить явный потолок на объём Tier-1 `AGENTS.md` (например, ≤ 3–4k токенов) и провести ревизию 306 открытых вопросов / 487 straw-dogs.
5. **Декомпозировать `questions.py` (3.5k LOC) и `harness.py` (2.3k LOC)** на внутренние модули и разорвать цикл `questions` ↔ `sessions`.
6. **Подкрутить edge cases безопасности**: добавить лимиты на размер/глубину распаковки zip в `personal.py`, резолвить `Path.resolve()` в `before_tool.py`, а `delete_guard.py` вынести из core в отдельный пакет/репозиторий.

Если хочешь, могу отдельно разобрать конкретный блок глубже — например, сделать детальный аудит `questions.py` или `harness.py`, либо прогнать сами чеки/тесты (понадобится разрешение на запуск `uv` вне песочницы).
```

### The second round, after the check

```text
Внешний аудитор проверил вашу сверку первого обзора, принял четыре поправки (`GW_NOTICE` > 32 КБ, локальность `L9`, динамику `AGENTS.md` в декабре и точный счёт 315 оперативных straw-dogs, а также отказ от выноса `docs/cases` после перехода на `--filter=blob:none`) и прислал вторую порцию — конкретные дефекты кода, гонки и расхождения записей, которых не было в первом обзоре. Проверь каждое утверждение по дереву:

1. Расхождение `docs/product.md` (вид: what must always hold) с `sessions.py` по A42 (зона Продукта и Лесника).
   - `docs/product.md:145` утверждает: «A42 No session overwrites another — the question store and the sessions' rows refuse a write made on a stale read (the user, 2026-11-16)» (то же повторяют строки 189 и 213).
   - В `sessions.py` ни одна запись строки сессии не проверяет stale read: `write_row` (`sessions.py:326–346`) безусловно заменяет файл через `staging.replace(path)` («nothing is locked: two writes to one row at once leave the later»). Если сессия А делает `--take` (переписывая строку сессии Б в `_mark_taken`, `sessions.py:652`), пока сессия Б двигает свою позицию через `at`, вторая запись молча затирает первую.
   - Между файлами `docs/sessions/rows/<tag>` в `hold()` (`sessions.py:517–539`) и `take_name()` (`sessions.py:574–615`) возможен write-skew: две сессии одновременно читают `rows()`, видят свободный юнит или имя и записывают его каждая в свой файл. При этом двойное имя в `sessions.py:878` даёт `Diagnostic` (код возврата 1), а двойной `holds` в `_held_findings` (`sessions.py:895–910`) — только `Finding`, с которым `sessions.py --check` (`sessions.py:165`) завершается с кодом 0.

2. Неатомарная запись файлов вопросов в `questions.py` при живом мёртвом коде `_replace` (зона Лесника).
   - В `questions.py:3124–3131` определена функция `_replace(path, text)` («in one rename, so a reader never meets half a file»), но она ни разу не вызывается во всём файле (мёртвый код, вдобавок с фиксированным именем `.{path.name}.renaming.tmp` без случайного токена, в отличие от `sessions.py:338`).
   - Реальная запись вопросов в `_Draft.write()` (`questions.py:3470`) делает `path.write_text(...)`, то есть открывает файл с усечением (`O_TRUNC`) на месте. Параллельная сессия, чей хук в этот момент читает `read_store()`, может встретить пустой или недописанный файл.

3. Потеря 2-го и 3-го раскрытых решений (и ложная пометка контекстного вопроса) в `Stop`-хуке `_named_under_the_table` (зона Лесника и Голоса).
   - `AGENTS.md:88` (решение 2 `q-2cbkvs`) разрешает раскрывать под заголовком `⚖️ Decisions` до трёх связанных решений вместе: «related ones, each answerable on its own, at most three, are told out together».
   - В `questions.py:2388–2390` флаг `telling` сбрасывается в `False` сразу после первого найденного `q-id` под заголовком `⚖️`. Если агент раскрывает 2–3 связанных решения под одним заголовком `## ⚖️ Decisions` (без повторения символа `⚖️` в подзаголовке каждого), 2-й и 3-й вопросы никогда не получают метку `asks`.
   - Обратный край того же места: если первая фраза под `## ⚖️ Decisions` упоминает родительский вопрос для контекста перед целевым («В рамках [q-parent](...), нужно решить по [q-child](...):»), `first(line)` забирает `q-parent`, ставит на него `asks` (который последующие ответы не снимают по решению 8) и выключает `telling`, пропуская `q-child`.

4. Коллизия намеренно широкого `_ROW_MEANT` в `passes.py` с локальными переопределениями `/judge` по R7 (зона Практики / Метода).
   - `passes.py:30–31` и `194–207` намеренно проверяют все сырые строки `local.rules.md` (включая прозу внутри `<rule>` и code fences) регуляркой `_ROW_MEANT` (`(?<![^\W_])(?:breaker|judge)[\W_]*=`).
   - Но сам скилл `.agents/skills/judge/SKILL.md:13,17` использует в тексте правил литералы `judge=load-bearing` и `judge=always`. Любое локальное правило в `local.rules.md`, переопределяющее или цитирующее `/judge` с этими словами (как того требует `R7`), уронит `passes.py` и `tickets.py --check` (входящий в `PUSH_CHECKS`).

5. Пробой изоляции `_fingerprint` окна общим счётчиком под корнем и устаревшая причина в `q-dhrg3r` (зона Лесника).
   - `_fingerprint` (`questions.py:1503`, `2591–2598`) намеренно исключает позиции других сессий (`moving=False`), чтобы чужая работа не вызывала перерисовку окна. Но внутрь хешируемого `_drawn()` входит строка `_around()` `open under {root.identity}: {sum(...)}` (`questions.py:1699`), поэтому любой `open` или `close` в чужой ветке под тем же корнем (`q-fjlob4`) всё равно сбрасывает `fingerprint` всем остальным сессиям (в том числе на соседнем ходе, где окно уже стоит сообщением выше; при этом запись в `q-dhrg3r:63` «since any entry's bytes move its fingerprint» описывает прежний код и отстала от текущей реализации).

6. Уточнение по двум уже принятым вами инженерным пунктам (зона Хранителя и Лесника):
   - `hook.sh`: на каждое сообщение в MSYS2 на Windows создаётся не 5, а до 14 процессов — `for record in "$(git rev-parse ...)" "$(git rev-parse ...)"` (`hook.sh:27–28`) запускает оба `git rev-parse` до входа в цикл, плюс внешние `head`, `tr`, `mktemp`, `cat`, `grep` (на каждом событии), два `date` (`hook.sh:171–172`) и `rm`. При живом `.git/gw-interpreter` (`recorded`) прямой `exec "$python" .agents/scripts/gw/questions.py --hook "$host"` (с чтением stdin, локального времени и `entry_notice` внутри одного процесса Python) сокращает путь с 14 процессов до 2 (`git` → `sh` → `exec python`) и убирает временный файл вовсе.
   - `harness.py`: при `--filter=blob:none` в `Source.files()` (`harness.py:442–447`) два отдельных `cat-file blob` для `LICENSE` и `README.md` дадут лишние сетевые обращения к promisor-remote; если сначала проверить их наличие через локальный `git ls-tree --name-only <commit>` и передать найденные пути в единственный `git archive`, все блобы придут одним запросом. А во внутренний запуск `_handed_off` (`harness.py:199–221`) можно передать путь к уже склонированному `source._clone` отдельной переменной окружения, сохранив `--from` равным исходному URL для штампа.
   - Порядок работ для получателей (`q-t5vmk3` vs `q-veooj7`): если починить установку `pre-push` при обновлении раньше, чем `PUSH_CHECKS` (`harness.py:1875`) научится учитывать переопределения схемы записей из `local.rules.md`, то в деревьях вроде DriftSense (где `L4` переопределяет `ticket/P5`, а `tickets.py --check` даёт 173 ошибки) `pre-push` заблокирует пуши документов.
```
