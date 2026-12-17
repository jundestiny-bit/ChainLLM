<div align="center">

# ⚡ ChainLLM · DeepSeek V4.1 Flash 1017 性价比雷达

**全网高性价比 AI API 推理节点、分时费率、ZDR 隐私与 1B/2B/4B 预计费用对照**

[![Model](https://img.shields.io/badge/Target%20Model-DeepSeek%20V4.1%20Flash%201017-2563eb?style=flat-square)](https://api-docs.deepseek.com/zh-cn/quick_start/pricing/)
[![Context](https://img.shields.io/badge/Context%20Window-1M%20Tokens-0ea5e9?style=flat-square)](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)
[![Verified](https://img.shields.io/badge/Partial%20Update-2026--12--17-16a34a?style=flat-square)](#-核心价格总表usd-节点分级榜top-10--完整折叠)
[![Live Demo](https://img.shields.io/badge/GitHub%20Pages-交互式成本计算器-f59e0b?style=flat-square)](https://jundestiny-bit.github.io/ChainLLM/)
[![License](https://img.shields.io/badge/License-MIT-64748b?style=flat-square)](https://github.com/jundestiny-bit/ChainLLM)

[🎯 30 秒选型](#-30-秒快速选型决策矩阵) · [🔄 1017→1214 迁移追踪](./MIGRATION_1214.md) · [💳 包月订阅榜](https://github.com/jundestiny-bit/ai-subscription) · [📊 1B/2B/4B 成本对比](#-统一口径1b--2b--4b-tokens-预计费用) · [💰 USD 节点 Top 10](#-核心价格总表usd-节点分级榜top-10--完整折叠) · [🔓 去审查专版](#-去审查版uncensored--abliterateddeepseek-v41-flash-节点对照) · [🇨🇳 国内渠道与免费额度](#-国内渠道与海外免费额度) · [🏢 厂商档案](#-全部服务商背景档案归属阵营--注册主体--供应链与社区特征) · [🛡️ 避坑与锁路由](#️-实战避坑与-openrouter-锁路由模板) · [📝 变更日志](#-数据变更日志-changelog) · [🌐 在线交互页](https://jundestiny-bit.github.io/ChainLLM/)

</div>

---

> [!IMPORTANT]
> **核查口径与风险边界（主榜基线 `2026-12-16 17:53 UTC+8`；TokenRouter.com、Nous Portal 与迁移页增量核查至 `2026-12-17 09:22 UTC+8`；OpenScale 复核至 `17:43 UTC+8`）**：
> 1. **固定基准模型**：本文保留 **`DeepSeek V4.1 Flash 1017`** 的历史对照。[DeepSeek 官方 `deepseek-flash`](https://api-docs.deepseek.com/updates/#deepseek-v41-flash-1214-update) 已于 `2026-12-14` 切至 `1214`，下方原厂费率只作同价参照。复测 `1017` 应核对平台的版本与上游路由，不仅看响应体 `model` 或带版本号的 ID；见 [迁移追踪](./MIGRATION_1214.md)。
> 2. **已核对 vs 待复核**：核心报价已覆盖 `2026-11-30 ~ 2026-12-14` 连续复核（涵盖 DeepSeek 官方国际/国内站、OpenGateway、SrotGateway、Nous Portal、MartLLM、NagaAI、50X AI、OpenScale、Infron.ai、DeepRelay.ai、Fortytwo Network、Perplexity、Numes、Cindy.app、Vercel AI Gateway、CoralBricks、LiteLLM 目录及海外一线标准对照组）。`12-12 ~ 12-16` 分批补核 OpenRouter、Together AI、Vercel AI Gateway、Fortytwo、OpenCode、LiteLLM/Bifrost 目录、RouterPlus、HIPS、Inworld 与 CoralBricks，均按公开报价，不代表实付。标 `*` 号代表**仅来自历史附件或第三方目录、尚未在当期官网结账页逐项复核**的价格。
> 3. **统一算账公式**：重度 Coding Agent 负载按 **95% 输入 / 5% 输出、输入中 90% 命中缓存**测算，即每 **1B（10 亿）tokens** = `95M 未命中输入 + 855M 缓存读取 + 50M 输出`（缓存命中属于输入组成部分，不重复计入未命中输入）。
> 4. **隐私与活动声明**：`🔴` 仅代表值得关注的低价条件，**不代表永久有效、全链路默认 ZDR 或 SLA 保证**；任何“无限量”套餐均需遵守个人自用与并发/Batch 限制。

---

## 🎯 30 秒快速选型决策矩阵

<p align="center">
  <img src="./assets/decision-matrix.svg" alt="30 秒快速选型决策导航" width="100%" />
</p>

| 你的画像与核心诉求 | 首选推荐方案 | 预计 1B 成本 | 关键原因与注意事项 |
| :--- | :--- | :---: | :--- |
| **极客个人 · 月耗 `< 1B ~ 4B`**<br>追求低单价，能接受小额实账验证 | **OpenGateway `Flash Eco`** *(≤256K)* / **NagaAI**<br>或 **MartLLM** / **SrotGateway** | **`$9.36 ~ $12.47`** | 按表中起价，比官方高峰（`$93.63`）省约 **87%–90%**。`NagaAI` 分项低价不一定同时可得；`MartLLM` 取型号页挂价；`Eco` 超 `256K` 按全单 2× 估算。 |
| **稳定按量 · 分清版本**<br>重度工具调用 / 高输出比任务 | **OpenRouter → Relace** / **Sail Research**<br>或 **OpenScale 按量** | **`$17.73 ~ $23.81`** *(未计 OR 充值费)*<br>或 **`$20.27`** | `Relace` 输出仅 `$0.10/M`；`Sail` 缓存读降至 `$0.0003/M`，但本负载总价反升。OR 两条为 `1017`；`OpenScale` 标准档已滚动至 `1214`，不再锁版。 |
| **重度个人使用 · 月耗 `≥ 4B`**<br>全天候挂机、长上下文连续调试 | **OpenScale Unlimited Lite** *(封顶对照)* | **`$29.00 / 月`** | `OpenScale` 首周 `$6` 后 `$29/月`（Standard，最多 2 个 Agent 同时运行；对自家按量拐点 `1.43B/月`）；其余海外/国内包月订阅详见 **[ai-subscription](https://github.com/jundestiny-bit/ai-subscription)**。 |
| **国内直连 / 企业合规 / SLA**<br>需要人民币发票、免出海、大厂保障 | **DeepSeek 官方（闲时）** / **火山引擎方舟**<br>或 **硅基流动 / 腾讯云 TokenHub / PPIO** | **`¥312.10`** *(闲时)*<br>火山经济档约 8 折 | 法定节假日与夜间/周末全天闲时半价（`¥1 / ¥0.02 / ¥4`）；国内 `Token Plan` 套餐详见 **[ai-subscription](https://github.com/jundestiny-bit/ai-subscription)**。 |
| **强隐私敏感源码（ZDR 刚需）**<br>禁止请求正文落盘或用于模型训练 | **OpenScale（开启账户 ZDR）** / **50X AI** *(谷)*<br>或 **Engy 直连** / **Straitly** / **Entrim** *(欧盟)* | **`$20.27 ~ $28.09`**<br>*(Entrim `$63.28`)* | `OpenScale` 开启 ZDR 后 Chat 不存正文；`50X AI`（谷 `$22.75`）承诺零留存；`Straitly` 默认开启 ZDR（`$5` 起充）；`Entrim` 欧盟默认内存 ZDR；**避开** `Chutes`（非 TEE）。 |
| **零成本体验 / 低频备用兜底** | **OrcaRouter Free** *(ZDR)* / **TokenRouter.com** *(1017/1214)*<br>或 **APInex** *(15 RPM)* / **SandBase** *(30 RPM)* / **Helve** | **`$0` / 体验额度** | `OrcaRouter Free`（10 RPM/50 RPD）；`TokenRouter.com` 两版均有免费 ID，[ZDR 须启用且不自动覆盖上游](https://www.tokenrouter.com/docs/global-dpa/)；`APInex` `15 RPM` / `SandBase` `30 RPM` 免绑卡；`Helve` 送 `$1`。 |

---

## 📊 统一口径：1B / 2B / 4B Tokens 预计费用

> **测算基准**：重度 Coding Agent 负载（`95% 输入 / 5% 输出`，`90% 缓存命中`）。每 **1B = `95M` 未命中输入 + `855M` 缓存读取 + `50M` 输出**。
> **图表说明**：`12-16` 复核固定 `1017`：百度千帆经 OpenRouter 再现 `72% off`（`$25.15/1B`），不同于 `12-14` 未折扣时的 `$88.23`。图表按未舍入的单价计算。

<p align="center">
  <img src="./assets/cost-chart.svg" alt="1B Tokens 重度 Agent 预计花费对比 (USD)" width="100%" />
</p>

| 平台 / 条件 | 1B 成本 | 2B 成本 | 4B 成本 | 相对官方高峰节省 | 备注 |
| :--- | ---: | ---: | ---: | :---: | :--- |
| 🔴 **OpenGateway Eco ≤256K** | **`$9.36`** | **`$18.73`** | **`$37.45`** | **-90.0%** | 常驻 90% off（64 并发）；`>256K` 按全单 2× 估算（`$18.73/1B`） |
| 🔴 **NagaAI** *(分项低价估算)* | **`$9.50`** | **`$19.00`** | **`$38.00`** | **-89.9%** | 不保证三项低价可在同一路由成交 |
| 🔴 **MartLLM** *(型号页最低挂价)* | **`$11.24`** | **`$22.47`** | **`$44.94`** | **-88.0%** | `12-15` 型号页快照，未计充值费；卖家可变 |
| 🆕 **SrotGateway** *(Fast · 卢比折算)* | **`$12.47`** | **`$24.94`** | **`$49.88`** | **-86.7%** | `₹50`（`~$0.54`）起充、验证送 `₹10`；端点为 `deepseek-v4.1-flash-fast`（非 `1017`） |
| 🔴 **LLMTR → Engy** | **`$13.98`** | **`$27.96`** | **`$55.92`** | **-85.1%** | 固定 `engy/deepseek-v4.1-flash-1017-engy` |
| **OpenScale 按量（滚动 1214）** | `$20.27` | `$40.53` | `$81.06` | -78.4% | 24h 恒定；不含银行卡充值费 |
| **OpenRouter · Sail Research** | `$23.81` | `$47.61` | `$95.23` | -74.6% | `12-16` 两条标准路由同价，未计充值费 |
| **OpenRouter · 百度千帆** | `$25.15` | `$50.30` | `$100.59` | -73.1% | [12-16 路由表](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)，未计充值费，非 ZDR |
| **Command MOAT 全错峰** *(含 `$10` 月费)* | `$28.73` | `$47.45` | `$84.90` | -69.3% | 若 `$60/年` 摊销为 `$5/月`，每档减 `$5` |
| 🔴 **OpenScale Unlimited Lite** | `$29.00` | `$29.00` | **`$29.00`** | **-69.0%** *(4B时-92.3%)* | 续费月对自家按量约 **1.43B**、对 `Eco ≤256K` 约 **3.10B** 打平；仅比成本，版本不同 |
| **DeepSeek 官方国际站（高峰 USD）** | `$93.63` | `$187.26` | `$374.52` | 基准线 | 官方错峰 USD 为 `$46.82` / `$93.63` / `$187.26` |

> **补充对照：Sail Research 直连，不计入上榜节点。** 同一固定 `deepseek-ai/DeepSeek-V4.1-Flash-1017`，[官方单价](https://docs.sailresearch.com/pricing)如下（未命中输入 / 缓存读取 / 输出，USD/M）：
>
> - ASAP `$0.09/$0.006/$0.30` → `$28.68/1B`；Balanced `$0.07/$0.005/$0.22` → `$21.93/1B`；Flex `$0.05/$0.004/$0.15` → `$15.67/1B`，未计可能适用的区域加价。
> - [档位区别](https://docs.sailresearch.com/service-tiers)：未预留容量时，Balanced 首轮最多排队 5 分钟；Flex 仅后台、非流式，首轮最多 1 小时。Flex 更低的表价不能当作实时交互同档成本。
> - [数据政策](https://docs.sailresearch.com/security#data-processing)：Sail 声明直连普通推理正文默认 ZDR；不含 Files API、Sailbox 状态和检查点、安全与审计记录。不要外推到 Batch 或 OpenRouter 路由。

---

## 💰 核心价格总表（USD 节点分级榜 · Top 10 + 完整折叠）

> 价格单位：**USD / 1M tokens**（按 `未命中输入 / 缓存读取 / 输出` 排列）。`1B 成本` 统一按 `95M × 输入 + 855M × 缓存 + 50M × 输出` 计算（OpenRouter 充值费不纳入表价；[官方说明](https://openrouter.ai/blog/simplifying-our-platform-fee/)非加密货币充值为 5.5%、最低 `$0.80`，不是逐次推理加价）。
>
> [!NOTE]
> **DS 版本状态标签**（同步 [MIGRATION_1214.md](./MIGRATION_1214.md)）：`📌 仅1017`（官网/节点仍锁定 `1017`） · `✅ 1017+1214`（平台已上线独立 `1214` 且保留 `1017`，不表示列出的每家上游都已升级） · `🔄 已切1214`（默认别名或全档位已切 `1214`） · `❓ 未知`（未见 `1214` 公开声明或未验证）

### Tier 1 · 超低价主力区（1B 成本 `< $21`，按最低挂价约省 96%）

| 平台 / 路由节点 | 未命中输入 | 缓存读取 | 输出 | 1B 成本 | 时段 / 版本 / 费用规则 | ZDR 与数据处理状态 |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| 🆕 **UnoRouter · 1017（动态按量）** | `$0.010` | `$0.0002` | `$0.050` | **`$3.62`** | `✅ 1017+1214` · `12-16` [1017 供应组](https://unorouter.com/en/models/deepseek/deepseek-v4.1-flash-1017)：同档输入和输出下，两组缓存读 `$0.0002/M`，另一组 `$0.0003/M` 对应 `$3.71/1B`；不保证成交。 | ❌ 不按 ZDR 使用；型号页提示上游可留存或自用输入 |
| 🔴 **OpenGateway · Flash Eco** *(≤256K)* | **`$0.030`** | **`$0.0006`** | **`$0.120`** | **`$9.36`** | `📌 仅1017` · **`12-14` 确认**：`90% off` 常驻，零月费，64 并发；官网明确 `Context over 256K is billed at 2×`（`>256K` 为 `$18.73/1B`） | 🇰🇷 Sionic 自托管（韩国），称不保存请求/响应正文、不训练，保留运营元数据 |
| 🔴 **relay.fast** *(动态起价)* | `$0.030+` | `$0.0006+` | `$0.120+` | **`$9.36`** *(下限)* | `❓ 未知` · 三项均为平台起价，不保证同一可用路由可同时获得，实际随请求来源波动 | ⚠️ 本轮未核实端到端 ZDR |
| 🔴 **NagaAI** *(分项低价)* | `$0.0225` | `$0.0013` | `$0.125` | **`$9.50`** | `✅ 1017+1214` · `12-16` [1017 型号页](https://naga.ac/models/deepseek/deepseek-v4.1-flash-1017)：分项最低价相加，三项不一定同路由；输入 / 缓存 / 输出各自高至 `$0.104` / `$0.104` / `$0.348`，不代表同路由实价。 | ⚠️ 本轮未核实端到端 ZDR |
| 🔴 **MartLLM** *(多卖家实时竞价)* | `$0.036` | `$0.00072` | `$0.144` | **`$11.24`** | `✅ 1017+1214` · `12-16 10:13 UTC+8` [1017 型号页](https://martllm.com/models/deepseek/deepseek-v4.1-flash-1017)：`12-15` 最低挂价，市场页和卖家报价可不同，未计充值费；不保证成交。 | ⚠️ **端到端 ZDR 未保证**（称传输加密且不训练，但下游卖家路由不透明，涉密源码慎用） |
| 🆕 **SrotGateway** *(Fast · 卢比折算)* | `~$0.0183` *(₹1.70)* | `~$0.0022` *(₹0.20)* | `~$0.177` *(₹16.50)* | **`$12.47`** | `❓ 未知` · **`12-07` 新增**：原生 INR 计价（`₹93≈$1`），`₹50`（`~$0.54`）起充、验证送 `₹10`；默认 `60 RPM / 10 并发`；**注：端点为 `deepseek-v4.1-flash-fast`，非固定 `1017` 标识** | ⚠️ 称不保存 Prompt/Response 正文（仅留用量元数据），端到端 ZDR 未独立审计 |
| 🔴 **LLMTR → Engy** | `$0.030` | `$0.006` | `$0.120` | **`$13.98`** | `📌 仅1017` · **必须显式指定 `engy/deepseek-v4.1-flash-1017-engy`**；坑：LLMTR 默认路由 `deepseek/deepseek-v4.1-flash-1017` 为 `$0.20/$0.006/$0.60`（贵近 4 倍） | ⚠️ 不能假定直连 Engy 的 ZDR 会由 LLMTR 透传，需分别确认 |
| 🆕 **UplinkSwitch** *(`1017` · 2× 月包)* | `$0.0582` | `$0.00116*–$0.0058*` | `$0.1746` | **`$15.25*–$19.22*`** | `📌 仅1017` · **`12-13` 新增**：[官网](https://uplinkswitch.ai) `$3` 起充（30 天锁价）；叠加 `$10→$20` 等 **2× 月包**等效 **`~$7.63*–$9.61*/1B`**；拒答/无效 JSON 自动退款（上限 `$5/天`） | ⚠️ 声明不存正文，但开启 Replay / 24h 缓存或触发 Cloudflare 合规检测除外 |
| 🆕 **OpenRouter · Relace** | `$0.080` | `$0.006` | **`$0.100`** | **`$17.73`** *(未计充值费)* | **`12-13` 复核**：[OR 1017 路由](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)标准节点（非 Relace Prime），锁定 `1017`，`211 tok/s`，`99.86%` 在线率 | ⚠️ 节点 ZDR 待确认 |
| **DeepRelay.ai** *(按量：错峰 / 高峰)* | `$0.060` / `$0.120` | **`$0.0012`** / **`$0.0024`** | `$0.240` / `$0.480` | **`$18.73`** / `$37.45` | **`2026-12-08` 官网实查**：按量缓存读取按缓存价计费；高峰为 UTC 01–04、06–10 点周一至周五；包月额度见订阅包行 | ⚠️ **端到端 ZDR 未核实**（高峰易拥堵） |

<details>
<summary><b>📂 展开 Tier 1 其余 7 个节点（第 11–17 名）</b></summary>

| 平台 / 路由节点 | 未命中输入 | 缓存读取 | 输出 | 1B 成本 | 时段 / 版本 / 费用规则 | ZDR 与数据处理状态 |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **OpenRouter · Ambient** | `$0.045` | `$0.0025` | `$0.250` | `$18.91` *(+5.5% OR费)* | 独立 `1017` 条目；适合重输入、较短输出场景 | ⚠️ 节点 ZDR 状态待确认 |
| **OpenRouter · Tenstorrent** | `$0.051` | `$0.0021` | `$0.25` | **`$19.14`** *(+5.5% OR费)* | `✅ 1017+1214` · `12-10` 1017 专精硬件节点 | ⚠️ 具体节点待确认 |
| 🆕 **AIHubMix** *(`aihubmix.com` · 1017 4 折)* | `$0.062` | `$0.00124*` | `$0.248` | **`$19.35*`** | `✅ 1017+1214` · **`12-15` 新增**：`1017` 限时 4 折（原 `$0.155/$0.62`）；缓存读未单独列示暂按 2% 估算；`1214` 为 `$0.1617/$0.6468` | ⚠️ ZDR 与充值手续费待核 |
| **OpenRouter · Cohere** | `$0.045` | `$0.0025` | `$0.27` | **`$19.91`** *(+5.5% OR费)* | `✅ 1017+1214` · 12-10 官网路由快照；调用前复核分档、价格及回退 | ⚠️ 具体路由 ZDR 待核 |
| 🔴 **OpenScale · Flash Standard** | `$0.060` | `$0.003` | `$0.240` | **`$20.27`** | `🔄 已切1214` · [滚动 ID](https://openscale.so/models/deepseek-v4.1-flash) `deepseek/deepseek-v4.1-flash`；旧 `0910` / `1017` 均转接。`:fast` 独立计价，见[迁移表](./MIGRATION_1214.md) | ✅ 可启用 `Private + ZDR`；默认 `Private` 的新适用账户调用正文加密保存 30 天，详见避坑说明 |
| 🆕 **OpenRouter · ModelRun (Modular)** | `$0.060` | `$0.001` | `$0.280` | **`$20.56`** *(未计充值费)* | `✅ 1017+1214` · `12-16` [OR 1017](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)：标准路由，非 Batch。 | ⚠️ [供应商目录](https://openrouter.ai/providers)标零留存；按需强制 `provider.zdr: true` |
| 🔴 **OpenScale · Unlimited Lite** | 包月 | 包月 | 包月 | **`$29.00 / 月`** | `🔄 已切1214` · [首周 `$6`，之后 `$29/月`](https://openscale.so/unlimited)；个人自用、最多 2 个 Agent 同时运行，无 token / 5h / 周限额；只含 Standard，Fast 需按量 Key 另付 | ✅ 同 OpenScale；严格 ZDR 需保持两项存储例外关闭 |

</details>

### Tier 2 · 中档性价比 / 分时调度 / 特色路由（1B 成本 `$21 ~ $75`）

| 平台 / 路由节点 | 未命中输入 | 缓存读取 | 输出 | 1B 成本 | 时段 / 版本 / 费用规则 | ZDR 与数据处理状态 |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| 🆕 **AI/ML API** *(`aimlapi.com` · 1017)* | `$0.0675` | `$0.00135` | `$0.270` | **`$21.07`** | `✅ 1017+1214` · **`12-14` 新增**：`deepseek/deepseek-v4.1-flash`（标明 `1017`），卡 `$20`/币 `$15` 起充；已同步上线 `1214` | ⚠️ 标准版依 GDPR/PDPL，去审查版明确 ZDR |
| **OpenRouter · DeepInfra Flex** | `$0.0784` | `$0.002352` | `$0.2352` | `$21.22` *(+5.5% OR费)* | `✅ 1017+1214` · 页面显示 `51% off` Flex 弹性档（需 `service_tier=flex`）；标准价 `$0.098 / $0.00294 / $0.294` | ⚠️ 具体节点政策待确认 |
| **OpenRouter · Pearl Research** | `$0.050` | `$0.003` | `$0.300` | `$22.32` *(+5.5% OR费)* | `✅ 1017+1214` · `1017` 节点；低输入、中等输出 | ⚠️ 具体节点待确认 |
| **50X AI** *(`50x.energy` · 谷 / 峰)* | `$0.076` / `$0.152` | **`$0.0015`** | `$0.285` / `$0.570` | **`$22.75`** / `$44.22` | `📌 仅1017` · **`12-14` 调价**：自服务拆出谷/峰并公布精确缓存读 `$0.0015`（不再 `*` 估算），较原 `$15.42*` 上调 | ✅ **明确承诺 ZDR**（不训练、不保留 Prompt 与日志） |
| 🆕 **RouterPlus · 50X** | `$0.076` | `$0.0015` | `$0.285` | **`$22.75`** | `✅ 1017+1214` · [1017 路由表](https://routerplus.com/models/deepseek/deepseek-v4.1-flash-1017/)：用 `provider.only` 锁定 50X；默认首选 Nebius，非此价 | ⚠️ 50X 标不留提示词；[非专属端点](https://app.routerplus.com/docs/data-policy)默认加密记录请求与响应最长 30 天，组织可退出 |
| **Engy 直连** | `$0.060` | `$0.006` | `$0.240` | `$22.83` | `📌 仅1017` · 以 `11-30` 官网价格页为准（旧快照曾更低） | ✅ 网关称不存正文；支持 `provider.zdr: true` |
| **Token Harbor** *(错峰 / 其他)* | `$0.075` / `$0.150` | `$0.0015` / `$0.003` | `$0.300` / `$0.600` | `$23.41` / `$46.82` | 错峰为**北京时间 22:00–次日 08:00**；页面最大输出 `128K` | ⚠️ 待确认 |
| **OpenRouter · Fireworks Spot Flex** | `$0.075` | `$0.0015` | `$0.3` | **`$23.41`** *(+5.5% OR费)* | 需 service_tier=flex；与 Fireworks 直连独立，未计 OpenRouter 充值费 | ⚠️ 具体路由 ZDR 待核 |
| 🆕 **OpenRouter · StepFun** | `$0.075` | `$0.0015` | `$0.300` | **`$23.41`** *(未计充值费)* | [12-12 路由表](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)：`75% off`，截止时间未公布 | ⚠️ 节点 ZDR 待确认 |
| **TokenRouter.com** *([1017 付费](https://www.tokenrouter.com/models/deepseek/deepseek-v4.1-flash-1017/))* | `$0.075` | `$0.0015*` | `$0.300` | **`$23.41*`** | `✅ 1017+1214` · `12-17` 缓存读按输入价 2% 估算，若按全价为 `$86.25/1B`；[1214 付费](https://www.tokenrouter.com/models/deepseek/deepseek-v4.1-flash-1214/) 另报 `$0.15/$0.60` | ⚠️ [ZDR 须启用，上游另核](https://www.tokenrouter.com/docs/global-dpa/) |

<details>
<summary><b>📂 展开 Tier 2 其余 67 个节点（第 11–77 名）</b></summary>

| 平台 / 路由节点 | 未命中输入 | 缓存读取 | 输出 | 1B 成本 | 时段 / 版本 / 费用规则 | ZDR 与数据处理状态 |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| 🔴 **OpenRouter · Sail Research** | `$0.090` | `$0.0003` | `$0.300` | **`$23.81`** *(未计充值费)* | `✅ 1017+1214` · `12-16` [OR 1017](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)：两条同名标准报价；缓存读已降，输入和输出上调。 | ⚠️ 节点 ZDR 待确认 |
| 🆕 **Vercel AI Gateway · Pareto Inference** | `$0.080` | `$0.0015` | `$0.300` | **`$23.88`** | **`12-13` 新增**：[Vercel 1017 路由](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1017)；须用付费额度 | ⚠️ ZDR 依上游条款 |
| **OpenRouter · Cloudflare** | `$0.075` | `$0.003` | `$0.3` | **`$24.69`** *(+5.5% OR费)* | OpenRouter 路由，不继承 Cloudflare 直连 ZDR | ⚠️ 具体路由 ZDR 待核 |
| **OpenRouter · 百度千帆** | `$0.0798` | `$0.00171` | `$0.3221` | **`$25.15`** *(未计充值费)* | `✅ 1017+1214` · `12-16` [OR 1017](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)：页面标 72% off，按分项折后价计算；12-14 的 `$88.23/1B` 为历史快照。 | ❌ 非 ZDR（留存日志） |
| 🆕 **Vercel AI Gateway · DeepInfra (51% off)** | `$0.100` | `$0.0029` | `$0.290` | **`$26.48`** | **`12-13` 新增**：锁定 `1017`（fp8），不支持免费额度 | ⚠️ ZDR 依上游条款 |
| 🆕 **OpenRouter · DeepInfra (51% off 标准)** | `$0.098` | `$0.00294` | `$0.294` | **`$26.52`** *(未计充值费)* | **`12-14` 新增**：锁定 `1017`（`0.50s` / `127 tok/s` / `100%`） | ⚠️ 节点 ZDR 待核 |
| **Straitly** | `$0.090` | `$0.0018` | `$0.360` | `$28.09` | `📌 仅1017` · 官网列出 `1017`，24h 恒定低价（`$5` 起充、零月费，兼容 OpenAI/Anthropic） | ✅ **默认开启 ZDR**（不存储、不训练 Prompt 与输出） |
| **Infron.ai** *(原 OneRouter · 折扣池)* | `$0.120–$0.135` | `$0.0024–$0.0027` | `$0.300–$0.540` | **`$28.45`** *(下限)* | 标准均价 `~$0.16/$0.01/$0.67`；0 推理加价但充值收 **`5% + $0.35`**（BYOK 免费） | ✅ 支持 `provider.zdr: true` + **TEE 机密计算** + 欧美节点锁定（SOC 2 进行中） |
| 🆕 **Vercel AI Gateway · Sail Research** | `$0.090` | `$0.006` | `$0.300` | **`$28.68`** | **`12-13` 新增**：锁定 `1017`，与 Sail 直连 ASAP 档同价 | ❌ 网关页标示 ZDR: No |
| **Command MOAT** *(错峰 / 高峰)* | `$0.060` / `$0.120` | `$0.0012` / `$0.0024*` | `$0.240` / `$0.480` | `$28.73` / `$47.45` *(含$10会费)* | [1214 型号页](https://commandcode.ai/models/deepseek-v4-1-flash-1214)同用 `Flash latest` 别名，非锁版；月付 `$10`（年付 `$60` 折 `$5/月`）；高峰为**工作日 BJT 09:00–12:00 & 14:00–18:00** | ✅ 支持 `CMD_ZDR=1` 或 `x-cmd-zdr: 1` 强制（无上游即报错不回退） |
| **Vercel AI Gateway · Relace** | `$0.080` | `$0.006` | `$0.330` | **`$29.23`** | [Vercel 1017](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1017)：缓存读本次显示 `$0.006/M`，早间 `$0.002/M` 为另一时点；不适用 `$5` 赠额 | ⚠️ ZDR 依上游条款 |
| 🆕 **CoralBricks (`value`)** | `$0.010` | `$0*` | `$0.570` | **`$29.45*`** | `🔄 已切1214` *(全档位)* · **`12-13` 新增**：[CoralBricks](https://www.coralbricks.ai) FP4 量化（`300+ tok/s`，1M 上下文）；**`12-14` 上线 `$9.99/月` 无限订阅**；缓存读未披露暂按 `0` 计 | ⚠️ 量化精度可能低于原版；ZDR 未独立审计 |
| 🆕 **Vercel AI Gateway · Boundless** | `$0.100` | `$0.0019` | `$0.390` | **`≈$30.62`** | `✅ 1017+1214` · `12-16` [Vercel 1017](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1017)：按网关显示精度估算；1214 另列，均无免费额度。 | ❌ 网关页标示 ZDR: No |
| 🆕 **Doubleword 直连** *(`1017` · Batch/Async/RT)* | `$0.080` / `$0.120` / `$0.150` | `$0.010` | `$0.300` / `$0.480` / `$0.600` | **`$31.15`** / `$43.95` / `$52.80` | `📌 仅1017` · **`12-14` 新增**：`api.doubleword.ai/v1` 直连 `1017`（Batch 24h / Async / Realtime），均低于 OR 路由 `$81.15` | ⚠️ 需查看直连平台隐私条款 |
| **OpenRouter · StreamLake** | `$0.105` | `$0.0021` | `$0.420` | **`$32.77`** *(未计充值费)* | [OR 1017](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)：65% off；仅允许临时供应商时可用。12-12 的 75% off 为历史报价 | ⚠️ Provisional，安全审核未完成 |
| 🆕 **OpenRouter · PrimaLabs** | `$0.105` | `$0.0021` | `$0.420` | **`$32.77`** *(未计充值费)* | [OR 1017 路由](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)：30% off，截止日未公布 | ⚠️ 具体路由 ZDR 待核 |
| 🆕 **OpenRouter · Morph (`1017`)** | `$0.059` | `$0.005` | `$0.520` | **`$35.88`** *(未计充值费)* | **`12-14` 新增**：锁定 `1017`（`0.43s` / `129 tok/s` / `100%`） | ⚠️ 节点 ZDR 待核 |
| 🆕 **Vercel AI Gateway · Morph (fp8)** | `$0.060` | `$0.005` | `$0.520` | **`≈$35.98`** | `✅ 1017+1214` · `12-16` [Vercel 1017](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1017)：FP8，按网关显示精度估算，非 Morph 直连。 | ⚠️ ZDR 不继承企业协议 |
| 🆕 **Inference.net** *(`1017` · 直连)* | `$0.070` | `$0.006` | `$0.500` | **`$36.78`** | `✅ 1017+1214` · `12-16` [1017 直连](https://inference.net/models/deepseek-v4-1-flash-1017/)：直连 1017；新账户默认正文 ZDR。1214 的缓存读为 `$0.007/M`。 | ✅ [新账户默认 ZDR](https://inference.net/zero-data-retention/)，旧账户及网关另查 |
| **OpenRouter · inference.net** | `$0.070` | `$0.006` | `$0.500` | **`$36.78`** *(未计充值费)* | `✅ 1017+1214` · `12-16` [OR 1017](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)：两条同价记录，非直连，1214 的缓存读为 `$0.007/M`。 | ⚠️ 节点 ZDR 待核 |
| 🆕 **OpenRouter · Wafer (第 2 节点)** | `$0.066` | `$0.0065` | `$0.500` | **`$36.83`** *(未计充值费)* | **`12-14` 新增**：锁定 `1017`（`0.73s` / `175 tok/s` / `100%`） | ⚠️ 节点 ZDR 待核 |
| **OpenRouter · Wafer** | `$0.036` | `$0.010` | `$0.500` | `$36.97` *(+5.5% OR费)* | **极端非对称**：输入极低，但缓存与输出极高，仅限低缓存纯阅读/分类 | ⚠️ 待确认 |
| 🆕 **OpenRouter · Reka AI** | `$0.100` | `$0.003` | `$0.500` | **`$37.07`** *(未计充值费)* | **`12-14` 新增**：锁定 `1017`（`0.63s` / `115 tok/s` / `100%`） | ⚠️ 节点 ZDR 待核 |
| 🆕 **CLF AI Gateway** | `$0.120` | `$0.002` | `$0.480` | **`$37.11`** | **`12-13` 新增**：[LiteLLM 目录](https://models.litellm.ai/models/deepseek-v4.1-flash)；模型名 `clf_ai_gateway/deepseek-v4.1-flash`（非显式 `1017` 后缀） | ⚠️ ZDR 待核 |
| 🆕 **OpenCode Zen** *(非 `1017`)* | `$0.120` | `$0.0024` | `$0.480` | **`$37.45`** | **`12-14` 新增**：Bifrost 目录 `deepseek-v4.1-flash`（非锁定 `1017`） | ⚠️ ZDR 待核 |
| 🆕 **OpenRouter · River** | `$0.120` | `$0.0024` | `$0.480` | **`$37.45`** *(未计充值费)* | [OR 1017 路由](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)：`1017` 标准路由（另有非 `1017` 同价路由），与 OpenCode Console 同价 | ⚠️ 具体路由 ZDR 待核 |
| **OpenCode Console · Flash 1214 (60% off)** | `$0.12` | `$0.0024` | `$0.48` | **`$37.45`** | `🔄 已切1214` · [普通按量](https://opencode.ai/docs/console/models/#pricing)常规价 `$0.30 / $0.006 / $1.20`；充值另计 `4.6% + $0.31`，不算 Go 订阅 | ⚠️ 具体路由 ZDR 待核 |
| 🆕 **OpenRouter · Relace Prime** | `$0.020` | `$0.015` | `$0.500` | **`$39.73`** *(未计充值费)* | `✅ 1017+1214` · [OR 1017 路由](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)：非 Relace 标准档；输入便宜，但缓存读和输出更贵 | ⚠️ 具体路由 ZDR 待核 |
| 🆕 **TeamoRouter** *(错峰 / 高峰 85 折)* | `$0.1275` / `$0.255` | `$0.00255` / `$0.0051` | `$0.510` / `$1.020` | **`$39.79`** / `$79.59` | `✅ 1017+1214` · **`12-15` 新增**：全时段官方价 85 折，支持 OpenAI/Anthropic 双协议；`$5` 起充（另含 `:free` 轻量档） | ⚠️ 页面标注 `No training`，端到端 ZDR 审计待核 |
| **BoostRail** *(`1017`)* | `$0.1089` | `$0.00285` | `$0.578` | **`$41.68`** | **`12-13` 涨价 +42.1%**（输出由 `$0.3266` 涨至 `$0.578`，缓存略降）；[BoostRail Catalog](https://www.boostrail.com/models/) 按量无订阅 | ⚠️ 待确认 |
| **FlexAI** *(Token Factory)* | `$0.080` | `$0.0053` | `$0.605` | `$42.38` | Serverless Tier 共享推理节点 | ⚠️ 需查看平台隐私条款 |
| **Nous Portal** *(标准回调 / Batch / TEE)* | `$0.140` | `$0.0027*` | `$0.540` | **`$42.61*`** | `✅ 1017+1214` · [12-17 目录](https://portal.nousresearch.com/models)：本行测算 `1017`；`1214` 独立报价 `$0.03/$0.46`，不套用旧版缓存估值 | ⚠️ 标准模式端到端 ZDR 未核实；另提供 TEE 模式 |
| 🆕 **NanoGPT · 1017 Auto (ZDR)** | `$0.100` | `$0.0042` | `$0.600` | **`$43.09`** | `✅ 1017+1214` · [官方型号表](https://nano-gpt.com/models/text/deepseek/deepseek-v4.1-flash-1017)指定 Auto (ZDR) 方案，非 Pro 会员额度折算 | ⚠️ [供应商声明型 ZDR](https://nano-gpt.com/support)，无合规路由时拒绝；不代表独立审计或覆盖媒体及状态功能 |
| 🆕 **OpenRouter · CoreWeave（非 `1017`）** | `$0.130` | `$0.002` | `$0.590` | **`$43.56`** *(+5.5% OR费)* | **`12-13` 新增**：OR 非锁定路由（`236 tok/s`） | ⚠️ 节点 ZDR 待核 |
| 🆕 **Weights & Biases** *(非 `1017`)* | `$0.130` | `$0.002` | `$0.590` | **`$43.56`** | **`12-13` 新增**：`wandb/deepseek-ai/DeepSeek-V4.1-Flash`（其 `1017` 快照为 `$0.30/$0.006/$1.20`，`$93.63`） | ⚠️ 依 W&B 条款 |
| 🆕 **ResetData** *(非 `1017`)* | `$0.1446` | `$0.002905` | `$0.5784` | **`$45.14`** | **`12-13` 新增**：LiteLLM 目录 `resetdata/deepseek/deepseek-v4.1-flash` | ⚠️ ZDR 待核 |
| 🆕 **Sarvam** *(`sarvam/deepseekv4.1-flash-1017`)* | `$0.1489` | `$0.00266` | `$0.5851` | **`$45.67`** | **`12-13` 新增**：[LiteLLM 目录](https://models.litellm.ai/models/deepseekv4.1-flash)；锁定 `1017`，1M 上下文 | ⚠️ ZDR 待核 |
| 🆕 **Vercel AI Gateway · Novita (51% off)** | `$0.150` | `$0.0029` | `$0.590` | **`$46.23`** | **`12-13` 新增**：锁定 `1017`（fp8），不支持免费额度 | ⚠️ ZDR 依上游条款 |
| **OpenRouter · Pareto Inference** | `$0.150` | `$0.003` | `$0.600` | **`$46.82`** *(未计充值费)* | `✅ 1017+1214` · `12-16` [OR 1017](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)：标准路由显示价，不等于全天实扣。 | ⚠️ 具体节点待确认 |
| **OpenGateway · UltraFast** *(-50% / -30% 分时)* | `$0.150` / `$0.210` | `$0.003` / `$0.0042` | `$0.600` / `$0.840` | **`$46.82`** / `$65.54` | `✅ 1017+1214` *(UltraFast 已切 `1214`)* · **`12-13` 调价纠偏**：常规 **`-30%`**（`$65.54`），`19:00 KST` 后 **`-50%`**（`$46.82`）；**`>256K` 时输入、缓存、输出三项全 2×**（`-50%` 达 `$93.63`，`-30%` 达 `$131.08`） | 🇰🇷 自托管政策同 Eco |
| 🆕 **OpenRouter · Fireworks Flex** | `$0.150` | `$0.003` | `$0.600` | **`$46.82`** *(未计充值费)* | [OR 1017](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)：用 `service_tier` 选 Flex，区别于 Fireworks Spot Flex（`$23.41/1B`） | ⚠️ 节点 ZDR 待核 |
| 🆕 **APIMaster** *(`apimaster.ai` · $1起充)* | `$0.1575` | `$0.003*` | `$0.630` | **`$49.03*`** | **`12-12` 新增**：`deepseek-flash` 无月费 `$1` 起充（卡/PayPal/USDT/epay）；另含 MiniMax M4 4.5 折 | ⚠️ 隐私政策称不长期留存正文、不训练，端到端 ZDR 未独立审计 |
| 🆕 **Vercel AI Gateway · Inference.net** | `$0.090` | `$0.007` | `$0.700` | **`≈$49.54`** | `✅ 1017+1214` · `12-16` [Vercel 1017](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1017)：262K 上下文、131K 输出，非直连，不适用 `$5` 赠额。 | ❌ 页面标示非 ZDR |
| 🆕 **OpenRouter · Particle AI (标准)** | `$0.050` | `$0.003` | `$0.900` | **`$52.32`** *(未计充值费)* | `✅ 1017+1214` · `12-16` [OR 1017](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)：标准路由两条同价，非 Flex。 | ⚠️ 节点 ZDR 待核 |
| 🆕 **Vercel AI Gateway · Particle.AI** | `$0.050` | `$0.003` | `$0.900` | **`$52.32`** | **`12-13` 新增**：锁定 `1017`，低输入高输出 | ⚠️ ZDR 依上游条款 |
| 🆕 **Vercel AI Gateway · RightNow AI** | `$0.150` | `$0.010` | `$0.600` | **`$52.80`** | **`12-13` 新增**：锁定 `1017`，不支持免费额度 | ⚠️ ZDR 依上游条款 |
| 🆕 **Runware 直连** *(`runware.ai` · 全天恒定)* | `$0.150` | `$0.010` | `$0.600` | **`$52.80`** | `✅ 1017+1214` · **`12-15` 新增**：`deepseek:v4.1@flash-1017/1214` 无峰谷翻倍，远低于经 Vercel 路由（`$84.45`）；企业邮箱新客送 `$2` | ✅ **企业组织级支持 ZDR**（个人账户留存待核） |
| 🆕 **SCX.ai** *(非 `1017`)* | `$0.150` | `$0.010` | `$0.600` | **`$52.80`** | `❓ 未知` · **`12-13` 新增**：LiteLLM 目录 `scx-ai/DeepSeek-V4.1-flash` | ⚠️ ZDR 待核 |
| 🆕 **OpenRouter · Venice (25% off)** | `$0.165` | `$0.0045` | `$0.6675` | **`$52.90`** *(未计充值费)* | `✅ 1017+1214` · `12-16` [OR 1017](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)：25% off，按分项折后显示价。 | ⚠️ OR 路由 ZDR 待核 |
| 🆕 **HIPS · Certified** | `$0.098` | `$0.0112` | `$0.700` | **`$53.89`** | [12-13 目录](https://hips.com/inference/models/deepseek/pricing)：`deepseek-v4.1-flash-1017` 按量，**仅受邀团队**，无 Batch | ⚠️ [平台声明](https://hips.com/inference/security)普通推理正文不写日志、不训练；计量元数据与主动保存内容另计 |
| **OpenRouter · Alibaba Cloud Int.** | `$0.180` | `$0.0036` | `$0.720` | **`$56.18`** *(未计充值费)* | `✅ 1017+1214` · `12-16` [OR 1017](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)：页面显示价，非全天固定价或百炼直连。 | ⚠️ 节点 ZDR 待核 |
| 🆕 **GMI Cloud** *(`1017`)* | `$0.180` | `$0.0036` | `$0.720` | **`$56.18`** | **`12-13` 新增**：`gmi/deepseek-ai/deepseek-v4.1-flash-1017`（锁定 `1017`），另提供 GPU 试用金 | ⚠️ ZDR 待核 |
| **Morph** *(`morph-dsv41flash-1017`)* | `$0.120` | `$0.008` | `$0.800` | `$58.24` | `📌 仅1017` · 固定 `1017` 变体端点；另有 **Morph Ultra `$200/月`** 及 **Fast Apply**（`10.5K tok/s` 代码合并） | ⚠️ [直连 API 留存政策](https://www.morphllm.com/zdr)：普通免费/付费请求正文最长 30 天、不用于训练；仅企业签署附录方可启用 ZDR，元数据和政策第 4 节例外另计 |
| 🆕 **OpenRouter · Makora** | `$0.150` | `$0.006` | `$0.800` | **`$59.38`** *(未计充值费)* | **`12-14` 新增**：锁定 `1017`（`0.95s` / `125 tok/s` / `94.49%`） | ⚠️ 节点 ZDR 待核 |
| 🆕 **OpenRouter · Prime Intellect** | `$0.194` | `$0.007` | `$0.700` | **`$59.42`** *(未计充值费)* | **`12-14` 新增**：锁定 `1017`（`0.27s` / `234 tok/s` / `100%`） | ⚠️ 节点 ZDR 待核 |
| 🆕 **OpenRouter · Ionstream** | `$0.210` | `$0.0105` | `$0.620` | **`$59.93`** *(未计充值费)* | **`12-14` 新增**：锁定 `1017`（`0.49s` / `239 tok/s` / `100%`） | ⚠️ 节点 ZDR 待核 |
| 🆕 **OpenRouter · DigitalOcean** | `$0.195` | `$0.0039` | `$0.780` | **`$60.86`** *(未计充值费)* | **`12-14` 新增**：锁定 `1017`（`0.76s` / `176 tok/s` / `100%`） | ⚠️ 节点 ZDR 待核 |
| 🆕 **OpenRouter · Inceptron** | `$0.175` | `$0.006` | `$0.800` | **`$61.76`** *(未计充值费)* | `✅ 1017+1214` · `12-16` [OR 1017](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)：标准路由，非供应商直连。 | ⚠️ 节点 ZDR 待核 |
| 🆕 **SlashModel** *(`slashmodel.com` · 试用金)* | `$0.199` | `$0.004*` | `$0.793` | **`$61.98*`** | **`12-12` 更新**：`deepseek-v4.1-flash`（1.05M 窗口），新客送**免费试用金**；`$10` 起充无月费，OpenAI/Anthropic 双协议故障切换；缓存价*估算 | ⚠️ 多渠道聚合路由，ZDR 依运行时具体上游通道而定 |
| 🆕 **Together AI · 1017 Spot** | `$0.200` | `$0.004` | `$0.800` | **`$62.42`** | [官方目录](https://docs.together.ai/docs/serverless/models)：`deepseek-ai/DeepSeek-V4.1-Flash-1017-spot`，NVFP4，1M 上下文 | ⚠️ [新组织推理默认 ZDR](https://docs.together.ai/docs/zero-data-retention)，须核对组织设置 |
| 🆕 **LLM Gateway · Sciforium** *(`1017`)* | `$0.200` | `$0.004` | `$0.800` | **`$62.42`** | **`12-14` 新增**：`api.llmgateway.io/v1`；另上线 **DevPass** 2× 月包（`Lite $29→$58` / `Pro $79→$158` / `Max $179→$358`） | ✅ 声明不训练、不留存正文 |
| 🆕 **OpenRouter · Together Spot** | `$0.200` | `$0.004` | `$0.800` | **`$62.42`** *(未计充值费)* | [OR 1017 路由](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)：`Provisional`，需隐私设置允许；与直连分账 | ⚠️ 具体路由 ZDR 待核 |
| 🆕 **Entrim** *(`entrim.ai` · 欧盟自建)* | `$0.200` | `$0.005` | `$0.800` | **`$63.28`** | `📌 仅1017` · **`12-07` 新增**：欧盟斯洛文尼亚自有硬件直营 `1017`（1M 窗口）；Batch/折扣档低至 `$0.138/$0.552`（`1B≈$44.99*`） | ✅ **默认内存 ZDR + 欧盟 GDPR / 可签 DPA**（不存储、不训练） |
| 🆕 **BazaarLink** *(`bazaarlink.ai` · 东京/ZDR)* | `$0.200` | `$0.030` | `$0.400` | **`$64.65`** | `📌 仅1017` · **`12-12` 更新**：付费 Flash（另含 `0731free` 免绑卡免费层及 `1017-abliterated`）；支持卡/PayPal/加密货币 | ✅ **支持 `ZDR Key Mode`** + 东京等区域节点避开大陆中转；普通成功请求不存正文 |
| 🆕 **OpenRouter · Crusoe (27% off)** | `$0.2117` | `$0.00511` | `$0.876` | **`$68.28`** *(未计充值费)* | **`12-14` 新增**：锁定 `1017`（`0.68s` / `186 tok/s` / `99.97%`） | ⚠️ 节点 ZDR 待核 |
| 🆕 **OpenRouter · Featherless** | `$0.225` | `$0.006` | `$0.900` | **`$71.51`** *(未计充值费)* | **`12-14` 新增**：锁定 `1017`（`1.44s` / `72 tok/s` / `98.22%`） | ⚠️ 节点 ZDR 待核 |
| **Chutes** | `$0.195` | `$0.020` | `$0.780` | `$74.63` | 具体 `1017` 模型详情页报价 | ❌ 该 `1017` 节点明确标示**不是 TEE** |

</details>

### Tier 3 · 官方基准与海外一线标准牌价对照组

| 平台 / 路由节点 | 未命中输入 | 缓存读取 | 输出 | 1B 成本 | 时段 / 版本 / 费用规则 | ZDR 与数据处理状态 |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **DeepSeek 官方国际站（错峰）** | `$0.150` | `$0.003` | `$0.600` | **`$46.82`** | `🔄 已切1214` · `deepseek-flash`（现 `1214`，与原 `1017` 同价）官方 USD 错峰（工作日高峰以外 + 周末 + 中国法定假日） | ⚠️ 官方服务条款未作端到端 ZDR 承诺 |
| 🆕 **Fireworks AI** *(Flex / Standard / Priority)* | `$0.150` / `$0.300` | `$0.003` / `$0.006` | `$0.600` / `$1.200` | **`$46.82`** / `$93.63` | `✅ 1017+1214` · **`12-09` 独立拆出**：`1017` 1M 窗口（Serverless 已另上线 `1214`）；Flex/Spot 半价（`$46.82`），Priority 档 `$0.375/$1.50`（`$117.04`） | ⚠️ [账户级 ZDR 强制开关](https://docs.fireworks.ai/accounts/zero-data-retention)是 Enterprise 功能，基础数据处理和状态功能另查，不将默认与强制设定等同 |
| 🆕 **LLM Gateway / RelayRouter** *(0% 加价路由)* | 对齐上游 *(最高 7 折)* | 对齐上游 | 对齐上游 | `~$46.82–$93.63` | `✅ 1017+1214` *(LLM Gateway 已上 `1214`)* · **`12-07` 新增**：均免收 Token 加价；`RelayRouter` 支持中国大陆直连、失败不计费 | ✅ `LLM Gateway` 免费档仅存元数据（SOC 2）；`RelayRouter` 称**零训练**，ZDR 待核实 |
| 🆕 **OrcaRouter** *(`orcarouter.ai` · 0% 加价)* | 对齐上游 | 对齐上游 | 对齐上游 | `~$46.82–$93.63` | `✅ 1017+1214` *(已上线 `1214`)* · **`12-09` 新增**：Hacker `$0/月`（永久免费 + 0% 加价 + 自动故障切换）、Team `$499/月` | ✅ **支持 ZDR 强制路由**（日志与载荷分离，支持 EU 区域驻留） |
| 🆕 **ai&** *(`aiand/deepseek-ai/...-1017`)* | `$0.300` | `$0.020` | `$0.600` | **`$75.60`** | **`12-13` 新增**：[LiteLLM 目录](https://models.litellm.ai/models/deepseek-v4.1-flash)；锁定 `1017`，缓存读偏高 | ⚠️ ZDR 待核 |
| 🆕 **EmpirioLabs AI** *(`1017`)* | `$0.200` | `$0.020` | `$0.800` | **`$76.10`** | **`12-13` 新增**：LiteLLM 目录 `empiriolabs/deepseek-v4-1-flash-1017`（锁定 `1017`） | ⚠️ ZDR 待核 |
| 🆕 **OpenRouter · Modal** | `$0.250` | `$0.005` | `$1.000` | **`$78.03`** *(未计充值费)* | **`12-14` 新增**：锁定 `1017`（`0.55s` / `138 tok/s` / `100%`） | ⚠️ 节点 ZDR 待核 |
| **OpenRouter · Doubleword** | `$0.260` | `$0.0052` | `$1.040` | **`$81.15`** *(未计充值费)* | `✅ 1017+1214` · `12-16` [OR 1017](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)：标准路由；两条历史报价合并，非 Doubleword 直连。 | ⚠️ 节点 ZDR 待核 |
| 🆕 **Vercel AI Gateway · Runware** | `$0.230` | `$0.020` | `$0.910` | **`$84.45`** | **`12-13` 新增**：锁定 `1017`，不支持免费额度 | ⚠️ ZDR 依上游条款 |
| 🆕 **Qianwen AI Platform** *(`1017`)* | `$0.283` | `$0.00566` | `$1.131` | **`$88.27`** | **`12-14` 新增**：LiteLLM 目录 `qwen_ai_platform/deepseek-v4.1-flash-1017`（1M 上下文） | ⚠️ ZDR 待核 |

<details>
<summary><b>📂 展开 Tier 3 其余 31 个节点（第 11–41 名）</b></summary>

| 平台 / 路由节点 | 未命中输入 | 缓存读取 | 输出 | 1B 成本 | 时段 / 版本 / 费用规则 | ZDR 与数据处理状态 |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| 🆕 **ZeroGPU** *(非 `1017`)* | `$0.300` | `$0.003` | `$1.200` | **`$91.07`** | **`12-14` 新增**：LiteLLM 目录 `zerogpu/deepseek-v4.1-flash`（缓存读标准档半价） | ⚠️ ZDR 待核 |
| **SiliconFlow 国际站** | `$0.300` | **`$0.003`** | `$1.200` | `$91.07` | 标准 `$0.30/$1.20` 阵营中缓存读价最低（仅为其他标准牌价的一半） | ⚠️ 需查看平台隐私条款 |
| **DeepSeek 官方国际站（高峰）** | `$0.300` | `$0.006` | `$1.200` | **`$93.63`** | `🔄 已切1214` · **全网高价参照基准线**（BJT 工作日 `09:00–12:00` & `14:00–18:00`） | ⚠️ 官方服务条款未作端到端 ZDR 承诺 |
| 🆕 **Conifer** *(`conifer.build` · 零留存主机)* | `$0.300` | `$0.006` | `$1.200` | **`$93.63`** | `❓ 未知` · **`12-16` 新增**：`deepseek-v4.1-flash`（`1M / 384K`），充值门槛待核 | ✅ **明确列为 6 个 Zero Retention（零留存）主机之一** |
| **Together AI / Nebius / Novita** | `$0.300` | `$0.006` | `$1.200` | `$93.63` | `✅ 1017+1214` *(Together / Novita)* · 此列为 `1017` 标准价；[Together](https://docs.together.ai/docs/serverless/models) 的 `1017` 为 FP8，另有 `1214` FP4（`$74.90/1B`）；不推断 Nebius 已切 | ⚠️ 按各平台企业 SLA 与隐私条款 |
| 🆕 **OfoxAI** *(`ofox.ai` · 0% 平台费)* | `$0.300` | `$0.006` | `$1.200` | `$93.63` | **`12-07` 新增**：0% 平台费无月费，OpenAI / Anthropic / Gemini 三协议兼容 100+ 模型 | ✅ **Zero Content Retention（零正文留存）**，不训练仅留计费元数据 |
| 🆕 **Hyperbolic / Kimchi** *(非 `1017`)* | `$0.300` | `$0.006` | `$1.200` | `$93.63` | **`12-14` 新增**：LiteLLM 目录标准牌价对照 | ⚠️ 依各平台条款 |
| 🆕 **TryMorse** *(`trymorse.ai` · Credit / Ultra)* | `$0.300` | `$0.006*` | `$1.200` | **`$93.63*`** | **`12-10` 新增**：1 Credit=`$0.01`（无强制月费）；另有 **Morse Ultra `$499/月`** 单 Key 不限量跑标准及去审查版 | ✅ **Privacy Floor 硬底线**：Private（ZDR）与 TEE（AWS Nitro），不达标直返 `400` 不降级 |
| **CrowLLM** *(付费 `1017` 节点)* | `~$0.300` | `$0.006*` | `~$1.200` | `~$93.63` | **无促销折扣**，与官方高峰同价；**坑：付费 `1017` 无性价比**，勿大额预存 | ⚠️ 平台称 Zero-Log，上游端到端 ZDR 未核实 |
| **Fortytwo Network** *(Swarm 群智共识)* | `$0.300` | `$0.006` | `$1.200` | **`$93.63`** | `📌 仅1017` · [12-12 直连付费价](https://docs.fortytwo.network/docs/pricing)：`$5` 起充，充值服务费、搜索另计；不收共识中间步骤费用 | ✅ [付费默认 ZDR](https://docs.fortytwo.network/docs/data-handling)，缓存、风控及搜索例外见下文 |
| 🆕 **Inworld · 1017 直连** | `$0.300` | `$0.006` | `$1.200` | **`$93.63`** | `✅ 1017+1214` · [官方模型页](https://inworld.ai/models/inworld-models-deepseek-v4-1-flash-1017)：`inworld/models/deepseek-v4.1-flash-1017`（已另上线 `1214`），上下文 `524.3K` | ⚠️ [ZDR](https://docs.inworld.ai/portal/zero-data-retention) 仅限 Inworld 托管的模型，Developer 及以上可自助设置，不涵盖第三方转发 |
| 🆕 **Azure AI Foundry / Vertex AI / Parasail / DO / Telnyx** | `$0.300` | `$0.006` | `$1.200` | **`$93.63`** | **`12-13` 新增**：LiteLLM / Vercel AI Gateway 聚合；锁定 `1017`，企业标准牌价对照 | ✅ 依各企业云合规条款 |
| 🆕 **Mistral / Subconscious (Vercel)** | `$0.300` | `$0.006` | `$1.200` | **`≈$93.63`** | `✅ 1017+1214` · `12-16` [Vercel 1017](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1017)：两家均列缓存读 `$0.006/M`；无免费额度。 | ⚠️ ZDR 依上游条款 |
| **OpenRouter · Baseten (标准)** | `$0.300` | `$0.007` | `$1.200` | **`$94.49`** *(未计充值费)* | [OR 1017](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)：不含 Fast 节点 | ⚠️ 节点 ZDR 待核 |
| **Baseten** *(Standard / Fast)* | `$0.300` / `$0.600` | `$0.007` / `$0.014` | `$1.200` / `$2.400` | `$94.49` / `$188.97` | 偏向企业级定制部署与极速低延迟路由 | [Model APIs 隐私说明](https://docs.baseten.co/inference/model-apis/overview#data-retention)：返回后不持久保存正文；KV 可留内存至驱逐或副本停止，计量元数据另计；不外推至第三方网关 |
| 🆕 **Requesty** *(`requesty.ai` · +5% 平台费)* | `$0.315` *(峰)* | `$0.0063` *(峰)* | `$1.260` *(峰)* | `$98.31` *(错峰 $49.16)* | `✅ 1017+1214` · **`12-16` 新增 `1214` 多上游**：含 `DeepInfra FP8`（`$0.098/$0.00294/$0.294` = `$26.52/1B` + 5%）、EU 节点及 Free Tier `200 req/day`；BYOK `0%` 加价 | ✅ 企业/托管及主流 `1214` 节点标 **Zero retention, no training** |
| 🆕 **Prism** *(非 `1017`)* | `$0.170` | `$0.070` | `$0.630` | **`$107.50`** | **`12-14` 新增**：LiteLLM 目录 `prism/deepseek-v4.1-flash`（缓存读 `$0.07` 偏高） | ⚠️ ZDR 待核 |
| 🆕 **Databricks** *(`databricks-deepseek-v4-1-flash-1017`)* | `$0.300` | `$0.03003` | `$1.200` | **`$114.18`** | **`12-13` 新增**：[LiteLLM 目录](https://models.litellm.ai/models/deepseek-v4.1-flash)；锁定 `1017`，缓存读写均高 | ✅ 企业托管合规条款 |
| 🆕 **Together AI · 1017 US-only** | `$0.375` | `$0.0075` | `$1.500` | **`$117.04`** | [美国区推理](https://docs.together.ai/docs/serverless/geo-specific-inference)：标准模型走 `us-api.together.ai/v1`，加价 25%；仅约束推理地点，不保证存储驻留 | ⚠️ [新组织推理默认 ZDR](https://docs.together.ai/docs/zero-data-retention)，须核对组织设置 |
| 🆕 **Wally (`1017`)** | `$0.375` | `$0.008` | `$1.500` | **`$117.47`** | **`12-14` 新增**：LiteLLM 目录 `wally/deepseek-v4.1-flash-1017`（非 `1017` 别名 `$93.63`） | ⚠️ ZDR 待核 |
| 🆕 **Lyceum (`1017`)** | `$0.330` | `$0.033` | `$1.300` | **`$124.57`** | **`12-14` 新增**：LiteLLM 目录 `lyceum/deepseek/deepseek-v4.1-flash-1017`（1M 上下文） | ⚠️ ZDR 待核 |
| 🆕 **Inference APIs** *(非 `1017`)* | `$0.400` | `$0.010` | `$1.600` | **`$126.55`** | **`12-14` 新增**：LiteLLM 目录 `inferenceapis/deepseek-ai/DeepSeek-V4.1-Flash`（1M 上下文） | ⚠️ ZDR 待核 |
| 🆕 **OpenRouter · Modal Fast** | `$0.500` | `$0.010` | `$2.000` | **`$156.05`** *(未计充值费)* | [OR 1017](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)：非 Modal 标准档（`$78.03/1B`） | ⚠️ 节点 ZDR 待核 |
| 🆕 **Vercel AI Gateway → Baseten Fast** | `$0.600` | `$0.010` | `$2.400` | **`≈$185.55`** | [1017 Fast](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1017-fast)：按页面显示精度估算，不能据此断定比直连便宜；不支持免费额度 | ⚠️ 不套用直连 ZDR 声明 |
| 🆕 **Together AI · 1017 Fast** | `$0.600` | `$0.012` | `$2.400` | **`$187.26`** | [官方目录](https://docs.together.ai/docs/serverless/models)：`deepseek-ai/DeepSeek-V4.1-Flash-1017-fast`，FP8，1M 上下文 | ⚠️ [新组织推理默认 ZDR](https://docs.together.ai/docs/zero-data-retention)，须核对组织设置 |
| 🆕 **OpenRouter · Together Fast** | `$0.600` | `$0.012` | `$2.400` | **`$187.26`** *(未计充值费)* | [OR 1017](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)：`Provisional`，需隐私设置允许；与直连分账 | ⚠️ 节点 ZDR 待核 |
| **OpenCode Console · Flash Fast** | `$0.60` | `$0.012` | `$2.40` | **`$187.26`** | `🔄 已切1214` · [目录](https://models.opencode.ai/providers/opencode/) `deepseek-v4.1-flash-fast`；限时按量，与 Go Fast 分账 | ⚠️ 具体路由 ZDR 待核 |
| 🆕 **Vercel AI Gateway → Fireworks Ultrafast** | `$1.200` | `$0.020` | `$4.800` | **`≈$371.10`** | [1017 Ultrafast](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1017-ultrafast)：按网关显示精度估算，不代表比直连便宜；不支持免费额度 | ⚠️ 不套用直连 ZDR 声明 |
| **OpenCode Console · Flash Ultra Fast** | `$1.20` | `$0.024` | `$4.80` | **`$374.52`** | `🔄 已切1214` · [目录](https://models.opencode.ai/providers/opencode/) `deepseek-v4.1-flash-ultra-fast`；仅限时按量，非 Go | ⚠️ 具体路由 ZDR 待核 |
| **Fireworks AI · 1017 Ultra-fast（直连）** | `$1.20` | `$0.024` | `$4.80` | **`$374.52`** | 官方 GA；同 1017 权重，与 OpenCode 路由无归属推断；按账户与功能核实留存 | ⚠️ 具体路由 ZDR 待核 |
| 🆕 **OpenRouter · Fireworks Ultrafast** | `$1.200` | `$0.024` | `$4.800` | **`$374.52`** *(未计充值费)* | [OR 1017](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)：用 `service_tier` 选 Ultrafast，非 Vercel 或直连 | ⚠️ 节点 ZDR 待核 |

</details>

<details>
<summary>📎 历史报价：本次未在相应目录复现的 3 条路线</summary>

> 仅保留 12 月 13–14 日快照，不计入现行排名或计算器；未复现不代表端点已下线。

| 平台 / 路由节点 | 未命中输入 | 缓存读取 | 输出 | 1B 成本 | 时段 / 版本 / 费用规则 | ZDR 与数据处理状态 |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| 🆕 **OpenRouter · 百度千帆（非 `1017`）** | `$0.0498` | `$0.000996` | `$0.1992` | **`$15.54`** *(未计充值费)* | `✅ 1017+1214` *(OR 平台已上 `1214`)* · **`12-13` 新增**：[OR 非锁定路由](https://openrouter.ai/deepseek/deepseek-v4.1-flash)（`83% off`，`91 tok/s`）；**非 `1017` 固定快照** | ❌ 非 ZDR（留存请求日志，需以端点条款为准） |
| 🆕 **OpenRouter · Particle AI（非 `1017`）** | `$0.110` | `$0.003` | `$0.480` | **`$37.02`** *(+5.5% OR费)* | **`12-13` 新增**：OR 非锁定路由（`deepseek/deepseek-v4.1-flash`） | ⚠️ 节点 ZDR 待核 |
| 🆕 **OpenRouter · Particle AI (Flex)** | `$0.040` | `$0.003` | `$0.750` | **`$43.87`** *(未计充值费)* | **`12-14` 新增**：锁定 `1017`，`service_tier=flex`（`0.40s` / `231 tok/s`） | ⚠️ 节点 ZDR 待核 |

</details>

---

## 🔓 去审查版（Uncensored / Abliterated）DeepSeek V4.1 Flash 节点对照

> [!TIP]
> **快速入口**：在 [交互式成本计算器](https://jundestiny-bit.github.io/ChainLLM/) 顶部筛选栏点击 **`🔓 去审查专版 (Uncensored)`** 可一键对比全部解除拒绝权重节点（含 TEE 硬件隔离与 ZDR 零留存）。

> 官方 `DeepSeek API` 内置安全护栏；以下独立节点通过 **Abliterated / Uncensored** 权重移除拒绝向量，适合红队安全研究、越狱评测与无限制工作流（在交互页可点击 **`🔓 去审查专版`** 标签一键筛选）。

| 平台 / 路由节点 | 模型标识 / 端点 | 未命中输入 | 缓存读取 | 输出 | 1B 成本 | ZDR 与特色说明 |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Refuseless** | `deepseek-v4.1-flash-abliterated` | `$0.140` | `$0.035` | `$0.500` | **`$68.23`** | 1M+ 上下文、高吞吐去审查路由；⚠️ 缓存读 `$0.035` 偏高，ZDR 需核实 |
| **Experiential Labs** | `deepseek-v4.1-flash-uncensored` | `$0.230` | `$0.006*` | `$0.900` | `$71.98*` | ✅ 支持 `ZDR-only` 强制路由；OpenAI 兼容直连 `api.experientiallabs.ai/v1` |
| **Inference.net (Cyber)** | `deepseek-v4.1-flash-1017` *(Cyber 去审查)* | `$0.300` | `$0.007*` | `$1.000` | **`$84.49*`** | ✅ **默认 ZDR + 美国纯本土锁定**（`us.api.inference.net`），面向安全红队评测 |
| **OpenUncensored** | `deepseek-v4.1-flash-1017-uncensored` | `$0.280` | `$0.007` | `$1.120` | **`$88.59`** | 独立 GPU 托管 `1017` 去审查版，价格低于标准 `$0.30/$1.20`；⚠️ ZDR 待核实 |
| **NEAR AI** | `deepseek-ai/DeepSeek-V4.1-Flash-1017-abliterated` | `$0.300` | `$0.006` | `$1.200` | **`$93.63`** | ✅ **硬件隔离 TEE + 密码学可验证证明（Attestation）** |
| **TryMorse** *(`trymorse.ai`)* | `deepseek/deepseek-v4.1-flash-1017-abliterated` | `$0.300` | `$0.006*` | `$1.200` | **`$93.63*`** | ✅ **Private ZDR / AWS Nitro TEE 硬底线**（不达标报 `400`）；另有 **Ultra `$499/月` 不限量** |
| **Venice AI** | `deepseek-v4.1-flash-uncensored` | `$0.330` | `$0.010` | `$1.200*` | `$99.90*` | ✅ **默认 ZDR 零留存**，隐私优先 OpenAI 兼容接口（输出按模型档位浮动） |
| **TrustedRouter / Morph** | `dealignai/deepseek-v4.1-flash-1017-uncensored` | `$0.300–$0.350` | `$0.030` | `$1.200` | `$114.15–$118.90` | ⚠️ 未核实经中转的该条路由端到端 ZDR；[Morph 直连政策](https://www.morphllm.com/zdr)仅适用于对应签约和配置，不可外推 |
| **Chutes (TEE)** | `dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-TEE` | 市场浮动 | 市场浮动 | 市场浮动 | 按实时页 | ✅ 硬件 TEE 执行（`llm.chutes.ai/v1`），采用社区 `dealignai` 权重 |
| **MartLLM (Uncensored)** | 市场 `Uncensored` 变体 | `$0.7425` | `$0.015*` | `$2.970` | `$231.86*` | ⚠️ 多卖家竞价去审查变体，非 ZDR，仅建议非涉密测试 |
| 🆕 **CoralBricks (Abliterated)** | `DeepSeek V4.1 Flash Abliterated` | 按官网实价 | — | 按官网实价 | **`12-14` 上线** | ⚠️ 称不训练提示词与输出，但未见独立 ZDR 审计 |
| 🆕 **AI/ML API (Uncensored)** | `aimlapi/deepseek-v4.1-flash-uncensored` | `$0.08–$0.10` | `$0.010` | `$0.35–$0.90` | **`$33.65–$63.05`** | ✅ **独立 GPU 托管明确声明 ZDR**（`12-08`/`12-09` 价区差异较大，结账前实测） |
| 🆕 **Oathbreaker (`oathbreaker.ai`)** | `oathbreaker-deepseek-v4.1-flash` | `$0.400` | `$0.050` | `$1.200` | **`$140.75`** | `1017` 去审查（131K 上下文/仅文本，`$5` 起充，0% 拒答，单价偏高） |

---

## 🇨🇳 国内渠道与海外免费额度

> [!NOTE]
> **包月 / Coding Plan / Token Plan 订阅迁移公告**：所有海外与国内包月订阅服务已统一迁移至 **[ai-subscription](https://github.com/jundestiny-bit/ai-subscription)** 维护更新；本仓库仅保留 **OpenScale Unlimited Lite（`$29.00/月`）** 作为 1B/2B/4B 按量封顶对照，以及各平台**按量计费与 `$0` 免费额度**。

### 🇨🇳 国内人民币按量与免费体验

| 平台 | 价格、窗口与额度明细 | 1B 成本 / 限制与适用场景 |
| :--- | :--- | :--- |
| **DeepSeek 官方（CNY）** | • 闲时：`¥1.00 / ¥0.02 / ¥4.00`<br>• 高峰：`¥2.00 / ¥0.04 / ¥8.00` *(工作日 BJT 09–12, 14–18，含法定节假日全天闲时)* | `🔄 已切1214` · 闲时 **`¥312.10 / 1B`**，高峰 **`¥624.20 / 1B`**；支持最高并发（最高 2500） |
| **火山引擎方舟** *(Volcengine Ark)* | • 标准版同步官方峰谷价（闲时 `¥1 / ¥4`，高峰 `¥2 / ¥8`）<br>• 部分企业/低优先级经济通道约 **8 折**（闲时约 `¥0.80 / ¥3.20`） | `✅ 1017+1214` *(已上线 `1214` 详情页)* · 适合企业级 SLA 稳定保障与大批量可容忍调度的离线任务 |
| **硅基流动** *(SiliconFlow 国内)* | 全面同步官方峰谷定价基准；新用户提供体验金，免企业签约 | `❓ 未知` · OpenAI 兼容直连，适合国内个人开发者快速接入 |
| **腾讯云 TokenHub** | [原厂直供 `deepseek/deepseek-flash` 已标 `1214`](https://cloud.tencent.com/document/product/1823/130051)，与托管 `1017` / `1214` 并存；闲时 `¥1 / ¥0.02 / ¥4`；[官方下线公告](https://cloud.tencent.com/announce/detail/2568)：四个旧 ID 于北京时间 `12/10 00:00` 起下线 | `✅ 1017+1214` · 后付费按量计费；Token Plan 包月/积分套餐详见 [ai-subscription](https://github.com/jundestiny-bit/ai-subscription) |
| **PPIO 派欧云 / 模力方舟** | 对标官方刊例价（Token Plan 资源包详见 [ai-subscription](https://github.com/jundestiny-bit/ai-subscription)） | `✅ 1017+1214` *(PPIO 已上 `1214`)* · `❓ 未知` *(模力方舟)* · 适合国内按量直连与企业并发场景 |
| **ModelScope 魔搭** | `1017` 页面显示 API Inference `2 魔粒/次`；每日登录可获 `200 魔粒` | `📌 仅1017` *(权重已开源 `1214`)* · 适合轻量测试体验，不视为无限商用 API |

### 🎁 海外免费额度与限免体验（包月订阅见 [ai-subscription](https://github.com/jundestiny-bit/ai-subscription)）

| 平台 / 免费通道 | 价格、窗口与额度明细 | 1B 成本 / ZDR 与限制说明 |
| :--- | :--- | :--- |
| **OpenCode · DeepSeek V4.1 Flash Free** | [限时 `$0`](https://opencode.ai/docs/console/models/#free-models) · [目录](https://models.opencode.ai/providers/opencode/) `deepseek-v4.1-flash-free` 标注 `1214`（`200K` 上下文 / `32K` 输出），未公布截止 | `🔄 已切1214` · 只在 OpenCode 客户端可用，第三方客户端请求返回 `403`；官方称上游零留存、不训练（Go 订阅见 [ai-subscription](https://github.com/jundestiny-bit/ai-subscription)） |
| 🆕 **Fortytwo Network · 1017 Free** | [固定 `deepseek/deepseek-v4.1-flash-1017:free`](https://docs.fortytwo.network/docs/models#free-models) 直连三项均 `$0`，不限账户余额，另有速率限制 | `📌 仅1017` · ❌ [每次请求均采集](https://docs.fortytwo.network/docs/data-handling#free-models)，可用于评测、训练；关闭数据贡献也不例外 |
| 🆕 **dl.new · 托管版** | [定价页](https://dl.new/pricing)列 Flash 每周 `10M`，周一北京时间 `08:00` 重置；按本文负载折算约 `3.95M`（`10M × 6.41% ÷ 16.21%`），未锁 `1017` | `❓ 未知` · [条款](https://dl.new/terms)仍写一次性试用，续领以账户为准；首轮加赠不计入周额度。[免费版](https://dl.new/privacy)留存会话摘要，上游另有保留规则 |
| **Perplexity Orchestrator API** | [独立付费 `perplexity/deepseek-v4.1-flash-1214`](https://docs.perplexity.ai/docs/orchestrator/models)：`$0.30 / $0.006 / $1.20`，约 **`$93.63/1B`**；Tier 0，`262,144 / 65,536` 上下文 / 输出 | `✅ 1017+1214` · 旧 `perplexity/deepseek-v4.1-flash` 限免已于 `2026-12-15` 结束，不套用到新 ID。[不训练](https://docs.perplexity.ai/docs/resources/privacy-security)不等于默认 ZDR |
| **packet.ai** *(Token Factory)* | [计费规则](https://dash.packet.ai/docs/token-factory-billing)：北京时间 **`2026-12-16 08:00`** 起 API 与 Playground 从钱包扣费，之前用量不追扣。余额不足时暂停 Key，不撤销 | `❓ 未知` · [活动页](https://packet.ai/token-factory-free) NVFP4 输入 / 输出 `$0.23 / $0.85` 每百万，非实扣；版本、缓存读价和 ZDR 未核实，不计入免费榜或 1B 排价 |
| 🆕 **Vercel AI Gateway** *(通用赠额例外)* | 平台每 30 天 `$5` 通用赠额**不适用于** [1017](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1017) / [Fast](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1017-fast) / [Ultrafast](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1017-ultrafast)，三款均需付费额度；逐项查看 `Free Credit`，不按通用横幅推断 | `✅ 1017+1214` · ⚠️ ZDR 依具体上游条款；`Cache Hit` 是缓存命中率，不是在线率；总部不等于推理地点 |
| 🆕 **OrcaRouter Free 层** *(`deepseek-v4.1-flash-free`)* | [免费端点](https://www.orcarouter.ai/models/deepseek/deepseek-v4.1-flash-free)：**`$0` 免费调用**，1M 上下文 / 384K 最大输出（实测 `p50` 820ms、223 tok/s）；`$0` 消费账户限 `10 RPM / 50 RPD`，达限直返 **`HTTP 429` 绝不扣费** | `❓ 未知` *(标准版未声明)* · ✅ **支持 ZDR**（`12-13` 新增） |
| 🆕 **TeamoRouter Free** *(`deepseek-flash-free`)* | [免费模型页](https://teamorouter.com/models/deepseek-flash-free)：每日限额免费档（轻量测试）；付费版全时段官方 85 折（`$39.79 / $79.59/1B`） | `✅ 1017+1214` · 页面标注 `No training`；⚠️ 需账户充值 `$5` 起方可激活调用 |
| 🆕 **TokenRouter (`tokenrouter.com`)** *(`1017-free` / `1214-free`)* | [1017 免费](https://www.tokenrouter.com/models/deepseek/deepseek-v4.1-flash-1017-free/) 与 **`12-16` 新增 [1214 免费](https://www.tokenrouter.com/models/deepseek/deepseek-v4.1-flash-1214-free/)**：两版免费 ID 输入 / 输出均为 `$0`，支持 Chat 与 Responses；付费 ID 单列。 | `✅ 1017+1214` · [DPA §7](https://www.tokenrouter.com/docs/global-dpa/)：符合条件的账户或端点须启用 ZDR，不自动覆盖模型供应商。 |
| 🆕 **APInex** *(`apinex.bond` · 免绑卡 `1017`)* | [免费端点](https://apinex.bond/models/free-deepseek-v4-1-flash)：`free/deepseek-v4.1-flash`（标明 `1017`，1M 上下文），免绑卡 **`15 RPM`**（需每日签到）；单次充 `≥$7` 解锁 **25M/天**且免签到 | `📌 仅1017` · ⚠️ 未披露主体与 ZDR，建议非涉密测试与备用兜底 |
| 🆕 **SandBase** *(`sandbase.ai` · 免绑卡 `30 RPM`)* | [免费端点](https://www.sandbase.ai/models/deepseek/deepseek-v4.1-flash-free)：`deepseek/deepseek-v4.1-flash:free`（1M 上下文/384K 输出，非 `1017` 后缀），免绑卡 **`30 RPM`**（充 `$10` 升 `60 RPM`）；付费 `deepseek/deepseek-v4.1-flash` 仍显示 **5 折**（`$0.15 / $0.003 / $0.60` = `$46.82/1B`） | `✅ 1017+1214` *(已上线 `1214` 付费端点)* · ⚠️ 未检索到 ZDR 声明，涉密代码慎用 |
| 🆕 **Helve** *(`helve.dev` · 免绑卡 `$1` 试用)* | 注册即送 **`$1.00` 免绑卡试用金**；`$5` 起充且 **`$0` 银行卡手续费**；支持单 Key `spend_limit_usd` 硬上限，失败 **`$0` 扣费**（路由 OpenRouter 原价 `+10%`） | `❓ 未知` *(透传 OR)* · ⚠️ 适合低风险小额预算隔离测试；隐私依上游路由条款 |
| **Numes** *(`numes.ai` · 按量 + `:free`)* | **按量撮合**随上游浮动（Stripe / BTC 充值收约 `5%`）；**`:free` 免费档** `$0.00/1M`（含 DS V4.1 Flash / GLM / Kimi） | `❓ 未知` · ✅ 支持 `zdr: true` 路由过滤；`:free` 无容量时直返 `503`，**绝不回退付费扣费** |
| 🆕 **BazaarLink 免费档** *(`bazaarlink.ai`)* | **免绑卡免费层**：`deepseek-v4-flash-0731free`（无余额 `10 RPM / 60 加权单位/天`，有余额翻倍至 `20 RPM / 120`）；付费 Flash 见 Tier 2（`$64.65/1B`） | `📌 仅1017` *(免费层为 `0731`)* · ✅ **支持 `ZDR Key Mode`** + 东京等区域节点避开大陆中转 |
| **Infron.ai 免费档** *(`:free`)* | 选定免费变体 `$0/token`；约 `1,000 次/天` 共享额度 | `❓ 未知` · ✅ 支持 `zdr: true`；**坑：需账户保留最低 `$5` 余额**（不消耗）才可调用，并发受限 |
| **CrowLLM 免费与签到额度** | `deepseek-v4-flash:free` / `0731:free`；注册赠金 + Discord 每日签到领额度 | `❓ 未知` · **坑：免费档不含 `1017`**，高峰期易限流/`503`；宣称 Zero-Log 但端到端 ZDR 未核实 |
| 🔴 **UnoRouter 免费版** | `deepseek-v4.1-flash-1017:free`；约 `1 请求/分钟/模型` | `✅ 1017+1214` · [另列 `1214:free`](https://unorouter.com/en/models/deepseek/deepseek-v4.1-flash-1214:free) · 适合非敏感低频测试，随容量动态变化；[型号页](https://unorouter.com/en/models/deepseek/deepseek-v4.1-flash-1017:free)说明需允许上游自用输入，**非 ZDR** |
| **Runcrate** *(`runcrate.ai` · 免费额度 + GPU)* | GitHub / 绑卡提供 **DeepSeek V4.1 Flash 1017 免费额度**（超额转共享按量）；公开列出 `V3.2`（`$0.273 / $0.399`）及 `$0.23/GPU-h` 起算力 | `❓ 未知` · ⚠️ 托管推理隔离环境，未公开独立 ZDR/TEE 审计；特色：**同一余额兼顾按 token API 与按秒 GPU 实例** |
| 🆕 **Kado** *(`kado.so` · 品牌赞助免费层)* | **Managed Free `$0`**（`12-12` 升级：每日 **`1,000 次` 或 `2M 有效 tokens` 全量 `1017`**，高缓存实测 `10–12M/天`，支持 `image_url`）；另支持 BYOK 透传 | `📌 仅1017` · ❌ **Managed Free 含上下文赞助注入，非 ZDR**；BYOK 依上游厂商隐私政策 |
| 🆕 **Experiential Labs** *(`experientiallabs.ai`)* | **Free `$0/月`**：未区分版本的 DS V4.1 Flash 共享 1M tokens/天（10 RPM / 250K TPM）；[固定 `1017`](https://platform.experientiallabs.ai/models/deepseek-v4.1-flash-1017) 牌价 `$0.38 / $0.008 / $1.50` | `❓ 未知` · ❌ [Free 条款](https://www.experientiallabs.ai/blog/deepseek-api-pricing)有正文采集与数据许可，**不是 ZDR**；Pro+ 可开启 Full 强制 ZDR |

### 🧰 客户端、算力宿主与比价目录（非直接 1017 按量节点）

| 工具 / 平台 | 价格与定位 | ZDR 与适用说明 |
| :--- | :--- | :--- |
| **Cindy.app** *(开源 BYOK 客户端)* | **BYOK** 免费开源（Apache-2.0）；托管月付档详见 [ai-subscription](https://github.com/jundestiny-bit/ai-subscription) | BYOK 直连 ZDR 完全可控 |
| **Railway** *(`railway.com` · 云宿主)* | **Free / Hobby `$5/月` / Pro `$20/月`** + 按秒算力（RAM `$0.00000386/GB·s`、vCPU `$0.00000772/s`） | 云基础设施宿主（**非直接模型 API**），用于部署 LiteLLM 等代理，✅ 自建网关 ZDR 可控 |
| 🆕 **modelsell.com** *(比价目录)* | 展示官方基准价（`V4.1-Flash` 错峰 `$0.15/$0.60` · 高峰 `$0.30/$1.20`） | **非直接 API 网关**（仅作参数与价格比价目录），ZDR 取决于实际选用的底层厂商 |
| 🆕 **HiAPI / TokenMoo** *(预付聚合)* | 预付充值按量（`HiAPI` 主打多模态聚合；`TokenMoo` Model Square 动态折算 `ds-v4-1-flash`） | ⚠️ 独立聚合代理，暂未公布固定 `1017` 透明单价，ZDR 条款待核实 |
| 🆕 **Freebuff** *(`freebuff.com` · 免费客户端)* | **CLI / Desktop / Web 免费无限** `DeepSeek V4.1 Flash`（无外部 API Key，广告赞助运营） | ❌ **强隐私警示：明确采集日志/代码用于广告与 AI 训练并可能售予第三方**，仅限非涉密练手 |
| 🆕 **Qveris** *(`qveris.ai` · Credits 计价)* | [模型页](https://qveris.ai/models/deepseek-v4.1-flash-1214)：`deepseek-v4.1-flash-1214`（1M 上下文），`78.75 / 315 Credits per 1M` | `🔄 已切1214` · ⚠️ Credits 现金汇率、缓存读取与 ZDR 条款待核实 |
| 🆕 **Netlify AI Gateway & Agent Runners** | [12-14 更新日志](https://www.netlify.com/changelog/deepseek-v4-1-flash-1214-ai-gateway-agent-runners/)：Functions / Edge 中通过 `@openrouter/sdk` 零配置接入 `1214` | `🔄 已切1214` · 具体加价与免费额度未在更新日志展开 |

---

## 🏢 全部服务商背景档案（归属阵营 · 注册主体 · 供应链与社区特征）

> 注：注册主体依据各平台官网条款、工商公开信息或社区披露考证；未公开实体主体者统一标注 `未披露（独立/匿名团队）`，不作猜测。

<details>
<summary><b>📂 点击展开全部服务商背景档案（归属阵营 · 注册主体 · 供应链特征）</b></summary>

| 服务商 / 平台 | 归属阵营 | 注册主体（官网/考证） | 核心供应链 / 社区特征 |
| :--- | :--- | :--- | :--- |
| **DeepSeek 官方** | 中国原厂直营 | 杭州深度求索人工智能基础技术研究有限公司 | 原厂自建集群；OpenAI 兼容，错峰半价与 4× 缓存压缩标杆 |
| **火山引擎方舟** | 国内云大厂 | 北京火山引擎科技有限公司 *(字节跳动)* | 字节云算力底座；企业级 SLA 合规，含低优先级经济通道 |
| **阿里云百炼 / 魔搭** | 国内云大厂 | 阿里云计算有限公司 / 阿里巴巴达摩院 | 阿里云灵骏/百炼集群；百炼推夜间 5 折 Credits，魔搭为开源社区 |
| **腾讯云 TokenHub** | 国内云大厂 | 腾讯云计算（北京）有限责任公司 | 腾讯云原厂直供通道；国内直连稳定，带新客 100 万 tokens 体验 |
| **华为云 MaaS** | 国内云大厂 | 华为云计算技术有限公司 | 华为昇腾云算力底座；Token Plan 仅限个人 AI 开发工具调用 |
| **硅基流动 SiliconFlow** | 国内独立算力云 | 北京硅基流动科技有限公司 *(国际站 SG)* | 自研推理引擎 + 多云异构算力；国内个人免签约，国际站标准缓存最低 |
| **PPIO 派欧云 / 模力方舟** | 国内算力云/广场 | 上海派欧云计算有限公司 / 模力方舟*(Gitee/七牛生态)* | 分布式边缘/中心算力池；主打 Token Plan 资源包折算（5–7 折） |
| **OpenScale** | 纯海外（印尼/新加坡） | **AFG Ventura Teknologi Pte Ltd** *(新加坡，创始人 Gery Nugraha, YC S22)* | 自营/GCP 托管精选开源节点；支持 `$29` 个人双并发 包月与账户级 ZDR |
| **OpenGateway** | 纯海外（韩国首尔） | **Sionic AI, Inc.** *(韩国，CEO Koh Seok-hyun)* | Sionic 自托管韩国推理内核加速；主打数据不出海至原厂与 Eco 1 折 |
| **Nous Portal** | 海外开源科研 | **Nous Research, Inc.** *(美国特拉华州 / NYC)* | 自建推理集群；知名开源微调科研团队，`80% off` 促销已结束，现为标准/Batch/TEE 多档 |
| **SrotGateway** | 印度低价网关 | **ChromByte** *(印度新德里)* | 原生 INR（`₹`）计价、Razorpay 全球卡/UPI 收款；`₹50` 起充、验证送 `₹10`，默认 `60 RPM / 10 并发` |
| **Command Code MOAT** | 海外创业公司（VC 支持） | **`Langbase, Inc.`** *(美国，Ahmad Awais 创立)* | CLI Agent `command-code` 配套批发池；⚠️ 多人反馈下午延迟 10–40s 及 GOAT 账单异常 |
| **OpenRouter *(含旗下路由)*** | 海外主流聚合商 | **OpenRouter, Inc.** *(美国)* | 聚合 **Sail Research / Relace（标准与 Prime）/ PrimaLabs / River / Together Spot / ModelRun / StepFun / Ambient / DeepInfra / Tenstorrent / Pearl / Pareto / StreamLake / Wafer / 百度千帆** 等底层算力，支持 `provider` 锁路由 |
| **Vercel AI Gateway** | 海外聚合网关 | **Vercel** | 按具体模型 ID 与上游计价；`1017`、`1017-fast`、`1017-ultrafast` 均不支持免费额度，报价不可互换 |
| **Infron.ai** *(原 OneRouter)* | 华人联创（美国实体） | **Infron.ai** *(美国，联创 Lawrence Xu & Andrew Zheng)* | 阿里云国际站公开客户案例，独立第三方 ZDR 审计清晰；支持 **TEE + 欧美锁定** |
| **Straitly** | 海外商业网关 | **Straitly** *(美国旧金山，Syed 兄弟 2026 创立)* | 托管多模型高可用网关；主打 24h 恒定低价与默认 ZDR |
| **Token Harbor** | 新加坡新设壳（疑似出海） | **`TH TECHNOLOGY PTE. LTD.`** *(新加坡 UEN `202630148W`, 2026 年注册)* | 同时运营 `rudder.chat`，走新加坡 PayPal 结算，未披露自然人创始人 |
| **BoostRail** | 海外商业网关 | **BoostRail** *(官网未披露具体公司主体)* | 预付多模型网关，支持故障切换与 BYOK |
| **MartLLM** *(原 UberLLM)* | 纯海外（美国） | **`MartLLM, Inc.`** *(美国特拉华州)* | 北美 C2C/B2C 开放式多卖家实时竞价池；价格极低但缓存与下游透明度弱 |
| **Numes** | 纯海外（美国） | **Floating Point Systems, Inc.** *(美国)* | 支持比特币闪电网络（Lightning）结算；支持 `zdr:true` 与 `:free` 遇忙直返 `503` |
| **DeepRelay.ai** | 空壳主体（偏中文圈推广） | **`Deeprelay, Inc.`** *(美国特拉华州，无自然人披露，关联 SilentLake)* | Linux.do 等中文社区推广活跃；`$0.99–$4.99` 超低月费，包月额度内缓存全额扣额度 |
| **Morph / FlexAI** | 海外专精 Serverless | **Morph** / **FlexAI** *(各自独立团队)* | Morph 专注代码快速编辑/固定端点；FlexAI 主打 Token Factory Serverless |
| **Together / Nebius / Novita / Baseten** | 海外一线推理云 | **Together Computer / Nebius Group / Novita AI / Baseten** | 标准牌价与其他档位分计；Together 美国区仅限制推理地点，不等于存储驻留或 ZDR |
| **Fireworks AI** | 海外一线推理云 | **Fireworks AI, Inc.** *(美国)* | 欧美合规 Serverless 集群（SOC 2 Type 2 / ISO），账户级强制 ZDR 限 Enterprise，另有 Flex 半价档 |
| **modelsell.com** | 模型目录工具 | **Modelsell** *(`modelsell.com`)* | AI 模型参数与官方基准比价目录（非直接售卖 Token 的 API 网关） |
| **Perplexity API** | 海外搜索/Agent 巨头 | **Perplexity AI, Inc.** *(美国特拉华州/旧金山)* | 自建编排与搜索底座；Orchestrator 旧 ID 限免标至 `12-15`，`1214` 是独立付费 ID |
| **Engy** | 去中心化可验证推理 | **Hanlin AI** *(Bittensor Subnet 53)* | Bittensor SN53 矿工算力网；主打密码学可验证推理（Verified Inference）与 ZDR |
| **Chutes** | 去中心化推理集体 | **Chutes Global Corp.** *(Jon Durbin 等，Bittensor 生态)* | 去中心化 GPU 容器网；Plus/Pro 档支持硬件 TEE，但 `1017` 单体节点标注**非 TEE** |
| **Fortytwo Network** | 纯海外（东欧/北美） | **Fortytwo Network** *(Co-founder & CEO Ivan Nikitin)* | P2P 消费级 GPU Swarm 群智共识网；付费默认 ZDR 有例外，`:free` 请求均采集 |
| **LLMTR / relay.fast / NagaAI** | 区域/动态聚合网关 | **LLMTR** *(面向土耳其/全球)* / **relay.fast** / **NagaAI** *(各自独立团队)* | 多路由动态分发；LLMTR 需防默认高价路由，NagaAI 价格随路由区间浮动 |
| **NanoGPT** | 海外商业实体（隐私/加密） | **`NanoGPT LLC`** *(美国特拉华州 Dover)* | 支持法币与 Nano/Monero 加密货币支付；`Pro $12/月` 含 60M 开源池（不含闭源旗舰） |
| **CrowLLM / UnoRouter** | 社区/个人开源中转 | 独立个人开发者维护 *(UnoRouter 作者 Don Cryptus / CrowLLM Solo)* | 活跃于 SillyTavern/Discord/GitHub 极客圈；主打 `:free` 免费额度与 Zero-Log 宣称 |
| **Cindy.app** | 100% 上海团队（开源） | **上海心动公司** *(XD Inc. 港股 `02400`，CEO 黄一孟；海外 `XD Entertainment Pte. Ltd.`)* | `makecindy/cindy` 开源，原生集成微信/飞书/钉钉/企微；支持纯本地 BYOK 与 8 折托管 |
| **DeepAI / Railway** | 海外老牌实体 / 云宿主 | **`Deep AI, Inc.`** *(2016 创立)* / **`Railway Corp.`** *(旧金山)* | DeepAI 为按 Theos 计费多媒体/问答（严格不退款）；Railway 为自建代理宿主云 |
| **50X AI** | 海外基础设施算力云 | **50X** *(Diego Siguelnitzky CEO / Nicolás Núñez CTO)* | 工业电力站点模块化算力，主打长时后台异步 Agent，承诺 ZDR（实测无自动 `$100` 赠金） |
| **packet.ai** *(Token Factory)* | 海外 Serverless GPU 云 | **packet.ai** *(基于 `hosted.ai` 架构)* | 西方 NVIDIA B200/A100 集群；`12-16 08:00 UTC+8` 起 API 和 Playground 按用量计费 |
| **Requesty / LLM Gateway / RelayRouter** | 海外多模型统一路由 | **Requesty** / **LLM Gateway** / **RelayRouter** | `Requesty`（+5% 费、支持企业 ZDR）；`LLM Gateway`（0% 加价、SOC 2）；`RelayRouter`（0% 费、大陆直连） |
| **OrcaRouter** | 海外多模型统一路由 | **OrcaRouter** *(`orcarouter.ai`)* | 0% Token 加价聚合 200+ 模型；Hacker 永久免费，支持 ZDR 强制路由与区域驻留 |
| **TryMorse** | 海外隐私优先 / 去审查 | **Watermark Labs, Inc.** *(美国)* | Private ZDR 与开源 TEE（AWS Nitro）硬底线，不达标直返 `400`；提供 `1017-abliterated` 与 `$499/月` Ultra |
| **Inference.net** | 海外原生 Serverless / ZDR | **Inference.net** *(美国)* | 自建开源算力，原生端点默认 ZDR + 美国本土锁定（`us.api.inference.net`），另供 Cyber 去审查变体 |
| **APIMaster / SlashModel / BazaarLink** | 新锐多模型聚合网关 | **APIMaster** / **SlashModel** / **BazaarLink** | `APIMaster`（$1 起充+USDT）；`SlashModel`（双协议故障切换）；`BazaarLink`（免绑卡免费层 + `ZDR Key Mode` + 东京节点） |
| **Venice AI / NEAR AI / Refuseless / OpenUncensored** | 去审查 / TEE 推理节点 | **Venice AI / NEAR AI / Refuseless / OpenUncensored** | 专注 `uncensored / abliterated` 解除拒绝权重节点（含 NEAR AI 密码学 TEE 证明与 Venice ZDR） |
| **TokenMoo / HiAPI / Kado / TokenRouter** | 新锐聚合 / 赞助 / 团队路由 | **`AI CHAMPION LIMITED`** *(TokenMoo)* / **HiAPI** / **Kado** / **TokenRouter** | `TokenMoo`（Model Square 聚合）；`HiAPI`（多模态）；`Kado`（品牌赞助免费层）；`TokenRouter`（订阅制 0% 加价） |
| **Entrim** | 欧洲自有算力推理云 | **Entrim** *(欧盟斯洛文尼亚)* | 斯洛文尼亚自建硬件直营（非转售），GDPR / DPA 合规且默认内存 ZDR |
| **Experiential Labs** | 海外开源多协议路由 | **Experiential Labs** *(开源网关)* | 三协议统一网关，打包 `DS V4.1 Flash` 订阅 + `ZDR-only` 路由 + 去审查变体 |
| **OfoxAI** | 海外多模型统一路由 | **OfoxAI** *(`ofox.ai`)* | 0% 平台费三协议聚合 100+ 模型，声明 Zero Content Retention 零正文留存 |
| **Runcrate** | 海外 GPU 算力 + API 云 | **Runcrate** *(`runcrate.ai`)* | 同一余额兼顾按 token API（`rc_live_` Key）与按秒 H100/A100/L40S 实例 |
| **RouterPlus** | 海外多模型网关 | [EVO HQ Inc](https://routerplus.com/about/) *(美国)* | [按上游价计费](https://app.routerplus.com/docs/pricing)，锁定 50X 与默认路由的成本不同 |
| **HIPS** | 分布式 GPU 推理市场 | [HIPS Payment Group Limited](https://hips.com/legal/terms) *(爱尔兰)* | 受邀团队可用 Certified 池按量推理 |
| **Inworld** | 海外推理平台 | [Theai, Inc.](https://inworld.ai/credit-terms) | `1017` 固定版本与不带日期的 Flash 分列 |
| **dl.new** | 编程 Agent 托管服务 | [Directionally Local Inc.](https://dl.new/privacy) *(美国)* | 按缓存、普通输入和输出折算额度，非固定快照按量价 |

</details>

---

## 🛡️ 实战避坑与 OpenRouter 锁路由模板

1. **亚太白天“峰谷翻倍”陷阱**：
   `DeepSeek 官方` 与 `Command MOAT` 的高峰均落在**北京时间工作日 `09:00–12:00` 与 `14:00–18:00`**（DeepSeek 明确中国法定节假日全天闲时；MOAT 节假日例外未核实）。`OpenGateway UltraFast` 优惠与高价时段同样会按调度时刻切换（以派发给模型服务器时刻计费，重试按最终计费那次计算）。白天编码主力建议选 **OpenScale（24h 恒定 `$0.06/$0.24`）** 或 **Straitly**。
2. **`>256K` 超长上下文三项全翻倍陷阱（`12-13` 纠偏）**：
   OpenGateway 官网明确 `UltraFast` 当 `>256K total input tokens` 时，**整次请求的输入、缓存读取、输出三项全部 2×**（非仅未命中输入翻倍；`-50%` 时 `>256K` 达 `$93.63/1B`，`-30%` 时达 `$131.08/1B`）；`Eco` 按 `12-14` 的[活动页](https://opengateway.ai/promo)记录以 2× 估算，实际以派发时价格为准。超长仓库重构若频繁超过 `256K`，**OpenScale 1M 窗口无阶梯加价**更可控。
3. **警惕“超低输入 + 天价缓存/输出”节点（典型：`Wafer`）**：
   `Wafer` 输入仅 `$0.036/M`，但缓存高达 `$0.010/M`、输出高达 `$0.500/M`。在多轮 Agent 场景（90% 缓存命中）下，其 1B 成本高达 **`$36.97`**（接近 OpenScale 的 1.8 倍）。此类节点仅适用于**零缓存、极短输出的分类/摘要批处理**。
4. **验证端到端 ZDR（Zero Data Retention）**：
   * `OpenScale`：[官方 Data Policy](https://openscale.so/docs/data-retention)：`12-07` 起新建账户或此后选择默认 `Private` 的账户，调用正文加密留存 30 天；**管理员主动开启 `Private + ZDR`**后才不保存正文并清除既有存储，默认关闭状态型 Responses 和 Batch。若单独开启相应例外，Responses 保存 30 天、会话保留至删除，Batch 文件、批次和结果保存 30 天。请求元数据仍保留 30 天。
   * `Command MOAT`：请求头传入 `x-cmd-zdr: 1` 或环境变量 `CMD_ZDR=1` 强制开启；无 ZDR 上游直接报错，绝不静默降级。
   * `Chutes` 明确标注其 `1017` 节点**非 TEE**；`百度千帆` 节点属于**非 ZDR**。
5. **OpenRouter 白名单限制路由，不锁定价格**：

先在 [OpenRouter 隐私设置或 Guardrail](https://openrouter.ai/docs/guides/features/zdr#allowing-or-excluding-safety-retention) 中为对应模型组选 `ZDR only`（本例是 `All other models`），排除 Safety Retention。仅设置 `zdr: true` 仍遵循账户或 Guardrail 是否允许安全留存。模板里的 `REPLACE_WITH_ENDPOINT_SLUG` 是占位符，不要直接发送。

```json
{
  "model": "deepseek/deepseek-v4.1-flash-1017",
  "provider": {
    "only": ["REPLACE_WITH_ENDPOINT_SLUG"],
    "allow_fallbacks": false,
    "zdr": true
  }
}
```
> *到[模型页](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)复制目标节点的[完整 endpoint slug](https://openrouter.ai/docs/guides/routing/provider-selection#targeting-specific-provider-endpoints)，而不是显示名称；基础 slug 可能匹配多个地区或版本。`allow_fallbacks: false` 不回退到名单外的供应商；无合格路由则失败，但名单内仍可涨价。另设 [`provider.max_price`](https://openrouter.ai/docs/guides/routing/provider-selection#max-price) 的 `prompt` 和 `completion` 上限（美元 / 百万 token），它不是总账单上限。*

6. **竞价撮合市场与社区型中转避坑（MartLLM / CrowLLM）**：
   * **MartLLM**：[1017 型号页](https://martllm.com/models/deepseek/deepseek-v4.1-flash-1017)标注 `12-15` 最低挂价 `$11.24/1B`；`12-10` 的 `$2.18` 和 `12-14` 的 `$13.57` 仅为历史快照。市场页、卖家和成交时点可不同；充值处理费一般为 `5.5% + $0.50`，高等级可降低。卖家切换可能影响缓存命中，**不保证端到端 ZDR**。
   * **CrowLLM**：`1017` 付费牌价与官方高峰持平（`~$0.30/$1.20`），无性价比优势；`:free` 免费档指向早期 `V4 Flash` 而非 `1017`，高峰期易限流，宣称 Zero-Log 但上游 ZDR 未核实，同样切勿大额预存。
7. **DeepRelay.ai 优势与缺点拆解**：
   * **✅ 优势**：① **极致低门槛订阅**（`$0.99/月` 给 500M 输入、`$4.99/月` 给 2.5B 输入，对轻中度用户非常友好）；② **一站式多模态聚合**（单 Key OpenAI 兼容直连 DeepSeek / GLM / Kimi / Qwen 及图像视频模型）；③ **零缓存场景极便宜**（错峰按量仅 `$0.06/$0.24`（`2026-12-08` 官网实查），非 Agent 单轮对话或低缓存批处理性价比很高）。
   * **❌ 缺点与坑**：① **包月额度内缓存全额扣额度（核心硬伤）**——官网明确包月额度按全额计入缓存输入；按量付费则按缓存价计费，90% 缓存的 Agent 1B 成本约 **`$18.73`**（错峰）/ **`$37.45`**（高峰）；② **重模型倍率高**——Kimi K3.1 Pro 按 `×30`、GLM 5.3 / 5.4 按 `×12` 扣减包月额度；周期按固定时点重置（官网写「同一天」，具体星期未核实）；③ **稳定性与隐私存疑**——高峰期上游易拥堵，社区存在社媒返利营销争议，且**端到端 ZDR 未获独立核实**。
8. **Infron.ai（原 OneRouter）优势与缺点拆解**：
   * **✅ 优势**：① **原生支持 `provider.zdr: true` + TEE 机密计算**，并可将 DeepSeek 流量锁定到法兰克福 / 弗吉尼亚等欧美数据中心；② **全生态 400+ 模型聚合且 BYOK 免费**，闭源旗舰 0% 加价透传；③ 借助阿里云/百度/腾讯云/BytePlus 合作伙伴节点提供最高 40%–60% 折扣。
   * **❌ 缺点与坑**：① `1017` 折扣池下限（`$28.45/1B`）仅处中游，不如 OpenGateway / OpenScale 便宜；② **充值收取约 `5% + $0.35` 平台费**；③ `:free` 免费模型要求账户保留 **`$5` 最低余额**；④ 由 OneRouter 改名过渡期，部分旧文档 URL 混用，SOC 2 Type II 审计尚在推进中。
9. **Fortytwo Network（`fortytwo.network`）优势与缺点拆解**：
   * **✅ 计费**：[付费直连](https://docs.fortytwo.network/docs/pricing) 的 `1017` 与官方高峰同价（`$93.63/1B`），Swarm 候选答案和中间步骤不收费；充值另有服务费，成功搜索每次 `$0.008`。第三方路由自行定价。
   * **⚠️ [留存边界](https://docs.fortytwo.network/docs/data-handling)**：付费普通推理默认 ZDR，开启数据贡献或使用 `:free` 除外。提示缓存自末次使用起可保留 15 分钟；风控标记内容可留 30 天，调查、争议或法律要求可延长。联网搜索词交给外部服务，不在 ZDR 内。

---

<details>
<summary><b>📌 附表：DeepSeek V4.1 Flash vs GLM-5.3 Flash（MOAT 3 折）编程场景路由对照</b></summary>

虽然本仓库主聚焦 **DeepSeek V4.1 Flash 1017**，但实际本地多模型路由器（Router）中常需与 **Command MOAT 3 折的 `GLM-5.3 Flash`（24h 恒定 `$0.045 / $0.009 / $0.15`，不含 `$5~$10/月` 会费）** 分流配合：

| 对比维度 | **OpenScale · DeepSeek V4.1 Flash Standard（当前 1214）** | **Command MOAT · GLM-5.3 Flash（3 折）** | 路由边界结论 |
| :--- | :---: | :---: | :--- |
| **单价（输入/缓存/输出）** | `$0.060` / **`$0.003`** / `$0.240` | **`$0.045`** / `$0.009` / **`$0.150`** *(+会费)* | 按 `95%` 输入 / 输入缓存 `90%` / `5%` 输出，纯按量分别 **`$20.265` / `$19.470` 每 1B**；不计会费时，输入缓存命中约 **`93.98%`** 打平 |
| **核心优势基准** | 历史 `1017`（不代表 `1214`）：**SkillsBench 69.8%** · **Vibe Code Bench 67.4%** · **Code Migration 58.9%** | **Terminal-Bench 4.0 37.4%** · **LiveCodeBench 80.5%** · 原生 UI 截图转代码 | 复杂多技能编排、跨文件重构、算法推理走 **DS 4.1 Flash**；前端 UI 与短链路 CLI 执行可走 **GLM-5.3 Flash** |
| **超长上下文与可控思考** | [滚动 Standard](https://openscale.so/models/deepseek-v4.1-flash)：`1,048,568` 上下文 / `384,000` 最大输出；[Chat Completions](https://openscale.so/docs/chat-completions) `reasoning_effort` 为 `low` / `high`（默认）/ `max`，`none` 关思考 | [Command Code 型号页](https://commandcode.ai/models/glm-5-3-flash)标称 `1.05M` 上下文 | 标称窗口不等于长上下文实测召回；按同任务、同输出预算复测，不据此认定稳定性高低 |

</details>

---

## 📝 数据变更日志 (Changelog)

| 时间节点 (UTC+8) | 变更类型 | 变更明细与影响 |
| :--- | :---: | :--- |
| **2026-12-17 17:43** | OpenScale 版本与费用 | Standard 滚动至 `1214`；旧固定 ID 已转接。Fast 目录仍标 `1017`，不是锁版。Lite 首周 `$6` 后每月 `$29`，同步选择图、成本图和计算器；早期记录保留原口径。 |
| **2026-12-17 09:22** | 🔄 区分两版付费与免费入口 | TokenRouter.com `1017` 付费链接和计算器改用对应型号页，缓存价为估算；免费与付费均不预设上游 ZDR。统一 Nous Portal 的 `1214` 目录价；[迁移页](./MIGRATION_1214.md)同步 OpenKodo、OpenCode Go 与 OpenDesign 的额度或留存条件。 |
| **2026-12-16 22:17** | 🔄 `1214` 版本与计费 | [迁移追踪](./MIGRATION_1214.md) 补充 B.AI 双版本限时五折及原价回退、Ollama CLI 与云 API 的不同写法、Vercel Token Pass 的别名切换和用尽额度后的扣费规则。`1017` 主榜及成本公式不变。 |
| **2026-12-16 18:04** | 🎨 校准矩阵配图与折叠计数 | 同步清理 `README.md` 决策矩阵与 [decision-matrix.svg](./assets/decision-matrix.svg) 中已迁出的订阅残留（Card 2 收敛为 `OpenScale $39/月` + `ai-subscription` 跳转，Card 5 对齐国内按量直连，Card 6 补入 `TokenRouter 1214-free`）；修正 `Tier 3` 折叠标题计数（`30 → 31` 个节点）并同步 [cost-chart.svg](./assets/cost-chart.svg) 更新时间戳。 |
| **2026-12-16 17:53** | ➕ 新增中转站与年末优惠 | ① **新增平台**：**Conifer**（`$93.63/1B`，明确列为 6 个 Zero Retention 零留存主机之一）与 **Netlify AI Gateway & Agent Runners**（`1214` 零配置接入）；② **既有网关扩围与优惠**：**Requesty** 上线 `1214` 多上游（含 `DeepInfra FP8` `$26.52/1B` + 5%、EU 零留存节点及 Free Tier `200 req/day`）；**TokenRouter** 新增 `1214-free`（`$0.00/1M`）与 `1017-free` 并列；**SandBase** 付费 `deepseek/deepseek-v4.1-flash` 维持 5 折（`$46.82/1B`）；**OrcaRouter Free** 明确 `$0` 账户限 `10 RPM / 50 RPD`。 |
| **2026-12-16 12:45** | 📦 包月订阅统一迁移至 `ai-subscription` | 将海外与国内包月/Token Plan 订阅（OpenCode Go、OpenKodo、OpenDesign、UplinkSwitch 2× 月包、CoralBricks `$9.99/月`、DeepRelay.ai `$0.99/$4.99`、NanoGPT Pro、TokenRouter.io、Perch AI、Cindy.app 托管月付、DeepAI Pro 及国内 Token Plan 个人版/资源包）统一迁出至 **[ai-subscription](https://github.com/jundestiny-bit/ai-subscription)** 维护；`ChainLLM` 仅保留 **OpenScale Unlimited Lite (`$39.00/月`)** 作为 1B/2B/4B 封顶对照及按量/免费额度。 |
| **2026-12-16 11:55** | 🔄 `12-16` 迁移扩围与新站挖掘 | 在 `10:13` 全量复核基础上新增确认 `1214`：**火山引擎方舟**、**OpenGateway UltraFast**（`Eco` 仍锁 `1017`）、**OrcaRouter**（`$0.15/M` 输入）、**Infron.ai**、**EmpirioLabs AI**（`$0.1125/$0.45`）及 **百度千帆**（公布 1M/RPM60/`reasoning_effort=none` 规格）；**OR `1214:batch`** 新接入 **Morph**；另挖掘 **Verda Inference**（欧区 `$0.15/$0.006`）与 **AnyRouter**（`1214` 聚合）。 |
| **2026-12-16 10:13** | 🔄 `1017` 改价与 `1214` 路由复核 | 复核 UnoRouter、NagaAI、MartLLM、Inference.net、OpenRouter 与 Vercel，重算 1B / 2B / 4B 表、图与计算器。[迁移页](./MIGRATION_1214.md) 补 `1214` 直连及网关快照；更新 OpenCode、OpenKodo、百炼 Token Plan，并更正腾讯云两个托管版本的 3 折截止时间。Perplexity 旧限免与 packet.ai 不再按 `$0` 展示。 |
| **2026-12-15 18:10** | ➕ 新增 4 站 + OR `:batch` + Vercel 纠偏 | ① **新增未收录站点**：**AIHubMix**（`1017` 限时 4 折 `$19.35*/1B`，支持 `1214`）、**TeamoRouter**（官方价 85 折 `$39.79/$79.59/1B` + `:free` 需 `$5` 起充）、**Runware 直连**（全天恒定 `$52.80/1B` + `$2` 赠金 + 企业 ZDR，远低于 Vercel 路由 `$84.45`）及 **Qveris**（`1214` Credits 计价）；② **OpenRouter `1214`** 新增 `:batch`（`$0.05/$0.002/$0.20` = **`$16.46/1B`**）；③ **Vercel `1214` 纠偏**：详情页 10 家供应商主推 DeepInfra `51% off` 输入实标 `$0.10/M`（**`$26.48/1B`**）；NagaAI / MartLLM / Eco / UnoRouter / Nous / TokenRouter 维持原价。 |
| **2026-12-15 15:25** | ✨ 仓内交叉核对与排版优化 | ① **时效核对**：确认 **腾讯云 TokenHub `1017` 3 折**已于今日 `12:00` 到期并同步更新 `README.md` / `index.html`（恢复刊例价 `6,242 / 12,484` 积分/1B）；**Perplexity / packet.ai** 维持今日最后限免窗口；② **排版与 UI 优化**：将 [MIGRATION_1214.md](./MIGRATION_1214.md) `3.3` 节拆分为「订阅与钱包 / 临期与免费」双子表并精简顶部口径说明；`README.md` 版本图例改用 Note 警示框；[index.html](https://jundestiny-bit.github.io/ChainLLM/) 同步增加 `1017 / 1214` 版本状态徽标与表格视觉优化。 |
| **2026-12-15 15:02** | 🏷️ 首页增补 DS 版本标签 | 在 `README.md` 核心价格总表（Tier 1–3）、国内渠道表与海外免费/订阅表中统一加注 **`📌 仅1017` / `✅ 1017+1214` / `🔄 已切1214` / `❓ 未知`** 状态标签，方便首页选型时直接分辨 `1017` 与 `1214` 供给状态（仍以 `1017` 作为统一 1B 成本对照基准）。 |
| **2026-12-15 14:45** | 🔄 复核 `1017→1214` 迁移进度 | 全面复核未迁移/待上线厂商（详见 [MIGRATION_1214.md](./MIGRATION_1214.md)）：① **新确认上线 `1214`**：**Fireworks AI**、**Nous Portal**（`$0.08/$0.10`）、**TokenRouter**（`$0.15/$0.60`）、**CoralBricks**（全档位）、**SandBase**（`$0.30/$0.006/$1.20`）及 **AI/ML API**（含去审查版）；② **OpenRouter** 新增 `1214:free` 页，`:tee` 实查描述仍标 `1017`；③ **Chutes** 目录价更新为 `$0.35/$0.049/$1.40`；④ **Together / Modal / OpenDesign Eco** 仍待上线；NagaAI / OpenGateway / MartLLM / 国内四大云仍锁 `1017` 或未声明。 |
| **2026-12-15 10:37** | 🔄 `12-15` 到期复核 + `1214` 首批放量 | 复核 Perplexity Orchestrator / packet.ai 免费窗口与腾讯云托管 `1017` 3 折活动截止；记录 [迁移页](./MIGRATION_1214.md) 的 OpenRouter 14 路报价快照和 PPIO `1214` 模型页。`latest:tee` 需区分最新模型目录与历史用量；Vercel `1214` 以逐路 `Free Credit` 为准，不套用通用赠额。 |
| **2026-12-15 10:10** | 🔄 `1214` 网关报价与套餐更新 | [迁移页](./MIGRATION_1214.md) 补录 OpenRouter / Vercel 按上游的报价及 Fireworks、Inworld、Ollama Cloud、NanoGPT 等版本入口；OpenKodo 已官宣全套餐开放，区分 OpenCode Go、Console Fast 与 `1017` 路线。更新 Perplexity / packet.ai 限免日期说明。 |
| **2026-12-15 07:45** | 🔄 更新 `1214` 路由与别名 | 更正 DeepSeek 与腾讯云原厂直供版本；[迁移页](./MIGRATION_1214.md) 补录已确认的网关、直连、订阅和国内云，区分钱包限定、目录与预告。保留 `1017` 历史价格与计算器。 |
| **2026-12-14 21:35** | 🔄 新增 `1214` 迁移追踪入口 | 新建独立专题页 [MIGRATION_1214.md](./MIGRATION_1214.md) 并于 `README.md` / `index.html` 顶部新增入口：DeepSeek 今日正式发布 **`DeepSeek-V4.1-Flash-1214`**（`deepseek-flash` 别名已切，定价不变，新增并行工具调用）；**OpenRouter** 已建 `1214` 条目并切换 `~deepseek/deepseek-flash-latest`（`:tee` 当时仍显示 `1017`），**DreamTo** 已转接上线；其余绝大多数第三方推理云与国内云仍锁定 `1017` 或未发迁移声明。 |
| **2026-12-14 17:45** | ➕ 新增独立中转与免费层 | 新增 **AI/ML API**（`1017` `$0.0675/$0.00135/$0.270` = **`$21.07/1B`**，另设 ZDR 去审查专版 `$33.65–$63.05`）、**TokenRouter (`tokenrouter.com`)**（锁定 `1017-free` 自托管 `$0` + ✅ **Zero-Retention ZDR**，付费 5 折 `$46.81/1B`）、**APInex**（`1017` 免绑卡 `15 RPM`，`$7` 解锁 `25M/天`）、**SandBase**（免绑卡 `30 RPM` 免费层）、**Freebuff**（免费无限客户端，⚠️ 明确采集数据用于广告/训练并可售予第三方）及 **Oathbreaker**（`1017` 去审查 `$140.75/1B`）；同步 **Kado**（`12-12` 升级 `1,000 次/天` 或 `2M 有效 tokens` 全量 `1017`）、**Doubleword 直连**（Batch `$31.15` / Async `$43.95` / RT `$52.80`）与 **LLM Gateway**（新增 Sciforium `$62.42` + DevPass 2× 月包）。 |
| **2026-12-14 13:53** | 🔄 1017 路由复核与积分优惠 | 补录 OR 的 Fireworks Flex / Ultrafast、Modal Fast、Together Fast 和 Vercel 的 Inference.net。更新 OR 6 个节点及 Vercel Relace（缓存读 `$0.006/M`，`$29.23/1B`）；百度千帆旧折扣留作图中历史对照。补腾讯云通用 Token Plan `1017` 的限时积分价与恢复价，不计入现金排名。 |
| **2026-12-14 09:30** | 🔄 全量刷新 + CoralBricks 订阅 | ① **NagaAI (`1017`)** 地板下探至 `$0.010/$0.0005/$0.100`（理论最低 **`$6.38/1B`**，`-93.2%`，近 7 天 47% 请求按最低价成交）；② **MartLLM (`1017`)** 地板回弹至 `$0.0369/$0.000738/$0.1669`（**`$12.48/1B`**，226 卖家）；③ **50X AI** 调价为分时自服务（Off-peak `$0.076/$0.0015/$0.285` = **`$22.75/1B`**、Peak `$0.152/$0.0015/$0.570` = `$44.22/1B`，取消缓存 `*` 估算，由 Tier 1 移入 Tier 2）；④ **OpenGateway Eco** 官网确认 `Context over 256K is billed at 2×`；⑤ **Vercel · Relace** 实查 Cache Read `$0.002/M`（**`$25.81/1B`**）；⑥ **CoralBricks** 上线 **`$9.99/月` 个人单 Agent 无限订阅**及 `Abliterated` 去审查版；⑦ 补录 **OpenRouter `1017`** 19 条路由（DeepInfra 51% off `$26.52` / Alibaba Cloud Int. `$26.53` / Particle `$33.61` / Morph `$35.88` / Reka `$37.06` 等）及 **LiteLLM/Bifrost** 8 个节点；⑧ **Perplexity / packet.ai** 进入最后 2 天限免窗口（`12-15` 止），建议切换 **OrcaRouter Free**；同步更新 `cost-chart.svg` 与 `decision-matrix.svg`。 |
| **2026-12-13 23:00** | ➕ 新锐中转与免费兜底 | 新增 **UplinkSwitch**（`1017` `$15.25*–$19.22*/1B`，叠加 2× 杠杆月包 `$10→$20` 等效 `~$7.63*–$9.61*/1B`）、**OpenRouter · 百度千帆（非 `1017`）**（`$15.54/1B`）、**CoralBricks `value`**（FP4 量化 `$29.45*/1B`，新客 `$5+$5` 赠金）、**OrcaRouter Free**（`$0` / 1M 上下文 / ZDR / 限流返 `429` 不扣费，接棒 `12-15` 到期的 Perplexity/packet.ai）及 **Helve**（免绑卡 `$1` 试用金、`0` 刷卡费）；补录 **OpenRouter**（Particle AI `$37.02` / CoreWeave `$43.56`）、**W&B**（`$43.56`）、**ResetData**（`$45.14`）、**SCX.ai**（`$52.80`）、**GMI Cloud `1017`**（`$56.18`）及 **EmpirioLabs `1017`**（`$76.10`）；`opencheap.si` 标为动态聚合观察名单（`deepseek-v4-flash` `$11.12/1B`，`1017` 子页受限待核）。 |
| **2026-12-13 22:07** | 🔄 1017 路由与免费资格 | 补录 Together 直连 Spot / US-only / Fast、OR 的 PrimaLabs / River / Relace Prime / Together Spot，以及 Vercel 的 Fireworks Ultrafast。更正 Vercel：三款 `1017` 均不适用 `$5` 赠额，Relace 缓存读 `$0.006/M`，每 1B 由 `$25.81` 修正为 `$29.23`；计算器同步。 |
| **2026-12-13** | ➕ 补录 1017 路由与周额度 | 新增 OpenRouter · ModelRun `$20.58`、RouterPlus · 50X `$22.75`、HIPS Certified `$53.89`、Inworld `$93.63`（每 1B）；dl.new 单列免费额度。清理 Tier 2 冲突残留和重复旧价，统一 UltraFast、Particle.AI、Mistral / Subconscious 的分位取整。 |
| **2026-12-13** | 🔄 全量复核 + 新增路由 | ① **Vercel AI Gateway** 补全（免费未付费新客每 30 天送 `$5`，聚合 25 家固定 `1017` 路由：Pareto `$23.88` / Relace `$25.81` / DeepInfra 51% off `$26.48` / Sail `$28.68` / Novita 51% off `$46.23` 等）；② **OpenGateway UltraFast** 刷新为常规 `-30%`（`$65.54/1B`）与 19:00 KST 后 `-50%`（`$46.81/1B`），并**重大纠偏避坑 #2**：官网明确 `>256K` 时**输入、缓存、输出三项整次请求全部 2×**（非仅未命中输入翻倍）；③ **BoostRail** `1017` 涨价至 `$0.1089/$0.00285/$0.578`（`1B=$29.33→$41.68`，`+42.1%`）；④ **OR `:batch`** 降至 `$0.035/$0.149`，**Nous Portal** 新增非锁定 `Flash Latest`（`$0.03/$0.26`）；另补录 LiteLLM 目录新增节点 **CLF AI Gateway**（`$37.11`）、**Sarvam**（`$45.67`）、**ai&**（`$75.60`）、**Azure AI Foundry**（`$93.63`）及 **Databricks**（`$114.18`）；提醒 **Perplexity / packet.ai** 限免将于 `12-15` 到期（剩 2 天）。 |
| **2026-12-12** | 🔄 1017 路由补核 | 更新千帆、StreamLake、Pareto 与 Fortytwo 缓存读价；新增 Relace、StepFun、Vercel 的 Morph / Baseten Fast 两条路由和 Fortytwo 免费档。同步 11 行成本图与计算器，区分 Go 额度和 Console 账单。 |
| **2026-12-12 09:37** | ✂️ 精简 1B 表 + 矩阵 | 精简 `1B / 2B / 4B Tokens 预计费用` 表：去除与 Tier 1–3 重复的冗余行，**仅保留与 `cost-chart.svg` 一一对应的 11 家代表厂商**并严格按 1B 成本升序排列；同步更新 `cost-chart.svg` 百度千帆至 `$30.79`（`-67.1%`），并将决策矩阵第 6 行更新为 `BazaarLink` / `OpenCode Free` / `Perplexity` / `packet.ai` / `Numes`。 |
| **2026-12-12 09:30** | 📐 全表排查排序 | 排查 Tier 1–3 与 `index.html` 全部分档边界及排序：修正 **Tier 3** 中 `Fireworks AI` / `LLM Gateway` / `OrcaRouter` / `Fortytwo Network` 排序位置，严格按 `1B` 成本升序排列（`OpenCode` 与 `Fireworks Ultra-fast` `$374.52` 置底）。 |
| **2026-12-12 09:28** | 📐 分类与补价 | 补齐 **SlashModel**（`$0.199/$0.004*/$0.793`，`1B=$61.98*`）与 **BazaarLink**（`$0.20/$0.03/$0.40`，`1B=$64.65`，另含 `0731free` 与去审查 `1017-abliterated`）具体单价并移入 **Tier 2**；补齐 **Runcrate** `DeepSeek V4.1 Flash 1017` 免费额度说明；将原混合表拆分为 **🇨🇳 国内人民币** / **🎁 海外免费与订阅** / **🧰 客户端与宿主目录** 三张清晰子表。 |
| **2026-12-12 09:22** | ➕ 新增 3 家 + 活动 | 新增 **APIMaster**（`$0.1575/$0.003*/$0.630`，`1B=$49.03*`，`$1` 起充支持 USDT/epay，称不长期留存正文）、**SlashModel**（新客试用金 + `$10` 起充，OpenAI/Anthropic 双协议故障切换）与 **BazaarLink**（免绑卡免费层 `10 RPM/60 单位天`，✅ 支持 `ZDR Key Mode` + 东京节点避开大陆中转）；另记 `12-11` OpenAI 推出 ChatGPT Pro/Business 订阅送等额 API 额度、OpenRouter 充 `$10` 解锁 `:free` `1,000 次/天`。 |
| **2026-12-12** | 🔄 官网复核 / 文档修正 | 将 Sail 每百万 token 报价归回 Tier 1 单价表，保留总价对比与原榜单；补充 Sail 直连档位与留存范围，将 OpenRouter 模板改用端点 slug，并明确 `ZDR only` 设置。 |
| **2026-12-11** | 🔄 官网复核 | 刷新 OpenRouter Sail Research 固定 1017 快照至 `$16.58/1B`（未计充值费），同步图表与计算器；更正 OpenScale 思考档位、与 MOAT GLM 的纯按量对照，分清 Morph 直连数据留存与中转 ZDR 证据。 |
| **2026-12-11 09:26** | ➕ 新增 + 刷新 | 补充 **Inference.net**（标准 `1017` `$0.080/$0.007/$0.635`，`1B=$45.34` 归入 Tier 2；另有 Cyber 去审查变体 `$0.30/$1.00`，`1B≈$84.49*` 归入 `🔓 去审查专版`；✅ 原生节点默认 ZDR + 美国本土锁定 `us.api.inference.net`）；**MartLLM** `12-11` 地板刷新为 `$0.00637/$0.027`（`1B=$2.39`）；**OpenGateway Eco** 维持稳定。 |
| **2026-12-10 12:33** | 📐 排版精简重构 | 将 **`1B / 2B / 4B 预计费用`** 与 **`🔓 去审查专版`** 大幅上提至核心主表前后并增加高亮入口；**Tier 1 / 2 / 3 各保留 Top 10 直接展示**，其余节点与 **服务商背景档案** 折叠进 `<details>`；`index.html` 同步高亮 `🔓 去审查专版` 筛选按钮。 |
| **2026-12-10 12:22** | 🔓 去审查专版 + TryMorse | 新增 **TryMorse**（`trymorse.ai`，Watermark Labs, Inc.：`$0.30/$1.20` 及 **Ultra `$499/月` 不限量**，✅ Private ZDR / AWS Nitro TEE 硬底线）；新增 **「🔓 去审查版（Uncensored / Abliterated）DeepSeek V4.1 Flash 节点对照」** 专题（收录 Refuseless / Experiential Labs / OpenUncensored / NEAR AI / TryMorse / Venice AI / TrustedRouter / Chutes TEE / MartLLM Uncensored），并在 `index.html` 增加 `🔓 去审查专版` 筛选标签入口。 |
| **2026-12-10** | 🔄 官网复核 | 刷新 OpenRouter 路由价；补 Cohere/Cloudflare/Fireworks Spot Flex、OpenCode 免费及按量、Fireworks 直连高速；核对 OpenScale / Experiential Labs 留存、腾讯云别名迁移、百炼首购及 Perplexity / packet.ai 免费条件；另补 UnoRouter 固定版动态按量/免费版许可及 NanoGPT Auto (ZDR) 固定型号价。挂报价并非账户扣费。 |
| **2026-12-10 09:57** | 🔄 价格刷新 | **MartLLM** `12-10` 实查地板价再下探至 **`$0.006 / $0.000511* / $0.0234`**（`1B=$2.18`，`-97.7%`，区间 `$0.006–$0.00785`）；**OpenGateway Eco / UltraFast** 与 **Nous Portal**（`$0.14/$0.54`）维持稳定；同步将 **Straitly**（✅ 默认 ZDR，`$28.09/1B`）补入决策矩阵。 |
| **2026-12-09 18:29** | 🔄 补充与更新 | **Straitly** 核实**默认开启 ZDR**（`$5` 起充零月费，24h 恒定 `$28.09/1B`）；新增 **OrcaRouter**（`0%` 加价聚合 200+ 模型，Hacker `$0/月`、Team `$499/月`，✅ 支持 ZDR 强制路由与区域驻留）；**Morph API** 补齐 **Morph Ultra `$200/月`**、旗舰 **Fast Apply**（`10.5K tok/s`）及 **SOC 2 Type II / ISO 27001 / GDPR**（默认 30 天留存）。 |
| **2026-12-09 10:30** | 🔄 拆出 Fireworks + 刷新 | **Fireworks AI** 从合并行独立拆出：标明 `1017` Flex/Spot 半价档（`$0.15/$0.003/$0.60`，`1B=$46.82`）、Standard（`$93.63`）及 Priority 档（`$117.04`），明确✅ **开源模型默认 ZDR**（SOC 2 Type 2 / ISO）；补充 **modelsell.com**（`modlesell.com`）为模型比价目录（非直接 API 网关）；**MartLLM** `12-09` 地板刷新为 `$0.00785/$0.0354`（`1B=$2.95`）。 |
| **2026-12-08 18:17** | 🔧 实测纠偏 | 经实测纠偏 **50X AI**：移除此前第三方汇总站传闻的“新注册自动送 `$100` 欢迎额度”表述（`50x.energy` 官网未作该承诺，实测注册后无自动到账），并从零成本推荐行中移除。 |
| **2026-12-08 23:49** | 📐 分档调整 | DeepRelay 按量 1B `$18.73` 低于 Tier 2 下限，移入 Tier 1（位于 50X AI 与 OpenRouter · Ambient 之间），并删除 Tier 2 原行。 |
| **2026-12-08 23:45** | 🔧 DeepRelay 计费纠偏 | 按 `2026-12-08` 官网 pricing 页更正 **DeepRelay.ai**：按量价改为错峰 `$0.06/$0.0012/$0.24`、高峰 `$0.12/$0.0024/$0.48`（1B 为 `$18.73` / `$37.45`）；订阅包改写为 Base `$0.99`、Plus `$4.99` 并更正倍率（Kimi ×30、GLM ×12、GLM Flash ×1.75）；将「缓存全额计费」限定为包月额度内，按量缓存按缓存价计费。 |
| **2026-12-07 21:11** | 🔄 决策矩阵同步 | 按今日新增节点同步更新 `README.md` 选型决策矩阵：第 5 行（强隐私 ZDR）补入 **50X AI**（`$15.42*` ZDR + `$100` 额度）与 **Entrim**（欧盟 GDPR/DPA 默认内存 ZDR）；第 6 行（零成本/备用）补入 **Perplexity**（12-15 前 `$0`）、**packet.ai**（12-16 前 `$0`）、**Numes `:free`** 与 **Experiential Labs Free**（1M/天）。 |
| **2026-12-07 17:52** | ➕ 新增 4 家平台 | 补充 **Entrim**（欧盟斯洛文尼亚自建 `1017`，`$0.20/$0.005/$0.80`，`1B=$63.28`，✅ 默认内存 ZDR + GDPR/DPA）、**OfoxAI**（`0%` 平台费三协议聚合，`$0.30/$0.006/$1.20`，`1B=$93.63`，✅ 零正文留存）、**Experiential Labs**（Free `$0` / Pro `$20` 打包 `DS V4.1 Flash` + 0% 加价，✅ `ZDR-only` 路由 + 去审查变体）与 **Runcrate**（API + 按秒 H100/A100/L40S 统一余额，公开列 `V3.2` `$0.273/$0.399`，ZDR 需在控制台核实）。 |
| **2026-12-07 12:08** | ➕ 新增 9 家网关 | 基于 X / 生态检索补充 9 家平台并明确价格与 ZDR：**50X AI**（`$0.030/$0.003*/$0.200`，`1B=$15.42*`，送 `$100`，✅ ZDR）；**packet.ai**（`12-16` 前 `$0` 免费，后 `$0.23/$0.85`，131K）；**Kado**（Managed Free 品牌赞助，❌ 非 ZDR）；**TokenRouter**（固定订阅 + 0% 加价）；**Requesty**（上游 `+5%`，支持企业 ZDR）；**LLM Gateway**（0% 加价，免费档仅存元数据/SOC 2）；**RelayRouter**（0% 平台费、大陆直连、零训练）；**HiAPI / TokenMoo**（预付多模型聚合，ZDR 待核实）。 |
| **2026-12-07 11:52** | ➕ 新增 + 刷新 | **新增 SrotGateway**（`srotgateway.com`，印度新德里 ChromByte 运营）：原生 INR 计价折算约 `$0.0183 / $0.0022 / $0.177`（`1B=$12.47` 归入 Tier 1），`₹50` 起充、验证送 `₹10`、默认 `60 RPM / 10 并发`，端点为 `deepseek-v4.1-flash-fast`（非 `1017` 固定标识）。<br>**价格变动**：**Nous Portal** 80% off 促销**已结束**，标准 `1017` 回调至 `$0.140 / $0.540`（`1B≈$42.61*` 移入 Tier 2），另列 Batch `$0.04/$0.15` 与 TEE `$0.30/$1.20`；**MartLLM**（`$2.88/1B`）、**OpenGateway Eco**（64 并发上限）、**UltraFast**（`17:00` 起高峰 `-30%`）与 **OpenScale** 维持核查更新。 |
| **2026-12-06 10:15** | 🔄 数据刷新与格式统一 | **价格实查**：`Nous Portal` 80% off（`$0.030/$0.120`）于 `12-06` 实查**仍在继续**；`MartLLM` 地板价维持 **`$0.00745 / $0.0348`**（`1B=$2.88`）；`OpenGateway Eco` 稳固、补充 `UltraFast` 分时说明（跳过思考 ~`848 tok/s`，**KST `00:00–10:00` / BJT `23:00–09:00` 及周末全天 `-70% off`**，`1B=$28.09`）；`OpenScale / DeepSeek 官方` 维持稳定。<br>**格式统一**：清理全仓过时 `🆕` 标记与历史新增前缀，将 `Tier 2` 严格按 `1B` 成本升序重排，将 `Tier 3` 对齐为 7 列并显式拆出 `ZDR 与数据处理状态`，统一国内/免费表及 `index.html` `notes` 表达口径，并修正避坑 #6 中 `MartLLM` 地板引用。 |
| **2026-12-05 10:14** | 🔄 价格核查刷新 | **MartLLM** `1017` 地板价更新为 **`$0.00745` 输入 / `$0.0348` 输出**（`1B=$2.88`，`-96.9%`）；**Nous Portal** 80% off 促销（`$0.030/$0.120`）于 `12-05` 实查**仍在继续**（随时可能调回原价）；**OpenRouter** 新增 `:batch`（约 `$0.05/$0.15`）与 `:tee`（硬件 TEE ZDR）专用变体；**OpenGateway Eco / OpenScale / DeepSeek 官方**维持稳定。 |
| **2026-12-04 12:29** | 🔄 交叉核实主体 | 结合 [ai-subscription/docs/coding-plans.md](https://github.com/jundestiny-bit/ai-subscription/blob/main/docs/coding-plans.md) 修正并精确了 **Cindy**（上海心动公司港股 `02400`）、**OpenScale**（印尼/新加坡 Gery Nugraha）、**OpenGateway**（Sionic AI, Koh Seok-hyun）、**Infron**（Lawrence Xu & Andrew Zheng）、**Token Harbor**（新加坡 `TH TECHNOLOGY PTE. LTD.`）、**DeepRelay**（特拉华 `Deeprelay, Inc.`）、**MartLLM**（`MartLLM, Inc.`）、**CommandCode**（`Langbase, Inc.`，含下午延迟反馈）、**NanoGPT**（`NanoGPT LLC`）与 **Fortytwo**（Ivan Nikitin）主体档案（本仓库聚焦高性价比 API 中转站，不收录纯 Coding Plan 订阅）。 |
| **2026-12-04 12:23** | 📚 档案补全 | 为全部 **35+ 家**服务商补齐 **归属阵营 · 注册主体（官网/考证） · 核心供应链/社区特征** 背景档案（覆盖 OpenScale/AFG Ventura、OpenGateway/Sionic AI、Nous Research、Engy/Hanlin AI SN53、Chutes Global Corp、Numes/Floating Point Systems、DeepRelay/SilentLake、Straitly、NanoGPT 及国内大厂主体），同步更新 `index.html` 表格副标题与全字段搜索。 |
| **2026-12-03 14:20** | ➕ 新增平台与工具 | 新增 **Perplexity**（Orchestrator API `perplexity/deepseek-v4.1-flash` 至 `2026-12-15` 前限时免费）、**Numes**（支持 `zdr: true` 与不回退扣费的 `:free` 档）、**Cindy.app**（开源客户端 BYOK + 8 折月付托管额度）、**DeepAI**（Free 仅网页无 API / Pro `$9.99/月` 按条包量非 Token 计费）、**Railway**（云宿主平台，用于自建 LiteLLM 代理而非直接售卖 Token）；`Token Harbor` 仓库已有收录本次未重复新增。 |
| **2026-12-03 09:42** | 🔄 价格核查刷新 | **MartLLM** `1017` 实时地板价进一步下探至 **`$0.00745–$0.00785` 输入 / `$0.0348–$0.0354` 输出**（中位约 `$2.92/1B`，较 `12-02` 的 `$4.49/1B` 更低，波动区间 `$2.92–$4.49`）；**OpenGateway UltraFast** 恢复 **`-70% off`**（`$0.090/$0.360`，`1B=$28.09`，伴随分时调度）；**Nous Portal** `$0.030/$0.120` 促销确认仍有效（距预计 `12-04` 截止剩余约 1 天）；**OpenGateway Eco / OpenScale / DeepSeek 官方**维持稳定。 |
| **2026-12-02 14:00** | ➕ 新增中转 | **新增 Fortytwo Network**（`fortytwo.network`）：`1017` 报价 `$0.300 / $0.014 / $1.200`（`1B=$100.47`）；标明**优势**（默认 ZDR、Swarm 共识中间开销免计费、零月费）与**缺点**（缓存读 `$0.014` 贵于官方高峰、去中心化首字延迟偏高、模型较少）。 |
| **2026-12-02 13:35** | ➕ 新增中转 | **新增 Infron.ai**（原 OneRouter）：`1017` 折扣池下限 `$0.120/$0.0024/$0.300`（`1B=$28.45`），标准均价 `~$0.16/$0.01/$0.67`；支持 `provider.zdr: true`、**TEE 机密计算**及欧美节点锁定与免费 BYOK；需注意 `5%+$0.35` 充值费及 `:free` 需 `$5` 最低余额。 |
| **2026-12-02 13:15** | ➕ 新增厂商 + 刷新 | **新增 DeepRelay.ai**（订阅 `$0.99–$4.99/月`、错峰按量 `$0.045/$0.18`，已明确标出**优势**与**缓存全额计费/高倍率/ZDR 未核实等缺点**，在 90% 缓存 Agent 下 1B 实算达 `$51.75`）；**刷新 MartLLM**：通用 `v4.1-flash` 市场均价上浮至 `~$0.0494/$0.1839`（最低单仍探底 `$0.00785/$0.0354`），`1017` 固定快照维持 `$0.0128/$0.0568`；**OpenGateway Eco / Nous Portal / DeepSeek 官方**确认维持不变。 |
| **2026-12-02 02:01** | 🔍 复核与避坑补充 | 全量复核 Tier 1 主力报价：**MartLLM**（`$0.0128/$0.0568`）、**OpenGateway Eco**（`$0.03/$0.12`）、**OpenScale Standard**（`$0.06/$0.24`）、**NagaAI**（`$0.0225/$0.125` 起）、**Engy**（`$0.06/$0.24`）及 **DeepSeek 官方**均维持稳定；**新增避坑**：① **LLMTR** 默认 `deepseek/deepseek-v4.1-flash-1017` 路由实为 `$0.20/$0.60`，必须指定 `engy/deepseek-v4.1-flash-1017-engy`；② **OpenScale** 另有 Fast 档（`$0.28/$1.10`），勿误选；③ **Nous Portal** 10 天促销进入最后约 2 天（预计 `12-04` 截止）。 |
| **2026-12-01 10:50** | 🔄 价格核查刷新 | **OpenGateway Flash Eco** 升级为**官网已核实**（常驻 `90% off`，`$0.030/$0.0006/$0.120`，且官网确认 `>256K` 2× 计费）；**OpenGateway UltraFast** 调整为 **`50% off` 促销**（`$0.150/$0.003/$0.600`，`1B=$46.82`，替代旧附件 `-70%/-30%` 分时价）；**OpenRouter · Sail Research** 监测到上浮波动（`$0.05–$0.101` / `$0.15–$0.30`），已标风险提示；**阿里云百炼**新客 `¥19.5` 活动于 `11-30` 到期，恢复 `¥39/月`；**Nous Portal** 确认 `$0.030/$0.120` 促销仍有效。 |
| **2026-12-01 10:45** | ➕ 新增中转渠道 | 新增 **MartLLM**（Tier 1 实时竞价 `$4.49/1B`，标明 `5.5%+$0.50` 充值费及非 ZDR 风险）与 **CrowLLM**（付费 `1017` 对齐标准价 `~$0.30/$1.20`，`:free` 不含 `1017`）。 |
| **2026-12-01 00:10** | ➕ 扩展对比矩阵 | 合并 **DeepSeek 国际站 USD 基准**、**FlexAI**、**Morph**、**火山引擎方舟**、**硅基流动**、**PPIO / 模力方舟**及海外一线标准牌价对照组（Together / Fireworks / Nebius / Novita / Baseten）。 |
| **2026-11-30** | 🗂️ 基准建档 | 建立 `DeepSeek V4.1 Flash 1017` 核查主表与 `1B / 2B / 4B`（95/5 · 90% 缓存）统一算账口径，纠正早期附件中关于 Baidu Qianfan `-83%`（实为 `47% off`）、ZDR 与无限套餐的过时表述。 |

---

## 🔗 官方及核查参考资料

- **DeepSeek 官方**：[模型与价格](https://api-docs.deepseek.com/zh-cn/quick_start/pricing/)
- **OpenCode / Fireworks 高速路线**：[Console 模型价格](https://opencode.ai/docs/console/models/#pricing) · [OpenCode Ultra Fast 固定底模元数据](https://raw.githubusercontent.com/anomalyco/models.dev/dev/providers/opencode/models/deepseek-v4.1-flash-ultra-fast.toml) · [Fireworks 直连 GA](https://fireworks.ai/blog/ultra-fast-now-generally-available)
- **OpenScale**：[定价](https://openscale.so/pricing) · [版本表](https://openscale.so/models/deepseek-v4.1-flash) · [迁移公告](https://openscale.so/changelog) · [Unlimited](https://openscale.so/unlimited) · [数据留存](https://openscale.so/docs/data-retention) · [Batch](https://openscale.so/docs/batch)
- **OpenGateway**：[活动页](https://opengateway.ai/promo) · [UltraFast 模型页](https://opengateway.ai/models/deepseek/deepseek-v4.1-flash-ultrafast) · [UltraFast 计费](https://opengateway.ai/docs/gateway/ultrafast) · [隐私政策](https://opengateway.ai/legal/privacy-policy)
- **Command Code MOAT**：[MOAT 文档](https://commandcode.ai/docs/moat) · [会员价格](https://commandcode.ai/moat) · [ZDR 说明](https://commandcode.ai/docs/resources/zdr)
- **OpenRouter**：[1017 节点实时价格](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017) · [平台费率](https://openrouter.ai/pricing) · [Provider 路由控制](https://learn.openrouter.ai/courses/control-routing/provider-selection)
- **超低价新锐节点**：[Nous 促销页](https://portal.nousresearch.com/models?onSale=1) · [Nous 活动报道](https://news.sulat.com/2026/11/24/nous-portal-deepseek-flash/) · [SrotGateway](https://srotgateway.com/) · [ModelDirectory 缓存目录](https://www.modeldirectory.dev/models/deepseek-v4-1-flash-1017) · [NagaAI 1017](https://naga.ac/models/deepseek/deepseek-v4.1-flash-1017) · [LLMTR Engy 文档](https://llmtr.com/docs/en/gateway/engy/) · [Engy 定价](https://engy.ai/docs/get-started/models-and-pricing) · [Engy 隐私](https://engy.ai/docs/using-the-api/data-retention) · [relay.fast 1017](https://relay.fast/pricing/deepseek-v4.1-flash-1017) · [BoostRail](https://www.boostrail.com/zh/models/deepseek-v4-1-flash-1017/) · [Token Harbor](https://tokenharbor.ai/models/deepseek-v4.1-flash-1017) · [Straitly](https://straitly.ai/use-cases) · [Chutes 1017](https://chutes.ai/app/chute/chutes-deepseek-ai-deepseek-v4-1-flash-1017) · [NanoGPT](https://nano-gpt.com/pricing)
- **2026-12-01 / 12-12 补充云厂商、中转与主体考证**：[中转背景交叉核验参考](https://github.com/jundestiny-bit/ai-subscription/blob/main/docs/coding-plans.md) · [APIMaster](https://apimaster.ai/) · [SlashModel](https://slashmodel.com/) · [BazaarLink](https://bazaarlink.ai/) · [Inference.net](https://inference.net/) · [TryMorse](https://trymorse.ai/) · [Venice AI](https://venice.ai/) · [NEAR AI](https://near.ai/) · [OrcaRouter](https://orcarouter.ai/) · [Entrim](https://entrim.ai/) · [Experiential Labs](https://experientiallabs.ai/) · [OfoxAI](https://ofox.ai/) · [Runcrate](https://runcrate.ai/) · [50X AI](https://50x.energy/) · [packet.ai](https://packet.ai/) · [Requesty](https://requesty.ai/) · [LLM Gateway](https://llmgateway.io/) · [RelayRouter](https://relayrouter.io/) · [TokenMoo](https://tokenmoo.com/) · [HiAPI](https://hiapi.ai/) · [Kado](https://kado.so/) · [TokenRouter](https://tokenrouter.io/) · [Perplexity API](https://www.perplexity.ai/) · [Numes](https://numes.ai/) · [Cindy.app](https://cindy.app/) · [DeepAI](https://deepai.org/) · [Railway](https://railway.com/) · [Fortytwo Network](https://fortytwo.network/) · [Infron.ai](https://infron.ai/) · [DeepRelay.ai](https://deeprelay.ai/) · [MartLLM](https://martllm.com/) · [CrowLLM](https://crowllm.com/) · [SiliconFlow](https://siliconflow.cn/) · [Together AI](https://www.together.ai/) · [Fireworks AI](https://fireworks.ai/) · [Nebius Token Factory](https://nebius.com/) · [Novita AI](https://novita.ai/) · [FlexAI](https://flex.ai/) · [Morph](https://morphllm.com/) · [Baseten](https://www.baseten.co/)
- **2026-12-16 动态报价与活动复核**：[OpenRouter 1017](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017) · [Vercel 1017](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1017) · [OpenCode Go 额度](https://opencode.ai/inference/go/v1/models) · [OpenKodo 新规](https://openkodo.ai/announcements/plan-upgrade-2026-12) · [腾讯云限时优惠](https://cloud.tencent.com/document/product/1823/140042) · [packet.ai 计费](https://dash.packet.ai/docs/token-factory-billing)
- **2026-12-15 补充 `1214` 迁移与到期核查**：[OpenRouter 1214](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214) · [Vercel 1214](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1214) · [PPIO 1214](https://ppio.com/model/deepseek/deepseek-v4.1-flash-1214) · [packet.ai Free](https://packet.ai/token-factory-free)
- **2026-12-14 补充独立中转与免费层**：[AI/ML API 1017](https://aimlapi.com/models/deepseek-v4-1-flash-1017) · [TokenRouter 1017-free](https://www.tokenrouter.com/models/deepseek/deepseek-v4.1-flash-1017-free/) · [APInex](https://apinex.bond/models/free-deepseek-v4-1-flash) · [SandBase](https://www.sandbase.ai/models/deepseek/deepseek-v4.1-flash-free) · [Freebuff](https://freebuff.com/) · [Oathbreaker](https://huggingface.co/blog/Oathbreaker-AI/uncensored-deepseek-api) · [Doubleword](https://api.doubleword.ai/)
- **2026-12-13 补充 1017 分档与赠额核查**：[Together 目录](https://docs.together.ai/docs/serverless/models) · [美国区推理](https://docs.together.ai/docs/serverless/geo-specific-inference) · [Together ZDR](https://docs.together.ai/docs/zero-data-retention) · [OpenRouter 1017](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017) · [Vercel Relace](https://vercel.com/ai-gateway/models/providers/relace) · [Vercel Fast](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1017-fast) · [Vercel Ultrafast](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1017-ultrafast)
- **2026-12-13 补充网关与目录**：[Vercel AI Gateway 1017](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1017) · [LiteLLM deepseek-v4.1-flash](https://models.litellm.ai/models/deepseek-v4.1-flash) · [LiteLLM deepseekv4.1-flash](https://models.litellm.ai/models/deepseekv4.1-flash) · [BoostRail Models](https://www.boostrail.com/models/) · [OpenRouter Batch](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017:batch) · [UplinkSwitch](https://uplinkswitch.ai/) · [CoralBricks](https://www.coralbricks.ai/) · [OrcaRouter Free](https://www.orcarouter.ai/models/deepseek/deepseek-v4.1-flash-free) · [Helve](https://helve.dev/) · [OpenCheap](https://opencheap.si/)
- **免费额度与国内云**：[UnoRouter 免费版](https://unorouter.com/en/blog/free-deepseek-api-key) · [魔搭 1017](https://modelscope.cn/models/deepseek-ai/DeepSeek-V4.1-Flash-1017) · [阿里云百炼 Token Plan](https://help.aliyun.com/en/model-studio/token-plan-personal-overview) · [华为云 MaaS Token Plan](https://support.huaweicloud.com/Token-plan-maas/MaaS%E6%A8%A1%E5%9E%8B%E5%8D%B3%E6%9C%8D%E5%8A%A1%20Token%20Plan-pdf.pdf) · [腾讯云 TokenHub](https://cloud.tencent.com/product/tokenhub)
