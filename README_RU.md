# Примеры подключения ApiClo

[English](README.md) · [简体中文](README_ZH.md)

Настройки Claude Code, Codex CLI, OpenCode, Cursor, Cline, Roo Code, Trae и Goose через ApiClo. Используйте собственный API-ключ и доступный вашему аккаунту точный ID модели. Примеры сверены с открытыми руководствами, авторизованные проверки в клиентах ещё требуются.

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

## По теме

- [Когда добавлять `/v1` к базовому адресу](https://apiclo.com/knowledge/api-base-url?lang=ru)
- [Как устроен единый баланс для чата, Telegram и API](https://apiclo.com/knowledge/shared-balance?lang=ru)
- [Расчёт стоимости Prompt Cache](docs/cache-cost-ru.md)
