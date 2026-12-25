#!/usr/bin/env python3
"""ChainLLM 单一数据源校验与同步脚本（零第三方依赖）。

从 `data/deepseek.json` 与 `data/glm54.json` 校验数据、生成前端同步包
`data/bundle.js` 以及等比缩放的 SVG 成本对比图。
"""

from __future__ import annotations

import json
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DEFAULT_FX_RATE = 7.25
BAR_STYLES = {
    "emerald": ("#064e3b", "#10b981", "#34d399", "#6ee7b7", "url(#barEmerald)"),
    "sky": ("#0c4a6e", "#38bdf8", "#38bdf8", "#bae6fd", "url(#barSky)"),
    "amber": ("#451a03", "#fbbf24", "#fbbf24", "#fde68a", "url(#barAmber)"),
    "purple": ("#2e1065", "#a78bfa", "#c4b5fd", "#ddd6fe", "url(#barPurple)"),
    "coral": ("#450a0a", "#f87171", "#fca5a5", "#fecaca", "url(#barCoral)"),
}
VALID_CATEGORIES = {"tier1", "tier2", "tier3", "uncensored", "domestic", "free"}
VALID_ZDR = {"yes", "no", "caution"}


def calc_1b_cost(item: dict) -> float:
    """计算单个服务商节点在标准重度 Agent 负载（1B tokens）下的美元总成本。

    统一口径：1B tokens = 95M 未命中输入 + 855M 缓存读取 + 50M 输出。
    若节点为固定包月，则直接返回月费（CNY 按默认汇率 7.25 折算 USD）。

    Args:
        item: 单个服务商节点字典，包含 input、cache、output、currency、
            monthlyFee、isFlatMonthly、includeFeeMultiplier 等字段。

    Returns:
        float: 折算后的美元 1B 总成本。
    """
    fee = float(item.get("monthlyFee") or 0.0)
    currency = item.get("currency", "USD")
    if item.get("isFlatMonthly"):
        return fee / DEFAULT_FX_RATE if currency == "CNY" else fee

    raw = (
        95.0 * float(item["input"])
        + 855.0 * float(item["cache"])
        + 50.0 * float(item["output"])
        + fee
    )
    multiplier = float(item.get("includeFeeMultiplier") or 1.0)
    total = raw * multiplier
    return total / DEFAULT_FX_RATE if currency == "CNY" else total


def validate_dataset(dataset: dict, name: str) -> None:
    """校验模型数据集的顶层结构、节点必填字段、ID 唯一性及图表引用完整性。

    Args:
        dataset: 从 JSON 文件读取的模型数据集字典。
        name: 数据集名称（用于异常提示定位）。

    Returns:
        None: 校验通过时无返回值；发现异常时抛出 ValueError。
    """
    required_top = ("modelKey", "title", "updatedAt", "baselineId", "providers", "chartItems")
    for key in required_top:
        if key not in dataset:
            raise ValueError(f"[{name}] 缺少必填顶层字段: {key}")

    seen_ids: set[str] = set()
    for idx, p in enumerate(dataset["providers"]):
        pid = p.get("id")
        if not pid or not isinstance(pid, str):
            raise ValueError(f"[{name}] 第 {idx} 条节点缺少有效 id")
        if pid in seen_ids:
            raise ValueError(f"[{name}] 存在重复节点 id: {pid}")
        seen_ids.add(pid)

        for price_key in ("input", "cache", "output"):
            val = p.get(price_key)
            if not isinstance(val, (int, float)) or val < 0:
                raise ValueError(f"[{name}:{pid}] {price_key} 必须为非负数值，实际: {val}")
        if p.get("category") not in VALID_CATEGORIES:
            raise ValueError(f"[{name}:{pid}] 非法 category: {p.get('category')}")
        if p.get("zdr") not in VALID_ZDR:
            raise ValueError(f"[{name}:{pid}] 非法 zdr: {p.get('zdr')}")

    if dataset["baselineId"] not in seen_ids:
        raise ValueError(f"[{name}] baselineId 不在 providers 中: {dataset['baselineId']}")
    for ci in dataset["chartItems"]:
        if ci["id"] not in seen_ids:
            raise ValueError(f"[{name}] chartItem id 不在 providers 中: {ci['id']}")


