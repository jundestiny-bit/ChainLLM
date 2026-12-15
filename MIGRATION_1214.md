<div align="center">

# 🔄 DeepSeek V4.1 Flash `1017` → `1214` 全网迁移追踪

**官方 `1214` 发布动态、别名切换状态与第三方推理平台迁移进度雷达**

[![Target](https://img.shields.io/badge/Migration-1017%20%E2%86%92%201214-2563eb?style=flat-square)](https://api-docs.deepseek.com/zh-cn/updates/)
[![Updated](https://img.shields.io/badge/Last%20Checked-2026--12--15%2018%3A10%20UTC%2B8-16a34a?style=flat-square)](#-迁移进度总览按状态分类)
[![Back](https://img.shields.io/badge/%E2%AC%85%EF%B8%8F%20%E8%BF%94%E5%9B%9E%E4%B8%BB%E6%A6%9C-ChainLLM%20README-0ea5e9?style=flat-square)](./README.md)
[![Calculator](https://img.shields.io/badge/GitHub%20Pages-%E4%BA%A4%E4%BA%92%E5%BC%8F%E6%88%90%E6%9C%AC%E8%AE%A1%E7%AE%97%E5%99%A8-f59e0b?style=flat-square)](https://jundestiny-bit.github.io/ChainLLM/)

</div>

---

> [!IMPORTANT]
> **追踪口径说明（截至 `2026-12-15 18:10 UTC+8`）**：
> - `DeepSeek-V4.1-Flash-1214` 于 **`2026-12-14`** 正式发布，全网第三方生态正处于首批同步窗口期。
> - **状态标签**：`✅ 已上线 1214`（已见明确模型 ID / 端点） · `🔄 别名已切`（`deepseek-flash` / `latest` 已指向 `1214`） · `📋 官方目录`（确认列名、未实测直连调用） · `⏳ 待上线`（官方预告、未确认可用） · `📌 仍锁定 1017`（官网锁定 `1017` 快照，未见 `1214` 公告） · `🔍 未见公开声明`（未检索到迁移公告或页面受限）。
> - **统计边界**：目录与公开报价不代表账户实测；版本化 ID 也可能被平台重指向；以下不把 `1214` 衍生版（Uncensored / Abliterated / Silk / OrcaCyber）计作标准快照。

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
| **`✅ 已上线 1214`** | **OpenRouter** *(14 节点 + `:batch` + `:free`)* | `deepseek/deepseek-v4.1-flash-1214` 已上线 14 条供应商路由（Pareto **`$23.41/1B`** 起），新增 `:batch`（**`$16.46/1B`**）与 `:free` 页面；`~deepseek/deepseek-flash-latest` 已切至 `1214`；`:tee` 实查描述仍标注 `1017`（历史用量仍含 `1017`）。 |
| **`✅ 已上线 1214`** | **Vercel AI Gateway、Inference.net 直连** | 各有独立 `1214` ID；Vercel `1214` 详情页现展 10 家供应商（DeepInfra `51% off` `$26.48/1B`、Pareto `$23.88/1B`），逐上游 `Free Credit: No`。 |
| **`✅ 已上线 1214`** | **PPIO 派欧云** *(国内独立模型页)* | 已上线 `deepseek/deepseek-v4.1-flash-1214` 独立模型介绍与接入页（单价以控制台为准）。 |
| **`✅ 已上线 1214`** | **AIHubMix、TeamoRouter、Runware 直连、Qveris** | `18:10` 新收录：`AIHubMix`（`$0.1617/$0.6468`）、`TeamoRouter`（官方价 85 折 + `:free`）、`Runware 直连`（恒定 `$52.80/1B` + `$2` 赠金）、`Qveris`（Credits 计价）。 |
| **`✅ 已上线 1214`** | **Fireworks AI、Nous Portal、TokenRouter、AI/ML API、CoralBricks、SandBase** | `14:45` 复核新确认上线：`Fireworks` Ready、`Nous` `$0.08/$0.10`（与 `1017` 并存）、`TokenRouter` `$0.15/$0.60`、`CoralBricks` 全档位公告、`SandBase` `$0.30/$0.006/$1.20`、`AI/ML API` 标准+去审查版。 |
| **`✅ 已上线 1214`** | **Cloudflare Workers AI** | 独立 `1214` ID 已上线；`2026-12-28` 起旧 `1017` ID 将改由 `1214` 服务（未公布时刻）。 |
| **`✅ 已上线 1214`** | **DreamTo** *(补充观察)* | `dreamto.ai/deepseek-v4-1-flash-1214` 已通过转接 DeepSeek 官方 API 提供 `1214`。 |
| `✅ 已上线 1214` | **RouterPlus、LLM Gateway、EvoLink、Novita、NanoGPT** | 已见官方 `1214` 路线，部分与 `1017` 并存。 |
| `✅ 已上线 1214` | **Fireworks Serverless、Inworld、Ollama Cloud** | 可用独立 `1214` ID；不代表原有别名或加速档同步迁移。 |
| `✅ 已上线 1214` | **OpenCode Go、OpenDesign 标准线、OpenKodo 套餐** | OpenKodo 已官宣全套餐开放；OpenCode Go 普通版与 Console Fast 分开核对。 |
| `✅ 已上线 1214` | **腾讯云 TokenHub 原厂直供、百度千帆推理 API V2** | 腾讯原厂直供别名已指向 `1214`；千帆官方更新记录列为 12 月 15 日上新。 |
| `📋 官方目录` | **Chutes、Concentrate.ai、AI 速汇、Kilo、DeepInfra、OpenCode Console Fast** | 官方目录明确列 `1214`（`Chutes` 目录价更新为 `$0.35/$0.049/$1.40`，在 OR 有 `1214` 路线）；直连未实测。 |
| `⏳ 待上线` | **Together Serverless、Modal、OpenDesign Eco** | 已预告或在准备，不计为上线。 |
| **`📌 仍锁定 1017`** | **OpenRouter (`:tee` 别名)**、LiteLLM 目录、OpenScale、OpenGateway、Engy / LLMTR、Straitly、50X AI、Morph 直连、Entrim、BazaarLink、UplinkSwitch、DeepRelay.ai、MartLLM、NagaAI、UnoRouter、Fortytwo Network、Doubleword、APInex、Kado、腾讯云 TokenHub（`1017` 活动页）、ModelScope（`1017` API 页） | 截至 `2026-12-15 14:45 UTC+8` 官网直连页仍标注 `1017` 快照；HF 社区已发起 [Discussion #14180](https://huggingface.co/spaces/huggingface/InferenceSupport/discussions/14180) 呼吁 Together / Novita / Hyperbolic 等接入 `1214`（Novita 已上线，见 §3.2）。 |
| **`🔍 未见公开声明`** | OrcaRouter、Infron.ai、Helve、SrotGateway、Perplexity Orchestrator、packet.ai、Numes、CodingPass / Command Code、火山引擎方舟、阿里云百炼、硅基流动、华为云 MaaS、模力方舟 | 暂未检索到 `1214` 上线或切换公告（部分非锁定 `flash` 端点若直转官方或已隐式跟随，但官方未发声明，不作猜测）。 |

---

## 三、分平台追踪明细

### 3.1 聚合与路由平台

| 平台 | 迁移状态 | 模型 ID / 路由细节 | 保留 `1017` | 单价与备注 | 来源 URL |
| :--- | :---: | :--- | :---: | :--- | :--- |
| **OpenRouter** | `✅ 已上线 1214`<br>`🔄 别名已切` | `deepseek/deepseek-v4.1-flash-1214` 已上线 **14 条供应商路由**，新增 `:batch`（`$0.05/$0.002/$0.20` = **`$16.46/1B`**）与 `:free` 页；`~deepseek/deepseek-flash-latest` 指向 `1214`；`:tee` 实查描述仍标 `1017` | ✅ 独立快照 | **`$23.41 ~ $145.15/1B`**（`:batch` `$16.46/1B`，未计 OR 5.5% 充值费） | [1214](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214) · [1214:batch](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214:batch) · [1214:free](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214:free) · [latest:tee](https://openrouter.ai/~deepseek/deepseek-flash-latest:tee) |
| **Vercel AI Gateway** | `✅ 已上线 1214` | 独立 `deepseek/deepseek-v4.1-flash-1214`（10 家供应商，主推 DeepInfra `51% off` `$0.10/$0.0029/$0.29` = **`$26.48/1B`**；Pareto `$23.88/1B`；首页 `-51%` `$0.05` 为简写） | ✅ 独立快照 | `1214` 逐上游 `Free Credit: No`；通用 `$5` 横幅不代表本模型可用。留存以具体上游为准 | [上线说明](https://vercel.com/changelog/deepseek-v4-1-flash-1214-now-available-on-ai-gateway) · [1214 模型页](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1214) |
| **AIHubMix** | `✅ 已上线 1214` | `deepseek-v4.1-flash-1214` 与 `1017` 并存（1M 上下文） | ✅ 独立快照 | `1214` `$0.1617 / — / $0.6468`；`1017` 限时 4 折 `$0.062 / — / $0.248`（约 `$19.35*/1B`） | [1214 模型页](https://aihubmix.com/model/deepseek-v4.1-flash-1214) · [对比页](https://aihubmix.com/compare/deepseek-v4.1-flash-1017/deepseek-v4.1-flash-1214) |
| **TeamoRouter** | `✅ 已上线 1214`<br>`🔄 别名已切` | `deepseek-flash-1214`、`deepseek-flash`（自动跟随）、`1017` 与 `:free` | ✅ 独立快照 | 官方价 85 折（高峰 `$79.59/1B` / 错峰 `$39.79/1B`）；OpenAI/Anthropic 双协议；`No training`，`$5` 起充 | [1214 公告](https://teamorouter.com/blogs/deepseek-v4-1-flash-1214) · [Free](https://teamorouter.com/models/deepseek-flash-free) |
| **LiteLLM / Bifrost 目录** | `📌 仍锁定 1017` | 仍记录 `deepseek-v4.1-flash` 与 `1017` 节点，未见 `1214` 行 | ✅ | 维持原目录报价 | [LiteLLM 目录](https://models.litellm.ai/models/deepseek-v4.1-flash) |
| **RouterPlus** | `✅ 已上线 1214` | `deepseek/deepseek-v4.1-flash-1214` | ✅ 独立快照 | 五个上游：Novita、Inference.net、Chutes、Bitdeer、Boundless；不等于各上游直连 | [模型页](https://routerplus.com/models/deepseek/deepseek-v4-1-flash-1214/) |
| **LLM Gateway** | `✅ 已上线 1214` | `deepseek/deepseek-v4.1-flash-1214`，已列 DeepSeek 上游 | — | 高峰 `$0.30 / $0.006 / $1.20` / 1M | [官方路由](https://llmgateway.io/models/deepseek-v4.1-flash-1214/deepseek) |
| **EvoLink** | `✅ 已上线 1214` | `deepseek-v4.1-flash-1214`；旧 Flash 别名仍走 `1017` | ✅ 旧别名 | `$0.295 / $0.0059 / $1.177` / 1M，约 `$91.92/1B`，未计额外费用 | [模型页](https://evolink.ai/zh/deepseek-v4-1-flash-1214) · [更新日志](https://evolink.ai/zh/changelog) |
| **Concentrate.ai** | `📋 官方目录` | 目录列 Relace、Crusoe、Cloudflare、DeepSeek | ✅ 独立条目 | 目录价有舍入，不折算 1B | [官方目录](https://concentrate.ai/models/deepseek-v4-1-flash-1214) |
| **AI 速汇** | `📋 官方目录` | 供应商目录把 `deepseek-flash` 列为 `1214` | — | 不是原厂端点；无账户调用核验 | [官方目录](https://www.aisuhui.com/en/models/) |
| **NanoGPT** | `✅ 已上线 1214` | `deepseek/deepseek-v4.1-flash-1214` | — | 自动路由 `$0.30 / $0.006 / $1.20` / 1M，约 `$93.63/1B`；不外推到订阅额度 | [API 示例与价格](https://nano-gpt.com/models/text/deepseek/deepseek-v4.1-flash-1214) |
| **Nous Portal** | `📋 官方目录` | `deepseek/deepseek-v4.1-flash-1214` | ✅ 独立条目 | 输入 / 输出 `$0.10 / $0.40` / 1M；缓存读价待核，不推断 `latest` 已切 | [模型目录](https://portal.nousresearch.com/models) |
| **Kilo** | `📋 官方目录` | `deepseek/deepseek-v4.1-flash-1214` | — | 页面引用 OpenRouter 价格，输入 / 输出 `$0.10 / $0.40` / 1M；不将展示的 `$0.00` 视为缓存免费承诺 | [模型页](https://kilo.ai/models/deepseek-deepseek-v4-1-flash-1214) |
| **DreamTo** *(补充观察)* | `✅ 已上线 1214` | 标注通过转接 DeepSeek 官方 API 提供 `deepseek-v4.1-flash-1214` | — | 补充观察节点 | [DreamTo 1214](https://www.dreamto.ai/deepseek-v4-1-flash-1214) |
| **OrcaRouter / Infron.ai / Helve** | `🔍 未见公开声明` | 未检索到 `1214` 迁移公告（`OrcaRouter` `deepseek-v4.1-flash-free` 为非后缀路由，`Helve` 随 OR 透传） | — | 待各网关后续公告 | — |

<details>
<summary>📊 展开 1214 网关分上游报价（OpenRouter / Vercel）</summary>

来源：[OpenRouter](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214) · [Vercel](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1214#providers-and-pricing)。按 [主榜](./README.md) 每 1B 的 `95M` 未命中输入、`855M` 缓存读取、`50M` 输出测算，单价单位为 USD / 1M。仅列本次目录快照，同价路线合并；未计充值费，折扣、分时和显示精度可能影响实付。**不改写固定 `1017` 榜，也不据此认定同名厂商直连已切换。**

| 网关 · 上游 | 输入 | 缓存读 | 输出 | 1B 估算 | 备注 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Vercel · Pareto Inference** | `$0.080` | `$0.0015` | `$0.300` | **`$23.88`** | 页面低价档，另有分档；具体时段待核 |
| **Vercel · DeepInfra** | `$0.10` | `$0.0029` | `$0.29` | **`$26.48`** | 51% off；按页面显示精度估算，不替代直连价 |
| **OpenRouter · DeepInfra** | `$0.098` | `$0.00294` | `$0.294` | **`$26.52`** | 51% off；缓存读精度与直连页不同 |
| **OpenRouter · Inferact vLLM** | `$0.018` | `$0.004` | `$0.450` | **`$27.63`** | 低输入价不等于所有负载最低价 |
| **OpenRouter / Vercel · Relace** | `$0.100` | `$0.002` | `$0.400` | **`$31.21`** | 标准档；[Vercel](https://vercel.com/ai-gateway/models/providers/relace) 的 `1214` 为 FP4，较同渠道 `1017` 的 `$29.23/1B` 高约 `6.8%` |
| **OpenRouter · Morph** | `$0.100` | `$0.003` | `$0.400` | **`$32.07`** | 仅此网关路线 |
| **OpenRouter · Cohere** | `$0.100` | `$0.0025` | `$0.500` | **`$36.64`** | 仅此网关路线 |
| **OpenRouter · Relace Prime** | `$0.017` | `$0.017` | `$0.500` | **`$41.15`** | 缓存读取与未命中输入同价 |
| **OpenRouter · Makora** | `$0.100` | `$0.003` | `$0.600` | **`$42.07`** | 仅此网关路线 |
| **OpenRouter · Featherless** | `$0.100` | `$0.004` | `$0.600` | **`$42.92`** | 仅此网关路线 |
| **OpenRouter / Vercel · Fireworks、Parasail** | `$0.150` | `$0.003` | `$0.600` | **`$46.82`** | [Fireworks 目录](https://vercel.com/ai-gateway/models/providers/fireworks)另列 `1017` Ultrafast |
| **OpenRouter · Cloudflare、Pareto Inference / Vercel · Boundless** | `$0.150` | `$0.003` | `$0.600` | **`$46.82`** | 网关报价，不代表原厂直连价 |
| **Vercel · DeepSeek** | `$0.150` | `$0.003` | `$0.600` | **`$46.82`** | 页面低价档，另有分档 |
| **Vercel · Inference.net** | `$0.090` | `$0.007` | `$0.700` | **`$49.54`** | 按页面显示精度估算；此路线标注 ZDR: No |
| **OpenRouter · Inference.net** | `$0.088` | `$0.009` | `$0.698` | **`$50.96`** | 同价项合并；直连缓存读取见 §3.2 |
| **OpenRouter · Particle AI** | `$0.050` | `$0.003` | `$0.900` | **`$52.32`** | 仅此网关路线 |
| **OpenRouter · Crusoe** | `$0.2117` | `$0.00511` | `$0.876` | **`$68.28`** | 27% off |
| **OpenRouter · DeepSeek** | `$0.300` | `$0.006` | `$1.200` | **`$93.63`** | 目录显示价，不套用其他渠道的峰谷时段 |
| **OpenRouter · Chutes** | `$0.2975` | `$0.04165` | `$1.190` | **`$123.37`** | 15% off；与直连目录不同 |

</details>

<details>
<summary>📎 OpenRouter 1214：10:37 的 14 路目录快照</summary>

> 按 `1B = 95M 未命中输入 + 855M 缓存读取 + 50M 输出` 计算（未计 OR `5.5%` 充值手续费），1.0M 上下文。延迟、吞吐、在线率来自目录快照，非本库实测；与上方快照并列，仅保留观察时点，不合并排名：

| 排名 | OpenRouter `1214` 供应商节点 | 未命中输入 (`/M`) | 缓存读取 (`/M`) | 输出 (`/M`) | 1B 成本 | 目录延迟 / 吞吐 / 在线率 |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | **Pareto Inference** | `$0.075` | `$0.0015` | `$0.300` | **`$23.41`** | `0.44s` / `185 tok/s` / `--` |
| 2 | **Inferact vLLM** | `$0.018` | `$0.0040` | `$0.450` | **`$27.63`** | `0.45s` / `221 tok/s` / `96.33%` |
| 3 | **Tenstorrent** | `$0.100` | `$0.0020` | `$0.390` | **`$30.71`** | `0.78s` / `61 tok/s` / `91.66%` |
| 4 | **Relace** | `$0.100` | `$0.0020` | `$0.400` | **`$31.21`** | `0.63s` / `218 tok/s` / `100.00%` |
| 5 | **Cohere** | `$0.100` | `$0.0025` | `$0.500` | **`$36.64`** | `1.26s` / `115 tok/s` / `100.00%` |
| 6 | **Relace Prime** | `$0.017` | `$0.0170` | `$0.500` | **`$41.15`** | `0.54s` / `205 tok/s` / `100.00%` |
| 7 | **Makora** | `$0.100` | `$0.0030` | `$0.600` | **`$42.07`** | `0.46s` / `81 tok/s` / `100.00%` |
| 8 | **Featherless** | `$0.100` | `$0.0040` | `$0.600` | **`$42.92`** | `1.20s` / `120 tok/s` / `98.09%` |
| 9 | **DeepSeek 官方路由 / Parasail / Cloudflare** | `$0.150` | `$0.0030` | `$0.600` | **`$46.82`** | `0.71s–1.41s` / `67–160 tok/s` / `100%` |
| 12 | **inference.net** *(双节点同价)* | `$0.088` | `$0.0090` | `$0.698` | **`$50.96`** | `0.41s–0.53s` / `131–132 tok/s` / `96–98%` |
| 13 | **Crusoe** *(27% off)* | `$0.2117` | `$0.00511` | `$0.876` | **`$68.28`** | `0.71s` / `222 tok/s` / `100.00%` |
| 14 | **Chutes** | `$0.350` | `$0.0490` | `$1.400` | **`$145.15`** | `2.24s` / `38 tok/s` / `100.00%` |

</details>

### 3.2 海外直连 / 自托管推理云

> 报价顺序为未命中输入 / 缓存读取 / 输出（USD / 1M）；每 1B 按 [主榜统一负载](./README.md) 测算，非账单。

| 平台 | 迁移状态 | 模型 ID / 路由细节 | 单价与备注 | 来源 URL |
| :--- | :---: | :--- | :--- | :--- |
| **Cloudflare Workers AI** | `✅ 已上线 1214` | `@cf/deepseek-ai/deepseek-v4.1-flash-1214`；`2026-12-28` 起旧 `@cf/deepseek-ai/deepseek-v4.1-flash-1017` ID 仍可调用，但实际服务为 `1214` | `$0.300 / $0.006 / $1.200` ≈ `$93.63/1B`；需要 Workers Paid 或预付 AI Gateway Credits | [官方更新日志](https://developers.cloudflare.com/changelog/post/2026-12-14-deepseek-v4.1-flash-1214-workers-ai/) |
| **Inference.net 直连** | `✅ 已上线 1214` | `deepseek-v4.1-flash-1214`，非 Vercel / OpenRouter 路由 | `$0.088 / $0.007 / $0.698` ≈ `$49.25/1B`；直连新团队默认启用 ZDR，旧团队设置及有状态产品另查 | [1214 模型页](https://inference.net/models/deepseek-v4-1-flash-1214/) · [ZDR 条款](https://inference.net/zero-data-retention/) |
| **Novita** | `✅ 已上线 1214` | `deepseek/deepseek-v4.1-flash-1214`（Novita 托管，FP8） | `$0.30 / $0.006 / $1.20` ≈ `$93.63/1B`；另有旧 `1017` | [发布公告](https://blogs.novita.ai/deepseek-v4-1-flash-1214-on-novita-ai/) · [模型页](https://novita.ai/models/model-detail/deepseek-deepseek-v4-1-flash-1214) |
| **Chutes** | `📋 官方目录` | 官方语言模型目录列 `DeepSeek V4.1 Flash-1214` 为 TEE；直连调用 ID 待核 | `$0.35 / $0.049 / $1.40` ≈ `$145.15/1B`（对齐 OR 节点）；TEE 不等于审计后 ZDR | [官方目录](https://chutes.ai/models/?type=language) |
| **Fireworks AI** | `✅ 已上线 1214` | `accounts/fireworks/models/deepseek-v4p1-flash-1214`，直连 Serverless 标为 Ready | `$0.15 / $0.003 / $0.60` ≈ `$46.82/1B`；不代表旧 `1017` Flex / Ultra-fast 已切 | [官方模型页](https://fireworks.ai/models/deepseek-ai/deepseek-v4p1-flash-1214) |
| **Inworld** | `✅ 已上线 1214` | `inworld/models/deepseek-v4.1-flash-1214`，上下文 `524.3K` / 最大输出 `131.1K` | `$0.30 / $0.006 / $1.20` ≈ `$93.63/1B`；不据此认定请求全部自托管 | [API 示例与价格](https://inworld.ai/models/inworld-models-deepseek-v4-1-flash-1214) |
| **Ollama Cloud** | `✅ 已上线 1214` | `deepseek-v4.1-flash:1214-cloud` 与 `:1017-cloud` 并存 | 不推断未带版本的 `:cloud`；本地 MLX `:763b-a16b-1214-mxfp8` 是另一标签 | [版本与命令](https://ollama.com/library/deepseek-v4.1-flash) |
| **DeepInfra** | `📋 官方目录` | `deepseek-ai/DeepSeek-V4.1-Flash-1214`，FP8 | 51% off，页面显示 `$0.098 / $0.003 / $0.294`；折后缓存读价有舍入，见上方网关对照 | [模型页](https://deepinfra.com/deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| **Nous Portal** | `✅ 已上线 1214` | `deepseek/deepseek-v4.1-flash-1214`（与 `1017` 并存） | `In $0.08 / Out $0.10` / 1M（未列缓存价） | [Nous Models](https://portal.nousresearch.com/models) |
| **TokenRouter (`tokenrouter.com`)** | `✅ 已上线 1214` | `deepseek/deepseek-v4.1-flash-1214` | `$0.1500 / — / $0.6000`（与旧 `1017` 5 折同价） | [TokenRouter Models](https://www.tokenrouter.com/models/) |
| **CoralBricks** | `✅ 已上线 1214` | 模型页公告 `Now serving DeepSeek-V4.1-Flash-1214 on every tier` | 覆盖全档位与订阅 | [CoralBricks Models](https://www.coralbricks.ai/models) |
| **SandBase** | `✅ 已上线 1214` | `deepseek/deepseek-v4.1-flash-1214`（1M / 384K） | `$0.30 / $0.006 / $1.20` ≈ `$93.63/1B` | [SandBase 1214](https://www.sandbase.ai/models/deepseek/deepseek-v4.1-flash-1214) |
| **AI/ML API** | `✅ 已上线 1214` | `1214` 标准路由（`api.aimlapi.com/v1/chat/completions`） | 另有去审查版 `Uncensored` | [AI/ML API 对比](https://aimlapi.com/blog/deepseek-v4-1-flash-1214-vs-gemini-4-neon-vs-gpt-6-2-sol) |
| **Runware 直连** | `✅ 已上线 1214` | `deepseek:v4.1@flash-1214` 与 `1017` 并存 | 恒定 `$0.15 / $0.01 / $0.60` = **`$52.80/1B`**；新客送 `$2`；企业级支持 ZDR | [DeepSeek 系列](https://runware.ai/collections/family-deepseek) · [ZDR 文档](https://runware.ai/docs/models-api/zero-data-retention) |
| **Qveris** | `✅ 已上线 1214` | `deepseek-v4.1-flash-1214`（1M 上下文） | `78.75 / 315 Credits per 1M`（现金汇率与缓存读价待核） | [Qveris 1214](https://qveris.ai/models/deepseek-v4.1-flash-1214) |

> 截至 `2026-12-15 14:45 UTC+8`，Hugging Face 社区已发起 [InferenceSupport #14180](https://huggingface.co/spaces/huggingface/InferenceSupport/discussions/14180) 请求主流推理云接入 `1214`，以下保留当期复核记录：

- **📌 仍锁定 `1017`（未见 `1214` 迁移公告）**：**OpenScale**（`$20.27/1B` / `$39` 包月）、**OpenGateway**（Eco `$9.36` / UltraFast）、**Engy / LLMTR**（`$13.98`）、**Straitly**（`$28.09`）、**50X AI**（`$22.75 / $44.22`）、**Morph 直连**（`$58.24`）、**Entrim**（`$63.28`）、**BazaarLink**（`$64.65`）、**UplinkSwitch**（`$15.25*–$19.22*`）、**DeepRelay.ai**、**MartLLM**（`$13.57`）、**NagaAI**（`$6.38–$26.04`）、**UnoRouter**（`$3.71` / `:free`）、**Fortytwo Network**（`$93.63` / `:free`）、**Doubleword**（Batch `$31.15` / RT `$52.80`）。
- **🔍 未见公开声明**：**SrotGateway**（`deepseek-v4.1-flash-fast`）。

### 3.3 订阅、钱包与临期渠道

#### 3.3.1 订阅与钱包渠道

| 渠道 | 迁移状态 | 当前状态与说明 |
| :--- | :---: | :--- |
| **OpenCode Go** | `✅ 已上线 1214`<br>`🔄 别名已切` | 普通 Go `deepseek-v4.1-flash` 已切；[套餐页](https://opencode.ai/console/go)仍标 `1017`，不把旧请求数估算套到 `1214`。[官宣](https://x.com/opencode/status/2132532491500376566) · [Go 目录](https://models.opencode.ai/providers/opencode-go/) |
| **OpenCode Console · Fast** | `📋 官方目录` | [`deepseek-v4.1-flash-fast`](https://raw.githubusercontent.com/anomalyco/models.dev/dev/providers/opencode/models/deepseek-v4.1-flash-fast.toml) 标为 `1214`，按量 `$0.60 / $0.012 / $2.40` / 1M ≈ `$187.26/1B`。与旧 Go Fast 不同；[Console 目录](https://models.opencode.ai/providers/opencode/)的普通、Free、Ultra Fast 仍标 `1017`。 |
| **OpenDesign** | `✅ 已上线 1214` | 标准 `deepseek-v4.1-flash-1214` 已上线；Eco 仍在准备，两折账单未核实。[官宣](https://x.com/OpenDesignHQ/status/2132510520913830031) · [模型页](https://go.open-design.ai/models/deepseek-v4-1-flash-1214/) |
| **OpenKodo** | `✅ 已上线 1214` | [12 月 15 日 09:00（北京时间）官宣](https://x.com/OpenKodo/status/2132642004568051967)全套餐开放，取代[早先仅钱包](https://x.com/OpenKodo/status/2132540763829657913)的限制。列举月费 → 标称用量：Lite `$4.99 → $40`、Go `$9.9 → $100`、Pro `$19.9 → $250`。[模型目录](https://openkodo.ai/models)两版并存；[分模型额度表](https://openkodo.ai/pricing)本次仅见 `1017`，不推断 `1214` 独立额度、Max / Ultra 上限或实际扣款。 |
| **Perch AI** | `✅ 已上线 1214` | [官方文档](https://www.perchai.app/docs/plans/unlimited-deepseek)确认 Unlimited DeepSeek 付费通行证提供 `1214`；不外推免费档或独立 API。 |
| **CodingPass / Command Code** | `🔍 未见公开声明` | [CodingPass 额度表](https://codingpass.ai/usage-limits) 仍标 `1017`，博客不是托管切换公告；[Command Code](https://commandcode.ai/changelog) 未见明确切换。 |

#### 3.3.2 临期与免费渠道

| 渠道 | 迁移状态 | 当前状态与说明 |
| :--- | :---: | :--- |
| **Perplexity Orchestrator** | `🔍 未见公开声明` | 仍为 `perplexity/deepseek-v4.1-flash`，限时免费[至 `2026-12-15`](https://docs.perplexity.ai/docs/orchestrator/models)，未见 `1214` 切换说明。 |
| **packet.ai** | `🔍 未见公开声明` | [官方活动页](https://packet.ai/token-factory-free)写 `2026-12-16` 起计费；原 Key 和端点继续有效，输入 / 输出 `$0.23 / $0.85` / 1M（未注明切换时区），未见 `1214` 公告。 |
| **APInex** | `📌 仍锁定 1017` | 免费端点 `free/deepseek-v4.1-flash` 仍标明 `1017`（`15 RPM`），未见 `1214` 公告。 |
| **Numes** | `🔍 未见公开声明` | 未见 `1214` 迁移公告（**SandBase** 已上线 `1214`，见 3.2）。 |
| **Kado** | `📌 仍锁定 1017` | Managed Free 仍标为全量 `1017`（`1,000 次/天` 或 `2M 有效 tokens`），未见 `1214` 公告。 |

### 3.4 国内云大厂

| 国内平台 | 迁移状态 | 当前状态与说明 |
| :--- | :---: | :--- |
| **PPIO 派欧云** | **`✅ 已上线 1214`** | 已上线 `deepseek/deepseek-v4.1-flash-1214` 独立模型介绍与接入页（单价以控制台为准）。[PPIO 1214](https://ppio.com/model/deepseek/deepseek-v4.1-flash-1214) |
| **腾讯云 TokenHub** | `✅ 已上线 1214`<br>`🔄 别名已切` | [官方模型列表](https://cloud.tencent.com/document/product/1823/130051)把 `deepseek/deepseek-flash` 明确列为 `1214` 原厂直供；托管 `deepseek-v4.1-flash-1017` 并存，其个人 Token Plan [3 折活动](https://cloud.tencent.com/document/product/1823/140042)已于北京时间 **`2026-12-15 12:00`** 到期（实扣以账单为准，未见延期或 `1214` 个人套餐新活动），不套用到原厂直供。 |
| **百度千帆** | `✅ 已上线 1214` | [官方更新记录](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp#2026%E5%B9%B412%E6%9C%88)列 12 月 15 日推理服务 API V2（文本生成）上新 `1214`；未给具体时刻与独立新单价页，不外推到 Token Plan。 |
| **ModelScope 魔搭** | `🔍 权重已开源 / API 未切` | [`deepseek-ai/DeepSeek-V4.1-Flash-1214`](https://www.modelscope.cn/models/deepseek-ai/DeepSeek-V4.1-Flash-1214) 已按 MIT 协议同步开源权重（4.4k 下载量）；但 `API-Inference` 托管页目前仅见 `1017`（`2 魔粒/次`），尚无切换 `1214` 公告。 |
| **火山引擎方舟 / 阿里云百炼 / 硅基流动 / 华为云 MaaS / 模力方舟** | `🔍 未见公开声明` | 截至 `2026-12-15 15:25 UTC+8` 均未检索到 `1214` 上线或替换 `1017` 的官方公告。 |

### 3.5 预告与非标准快照

- **待上线**：[Together Serverless](https://www.together.ai/models/deepseek-v4-1-flash-1214)、[Modal](https://modal.com/library/deepseek/deepseek-v4-1-flash-1214) 官方标为 Coming soon；旧 `1017` 不因此失效。
- **非标准版**：[OrcaRouter OrcaCyber](https://www.orcarouter.ai/models/orca/orcacyber-flash-1214)、[OrcaRouter Abliterated GGUF](https://huggingface.co/orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF)、[Infron 的 Silk 路线](https://app.infron.ai/provider/silk-compute)、[AI/ML API Uncensored](https://huggingface.co/aimlapi/DeepSeek-V4.1-Flash-1214-Uncensored)、[Oathbreaker Abliterated](https://oathbreaker.ai/models/deepseek-v4-1-flash-1214-abliterated)（含 `oathbreaker-deepseek-v4.1-flash-1214`）均属 `1214` 衍生，不能代替标准 `1214`，也不能证明普通或免费别名已切。
