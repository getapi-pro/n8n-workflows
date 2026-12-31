<div align="center">
  <img src="./assets/logo.svg" width="56" height="56" alt="GetAPI Logo" />
  <h1>GetAPI n8n 工作流模板库</h1>
  <p>开箱即用的 n8n 自动化工作流模板，覆盖 AI 视频异步生成、商业生图、语音合成与多模型路由对账。</p>
  <p>
    <a href="./README.md">English</a> · <strong>简体中文</strong>
  </p>
  <p>
    <a href="https://github.com/getapi-pro/n8n-workflows/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/getapi-pro/n8n-workflows/ci.yml?style=flat-square&label=CI" alt="CI" /></a>
    <a href="#工作流模板清单"><img src="https://img.shields.io/badge/Templates-7-0d9488?style=flat-square" alt="7 套模板" /></a>
    <a href="#快速导入与配置"><img src="https://img.shields.io/badge/n8n-v1.x%20%7C%20v2.x-0f766e?style=flat-square" alt="n8n v1.x | v2.x" /></a>
    <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-334155?style=flat-square" alt="MIT 许可" /></a>
  </p>
  <p>
    <a href="#两种接入方式">接入方式</a> · <a href="#工作流模板清单">模板清单</a> · <a href="#快速导入与配置">导入配置</a> · <a href="#可靠性与安全">可靠性与安全</a>
  </p>
</div>

---

## 两种接入方式