def render_cost_chart_svg(dataset: dict) -> str:
    """根据数据集与官方基准节点自动生成暗色风格的 1B 成本对比 SVG 柱状图。

    Args:
        dataset: 已通过 validate_dataset 校验的模型数据集字典。

    Returns:
        str: 可直接写入 .svg 文件的完整 UTF-8 XML 字符串。
    """
    by_id = {p["id"]: p for p in dataset["providers"]}
    base_cost = calc_1b_cost(by_id[dataset["baselineId"]])
    chart_max = base_cost if base_cost > 0 else 100.0
    max_width = 440.0

    # 生成 5 档横轴刻度（0, 25%, 50%, 75%, 基准）
    tick_specs = [
        (280.0, "$0"),
        (280.0 + max_width * 0.25, f"${chart_max * 0.25:.0f}"),
        (280.0 + max_width * 0.50, f"${chart_max * 0.50:.0f}"),
        (280.0 + max_width * 0.75, f"${chart_max * 0.75:.0f}"),
        (720.0, f"${chart_max:.2f}"),
    ]

    legend_parts = []
    for i, lg in enumerate(dataset.get("chartLegend", [])[:3]):
        lx = i * 96
        legend_parts.append(
            f'    <rect x="{lx}" y="0" width="88" height="24" rx="12" fill="{lg["bg"]}" stroke="{lg["border"]}" stroke-width="1" />\n'
            f'    <circle cx="{lx + 14}" cy="12" r="4" fill="{lg["color"]}" />\n'
            f'    <text x="{lx + 24}" y="16" fill="{lg["text"]}">{escape(lg["label"])}</text>'
        )

    rows_svg = []
    for idx, ci in enumerate(dataset["chartItems"]):
        item = by_id[ci["id"]]
        cost = calc_1b_cost(item)
        width = min(max_width, max(6.0, (cost / chart_max) * max_width))
        y = 106 + idx * 38
        bg, stroke, icon_color, text_color, bar_fill = BAR_STYLES.get(ci.get("barStyle", "sky"), BAR_STYLES["sky"])

        if ci.get("badge"):
            badge_text = ci["badge"]
        else:
            diff_pct = (cost - chart_max) / chart_max * 100.0
            badge_text = f"{diff_pct:+.1f}%" if abs(diff_pct) >= 0.05 else "0.0%"

        rows_svg.append(
            f'  <g transform="translate(28, {y})">\n'
            f'    <rect x="0" y="2" width="24" height="24" rx="6" fill="{bg}" stroke="{stroke}" stroke-width="1" />\n'
            f'    <circle cx="12" cy="14" r="4.5" fill="{icon_color}" opacity="0.9" />\n'
            f'    <text x="34" y="18" fill="#f1f5f9" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', \'Noto Sans SC\', sans-serif" font-size="13" font-weight="600">{escape(ci["label"])}</text>\n'
            f'    <rect x="252" y="5" width="440" height="18" rx="9" fill="#1e293b" opacity="0.7" />\n'
            f'    <rect x="252" y="5" width="{width:.1f}" height="18" rx="9" fill="{bar_fill}" />\n'
            f'    <text x="706" y="18" fill="#f8fafc" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="13" font-weight="700">${cost:.2f}</text>\n'
            f'    <rect x="774" y="4" width="88" height="20" rx="10" fill="{bg}" stroke="{stroke}" stroke-width="0.9" />\n'
            f'    <text x="818" y="18" fill="{text_color}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11.5" font-weight="700" text-anchor="middle">{escape(badge_text)}</text>\n'
            f'  </g>'
        )

    footer_text = f"{dataset.get('chartFooter', '')} 更新：{dataset['updatedAt']}"
    title_text = escape(dataset.get("chartTitle", "1B Tokens 重度 Agent 预计花费对比 (USD)"))
    sub_text = escape(f"{dataset['title']} · {dataset.get('subtitle', '')}")
    tick_lines = "\n".join(f'    <line x1="{x:.1f}" y1="100" x2="{x:.1f}" y2="534" />' for x, _ in tick_specs[1:])
    tick_labels = "\n".join(f'    <text x="{x:.1f}" y="555">{escape(lbl)}</text>' for x, lbl in tick_specs)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 606" width="920" height="606" role="img" aria-label="{escape(dataset['title'])} 1B Tokens 预计花费对比">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0d1117" />
      <stop offset="100%" stop-color="#111827" />
    </linearGradient>
    <linearGradient id="accentIcon" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#38bdf8" />
      <stop offset="100%" stop-color="#7c3aed" />
    </linearGradient>
    <linearGradient id="barEmerald" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#10b981" />
      <stop offset="100%" stop-color="#34d399" />
    </linearGradient>
    <linearGradient id="barSky" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0284c7" />
      <stop offset="100%" stop-color="#38bdf8" />
    </linearGradient>
    <linearGradient id="barAmber" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#d97706" />
      <stop offset="100%" stop-color="#fbbf24" />
    </linearGradient>
    <linearGradient id="barPurple" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#7c3aed" />
      <stop offset="100%" stop-color="#a78bfa" />
    </linearGradient>
    <linearGradient id="barCoral" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#dc2626" />
      <stop offset="100%" stop-color="#f87171" />
    </linearGradient>
    <pattern id="gridPattern" width="44" height="44" patternUnits="userSpaceOnUse">
      <path d="M 44 0 L 0 0 0 44" fill="none" stroke="#1f2937" stroke-width="0.6" opacity="0.45" />
    </pattern>
  </defs>

  <rect x="1" y="1" width="918" height="604" rx="16" fill="url(#bgGrad)" stroke="#30363d" stroke-width="1.5" />
  <rect x="2" y="2" width="916" height="602" rx="15" fill="url(#gridPattern)" opacity="0.45" />
  <rect x="28" y="18" width="864" height="2" rx="1" fill="url(#accentIcon)" opacity="0.65" />

  <g transform="translate(28, 34)">
    <rect x="0" y="0" width="44" height="44" rx="12" fill="url(#accentIcon)" opacity="0.18" stroke="#38bdf8" stroke-width="1.2" />
    <path d="M24 9 L13 24 H21 L19 35 L31 20 H23 Z" fill="#38bdf8" stroke="#bae6fd" stroke-width="0.8" stroke-linejoin="round" />
  </g>

  <text x="86" y="53" fill="#f8fafc" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans SC', sans-serif" font-size="19" font-weight="700">
    {title_text}
  </text>
  <text x="86" y="74" fill="#94a3b8" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans SC', sans-serif" font-size="12.5">
    {sub_text}
  </text>

  <g transform="translate(612, 42)" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans SC', sans-serif" font-size="11.5" font-weight="600">
{chr(10).join(legend_parts)}
  </g>

  <g stroke="#334155" stroke-width="1" stroke-dasharray="3,4" opacity="0.55">
{tick_lines}
  </g>
  <g stroke="#475569" stroke-width="1.4">
    <line x1="280" y1="100" x2="280" y2="534" />
    <line x1="280" y1="534" x2="728" y2="534" />
  </g>
  <g fill="#94a3b8" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11" font-weight="600" text-anchor="middle">
    <text x="242" y="555" fill="#64748b" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans SC', sans-serif" text-anchor="end">横轴 (USD):</text>
{tick_labels}
  </g>

