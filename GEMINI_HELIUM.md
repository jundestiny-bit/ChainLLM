# Gemini Helium：标准路由与 Flex 不同价

[返回 DeepSeek 雷达](./README.md) · 核价日期：2026-12-19（北京时间）

以下为美元 / 百万文本 tokens 的公开 API 报价，不是 Google AI Pro 等个人订阅权益。新模型不与 DeepSeek Flash 的单位任务质量或性价比直接排名。

| 平台 / 路由 | 未缓存输入 | 输出 | 100 万未缓存输入＋10 万输出 |
| --- | ---: | ---: | ---: |
| Google Gemini API · Standard | $1.50 | $7.50 | $2.25 |
| Google Gemini API · Flex | $0.75 | $3.75 | $1.125 |
| OpenRouter · Google AI Studio / Google Vertex，Standard | $1.50 | $7.50 | $2.25 |
| OpenRouter · Google AI Studio Flex，需显式选用 | $0.75 | $3.75 | $1.125 |

[Google 直连价目](https://ai.google.dev/gemini-api/docs/pricing#gemini-helium)按计费档区分，输出包括思考 tokens；[OpenRouter 型号页](https://openrouter.ai/google/gemini-helium)将两个标准端点与 AI Studio Flex 分列。不要把 Flex 起价当作普通请求默认成交价，也不要假设 Google Vertex 的标准路由支持此 Flex 价。例子不含缓存存储、工具和充值等费用，未实测账户准入、速度或账单。

[Vercel 官方公告](https://vercel.com/changelog/gemini-helium-now-available-on-ai-gateway)确认 Gateway 可调用 `google/gemini-helium`；“可路由”不表示[精选 Token Pass 模型列表](https://vercel.com/docs/ai-gateway/token-pass#featured-models-and-providers)含它，更不证明个人订阅额度、特定上游或 ZDR 条件。

> **2026-12-21 补充 · Gemini 4 Prompt Caching 变更**：自 **`2027-01-12`** 起，全部 Gemini 4 模型缓存写入改为收取 **`1.25×` 基础输入价**；隐式缓存默认最短 **`5 分钟 TTL`**，保留 **`95%` 读取折扣（`0.05×`）**。可通过 `cache_control={"mode": "off"}` 关闭写入。来源：[Google AI Studio Release Notes](https://aistudio.google.com/docs/changelog)。
