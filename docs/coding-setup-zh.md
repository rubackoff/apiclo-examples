# 从 Claude Code 到 Codex：自定义 API 接入与 Prompt Cache 成本计算

本文作者参与 ApiClo 项目。例子使用公开接口与价目表。不同账户与 API 路由的实际能力和计费可能不同。

## 1. 选择协议

Claude Code 使用 Anthropic 兼容接口，Codex CLI 使用 Responses API。对于程序中的 OpenAI 兼容请求，检查服务支持的具体 API 路径。

## 2. Claude Code 设置

```bash
export ANTHROPIC_AUTH_TOKEN="YOUR_APICLO_KEY"
export ANTHROPIC_BASE_URL="https://apiclo.com"
export ANTHROPIC_MODEL="claude-sonnet-5-5"
claude
```

## 3. Codex CLI 设置

```toml
model = "gpt-6.3-astra"
model_provider = "apiclaude"

[model_providers.apiclaude]
name = "ApiClo"
base_url = "https://apiclo.com/v1"
env_key = "APICLAUDE_API_KEY"
wire_api = "responses"
```

然后在本机设置 APICLAUDE_API_KEY，启动 Codex。请勿把密钥写入公开代码仓库。

## 4. 用小任务核对缓存费用

选择一个固定前缀，例如代码规范和同一份项目说明。第一次请求记录 API usage、延迟、模型 ID 与账单。在缓存仍有效时重复请求，比较缓存读取、写入和输出。费用计算使用互不重叠的 token 数量。

以 DeepSeek V4.1 Flash 1214 的目录价为例，普通输入每百万 token $0.09，缓存读取 $0.02，输出 $0.34。假设 1,000,000 输入，其中 80% 来自缓存，且有 100,000 输出，未发生额外付费写入，则费用为 $0.068。此结果为算例。

## 5. 如何评估 API 服务

除了单价，还应记录成功任务数量、重试次数、工具调用结果和延迟。使用相同样本重复测试。实际账单以服务端返回的数据为准。

参考资料：[接入文档](https://apiclo.com/knowledge?lang=zh)、[模型目录](https://apiclo.com/models?lang=zh)、[价格](https://apiclo.com/pricing?lang=zh)、[实时价目表](https://apiclo.com/pricing.json)。

