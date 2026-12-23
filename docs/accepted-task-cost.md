# Coding agent model comparison by cost per accepted task

Use the same source revision, test fixtures, client version, reasoning settings and tool permissions when comparing coding agents. Track accepted changes and total API spend, including failed attempts.

## Reproduce the price calculation

Assume five attempted tasks, four accepted changes, and eight billable calls. Each call uses 10,000 ordinary input tokens and 2,000 output tokens without caching.

Run from the repository root. The commands read the public catalog without invoking models.

```sh
for model in claude-opus-5-6 claude-sonnet-5-6 gpt-6.3-astra gpt-6.2-sol deepseek-v4.1-flash-1214 glm-5.4 qwen4-max; do
  python cost.py "$model" --input 80000 --output 16000
done
```

On December 24, 2026, the published ApiClo rates gave the following estimates (USD).

| Exact model ID | Eight calls | Per accepted task (4) |
| --- | ---: | ---: |
| claude-opus-5-6 | 0.14400 | 0.03600 |
| claude-sonnet-5-6 | 0.10400 | 0.02600 |
| gpt-6.3-astra | 0.05760 | 0.01440 |
| gpt-6.2-sol | 0.03840 | 0.00960 |
| deepseek-v4.1-flash-1214 | 0.01264 | 0.00316 |
| glm-5.4 | 0.01568 | 0.00392 |
| qwen4-max | 0.03632 | 0.00908 |

These are price simulations for a fixed workload. Actual acceptance rates and quality require a controlled evaluation. Check the [current model comparison](https://apiclo.com/knowledge/agent-task-cost#agent-task-comparison) for updated rates.

## Collect your own evidence

Record billed usage for each call separately and avoid counting cache tokens twice. Record whether the change passed the same build, tests and review, and whether any fallback changed the responding model.

Repeat the evaluation with different run orders to reduce the effect of a warm cache or request sequence. If the cache split is missing, preserve the actual billed amount and mark the token breakdown as incomplete.

Suggested CSV columns for collecting results:

```csv
task_id,client_version,requested_model,responding_model,reasoning_setting,revision,attempt,ordinary_input,cache_read,cache_write_5m,cache_write_1h,output,billed_usd,elapsed_seconds,accepted
```

Count accepted tasks once each after aggregating every billable call. With zero accepted tasks, report the total spend and zero accepted tasks. Retain acceptance rate and elapsed time alongside cost per accepted task.

For controlled evaluation methods see the [Uber SWE Benchmark](https://www.uber.com/gh/en/blog/uber-swe-benchmark/) (December 16, 2026) and Reischl and Feurer's [cost-measurement preprint](https://arxiv.org/abs/2612.15434) (December 9, 2026), which also examines missing cache accounting and execution order.

Localized guides: [English](https://apiclo.com/knowledge/agent-task-cost), [Русский](https://apiclo.com/knowledge/agent-task-cost?lang=ru), [中文](https://apiclo.com/knowledge/agent-task-cost?lang=zh), [한국어](https://apiclo.com/knowledge/agent-task-cost?lang=ko), [Türkçe](https://apiclo.com/knowledge/agent-task-cost?lang=tr).

This is maintained by the independent API gateway ApiClo.
