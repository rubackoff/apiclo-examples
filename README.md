# ApiClo client examples

[Русский](README_RU.md) · [简体中文](README_ZH.md)

Examples for using your ApiClo API key with coding clients and calculating token costs. These are project-maintained examples, based on public documentation. They require your own ApiClo account and a model enabled for it. Configurations were reviewed against the linked guides; authenticated end-to-end runs remain to be conducted.


## Claude Opus 5.6 and Sonnet 5.6 API

[Anthropic announced both models](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) on December 21, 2026. ApiClo publishes the following exact model IDs and rates (USD per million tokens, checked on the launch date):

| API model ID | Input | Output | Cache read | Cache write 5m | Cache write 1h |
|---|---:|---:|---:|---:|---:|
| `claude-opus-5-6` | $1.20 | $3.00 | $0.15 | $1.50 | $2.40 |
| `claude-sonnet-5-6` | $0.80 | $2.50 | $0.08 | $1.00 | $1.60 |

For Claude Code, use `ANTHROPIC_BASE_URL=https://apiclo.com` and your own ApiClo key following the [configuration guide](https://apiclo.com/knowledge/claude-code-api). Select either ID as `ANTHROPIC_MODEL`. Check account availability through `/v1/models`. Standard Claude routes may have protective or capacity-related fallback.

Compare a hypothetical 10,000 fresh input tokens and 2,000 output tokens at each model's current rates:

```bash
python cost.py claude-opus-5-6 --input 10000 --output 2000
python cost.py claude-sonnet-5-6 --input 10000 --output 2000
```

At launch these figures are $0.018 and $0.013 respectively. The estimator only reads the [live price catalog](https://apiclo.com/pricing.json) and makes no inference requests. Actual task cost depends on token usage, retries and cache charges. ApiClo is an independent gateway.

Use the [Claude API and Claude Code cost calculator](https://apiclo.com/knowledge/claude-api-pricing#claude-cost-calculator) in your browser to compare current model rates, 5-minute and 1-hour cache writes, and cost per accepted task.

Model pages and live rates — [Claude Opus 5.6](https://apiclo.com/models/claude-opus-5-6) · [Claude Sonnet 5.6](https://apiclo.com/models/claude-sonnet-5-6).

## First text request

Set `APICLO_API_KEY` privately in your environment. Run **one** example from this folder. Each sends a billable request to [DeepSeek V4.1 Flash](https://apiclo.com/knowledge/deepseek-glm-qwen-kimi-api) using the exact ID `deepseek-v4.1-flash-1214`. Check [current rates](https://apiclo.com/pricing) and account access first.

- [Python 3.9+](chat.py) — `python chat.py`
- [Node.js 18+](chat.mjs) — `node chat.mjs`
- [POSIX shell with curl 7.55+](chat.sh) — `sh chat.sh`

Python and Node print the reply. curl prints the JSON response, including `choices[0].message.content`. For HTTP 401 check the key. For 429 wait before retrying. Never share the key or commit it to Git.

## Quick start

Never commit an API key. Set the required environment variable locally and choose an exact model ID from the [model catalog](https://apiclo.com/models). Start with a small request to check model and tool support. A separate client subscription is governed by that client.

| Client | Configuration | Reference |
|---|---|---|
| Claude Code | [claude-code.sh](claude-code.sh) | [Setup](https://apiclo.com/knowledge/claude-code-api) |
| Codex CLI | [codex.config.toml](codex.config.toml); set APICLAUDE_API_KEY | [Setup](https://apiclo.com/knowledge/codex-custom-api) |
| OpenCode | [opencode.json](opencode.json); set APICLAUDE_API_KEY | [Provider docs](https://opencode.ai/docs/providers) |
| Cursor | Supported custom OpenAI base URL, https://apiclo.com/v1, ApiClo key; availability depends on version and feature | [Setup](https://apiclo.com/knowledge/cursor) |
| Cline | OpenAI Compatible, https://apiclo.com/v1, key, exact model ID | [Setup](https://apiclo.com/knowledge/vscode-agent-api) |
| Roo Code | OpenAI Compatible, https://apiclo.com/v1, key, exact model ID | [Setup](https://apiclo.com/knowledge/vscode-agent-api) |
| Trae | Custom model, OpenAI-compatible base URL https://apiclo.com/v1 when supported | [Setup](https://apiclo.com/knowledge/trae-api) |
| Goose | Custom OpenAI-compatible provider; full endpoint https://apiclo.com/v1/chat/completions if the field asks for a full URL | [Setup](https://apiclo.com/knowledge/goose-api) |

Claude Code example uses the Messages API and Codex uses Responses. Other integrations should follow the client/provider protocol documented for that model.

## Token cost estimator

Run with Python 3 (standard library only, no API key required).

```bash
python cost.py gpt-6.3-astra --input 4000 --read 16000 --output 2000
```

Reads published prices from [pricing.json](https://apiclo.com/pricing.json). Input, read, write, and output counts must be mutually exclusive based on the provider's documented usage. An estimate uses catalog rates, and actual billing may vary by account, routing and tariff. No inference request is made.

## What does an accepted code change cost?

Suppose a coding agent tries five tasks. Four patches pass review. Across all five tasks the agent makes eight billable calls, including retries and the failed task. For this example each call uses 10,000 uncached input tokens and 2,000 output tokens.

Run either estimate from the repository root. Each command prices the **whole batch** against the current public catalog. It requires internet access and makes no paid model calls.

```bash
python cost.py deepseek-v4.1-flash-1214 --input 80000 --output 16000
python cost.py glm-5.4 --input 80000 --output 16000
```

At the rates checked on 21 December 2026, the DeepSeek batch cost an estimated **$0.01264**. Divide by four accepted changes to get **$0.00316 per change**. The same token counts for GLM cost **$0.01568**, or **$0.00392 per change**. These are hypothetical workloads. We did not measure model success rates.

For a real comparison, add up all billed attempts for each model separately. If no patch passes, report the total spend and zero accepted changes. [How to count retries and cache charges](https://apiclo.com/knowledge/agent-task-cost).

- [Seven-model worked comparison and task-level measurement worksheet](docs/accepted-task-cost.md)

## Related guides

- [When to include `/v1` in a client’s base URL](https://apiclo.com/knowledge/api-base-url)
- [How the shared balance works across chat, Telegram and API calls](https://apiclo.com/knowledge/shared-balance)
- [Prompt-cache cost calculation](docs/cache-cost-en.md)

## Pi and Oh My Pi (OMP) custom model files

These are text-first configurations for four exact model IDs in the current public catalog: Claude Sonnet 5.6, Claude Opus 5.6, DeepSeek V4.1 Flash 1214 and GLM 5.4.

| Client | Merge into existing file | Configuration | Selection |
|---|---|---|---|
| Pi coding agent | ~/.pi/agent/models.json | [pi.models.json](pi.models.json) | /model |
| Oh My Pi | ~/.omp/agent/models.yml | [omp.models.yml](omp.models.yml) | omp models find apiclo; /model |

Set APICLO_API_KEY in the terminal where you start the client. Keep existing providers. Pi uses `$APICLO_API_KEY` in JSON and OMP uses the bare variable name in YAML. Begin with a short text task and confirm the exact model ID and actual charge in your account. The fixtures were checked against current documentation and the public catalog; authenticated model calls were not performed.

[Pi setup](https://apiclo.com/knowledge/pi-api) · [OMP setup](https://apiclo.com/knowledge/oh-my-pi-api) · [Current token rates](https://apiclo.com/pricing).

한국어 / Türkçe: [Pi와 OMP 설정](docs/pi-omp-ko.md) · [Pi ve OMP yapılandırması](docs/pi-omp-tr.md).
