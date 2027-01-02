<div align="center">

# 🔄 DeepSeek V4.1 Flash `1017` → `1214` 全网迁移追踪

**官方 `1214` 发布动态、别名切换状态与第三方推理平台迁移进度雷达**

[![Target](https://img.shields.io/badge/Migration-1017%20%E2%86%92%201214-2563eb?style=flat-square)](https://api-docs.deepseek.com/zh-cn/updates/)
[![Updated](https://img.shields.io/badge/Last%20Checked-2027--01--02%2010%3A40%20UTC%2B8-16a34a?style=flat-square)](#二迁移进度总览按状态分类)
[![Back](https://img.shields.io/badge/%E2%AC%85%EF%B8%8F%20%E8%BF%94%E5%9B%9E%E4%B8%BB%E6%A6%9C-ChainLLM%20README-0ea5e9?style=flat-square)](./README.md)
[![Calculator](https://img.shields.io/badge/GitHub%20Pages-%E4%BA%A4%E4%BA%92%E5%BC%8F%E6%88%90%E6%9C%AC%E8%AE%A1%E7%AE%97%E5%99%A8-f59e0b?style=flat-square)](https://jundestiny-bit.github.io/ChainLLM/)

[⬅️ DeepSeek 主榜](./README.md) · [✨ GLM 5.4 专榜](./GLM_5_4.md) · [🏢 厂商档案](./docs/VENDORS.md) · [📝 完整日志](./CHANGELOG.md) · [🌐 在线计算器](https://jundestiny-bit.github.io/ChainLLM/)

</div>

---

> [!IMPORTANT]
> **追踪口径说明（截至 `2027-01-02 19:00 UTC+8`；含 01-02 晚间复核）**：
> - `DeepSeek-V4.1-Flash-1214` 于 `2026-12-14` 发布；本页按状态分类追踪，**目录报价不代表账户实测**，且不把衍生去审查版计作标准快照。
> - **快捷跳转**：[官方动态](#一deepseek-官方-1214-动态与别名--下线规则) · [迁移总览](#二迁移进度总览按状态分类) · [聚合平台](#31-聚合与路由平台) · [直连推理云](#32-海外直连--自托管推理云) · [订阅与钱包](#33-订阅钱包与临期渠道) · [国内云大厂](#34-国内云大厂)
> - **状态标签**：`✅ 已上线 1214` · `🔄 别名已切` · `📋 官方目录` · `⏳ 待上线` · `📌 仍锁定 1017` · `🔍 未见公开声明`。

---

## 一、DeepSeek 官方 `1214` 动态与别名 / 下线规则

- **迁移状态**：`✅ 已上线 1214` · `🔄 别名已切`
- **官方来源**：[中文更新日志](https://api-docs.deepseek.com/zh-cn/updates/) · [英文更新日志](https://api-docs.deepseek.com/updates/) · [官方定价](https://api-docs.deepseek.com/zh-cn/quick_start/pricing/) · [Hugging Face 权重](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)（同步开源至 ModelScope，MIT 协议）
- **核心变更**：
  1. **发布与别名切换**：`2026-12-14` 正式发布 **`DeepSeek-V4.1-Flash-1214`**，官方网页端、App 与 API 同步切换；**API 调用名 `deepseek-flash` 已直接升级指向 `1214`**。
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
| **`✅ 已上线 1214`** | **OpenRouter** *(标准路由 + `:batch` + `:free`)* | `12-22` 复核：`:batch` **冲突已消除**（统一 `$0.045/$0.196`，Morph `$15.79` / Sail 缓存免费 **`$12.25/1B`**）；标准最低 `ModelRun` **`$15.18`** > `Hyperbolic` **`$16.39`** > `Together Spot` **`$18.73`** > `Relace Prime` **`$18.87`** > `Sail` **`$21.06`**。 |
| **`✅ 已上线 1214`** | **Vercel AI Gateway、Inference.net 直连** | Vercel 列 12 家供应商，逐项 `Free Credit: No`；Inference.net 直连 **`$37.64/1B`**，与 Vercel 路由分列。Vercel Token Pass 已切换，订阅额度与回退规则见 §3.3.1；`12-24` 补录独立 Fast `$156.05/1B`、Ultrafast `$117.04/1B`（公开目录）。 |
| `✅ 已上线 1214` | **B.AI** | 无后缀仍为 `1017`，需显式指定 `1214`。两版限时五折，优惠不足时可能整笔按原价计费。 |
| **`✅ 已上线 1214`** | **UnoRouter、MartLLM、NagaAI** | 各有独立 `1214` 型号页；按页面低价分别约 **`$3.71` / `$5.15` / `$11.75`** 每 1B（`12-20` 复核 `MartLLM 1214` 最低挂价再降至 `$0.0153/$0.000306/$0.0687`），非稳定成交价或 ZDR 保证。 |
| **`✅ 已上线 1214`** | **PPIO 派欧云、火山引擎方舟、国家超算互联网 SCNet** | `PPIO`、`火山引擎方舟` 已上线 `1214` 详情页；`12-20` 新收录 **SCNet** 上线 `DeepSeek-V4.1-Flash-261214`（年末至 `12-31` 新客 `¥0.10/1亿 tokens`）。 |
| **`✅ 已上线 1214`** | **OpenGateway UltraFast / Eco / Autoroute、Engy、Doubleword、SrotGateway、OrcaRouter、Infron.ai、EmpirioLabs AI、Requesty、Netlify AI Gateway、MixRoute、RouterPlex、DeepRelay.ai、Ofox AI、Straitly** | `OpenGateway Eco` 维持 `$9.36/1B`、`UltraFast` 已于 **`12-21 09:00 UTC+8` 切回 `-30%`**（`$65.54/1B`），并确认 `autoroute`（Eco→UltraFast 故障切换）；**Straitly** 新确认上线 `1214`；**DeepRelay.ai** 上线 `1214`（`$18.73`）；**Ofox AI** 主体 `NICE TALK PTE. LTD.`（`12-21 00:00` 周末窗口结束）；**MixRoute** 主体 `MixRoute AI Pte. Ltd.`。 |
| **`✅ 已上线 1214`** | **AIHubMix、TeamoRouter、Runware 直连、Qveris、Verda Inference、AnyRouter、Morph 直连、BazaarLink** | `AIHubMix` `1214` 70% off 至 `Dec 30 21:00 GMT-8`（默认 `$15.13/1B`，`Pareto` 错峰 **`$13.18/1B`**）；**Morph 直连** 上线 `morph-dsv41flash-1214`（`$58.24/1B`）+ `abliterated`（`$114.15/1B`）且 `latest` 已切；**BazaarLink** 上线 `1214 Abliterated Fast`（`$0.24/$0.90`）。 |
| **`✅ 已上线 1214`** | **Fireworks AI、TokenRouter、AI/ML API、CoralBricks、SandBase、Concentrate.ai、Baseten、You.com Inference Router、xPrivo API** | `12-21 19:15` 新增 **You.com Inference Router**（`1214` 限时 60% off **`$37.45/1B`**，100% US+ZDR+0% 平台费+99.9% SLA）与 **xPrivo API**（圣诞 `-57%` `12-18~12-26 CET`，EU/GDPR/ZDR，分项单价待核）；`TokenRouter` 赠券排除 DS Flash。 |
| **`✅ 已上线 1214`** | **Cloudflare Workers AI** | `2027-01-02` 复核：定价页（`12-23` 更新）与文档中 **`1214` 与 `1017` 双版本并存**（均 `$0.30/$0.006/$1.20` = `$93.63/1B`），未见 `12-28` 后移除 `1017` 的确认公告。 |
| **`✅ 已上线 1214`** | **UplinkSwitch** | `12-27` 新上线 `deepseek-v4.1-flash-1214`（`$132.62/1B`）与 `1214-abl`（`$428.48/1B`），与无后缀 / `1017` 并存。 |
| **`✅ 已上线 1214`** | **Fortytwo Network、Abliteration.ai** | `12-26` 确认 **Fortytwo** `1017` 已退役并重定向至 `1214`（保留至 `2027-01-22 12:00 UTC`）；**Abliteration.ai** `large-flash-v2` 已切 `1214`。 |
| **`✅ 已上线 1214`** | **FenrirOne (假日礼)、Sail Research / Pareto / Relace / Wafer 直连、Entrim、LLMTR (动态)、模力方舟 (MoArk)、Numes (去审查)、APInex、SayGM、FlexAI、CanopyWave、Databricks、Weights & Biases** | `12-23` 新增：**SayGM**（Intel TDX 网关 + USDC，`$28.93*/1B`）、**FlexAI**（`$0.088/待核/$0.698`）、**CanopyWave**（`$93.63/1B`）、**Databricks**（**`$78.00/1B`**，`-31.7%`）、**W&B**（`$46.82/1B`）、**Crusoe**（目录 `$93.54/1B`）；**EmpirioLabs** 补全缓存读 **`$35.11/1B`**；**FenrirOne** `$8/1B` 至 `12-31 23:59 UTC+7`。 |
| `✅ 已上线 1214` | **RouterPlus、LLM Gateway、EvoLink、Novita、NanoGPT** | 已见官方 `1214` 路线，部分与 `1017` 并存。 |
| `✅ 已上线 1214` | **Together Serverless、Modal、Perplexity Orchestrator** | Together 直连 FP4；Modal 直连标准和 Fast 与网关报价分列；Perplexity `1214` 为独立付费 ID。 |
| `✅ 已上线 1214` | **Fireworks Serverless、Inworld、Ollama Cloud** | 可用独立 `1214` ID；Fireworks `12-22` 发布 Flex / Spot / Flex Spot，其中 Flex Spot `$18.56/1B`，详见 §3.2。Ollama 的 `:cloud` 与 `:1017-cloud` 目录摘要相同，勿凭通用标签认定已切版。 |
| `✅ 已上线 1214` | **OpenCode Go / Console、OpenDesign 标准线、OpenKodo 套餐** | OpenCode Go 普通与 Fast、Console 四个入口均标 `1214`；OpenDesign 标准线仍列 `1214`；Eco 版本化目录另列；OpenKodo 新规两版共享额度。 |
| `✅ 已上线 1214` | **腾讯云 TokenHub、阿里云百炼、火山引擎方舟、百度千帆推理 API V2、华为云 MaaS（中国站）** | 腾讯托管与原厂直供分开计费；百炼已列按量与 Token Plan 双入口；方舟上线 `1214` 详情页；千帆确认 1M/RPM60 规格；华为云 `1214` 与 `1017` 忙闲时段不同，详见 §3.4。 |
| **`✅ 已上线 1214` · `🔄 别名已切`** | **硅基流动（SiliconFlow）** | `12-18` 官宣上线 `DeepSeek-V4.1-Flash（1214）`，原 `1017` 直接升级且调用不变；同步登录 OpenRouter `1214`（Provisional `$23.41/1B`）。 |
| `📋 官方目录` | **Chutes、AI 速汇、Nous Portal、Kilo、DeepInfra、Command Code 普通版** | 官方目录明确列 `1214`（`Chutes` 目录价更新为 `$0.35/$0.049/$1.40`，在 OR 有 `1214` 路线）；直连未实测。 |
| `🔄 Standard / Fast 已切 1214` | **OpenScale** | `12-25` 公告 Fast 切至 `1214` 且单价不变；两档均为滚动别名，Lite 仅含 Standard。 |
| `📋 官方目录` | **OpenDesign Eco 1214、Tinfoil 直连 / OpenRouter `:tee`** | OpenDesign 新列显式 `deepseek-v4.1-flash-eco-1214`，与无版本号 Eco 分列；Tinfoil 直连及 OR Tinfoil 供应商报价均 `$138.05/1B`。详见 §3.1 / §3.3。目录非调用验证。 |
| `🔍 未见公开声明` | **OpenDesign 无版本号 Eco、Command Code Fast / Ultrafast** | 见 §3.3。已有产品或报价不代表已确认底模为 `1214`。 |
| **`📌 仍锁定 1017`** | LLMTR（Engy 路由需显式指定 `1017` 别名）、50X AI、Kado（社区测试未官宣）、ModelScope（`1017` API 页） | 仅列尚未确认 `1214` 的直连渠道；`Fortytwo Network`（已切 `1214`，`1017` 重定向至 `2027-01-22 12:00 UTC` 后 `404`）、`Entrim`、`UplinkSwitch`、`APInex` 已移入上方。 |
| **`🔍 未见公开声明`** | Conifer、Helve | 暂未检索到 `1214` 上线或切换公告（`packet.ai` 已于 `2027-01-02` 确认上线 `1214` 移入上方；`硅基流动` 与 `华为云 MaaS` 已移入上方）。 |

---

## 三、分平台追踪明细

### 3.1 聚合与路由平台

| 平台 | 迁移状态 | 模型 ID / 路由细节 | 保留 `1017` | 单价与备注 | 来源 URL |
| :--- | :---: | :--- | :---: | :--- | :--- |
| **OpenScale** | `🔄 Standard / Fast 已切 1214` | `deepseek/deepseek-v4.1-flash` 与 `deepseek/deepseek-v4.1-flash:fast` 均滚动更新；旧 `0910`、`1017`（含 Fast）已转接对应滚动档 | ❌ 不再保证锁版。`12-25` 公告 Fast 切 `1214`；`12-26` 两个滚动 ID 的 `hugging_face_id` 均为 `deepseek-ai/DeepSeek-V4.1-Flash-1214`，未实测推理 | 输入/缓存读/输出 USD/M：Standard `$0.06/$0.003/$0.24`（`$20.27/1B`），Fast `$0.28/$0.028/$1.10`（`$105.54/1B`）；Fast 仅按量 Key，不含在 [Unlimited](https://openscale.so/unlimited) 内。账户级 ZDR 及存储例外见[留存说明](https://openscale.so/docs/data-retention) | [公告](https://openscale.so/changelog) · [单价与版本](https://openscale.so/docs/models) · [公开目录](https://api.openscale.so/v1/models) |
| **OpenRouter** | `✅ 已上线 1214`<br>`🔄 别名已切` | `deepseek/deepseek-v4.1-flash-1214`；[latest](https://openrouter.ai/~deepseek/deepseek-flash-latest) 与 [latest:tee](https://openrouter.ai/~deepseek/deepseek-flash-latest:tee) 目录均指 `1214`，历史用量含 `1017` | ✅ 独立快照 | `2027-01-01`：`:batch` **`Morph` 调至 `$13.88/1B`**（45.1%）、`Sail` 维持 **`$12.25/1B`**（54.9%）；`:tee` 24h token 份额 `Confidential 74.6%` / `Tinfoil 25.2%` / `Chutes 0.2%`；标准路由 `Together Spot 24.2%` 居首 | [1214](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214) · [1214:batch](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214:batch) · [1214:tee](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214:tee) |
| **Tinfoil 直连 / OpenRouter · Tinfoil `:tee`** | `📋 官方目录` | 直连 `deepseek-v4-1-flash-1214`；网关 `deepseek/deepseek-v4.1-flash-1214:tee` 的 Tinfoil 供应商，不等同普通路由 | 未核 | 两者挂牌 `$0.60 / $0.01 / $1.45` = **`$138.05/1B`**（不含充值费用）；`:tee` 的 Chutes 另价 `$0.55 / $0.077 / $1.40` = `$188.09/1B`。Tinfoil SDK/Proxy 可在发送前校验证明，普通 HTTP 不自动验证；OR 先见明文、由 OR 验证上游 enclave，不是客户端端到端加密。未实测，也不据此认定独立 Verified ZDR。 | [直连](https://tinfoil.sh/models/deepseek-v4-1-flash-1214) · [OR :tee](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214:tee) · [Tinfoil 安全](https://docs.tinfoil.sh/security) · [OR 安全](https://openrouter.ai/blog/announcements/tee-encrypted-inference/) |
| **Vercel AI Gateway** | `✅ 已上线 1214` | 独立 `deepseek/deepseek-v4.1-flash-1214`，详情页列 12 家；Boundless `$0.10 / $0.002 / $0.29` ≈ `$25.71/1B` | ✅ 独立快照 | `1214` 逐上游 `Free Credit: No`，不套用 `$5` 通用赠额；留存按具体上游核对 | [上线说明](https://vercel.com/changelog/deepseek-v4-1-flash-1214-now-available-on-ai-gateway) · [1214 模型页](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1214) |
| **Vercel AI Gateway · 1214 Fast / Ultrafast** | `📋 官方目录` | `deepseek/deepseek-v4.1-flash-1214-fast`（Baseten / Modal）；`deepseek/deepseek-v4.1-flash-1214-ultrafast`（Fireworks，Public Preview） | ✅ 独立快照 | Fast `$0.50 / $0.01 / $2.00` = **`$156.05/1B`**；Ultrafast `$0.375 / $0.0075 / $1.50` = **`$117.0375/1B`**（原始目录，网页输入 `$0.38` 为舍入）；两者均不适用通用免费额度，Token Pass 选标准档且关闭 Fast。Fast 默认可回退 Standard；锁高速时设 `allowFallbackFromFast: false` 并核对 `gateway.routing.speed`，供应商另锁；不外推到 Ultrafast，目录非实测。Ultrafast 目录标 ZDR all、audited/strict audited none。 | [Fast](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1214-fast) · [Ultrafast](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1214-ultrafast) · [原始目录](https://ai-gateway.vercel.sh/v1/models) · [Fast 回退](https://vercel.com/docs/ai-gateway/models-and-providers/fast-mode) |
| **B.AI** | `✅ 已上线 1214` | `deepseek-v4.1-flash-1214`；无后缀 `deepseek-v4.1-flash` 对应 `1017` | ✅ 两版并存 | 两版限时五折。按折扣覆盖输入 / 缓存读 / 输出估算，错峰 `$0.075 / $0.0015 / $0.30` 每 1M，约 `$23.41/1B`；高峰翻倍，约 `$46.82/1B`。Chat 按错峰计；不据价格推断 ZDR。 | [版本与标准价](https://docs.b.ai/zh-Hans/llmservice/models/deepseek-v4-1-flash/) · [限额与回原价规则](https://docs.b.ai/zh-Hans/llmservice/promotions-and-pricing-notices/) |
| **UnoRouter** | `✅ 已上线 1214` | `deepseek-v4.1-flash-1214`，另有 `:free` | ✅ 独立快照 | 同一供应组 `$0.010 / $0.0003 / $0.050` ≈ `$3.71/1B`，不保证可用；`12-18` 复核 `:free` 页说明付费使用起价 `$0.018/M` 输入（完整分项待核）；部分上游可留存或训练 | [付费](https://unorouter.com/en/models/deepseek/deepseek-v4.1-flash-1214) · [免费](https://unorouter.com/en/models/deepseek/deepseek-v4.1-flash-1214:free) |
| **MartLLM** | `✅ 已上线 1214` | `deepseek/deepseek-v4.1-flash-1214` | ✅ 独立快照 | `12-20` 复核型号页（`12-17` 刷新）：最低挂价再降至 **`$0.0153 / $0.000306 / $0.0687` ≈ `$5.15/1B`**（81 卖家，近 7 天均付 `$0.0406/$0.1824`）；`1017` 挂价曾探 `$0.00614/M`，未计充值费 | [1214 型号页](https://martllm.com/models/deepseek/deepseek-v4.1-flash-1214) |
| **NagaAI** | `✅ 已上线 1214` | `deepseek/deepseek-v4.1-flash-1214` | ✅ 独立快照 | `2027-01-02 19:00` 复核：`1214` 分项最低价大降至 `$0.0181 / $0.0007 / $0.11` ≈ **`$7.82/1B`**（99.58% 3d 在线 / 127 tps，原 `$11.75`）（原 `$7.80`），不保证三项同路由成交 | [1214 型号页](https://naga.ac/models/deepseek/deepseek-v4.1-flash-1214) |
| **AIHubMix** | `✅ 已上线 1214` | `deepseek-v4.1-flash-1214` 与 `1017` 并存（1M 上下文） | ✅ 独立快照 | `12-24` 复核：`pareto-deepseek-v4.1-flash-1214` **`70% off` 已延长至 `2027-01-07 05:00 UTC`（北京 `13:00`）**，错峰 **`$13.18/1B`** / 高峰 `$26.38/1B`，默认 **`$15.13/1B`**（百度路由 `50% off`） | [1214 延期公告](https://aihubmix.com/blog/deepseek-v4-1-flash-1214-api-at-30-price-or-10-plan) · [1214 模型页](https://aihubmix.com/model/deepseek-v4.1-flash-1214) |
| **TeamoRouter** | `✅ 已上线 1214`<br>`🔄 别名已切` | `deepseek-flash-1214`、`deepseek-flash`（自动跟随）、`1017` 与 `:free` | ✅ 独立快照 | 官方价 85 折（高峰 `$79.59/1B` / 错峰 `$39.79/1B`）；OpenAI/Anthropic 双协议；`No training`，`$5` 起充 | [1214 公告](https://teamorouter.com/blogs/deepseek-v4-1-flash-1214) · [Free](https://teamorouter.com/models/deepseek-flash-free) |
| **LiteLLM / Bifrost 目录** | `✅ 已上线 1214` | `12-16` 新增 `deepseek-v4.1-flash-1214-fast` 目录页（`1214` 条目已收录，其余节点仍列 `1017`） | ✅ | Baseten 路由 `$0.50 / $0.01 / $2.00` ≈ `$156.05/1B`（`1214-fast`） | [LiteLLM 目录](https://models.litellm.ai/models/deepseek-v4.1-flash) |
| **SrotGateway** | `✅ 已上线 1214` | `12-16` 发布独立 `deepseek-v4.1-flash-1214` 端点（与 `flash-fast` 并存） | ✅ | 原生 INR / USD 并列：`$0.0699 / $0.0038 / $0.237`（₹6.50 / ₹0.35 / ₹22.00）≈ **`$21.74/1B`** | [1214 定价页](https://srotgateway.com/) |
| **Engy** | `✅ 已上线 1214` | `12-18` 官网定价页列出 `deepseek-v4.1-flash-1214`（1.05M 上下文，文本+图像输入） | ✅ 独立条目 | `$0.06 / $0.006 / $0.24` ≈ **`$22.83/1B`**（与 `1017` 同价） | [Engy 定价](https://engy.ai/docs/get-started/models-and-pricing) |
| **Doubleword** | `✅ 已上线 1214` | `12-18` 官方文档列出 `DeepSeek V4.1 Flash 1214` | ✅ 独立条目 | Realtime `$0.15 / $0.01 / $0.60` ≈ `$52.80/1B`；Async `$0.12 / $0.01 / $0.48` ≈ `$43.95/1B`；Batch 输入 `$0.08`（完整分项待核） | [Doubleword 文档](https://api.doubleword.ai/) |
| **RouterPlus** | `✅ 已上线 1214` | `deepseek/deepseek-v4.1-flash-1214` | ✅ 独立快照 | 五个上游：Novita、Inference.net、Chutes、Bitdeer、Boundless；不等于各上游直连 | [模型页](https://routerplus.com/models/deepseek/deepseek-v4-1-flash-1214/) |
| **LLM Gateway** | `✅ 已上线 1214` | `deepseek/deepseek-v4.1-flash-1214`，已列 DeepSeek 上游 | — | 高峰 `$0.30 / $0.006 / $1.20` / 1M | [官方路由](https://llmgateway.io/models/deepseek-v4.1-flash-1214/deepseek) |
| **EvoLink** | `✅ 已上线 1214` | `deepseek-v4.1-flash-1214`；旧 Flash 别名仍走 `1017` | ✅ 旧别名 | `$0.295 / $0.0059 / $1.177` / 1M，约 `$91.92/1B`，未计额外费用 | [模型页](https://evolink.ai/zh/deepseek-v4-1-flash-1214) · [更新日志](https://evolink.ai/zh/changelog) |
| **Concentrate.ai** | `✅ 已上线 1214` | `deepseek-v4-1-flash-1214`（6 家上游，移除 Baseten：Relace FP4 降至 **`$0.06/$0.00/$0.26` = `$18.70/1B`**、Fireworks/DeepSeek `$0.15/$0.00/$0.60`、Crusoe `$0.29/$0.01/$1.20`、Novita/Cloudflare `$0.30/$0.01/$1.20`） | ✅ `1017` 5 折 | `0` token 加价/`0` 平台费/`0` 卡费；SOC 2 Type II + HIPAA（1/6 可签 BAA），key 级强制 ZDR | [1214](https://concentrate.ai/models/deepseek-v4-1-flash-1214) |
| **AI 速汇** | `📋 官方目录` | 供应商目录把 `deepseek-flash` 列为 `1214` | — | 不是原厂端点；无账户调用核验 | [官方目录](https://www.aisuhui.com/en/models/) |
| **NanoGPT** | `✅ 已上线 1214` | `deepseek/deepseek-v4.1-flash-1214` | — | 自动路由 `$0.30 / $0.006 / $1.20` / 1M，约 `$93.63/1B`；不外推到订阅额度 | [API 示例与价格](https://nano-gpt.com/models/text/deepseek/deepseek-v4.1-flash-1214) |
| **Nous Portal** | `📋 官方目录` | `deepseek/deepseek-v4.1-flash-1214`；另上线 `1214 (TEE)` | ✅ 独立条目 | `12-18` 复核输入 / 输出上调为 **`$0.13 / $0.62`** 每 1M（原 `$0.03 / $0.46`）；`1214 (TEE)` `$0.60 / $1.45`；未列缓存读价，不折算 1B | [模型目录](https://portal.nousresearch.com/models) |
| **Kilo** | `📋 官方目录` | `deepseek/deepseek-v4.1-flash-1214` | — | 页面引用 OpenRouter 价格，输入 / 输出 `$0.10 / $0.40` / 1M；不将展示的 `$0.00` 视为缓存免费承诺 | [模型页](https://kilo.ai/models/deepseek-deepseek-v4-1-flash-1214) |
| **DreamTo** *(补充观察)* | `✅ 已上线 1214` | 标注通过转接 DeepSeek 官方 API 提供 `deepseek-v4.1-flash-1214` | — | 补充观察节点 | [DreamTo 1214](https://www.dreamto.ai/deepseek-v4-1-flash-1214) |
| **OrcaRouter** | `✅ 已上线 1214` | 同一 API Key 下独立可调用 `deepseek-v4.1-flash-1214`（1M 上下文） | ✅ | `$0.15 / — / $0.60`（0% 加价，`224 tok/s`；衍生 `OrcaCyber 1214` `$1.60/$3.20`） | [1214 对比](https://www.orcarouter.ai/zh-CN/compare/deepseek-v4.1-flash-vs-deepseek-v4.1-flash-1214) |
| **Infron.ai** | `✅ 已上线 1214` | `deepseek/deepseek-v4.1-flash-1214` | ✅ | 已上线 `1214` 模型与报价页 | [Infron 1214](https://infron.ai/models/deepseek/deepseek-v4.1-flash-1214) |
| **AnyRouter** | `✅ 已上线 1214` | `deepseek/deepseek-v4.1-flash-1214` | — | 支持路由至 DeepSeek BYOK、Infron、Qiniu 等上游（单价待核） | [AnyRouter 1214](https://anyrouter.dev/model/deepseek/deepseek-v4.1-flash-1214) |
| **Requesty** | `✅ 已上线 1214` | `deepseek/deepseek-v4.1-flash-1214`（`12-20` 页面当前仅列 DeepSeek pinned；原多上游含 `DeepInfra FP8` 等） | ✅ | `$0.30/$0.006/$1.20` +5% = **`$98.31/1B`**；**✅ 已确认官方博客写明 BYOK 同样固定收 `5%` 费**（无免费豁免）；Free Tier 免卡 `200 次/天`；国际卡（**1 年到期**） | [Requesty 1214](https://www.requesty.ai/model/deepseek/deepseek-v4.1-flash-1214) · [费率说明](https://www.requesty.ai/blog/cheapest-llm-api-prices-compared-2026) |
| **MixRoute** | `✅ 已上线 1214` | `deepseek-v4.1-flash` / `1017`（`24h` 榜 `1214` 占比 15.5% 位列第 2） | ✅ | `$0.30 / $0.006 / $1.20` = **`$93.63/1B`**；运营主体 **`MixRoute AI Pte. Ltd.`**（新加坡 UEN `202503882R`）；免卡送 `$5`；默认零留存；**USDT(6链)/USDC/PYUSD/BTC/ETH + 卡**（`$10`起，0%费，**永久有效**） | [MixRoute](https://mixroute.ai/) |
| **RouterPlex** | `✅ 已上线 1214` | `deepseek-v4.1-flash`（`1214`）与 `deepseek-v4.1-flash-1017` 双版本锁定；`12-14` 上线 `1214` 去审查版 `deepseek-v4.1-flash-abliterated` | ✅ | `$0.18 / $0.065 / $0.73` = **`$109.18/1B`**；去审查变体 `$0.50/$0.070/$1.50` = **`$182.35/1B`**（`10-30` 起常驻价，❌ **非 ZDR，强制留存 1–365 天供滥用审查**，禁试用金）；**NOWPayments 200+加密(`$15`起) + 卡(`$5`起)**（0%费，**永久有效**） | [RouterPlex](https://routerplex.com/) |
| **Netlify AI Gateway** | `✅ 已上线 1214` | `deepseek/deepseek-v4.1-flash-1214`（Functions / Edge 零配置 `@openrouter/sdk` 调用） | — | `12-14` 上线；具体加价与免费额度未在更新日志展开 | [Netlify 1214](https://www.netlify.com/changelog/deepseek-v4-1-flash-1214-ai-gateway-agent-runners/) |
| **Conifer** | `🔄 间接入列 1214` | `deepseek-v4.1-flash-openscale`（OpenScale Standard 已滚动至 `1214`），平台无独立 `1214` 公告 | — | `$0.30 / $0.006 / $1.20` ≈ `$93.63/1B`（6 个 Zero Retention 主机之一） | [Conifer OpenScale](https://www.conifer.build/models/deepseek-v4.1-flash-openscale/) · [ZDR 文档](https://www.conifer.build/docs/gateway/data/) |
| **Helve** | `🔍 未见公开声明` | 未检索到 `1214` 迁移公告（`Helve` 随 OR 透传） | — | 待后续公告 | — |

> **B.AI 预算边界**：北京时间周一至周五（不含中国法定节假日）`09:00–12:00`、`14:00–18:00` 为高峰。若适用的共享或个人优惠额度不足，整笔请求按常规价计，错峰 / 高峰约 `$46.82 / $93.63` 每 1B。公告未列这两版的具体限额或截止日，批量运行前先核对折扣。

<a id="vercel-strict-1214"></a>

**12-18 增量：Vercel Strict 下的 1214 是哪些价？** [审计名单与覆盖范围](https://vercel.com/docs/ai-gateway/security-and-compliance/audited-zdr)列出 Modal 与 Baseten；两者也在 [1214 供应商报价](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1214#providers-and-pricing)中。两张表的交集是公开候选，不代表任意项目均能调用。

| Vercel 上游 | 未命中 / 缓存读 / 输出（USD/M） | 预计 USD/1B（本仓负载） |
| :--- | :--- | ---: |
| Modal | $0.25 / $0.005 / $1.00 | $78.03 |
| Baseten | $0.30 / $0.007 / $1.20 | $94.49 |

Strict 对请求和故障回退均只允许已独立审计的供应商；Standard 还可允许部分未独立审计的厂商。团队实际启用的策略与模型可用性需按同一团队密钥复核；公开表价不含可能的策略费用，不等于个人账单。上游直连、OpenRouter 同名路线与 BYOK 不因此取得相同审计覆盖。以下历史表保留原日期。

<details>
<summary>📊 展开 12-16 1214 网关分上游报价（OpenRouter / Vercel）</summary>

来源：[OpenRouter](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214) 的 Standard routing 表共 **41 条**，含同名多档和重复记录，并非 41 家厂商；Ultrafast 另列。[Vercel](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1214#providers-and-pricing) 列 **12 家**。按 [主榜](./README.md) 的 `95M / 855M / 50M` 负载与各页显示精度测算，USD / 1M；同价合列，未计充值费。折扣和路由会变，不外推至直连或 `1017`。

| 网关 · 上游 | 输入 | 缓存读 | 输出 | 1B 估算 | 备注 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **OpenRouter · Tenstorrent** | `$0.050` | `$0.001` | `$0.200` | **`$15.61`** | — |
| **OpenRouter · Relace** | `$0.080` | `$0.006` | `$0.100` | **`$17.73`** | — |
| **OpenRouter · Pearl Research** | `$0.050` | `$0.003` | `$0.300` | **`$22.32`** | — |
| **OpenRouter · ModelRun (Modular)** | `$0.035` | `$0.001` | `$0.220` | **`$15.18`** | `runmodelrun.com` 301→`modular.com`，无公开直连自助定价页 |
| **OpenRouter · Fireworks Spot、StepFun** | `$0.075` | `$0.0015` | `$0.300` | **`$23.41`** | 同名有两档；StepFun 75% off |
| **Vercel · Pareto Inference** | `$0.080` | `$0.0015` | `$0.300` | **`$23.88`** | 页面低价档，另有分档 |
| **Vercel · Boundless** | `$0.100` | `$0.002` | `$0.290` | **`$25.71`** | 勿套用到 1017 |
| **Vercel · DeepInfra** | `$0.100` | `$0.0029` | `$0.290` | **`$26.48`** | 51% off，按页面精度 |
| **OpenRouter · DeepInfra** | `$0.098` | `$0.00294` | `$0.294` | **`$26.52`** | 51% off |
| **OpenRouter · Doubleword** | `$0.090` | `$0.0018` | `$0.380` | **`$29.09`** | — |
| **OpenRouter · Inferact vLLM** | `$0.034` | `$0.007` | `$0.400` | **`$29.22`** | — |
| **OpenRouter · Fireworks Spot** | `$0.09375` | `$0.001875` | `$0.375` | **`$29.26`** | 同名有两档 |
| **OpenRouter · Featherless** | `$0.070` | `$0.0028` | `$0.420` | **`$30.04`** | 30% off |
| **OpenRouter · Morph** | `$0.100` | `$0.003` | `$0.400` | **`$32.07`** | — |
| **Vercel · Relace** | `$0.100` | `$0.006` | `$0.400` | **`$34.63`** | FP4；缓存读已调至 `$0.006/M` |
| **OpenRouter · Cohere** | `$0.100` | `$0.0025` | `$0.500` | **`$36.64`** | — |
| **OpenRouter · Wafer** | `$0.066` | `$0.0065` | `$0.500` | **`$36.83`** | — |
| **OpenRouter · Wafer** | `$0.036` | `$0.010` | `$0.500` | **`$36.97`** | — |
| **OpenRouter · River、Prime Intellect** | `$0.120` | `$0.0024` | `$0.480` | **`$37.45`** | — |
| **OpenRouter · Inference.net** | `$0.070` | `$0.007` | `$0.500` | **`$37.64`** | 两条同价记录 |
| **OpenRouter · Modal** | `$0.125` | `$0.0025` | `$0.500` | **`$39.01`** | 50% off；非直连价 |
| **OpenRouter · Makora** | `$0.100` | `$0.003` | `$0.600` | **`$42.07`** | — |
| **OpenRouter · PrimaLabs** | `$0.135` | `$0.0027` | `$0.540` | **`$42.13`** | 10% off |
| **OpenRouter · CoreWeave、Parasail、Pareto Inference、io.net、Fireworks、Cloudflare / Vercel · DeepSeek、Parasail、Fireworks** | `$0.150` | `$0.003` | `$0.600` | **`$46.82`** | Vercel DeepSeek 另有分档 |
| **Vercel · Inference.net** | `$0.090` | `$0.007` | `$0.700` | **`$49.54`** | Vercel 标注 ZDR: No |
| **OpenRouter · Particle AI / Vercel · Particle.AI** | `$0.050` | `$0.003` | `$0.900` | **`$52.32`** | — |
| **OpenRouter · Relace Prime** | `$0.033` | `$0.033` | `$0.500` | **`$56.35`** | 输入与缓存读同价 |
| **OpenRouter · Fireworks** | `$0.1875` | `$0.00375` | `$0.750` | **`$58.52`** | — |
| **OpenRouter · Crusoe** | `$0.2117` | `$0.00511` | `$0.876` | **`$68.28`** | 27% off |
| **OpenRouter · Together** | `$0.240` | `$0.0048` | `$0.960` | **`$74.90`** | Provisional，需隐私设置允许 |
| **OpenRouter · Modal Fast / Vercel · Modal** | `$0.250` | `$0.005` | `$1.000` | **`$78.03`** | OR Fast 50% off；非直连 Fast |
| **OpenRouter · DeepSeek、Alibaba Cloud Int. / Vercel · Wafer** | `$0.300` | `$0.006` | `$1.200` | **`$93.63`** | — |
| **OpenRouter · Baseten / Vercel · Baseten** | `$0.300` | `$0.007` | `$1.200` | **`$94.49`** | — |
| **OpenRouter · Fireworks Ultrafast** | `$0.375` | `$0.0075` | `$1.500` | **`$117.04`** | 须另选 Ultrafast，不计入 41 条标准报价 |
| **OpenRouter · Chutes** | `$0.2975` | `$0.04165` | `$1.190` | **`$123.37`** | 15% off |
| **OpenRouter · Particle AI Fast** | `$0.600` | `$0.012` | `$2.400` | **`$187.26`** | — |
| **OpenRouter · Morph Fast** | `$0.600` | `$0.014` | `$2.400` | **`$188.97`** | — |
| **OpenRouter · Doubleword Fast** | `$0.780` | `$0.0156` | `$3.120` | **`$243.44`** | — |

</details>

<details>
<summary>📊 历史快照：12-15 1214 网关分上游报价（OpenRouter / Vercel）</summary>

来源：[OpenRouter](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214) · [Vercel](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1214#providers-and-pricing)。按 [主榜](./README.md) 每 1B 的 `95M` 未命中输入、`855M` 缓存读取、`50M` 输出测算，单价单位为 USD / 1M。仅列 12 月 15 日目录快照，同价路线合并；未计充值费，折扣、分时和显示精度可能影响实付。**不改写固定 `1017` 榜，也不据此认定同名厂商直连已切换。**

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
<summary>📎 OpenRouter 1214：12-15 10:37 的 14 路目录快照</summary>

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
| **Cloudflare Workers AI** | `✅ 已上线 1214` | `@cf/deepseek-ai/deepseek-v4.1-flash-1214`；`2026-12-28` 起旧 `@cf/deepseek-ai/deepseek-v4.1-flash-1017` ID 仍可调用，但实际服务为 `1214` | `$0.300 / $0.006 / $1.200` ≈ `$93.63/1B`（ZDR: Yes）；`1214` 文档已于 `2026-12-31` 刷新（Unified API 另列第三方 ZDR 上游 **Subconscious** `$68.80/1B`），无延期公告（实际 `1017` 别名路由未实测 API） | [官方更新日志](https://developers.cloudflare.com/changelog/post/2026-12-14-deepseek-v4.1-flash-1214-workers-ai/) |
| **Inference.net 直连** | `✅ 已上线 1214` | `deepseek-v4.1-flash-1214`，非 Vercel / OpenRouter 路由 | `$0.070 / $0.007 / $0.500` ≈ `$37.64/1B`；直连新团队默认启用 ZDR，旧团队设置及有状态产品另查 | [1214 模型页](https://inference.net/models/deepseek-v4-1-flash-1214/) · [ZDR 条款](https://inference.net/zero-data-retention/) |
| **Together Serverless** | `✅ 已上线 1214` | `deepseek-ai/DeepSeek-V4.1-Flash-1214`（FP4），与 `1017` 标准档（FP8）并存 | `$0.24 / $0.0048 / $0.96` ≈ `$74.90/1B`，比 `1017` 标准档低 `20%`，量化不同 | [型号页](https://www.together.ai/models/deepseek-v4-1-flash-1214) · [目录](https://docs.together.ai/docs/serverless/models) |
| **Modal** | `✅ 已上线 1214` | `deepseek-ai/DeepSeek-V4.1-Flash-1214`，另有 `-Fast` | 标准 `$0.25 / $0.005 / $1.00` ≈ `$78.03/1B`；Fast `$0.50 / $0.01 / $2.00` ≈ `$156.05/1B`；直连正文 ZDR 不外推网关 | [标准](https://modal.com/library/deepseek/deepseek-v4-1-flash-1214) · [Fast](https://modal.com/library/deepseek/deepseek-v4-1-flash-1214-fast) · [ZDR](https://modal.com/docs/guide/security#zero-data-retention-zdr) |
| **Novita** | `✅ 已上线 1214` | `deepseek/deepseek-v4.1-flash-1214`（Novita 托管，FP8） | `$0.30 / $0.006 / $1.20` ≈ `$93.63/1B`；另有旧 `1017` | [发布公告](https://blogs.novita.ai/deepseek-v4-1-flash-1214-on-novita-ai/) · [模型页](https://novita.ai/models/model-detail/deepseek-deepseek-v4-1-flash-1214) |
| **OpenGateway (`UltraFast` / `Eco` / `Autoroute`)** | `✅ 已上线 1214` | `deepseek/deepseek-v4.1-flash-ultrafast` 与 `eco (1214)` 已标 `1214`，另有 `autoroute`（Eco→UltraFast 故障切换） | `Eco` 维持 `$9.36/1B`；`2027-01-02` 确认 `UltraFast` **`-70% NOW`（`$56.18/1B`）延至 `2027-01-15 01:00 UTC`**，之后切 `-40%`（`$112.36/1B`） | [UltraFast](https://opengateway.ai/models/deepseek/deepseek-v4.1-flash-ultrafast) · [Promo](https://opengateway.ai/promo) |
| **EmpirioLabs AI** | `✅ 已上线 1214` | `deepseek-v4-1-flash-1214`（与 `1017` 并存） | 输入 `$0.1125` / 输出 `$0.450` / 1M + 隐式缓存读取 | [EmpirioLabs 1214](https://empiriolabs.ai/models/deepseek-v4-1-flash-1214) |
| **Verda Inference** | `✅ 已上线 1214` | 欧洲节点 `1214`（1M 上下文） | 输入 `$0.15` / 缓存 `$0.006` / 1M（输出单价待核） | [Verda 1214](https://verda.com/blog/deepseek-v4-1-flash-1214) |
| **Chutes** | `📋 官方目录` | 官方语言模型目录列 `DeepSeek V4.1 Flash-1214` 为 TEE；直连调用 ID 待核 | `$0.35 / $0.049 / $1.40` ≈ `$145.15/1B`（与当期 OR 折扣价不同）；TEE 不等于审计后 ZDR | [官方目录](https://chutes.ai/models/?type=language) |
| **Fireworks AI** | `✅ 已上线 1214` | `accounts/fireworks/models/deepseek-v4p1-flash-1214`；`12-22` Flex / Spot GA；Flex `accounts/fireworks/routers/deepseek-v4p1-flash-1214-flex`、Flex Spot `accounts/fireworks/routers/deepseek-v4p1-flash-1214-flex-spot` | Standard `$0.15 / $0.003 / $0.60` = `$46.815/1B`；Flex `$0.075 / $0 / $0.60` = **`$37.125/1B`**（缓存免费、输出原价，较 Standard 省约 20.7%，官方称在途请求不被抢占）；Spot `$0.075 / $0.0015 / $0.30` = `$23.4075/1B`；Flex Spot `$0.0375 / $0 / $0.30` = **`$18.5625/1B`**（Spot 适合可重试任务，官方列 Tier 3+ / Enterprise）；Ultra-fast Preview `$0.375 / $0.0075 / $1.50` = `$117.0375/1B`。账户级 prompt cache 最长 24h；缓存免费不等于零留存，不能套用直连条款至网关。保留旧 `1017` 路由及历史测量。 | [官方模型页](https://fireworks.ai/models/deepseek-ai/deepseek-v4p1-flash-1214) · [Flex / Spot 公告](https://fireworks.ai/blog/flex-spot-generally-available) · [价格](https://fireworks.ai/pricing) · [留存控制](https://docs.fireworks.ai/accounts/data-retention) |
| **Inworld** | `✅ 已上线 1214` | `inworld/models/deepseek-v4.1-flash-1214`，上下文 `524.3K` / 最大输出 `131.1K` | `$0.30 / $0.006 / $1.20` ≈ `$93.63/1B`；不据此认定请求全部自托管 | [API 示例与价格](https://inworld.ai/models/inworld-models-deepseek-v4-1-flash-1214) |
| **Ollama Cloud** | `✅ 已上线 1214` | CLI 必须显式指定 `deepseek-v4.1-flash:1214-cloud`；直连 `ollama.com/api/chat` 用 `deepseek-v4.1-flash:1214` | 实证 **`:cloud`（`567966df89fe`）仍与 `:1017-cloud` 相同**，`:1214-cloud` 为 `9262fa88970e`；云端高峰 `$0.30/$0.006/$1.20`（`$93.63/1B`）、错峰 `$0.15/$0.003/$0.60`（`$46.82/1B`）；本地 MLX `:763b-a16b-1214-mxfp8` 511GB | [CLI / API 示例](https://ollama.com/library/deepseek-v4.1-flash:1214-cloud) · [标签摘要](https://ollama.com/library/deepseek-v4.1-flash/tags) · [云端说明](https://docs.ollama.com/cloud) |
| **DeepInfra** | `📋 官方目录` | `deepseek-ai/DeepSeek-V4.1-Flash-1214`，FP8 | 51% off，页面显示 `$0.098 / $0.003 / $0.294`；折后缓存读价有舍入，见上方网关对照 | [模型页](https://deepinfra.com/deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| **TokenRouter.com** | `✅ 已上线 1214` | `deepseek/deepseek-v4.1-flash-1214`；免费版在末尾加 `-free`，不是 `:free` | `12-20` 补全精确缓存读价 `$0.0030/M`（完整 `$0.15/$0.003/$0.60` = **`$46.81/1B`**）；⚠️ **`Top up 8, get 2 free`（至 `12-31 PT`）赠券明确排除全部 DS V4.1 Flash**；免费版 `$0` | [付费](https://www.tokenrouter.com/models/deepseek/deepseek-v4.1-flash-1214/) · [免费](https://www.tokenrouter.com/models/deepseek/deepseek-v4.1-flash-1214-free/) · [ZDR 不自动覆盖上游](https://www.tokenrouter.com/docs/global-dpa/) |
| **CoralBricks** | `✅ 已上线 1214` | 模型页公告 `Now serving DeepSeek-V4.1-Flash-1214 on every tier` | 覆盖全档位与订阅 | [CoralBricks Models](https://www.coralbricks.ai/models) |
| **SandBase** | `✅ 已上线 1214` | `deepseek/deepseek-v4.1-flash-1214`（1M / 384K） | `12-20` 复核：`1214` 独立页上线 **50% off**：**`$0.15 / $0.003 / $0.60` ≈ `$46.81/1B`**（原价 `$93.63/1B`） | [SandBase 1214](https://www.sandbase.ai/models/deepseek/deepseek-v4.1-flash-1214) |
| **Baseten** | `✅ 已上线 1214` | `deepseek-ai/DeepSeek-V4.1-Flash-1214` | 官网直连 `$0.30 / $0.007 / $1.20` ≈ `$94.49/1B`（OR 路由已降至 `$0.25/$0.005/$1.00` = `$78.03/1B`） | [Baseten 1214](https://www.baseten.co/library/deepseek-v41-flash-1214/) |
| **DeepRelay.ai** | `✅ 已上线 1214` | `deeprelay/deepseek-v4.1-flash-1214`（与 `1017` 并存） | `12-20` 确认上线并与 `1017` 同价：错峰 **`$18.73/1B`** / 高峰 `$37.45/1B`；已纳入 Base (`$0.99/月`) / Plus (`$4.99/月`)；好友充 `$50` 各送 `$25` | [deeprelay.ai/pricing](https://deeprelay.ai/pricing) |
| **Ofox AI** | `✅ 已上线 1214` | `deepseek/deepseek-v4.1-flash-1214` | `NICE TALK PTE. LTD.`（UEN `202116203K`）；常规周末 `50%` 优惠（`12-19 ~ 12-21 00:00 UTC+8` 窗口已过，现恢复常规价或待下周末） | [Ofox 周末特惠](https://ofox.ai/zh/blog/deepseek-flash-weekend-pricing/) |
| **Straitly** | `✅ 已上线 1214` | `deepseek-v4.1-flash-1214`（1M 上下文） | `12-21` 确认官网模型表已列 `1214`（具体折扣单价待核） | [Straitly Models](https://straitly.ai/models) |
| **Morph 直连** | `✅ 已上线 1214`<br>`🔄 别名已切` | `morph-dsv41flash-1214`（`deepseek-flash-latest` 已切）+ `morph-dsv41flash-1214-abliterated` | 标准 **`$0.12 / $0.008 / $0.80`（`$58.24/1B`）**；去审查 **`$0.30 / $0.03 / $1.20`（`$114.15/1B`）** | [Morph Pricing](https://morphllm.com/pricing) |
| **BazaarLink** | `✅ 已上线 1214` | `deepseek/deepseek-v4.1-flash-1214` 与 `1214-abliterated` | `12-29` 核实：`1214` 标准市场起价 `$0.05/$0.0015/$0.15`（`$13.53/1B`）；`1017-abliterated` 已于 **`12-20 10:00` 退休**自动转 `1214-abl`（`$58.61/1B` 起）；余额 **18 个月有效** | [BazaarLink](https://bazaarlink.ai/) |
| **Malibu** | `✅ 已上线 1214` | `deepseek-v4.1-flash-1214`（含在 `$29/30d` Unlimited）、`1214-uncensored`、`1214-uncensored-tee`、`1214-uncensored-fast` | `12-29` 勘误补全：原 `$67.90` 为旧版 `uncensored`；`1214-unc` **`$57.82/1B`**（会员 `$51.06`）；TEE 飞地（Intel TDX/NVIDIA + EHBP）**`$214.71/1B`**；Fast `$224.85/1B`；余额**永不过期** | [Malibu](https://malibu.tech/) |
| **PAN Network** | `✅ 已上线 1214` *(破甲)* | `deepseek-v4.1-flash-1214`（平台唯一破甲版）与 `1017-特价` | `12-29` 新增：错峰（`22:00–08:00 BJT`）**`$53.59/1B`** / 忙时 `$107.19/1B`；`1017-特价` 忙时约 `$11.26*/1B`；榜单周量极小（DeepSeek `29K`），ZDR/支付需登录核实 | [PAN Network](https://pan.network/pricing/deepseek-v4.1-flash-1214) |
| **You.com Inference Router** | `✅ 已上线 1214` | `12-18` 上线（1M ctx，文本+图像）；多上游故障切换（Direct/Parasail/Meta/Inception/Alibaba US/Wafer） | 限时 **60% off**：**`$0.12 / $0.0024 / $0.48`（`$37.45/1B`）**；100% US 托管、全链路 ZDR、0% 平台费、99.9% SLA；需工作邮箱（送最高 `$250`） | [Inference Router](https://you.com/product/inference-router) |
| **xPrivo API** | `✅ 已上线 1214` | 圣诞活动页（`2026-12-18 ~ 12-26 CET`） | 标称 **`-57% off`**（精确 USD/EUR 分项单价、主体及 Base URL 待核）；欧盟托管/GDPR/宣称 ZDR | [xPrivo 圣诞活动](https://www.xprivo.com/christmas-2026/api) |
| **SayGM** | `✅ 已上线 1214` | `T34 Corporation FZCO`（迪拜），Intel TDX 网关硬件证明，Base `api.saygm.com/v1` | `12-23` 晚补全精确单价 **`$0.1545/$0.00309/$0.618`（`$48.22/1B`）**（23 家上游，Sealed TEE `$0.35/$1.40`）；Stripe/USDC `0%` 费 | [SayGM 1214](https://saygm.com/models/deepseek-v4.1-flash-1214) |
| **FlexAI** | `✅ 已上线 1214` | `flexai/deepseek-v4.1-flash-1214` | 官网 `$0.088 / 待核 / $0.698`（Models.dev `$0.0854 / $0.6771`） | [FlexAI 1214](https://flex.ai/models/deepseek-v4-1-flash-1214) |
| **CanopyWave** | `✅ 已上线 1214` | `canopywave/deepseek-v4.1-flash-1214` | `$0.30 / $0.006 / $1.20` = **`$93.63/1B`** | [LLM Gateway](https://llmgateway.io/models/deepseek-v4.1-flash-1214) |
| **AI/ML API** | `✅ 已上线 1214` | `1214` 标准路由（`api.aimlapi.com/v1/chat/completions`） | 另有去审查版 `Uncensored` | [AI/ML API 对比](https://aimlapi.com/blog/deepseek-v4-1-flash-1214-vs-gemini-4-neon-vs-gpt-6-2-sol) |
| **Runware 直连** | `✅ 已上线 1214` | `deepseek:v4.1@flash-1214` 与 `1017` 并存 | 恒定 `$0.15 / $0.01 / $0.60` = **`$52.80/1B`**；新客送 `$2`；企业级支持 ZDR | [DeepSeek 系列](https://runware.ai/collections/family-deepseek) · [ZDR 文档](https://runware.ai/docs/models-api/zero-data-retention) |
| **Qveris** | `✅ 已上线 1214` | `deepseek-v4.1-flash-1214`（1M 上下文） | `78.75 / 315 Credits per 1M`（现金汇率与缓存读价待核） | [Qveris 1214](https://qveris.ai/models/deepseek-v4.1-flash-1214) |

> 截至 `2026-12-15 14:45 UTC+8`，Hugging Face 社区已发起 [InferenceSupport #14180](https://huggingface.co/spaces/huggingface/InferenceSupport/discussions/14180) 请求主流推理云接入 `1214`，以下仅保留当期记录，UnoRouter、NagaAI 和 MartLLM 的后续上线情况见 §3.1：

- **📌 仍锁定 `1017`（仅 `1017` 渠道/别名）**：**LLMTR · Engy**（`$13.98`，动态别名已切 `1214`）、**50X AI**（`$22.75 / $44.22`）、**Kado**（Managed Free，社区筹备自托管 `1214` 未官宣）。*（注：**Fortytwo Network** 已升级 `1214`，旧 `1017` 重定向至 `2027-01-22 12:00 UTC` 后返 `404`。）*
- **🔍 未见公开声明**：**Conifer**、**Helve**（`Entrim`、`模力方舟`、`Numes`、`APInex`、`UplinkSwitch` 已补录 `1214`）。

### 3.3 订阅、钱包与临期渠道

#### 3.3.1 订阅与钱包渠道

| 渠道 | 迁移状态 | 当前状态与说明 |
| :--- | :---: | :--- |
| **Vercel Token Pass** | `✅ 1214 标准版` | Hobby / Pro 团队可单买 `$5/月`。完整账期只用 Flash 是 **`$50/月、$10/固定 5 小时`** 的标价用量，不是 `$100/月`。Plus `$20/月` 对应 `$100` Flash、无 5 小时限额。Fast 不含；专用密钥不转按量。[算例、密钥与例外](#vercel-pass-1214) |
| **OpenCode Go · 普通 / Fast** | `✅ 已上线 1214`<br>`🔄 别名已切` | [普通](https://raw.githubusercontent.com/anomalyco/models.dev/dev/providers/opencode-go/models/deepseek-v4.1-flash.toml) / [Fast](https://raw.githubusercontent.com/anomalyco/models.dev/dev/providers/opencode-go/models/deepseek-v4.1-flash-fast.toml) 错峰每 1B 分别计 `$46.82 / $93.63`，工作日 BJT `09–12、14–18` 高峰翻倍。[单用月额度](https://opencode.ai/inference/go/v1/models)（普通 / Fast）：Go `$100 / $20`、Plus `$200 / $80`、Teams 每人 `$105 / $25`。[留存表](https://opencode.ai/docs/console/go/)明确 `1214` 为 0 天，**`2027-01-01` 确认 DeepSeek ZDR 协议已正式续签至 `2027-01-31`**。 |
| **OpenCode Console / Free** | `✅ 已上线 1214`<br>`🔄 别名已切` | [目录](https://models.opencode.ai/providers/opencode/)四个入口均标 `1214`。[按量](https://opencode.ai/docs/console/models/#pricing)普通（优惠 `60% off`）/ Fast / Ultra Fast 每 1B 约 `$37.45 / $187.26 / $374.52`，不含充值费；`-free` 限时且限 OpenCode 客户端，`200K / 32K` 上下文 / 输出。 |
| **OpenDesign** | `✅ 已上线 1214`<br>`📋 官方目录（Eco 1214）` | [标准 `deepseek-v4.1-flash-1214`](https://router.open-design.ai/models/deepseek-v4-1-flash-1214/) API 两折展示价 `$0.06 / $0.0012 / $0.24`，约 `$18.73/1B`。[新命名 `deepseek-v4.1-flash-eco-1214`](https://router.open-design.ai/models/deepseek-v4-1-flash-eco-1214/) 目录价 `$0.30 / $0.006 / $1.20`，**`$93.63/1B`**（标准线当前展示价的 5 倍）；[无版本号 Eco](https://router.open-design.ai/models/deepseek-v4-1-flash-eco/) 另列 `$0.105 / $0.0021 / $0.42`（`$32.77/1B`），不判定锁定 `1214`。以上均为挂牌价，未实测 API / 后端 / 账户扣费。[套餐表](https://open-design.ai/zh/pricing/)中的 Go / Go Plus 标准线月度等值 `$140 / $190` 非额外赠金，不将无版本号 Eco 的套餐额度或倍率套给新 ID。[计费说明](https://open-design.ai/help/billing/#when-do-credit-limits-reset)：适用套餐额度和 bonus 耗尽时，即使关闭 Auto top-up，仍可自动消耗已有 API Wallet 余额（受模型与接入路径资格限制）；余额也耗尽或不具资格才暂停。 |
| **OpenKodo** | `✅ 已上线 1214` | `2027-01-01` 复核：**`Go ($9.9/月)` 已关闭新购**（老户保留 `$120/月` 与月付 `6` / 年付 `10` 并发）；Lite `$4.9/月`（`$40–$60`）、Pro `$19.9/月`（`$200–$250`）；0% 费 1:1 Wallet 支持 **`60` 并发**。[FAQ](https://openkodo.ai/docs/faq) · [隐私表](https://openkodo.ai/docs/privacy)列两版平台和上游均为 0 天、不训练，非独立审计。 |
| **Perch AI** | `✅ 已上线 1214` | `12-22` 复核：`1214` 免费不限量已于 **`12-22 12:59 UTC+8`（`12-21 23:59 ET`）到期**，无延期公告，恢复常规 Starter（含 `$20/月` 额）及 Pro `$10` / Ultra `$30`（2× Bonus 至 `12-31`）。 |
| **Command Code** | `📋 官方目录` | `crux-alpha:free` 已于 **`12-22 08:00 UTC+8` 到期**（API 文档已移除）；[MOAT](https://commandcode.ai/docs/moat#session-id) 建议会话内复用 Session ID，不强制；仅 [Provider API](https://commandcode.ai/docs/provider#session-id) 的 GOAT/Pro/Max 文本请求自 **`12-23 00:00 UTC`（北京 `08:00`）起**缺少会话 ID 返回 `400 session_id_required`（不计费，图像与 Decision 豁免）。 |
| **CodingPass** | `🔄 别名已切` | [官方公告](https://codingpass.ai/changelog)发布于 `12-18`（`12-12` 为 Astra 公告）：Go / Plus / Pro / Team 保持使用 `deepseek-v4.1-flash`，官方确认该滚动别名当时已指向 `1214`，未披露精确切换时刻或固定快照 ID。[额度表](https://codingpass.ai/usage-limits)现列 `1214`；Go 的该模型上限为月 `$40` / 周 `$30` / 5 小时 `$6.66`，计入共享池，不是额外赠额。旧 `1017` 实测不作 `1214` 基准；未实测个人账单。 |

<details>
<summary><b>📂 展开历史局部复核存档（12-24 / 12-26：OpenKodo、Savant、Inworld 语音）</b></summary>

<a id="dec24-routing"></a>
#### 12-24 局部复核：套餐混用、上游变更与语音限免

- **OpenKodo 1214：不要把恢复服务当作锁定上游。** 平台称上游容量耗尽、部分请求变慢，并[计划调低并发](https://x.com/OpenKodo/status/2135786899457679662)；[切换其他供应商](https://x.com/OpenKodo/status/2135785774461382846)后，随后又宣布[自部署版分批灰度](https://x.com/OpenKodo/status/2135954561810698272)，并非全量切换。[公开价目表](https://openkodo.ai/pricing)当时列 Lite / Go / Pro 并发 `5 / 15 / 30`。公告未给调整后的数值或生效日，没有证据证明某次请求命中自部署或新上游独立通过 ZDR 审计。
- **OpenCode Go：若从 1214 切到 Savant，两者消耗同一套餐。** [Savant 1.4](https://raw.githubusercontent.com/anomalyco/models.dev/dev/providers/opencode-go/models/subq-savant-1.4.toml) 和 [1.5](https://raw.githubusercontent.com/anomalyco/models.dev/dev/providers/opencode-go/models/subq-savant-1.5.toml) 的 Go 目录单价均为每百万 tokens `$0.10 输入 / $0.01 缓存读 / $0.50 输出`；隐式缓存，不另收缓存写价。按本站 95% 输入、5% 输出，输入缓存命中 90% 时每 1B 消耗 **$43.05 标价用量**（95×0.10 + 855×0.01 + 50×0.50）；零命中 **$120.00/1B**。不是订阅现金账单，也不加入 DeepSeek 排名。
- [套餐表](https://opencode.ai/console/go)和[窗口规则](https://opencode.ai/docs/console/go/#usage-limits)：若只用其中一版 Savant，Go 的月 / 5 小时 / 周等值为 **$30 / $6 / $15**，Go Plus 为 **$120 / $24 / $60**；版本间以及与其他 Go 模型按比例共享。例：Go 单用 Savant，满月额度在上述两种负载下理论覆盖约 **697M / 250M tokens**，不是吞吐承诺。两版均有限区；[隐私表](https://opencode.ai/docs/console/go/#privacy)列不训练、留存 30 天，安全审查标记内容可更久，不满足 ZDR。
- **Inworld 语音不是免费编程推理。** OpenRouter [TTS-2](https://openrouter.ai/inworld/inworld-tts-2-realtime:free)、[TTS-2 Flash](https://openrouter.ai/inworld/inworld-tts-2-flash-realtime:free)（文字转语音）及 [STT-1.5](https://openrouter.ai/inworld/inworld-stt-1.5-realtime:free)（语音转文字）的 `:free` 端点限免至 **2026-12-31**，受免费限流；目录未给精确结束时刻。不覆盖普通付费 ID 或 Inworld 的 DeepSeek 文本路由，不折算编程 $/1B。

<a id="dec26-openkodo"></a>

#### 12-26 局部复核：OpenKodo Economy 1214 与并发口径

- [公开价目表](https://openkodo.ai/pricing)将 `deepseek-v4.1-flash-economy-1214` 单列：Lite 不含，Go / Pro 单用月等值 **`$40 / $80`**；旧 `deepseek-v4.1-flash-economy` 仍列 **`$20 / $40`**。与标准 `1214`、旧 Eco 和其他模型共享同一额度，不额外叠加；未核个人账期和实际扣费。
- 同日价目页列 Lite / Go / Pro 并发 **`3 / 6 / 12`**，[FAQ](https://openkodo.ai/docs/faq#what-is-the-difference-between-the-plans)仍列 **`5 / 15 / 30`**。未见可验证的生效范围，不把其中一组当作现有账户保证；自部署灰度、具体区域和上游 ZDR 也不据此推断。

</details>

<a id="vercel-pass-1214"></a>

**Vercel Token Pass：把订阅额度换算成 Flash tokens（2026-12-26 局部复核）**

- [官方倍率表及标价](https://vercel.com/docs/ai-gateway/token-pass#plans-and-multipliers)：各精选模型消耗**同一团队额度**，不是每个模型各有一份。只用 `deepseek/deepseek-v4.1-flash-1214` 时，$5 档完整账期覆盖 $50 标价用量；5 小时窗口从首笔合资格请求开始，固定窗口限 20%，即 $10。首期费用和月额度均按本账期剩余天数折算，未用余额不结转。Pass 24 小时按 Flash 错峰基准计量；文档的 `$100 / $200` 高峰等值是同一份月额度按 DeepSeek 直连高峰价重估，不是翻倍发放。新增 [GLM 5.4](./GLM_5_4.md#vercel-pass-glm54) 与 Flash 共享池。
- 按本文 1B 工作负载（95M 未命中输入、855M 缓存读取、50M 输出），Flash 标价为 `95×0.15 + 855×0.003 + 50×0.60 = $46.815/1B`。完整月 $50 理论覆盖 **约 1.07B**，单个 $10 窗口约 **214M**；若缓存零命中，标价升至 `950×0.15 + 50×0.60 = $172.50/1B`，月额度仅覆盖 **约 290M**。这不是固定 token 包、并发保障或按量榜单报价。
- [密钥与路由规则](https://vercel.com/docs/ai-gateway/token-pass/models-and-routing#token-pass-api-keys)：Pass 专用密钥不回退至收费路由；5 小时额度耗尽返回 `429`，月额度耗尽返回 `403`。普通密钥 / OIDC 遇限额或服务错误可回退并扣 AI Gateway 余额。Fast 模式不在 Pass 内；Pass 当前经 Wafer 提供，其 ZDR 承诺不自动延伸到回退端点，也不等同于本页的 Strict 审计候选。
- [旧档变更](https://vercel.com/changelog/token-pass-now-starts-at-5-for-up-to-100-in-tokens)：旧方案停止新购，现有订户上线时保留原档。[$10 节日组合](https://vercel.com/docs/plans/pro-plan/holiday-bundle)是另一个订阅选择：符合资格者首月 Pro＋Pass 共 $10，两项都保留则后续 $25/月，另计适用税费及额外使用；单买 Hobby Pass 不必升级 Pro。

#### 3.3.2 临期与免费渠道

| 渠道 | 迁移状态 | 当前状态与说明 |
| :--- | :---: | :--- |
| **Perplexity Orchestrator** | `✅ 已上线 1214` | [独立付费 ID](https://docs.perplexity.ai/docs/orchestrator/models) `perplexity/deepseek-v4.1-flash-1214`：`$0.30 / $0.006 / $1.20` ≈ `$93.63/1B`，Tier 0，`262,144 / 65,536`。旧无后缀 ID 限免已于 `12-15` 结束，不套用到新版。 |
| **packet.ai** | **`✅ 已上线 1214`** | `2027-01-02` 确认上线 **`deepseek-ai-deepseek-v4-1-flash-1214`**（1M/384K，纯文本，`api.packet.ai/v1`）：24/7 恒定 **`$0.10 / $0.006 / $0.50` = `$39.63/1B`**（低于官方错峰 `$46.82`）。[1214 API 页](https://packet.ai/deepseek-v4-1-flash-api) |
| **APInex** | `✅ 已上线 1214` *(免费层仍 `1017`)* | `12-22` 确认目录列 `deepseek-v4.1-flash-1214`（`live`，`$0.06/待核/$0.06`）与 `1214-uncensored`；免费端点仍锁 `1017`（`15 RPM`）。 |
| **Numes** | `✅ 去审查已上 1214` | `12-20` 目录上线 `1214-abliterated`（`$0.11/$0.02/$0.38` = **`$46.55/1B`**）；标准版仍锁 `1017`（`$40.20/1B`）。 |
| **Kado** | `📌 仍锁定 1017` *(社区待核)* | `2027-01-02` 复核：官方博客（`12-12`）与创始人 Reddit（`12-15`）均称仍在 `1017`（筹备自托管 `1214`）；社区视频有 `1214` 说法但未获官方确认。 |

### 3.4 国内云大厂

| 国内平台 | 迁移状态 | 当前状态与说明 |
| :--- | :---: | :--- |
| **PPIO 派欧云** | **`✅ 已上线 1214`** | 已上线 `deepseek/deepseek-v4.1-flash-1214` 独立模型介绍与接入页（单价以控制台为准）。[PPIO 1214](https://ppio.com/model/deepseek/deepseek-v4.1-flash-1214) |
| **腾讯云 TokenHub** | `✅ 已上线 1214`<br>`🔄 别名已切` | [模型表](https://cloud.tencent.com/document/product/1823/130051)同时列原厂直供 `deepseek/deepseek-flash`（`1214`）和托管双版本。[通用 Token Plan 个人版 3 折](https://cloud.tencent.com/document/product/1823/140042)（`1214` 至 `12-31 12:00 BJT`）于 `2027-01-02` 社区追踪器标 `ended: true`；原厂直供仍为 `6,242 / 12,484` 积分/1B。 |
| **阿里云百炼** | `✅ 已上线 1214` | `deepseek-v4.1-flash-1214` 与 `1017` 并存。[北京按量](https://help.aliyun.com/zh/model-studio/model-pricing) `1214` 闲时 `¥1 / ¥0.02 / ¥4`、忙时 `¥2 / ¥0.04 / ¥8`（[缓存读](https://help.aliyun.com/zh/model-studio/context-cache)按输入 2%）。[Token Plan 个人版、团队版](https://help.aliyun.com/zh/model-studio/token-plan-product-updates)另列限时夜间五折，不与按量价格叠算。 |
| **火山引擎方舟 (`Volcengine Ark`)** | **`✅ 已上线 1214` · `🔄 首推已切`** | `2027-01-02 19:00` 复核：模型详情页维持 **`261214 首推`**；经济版 `deepseek-v4-1-flash-economy-261214` 闲时 **`¥0.8 / ¥0.016 / ¥3.2` = `¥249.68/1B`**（工作日 09–12 / 14–18 忙时，其余闲时），`261017` 仍可调用。[方舟详情页](https://ark.volcengine.com/region:cn-beijing/model/detail?name=deepseek-v4-1-flash) |
| **百度千帆** | `✅ 已上线 1214` | [官方更新记录](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp#2026%E5%B9%B412%E6%9C%88)确认 `deepseek-v4.1-flash-1214`（1M 上下文、`[1, 393216]` 输出、`RPM=60`、支持 `reasoning_effort=none`）；公开人民币单价暂未披露，不外推到 Token Plan。 |
| **ModelScope 魔搭** | `✅ 已上线 1214` *(限额待核)* | `12-14` 开源权重（MIT），`12-16` 社区教程提及 `API-Inference` 已支持 `1214`（具体商用限额待核）。[ModelScope 1214](https://www.modelscope.cn/models/deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| **硅基流动 (`SiliconFlow`)** | **`✅ 已上线 1214` · `🔄 别名已切`** | `12-18` 官宣上线 **`DeepSeek-V4.1-Flash（1214）`**，原 `1017` 直接升级至 `1214`、API 调用方式不变；同步登录 OpenRouter `1214`（Provisional `$0.075/$0.0015/$0.300` = **`$23.41/1B`**）。[模型页](https://cloud.siliconflow.cn/open/models) |
| **国家超算互联网 (`SCNet MaaS`)** | **`✅ 已上线 1214`** | 新增 **`DeepSeek-V4.1-Flash-261214`**；年末至 `2026-12-31` 新客 **`¥0.10` 抢 `1亿 Tokens` 量包**（原价 `¥23`），Token Plan 最低 `¥27/月`。 [SCNet 特惠页](https://www.scnet.cn/home/subject/maas/index.html) |
| **模力方舟 (`MoArk`)** | **`✅ 已上线 1214`** | `12-22` 确认 Serverless API 已挂 `DeepSeek-V4.1-Flash-1214`（`¥1` 起 / `¥4` 起，缓存读待核）。[MoArk](https://moark.com) |
| **华为云 MaaS** | **`✅ 已上线 1214`** | `12-22` 官方模型列表已正式收录 **`deepseek-v4.1-flash-1214`**（支持深度思考开关、Function Call、前缀缓存与续写）。[官方列表](https://support.huaweicloud.com/model-list-maas/model_list_0001.html)；中国站按量两版同价（未命中输入 / 缓存读 / 输出，CNY/M）：高峰 `¥2 / ¥0.04 / ¥8` = **`¥624.20/1B`**，闲时 `¥1 / ¥0.02 / ¥4` = **`¥312.10/1B`**。`1214` 工作日 `09:00–12:00 / 14:00–18:00` 高峰，其余及中国法定节假日/周末闲时；`1017` 每日 `08:00–21:00` 高峰、其余闲时（均北京时间）。不套用至国际站或 Token Plan。[官方计费](https://support.huaweicloud.com/price-maas/price-maas-0002.html) |

### 3.5 预告与非标准快照

- **预告转正**：Together Serverless、Modal 原 `Coming soon` 已有正式型号页和报价，见 §3.2。原 `1017` 对照另列。
- **不适用说明：INTELLECT-4** 为 DeepSeek-V4-Flash-Base 后训练模型，不应作为 DeepSeek V4.1 Flash `1017`/`1214` 同模型价格对照；[独立模型页](https://openrouter.ai/prime-intellect/intellect-4)。
- **不适用说明**：**Meta Direct API**（`api.llama.com` 已于 `2026-07-06` 关闭，当前 API 仅提供 `Muse Ember 1.1`）**不包含 DeepSeek V4.1 Flash**。[OrcaRouter OrcaCyber](https://www.orcarouter.ai/models/orca/orcacyber-flash-1214)、[OrcaRouter Abliterated GGUF](https://huggingface.co/orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF)、[Infron 的 Silk 路线](https://app.infron.ai/provider/silk-compute)、[AI/ML API Uncensored](https://huggingface.co/aimlapi/DeepSeek-V4.1-Flash-1214-Uncensored)、[Oathbreaker Abliterated](https://oathbreaker.ai/models/deepseek-v4-1-flash-1214-abliterated)（含 `oathbreaker-deepseek-v4.1-flash-1214`，`12-18` 复核 Builder/Operator 会员限时免费至 `2026-12-25`）均属 `1214` 衍生，不能代替标准 `1214`，也不能证明普通或免费别名已切。
