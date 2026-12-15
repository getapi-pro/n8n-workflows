# GetAPI x n8n 自动化视频/生图/大模型路由工作流模板集

**简体中文** | [English](./README.md)

面向 [**GetAPI (`https://getapi.pro`)**](https://getapi.pro) 的即导即用 **n8n v1.x** 自动化模板包（全部仅使用 n8n 原生内置 HTTP / Wait / If / Webhook 节点，零额外社区插件依赖）。同一把纯美元密钥打通 **Seedance 2.5**、**可灵 4.0**、**万相 3.0 Prime**、**MiniMax H3 & Speech 2.8**、**Nano Banana 3**、**Claude Opus 5.5** 与 **GPT-6.3 Astra**，**0% 充值手续费**、**24h Cloudflare R2 视频直链**、**零提示词留存**。

## 内置 5 套核心模板

1. `workflows/01-seedance-2.5-async-video-pipeline.json` — Seedance 2.5 异步视频生成与自动轮询（`POST /api/v3/contents/generations/tasks`）
2. `workflows/02-kling-wan-ecommerce-i2v-batch.json` — 电商商品图转视频批处理（可灵 4.0 `$0.168/秒` 官方同价 / 万相 3.0 Prime `$0.040/秒` 省 41%）
3. `workflows/03-nano-banana-3-product-poster-generator.json` — Nano Banana 3 商业海报生图 Webhook 流水线（`$0.025/张` 省 26%）
4. `workflows/04-multi-model-llm-smart-router-with-cost-receipt.json` — 编程/长文智能选型路由并自动拉取 `GET /v1/generation` 精确账单回执
5. `workflows/05-minimax-h3-video-and-speech-2.8-voiceover.json` — MiniMax H3 视频画面 + Speech 2.8 HD 配音双路自动化工作流

## 两分钟导入使用

1. 在 [GetAPI 控制台](https://getapi.pro/zh-cn/keys) 创建纯美元 Key（Stripe `$2` 起充、支付宝/微信 `$1` 起充、`0%` 手续费）。
2. 在 n8n 部署环境变量配置 `GETAPI_API_KEY`（或在对应 HTTP Request 节点绑定凭据）。
3. 在 n8n 点击 **Import from File...** 导入 `workflows/` 下任意 JSON 即可运行。

- [官网文档中心](https://getapi.pro/zh-cn/docs/quickstart) ｜ [实时美元价目表](https://getapi.pro/zh-cn/pricing) ｜ [Seedance vs 可灵 vs 万相对比](https://getapi.pro/zh-cn/compare/seedance-vs-kling-vs-wan) ｜ [Telegram 群](https://t.me/getapipro)
