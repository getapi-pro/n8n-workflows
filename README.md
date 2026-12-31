<div align="center">
  <img src="./assets/logo.svg" width="56" height="56" alt="GetAPI Logo" />
  <h1>GetAPI Workflows for n8n</h1>
  <p>Production-ready n8n automation templates for AI video, commercial images, voiceover, and smart LLM routing with receipt auditing.</p>
  <p>
    <strong>English</strong> · <a href="./README.zh-CN.md">简体中文</a>
  </p>
  <p>
    <a href="https://github.com/getapi-pro/n8n-workflows/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/getapi-pro/n8n-workflows/ci.yml?style=flat-square&label=CI" alt="CI" /></a>
    <a href="#workflow-templates"><img src="https://img.shields.io/badge/Templates-7-0d9488?style=flat-square" alt="7 Templates" /></a>
    <a href="#quick-import-setup"><img src="https://img.shields.io/badge/n8n-v1.x%20%7C%20v2.x-0f766e?style=flat-square" alt="n8n v1.x | v2.x" /></a>
    <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-334155?style=flat-square" alt="MIT License" /></a>
  </p>
  <p>
    <a href="#choose-your-setup">Two Tracks</a> · <a href="#workflow-templates">Templates</a> · <a href="#quick-import-setup">Setup</a> · <a href="#reliability--security">Reliability</a>
  </p>
</div>

---

## Choose Your Setup

