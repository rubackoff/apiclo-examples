# ApiClo 编程客户端配置示例

[English](README.md) · [Русский](README_RU.md)

使用自定义 API 接入 Claude Code、Codex CLI、OpenCode、Cursor、Cline、Roo Code、Trae 和 Goose。请使用自己的 ApiClo API 密钥与账户可用的准确模型 ID。示例根据公开文档整理，客户端的完整联调仍需验证。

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


## 技术教程

[Claude Code 与 Codex 接入及缓存成本计算](docs/coding-setup-zh.md)。
