# Примеры подключения ApiClo

[English](README.md) · [简体中文](README_ZH.md)

Настройки Claude Code, Codex CLI, OpenCode, Cursor, Cline, Roo Code, Trae и Goose через ApiClo. Используйте собственный API-ключ и доступный вашему аккаунту точный ID модели. Примеры сверены с открытыми руководствами, авторизованные проверки в клиентах ещё требуются.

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


## Дополнительное руководство

[Расчёт стоимости Prompt Cache](docs/cache-cost-ru.md).