{chr(10).join(rows_svg)}

  <text x="28" y="584" fill="#64748b" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans SC', sans-serif" font-size="11">
    {escape(footer_text)}
  </text>
</svg>
"""


def sync_all() -> None:
    """批量校验全部模型 JSON 数据集，重绘对应 SVG 成本图并写出前端同步包 data/bundle.js。

    Args:
        无。

    Returns:
        None: 直接写出生成文件并在标准输出打印同步摘要。
    """
    bundle: dict[str, dict] = {}
    json_files = sorted(
        DATA_DIR.glob("*.json"),
        key=lambda p: (0 if p.stem == "deepseek" else 1, p.stem),
    )
    for path in json_files:
        filename = path.name
        dataset = json.loads(path.read_text(encoding="utf-8"))
        validate_dataset(dataset, filename)

        svg_path = ROOT / dataset["chartOutput"]
        svg_path.parent.mkdir(parents=True, exist_ok=True)
        svg_path.write_text(render_cost_chart_svg(dataset), encoding="utf-8")

        bundle[dataset["modelKey"]] = dataset
        print(
            f"[sync] {filename} OK -> {len(dataset['providers'])} providers, "
            f"chart={dataset['chartOutput']}"
        )

    bundle_js = (
        "// Auto-generated by scripts/sync_repo.py — DO NOT EDIT DIRECTLY\n"
        "window.CHAINLLM_DATA = "
        + json.dumps(bundle, ensure_ascii=False, separators=(",", ":"))
        + ";\n"
    )
    (DATA_DIR / "bundle.js").write_text(bundle_js, encoding="utf-8")
    print(f"[sync] data/bundle.js written ({len(bundle_js)} bytes)")


if __name__ == "__main__":
    sync_all()
