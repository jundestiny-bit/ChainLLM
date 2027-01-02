<div align="center">

# ✨ ChainLLM · GLM 5.4 性价比雷达

**智谱 AI GLM-5.4（754B / 40B 激活 · Loop Transformer · 1M 上下文）全网第三方 API 推理节点、ZDR 隐私、去审查版与 1B/2B/4B 预计费用对照**

[![Model](https://img.shields.io/badge/Target%20Model-Z.ai%20GLM--5.4-7c3aed?style=flat-square)](https://docs.z.ai/guides/overview/pricing)
[![Context](https://img.shields.io/badge/Context%20Window-1M%20Tokens-0ea5e9?style=flat-square)](https://openrouter.ai/z-ai/glm-5.4)
[![OpenWeights](https://img.shields.io/badge/Weights-MXFP8%20%E5%BC%80%E6%BA%90%20(12--23)-10b981?style=flat-square)](https://modelscope.cn/collections/ZhipuAI/GLM-54)
[![Verified](https://img.shields.io/badge/Verified-2027--01--02-16a34a?style=flat-square)](#-核心价格总表usd-节点分级榜)
[![Uncensored](https://img.shields.io/badge/%F0%9F%94%93%20%E5%8E%BB%E5%AE%A1%E6%9F%A5%E4%B8%93%E7%89%88-7%E5%AE%B6%20Abliterated-d97706?style=flat-square)](#-去审查版uncensored--abliteratedglm-54-节点对照)
[![License](https://img.shields.io/badge/License-MIT-64748b?style=flat-square)](https://github.com/jundestiny-bit/ChainLLM)

[⬅️ 返回 DeepSeek 首页](./README.md) · [🎯 30 秒选型](#-30-秒快速选型决策矩阵) · [📊 1B/2B/4B 成本对比](#-统一口径1b--2b--4b-tokens-预计费用) · [💰 USD 节点分级榜](#-核心价格总表usd-节点分级榜) · [🔓 去审查专版](#-去审查版uncensored--abliteratedglm-54-节点对照) · [🇨🇳 国内渠道与免费额度](#-国内渠道与海外免费额度) · [🏢 厂商档案](./docs/VENDORS.md) · [🛡️ 避坑与锁路由](#️-实战避坑与-openrouter-锁路由模板) · [📝 完整日志](./CHANGELOG.md) · [🌐 在线交互页](https://jundestiny-bit.github.io/ChainLLM/)

</div>

---

> [!IMPORTANT]
> **核查口径与重要背景（全页核实日期：`2027-01-02 19:00 UTC+8`；含 01-02 晚间复核）**：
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
| **极致低价 · 个人测试**<br>追求显著低于官方价，可接受小额实账验证 | **`MartLLM`** *(竞价)* / **`CoralBricks`** *(直连)* / **`Koi Compute`** | **`$72.41 ~ $129.80`** | `MartLLM` 386 卖家最低 **`$72.41/1B`**（`-87.4%`，未计充值费 `5.5%+$0.50`）；`CoralBricks` 直连 **`$115.06/1B`**（2× 充值活动至 `01-10`）；`Koi Compute` `$129.80/1B`（**不存正文**）。 |
| **强隐私源码（ZDR 刚需）**<br>禁止正文落盘或用于模型训练 | **`TrustedRouter · CoralBricks`** *(value)* / **`DeepInfra`** *(FP4)* / **`Requesty · Mistral AI`** *(EU)* | **`$121.39 ~ $545.97`** | `CoralBricks value` **`$121.39/1B`**（US **ZDR**）；`Koi Compute` `$129.80/1B`（不存正文）；`DeepInfra`（SOC 2 / ISO 27001）声明 **Zero retention**；`Requesty · Mistral` EU 含 5% 费 `$545.97/1B`。 |
| **高吞吐 / 高速响应主力**<br>Coding Agent 低延迟、高缓存命中 | **`OpenRouter · Morph`** / **`Thinking Machines`** / **`Modal`** | **`$318.10 ~ $575.30`** *(未计 OR 费)* | `OR Morph` `01-02` 晚升至 **`$318.10/1B`**（`173 tok/s`，另拆 `Morph Fast` `$427.90`）；`PrimaLabs` `$325.62`（份额 `13.0%`）；`Thinking Machines` `$328.00/1B`；`Modal` 极速 **`348 tok/s`**。 |
| **去审查 / Abliterated 刚需**<br>需减少拒答、兼容工具调用与长思考 | **`CoralBricks`** / **`RouterHub`** *(ZDR)* / **`NanoGPT`** *(ZDR)* / **`Refuseless`** *(ZDR)* | **`$164.27 ~ $323.25`** | `CoralBricks` 直连 **`$164.27`**（TR ZDR `$173.30`）；`RouterHub` Unc **`$164.37`**（ZDR）；`NanoGPT` **`$197.85`**（ZDR+视觉）；`Refuseless` 降至 **`$323.25`**（ZDR）。 |
| **国内直连 / 人民币结算 / 免费额度**<br>需要发票、免出海或新客体验 | **阿里云百炼** *(送 1M)* / **智谱官方** / **七牛云** / **硅基流动** | **`¥3,870.00`** *(智谱/七牛)* | 智谱与七牛均 `¥8/¥2/¥28`；百炼新客送 `1M Token`（90 天有效，北京地域）；硅基流动 `12-25` 已上线（单价待核）。 |
| **零成本尝鲜 / 低频兜底** | **ZCode 新年 100M** / **OR `~z-ai/glm-latest:free`** | **`$0`** *(限免/共享池)* | `ZCode` 官方新年送 `100M` 免费 GLM-5.4（至 `01-04 01:00 UTC`）；OR `glm-latest:free` 约 `22.1%` 命中 5.4（**计划 `2027-01-07` 退休**）。 |

---

## 📊 统一口径：1B / 2B / 4B Tokens 预计费用

> **测算基准**：重度 Coding Agent 负载（`95% 输入 / 5% 输出`，`90% 缓存命中`）。每 **1B = `95M` 未命中输入 + `855M` 缓存读取 + `50M` 输出**。
> **基准线**：Z.ai 官方国际站 `glm-5.4`（`$1.40 / $0.26 / $4.40` = **`$575.30/1B`**）。

<p align="center">
  <img src="./assets/glm-5-4-cost-chart.svg" alt="GLM 5.4 1B Tokens 重度 Agent 预计花费对比 (USD)" width="100%" />
</p>

| 平台 / 条件 | 1B 成本 | 2B 成本 | 4B 成本 | 相对官方基准 | 备注 |
| :--- | ---: | ---: | ---: | :---: | :--- |
| 🆕 **`MartLLM`** *(386 卖家最低)* | **`$72.41`** | **`$144.81`** | **`$289.63`** | **-87.4%** | 实时竞价（`2027-01-01` 升至 `$72.41`，7 日均付 `$0.1788/$0.5619`）未计 `5.5%+$0.50` 充值费 |
| 🆕 **`TrustedRouter · CoralBricks`** *(`value`)* | **`$121.39`** | **`$242.78`** | **`$485.55`** | **-78.9%** | US 节点 **ZDR**，标准版低价 |
| 🔴 **`Koi Compute`** *(Serverless)* | **`$129.80`** | **`$259.60`** | **`$519.20`** | **-77.4%** | `113 tok/s`，**不存 Prompt/Reply**（Cantilus Ltd UK） |
| 🔓 **`TrustedRouter · CoralBricks`** *(`abliterated`)* | **`$173.30`** | **`$346.61`** | **`$693.22`** | **-69.9%** | `12-23` 上线，**ZDR**（US 节点，`no content/metadata`） |
| 🆕 **`OpenRouter · Thinking Machines`** | **`$328.00`** | **`$656.00`** | **`$1,312.00`** | **-43.0%** | `12-28` 输出 `$1→$2`（`+18.0%`），Provisional |
| 🔓 **`RouterHub` / `NanoGPT`** *(`abliterated`)* | **`$328.38`** | **`$656.76`** | **`$1,313.52`** | **-42.9%** | `RouterHub` 确认 **ZDR**；`NanoGPT` 标含图像（同价归属待核） |
| 🔓 **`Refuseless`** *(去审查)* | **`$323.25`** | **`$646.50`** | **`$1,293.00`** | **-43.8%** | `2027-01-01` 降价至 `$1.00/$0.15/$2.00`（NVFP4，**强制 ZDR**，支持 XMR）；`Silk` 维持 `$360.80` |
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

### Tier 1 · 低价与主力推荐区（1B 成本 `< $575.30`，严格按 1B 成本升序 · Top 10 + 折叠）

| 平台 / 路由节点 | 输入 / 缓存读 / 输出 | 1B 成本 | 模型 ID / 特色与速率规则 | ZDR 与数据处理状态 | 💳 支付与门槛 |
| :--- | :---: | :---: | :--- | :--- | :--- |
| 🆕 **`MartLLM`** *(386 卖家最低)* | **`$0.1763`** / **`$0.0327`** / **`$0.554`** | **`$72.41`** *(-87.4%)* | `z-ai/glm-5.4` · 实时竞价（`2027-01-01` 升至 `$72.41`；7 日均付 `$0.1788/$0.5619`，34,712 req，99.5% 成功率；[martllm](https://martllm.com/models/z-ai/glm-5.4)）；**未计充值费** | ⚠️ 非单主机 ZDR | 预付充值费 `5.5%+$0.50`（最低 `1.9%+$0.50`） |
| 🆕 **`CoralBricks`** *(直连标准)* | **`$0.28`** / **`$0.052`** / **`$0.88`** | **`$115.06`** *(-80.0%)* | `glm-5.4` · 圣诞 2× 充值活动（`$9.99→$19.98` / `$24.99→$49.98`）延续至 **`2027-01-10`**（[coralbricks](https://www.coralbricks.ai/models/glm-5.4)） | ⚠️ 直连条款待核 | 预付充值 |
| 🆕 **`TrustedRouter · CoralBricks`** *(`value`)* | **`$0.2954`** / **`$0.05486`** / **`$0.9284`** | **`$121.39`** *(-78.9%)* | `coralbricks/glm-5.4-value` · US 节点（[trustedrouter](https://trustedrouter.com/models/coralbricks/glm-5.4-value)） | ✅ **ZDR**（US 节点） | 信用额度计费 |
| 🔴 **`Koi Compute`** | **`$0.30`** / **`$0.06`** / **`$1.00`** | **`$129.80`** *(-77.4%)* | `z-ai/glm-5.4` · 1M ctx，文本+图像+工具，**`113 tok/s`**（[koicompute.co](https://koicompute.co/)） | ✅ **不存 Prompt/Reply**（IP 1年删） | Cantilus Ltd (UK)，预付自动充 |
| 🆕 **`Kenari`** *(印尼)* | **`$0.28`** / **`$0.042`** / `$3.33` | **`$229.01`** *(-60.2%)* | `glm-5-4` · 印尼 IDR 计价折算（输入极低、输出 `$3.33` 偏高，1M/128K；[kenari.id](https://kenari.id/en/data/glm/glm-5-4)） | ⚠️ 待核 | 预付 |
| 🆕 **`Engy`** *(5 折)* / **`Fireworks Spot`** | **`$0.70`** / **`$0.13`** / **`$2.20`** | **`$287.65`** *(-50.0%)* | `Engy`（[engy.ai](https://engy.ai/pricing)，TR 路由 `$303.47`）与 `Fireworks Spot`（`glm-5p4-spot`）均官方 5 折 | Engy ✅ ZDR / Fireworks ⚠️ 企业 ZDR | 预付 |
| 🔄 **`OpenRouter · Morph`** *(标准 / Fast)* | **`$0.90`** / **`$0.120`** / **`$2.60`** | **`$318.10`** *(Fast `$427.90`)* | `z-ai/glm-5.4` · `2027-01-02 19:00` 调价至 `$0.90/$0.12/$2.60`（份额 `8.9%` / `0.49s` / `173 tok/s` / `99.91%`）；`Morph Fast` 降至 `$1.20/$0.18/$3.20`（**`$427.90/1B`**，`0.2%` / `213 tok/s`） | ⚠️ 节点 ZDR 待核 | 同 OpenRouter 账户 |
| 🆕 **`OpenRouter · PrimaLabs`** | `$0.89` / **`$0.165`** / **`$2.00`** | **`$325.62`** *(未计 OR 费)* | `z-ai/glm-5.4` · `2027-01-02 19:00` 份额续升至 **`13.0%`**（`0.87s / 98 tok/s / 100.00%`） | ⚠️ 节点 ZDR 待核 | 同 OpenRouter 账户 |
| 🆕 **`OpenRouter · Thinking Machines`** | **`$0.24`** / `$0.24` / **`$2.00`** | **`$328.00`** *(未计 OR 费)* | `z-ai/glm-5.4` · `12-28` 输出 `$1→$2`（`+18.0%`）（[OR](https://openrouter.ai/z-ai/glm-5.4)） | ⚠️ **Provisional**（需隐私允许） | 同 OpenRouter 账户 |
| **`OpenRouter · inference.net`** | **`$0.90`** / **`$0.19`** / **`$2.40`** | **`$367.95`** *(未计 OR 费)* | `z-ai/glm-5.4` · `12-29` 晚确认无变动（份额 `0.5% × 2`） | ⚠️ 网关节点 ZDR 待核 | 同 OpenRouter 账户 |

<details>
<summary><b>📂 展开 Tier 1 其余 17 个节点（第 11–27 名）</b></summary>

| 平台 / 路由节点 | 输入 / 缓存读 / 输出 | 1B 成本 | 模型 ID / 特色与速率规则 | ZDR 与数据处理状态 | 💳 支付与门槛 |
| :--- | :---: | :---: | :--- | :--- | :--- |
| 🔴 **`ProxyStacks`** | **`$0.98`** / **`$0.182`** / **`$3.08`** | **`$402.71`** *(-30.0%)* | `glm-5.4` · 1M ctx，官方价 **`-30%`**（与 `glm-5.3` 同价；[computeprices](https://computeprices.com/providers/proxystacks/models/glm-5-4)） | ⚠️ ZDR 未核实 | 预付余额，支付方式待核 |
| 🆕 **`OpenRouter · Pearl Research`** | **`$1.08`** / **`$0.180`** / **`$3.40`** | **`$426.50`** *(未计 OR 费)* | `z-ai/glm-5.4` · `12-31` 新上榜（`82 tok/s / 100%`） | ⚠️ 节点 ZDR 待核 | 同 OpenRouter 账户 |
| 🆕 **`OpenRouter · River`** | `$1.12` / `$0.208` / `$3.52` | **`$460.24`** *(未计 OR 费)* | `z-ai/glm-5.4` · `12-31` 确认稳定低价上游（`124 tok/s / 99.40%`） | ⚠️ 节点 ZDR 待核 | 同 OpenRouter 账户 |
| **`LiteLLM · Baseten`** *(目录)* | `$1.40` / **`$0.14`** / `$4.40` | **`$472.70`** *(-17.8%)* | `baseten/zai-org/GLM-5.4` · 1M ctx / 256K 输出（`12-03` [LiteLLM 目录](https://models.litellm.ai/models/glm-5.4)）；**注意** OR 端 Baseten 缓存读为 `$0.18`（`$506.90`） | ✅ 同步 API 默认不存正文 | 💳 国际卡 / 企业计费 |
| 🆕 **`RouterPlus · Mistral / Nebius`** | `$1.40` / `$0.14` *(或 `$0.26`)* / `$4.40` | **`$472.70`** / `$575.30` | `12-27` 补全：Mistral 默认 **`$472.70`**；Nebius `$575.30`（[routerplus](https://routerplus.com/models/z-ai/glm-5.4/)） | **分上游**：Nebius ✅ / Mistral ⚠️ | 新客赠试用金 |
| **`DeepInfra`** *(直连 / OR 同价)* | **`$1.19`** / **`$0.221`** / **`$3.74`** | **`$489.00`** *(-15.0%)* | `zai-org/GLM-5.4` · **FP4 量化**，1M ctx，文本+图像+视频，`12-25` 同步登录 OR（`0.82s / 98 tps`）（[deepinfra.com](https://deepinfra.com/zai-org/GLM-5.4)） | ✅ **Zero retention**（SOC 2 / ISO 27001） | 💳 国际卡（最低/有效期待核） |
| **`OpenRouter · Nex AGI`** | **`$1.19`** / **`$0.221`** / **`$3.74`** | **`$489.01`** *(未计 OR 费)* | `z-ai/glm-5.4` · **`15% off`**，`12-28` Uptime 仅 **`4.23%`**；同价可选 **`Friendli (15% off)`** / **`DeepInfra`** | ⚠️ **Provisional**（未完成安全审查） | 💳 卡(5.5%/最低$0.80) · 🪙 USDC(5%) · `$5`起 |
| **`OpenRouter · Prime Intellect`** | `$1.20` / `$0.22` / `$4.00` | **`$502.10`** *(未计 OR 费)* | `z-ai/glm-5.4` · 占 **29.5%** 请求份额，`0.67s / 160 tok/s / 100%`；同价新增 **`Wafer ×2`**（`0.33–0.38s / 117–169 tps`） | ⚠️ 节点 ZDR 待核 | 同 OpenRouter 账户 |
| **`OpenRouter · Baseten / Mistral`** | `$1.40` / **`$0.18`** / `$4.40` | **`$506.90`** *(未计 OR 费)* | `z-ai/glm-5.4` · Baseten `1.11s / 69 tps / 100%`；Mistral `1.39s / 69 tps / 99.79%` | Baseten 标 ZDR；Mistral 须单开 ZDR | 同 OpenRouter 账户 |
| 🆕 **`IteraCompute`** *(-10%)* | `$1.26` / **`$0.234`** / `$3.96` | **`$517.77`** *(-10.0%)* | `2027-01-01` 补全缓存读与输出（1M ctx，3 次免费 Auto 测试；[iteracompute](https://iteracompute.com/models/glm-5-4/)） | ⚠️ 待核 | 预付 |
| 🆕 **`LLMTR`** *(`zai/glm-5.4`)* | `$1.26` / `$0.234` / `$3.96` | **`$517.77`** *(含8% `$559.19`)* | `zai/glm-5.4` · `12-26` 新上架（[llmtr.com](https://llmtr.com/en/models/zai/glm-5.4)） | ⚠️ ZDR 待核 | 预付（`8%` 充值费） |
| **`TrustedRouter · Baseten`** | `$1.477` / `$0.1899` / `$4.642` | **`$534.78`** *(-7.0%)* | `z-ai/glm-5.4` · 聚合 8 家上游（US/EU 可选），TTFT `0.77s`（[trustedrouter.com](https://trustedrouter.com/models/z-ai/glm-5.4)） | ✅ **ZDR**（同步 API 不存正文） | 💳 国际卡 / 🪙 加密（待核） |
| 🆕 **`腾讯云 TokenHub`** *(广州 · USD)* | `$1.112` / **`$0.2779`** / `$3.891` | **`$537.79`** *(-6.5%)* | `tencent/ap-guangzhou/glm-5.4` · `2027-01-02` 经 LiteLLM 补全缓存读（[litellm](https://models.litellm.ai/models/glm-5.4)） | 🇨🇳 腾讯云规则 | 腾讯云账户 |
| 🆕 **`HiAPI`** | `$1.18` / **`$0.260`** / `$4.12` | **`$540.40`** *(-6.1%)* | `12-27` 补全缓存读 `$0.26/M`（[computeprices](https://computeprices.com/providers/hiapi/models/glm-5-4)） | ⚠️ ZDR 待核 | 预付网关 |
| **`Requesty · Mistral AI`** *(EU)* | `$1.54` / **`$0.154`** / `$4.84` *(+5%)* | `$519.97` *(含费 **`$545.97`**)* | `glm-5.4` · EU 托管，1M ctx / 128K 输出，写缓存 `$1.93/M`；**BYOK 也收 5% 费**（[requesty.ai](https://www.requesty.ai/model/zai/glm-5.4)） | ✅ **Zero retention, no training** | 💳 国际卡（5% 费，1 年到期） |
| 🆕 **`Chutes`** *(直连)* | `$1.31` / `$0.261` / `$4.11` | **`$553.11`** *(-3.9%)* | `zai-org/GLM-5.4`（1.05M/131K，多模态；OR `:tee` 档为 `$575.28/1B`） | ⚠️ 直连待核（OR 另供 TEE） | 预付 |
| **`AIHubMix`** *(Bytedance / Z.AI CN)* | `$1.1765` / `$0.2941` / `$4.1176` | **`$569.10`** *(-1.1%)* | `glm-5.4` · 另挂 `zai-global-glm-5.4`（`$575.30/1B`）；Bytedance `6.8s / 43.7 TPS`（[aihubmix.com](https://aihubmix.com/model/glm-5.4)） | ⚠️ ZDR 待核 | 💳 卡 · 🟩 微信 / 🟦 支付宝 · `$1`起 |

</details>

### Tier 2 · 官方基准与标准牌价 / 高价对照组（1B 成本 `≥ $575.30`）

| 平台 / 路由节点 | 输入 / 缓存读 / 输出 | 1B 成本 | 模型 ID / 特色与速率规则 | ZDR 与数据处理状态 | 💳 支付与门槛 |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **Z.ai 官方国际站** *(基准)* | `$1.40` / `$0.26` / `$4.40` | **`$575.30`** *(基准线)* | `glm-5.4` · 1M ctx / 128K 输出；缓存存储限免；强制思考（默认 `max`）；另售 Coding Plan `$18/月` 起（[docs.z.ai](https://docs.z.ai/guides/overview/pricing)） | ⚠️ 无端到端 ZDR 承诺 | 💳 国际卡 / 待核 |
| **`OpenRouter · Modal`** *(极速主力)* | `$1.40` / `$0.26` / `$4.40` | **`$575.30`** *(未计 OR 费)* | `z-ai/glm-5.4` · 占 **37.0%** 请求（24h token **54.0%**），**`0.30s / 214 tok/s / 100%`** | 直连有 ZDR，OR 另核 | 同 OpenRouter 账户 |
| **`OpenRouter · Friendli / Nebius / Crusoe / Bedrock(2) / Z.ai / Inworld / Parasail / PrimaLabs`** | `$1.40` / `$0.26` / `$4.40` | **`$575.30`** *(未计 OR 费)* | Friendli `19.1%` (`0.46s/125 tps`) · Nebius `1.3%` (`1.04s/82 tps`) · Crusoe `1.2%` (`1.44s/86 tps`) · Inworld (`0.56s/107 tps`) | 依各上游条款（Requesty 端 Nebius/Z.ai/Bedrock 标 ZDR） | 同 OpenRouter 账户 |
| **`BazaarLink`** *(标准版)* | `$1.40` / `$0.26` / `$4.40` | **`$575.30`** | `z-ai/glm-5.4` · 1M ctx，文本+图像（[blog](https://bazaarlink.ai/en/blog/glm-5-4-api-en)） | 支持 Key 级 ZDR Mode（禁多模态） | 💳 台币发票 · 🪙 x402 OKX · **18 个月有效** |
| **`NanoGPT`** *(Auto)* | `$1.40` / `$0.26` / `$4.40` | **`$575.30`** | `z-ai/glm-5.4` · 默认 `low` reasoning tier，文本+图像+视频（[nano-gpt.com](https://nano-gpt.com/models/text/z-ai/glm-5.4)） | Auto 路由标 ZDR / 不训（随上游核实） | 🪙 加密 `$0.10`起 · 💳 卡 `$1`起 |
| 🆕 **`Venice AI`** *(FP8)* | `$1.40` / `$0.26` / `$4.40` | **`$575.30`** | `glm-5-4` · 1M 上下文 FP8 隐私推理（[venice.ai](https://docs.venice.ai/models/glm-5-4)） | ✅ 隐私推理 | 预付 / 加密 |
| 🆕 **`RouterPlex`** *(0% 加价)* | `$1.40` / `$0.26` / `$4.40` | **`$575.30`** | `glm-5.4` · `12-24` 上线，预付 `0%` 手续费（[routerplex](https://routerplex.com/blog/glm-5-4-api-pricing-setup)） | ⚠️ ZDR 待核 | 🪙 200+加密 / 💳 卡 |
| 🆕 **`Novita AI`** *(直连)* | `$1.40` / **`$0.26`** / `$4.40` | **`$575.30`** | `zai-org/glm-5.4` · `12-26` 补全缓存读 `$0.26/M`（[novita.ai](https://novita.ai/models/model-detail/zai-org-glm-5.4)） | ⚠️ ZDR 待核 | 预付 |
| 🆕 **`MixRoute`** | `$1.40` / **`$0.26`** / `$4.40` | **`$575.30`** | `glm-5.4` · `12-28` 补全缓存读 `$0.26/M`（[mixroute blog](https://mixroute.ai/blog/glm-5-4-mixroute/)） | ⚠️ ZDR 待核 | 🪙 加密 / 💳 卡 |
| 🆕 **`TryMorse`** *(Private/TEE/E2EE)* | `$1.40` / **`$0.26`** / `$4.40` | **`$575.30`** | `z-ai/glm-5.4` · `2027-01-01` 补全缓存读 `$0.26/M`（`0.44s / 105 tok/s`；[trymorse](https://trymorse.ai/inference/models)） | ✅ **Private / TEE / E2EE** | 订阅 `$19–$499/月` / 预付 |
| 🆕 **`Databricks` / `SCX.ai` / `Ollama Cloud`** | `$1.40` / `$0.26` / `$4.40` | **`$575.30`** | `2027-01-02` LiteLLM 目录核验确认同价（`databricks` / `scx-ai/GLM-5.4` / `ollama/glm-5.4:cloud`；[litellm](https://models.litellm.ai/models/glm-5.4)） | Databricks ✅ / 其余 ⚠️ | 按各平台 |
| 🆕 **`EmpirioLabs AI` / `Lyceum`** *(EU)* | `$1.40` / **`$0.30`** / `$4.40` | **`$609.50`** *(+5.9%)* | `2027-01-02` 补全缓存读 `$0.30/M`（`empiriolabs/glm-5-4`、`lyceum/z-ai/glm-5.4`；[litellm](https://models.litellm.ai/models/glm-5.4)） | Lyceum 🇪🇺 EU / ZDR 待核 | 预付 |
| **`TrustedRouter · FriendliAI / Novita`** | `$1.477` / `$0.2743` / `$4.642` | **`$606.94`** *(+5.5%)* | FriendliAI `TTFT 1.00s`；Novita `1.89s` | FriendliAI ✅ ZDR；Novita ⚠️ 未核 | 💳 卡 / 🪙 加密（待核） |
| **`OpenRouter · Amazon Bedrock`** *(档 1)* | `$1.54` / `$0.286` / `$4.84` | **`$632.83`** *(+10.0%)* | `z-ai/glm-5.4` · `0.88s / 80 tok/s / 98.69%` | US（Requesty 端标 ZDR） | 同 OpenRouter 账户 |
| 🆕 **`AnonRouter · Baseten`** | `$1.61` / **`$0.210`** / `$5.075` | **`$586.25`** *(+1.9%)* | `12-27` 全补齐（[anonrouter.ai](https://anonrouter.ai/models/z-ai/glm-5.4)） | ✅ **Private / ZDR**（Baseten 内存） | 免邮箱注册，最高省 5% |
| **`OpenRouter · Alibaba Cloud Int.`** | `$1.61` / `$0.322` / `$5.06` | **`$681.26`** *(+18.4%)* | `z-ai/glm-5.4` · `1.75s / 40 tok/s / 73.28%`（在线率偏低） | ⚠️ 非 ZDR | 同 OpenRouter 账户 |
| 🆕 **`PrivateByte`** *(强制 ZDR)* | `$1.75` / `$0.32` / `$5.45` | **`$712.35`** *(+23.8%)* | `12-26` 新上架，主打强隐私（[privatebyte](https://privatebyte.com/inference)） | ✅ **强制 ZDR** | 💳 卡 / PayPal / 🪙 加密 |
| ⚠️ **`OpenRouter · Inferact vLLM`** | `$1.39` / **`$0.50`** / **`$6.50`** | **`$884.55`** *(+53.8%)* | `z-ai/glm-5.4` · 占 5.3% (`1.02s / 146 tok/s / 100%`)，**缓存与输出偏贵，Agent 慎选** | ⚠️ 待核 | 同 OpenRouter 账户 |

<details>
<summary><b>📂 展开已上线但缓存读价待核的服务商（6 项 / 8 家）</b></summary>

| 平台 | 模型 ID | 输入 / 输出（/1M） | 备注与来源 |
| :--- | :--- | :---: | :--- |
| **`Vercel AI Gateway`** | `zai/glm-5.4` | `$1.40` / `$4.40` | `2026-12-01` 上线，9 上游；缓存读与 `Free Credit` 适用性待核。[vercel.com](https://vercel.com/ai-gateway/models) |
| **`Fireworks AI`** *(Serverless)* | `glm-5.4` | `$1.40` / `$4.40` | 1M 上下文含视觉；缓存读与 ZDR 待核。[fireworks.ai](https://fireworks.ai/models) |
| **`TryMorse`** *(Morse)* | `glm-5.4` | `$1.40` / `$4.40` | `12-28` 新命中；支持 `Private / TEE / E2EE` 分层路由，缓存读待核。[ComputePrices](https://computeprices.com/providers/morse/models/glm-5-4) |
| **`IteraCompute`** | `glm-5.4` | `$1.26` / `待核` | `12-28` 新发现，缓存读与输出待核。[ComputePrices](https://computeprices.com/providers/deep-infra/models/glm-5-4) |
| **`Architect Inference` / `EmpirioLabs AI` / `GMI Cloud`** | `glm-5.4` | `$0.98–$1.40` / `$4.40` | `GMI Cloud` 输入降至 **`$0.980/M`**，缺公开缓存读价。[GMI Docs](https://docs.gmicloud.ai/model-quickstarts/text/zai-org-glm-5-4) |
| **`PopNow`** | `glm-5.4` | `$1.77` / `$5.57` | 缓存读待核；预付余额。[computeprices](https://computeprices.com/providers/popnow/models/glm-5-4) |

</details>

> **未命中说明**：截至 `2026-12-29`，未在 `Together`、`Chutes`、`OpenGateway`、`UnoRouter`、`NagaAI`、`FenrirOne`、`Entrim`、`Straitly`、`Conifer`、`Groq`、`Cerebras`、`SambaNova`、`Featherless`、`Compute Cheap`、`PAN Network`、`百度千帆`、`华为云 MaaS`、`模力方舟 MoArk` 检索到独立公开的 `glm-5.4` API 报价页（`TryMorse` / `IteraCompute` 已于 `12-28` 命中，`MixRoute` 已补全缓存读价）。

---

## 🔓 去审查版（Uncensored / Abliterated）GLM 5.4 节点对照

> `2026-12-23` 智谱开源 `GLM-5.4` 权重（MXFP8，780GB）后，**`Refuseless`、`BazaarLink`、`Oathbreaker AI`、`OpenUncensored`** 已于 **`12-23 ~ 12-24` 首发上线**（因 GLM-5.4 与 5.3 层归一化权重余弦相似度 `≥ 0.997`，共用残差空间，去审查迁移极快）。

| 平台 / 模型 ID | 输入 / 缓存读 / 输出 | 1B 成本 | 规格、量化、实测与特色 | ZDR 与数据处理 | 💳 支付与门槛 |
| :--- | :---: | :---: | :--- | :--- | :--- |
| 🆕 **`NanoGPT`** *(限免临期)*<br>`z-ai/glm-5.4-uncensored:free` | **`$0.00`** / **`$0.00`** / **`$0.00`** | **`$0.00`** *(随时结束)* | `12-29` 晚仍挂 `Free`（`MXFP4`）；官方注明自 `12-26` 起约限免 1 天，随时可能失效（[nano-gpt](https://nano-gpt.com/models/text/z-ai/glm-5.4-uncensored%3Afree)） | ✅ **US ZDR** | 免费体验 |
| **`TrustedRouter · CoralBricks`** *(全网最低)*<br>`coralbricks/glm-5.4-abliterated-value` | **`$0.422`** / **`$0.07807`** / **`$1.3293`** | **`$173.30`** *(较官方 -69.9%)* | `12-23` 上线 · 1.05M ctx；可设 `min_privacy: zdr` 硬锁（[trustedrouter](https://trustedrouter.com/models/coralbricks/glm-5.4-abliterated-value)） | ✅ **ZDR**（US 节点，no content/metadata） | 信用额度计费 |
| ⚠️ **`NanoGPT`** *(付费 ZDR)*<br>`z-ai/glm-5.4-uncensored` | **`$1.98`** / **`$0.33`** / **`$5.50`** | **`$745.25`** *(原 `$197.85` 暴涨)* | `2027-01-02 19:00` 官网直查暴涨至 `$1.98/$0.33/$5.50`（1M ctx + 视觉 + 工具，Auto ZDR / Astorias MXFP4；原 `$197.85` 属旧快照价；[nano-gpt](https://nano-gpt.com/models/text/z-ai/glm-5.4-uncensored)） | ✅ **ZDR**（不存不训） | 🪙 加密 `$0.10`起 · 💳 卡 `$1`起 |
| **`NanoGPT`** *(Auto 混合)*<br>`z-ai/glm-5.4-abliterated` | **`$1.00`** / **`$0.156`** / **`$2.00`** | **`$328.38`** *(-42.9%)* | **`12-27` 查清**：上游混合 **`RouterHub (US)`**（直选 +5% `$344.97`）与 **`CoralBricks Value`**（`$172.33`）（[nano-gpt](https://nano-gpt.com/models/text/z-ai/glm-5.4-abliterated)） | ⚠️ Auto 留存不明（需 ZDR 请直连 RouterHub） | 🪙 加密 `$0.10`起 · 💳 卡 `$1`起 |
| 🆕 **`CoralBricks`** *(直连去审查)*<br>`glm-5.4-uncensored` | **`$0.40`** / **`$0.074`** / **`$1.26`** | **`$164.27`** *(-71.4%)* | `2027-01-01` 新增直连价，享 2× 充值活动至 **`2027-01-10`**（[coralbricks](https://www.coralbricks.ai/models/glm-5.4)） | ⚠️ 直连条款待核 | 预付 |
| 🆕 **`RouterHub`** *(Uncensored)*<br>`glm-5.4-uncensored` | **`$0.40`** / **`$0.074286`** / **`$1.2571`** | **`$164.37`** *(-71.4%)* | `2027-01-01` 新增（1M/128K，区别于 `$328.38` 的 `abliterated`）；首充 `$20+` 送 `$5`（[routerhub](https://routerhub.si/models/glm-5.4-uncensored)） | ✅ **ZDR** | 预付 |
| **`Refuseless`** *(推荐)*<br>`glm-5.4-abliterated` | **`$1.00`** / **`$0.15`** / **`$2.00`** | **`$323.25`** *(较官方 -43.8%)* | `2027-01-01` 降价（原 `$360.80`）· `api.refuseless.com/v1` · 1M / 131K，**NVFP4**，`~65 tps`，双协议（[官网](https://refuseless.com/models/glm-5.4-abliterated)） | ✅ **强制 ZDR**（仅自有服务器运行，不存不训） | 💳 Visa/MC · 🪙 BTC/ETH/USDT/USDC/**XMR** · 无订阅 |
| **`Silk Compute`**<br>`glm-5.4-abliterated` | `$1.20` / `$0.16` / `$2.20` | **`$360.80`** *(-37.3%)* | `12-26` 确认缓存读 `$0.16/M` 与 **ZDR**；支持图像输入 / 无附加过滤（[博客](https://silkcompute.com/blog/glm-5-4-uncensored)） | ✅ **确认 ZDR** | 待核 |
| 🆕 **`NanoGPT · OBLITERATUS`**<br>`OBLITERATUS/GLM-5.4-OBLITERATED` | `$1.20` / `$0.16` / `$2.20` | **`$360.80`** *(-37.3%)* | `12-29` 晚新增：`FP8`、`262K / 131K`、支持文本+图像（非 `z-ai/glm-5.4-abliterated`；[llmpricing](https://llmpricing.dev/m/zhipuai/glm-5.4-obliterated/)） | ⚠️ 待核 | 预付 |
| **`RouterHub`** *(ZDR)*<br>`glm-5.4-abliterated` | **`$1.00`** / **`$0.156`** / **`$2.00`** | **`$328.38`** *(-42.9%)* | `12-26` 确认（与 `NanoGPT` 去审查同价，注意区分；[routerhub.si](https://routerhub.si/models/glm-5.4-abliterated)） | ✅ **ZDR** | 预付 |
| **`RedPill AI`** *(Phala TEE)*<br>`glm-5.4` | `$1.40` / `$0.26` / `$4.40` | **`$575.30`** | `12-26` 新上架，提供 `Z.ai` 与 `Phala Uncensored` TEE 机密虚拟机双线（[redpill.ai](https://redpill.ai/models)） | ✅ **TEE 机密计算** | 预付 |
| **`BazaarLink`**<br>`z-ai/glm-5.4-abliterated` | **`$1.40`** / `$0.26` / **`$2.90`** | **`$500.30`** *(-13.0%)* | `api.bazaarlink.ai/v1` · **仅文本输入**（不含图像），已测流式/工具/缓存/长输出；输出较标准版 `$4.40` 更低（[blog](https://bazaarlink.ai/en/blog/glm-5-4-abliterated-api-en)） | 支持 Key 级 ZDR Mode（禁多模态） | 💳 台币发票 · 🪙 x402 OKX · **18 个月有效** |
| 🆕 **`Malibu`** *(KBF Verified)*<br>`glm-5.4-uncensored` | **`$1.72`** / **`$0.23`** / **`$3.15`** | **`$517.55`** *(-10.0%)* | `api.malibu.tech/v1` · 1M ctx（标准版 `$1.35/待核/$4.25`；[malibu.tech](https://malibu.tech/uncensored-glm/)） | ⚠️ 非 TEE（勿传机密内容） | 💳 卡 · 🪙 Base USDC/Tron USDT/x402 · **永久有效** |
| **`Oathbreaker AI`**<br>`oathbreaker-glm-5.4` | 会员 `$2.25` / `$0.225` / `$3.00`<br>标准 `$3.00` / `$0.30` / `$4.00` | `$556.13` *(会员)*<br>`$741.50` *(标准)* | `oathbreaker.ai/v1` · 1M ctx / **32K 输出**，**支持图像输入**（PNG/JPEG/WebP/GIF），实测 1,021,083 tokens 召回、`0.8s / 96 tok/s`，三协议（[HF Blog](https://huggingface.co/blog/Oathbreaker-AI/uncensored-glm-5-4-api)） | ❌ 非 ZDR（参考主仓既有记录） | 💳 国际卡 / 预付（会员享 75 折） |
| **`OpenUncensored`**<br>`glm-5.4-uncensored` | `$1.40` / **`$0.26`** / `$4.40` | **`$575.30`** *(基准同价)* | `12-26` 补全缓存读 `$0.26/M`；`128K` 纯文本，免账号预付（[官网](https://openuncensored.com/models/glm-5.4-uncensored)） | 可加 `X-OU-Compliance: zdr` | 💳 卡 / 加密（待核） |

*(注：`AnonRouter` 仅见摘要 `From $1.61` 待直抓；`TryMorse` 标准版已命中 `$1.40/待核/$4.40`；`Compute Cheap` 截至 `2026-12-28` 尚未见 `GLM-5.4` 去审查版上线公告。)*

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
| **七牛云 (`Qiniu Cloud`)** | ✅ 已上线 | `glm-5.4`：`¥8.00 / ¥2.00 / ¥28.00`（**`¥3,870.00/1B`**） | 另有套餐折算 5–8 折；ZDR 待核 | [SMZDM](https://post.m.smzdm.com/p/a26qn3md/)（`12-27`） |
| **硅基流动 (`SiliconFlow`)** | ✅ `12-25` 上线 | `GLM-5.4`（单价待核） | 报道支持原生视觉与 1M 上下文 | [Remio AI](https://www.remio.ai/zh/articles/glm-5-4-siliconflow-launch-adds-visual-coding)（`12-26`） |
| **百度千帆 / 华为云 MaaS / 模力方舟** | ❓ 待核 | 截至 `2026-12-27` 未检索到公开 `glm-5.4` 定价页或上线公告 | 预计后续陆续上架 | 联网检索未命中 |

### 🎁 海外免费入口

- **OpenRouter `~z-ai/glm-latest:free`**（[openrouter.ai/~z-ai/glm-latest:free](https://openrouter.ai/~z-ai/glm-latest:free)）：自动路由至 Z.ai 最新模型；`2027-01-02` 统计 `GLM 5.3` 占 `77.8%`、**`GLM 5.4` 占 `22.2%`**，⚠️ **计划于 `2027-01-07` 退休**。
- **🚨 ZCode (Z.ai) 新年免费包（仅剩 ~38h）**：官方 ZCode App（v4.2.4）内领 **`100M` 免费 GLM-5.4 tokens**（限单号单设备 1 次，截止 **`2027-01-04 01:00 UTC`** / 北京 `09:00`，最后窗口）。
- **⏳ xKiro 2027 新年日免（明晚截止）**：`2026-12-31 ~ 2027-01-03 23:59 UTC+7`（北京 **`01-04 00:59`**），每日免费额度 = 套餐月费 + 钱包充值余额（不含赠金），**涵盖 GLM / MiniMax / Qwen / Kimi（不含 DeepSeek）**（[xkiro.com](https://xkiro.com/deals/new-year-free-models-2027)）。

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
| **2027-01-02 19:00** | 🌙 01-02 晚间巡检：`NanoGPT` 暴涨 + `OR Morph` 上调 + `xKiro` 新年日免 | ① **大幅调价**：**`NanoGPT` `z-ai/glm-5.4-uncensored`** 官网直查由 `$197.85` 暴涨至 **`$745.25/1B`**（`$1.98/$0.33/$5.50`，Auto ZDR / Astorias MXFP4）；**`OR · Morph`** 调至 **`$318.10/1B`**（`$0.90/$0.12/$2.60`，份额 `8.9%`），`Morph Fast` 降至 **`$427.90/1B`**（`213 tok/s`）；**`OR · PrimaLabs`** 份额续升至 **`13.0%`**（`$325.62`）；② **路由与活动**：补录 **`Requesty · Melious`**（EU ZDR `$519.97` + 5% 费）与 **`TrustedRouter · Chutes`**（TEE+E2EE+ZDR `$606.92`）；**ZCode 100M 免费 GLM-5.4** 仅剩 ~38h（`01-04 01:00 UTC` 止）；新增 **xKiro 2027 新年日免**（明晚 `01-03 23:59 UTC+7` 止，含 GLM 不含 DS）；`~z-ai/glm-latest:free` 维持 `01-07` 退休预警；`MartLLM`/`CoralBricks`/`Refuseless`/`RouterHub`/`Silk Compute` 均维持不变。 |
| **2027-01-02 10:40** | 🔍 01-02 巡检：`OR Morph` 稳于 `$305` + LiteLLM 5 家补齐 | ① **OpenRouter 实测**：**`Morph`** 确认维持 `$1.12/$0.18/$0.90`（**`$305.30/1B`**，`100%` 在线，`166 tok/s`）；**`PrimaLabs`** 份额大升至 **`9.1%`**（`$325.62/1B`）；**`Alibaba Cloud Int.`** 在线率恢复 `100%`；`~z-ai/glm-latest:free` 命中 5.4 占 `22.2%`（`01-07` 退休）；② **LiteLLM 补全与新增**：补全 **`腾讯云 ap-guangzhou`**（`$537.79/1B`）与 **`EmpirioLabs AI`**（`$609.50/1B`）缓存读；新增 **`SCX.ai`**（`$575.30`）、**`Ollama Cloud`**（`$575.30`）与 **`Lyceum`**（`$609.50`）；③ **临期提醒**：**ZCode 100M 免费 GLM-5.4** 进入最后 48h（`01-04 01:00 UTC` 止）。 |
| **2027-01-01 18:15** | 🎆 元旦巡检：`Refuseless`/`Morph` 降价 + 新站补全 | ① **调价与退休**：**`Refuseless`** 去审查降至 **`$323.25/1B`**（`$1.00/$0.15/$2.00`，NVFP4 ZDR）；**`OR · Morph`** 缓存读降至 `$0.18`（**`$305.30/1B`**）；**`OR · PrimaLabs`** 降至 **`$325.62/1B`**；**`MartLLM`** 升至 **`$72.41/1B`**（386 卖家）；**`OR ~z-ai/glm-latest:free`** 计划 **`2027-01-07`** 退休；② **补全与新发现**：补全 **`TryMorse`**（`$575.30`）与 **`IteraCompute`**（`$517.77`）缓存读价；新增 **`CoralBricks` 直连**（`$115.06` / 去审查 `$164.27`，2× 活动至 `01-10`）、**`RouterHub` Uncensored**（`$164.37` ZDR）、**`Kenari`**（`$229.01`）、**`Engy`**（`$287.65`）、**`Fireworks Spot`**（`$287.65`）、**`Chutes` 直连**（`$553.11`）、**`Databricks`**（`$575.30`）与 **`OrcaCyber`**（`$862.95` ZDR）；新增 **ZCode 新年 100M 免费 GLM-5.4**（至 `01-04`）。 |
| **2026-12-31 10:35** | 🎊 跨年日：`Morph` 暴降 + `NanoGPT` 转付费 | ① **`NanoGPT`** 上线付费版 **`z-ai/glm-5.4-uncensored`**（**`$0.40/$0.07/$2.00` = `$197.85/1B`**，**ZDR**+视觉+常开推理）；② **`OR · Morph`** 输出由 `$4.40` 暴降至 **`$0.90`**（**`$339.50/1B`**，份额 `13.0%`），**`Morph Fast`** 降至 **`$607.20/1B`**；③ 新上榜 **`OR · Pearl Research`**（**`$426.50/1B`**）与 **`OR · River`**（**`$460.24/1B`**）；④ **`MartLLM`** 微降至 **`$59.05/1B`**（7 日均付 `$0.1825/$0.6084`，39,267 req）；`Thinking Machines` 维持 `$328.00/1B`；硅基流动 AnyRouter BYOK 标 `$1.40/待核/$4.40`（`No ZDR`），官网人民币价仍待直连核实。 |
| **2026-12-29 20:06** | 🔄 晚间增量：`MartLLM` 反弹 + `OBLITERATUS` | ① **`MartLLM`** 最低卖价由 `$43.53` 反弹 **`+36.9%`** 至 **`$59.59/1B`**（`286 → 240` 卖家，7 日均付 `$0.1931/待核/$0.6436`）；② 新增 **`NanoGPT · OBLITERATUS`** 去审查 FP8 变体（**`$360.80/1B`**，`262K / 131K`，含图像）与 **`OR · PrimaLabs`**（**`$398.30/1B`**，份额 `0.2%`）；③ **`NanoGPT :free`** 仍挂 `Free`（`MXFP4`，官方称约限免 1 天，随时结束）；`Thinking Machines`（`$328.00`）、`inference.net`（`$367.95`）、`MixRoute`（`$575.30`）、`Malibu`（`$517.55`）与 `Oathbreaker` 均确认无变动；硅基流动公开单价仍待核。 |
| **2026-12-29 13:45** | ➕ `Malibu` / `BazaarLink` 补全 | ① 新增 **`Malibu`** 去审查版 **`glm-5.4-uncensored`**（**`$517.55/1B`**，KBF Verified，1M ctx，Stripe/Base USDC/Tron USDT/x402 **永久有效**），标准版 `$1.35/待核/$4.25`；② **`BazaarLink`** 补全台湾运营（USD/TWD 电子发票）、x402 OKX、**余额 18 个月有效**及 `ZDR Key Mode` 限制（禁多模态/fallback）。 |
| **2026-12-28 13:37** | 🔄 路由与字段补全 | ① **价格与路由变动**：**`OR · Thinking Machines`** 输出 `$1→$2` 升至 **`$328.00/1B`**（`+18.0%`）；**`OR · inference.net`** 降至 **`$367.95/1B`**；**`OR · Friendli`** 15% off 降至 **`$489.01/1B`**（`Nex AGI` 在线率仅 `4.23%` 警示）；**`OR · Modal`** 达 **`332 tok/s`**（`25.8%` 份额）；② **补全与新发现**：**`MixRoute`** 补全缓存读 `$0.26/M`（**`$575.30/1B`**）；新命中 **`TryMorse`**（`$1.40/待核/$4.40`，TEE/E2EE）、**`IteraCompute`**（输入 `$1.26`）与 **`GMI Cloud`** 降价（输入 `$0.980`）；`NanoGPT :free` 待核是否已自动停用。 |
| **2026-12-27 10:00** | 🔥 破新低 + 字段补全 | ① **价格破新低**：**`MartLLM`**（286 卖家）腰斩 `-49.6%` 至 **`$43.53/1B`**（未计充值费）；**`OR · Thinking Machines`** 输出 `$3→$1` 降至 **`$278.00/1B`**（份额 `25.1%`）；② **新限免与归属查清**：**`NanoGPT`** 上线限时免费去审查 **`z-ai/glm-5.4-uncensored:free`**（US **ZDR**，约 1 天）；查清 `NanoGPT` 与 `RouterHub` **`$328.38`** 为**上下游关系**（Auto 混跑 RouterHub +5% `$344.97` 与 CoralBricks `$172.33`）；③ **待核补全与国内**：补全 **`HiAPI`**（`$540.40/1B`）、**`AnonRouter · Baseten`**（`$586.25/1B` ZDR）、**`RouterPlus`**（Mistral `$472.70` / Nebius `$575.30`）与 **`Koi Compute`** 隐私条款（不存正文，Cantilus Ltd UK）；国内新增 **`七牛云`**（`¥3,870/1B`）与 **`硅基流动`**（`12-25` 上线，单价待核）。 |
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