按你的 n8n 部署方式选择对应路线，两种方式共用同一个 GetAPI 美元密钥与实时 [GetAPI 透明定价](https://getapi.pro/pricing)。

| 路线 | 适用场景 | 编号 | 认证方式 |
| :--- | :--- | :---: | :--- |
| **内置 HTTP** | **n8n Cloud** 与零插件自托管实例 | `01–05`、`07` | 原生 **Header Auth**（`Authorization: Bearer sk-getapi-...`） |
| **官方节点** | **自托管 n8n**（需要二进制图生视频直连与动态模型下拉） | `06` | **`GetAPI API`** 凭证（`n8n-nodes-getapi-pro >= 0.2.0`） |

> [!TIP]
> **自托管用户推荐直接安装官方社区节点**：安装 [n8n-nodes-getapi-pro](https://www.npmjs.com/package/n8n-nodes-getapi-pro)（源码：[getapi-pro/n8n-nodes-getapi](https://github.com/getapi-pro/n8n-nodes-getapi)），然后导入 `06` 号模板即可免手写 JSON 请求体。

---

## 工作流模板清单

实时单价与已上架模型以 [getapi.pro/pricing](https://getapi.pro/pricing) 与 [getapi.pro/models](https://getapi.pro/models) 为准，仓库内不再硬编码静态价格表。

| 模板文件 | 路线 | 模型与接口 | 要点 |
| :--- | :--- | :--- | :--- |
| [`01-seedance-2.5-async-video-pipeline.json`](./workflows/01-seedance-2.5-async-video-pipeline.json) | 内置 HTTP | `bytedance/seedance-2.5`（`/api/v3/contents/generations/tasks`） | 有界异步轮询（`max_polls`）与 `Stop and Error` 失败退出 |
| [`02-kling-wan-ecommerce-i2v-batch.json`](./workflows/02-kling-wan-ecommerce-i2v-batch.json) | 内置 HTTP | `kuaishou/kling-4.0`、`alibaba/wan-3.0-prime`、`happywan` | DashScope 图生视频完整轮询与超时/失败终止 |
| [`03-nano-banana-3-product-poster-generator.json`](./workflows/03-nano-banana-3-product-poster-generator.json) | 内置 HTTP | `google/nano-banana-3`（`:generateContent`） | Webhook 触发并提取 `image_base64`、`mime_type` 与 `generation_id` |
| [`04-multi-model-llm-smart-router-with-cost-receipt.json`](./workflows/04-multi-model-llm-smart-router-with-cost-receipt.json) | 内置 HTTP | `anthropic/claude-sonnet-4-6`（`/v1/messages`）、`openai/gpt-6.3-astra`（`/v1/responses`）与 `deepseek/deepseek-v4.1-flash-1214`（`/v1/chat/completions`） | 生产级 Webhook 路由：3 档智能分流、跨厂商自动容灾、`/v1/generation` 账单与缓存率核算、Google Sheets 成本台账与 Slack 告警 |
| [`05-minimax-h3-video-and-speech-2.8-voiceover.json`](./workflows/05-minimax-h3-video-and-speech-2.8-voiceover.json) | 内置 HTTP | `minimax/minimax-h3`（`/v2/video_generation`）与 `minimax/speech-2.8-hd`（`/v1/t2a_v2`） | 并行提交视频（完整有界轮询）与 MP3 旁白合成 |
| [`06-official-node-banner-to-video-and-voiceover.json`](./workflows/06-official-node-banner-to-video-and-voiceover.json) | 官方节点 | Nano Banana 3、Seedance 2.5 I2V、MiniMax Speech 2.8 HD、账单回执 | 上游图片二进制直连图生视频、输出 MP4/MP3 并核验美元回执 |
| [`07-product-photo-to-poster-video-cost-ledger.json`](./workflows/07-product-photo-to-poster-video-cost-ledger.json) | 内置 HTTP | `openai/gpt-6.3-astra`、`gemini-nano-banana-3`、`bytedance/seedance-2.6-flash` 与 `seedance-2.6`、`/v1/generation` | 53 节点旗舰营销工坊（已实测 n8n 2.19.5 全链路跑通）：视觉质检止损、实时公开目录算价、Data Table 日预算与创意去重、多页表单人工审批、关闭自动重试的海报 + 首帧视频（`ratio: "adaptive"`）、有界轮询及逐笔 FinOps 美元实扣对账 |

---

## 快速导入与配置

### 路线 A：内置 HTTP 节点（`01` – `05`、`07`）

1. 前往 [getapi.pro/keys](https://getapi.pro/keys) 创建 API Key。
2. 在 n8n 新建 **Header Auth** 凭证，命名为 `GetAPI Header Auth`：
   - **Name**：`Authorization`
   - **Value**：`Bearer sk-getapi-...`
3. 通过 **Workflows / Import from File** 导入 `01` – `05` 或 `07` 任一 JSON，在 HTTP Request 节点绑定 `GetAPI Header Auth`，按画布 Sticky Note 提示执行即可。

### 路线 B：官方社区节点（`06`）

1. 在自托管 n8n 进入 **Settings / Community Nodes / Install**，安装 `n8n-nodes-getapi-pro`。
2. 新建 **GetAPI API** 凭证并填入 API Key（默认 Base URL：`https://api.getapi.pro`）。
3. 导入 [`06-official-node-banner-to-video-and-voiceover.json`](./workflows/06-official-node-banner-to-video-and-voiceover.json)，为 4 个 GetAPI 节点选择该凭证即可运行。

---

## 可靠性与安全

- **零 `$env` 表达式依赖**：全部模板使用 n8n 原生 Header Auth 或 `GetAPI API` 凭证，完美兼容 n8n Cloud 与开启 `N8N_BLOCK_ENV_ACCESS_IN_NODE=true` 的自托管环境。
- **有界异步轮询与明确失败分支**：`01`、`02`、`05` 统一标准化各引擎任务状态，仅在未结束态继续轮询；一旦达到 `max_polls`（默认 `60 × 10s`）或进入 `failed`、`canceled`、`error`、`expired`，立即通过 `Stop and Error` 终止并报错。
- **画布内嵌 Sticky Note 引导**：每套工作流均在顶部配有简洁操作便签。
- **CI 自动校验**：`.github/workflows/ci.yml` 在每次提交和 PR 时运行 `python3 tests/validate_workflows.py`，校验结构、连接、凭证绑定、节点坐标不重叠、零密钥泄露及轮询边界。

---

## 相关链接

- [GetAPI n8n 官方社区节点](https://github.com/getapi-pro/n8n-nodes-getapi)
- [GetAPI 官方 MCP Server](https://github.com/getapi-pro/getapi-mcp-server)
- [GetAPI 示例与防掺水自验工具](https://github.com/getapi-pro/getapi-examples)
- [快速入门与文档](https://getapi.pro/docs/quickstart)
- [美元实时定价](https://getapi.pro/pricing)
- [Seedance vs Kling vs Wan 成本对比](https://getapi.pro/compare/seedance-vs-kling-vs-wan)
- [更新日志](./CHANGELOG.md)
- [X（`@getapi_pro`）](https://x.com/getapi_pro)
- [Telegram（`@getapipro`）](https://t.me/getapipro)

## 许可协议

MIT
