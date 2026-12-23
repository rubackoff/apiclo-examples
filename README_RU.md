# Примеры подключения ApiClo

[English](README.md) · [简体中文](README_ZH.md)

Настройки Claude Code, Codex CLI, OpenCode, Cursor, Cline, Roo Code, Trae и Goose через ApiClo. Используйте собственный API-ключ и доступный вашему аккаунту точный ID модели. Примеры сверены с открытыми руководствами, авторизованные проверки в клиентах ещё требуются.


## Claude Opus 5.6 и Sonnet 5.6 через API

[Anthropic представила модели](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) 21 декабря 2026 года. Точные Model ID и публичные тарифы ApiClo на эту дату, USD за миллион токенов:

| Model ID | Вход | Выход | Чтение кэша | Запись 5 мин | Запись 1 ч |
|---|---:|---:|---:|---:|---:|
| `claude-opus-5-6` | $1.20 | $3.00 | $0.15 | $1.50 | $2.40 |
| `claude-sonnet-5-6` | $0.80 | $2.50 | $0.08 | $1.00 | $1.60 |

Для Claude Code укажите `ANTHROPIC_BASE_URL=https://apiclo.com` и свой ключ ApiClo по [инструкции подключения](https://apiclo.com/knowledge/claude-code-api?lang=ru). Выберите точный ID как `ANTHROPIC_MODEL`. Доступность для аккаунта проверяйте через `/v1/models`. Стандартные маршруты Claude могут использовать защитную или связанную с доступностью резервную маршрутизацию.

Сравните условный запрос на 10 000 обычных входных токенов и 2 000 выходных по актуальным ставкам обеих моделей:

```bash
python cost.py claude-opus-5-6 --input 10000 --output 2000
python cost.py claude-sonnet-5-6 --input 10000 --output 2000
```

На дату запуска оценки составляют $0.018 и $0.013 соответственно. Калькулятор читает только [публичный прайс](https://apiclo.com/pricing.json) и не вызывает модели. Стоимость принятой задачи зависит от токенов, повторных попыток и кэша. ApiClo — независимый API-шлюз.

[Калькулятор стоимости Claude API и Claude Code](https://apiclo.com/knowledge/claude-api-pricing?lang=ru#claude-cost-calculator) в браузере сравнивает актуальные тарифы, запись кэша на 5 минут и 1 час и стоимость принятой задачи.

Модельные страницы и актуальные тарифы — [Claude Opus 5.6](https://apiclo.com/models/claude-opus-5-6?lang=ru) · [Claude Sonnet 5.6](https://apiclo.com/models/claude-sonnet-5-6?lang=ru).

## Первый текстовый запрос

Задайте ключ в переменной окружения `APICLO_API_KEY` и запустите **один** пример из этой папки. Каждый отправляет платный запрос к [DeepSeek V4.1 Flash](https://apiclo.com/knowledge/deepseek-glm-qwen-kimi-api?lang=ru) с ID `deepseek-v4.1-flash-1214`. Сначала проверьте доступ к модели и [текущую цену](https://apiclo.com/pricing?lang=ru).

- [Python 3.9+](chat.py) — `python chat.py`
- [Node.js 18+](chat.mjs) — `node chat.mjs`
- [POSIX shell с curl 7.55+](chat.sh) — `sh chat.sh`

Python и Node выводят ответ модели. curl возвращает JSON с текстом в `choices[0].message.content`. При HTTP 401 проверьте ключ, при 429 подождите перед повтором. Не отправляйте ключ другим людям и не сохраняйте его в Git.

## Настройка клиентов

| Клиент | Настройка |
|---|---|
| Claude Code | [claude-code.sh](claude-code.sh), [документация](https://apiclo.com/knowledge/claude-code-api?lang=ru) |
| Codex CLI | [codex.config.toml](codex.config.toml), [документация](https://apiclo.com/knowledge/codex-custom-api?lang=ru) |
| OpenCode | [opencode.json](opencode.json), [документация](https://opencode.ai/docs/providers) |
| Cursor | [Подключение](https://apiclo.com/knowledge/cursor?lang=ru) через доступный в вашей версии пользовательский API |
| Cline / Roo Code | [OpenAI Compatible](https://apiclo.com/knowledge/vscode-agent-api?lang=ru), Base URL https://apiclo.com/v1 |
| Trae | [Custom Config](https://apiclo.com/knowledge/trae-api?lang=ru), Base URL https://apiclo.com/v1 для OpenAI-совместимого формата |
| Goose | [Custom provider](https://apiclo.com/knowledge/goose-api?lang=ru), полный URL https://apiclo.com/v1/chat/completions, если требуется путь запроса |

Ключ храните в переменной окружения, не в репозитории. Учитывайте возможности выбранной модели и ограничения клиента.

Калькулятор стоимости по публичному [pricing.json](https://apiclo.com/pricing.json):

```bash
python cost.py gpt-6.3-astra --input 4000 --read 16000 --output 2000
```

Счётчики обычного входа, чтения и записи кэша не должны пересекаться. Результат — расчёт по ставкам каталога, без выполнения запроса модели.

## Сколько стоит одна принятая правка кода?

Допустим, агент взял пять задач. Четыре правки прошли проверку. Всего получилось восемь оплачиваемых запросов с учётом повторных попыток и нерешённой задачи. В каждом запросе 10 000 входных токенов без кэша и 2 000 выходных.

Из корня репозитория запустите одну из команд. Каждая считает стоимость **всех восьми запросов** по текущим ставкам. Скрипту нужен интернет для загрузки прайса. Платных запросов к моделям он не делает.

```bash
python cost.py deepseek-v4.1-flash-1214 --input 80000 --output 16000
python cost.py glm-5.4 --input 80000 --output 16000
```

По ставкам на 21 декабря 2026 года восемь запросов к DeepSeek обошлись бы в **$0,01264**. Делим на четыре принятые правки и получаем **$0,00316 за правку**. При том же расходе токенов для GLM получится **$0,01568** за серию и **$0,00392 за правку**. Число попыток и принятых правок условное. Качество моделей в этом примере не измерялось.

При реальном сравнении суммируйте затраты на все попытки отдельно для каждой модели. Если ни одна правка не прошла проверку, укажите общую сумму и ноль принятых правок. [Как учесть повторные попытки и кэш](https://apiclo.com/knowledge/agent-task-cost?lang=ru).

- [Расчёт для семи моделей и поля для протокола измерений](docs/accepted-task-cost.md)

## По теме

- [Когда добавлять `/v1` к базовому адресу](https://apiclo.com/knowledge/api-base-url?lang=ru)
- [Как устроен единый баланс для чата, Telegram и API](https://apiclo.com/knowledge/shared-balance?lang=ru)
- [Расчёт стоимости Prompt Cache](docs/cache-cost-ru.md)

## Собственные модели для Pi и Oh My Pi (OMP)

Два конфигурационных файла с четырьмя точными ID публичного каталога: Claude Sonnet 5.6, Claude Opus 5.6, DeepSeek V4.1 Flash 1214 и GLM 5.4. Первый тест выполняйте с текстом.

| Клиент | Добавить в существующий файл | Пример | Выбор |
|---|---|---|---|
| Pi | ~/.pi/agent/models.json | [pi.models.json](pi.models.json) | /model |
| Oh My Pi | ~/.omp/agent/models.yml | [omp.models.yml](omp.models.yml) | omp models find apiclo; /model |

Задайте APICLO_API_KEY в терминале запуска. В Pi используется `$APICLO_API_KEY`, в OMP — имя переменной без знака доллара. Сохраните остальных провайдеров. Проверьте точный ID и фактическую стоимость в кабинете. Конфигурации сверены с документацией и публичным каталогом; оплачиваемые запросы при этой проверке не отправлялись.

[Pi](https://apiclo.com/knowledge/pi-api?lang=ru) · [Oh My Pi](https://apiclo.com/knowledge/oh-my-pi-api?lang=ru) · [Тарифы](https://apiclo.com/pricing?lang=ru).
