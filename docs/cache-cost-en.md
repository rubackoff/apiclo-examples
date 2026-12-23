# Estimating prompt-cache costs for coding APIs

ApiClo publishes catalog prices in its [pricing.json](https://apiclo.com/pricing.json) endpoint. This example uses public Claude tariff V3 and other catalog rates observed on December 23, 2026. Actual usage, model routing and account-specific rates may differ.

## Separate the token categories

Given ordinary input, cache-read, cache-write and output token counts, multiply each by its own per-million-token rate and add the costs. Make sure the categories do not overlap; some providers report cached tokens as a subset of total input. Count one-hour cache writes separately if applicable.

| Exact model ID | Input USD/M | Output USD/M | Cache read USD/M | Cache write USD/M |
|---|---:|---:|---:|---:|
| claude-sonnet-5-6 | 0.80 | 2.50 | 0.08 | 1.00 |
| claude-opus-5-6 | 1.20 | 3.00 | 0.15 | 1.50 |
| claude-sonnet-5-5 | 0.80 | 2.50 | 0.08 | 1.00 |
| claude-fable-5-2 | 2.40 | 6.00 | 0.30 | 3.00 |
| gpt-6.3-astra | 0.60 | 0.60 | 0.15 | 0.75 |
| deepseek-v4.1-flash-1214 | 0.09 | 0.34 | 0.02 | — |
| glm-5.4 | 0.12 | 0.38 | 0.065 | — |

The Claude write column shows the 5-minute rate; one-hour rates are separate in pricing.json.

For example, 4,000 ordinary input tokens, 16,000 cache-read tokens and 2,000 output tokens on the listed GPT-6.3 Astra route cost an estimated $0.006, before any cache-write charges.

```bash
python cost.py gpt-6.3-astra --input 4000 --read 16000 --output 2000
```

This example is a calculation from listed prices, not a measured inference run.

## Run your own controlled comparison

1. Fix the model and coding task, including the tool schema and repeated prompt prefix.
2. Run the task once and record the response's usage and actual bill. Repeat within the applicable cache lifetime.
3. Compare each billing category, elapsed time, task correctness and number of retries.
4. Repeat on a different model or gateway, preserving task and input conditions.

The most meaningful figure is the cost per completed task, including retries and output, rather than token price alone. Cache lifetime, minimum eligible length, usage fields and writing costs differ between models and providers.

See [ApiClo prompt-cache billing guide](https://apiclo.com/knowledge/prompt-cache-cost), [client setup](https://apiclo.com/knowledge/api-setup), and [OpenAI prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching).
