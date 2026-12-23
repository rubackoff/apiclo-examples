# ApiClo 编程客户端配置示例

[English](README.md) · [Русский](README_RU.md)

使用自定义 API 接入 Claude Code、Codex CLI、OpenCode、Cursor、Cline、Roo Code、Trae 和 Goose。请使用自己的 ApiClo API 密钥与账户可用的准确模型 ID。示例根据公开文档整理，客户端的完整联调仍需验证。


## Claude Opus 5.6 与 Sonnet 5.6 API 接入

[Anthropic 于 2026 年 12 月 21 日发布两款模型](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)。以下是当天核对的 ApiClo 准确模型 ID 与每百万 token 美元费率：

| API 模型 ID | 输入 | 输出 | 缓存读取 | 缓存写入 5 分钟 | 缓存写入 1 小时 |
|---|---:|---:|---:|---:|---:|
| `claude-opus-5-6` | $1.20 | $3.00 | $0.15 | $1.50 | $2.40 |
| `claude-sonnet-5-6` | $0.80 | $2.50 | $0.08 | $1.00 | $1.60 |

按照 [Claude Code 中文接入教程](https://apiclo.com/knowledge/claude-code-api?lang=zh)，将 `ANTHROPIC_BASE_URL` 设为 `https://apiclo.com`，并使用自己的 ApiClo API 密钥。将准确模型 ID 设为 `ANTHROPIC_MODEL`。通过 `/v1/models` 核对账户可用模型。标准 Claude 线路可能因保护机制或容量情况使用备用路由。

假设一次请求有 10,000 个普通输入 token 和 2,000 个输出 token，可按当前价目表估算两款模型的费用：

```bash
python cost.py claude-opus-5-6 --input 10000 --output 2000
python cost.py claude-sonnet-5-6 --input 10000 --output 2000
```

发布当日的估算分别为 0.018 美元和 0.013 美元。脚本仅读取 [公开价目表](https://apiclo.com/pricing.json)，无需密钥，也不会调用付费模型。实际任务成本取决于 token 用量、重试和提示缓存。ApiClo 是独立 API 中转平台.

通过网页上的 [Claude API 与 Claude Code 费用计算器](https://apiclo.com/knowledge/claude-api-pricing?lang=zh#claude-cost-calculator)，可按当前费率比较模型、5 分钟与 1 小时缓存写入费用以及每个验收任务的成本。

模型专题页与实时费率 — [Claude Opus 5.6](https://apiclo.com/models/claude-opus-5-6?lang=zh) · [Claude Sonnet 5.6](https://apiclo.com/models/claude-sonnet-5-6?lang=zh).

## 如何发送第一个 API 请求？

将密钥保存在环境变量 `APICLO_API_KEY` 中，在当前目录任选一个示例运行。每个示例都会向 [DeepSeek V4.1 Flash](https://apiclo.com/knowledge/deepseek-glm-qwen-kimi-api?lang=zh) 发送一次付费请求，模型 ID 为 `deepseek-v4.1-flash-1214`。请先确认账户有权使用该模型，并查看[当前价格](https://apiclo.com/pricing?lang=zh)。

- [Python 3.9+](chat.py) — `python chat.py`
- [Node.js 18+](chat.mjs) — `node chat.mjs`
- [POSIX shell 和 curl 7.55+](chat.sh) — `sh chat.sh`

Python 和 Node 直接输出模型回复。curl 输出 JSON，回复正文位于 `choices[0].message.content`。遇到 HTTP 401 时请检查密钥，遇到 429 时请稍后重试。请勿分享密钥或将其提交到 Git。

## 客户端配置

| 客户端 | 配置 |
|---|---|
| Claude Code | [配置示例](claude-code.sh)，[接入文档](https://apiclo.com/knowledge/claude-code-api?lang=zh) |
| Codex CLI | [配置示例](codex.config.toml)，[接入文档](https://apiclo.com/knowledge/codex-custom-api?lang=zh) |
| OpenCode | [配置示例](opencode.json)，[提供者文档](https://opencode.ai/docs/providers) |
| Cursor | [自定义 API 接入](https://apiclo.com/knowledge/cursor?lang=zh)，具体功能取决于客户端版本 |
| Cline / Roo Code | [兼容 API 配置](https://apiclo.com/knowledge/vscode-agent-api?lang=zh)，Base URL 为 https://apiclo.com/v1 |
| Trae | [自定义模型](https://apiclo.com/knowledge/trae-api?lang=zh)，OpenAI 兼容 Base URL 为 https://apiclo.com/v1 |
| Goose | [自定义提供者](https://apiclo.com/knowledge/goose-api?lang=zh)，如需要完整请求地址则配置 https://apiclo.com/v1/chat/completions |

密钥请保存在本地环境变量或客户端的安全存储中，不要提交到代码仓库。

## 按量计费及 Prompt Cache

```bash
python cost.py gpt-6.3-astra --input 4000 --read 16000 --output 2000
```

脚本从 [公开价目表](https://apiclo.com/pricing.json) 读取价格，不发送模型请求。普通输入、缓存读取及写入数量不可重复计算。实际费用由账户、模型和路由决定。

## 每次通过验收的代码修改要花多少钱？

假设编程智能体处理了 5 个任务，其中 4 个通过了验收。把重试和未完成的任务也算在内，一共调用了 8 次 API。假设每次调用都用了 10,000 个未命中缓存的输入 token 和 2,000 个输出 token。

在仓库根目录运行以下任意一条命令，即可按当前公开价格估算 **8 次调用的总费用**。脚本需要联网读取价目表，无需 API 密钥，也不会调用付费模型。

```bash
python cost.py deepseek-v4.1-flash-1214 --input 80000 --output 16000
python cost.py glm-5.4 --input 80000 --output 16000
```

按 2026 年 12 月 21 日的价格计算，DeepSeek 的总费用为 **0.01264 美元**。除以 4 次通过验收的修改，平均每次为 **0.00316 美元**。按相同的 token 用量计算，GLM 的总费用为 **0.01568 美元**，平均每次为 **0.00392 美元**。这里的任务数和重试次数均为假设值，不能用来判断模型的实际成功率。

实际对比时，请按模型分别汇总所有计费调用。如果没有任何修改通过验收，请记录总费用和通过数 0，避免除以零。[如何计算重试和缓存费用](https://apiclo.com/knowledge/agent-task-cost?lang=zh)。

- [七种模型的成本计算与测量记录字段](docs/accepted-task-cost.md)

## 相关教程

- [API 中转地址末尾要不要加 `/v1`？](https://apiclo.com/knowledge/api-base-url?lang=zh)
- [网页聊天、Telegram 和 API 如何共用余额？](https://apiclo.com/knowledge/shared-balance?lang=zh)
- [Claude Code 与 Codex 接入及缓存成本计算](docs/coding-setup-zh.md)

## Pi 与 Oh My Pi（OMP）自定义 API 配置

两个配置文件包含公开目录中的四个准确模型 ID：Claude Sonnet 5.6、Claude Opus 5.6、DeepSeek V4.1 Flash 1214 和 GLM 5.4。初次测试建议使用文本。

| 客户端 | 合并至现有文件 | 配置示例 | 选择模型 |
|---|---|---|---|
| Pi | ~/.pi/agent/models.json | [pi.models.json](pi.models.json) | /model |
| Oh My Pi | ~/.omp/agent/models.yml | [omp.models.yml](omp.models.yml) | omp models find apiclo；/model |

在启动客户端的终端中设置 APICLO_API_KEY。Pi 的 JSON 使用 `$APICLO_API_KEY`，OMP 的 YAML 仅填写变量名。保留已有供应商。请在账户中核对准确模型 ID 和实际费用。示例已按照当前文档与公开目录检查，未执行付费模型调用。

[Pi 中文接入](https://apiclo.com/knowledge/pi-api?lang=zh) · [OMP 中文接入](https://apiclo.com/knowledge/oh-my-pi-api?lang=zh) · [实时价格](https://apiclo.com/pricing?lang=zh)。
