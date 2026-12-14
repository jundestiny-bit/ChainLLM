<div align="center">

# 🔄 DeepSeek V4.1 Flash `1017` → `1214` 全网迁移追踪

**官方 `1214` 发布动态、别名切换状态与第三方推理平台迁移进度雷达**

[![Target](https://img.shields.io/badge/Migration-1017%20%E2%86%92%201214-2563eb?style=flat-square)](https://api-docs.deepseek.com/zh-cn/updates/)
[![Updated](https://img.shields.io/badge/Last%20Checked-2026--12--15%2007%3A42%20UTC%2B8-16a34a?style=flat-square)](#-迁移进度总览按状态分类)
[![Back](https://img.shields.io/badge/%E2%AC%85%EF%B8%8F%20%E8%BF%94%E5%9B%9E%E4%B8%BB%E6%A6%9C-ChainLLM%20README-0ea5e9?style=flat-square)](./README.md)
[![Calculator](https://img.shields.io/badge/GitHub%20Pages-%E4%BA%A4%E4%BA%92%E5%BC%8F%E6%88%90%E6%9C%AC%E8%AE%A1%E7%AE%97%E5%99%A8-f59e0b?style=flat-square)](https://jundestiny-bit.github.io/ChainLLM/)

</div>

---

> [!IMPORTANT]
> **追踪口径说明（已列迁移变更复核至 `2026-12-15 07:42 UTC+8`）**：
> - `DeepSeek-V4.1-Flash-1214` 于 **`2026-12-14`** 正式发布，全网第三方生态正处于首批同步窗口期。
> - **状态标签**：`✅ 已上线 1214`（已见明确模型 ID / 端点） · `🔄 别名已切`（`deepseek-flash` / `latest` 已指向 `1214`） · `📌 仍锁定 1017`（官网明确锁定 `1017` 快照，未见 `1214` 公告） · `🔍 未见公开声明`（未检索到迁移公告或页面受限）。 目录与公开报价不代表账户实测；版本化 ID 也可能被平台重指向。

---

## 一、DeepSeek 官方 `1214` 动态与别名 / 下线规则

- **迁移状态**：`✅ 已上线 1214` · `🔄 别名已切`
- **官方来源**：[中文更新日志](https://api-docs.deepseek.com/zh-cn/updates/) · [英文更新日志](https://api-docs.deepseek.com/updates/) · [官方定价](https://api-docs.deepseek.com/zh-cn/quick_start/pricing/) · [Hugging Face 权重](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)（同步开源至 ModelScope，MIT 协议）
- **核心变更**：
  1. **发布与别名切换**：`2026-12-14` 正式发布 **`DeepSeek-V4.1-Flash-1214`**（763B 参数，英伟达 GPU 与昇腾 950DT 联合训练），官方网页端、App 与 API 同步切换；**API 调用名 `deepseek-flash` 已直接升级指向 `1214`**。
  2. **定价保持不变**：
     - **国际站（USD / 1M）**：高峰 `$0.300 / $0.006 / $1.200`（`1B = $93.63`）；错峰 `$0.150 / $0.003 / $0.600`（`1B = $46.82`）。
     - **国内站（CNY / 1M）**：高峰 `¥2.00 / ¥0.04 / ¥8.00`（`1B = ¥624.20`）；闲时 `¥1.00 / ¥0.02 / ¥4.00`（`1B = ¥312.10`）。
  3. **`1017` 退场说明**：官方暂未单独公布 `1017` 在第三方生态或独立快照中的强制下线日期；`1017` 开源权重仍保留于 Hugging Face。
  4. **能力升级**：在总输出长度相近的前提下新增**并行工具调用**（缩短端到端等待耗时），并强化 CUA（Computer Use）与长程复杂任务（Terminal Bench 4.1 `61.1`、OSWorld V2.1 `83.3`、SWE-sweep `13.1`、THU-ResearchMath `65.7`）。

---

## 二、迁移进度总览（按状态分类）

| 状态分类 | 平台 / 渠道 | 核心进展摘要 |
| :--- | :--- | :--- |
| **`✅ 已上线 1214`** | **DeepSeek 官方（国际站 / 国内站）** | 网页、App、API（`deepseek-flash`）全量切换 `1214`，定价不变；HF / ModelScope 同步开源。 |
| **`✅ 已上线 1214`** | **OpenRouter、Vercel AI Gateway、Inference.net** | OpenRouter 两个 `latest` 别名均显示 `1214`；Vercel 与 Inference.net 分别上线独立 `1214` 路线，见下表。 |
| **`✅ 已上线 1214`** | **Cloudflare Workers AI** | 独立 `1214` ID 已上线；`2026-12-28` 起旧 `1017` ID 将改由 `1214` 服务（未公布时刻）。 |
| **`✅ 已上线 1214`** | **DreamTo** *(补充观察)* | `dreamto.ai/deepseek-v4-1-flash-1214` 已通过转接 DeepSeek 官方 API 提供 `1214`。 |
| **`📌 仍锁定 1017`** | LiteLLM 目录、RouterPlus、Together AI、Fireworks AI、OpenScale、OpenGateway、Nous Portal、Engy / LLMTR、Straitly、50X AI、Morph、Entrim、BazaarLink、AI/ML API、TokenRouter、UplinkSwitch、DeepRelay.ai、MartLLM、NagaAI、UnoRouter、Fortytwo Network、Inworld、Chutes、Doubleword、APInex、Kado、腾讯云 TokenHub（`1017` 活动页）、ModelScope（`1017` API 页） | 上一轮（`2026-12-14 21:35 UTC+8`）记录的模型页仍标注 `1017` 快照；HF 社区刚发起 [Discussion #14180](https://huggingface.co/spaces/huggingface/InferenceSupport/discussions/14180) 呼吁 Together / Novita / Hyperbolic 等接入 `1214`。 |
| **`🔍 未见公开声明`** | LLM Gateway、OrcaRouter、Infron.ai、Helve、CoralBricks、SrotGateway、Perplexity Orchestrator、packet.ai、SandBase、Numes、火山引擎方舟、阿里云百炼、硅基流动、华为云 MaaS、PPIO / 模力方舟 | 暂未检索到 `1214` 上线或切换公告（部分非锁定 `flash` 端点若直转官方或已隐式跟随，但官方未发声明，不作猜测）。 |

---

## 三、分平台追踪明细

### 3.1 聚合与路由平台

| 平台 | 迁移状态 | 模型 ID / 路由细节 | 保留 `1017` | 单价与备注 | 来源 URL |
| :--- | :---: | :--- | :---: | :--- | :--- |
| **OpenRouter** | `✅ 已上线 1214`<br>`🔄 别名已切` | 独立 `deepseek/deepseek-v4.1-flash-1214`；`~deepseek/deepseek-flash-latest` 与 `:tee` 目录均显示 `1214` | ✅ 独立快照 | `latest` 不锁版本；按实际上游报价 | [1214](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214) · [latest](https://openrouter.ai/~deepseek/deepseek-flash-latest) · [latest:tee](https://openrouter.ai/~deepseek/deepseek-flash-latest:tee) |
| **Vercel AI Gateway** | `✅ 已上线 1214` | 独立 `deepseek/deepseek-v4.1-flash-1214`，不等于旧 `1017` 路线迁移 | ✅ 独立快照 | `1214` 不适用免费额度；需购买 AI Gateway Credits。留存以具体上游为准，不沿用直连政策 | [上线说明](https://vercel.com/changelog/deepseek-v4-1-flash-1214-now-available-on-ai-gateway) · [1214 模型页](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1214) |
| **LiteLLM / Bifrost 目录** | `📌 仍锁定 1017` | 仍记录 `deepseek-v4.1-flash` 与 `1017` 节点，未见 `1214` 行 | ✅ | 维持原目录报价 | [LiteLLM 目录](https://models.litellm.ai/models/deepseek-v4.1-flash) |
| **RouterPlus** | `📌 仍锁定 1017` | 仍锁定 `deepseek/deepseek-v4.1-flash-1017`，未见 `1214` 公告 | ✅ | 维持原报价（锁定 50X `$22.75/1B`） | [RouterPlus 1017](https://routerplus.com/models/deepseek/deepseek-v4.1-flash-1017/) |
| **DreamTo** *(补充观察)* | `✅ 已上线 1214` | 标注通过转接 DeepSeek 官方 API 提供 `deepseek-v4.1-flash-1214` | — | 补充观察节点 | [DreamTo 1214](https://www.dreamto.ai/deepseek-v4-1-flash-1214) |
| **LLM Gateway / OrcaRouter / Infron.ai / Helve** | `🔍 未见公开声明` | 未检索到 `1214` 迁移公告（`OrcaRouter` `deepseek-v4.1-flash-free` 为非后缀路由，`Helve` 随 OR 透传） | — | 待各网关后续公告 | — |

### 3.2 海外直连 / 自托管推理云

> 报价顺序为未命中输入 / 缓存读取 / 输出（USD / 1M）；每 1B 按 [主榜统一负载](./README.md) 测算，非账单。

| 平台 | 迁移状态 | 模型 ID / 路由细节 | 单价与备注 | 来源 URL |
| :--- | :---: | :--- | :--- | :--- |
| **Cloudflare Workers AI** | `✅ 已上线 1214` | `@cf/deepseek-ai/deepseek-v4.1-flash-1214`；`2026-12-28` 起旧 `@cf/deepseek-ai/deepseek-v4.1-flash-1017` ID 仍可调用，但实际服务为 `1214` | `$0.300 / $0.006 / $1.200` ≈ `$93.63/1B`；需要 Workers Paid 或预付 AI Gateway Credits | [官方更新日志](https://developers.cloudflare.com/changelog/post/2026-12-14-deepseek-v4.1-flash-1214-workers-ai/) |
| **Inference.net 直连** | `✅ 已上线 1214` | `deepseek-v4.1-flash-1214`，非 Vercel / OpenRouter 路由 | `$0.088 / $0.007 / $0.698` ≈ `$49.25/1B`；直连新团队默认启用 ZDR，旧团队设置及有状态产品另查 | [1214 模型页](https://inference.net/models/deepseek-v4-1-flash-1214/) · [ZDR 条款](https://inference.net/zero-data-retention/) |

> 截至 `2026-12-14 21:35 UTC+8`，Hugging Face 社区刚发起 [InferenceSupport #14180](https://huggingface.co/spaces/huggingface/InferenceSupport/discussions/14180) 请求主流推理云接入 `1214`，以下保留前次记录，不代表全量复核：

- **📌 仍锁定 `1017`（未迁移）**：**OpenScale**（`$20.27/1B` / `$39` 包月）、**OpenGateway**（Eco `$9.36` / UltraFast）、**Nous Portal**（`$42.61*`）、**Together AI**（标准 / Spot / US-only / Fast）、**Fireworks AI**（Flex / Standard / Ultra-fast）、**Engy / LLMTR**（`$13.98`）、**Straitly**（`$28.09`）、**50X AI**（`$22.75 / $44.22`）、**Morph**（`$58.24`）、**Entrim**（`$63.28`）、**BazaarLink**（`$64.65`）、**AI/ML API**（`$21.07`）、**TokenRouter (`tokenrouter.com`)**（`1017-free` / `$46.81`）、**UplinkSwitch**（`$15.25*–$19.22*`）、**DeepRelay.ai**、**MartLLM**（`$13.57`）、**NagaAI**（`$6.38–$26.04`）、**UnoRouter**（`$3.71` / `:free`）、**Fortytwo Network**（`$93.63` / `:free`）、**Inworld**（`$93.63`）、**Chutes**（`$74.63`）、**Doubleword**（Batch `$31.15` / RT `$52.80`）。
- **🔍 未见公开声明**：**CoralBricks**（`$9.99/月` / `value` `$29.45*`）、**SrotGateway**（`deepseek-v4.1-flash-fast`）。

### 3.3 免费与临期渠道

| 渠道 | 迁移状态 | 当前状态与说明 |
| :--- | :---: | :--- |
| **Perplexity Orchestrator** | `🔍 未见公开声明` | 仍为 `perplexity/deepseek-v4.1-flash`，限时免费将于 **`2026-12-15`** 结束，未见 `1214` 切换说明。 |
| **packet.ai** | `🔍 未见公开声明` | 限时免费同样将于 **`2026-12-15`** 结束（`12-16` 起 `$0.23/$0.85`），未见 `1214` 公告。 |
| **APInex** | `📌 仍锁定 1017` | 免费端点 `free/deepseek-v4.1-flash` 仍标明 `1017`（`15 RPM`），未见 `1214` 公告。 |
| **SandBase / Numes** | `🔍 未见公开声明` | 未见 `1214` 迁移公告。 |
| **Kado** | `📌 仍锁定 1017` | Managed Free 仍标为全量 `1017`（`1,000 次/天` 或 `2M 有效 tokens`），未见 `1214` 公告。 |

### 3.4 国内云大厂

| 国内平台 | 迁移状态 | 当前状态与说明 |
| :--- | :---: | :--- |
| **腾讯云 TokenHub** | `📌 仍锁定 1017` | `12/10 00:00` 已下线 4 个旧 V4 直供 ID；通用 Token Plan `deepseek-v4.1-flash-1017` 限时 3 折至 **`2026-12-15 12:00`**，暂未见 `1214` 上线或切换公告。 |
| **ModelScope 魔搭** | `🔍 权重已开源 / API 未切` | `DeepSeek-V4.1-Flash-1214` 权重已按 MIT 协议同步开源至魔搭；但 `API-Inference` 托管页目前仅见 `1017`（`2 魔粒/次`），尚无切换 `1214` 公告。 |
| **火山引擎方舟 / 阿里云百炼 / 硅基流动 / 华为云 MaaS / PPIO** | `🔍 未见公开声明` | 截至 `2026-12-14 21:35 UTC+8` 均未检索到 `1214` 上线或替换 `1017` 的官方公告。 |
