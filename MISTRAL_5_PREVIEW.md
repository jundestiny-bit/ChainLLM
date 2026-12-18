# Mistral 5 Preview：同一负载下，直连和 OpenRouter 差多少？

[返回 DeepSeek 主榜](./README.md) · 2026-12-18 北京时间公开报价快照。**这是跨模型对照，不是 DeepSeek 1214/1017 的供应商或替代路由。** 不改计算器、历史实验或既有分层。

| 模型与入口 | 未命中 / 缓存读 / 输出（USD / 百万 tokens） | 每 1B：输入 90% 命中 | 每 1B：零命中 |
| :--- | :--- | ---: | ---: |
| Flash · Mistral 直连 | $0.21 / $0.025 / $0.60 | $71.33 | $229.50 |
| Flash · OpenRouter 标准路由 → Mistral | $0.105 / $0.0125 / $0.30 | $35.66 | $114.75 |
| Nano · Mistral 直连 | $0.105 / $0.0125 / $0.30 | $35.66 | $114.75 |
| Nano · OpenRouter 标准路由 → Mistral | $0.0525 / $0.00625 / $0.15 | $17.83 | $57.38 |

两列均按 95% 输入、5% 输出。左列按 95M 未命中 + 855M 缓存读 + 50M 输出；右列按 950M 未命中 + 50M 输出。**例如，Nano 的 $17.83 预算以 90% 缓存命中为前提；同一路由无缓存时约 $57.38。** 不代表相同任务消耗相同 token 数、具有相同质量或能够命中缓存。

- [Mistral 发布公告](https://mistral.ai/news/mistral-5/)：12 月 17 日发布预览版。Flash 共 422B 参数、激活 24B；Nano 共 95B、激活 7B。开放权重采用修改版 MIT（Mistral Ecosystem Open-Weight 5），不是无条件 MIT；商用托管应另核许可证。激活参数不能当作加载权重的显存需求。
- OpenRouter 的 [Flash 型号页](https://openrouter.ai/mistralai/mistral-5-flash) 与 [Nano 型号页](https://openrouter.ai/mistralai/mistral-5-nano) 均列 1M 上下文、最高 256K 输出、图文输入、工具调用及结构化输出。仅记录标准路由的 50% 折扣，未核实结束日期，不能外推到欧洲地区路由，也未计 OpenRouter 充值费或税费。
- 以上是表价测算，未执行推理、测速、账户验证或留存审计。开权重、低价或可选区域均不能证明所选网关和上游端到端 ZDR。