Use whichever track matches your n8n deployment. Both share the same GetAPI USD key and live [GetAPI pricing](https://getapi.pro/pricing).

| Track | Best For | Files | Authentication |
| :--- | :--- | :---: | :--- |
| **Built-in HTTP** | **n8n Cloud** and zero-plugin self-hosted instances | `01–05`, `07` | Native **Header Auth** (`Authorization: Bearer sk-getapi-...`) |
| **Official Node** | **Self-hosted n8n** needing binary image-to-video chaining & dynamic model dropdowns | `06` | **`GetAPI API`** credential (`n8n-nodes-getapi-pro >= 0.2.0`) |

> [!TIP]
> **Self-hosted and want zero manual JSON payloads?** Install the official community node [n8n-nodes-getapi-pro](https://www.npmjs.com/package/n8n-nodes-getapi-pro) (`github.com/getapi-pro/n8n-nodes-getapi`) and import template `06`.

---

## Workflow Templates

Pricing and model availability are maintained dynamically at [getapi.pro/pricing](https://getapi.pro/pricing) and [getapi.pro/models](https://getapi.pro/models).

| Template JSON | Track | Models & Endpoints | Highlights |
| :--- | :--- | :--- | :--- |
| [`01-seedance-2.5-async-video-pipeline.json`](./workflows/01-seedance-2.5-async-video-pipeline.json) | Built-in HTTP | `bytedance/seedance-2.5` (`/api/v3/contents/generations/tasks`) | Bounded polling (`max_polls`), terminal failure exit via `Stop and Error` |
| [`02-kling-wan-ecommerce-i2v-batch.json`](./workflows/02-kling-wan-ecommerce-i2v-batch.json) | Built-in HTTP | `kuaishou/kling-4.0`, `alibaba/wan-3.0-prime`, `happywan` | DashScope image-to-video with bounded polling and `Stop and Error` |
| [`03-nano-banana-3-product-poster-generator.json`](./workflows/03-nano-banana-3-product-poster-generator.json) | Built-in HTTP | `google/nano-banana-3` (`:generateContent`) | Webhook POST trigger returning extracted `image_base64`, `mime_type`, and `generation_id` |
| [`04-multi-model-llm-smart-router-with-cost-receipt.json`](./workflows/04-multi-model-llm-smart-router-with-cost-receipt.json) | Built-in HTTP | `anthropic/claude-sonnet-4-6` (`/v1/messages`), `openai/gpt-6.3-astra` (`/v1/responses`) & `deepseek/deepseek-v4.1-flash-1214` (`/v1/chat/completions`) | Production Webhook router: 3-tier classification, cross-provider failover, `/v1/generation` FinOps audit, Google Sheets ledger & Slack budget/failover alerts |
| [`05-minimax-h3-video-and-speech-2.8-voiceover.json`](./workflows/05-minimax-h3-video-and-speech-2.8-voiceover.json) | Built-in HTTP | `minimax/minimax-h3` (`/v2/video_generation`) & `minimax/speech-2.8-hd` (`/v1/t2a_v2`) | Parallel video (bounded poll loop) and MP3 voiceover synthesis |
| [`06-official-node-banner-to-video-and-voiceover.json`](./workflows/06-official-node-banner-to-video-and-voiceover.json) | Official Node | Nano Banana 3, Seedance 2.5 I2V, MiniMax Speech 2.8 HD, Receipt | Direct binary image-to-video chaining, MP4/MP3 binary outputs, and cost audit |
| [`07-product-photo-to-poster-video-cost-ledger.json`](./workflows/07-product-photo-to-poster-video-cost-ledger.json) | Built-in HTTP | `openai/gpt-6.3-astra`, `gemini-nano-banana-3`, `bytedance/seedance-2.6-flash` & `seedance-2.6`, `/v1/generation` | Flagship 53-node studio (tested end-to-end in n8n 2.19.5): visual QA, live catalog quotes, Data Table budget & history deduplication, human approval form, retry-disabled poster + first-frame video (`ratio: "adaptive"`), bounded polling, and FinOps USD reconciliation |

---

## Quick Import Setup

### Track A: Built-in HTTP Nodes (`01` – `05`, `07`)

1. Create an API key at [getapi.pro/keys](https://getapi.pro/keys).
2. In n8n, create a **Header Auth** credential named `GetAPI Header Auth`:
   - **Name**: `Authorization`
   - **Value**: `Bearer sk-getapi-...`
3. Open **Workflows / Import from File**, choose any JSON `01` – `05` or `07`, assign `GetAPI Header Auth` to the HTTP Request nodes, and follow the canvas Sticky Note instructions.

### Track B: Official Community Node (`06`)

1. In self-hosted n8n, go to **Settings / Community Nodes / Install** and install `n8n-nodes-getapi-pro`.
2. Create a **GetAPI API** credential with your API key (default Base URL: `https://api.getapi.pro`).
3. Import [`06-official-node-banner-to-video-and-voiceover.json`](./workflows/06-official-node-banner-to-video-and-voiceover.json), select your credential on each GetAPI node, and run.

---

## Reliability & Security

- **Zero `$env` dependencies**: uses native n8n Header Auth / `GetAPI API` credentials, so imports work cleanly on n8n Cloud and self-hosted setups with `N8N_BLOCK_ENV_ACCESS_IN_NODE=true`.
- **Bounded async video loops**: `01`, `02`, and `05` normalize engine-specific statuses, loop only while pending, enforce `max_polls` (default `60` x `10s`), and exit explicitly through `Stop and Error` on `failed`, `canceled`, `error`, `expired`, or timeout.
- **Built-in canvas Sticky Notes**: every workflow documents required credentials and configurable fields right on the canvas.
- **Automated CI validation**: `.github/workflows/ci.yml` executes `python3 tests/validate_workflows.py` on every push and pull request to verify schema, connections, credential usage, non-overlapping positions, and zero leaked secrets.

---

## Links

- [Official GetAPI n8n Community Node](https://github.com/getapi-pro/n8n-nodes-getapi)
- [Official GetAPI MCP Server](https://github.com/getapi-pro/getapi-mcp-server)
- [GetAPI Examples & Authenticity Verifier](https://github.com/getapi-pro/getapi-examples)
- [GetAPI Quickstart & Documentation](https://getapi.pro/docs/quickstart)
- [Live USD Pricing](https://getapi.pro/pricing)
- [Seedance vs Kling vs Wan Comparison](https://getapi.pro/compare/seedance-vs-kling-vs-wan)
- [Changelog](./CHANGELOG.md)
- [X (`@getapi_pro`)](https://x.com/getapi_pro)
- [Telegram (`@getapipro`)](https://t.me/getapipro)

## License

MIT
