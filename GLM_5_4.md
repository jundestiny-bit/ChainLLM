<div align="center">

# ✨ ChainLLM · GLM 5.4 性价比雷达

**智谱 AI GLM-5.4（754B / 40B 激活 · Loop Transformer · 1M 上下文）全网第三方 API 推理节点、ZDR 隐私、去审查版与 1B/2B/4B 预计费用对照**

[![Model](https://img.shields.io/badge/Target%20Model-Z.ai%20GLM--5.4-7c3aed?style=flat-square)](https://docs.z.ai/guides/overview/pricing)
[![Context](https://img.shields.io/badge/Context%20Window-1M%20Tokens-0ea5e9?style=flat-square)](https://openrouter.ai/z-ai/glm-5.4)
[![OpenWeights](https://img.shields.io/badge/Weights-MXFP8%20%E5%BC%80%E6%BA%90%20(12--23)-10b981?style=flat-square)](https://modelscope.cn/collections/ZhipuAI/GLM-54)
[![Verified](https://img.shields.io/badge/Verified-2026--12--26-16a34a?style=flat-square)](#-核心价格总表usd-节点分级榜)
[![Uncensored](https://img.shields.io/badge/%F0%9F%94%93%20%E5%8E%BB%E5%AE%A1%E6%9F%A5%E4%B8%93%E7%89%88-7%E5%AE%B6%20Abliterated-d97706?style=flat-square)](#-去审查版uncensored--abliteratedglm-54-节点对照)
[![License](https://img.shields.io/badge/License-MIT-64748b?style=flat-square)](https://github.com/jundestiny-bit/ChainLLM)

[⬅️ 返回 DeepSeek 首页](./README.md) · [🎯 30 秒选型](#-30-秒快速选型决策矩阵) · [📊 1B/2B/4B 成本对比](#-统一口径1b--2b--4b-tokens-预计费用) · [💰 USD 节点分级榜](#-核心价格总表usd-节点分级榜) · [🔓 去审查专版](#-去审查版uncensored--abliteratedglm-54-节点对照) · [🇨🇳 国内渠道与免费额度](#-国内渠道与海外免费额度) · [🏢 厂商档案](./docs/VENDORS.md) · [🛡️ 避坑与锁路由](#️-实战避坑与-openrouter-锁路由模板) · [📝 完整日志](./CHANGELOG.md) · [🌐 在线交互页](https://jundestiny-bit.github.io/ChainLLM/)

</div>

---

> [!IMPORTANT]
> **核查口径与重要背景（`2026-12-26 01:19 UTC+8` 巡检；晚间仅补核 Vercel Token Pass）**：
>
> 1. **模型时间线**：智谱 AI（Z.ai）于 `2026-11-23` 发布首款 Loop Transformer 架构旗舰多模态模型 **GLM-5.4**（754B 总参数 / 40B 激活，78 层中循环执行中间 28 层，1M 上下文，原生支持文本 / 图像 / 视频）；`2026-12-02` 开放官方按量 API；**`2026-12-23` 在 Hugging Face 与 ModelScope 正式开源权重（780GB MXFP8）**。因此，**去审查版（Abliterated / Uncensored）集中于 `2026-12-23 ~ 12-24` 首发上线**。
> 2. **统一算账公式**：与 [README.md](./README.md) 完全一致，重度 Coding Agent 负载按 **95% 输入 / 5% 输出、输入中 90% 命中缓存**测算，即每 **1B（10 亿）tokens** = `95M 未命中输入 + 855M 缓存读取 + 50M 输出`。缺缓存读公开价的节点标注 `待核`，不强行估算。
> 3. **费用口径提醒**：OpenRouter（非加密货币充值 `5.5%` / 最低 `$0.80`，USDC `5%`）与 Requesty（含 BYOK 均收 `5%`）的平台费在表内单独注明；**所有报价均为公开快照，非实付结算保证**。
> 4. **强制思考模式提醒**：GLM-5.4 **强制开启思考模式（无法关闭）**，默认 `reasoning_effort: "max"` 易触发长思考循环；建议客户端显式设置 `low` 或 `high` 并预留足够 `max_tokens`。

---

## 🎯 30 秒快速选型决策矩阵

<p align="center">
  <img src="./assets/glm-5-4-decision-matrix.svg" alt="GLM 5.4 30 秒快速选型决策导航" width="100%" />
</p>

| 你的画像与核心诉求 | 首选推荐方案 | 预计 1B 成本 | 关键原因与注意事项 |
| :--- | :--- | :---: | :--- |
| **极致低价 · 个人测试**<br>追求显著低于官方价，可接受小额实账验证 | **`MartLLM`** *(竞价)* / **`Koi Compute`** / **`ProxyStacks`** | **`$86.30 ~ $402.71`** | `MartLLM` 127 卖家最低 **`$86.30/1B`**（`-85.0%`，未计充值费 `5.5%+$0.50`）；`Koi Compute` `$129.80/1B`（`113 tok/s`）；均需小额实账验证稳定性与 ZDR。 |
| **强隐私源码（ZDR 刚需）**<br>禁止正文落盘或用于模型训练 | **`TrustedRouter · CoralBricks`** *(value)* / **`DeepInfra`** *(FP4)* / **`Requesty · Mistral AI`** *(EU)* | **`$121.39 ~ $545.97`** | `CoralBricks value` **`$121.39/1B`**（US **ZDR**，`12-26` 新低）；`DeepInfra`（SOC 2 / ISO 27001）声明 **Zero retention** 且支持视频输入；`Requesty · Mistral AI` EU 托管含 5% 费 `$545.97/1B`。 |
| **高吞吐 / 高速响应主力**<br>Coding Agent 低延迟、高缓存命中 | **`OpenRouter · Prime Intellect`** / **`Modal`** | **`$502.10 ~ $575.30`** *(未计 OR 费)* | `Prime Intellect` 占 29.5% 请求份额（`0.67s / 160 tok/s`）；`Modal` 占 41.8% 份额（`0.30s / 225 tok/s`，最快主力）。 |
| **去审查 / Abliterated 刚需**<br>需减少拒答、兼容工具调用与长思考 | **`TrustedRouter · CoralBricks`** *(首选)* / **`RouterHub`** / **`NanoGPT`** *(图像)* / **`Refuseless`** | **`$173.30 ~ $360.80`** | `CoralBricks` **`$173.30/1B`**（ZDR，US 节点）；`RouterHub` `$328.38/1B`（ZDR）；`NanoGPT` `$328.38/1B` 支持图像；`Refuseless` / `Silk Compute` `$360.80/1B`（均确认 **ZDR**）。 |
| **国内直连 / 人民币结算 / 免费额度**<br>需要发票、免出海或新客体验 | **阿里云百炼** *(新客 100 万 Token)* / **智谱开放平台** / **火山方舟** | **`¥3,870.00`** *(智谱官方)* | 智谱国内站与 GLM-5.3 同价；百炼输入 `¥8` / 输出 `¥28` 且新客送 `1M Token`（90 天有效，北京地域）；腾讯云 TokenHub 亦已上线。 |
| **零成本尝鲜 / 低频兜底** | **OpenRouter `~z-ai/glm-latest:free`** | **`$0`** *(共享池)* | 自动路由至 Z.ai 最新模型（目前约 `20.2%` 流量命中 `GLM 5.4`、`79.8%` 为 `GLM 5.3`），不保证固定版本且限流。 |

---

## 📊 统一口径：1B / 2B / 4B Tokens 预计费用

> **测算基准**：重度 Coding Agent 负载（`95% 输入 / 5% 输出`，`90% 缓存命中`）。每 **1B = `95M` 未命中输入 + `855M` 缓存读取 + `50M` 输出**。
> **基准线**：Z.ai 官方国际站 `glm-5.4`（`$1.40 / $0.26 / $4.40` = **`$575.30/1B`**）。

<p align="center">
  <img src="./assets/glm-5-4-cost-chart.svg" alt="GLM 5.4 1B Tokens 重度 Agent 预计花费对比 (USD)" width="100%" />
</p>

| 平台 / 条件 | 1B 成本 | 2B 成本 | 4B 成本 | 相对官方基准 | 备注 |
| :--- | ---: | ---: | ---: | :---: | :--- |
| 🆕 **`MartLLM`** *(127 卖家最低)* | **`$86.30`** | **`$172.59`** | **`$345.18`** | **-85.0%** | 实时竞价未计 `5.5%+$0.50` 充值费（最低 `1.9%+$0.50`）；ZDR 待核 |
| 🆕 **`TrustedRouter · CoralBricks`** *(`value`)* | **`$121.39`** | **`$242.78`** | **`$485.55`** | **-78.9%** | US 节点 **ZDR**，标准版新低 |
| 🔴 **`Koi Compute`** *(Serverless)* | **`$129.80`** | **`$259.60`** | **`$519.20`** | **-77.4%** | `113 tok/s`，官网快照价；ZDR 与支付门槛未核 |
| 🔓 **`TrustedRouter · CoralBricks`** *(`abliterated`)* | **`$173.30`** | **`$346.61`** | **`$693.22`** | **-69.9%** | `12-23` 上线，**ZDR**（US 节点，`no content/metadata`） |
| 🆕 **`OpenRouter · Thinking Machines`** | **`$321.00`** | **`$642.00`** | **`$1,284.00`** | **-44.2%** | Provisional，缓存=输入 `$0.18/M`；`99 tok/s` |
| 🔓 **`RouterHub` / `NanoGPT`** *(`abliterated`)* | **`$328.38`** | **`$656.76`** | **`$1,313.52`** | **-42.9%** | `RouterHub` 确认 **ZDR**；`NanoGPT` 标含图像（同价归属待核） |
| 🔓 **`Refuseless` / `Silk Compute`** *(去审查)* | **`$360.80`** | **`$721.60`** | **`$1,443.20`** | **-37.3%** | **均已确认 ZDR**；Refuseless 支持 XMR；Silk 含图像 |
| 🔴 **`ProxyStacks`** | **`$402.71`** | **`$805.42`** | **`$1,610.84`** | **-30.0%** | 官方价 `-30%`；ZDR 未核实 |
| **`DeepInfra`** *(直连 / OR 同价)* | **`$489.00`** | **`$978.01`** | **`$1,956.02`** | **-15.0%** | SOC 2 / ISO 27001 **Zero retention**，原生支持视频 |
| 🆕 **`LLMTR`** *(`zai/glm-5.4`)* | `$517.77` | `$1,035.54` | `$2,071.08` | -10.0% | 未计 8% 充值费（含费 `$559.19/1B`） |
| **Z.ai 官方国际站（USD 基准）** | `$575.30` | `$1,150.60` | `$2,301.20` | 基准线 | 智谱国内站 CNY：`¥3,870.00` / `¥7,740.00` / `¥15,480.00` |


<a id="vercel-pass-glm54"></a>

### Vercel Token Pass · GLM 5.4 订阅对照（不计入按量榜）

[Vercel 12-24 公告](https://vercel.com/changelog/glm-5-4-from-z-ai-is-now-available-on-vercel-token-pass)与[套餐文档](https://vercel.com/docs/ai-gateway/token-pass#plans-and-multipliers)均列 `zai/glm-5.4`（现由 Wafer 提供）。`$1.20 / $0.22 / $4.00` 每百万是 Pass **计量基准**，按 95% 输入、90% 输入缓存命中、5% 输出折合 **`$502.10/1B` 标价用量**；零缓存时为 `$1,340/1B`。不是现金账单或普通 Gateway 路由报价。

| 月费（每团队） | GLM 5.4 单用月等值 | 5 小时窗口 | 满月理论覆盖（90% / 0% 输入缓存） |
| :--- | ---: | :--- | ---: |
| Token Pass `$5` | `$75` | 20%，即单用 `$15`（约 `29.9M / 11.2M` tokens） | `149M / 56M` tokens |
| Token Pass Plus `$20` | `$150` | 无 5 小时窗口 | `299M / 112M` tokens |

额度与 [DeepSeek Flash 1214](./MIGRATION_1214.md#vercel-pass-1214)等精选模型共用，**不能叠加**，也不保证固定 token 数或吞吐。Pass 路由按文档默认 ZDR；[专用密钥](https://vercel.com/docs/ai-gateway/token-pass/models-and-routing#token-pass-api-keys)禁止回退，普通密钥遇限额或错误可能走其他路由并扣余额，留存须按实际回退端点另核。

---

## 💰 核心价格总表（USD 节点分级榜）

> 价格单位：**USD / 1M tokens**（按 `未命中输入 / 缓存读取 / 输出` 合并列展示）。`1B 成本` 统一按 `95M × 输入 + 855M × 缓存 + 50M × 输出` 计算（不含 OpenRouter 充值费）。

### Tier 1 · 低价与主力推荐区（1B 成本 `< $575.30`，低于官方基准）

| 平台 / 路由节点 | 输入 / 缓存读 / 输出 | 1B 成本 | 模型 ID / 特色与速率规则 | ZDR 与数据处理状态 | 💳 支付与门槛 |
| :--- | :---: | :---: | :--- | :--- | :--- |
| 🆕 **`MartLLM`** *(127 卖家最低)* | **`$0.21`** / **`$0.039`** / **`$0.66`** | **`$86.30`** *(-85.0%)* | `z-ai/glm-5.4` · 127 卖家实时竞价（[martllm](https://martllm.com/models/z-ai/glm-5.4)）；**未计充值费** | ⚠️ ZDR 待核 | 预付充值费 `5.5%+$0.50`（最低 `1.9%+$0.50`） |
| 🆕 **`TrustedRouter · CoralBricks`** *(`value`)* | **`$0.2954`** / **`$0.05486`** / **`$0.9284`** | **`$121.39`** *(-78.9%)* | `coralbricks/glm-5.4-value` · `12-26` 新低（[trustedrouter](https://trustedrouter.com/models/coralbricks/glm-5.4-value)） | ✅ **ZDR**（US 节点） | 信用额度计费 |
| 🔴 **`Koi Compute`** | **`$0.30`** / **`$0.06`** / **`$1.00`** | **`$129.80`** *(-77.4%)* | `z-ai/glm-5.4` · 1M ctx，文本+图像+工具+JSON，**`113 tok/s`**；GPU 云顺带 Serverless API（[koicompute.co](https://koicompute.co/)） | ⚠️ ZDR 未核实（官网未单列） | 待核（GPU 云控制台） |
| 🆕 **`OpenRouter · Thinking Machines`** | **`$0.18`** / `$0.18` / **`$3.00`** | **`$321.00`** *(未计 OR 费)* | `z-ai/glm-5.4` · 缓存=输入 `$0.18/M`，`0.85s / 99 tok/s / 100%`（[OR](https://openrouter.ai/z-ai/glm-5.4)） | ⚠️ **Provisional**（需隐私允许） | 同 OpenRouter 账户 |
| 🔴 **`ProxyStacks`** | **`$0.98`** / **`$0.182`** / **`$3.08`** | **`$402.71`** *(-30.0%)* | `glm-5.4` · 1M ctx，官方价 **`-30%`**（与 `glm-5.3` 同价；[computeprices](https://computeprices.com/providers/proxystacks/models/glm-5-4)） | ⚠️ ZDR 未核实 | 预付余额，支付方式待核 |
| **`LiteLLM · Baseten`** *(目录)* | `$1.40` / **`$0.14`** / `$4.40` | **`$472.70`** *(-17.8%)* | `baseten/zai-org/GLM-5.4` · 1M ctx / 256K 输出（`12-03` [LiteLLM 目录](https://models.litellm.ai/models/glm-5.4)）；**注意** OR 端 Baseten 缓存读为 `$0.18`（`$506.90`） | ✅ 同步 API 默认不存正文 | 💳 国际卡 / 企业计费 |
| 🆕 **`OpenRouter · Morph`** *(标准)* | `$1.12` / `$0.180` / `$4.40` | **`$480.30`** *(未计 OR 费)* | `z-ai/glm-5.4` · `0.90s / 137 tok/s / 96.87%`（Fast 档 `$2.80/$0.36/$8.80` = `$1,013.80/1B`） | ⚠️ 节点 ZDR 待核 | 同 OpenRouter 账户 |
| **`DeepInfra`** *(直连 / OR 同价)* | **`$1.19`** / **`$0.221`** / **`$3.74`** | **`$489.00`** *(-15.0%)* | `zai-org/GLM-5.4` · **FP4 量化**，1M ctx，文本+图像+视频，`12-25` 同步登录 OR（`0.82s / 98 tps`）（[deepinfra.com](https://deepinfra.com/zai-org/GLM-5.4)） | ✅ **Zero retention**（SOC 2 / ISO 27001） | 💳 国际卡（最低/有效期待核） |
| **`OpenRouter · Nex AGI`** | **`$1.19`** / **`$0.221`** / **`$3.74`** | **`$489.00`** *(未计 OR 费)* | `z-ai/glm-5.4` · **`15% off`**，`0.85s / 60 tok/s / 100%`（[OR](https://openrouter.ai/z-ai/glm-5.4)） | ⚠️ **Provisional**（未完成安全审查） | 💳 卡(5.5%/最低$0.80) · 🪙 USDC(5%) · `$5`起 |
| **`OpenRouter · Prime Intellect`** | `$1.20` / `$0.22` / `$4.00` | **`$502.10`** *(未计 OR 费)* | `z-ai/glm-5.4` · 占 **29.5%** 请求份额，`0.67s / 160 tok/s / 100%`；同价新增 **`Wafer ×2`**（`0.33–0.38s / 117–169 tps`） | ⚠️ 节点 ZDR 待核 | 同 OpenRouter 账户 |
| **`OpenRouter · Baseten / Mistral`** | `$1.40` / **`$0.18`** / `$4.40` | **`$506.90`** *(未计 OR 费)* | `z-ai/glm-5.4` · Baseten `1.11s / 69 tps / 100%`；Mistral `1.39s / 69 tps / 99.79%` | Baseten 标 ZDR；Mistral 须单开 ZDR | 同 OpenRouter 账户 |
| **`OpenRouter · inference.net`** *(档 2)* | `$1.35` / `$0.21` / `$4.20` | **`$517.80`** *(未计 OR 费)* | `z-ai/glm-5.4` · `0.49s / 95 tok/s / 100%`（档 1 为 `$1.40 / $0.25 / $4.35` = `$564.25/1B`） | ⚠️ 网关节点 ZDR 待核 | 同 OpenRouter 账户 |
| 🆕 **`LLMTR`** *(`zai/glm-5.4`)* | `$1.26` / `$0.234` / `$3.96` | **`$517.77`** *(含8% `$559.19`)* | `zai/glm-5.4` · `12-26` 新上架（[llmtr.com](https://llmtr.com/en/models/zai/glm-5.4)） | ⚠️ ZDR 待核 | 预付（`8%` 充值费） |
| **`Requesty · Mistral AI`** *(EU)* | `$1.54` / **`$0.154`** / `$4.84` *(+5%)* | `$519.97` *(含费 **`$545.97`**)* | `glm-5.4` · EU 托管，1M ctx / 128K 输出，写缓存 `$1.93/M`；**BYOK 也收 5% 费**（[requesty.ai](https://www.requesty.ai/model/zai/glm-5.4)） | ✅ **Zero retention, no training** | 💳 国际卡（5% 费，1 年到期） |
| **`TrustedRouter · Baseten`** | `$1.477` / `$0.1899` / `$4.642` | **`$534.78`** *(-7.0%)* | `z-ai/glm-5.4` · 聚合 8 家上游（US/EU 可选），TTFT `0.77s`（[trustedrouter.com](https://trustedrouter.com/models/z-ai/glm-5.4)） | ✅ **ZDR**（同步 API 不存正文） | 💳 国际卡 / 🪙 加密（待核） |
| **`AIHubMix`** *(Bytedance / Z.AI CN)* | `$1.1765` / `$0.2941` / `$4.1176` | **`$569.10`** *(-1.1%)* | `glm-5.4` · 另挂 `zai-global-glm-5.4`（`$575.30/1B`）；Bytedance `6.8s / 43.7 TPS`（[aihubmix.com](https://aihubmix.com/model/glm-5.4)） | ⚠️ ZDR 待核 | 💳 卡 · 🟩 微信 / 🟦 支付宝 · `$1`起 |

### Tier 2 · 官方基准与标准牌价 / 高价对照组（1B 成本 `≥ $575.30`）

| 平台 / 路由节点 | 输入 / 缓存读 / 输出 | 1B 成本 | 模型 ID / 特色与速率规则 | ZDR 与数据处理状态 | 💳 支付与门槛 |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **Z.ai 官方国际站** *(基准)* | `$1.40` / `$0.26` / `$4.40` | **`$575.30`** *(基准线)* | `glm-5.4` · 1M ctx / 128K 输出；缓存存储限免；强制思考（默认 `max`）；另售 Coding Plan `$18/月` 起（[docs.z.ai](https://docs.z.ai/guides/overview/pricing)） | ⚠️ 无端到端 ZDR 承诺 | 💳 国际卡 / 待核 |
| **`OpenRouter · Modal`** *(极速主力)* | `$1.40` / `$0.26` / `$4.40` | **`$575.30`** *(未计 OR 费)* | `z-ai/glm-5.4` · 占 **37.0%** 请求（24h token **54.0%**），**`0.30s / 214 tok/s / 100%`** | 直连有 ZDR，OR 另核 | 同 OpenRouter 账户 |
| **`OpenRouter · Friendli / Nebius / Crusoe / Bedrock(2) / Z.ai / Inworld / Parasail / PrimaLabs`** | `$1.40` / `$0.26` / `$4.40` | **`$575.30`** *(未计 OR 费)* | Friendli `19.1%` (`0.46s/125 tps`) · Nebius `1.3%` (`1.04s/82 tps`) · Crusoe `1.2%` (`1.44s/86 tps`) · Inworld (`0.56s/107 tps`) | 依各上游条款（Requesty 端 Nebius/Z.ai/Bedrock 标 ZDR） | 同 OpenRouter 账户 |
| **`BazaarLink`** *(标准版)* | `$1.40` / `$0.26` / `$4.40` | **`$575.30`** | `z-ai/glm-5.4` · 1M ctx，文本+图像（[blog](https://bazaarlink.ai/en/blog/glm-5-4-api-en)） | 支持 Key 级 ZDR Mode | 💳 卡/台币发票 · 指定方式 `0%` 费至 `12/31` |
| **`NanoGPT`** *(Auto)* | `$1.40` / `$0.26` / `$4.40` | **`$575.30`** | `z-ai/glm-5.4` · 默认 `low` reasoning tier，文本+图像+视频（[nano-gpt.com](https://nano-gpt.com/models/text/z-ai/glm-5.4)） | Auto 路由标 ZDR / 不训（随上游核实） | 🪙 加密 `$0.10`起 · 💳 卡 `$1`起 |
| 🆕 **`Venice AI`** *(FP8)* | `$1.40` / `$0.26` / `$4.40` | **`$575.30`** | `glm-5-4` · 1M 上下文 FP8 隐私推理（[venice.ai](https://docs.venice.ai/models/glm-5-4)） | ✅ 隐私推理 | 预付 / 加密 |
| 🆕 **`RouterPlex`** *(0% 加价)* | `$1.40` / `$0.26` / `$4.40` | **`$575.30`** | `glm-5.4` · `12-24` 上线，预付 `0%` 手续费（[routerplex](https://routerplex.com/blog/glm-5-4-api-pricing-setup)） | ⚠️ ZDR 待核 | 🪙 200+加密 / 💳 卡 |
| 🆕 **`Novita AI`** *(直连)* | `$1.40` / **`$0.26`** / `$4.40` | **`$575.30`** | `zai-org/glm-5.4` · `12-26` 补全缓存读 `$0.26/M`（[novita.ai](https://novita.ai/models/model-detail/zai-org-glm-5.4)） | ⚠️ ZDR 待核 | 预付 |
| **`TrustedRouter · FriendliAI / Novita`** | `$1.477` / `$0.2743` / `$4.642` | **`$606.94`** *(+5.5%)* | FriendliAI `TTFT 1.00s`；Novita `1.89s` | FriendliAI ✅ ZDR；Novita ⚠️ 未核 | 💳 卡 / 🪙 加密（待核） |
| **`OpenRouter · Amazon Bedrock`** *(档 1)* | `$1.54` / `$0.286` / `$4.84` | **`$632.83`** *(+10.0%)* | `z-ai/glm-5.4` · `0.88s / 80 tok/s / 98.69%` | US（Requesty 端标 ZDR） | 同 OpenRouter 账户 |
| **`OpenRouter · Alibaba Cloud Int.`** | `$1.61` / `$0.322` / `$5.06` | **`$681.26`** *(+18.4%)* | `z-ai/glm-5.4` · `1.75s / 40 tok/s / 73.28%`（在线率偏低） | ⚠️ 非 ZDR | 同 OpenRouter 账户 |
| 🆕 **`PrivateByte`** *(强制 ZDR)* | `$1.75` / `$0.32` / `$5.45` | **`$712.35`** *(+23.8%)* | `12-26` 新上架，主打强隐私（[privatebyte](https://privatebyte.com/inference)） | ✅ **强制 ZDR** | 💳 卡 / PayPal / 🪙 加密 |
| ⚠️ **`OpenRouter · Inferact vLLM`** | `$1.39` / **`$0.50`** / **`$6.50`** | **`$884.55`** *(+53.8%)* | `z-ai/glm-5.4` · 占 5.3% (`1.02s / 146 tok/s / 100%`)，**缓存与输出偏贵，Agent 慎选** | ⚠️ 待核 | 同 OpenRouter 账户 |

<details>
<summary><b>📂 展开已上线但缓存读价待核的服务商（6 项 / 9 家）</b></summary>

| 平台 | 模型 ID | 输入 / 输出（/1M） | 备注与来源 |
| :--- | :--- | :---: | :--- |
| **`HiAPI`** | `glm-5.4` | `$1.18` / `$4.12` | 缓存读待核；OpenAI/Anthropic 兼容预付网关。[computeprices](https://computeprices.com/providers/hiapi/models/glm-5-4)（`12-18`） |
| **`Vercel AI Gateway`** | `zai/glm-5.4` | `$1.40` / `$4.40` | `2026-12-01` 上线，单 Key 多上游回退；缓存读与 `Free Credit` 适用性待核。[vercel.com](https://vercel.com/ai-gateway/models) |
| **`Novita AI`** *(直连)* | `glm-5.4` | `$1.40` / `$4.40` | 缓存读待核；Serverless 按量 OpenAI 兼容。[novita.ai](https://novita.ai/llm-provider/glm) |
| **`Architect Inference` / `EmpirioLabs AI` / `GMI Cloud` / `RouterPlus`** | `glm-5.4` | `$1.40` / `$4.40` | ComputePrices 收录标准价，缓存读待核。[computeprices](https://computeprices.com/providers/architectinference/models/glm-5-4)（`12-19~20`） |
| **`PopNow`** | `glm-5.4` | `$1.77` / `$5.57` | 缓存读待核；ComputePrices 13 家中最高价。[computeprices](https://computeprices.com/providers/popnow/models/glm-5-4)（`12-21`） |
| **`MixRoute`** | `zhipu/glm-5.4` | 待核 | 文档确认上线 `POST /v1/chat/completions`（1M/128K）。[mixroute.ai](https://mixroute.ai/docs/model-api/zhipu/glm-5.4) |

</details>

> **未命中说明**：截至 `2026-12-26`，未在 `Together`、`Chutes`、`OpenGateway`、`UnoRouter`、`NagaAI`、`FenrirOne`、`Entrim`、`Straitly`、`Conifer`、`Groq`、`Cerebras`、`SambaNova`、`Featherless`、`TryMorse`、`Compute Cheap`、`硅基流动`、`华为云 MaaS`、`模力方舟 MoArk` 检索到独立公开的 `glm-5.4` API 报价页（`MartLLM`、`LLMTR`、`Venice AI`、`RouterPlex`、`PrivateByte`、`Fireworks AI` 已于 `12-26` 上架确认）。

---

## 🔓 去审查版（Uncensored / Abliterated）GLM 5.4 节点对照

> `2026-12-23` 智谱开源 `GLM-5.4` 权重（MXFP8，780GB）后，**`Refuseless`、`BazaarLink`、`Oathbreaker AI`、`OpenUncensored`** 已于 **`12-23 ~ 12-24` 首发上线**（因 GLM-5.4 与 5.3 层归一化权重余弦相似度 `≥ 0.997`，共用残差空间，去审查迁移极快）。

| 平台 / 模型 ID | 输入 / 缓存读 / 输出 | 1B 成本 | 规格、量化、实测与特色 | ZDR 与数据处理 | 💳 支付与门槛 |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **`TrustedRouter · CoralBricks`** *(全网最低)*<br>`coralbricks/glm-5.4-abliterated-value` | **`$0.422`** / **`$0.07807`** / **`$1.3293`** | **`$173.30`** *(较官方 -69.9%)* | `12-23` 上线 · 1.05M ctx；可设 `min_privacy: zdr` 硬锁（[trustedrouter](https://trustedrouter.com/models/coralbricks/glm-5.4-abliterated-value)） | ✅ **ZDR**（US 节点，no content/metadata） | 信用额度计费 |
| **`NanoGPT`** *(含图像)*<br>`z-ai/glm-5.4-abliterated` | **`$1.00`** / **`$0.156`** / **`$2.00`** | **`$328.38`** *(-42.9%)* | `12-24` 上线 · 1M ctx，**支持图像（Vision）+ 并行工具调用**（[nano-gpt](https://nano-gpt.com/models/text/z-ai/glm-5.4-abliterated)） | ⚠️ 留存/训练政策待核 | 🪙 加密 `$0.10`起 · 💳 卡 `$1`起 |
| **`Refuseless`** *(推荐)*<br>`glm-5.4-abliterated` | **`$1.20`** / **`$0.16`** / **`$2.20`** | **`$360.80`** *(较官方 -37.3%)* | `api.refuseless.com/v1` · 1M ctx / 131K 输出，**FP8**，工具/思考（`low`/`high`/`max`），OpenAI + Anthropic 双协议；充 `$20` 赠 `$5`（[官网](https://refuseless.com/models/glm-5.4-abliterated)） | ✅ **强制 ZDR**（仅自有服务器运行，不存不训） | 💳 Visa/MC · 🪙 BTC/ETH/USDT/USDC/**XMR** · 无订阅 |
| **`Silk Compute`**<br>`glm-5.4-abliterated` | `$1.20` / `$0.16` / `$2.20` | **`$360.80`** *(-37.3%)* | `12-26` 确认缓存读 `$0.16/M` 与 **ZDR**；支持图像输入 / 无附加过滤（[博客](https://silkcompute.com/blog/glm-5-4-uncensored)） | ✅ **确认 ZDR** | 待核 |
| **`RouterHub`** *(ZDR)*<br>`glm-5.4-abliterated` | **`$1.00`** / **`$0.156`** / **`$2.00`** | **`$328.38`** *(-42.9%)* | `12-26` 确认（与 `NanoGPT` 去审查同价，注意区分；[routerhub.si](https://routerhub.si/models/glm-5.4-abliterated)） | ✅ **ZDR** | 预付 |
| **`RedPill AI`** *(Phala TEE)*<br>`glm-5.4` | `$1.40` / `$0.26` / `$4.40` | **`$575.30`** | `12-26` 新上架，提供 `Z.ai` 与 `Phala Uncensored` TEE 机密虚拟机双线（[redpill.ai](https://redpill.ai/models)） | ✅ **TEE 机密计算** | 预付 |
| **`BazaarLink`**<br>`z-ai/glm-5.4-abliterated` | **`$1.40`** / `$0.26` / **`$2.90`** | **`$500.30`** *(-13.0%)* | `api.bazaarlink.ai/v1` · **仅文本输入**（不含图像），已测流式/工具/缓存/长输出；输出较标准版 `$4.40` 更低（[blog](https://bazaarlink.ai/en/blog/glm-5-4-abliterated-api-en)） | 支持 Key 级 ZDR Mode（去审查路由待实测） | 💳 卡/台币发票 · 指定方式 **`0%` 费至 `12/31`** |
| **`Oathbreaker AI`**<br>`oathbreaker-glm-5.4` | 会员 `$2.25` / `$0.225` / `$3.00`<br>标准 `$3.00` / `$0.30` / `$4.00` | `$556.13` *(会员)*<br>`$741.50` *(标准)* | `oathbreaker.ai/v1` · 1M ctx / **32K 输出**，**支持图像输入**（PNG/JPEG/WebP/GIF），实测 1,021,083 tokens 召回、`0.8s / 96 tok/s`，三协议（[HF Blog](https://huggingface.co/blog/Oathbreaker-AI/uncensored-glm-5-4-api)） | ❌ 非 ZDR（参考主仓既有记录） | 💳 国际卡 / 预付（会员享 75 折） |
| **`OpenUncensored`**<br>`glm-5.4-uncensored` | `$1.40` / **`$0.26`** / `$4.40` | **`$575.30`** *(基准同价)* | `12-26` 补全缓存读 `$0.26/M`；`128K` 纯文本，免账号预付（[官网](https://openuncensored.com/models/glm-5.4-uncensored)） | 可加 `X-OU-Compliance: zdr` | 💳 卡 / 加密（待核） |

*(注：`AnonRouter` 仅见摘要 `From $1.61` 待直抓；`TryMorse`、`Compute Cheap` 截至 `2026-12-26` 尚未见 `GLM-5.4` 去审查版上线公告。)*

---

## 🇨🇳 国内渠道与海外免费额度

### 🇨🇳 国内人民币渠道

| 国内平台 | 上线状态 | 模型 ID / 价格（CNY / 1M） | 免费额度 / 备注 | 核实来源 / 日期 |
| :--- | :---: | :--- | :--- | :--- |
| **智谱开放平台 (`bigmodel.cn`)** | ✅ 已上线 | `glm-5.4`：`¥8.00 / ¥2.00 / ¥28.00`（**`¥3,870.00/1B`**） | 与 GLM-5.3 同价；支持上下文缓存；Coding Plan 独立额度 | [百度智能云转载](https://cloud.baidu.com/article/12513674)（`12-07`） |
| **阿里云百炼 (`Model Studio`)** | ✅ 已上线 | `glm-5.4`：输入 **`¥8.00`** / 输出 **`¥28.00`** *(缓存倍率待核)* | **新客免费额度 `100 万 Token`**（90 天有效，仅北京地域），仅思考模式 | [help.aliyun.com](https://help.aliyun.com/zh/model-studio/model-pricing)（`12-16`） |
| **火山引擎方舟 (`Volcengine Ark`)** | ✅ 已上线 | `glm-5-4`（公开 CNY 价待核） | `2026-12-02` 上线，豆包工作首发接入；支持多模态深度思考 | [ark.volcengine.com](https://ark.volcengine.com/region:cn-beijing/model/detail?name=glm-5-4) |
| **腾讯云 TokenHub** | ✅ 已上线 | `tencent/ap-guangzhou/glm-5.4`（LiteLLM 折合 USD `$1.112 / 待核 / $3.891`） | 另支持 Tencent Token Plan（1M ctx / 131K 输出） | [LiteLLM 对比](https://models.litellm.ai/compare/glm-5.4-vs-kimi-k2.7-code)（`12-16`） |
| **ModelScope 魔搭** | ✅ 权重开源 | `ZhipuAI/GLM-5.4` / `GLM-5.4-BF16`（754B） | 权重开源下载；API-Inference 开放与限额待核 | [modelscope.cn](https://modelscope.cn/collections/ZhipuAI/GLM-54)（`12-23`） |
| **硅基流动 / 百度千帆 / 华为云 MaaS / 模力方舟** | ❓ 待核 | 截至 `2026-12-24` 未检索到公开 `glm-5.4` 定价页或上线公告 | 因权重刚于 `12-23` 开源，预计后续数日将陆续上架 | 联网检索未命中 |

### 🎁 海外免费入口

- **OpenRouter `~z-ai/glm-latest:free`**（[openrouter.ai/~z-ai/glm-latest:free](https://openrouter.ai/~z-ai/glm-latest:free)）：自动路由至 Z.ai 最新模型；页面统计中 `GLM 5.3` 占 `79.8%`、**`GLM 5.4` 占 `20.2%`**（不保证固定命中 5.4，且为免费共享池限流）。

---

## 🛡️ 实战避坑与 OpenRouter 锁路由模板

1. **必须显式限制 `reasoning_effort`**：GLM-5.4 **强制开启思考模式（无法关闭）**，默认 `max` 容易产生超长思考循环（marathon thinking loops），在按输出计费的节点上会放大账单；建议默认传 `reasoning_effort: "low"` 或 `"high"`，并预留足够 `max_tokens`。多轮对话默认保留 `reasoning_content`（`clear_thinking: false`）。
2. **避开 OpenRouter 高价上游**：同为 `z-ai/glm-5.4`，`Inferact vLLM`（`$884.55/1B`）比 `Prime Intellect`（`$502.10/1B`）贵 **76%**，比 `Modal`（`$575.30/1B`）贵 **54%**；`Alibaba Cloud Int.` 在线率仅 `73.28%`。强烈建议在请求体中锁路由并关闭自动回退。
3. **区分“去审查版”模态差异**：`BazaarLink` 与 `OpenUncensored` 为**纯文本输入**；只有 `Oathbreaker AI` 明确支持图像输入（但输出上限为 `32K` 且非 ZDR）；`Refuseless` 性价比与 ZDR 最均衡。
4. **缓存价双页差异**：`Baseten` 在 LiteLLM 目录标缓存读 `$0.14/M`（`$472.70/1B`），但在 OpenRouter 路由表为 `$0.18/M`（`$506.90/1B`），以实际扣费账单为准。

```json
{
  "model": "z-ai/glm-5.4",
  "reasoning": { "effort": "low" },
  "provider": {
    "order": ["Prime Intellect", "Baseten", "Modal"],
    "allow_fallbacks": false,
    "zdr": false
  }
}
```
*(若需强制 ZDR，建议改用直连 **`DeepInfra`**、**`Refuseless`**（去审查），或在 `provider` 中设置 `"zdr": true` 并仅保留标 ZDR 上游，如 `Baseten` / `Mistral`。)*

---

## 📝 数据变更日志 (Changelog)

| 时间节点 (UTC+8) | 变更类型 | 变更明细与影响 |
| :--- | :---: | :--- |
| **2026-12-26 19:58** | 📋 Vercel Token Pass | [GLM 5.4 订阅对照](#vercel-pass-glm54)：`$75 / $150` 为单用月标价等值；不改变按量排名。 |
| **2026-12-26 01:19** | 🔄 节后大幅扩容 | ① **新低与主力扩容**：新增全网最低 **`MartLLM`**（127 卖家 **`$86.30/1B`**，未计充值费）与 **`TrustedRouter · CoralBricks` 标准 `value`**（**`$121.39/1B`**，US **ZDR**）；新增 **`LLMTR`**（`$517.77/1B`）、**`Venice AI`** / **`RouterPlex`** / **`RedPill Phala TEE`**（均 `$575.30/1B`）及 **`PrivateByte`**（`$712.35/1B`，强制 ZDR）；② **补全与核对**：补全 **`Novita AI` 直连** / **`OpenUncensored`** 缓存读 `$0.26/M`（`$575.30/1B`）与 **`Silk Compute`** `$0.16/M`（`$360.80/1B`，**确认 ZDR**）；新增 **`RouterHub`** 去审查（**`$328.38/1B`**，ZDR，提示与 `NanoGPT` 去审查同价待核）。SVG 成本图已由 `scripts/sync_repo.py` 自动重绘。 |
| **2026-12-25 10:05** | 🔄 圣诞早间扩容 | ① **去审查版扩至 7 家**：新增全网最低 **`TrustedRouter · CoralBricks`**（`coralbricks/glm-5.4-abliterated-value`，**`$173.30/1B`**，**ZDR** US 节点，比 Refuseless 低 52%）、**`NanoGPT`** 去审查（**`$328.38/1B`**，**含图像**+并行工具）与 **`Silk Compute`**（**`$360.80/1B`**，含图像）；② **OpenRouter 标准大扩容**：新增全网标准最低 **`Thinking Machines`**（**`$321.00/1B`**，Provisional）、**`Morph`**（标准 **`$480.30/1B`** / Fast `$1,013.80/1B`）、**`DeepInfra`**（`$489.00/1B`）、**`Wafer ×2`**（`$502.10/1B`）；`Modal` 份额升至 `41.8%`（`225 tok/s`）。 |
| **2026-12-24 21:50** | 🆕 页面初始化 | 首次上线 **GLM 5.4** 独立雷达页：覆盖 **Z.ai 国际/国内官方基准**、**20+ 海外第三方节点与路由**（含 `Koi Compute $129.80`、`ProxyStacks $402.71`、`DeepInfra FP4 ZDR $489.00`、`OR Prime Intellect $502.10` / `Modal $575.30` / `Inferact $884.55`、`Requesty Mistral EU $545.97`）、**4 家 `12-23~12-24` 首发去审查版**（`Refuseless $360.80` 强制 ZDR、`BazaarLink $500.30`、`Oathbreaker AI`、`OpenUncensored`）以及 **国内 5 家平台与海外免费入口**。 |

---

## 🔗 官方及核查参考资料

- [Z.ai 官方国际定价文档](https://docs.z.ai/guides/overview/pricing) · [ModelScope 开源权重合集 (`2026-12-23`)](https://modelscope.cn/collections/ZhipuAI/GLM-54)
- [OpenRouter · `z-ai/glm-5.4`](https://openrouter.ai/z-ai/glm-5.4) · [OpenRouter · `~z-ai/glm-latest:free`](https://openrouter.ai/~z-ai/glm-latest:free)
- [DeepInfra · `zai-org/GLM-5.4`](https://deepinfra.com/zai-org/GLM-5.4) · [Requesty · `zai/glm-5.4`](https://www.requesty.ai/model/zai/glm-5.4) · [TrustedRouter · `z-ai/glm-5.4`](https://trustedrouter.com/models/z-ai/glm-5.4) · [AIHubMix · `glm-5.4`](https://aihubmix.com/model/glm-5.4)
- [Refuseless · `glm-5.4-abliterated`](https://refuseless.com/models/glm-5.4-abliterated) · [BazaarLink · `glm-5.4-abliterated`](https://bazaarlink.ai/en/blog/glm-5-4-abliterated-api-en) · [Oathbreaker AI Blog](https://huggingface.co/blog/Oathbreaker-AI/uncensored-glm-5-4-api) · [OpenUncensored HF 卡](https://huggingface.co/OpenUncensored/GLM-5.4-Uncensored)
- [阿里云百炼定价页](https://help.aliyun.com/zh/model-studio/model-pricing) · [火山引擎方舟 `glm-5-4`](https://ark.volcengine.com/region:cn-beijing/model/detail?name=glm-5-4) · [LiteLLM 目录 `glm-5.4`](https://models.litellm.ai/models/glm-5.4)
