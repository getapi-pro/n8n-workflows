# Changelog

All notable changes to `n8n-workflows` are documented in this file.

## [1.1.0] - 2026-12-31

### Added
- **Flagship studio workflow (`07-product-photo-to-poster-video-cost-ledger.json`)**: 53-node native-only pipeline (45 action nodes + 8 canvas sticky notes) tested end-to-end in n8n 2.19.5 covering Form Trigger upload validation, GPT-6.3 Astra visual QA (`max_completion_tokens`), live `/api/public/catalog` USD pricing, `GetAPI_Campaign_Studio` Data Table daily budget enforcement and title deduplication, 3-concept drafting with self-healing QA retries, multi-page human approval form, retry-disabled Nano Banana 3 hero poster generation, Seedance 2.6 / 2.6 Flash first-frame async video (`ratio: "adaptive"`) with bounded polling, unauthenticated MP4 download, and `/v1/generation` FinOps USD reconciliation.

### Changed
- Expanded `tests/validate_workflows.py` to validate all 7 templates, allow least-privilege unauthenticated catalog reads and MP4 downloads, and enforce `retryOnFail: false` on billable media generation nodes.
- Updated bilingual `README.md` and `README.zh-CN.md` badges and template tables (`Templates-7`, `n8n v1.x | v2.x`).

## [1.0.0] - 2026-12-20

### Added
- **Official node template (`06-official-node-banner-to-video-and-voiceover.json`)**: demonstrates binary chaining using `n8n-nodes-getapi-pro >= 0.2.0` (`Image / Nano Banana 3` to `Video / Seedance 2.5` first-frame binary I2V to `Generation / Get Usage Receipt`, plus parallel `Audio / MiniMax Speech 2.8 HD` voiceover).
- **Bounded async polling & error exits**: added `Wait`, `Normalize State`, `Switch` (success / terminal failure or `max_polls` reached / fallback loop), and `Stop and Error` nodes to workflows `01`, `02`, and `05`.
- **Canvas Sticky Notes**: every workflow now includes a positioned setup note documenting credential setup and polling behavior.
- **GitHub Actions CI**: added `.github/workflows/ci.yml` running `tests/validate_workflows.py` on every push and pull request.
- **Branding & bilingual docs**: added `assets/logo.svg`, refreshed `README.md` and `README.zh-CN.md` with two-track guidance (built-in HTTP nodes vs official `n8n-nodes-getapi-pro` node), and removed hardcoded stale price tables.

### Changed
- **Replaced `$env.GETAPI_API_KEY` with native Header Auth credentials** across all built-in HTTP Request workflows (`01`–`05`) so templates run cleanly on both n8n Cloud and self-hosted instances where `N8N_BLOCK_ENV_ACCESS_IN_NODE=true`.
- **Upgraded `04-multi-model-llm-smart-router-with-cost-receipt.json`** into a true task-type router: routes `coding` to `anthropic/claude-sonnet-4-6` (`/v1/messages` with ephemeral prompt caching) and other tasks to `openai/gpt-6.3-astra` (`/v1/responses` with `instructions`), then fetches the settled `/v1/generation` USD receipt.
- **Strengthened `tests/validate_workflows.py`** to ban `$env` expressions, enforce Header Auth / GetAPI credentials, check unique node IDs and non-overlapping coordinates, require `stickyNote` guides, and verify bounded polling loops.

### Fixed
- Fixed infinite retry risk in `01-seedance-2.5-async-video-pipeline.json` when a task ends in `failed`, `canceled`, `error`, or `expired`.
- Fixed incomplete single-shot polling in `02-kling-wan-ecommerce-i2v-batch.json` and `05-minimax-h3-video-and-speech-2.8-voiceover.json`.
