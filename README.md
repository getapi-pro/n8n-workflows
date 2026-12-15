# GetAPI Workflows for n8n (AI Video, Commercial Images & Smart LLM Routing)

[简体中文](./README.zh-CN.md) | **English**

Ready-to-import **n8n v1.x** automation templates powered by [**GetAPI (`https://getapi.pro`)**](https://getapi.pro) using standard built-in n8n nodes (zero community plugin lock-in required). Automate 4K/1080p AI video generation, product poster rendering, voiceover dubbing, and LLM routing under **one USD balance** with **0% top-up fee** and **Zero Prompt Data Retention**.

## Included Templates

| Workflow JSON | Model(s) & Endpoints | Typical GetAPI Standard Price (USD) |
| --- | --- | --- |
| [`01-seedance-2.5-async-video-pipeline.json`](./workflows/01-seedance-2.5-async-video-pipeline.json) | `bytedance/seedance-2.5` (`/api/v3/contents/generations/tasks` + async poll loop) | `$2.465 / 1M` tokens (Save 15%) |
| [`02-kling-wan-ecommerce-i2v-batch.json`](./workflows/02-kling-wan-ecommerce-i2v-batch.json) | `kuaishou/kling-4.0` / `alibaba/wan-3.0-prime` (`/api/v1/services/aigc/image2video/video-synthesis`) | Kling `$0.168/s` (Official parity) · Wan Prime `$0.040/s` (Save 41%) |
| [`03-nano-banana-3-product-poster-generator.json`](./workflows/03-nano-banana-3-product-poster-generator.json) | `google/nano-banana-3` (`POST /v1beta/models/gemini-nano-banana-3:generateContent`) | `$0.025 / image` (Save 26%) |
| [`04-multi-model-llm-smart-router-with-cost-receipt.json`](./workflows/04-multi-model-llm-smart-router-with-cost-receipt.json) | `anthropic/claude-opus-5.5` (`/v1/messages`) / `openai/gpt-6.3-astra` (`/v1/responses`) + `GET /v1/generation` | Opus `$1.00/1M` (Save 75%) · GPT-6.3 `$0.64/1M` (Save 92%) |
| [`05-minimax-h3-video-and-speech-2.8-voiceover.json`](./workflows/05-minimax-h3-video-and-speech-2.8-voiceover.json) | `minimax/minimax-h3` (`/v2/video_generation`) + `minimax/speech-2.8-hd` (`/v1/t2a_v2`) | H3 `$0.080/s` · Speech `$1.00/10k chars` (Official parity) |

## Quick Import Setup (2 Minutes)

1. Obtain an API Key at [`https://getapi.pro/keys`](https://getapi.pro/keys) (Stripe from `$2`, Alipay/WeChat Pay from `$1`, `0%` platform fee).
2. Add environment variable `GETAPI_API_KEY=sk-getapi-...` in your n8n container/runner environment (or bind an HTTP Header Auth credential).
3. In n8n, open **Workflows -> Import from File...** and select any `.json` file from `workflows/`.

## Links

- [GetAPI Documentation & Quickstart](https://getapi.pro/docs/quickstart)
- [Transparent USD Rate Card](https://getapi.pro/pricing)
- [Seedance vs Kling vs Wan Cost Comparison](https://getapi.pro/compare/seedance-vs-kling-vs-wan)
- [Telegram Developer Community](https://t.me/getapipro)
