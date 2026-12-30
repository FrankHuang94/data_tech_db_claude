"""SVG charts for the executive overview, drawn from data/*.csv. Labels are Chinese; exec_overview_en.py supplies the English ones.

Charts are plain inline SVG so they stay vector-sharp in print and use the page's web fonts.
Palette: Okabe-Ito subset, validated for colour-blind separation on white.
"""
from __future__ import annotations

import csv
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
BLUE, VERM, GREEN, ORANGE, GREY = "#0072B2", "#D55E00", "#009E73", "#E69F00", "#8a939c"
INK, MUTED, GRID = "#1f2a35", "#5b6670", "#e3e8ed"


def rows(name: str) -> list[dict]:
    with open(DATA / f"{name}.csv", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def f(x) -> float | None:
    try:
        return float(str(x).replace(",", ""))
    except ValueError:
        return None


LANG = None              # None = Chinese; exec_overview_en.Charts swaps the words and leaves the drawing code alone


def t(x, y, s, size=11, anchor="start", color=INK, weight=400, extra="") -> str:
    if LANG:
        return "".join(_t(*a[:4], a[5], color, a[4], extra) for a in LANG.labels(x, y, str(s), size, weight, anchor))
    return _t(x, y, s, size, anchor, color, weight, extra)


def _t(x, y, s, size, anchor, color, weight, extra) -> str:
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{color}" '
            f'font-weight="{weight}" {extra}>{html.escape(str(s))}</text>')


def svg(w, h, body, label) -> str:
    if LANG:
        label = LANG.aria(label)
    return (f'<svg class="chart" viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(label)}" '
            f'xmlns="http://www.w3.org/2000/svg">{body}</svg>')


def bar_h(x, y, w, h, color) -> str:
    """Horizontal bar: square at the baseline, rounded data end."""
    r = min(3, w / 2)
    return (f'<path d="M{x:.1f},{y:.1f}h{w - r:.1f}a{r},{r} 0 0 1 {r},{r}v{h - 2 * r:.1f}a{r},{r} 0 0 1 -{r},{r}'
            f'h-{w - r:.1f}z" fill="{color}"/>')


def bar_v(x, y0, w, h, color) -> str:
    r = min(3, h / 2)
    return (f'<path d="M{x:.1f},{y0:.1f}v-{h - r:.1f}a{r},{r} 0 0 1 {r},-{r}h{w - 2 * r:.1f}a{r},{r} 0 0 1 {r},{r}'
            f'v{h - r:.1f}z" fill="{color}"/>')


def hbars(items, w=700, lab=190, row=21, vmax=None, fmt="${:g}B", label="", color=BLUE, note_w=0) -> str:
    """items: (name, value, value_text|None, color|None, note|None)"""
    vmax = vmax or max(i[1] for i in items)
    pw = w - lab - 70 - note_w
    out = []
    for i, it in enumerate(items):
        name, v, vt, c, note = (list(it) + [None] * 5)[:5]
        y = 4 + i * row
        bw = max(pw * v / vmax, 2)
        out.append(t(lab - 8, y + 12.5, name, 11, "end"))
        out.append(bar_h(lab, y + 2, bw, 13, c or color))
        out.append(t(lab + bw + 6, y + 12.5, vt or fmt.format(v), 11, weight=700))
        if note:
            out.append(t(w - 2, y + 12.5, note, 9.5, "end", MUTED))
    out.append(f'<line x1="{lab}" y1="2" x2="{lab}" y2="{4 + len(items) * row}" stroke="#9aa5af" stroke-width="1"/>')
    return svg(w, 8 + len(items) * row, "".join(out), label)


# ---------------------------------------------------------------- charts
def runrate() -> str:
    """Databricks company-stated run-rate vs Snowflake annualised GAAP product revenue."""
    db = [(r["date"], f(r["value_usd_b"])) for r in rows("ch25_databricks_runrate") if r["metric"] == "total_run_rate"]
    db = [d for d in db if d[0] >= "2024-07"]
    sf = {}
    for r in rows("company_financials"):
        if r["company"] == "Snowflake" and r["metric"] == "product_revenue" and r["fiscal_period"].startswith("Q"):
            sf[r["period_end"]] = f(r["value"]) * 4 / 1000
    sf = sorted(sf.items())
    w, h, l, b, top = 700, 235, 40, 34, 24

    def X(d):
        y, m, _ = d.split("-")
        k = (int(y) - 2024) * 12 + int(m) - 7
        return l + (w - l - 185) * k / 27

    def Y(v):
        return h - b - (h - b - top) * v / 8
    o = []
    for v in (0, 2, 4, 6, 8):
        o.append(f'<line x1="{l}" x2="{w - 185 + 6}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{GRID}"/>')
        o.append(t(l - 6, Y(v) + 4, f"${v}B", 10, "end", MUTED))
    for d, lab in (("2024-07-31", "2024-07"), ("2025-01-31", "2025-01"), ("2025-07-31", "2025-07"),
                   ("2026-01-31", "2026-01"), ("2026-07-31", "2026-07"), ("2026-10-31", "10 月")):
        o.append(t(X(d), h - b + 16, lab, 10, "middle", MUTED))
    for series, c in ((db, VERM), (sf, BLUE)):
        o.append(f'<polyline fill="none" stroke="{c}" stroke-width="2.2" stroke-linejoin="round" points="'
                 + " ".join(f"{X(d):.1f},{Y(v):.1f}" for d, v in series) + '"/>')
        for d, v in series:
            o.append(f'<circle cx="{X(d):.1f}" cy="{Y(v):.1f}" r="4.2" fill="{c}" stroke="#fff" stroke-width="1.6"/>')
    for d, v in db:
        o.append(t(X(d) - 4, Y(v) - 9, f"${v:g}B" if d < "2026-07" else f">${v:g}B", 10, "end", INK, 700))
    for d, v in sf:
        o.append(t(X(d) + (5 if d < "2026-10" else 8), Y(v) + 16, f"${v:.2f}B", 10, "start" if d < "2026-10" else "middle", INK))
    x = w - 158
    o.append(f'<circle cx="{x}" cy="30" r="4.5" fill="{VERM}"/>' + t(x + 9, 34, "Databricks", 11, weight=700))
    o.append(t(x + 9, 48, "公司披露的年化运行率", 9.5, color=MUTED) + t(x + 9, 60, "（下限值，未经审计）", 9.5, color=MUTED))
    o.append(f'<circle cx="{x}" cy="104" r="4.5" fill="{BLUE}"/>' + t(x + 9, 108, "Snowflake", 11, weight=700))
    o.append(t(x + 9, 122, "季度产品收入 × 4", 9.5, color=MUTED) + t(x + 9, 134, "（GAAP，本书年化）", 9.5, color=MUTED))
    return svg(w, h, "".join(o), "Databricks 年化运行率与 Snowflake 年化产品收入对比折线图")


def dbx_valuation() -> str:
    pts = [("2019-10", 6.2), ("2021-02", 28), ("2021-08", 38), ("2023-09", 43), ("2024-12", 62), ("2025-08", 100),
           ("2025-12", 134), ("2026-08", 190), ("2026-12", 236)]
    src = {(r["date"][:7], f(r["post_money_valuation_usd_b"])) for r in rows("private_funding") if r["company"] == "Databricks"}
    for p in pts:
        assert p in src, f"Databricks round {p} not in private_funding.csv"
    w, h, b, top = 700, 170, 26, 20
    o, bw = [], 46
    step = (w - 40) / len(pts)
    o.append(f'<line x1="20" x2="{w - 20}" y1="{h - b}" y2="{h - b}" stroke="#9aa5af"/>')
    for i, (d, v) in enumerate(pts):
        x = 20 + step * i + (step - bw) / 2
        hh = (h - b - top) * v / 240
        o.append(bar_v(x, h - b, bw, hh, BLUE if d < "2026-12" else VERM))
        o.append(t(x + bw / 2, h - b - hh - 5, f"${v:g}B", 11, "middle", weight=700))
        o.append(t(x + bw / 2, h - b + 15, d, 10, "middle", MUTED))
    return svg(w, h, "".join(o), "Databricks 历轮估值柱状图")


def snow_growth() -> str:
    """Two panels: product revenue growth; NRR."""
    g = [("FY22", None), ("FY23", None), ("FY24", None), ("FY25", None), ("FY26", None)]
    pr, nrr = {}, {}
    for r in rows("company_financials"):
        if r["company"] != "Snowflake":
            continue
        if r["metric"] == "product_revenue":
            pr[r["fiscal_period"]] = f(r["value"])
        if r["metric"] == "nrr_pct":
            nrr[r["fiscal_period"]] = f(r["value"])
        if r["metric"] == "product_revenue_growth_yoy_pct":
            pr["g" + r["fiscal_period"]] = f(r["value"])
    A = []
    for a, _ in g:
        y = int(a[2:])
        A.append((a, round((pr[f"FY20{y}"] / pr[f"FY20{y - 1}"] - 1) * 100), nrr[f"FY20{y}"]))
    for q in ("Q1", "Q2", "Q3"):
        A.append((f"{q} FY27", pr[f"g{q} FY2027"], nrr[f"{q} FY2027"]))
    w, h, b = 700, 185, 26
    o = []
    for k, (title, idx, vmax, base) in enumerate((("产品收入同比增速（GAAP，%）", 1, 120, 0), ("净收入留存率 NRR（公司披露，%）", 2, 200, 0))):
        x0, pw = 8 + k * 352, 336
        o.append(t(x0, 13, title, 11, weight=700))
        o.append(f'<line x1="{x0}" x2="{x0 + pw}" y1="{h - b}" y2="{h - b}" stroke="#9aa5af"/>')
        st = pw / len(A)
        for i, a in enumerate(A):
            hh = (h - b - 36) * a[idx] / vmax
            x = x0 + st * i + (st - 24) / 2
            o.append(bar_v(x, h - b, 24, hh, BLUE if i < 5 else VERM))
            o.append(t(x + 12, h - b - hh - 4, f"{a[idx]:.0f}", 10.5, "middle", weight=700))
            lab = a[0].split(" ")
            o.append(t(x + 12, h - b + 12, lab[0], 9.5, "middle", MUTED))
            if len(lab) > 1:
                o.append(t(x + 12, h - b + 22, lab[1], 8.5, "middle", MUTED))
    return svg(w, h, "".join(o), "Snowflake 产品收入增速与净收入留存率双联柱状图")


def snow_bridge() -> str:
    """Q3 FY2027 GAAP operating margin to non-GAAP bridge (% of revenue)."""
    rev, gaap, sbc, amort, ng = 1735.4, -224.5, 470.9, 42.3, 288.2
    assert abs(gaap + sbc + amort - ng) < 1.0
    steps = [("GAAP 营业利润率", 0, gaap / rev * 100, VERM), ("＋ 股权激励相关费用", gaap / rev * 100, (gaap + sbc) / rev * 100, ORANGE),
             ("＋ 收购无形资产摊销", (gaap + sbc) / rev * 100, ng / rev * 100, GREY), ("非 GAAP 营业利润率", 0, ng / rev * 100, BLUE)]
    labels = ["−12.9%", "+27.1 点", "+2.4 点", "+16.6%"]
    w, h, lab = 700, 104, 170

    def X(v):
        return lab + (w - lab - 90) * (v + 15) / 34
    o = [f'<line x1="{X(0):.1f}" x2="{X(0):.1f}" y1="0" y2="{h}" stroke="#9aa5af"/>', ]
    for i, (n, a, z, c) in enumerate(steps):
        y = 6 + i * 25
        lo, hi = min(a, z), max(a, z)
        o.append(t(lab - 26, y + 12, n, 11, "end"))
        o.append(f'<rect x="{X(lo):.1f}" y="{y}" width="{X(hi) - X(lo):.1f}" height="15" fill="{c}" rx="2"/>')
        o.append(t(X(hi) + 7 if i else X(0) + 7, y + 12, labels[i], 11, weight=700))
    return svg(w, h, "".join(o), "Snowflake Q3 FY2027 从 GAAP 到非 GAAP 营业利润率的桥")


def cloud() -> str:
    last = {}
    for r in rows("ch28_cloud_segments"):
        if f(r["revenue_usd_b"]):
            last[r["provider"]] = (f(r["revenue_usd_b"]), f(r["yoy_growth_pct"]))
    order = [("AWS", "AWS（Q3 2026）"), ("Microsoft Azure", "Azure（Q1 FY2027）"), ("Google Cloud", "Google Cloud（Q3 2026）"),
             ("Oracle OCI", "Oracle OCI（Q1 FY2027）")]
    w, h = 700, 122
    o = [t(150, 13, "季度收入（$B）", 11, weight=700), t(440, 13, "同比增速（%）", 11, weight=700)]
    for i, (k, n) in enumerate(order):
        y = 24 + i * 24
        rev, g = last[k]
        o.append(t(142, y + 12, n, 10.5, "end"))
        o.append(bar_h(150, y, 200 * rev / 46, 14, BLUE) + t(150 + 200 * rev / 46 + 6, y + 12, f"{rev:.1f}", 11, weight=700))
        o.append(bar_h(440, y, 200 * g / 121, 14, VERM) + t(440 + 200 * g / 121 + 6, y + 12, f"+{g:.0f}%", 11, weight=700))
    for x in (150, 440):
        o.append(f'<line x1="{x}" x2="{x}" y1="20" y2="{h - 2}" stroke="#9aa5af"/>')
    return svg(w, h, "".join(o), "四大云厂商最新季度云收入与增速")


def comps_points():
    pts = []
    for r in rows("public_comps"):
        m, g = f(r["ev_ntm_revenue"]), f(r["revenue_growth_yoy_pct"])
        if m is None or g is None or r["company"].startswith("Confluent"):
            continue
        pts.append((r["ticker"].split(" ")[0], g, m))
    return pts


def ols(p):
    n = len(p)
    mx, my = sum(a[1] for a in p) / n, sum(a[2] for a in p) / n
    sxy = sum((a[1] - mx) * (a[2] - my) for a in p)
    sxx, syy = sum((a[1] - mx) ** 2 for a in p), sum((a[2] - my) ** 2 for a in p)
    k = sxy / sxx
    return k, my - k * mx, sxy ** 2 / (sxx * syy), n


def comps() -> str:
    pts = comps_points()
    fit = [p for p in pts if p[2] < 40]
    k, c, r2, n = ols(fit)
    w, h, l, b, top = 700, 305, 38, 38, 12

    def X(g):
        return l + (w - l - 14) * (g + 32) / 90

    def Y(m):
        return h - b - (h - b - top) * m / 18
    o = []
    for v in (0, 5, 10, 15):
        o.append(f'<line x1="{l}" x2="{w - 10}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{GRID}"/>' + t(l - 6, Y(v) + 4, f"{v}x", 10, "end", MUTED))
    for g in (-20, 0, 20, 40):
        o.append(t(X(g), h - b + 16, f"{g}%", 10, "middle", MUTED))
    o.append(t((l + w) / 2, h - 5, "最近一个季度收入同比增速", 10.5, "middle", MUTED))
    o.append(f'<line x1="{X(-29):.1f}" y1="{Y(k * -29 + c):.1f}" x2="{X(55):.1f}" y2="{Y(k * 55 + c):.1f}" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="6 4"/>')
    o.append(t(X(57), Y(1.2), f"虚线为回归线：倍数 ≈ {c:.1f} + {k:.2f} × 增速，R² = {r2:.2f}（{n} 家）", 10, "end", MUTED))
    hl = {"SNOW": VERM, "P": VERM, "MDB": VERM, "NTAP": VERM, "RBRK": VERM}
    # Label only points that stand clear of the 10-25% growth cluster; the page table and chapter 37 carry the rest.
    label = {"SNOW": "SNOW", "DDOG": "DDOG", "RBRK": "RBRK", "MSFT": "MSFT", "P": "P", "NTAP": "NTAP", "ORCL": "ORCL", "MDB": "MDB",
             "TDC": "Teradata", "AI": "C3.ai", "IBM": "IBM"}
    dy = {"MDB": 13, "IBM": 14}
    side = {"IBM": "end"}
    for tk, g, m in pts:
        if m > 40:
            continue
        col = hl.get(tk, BLUE)
        o.append(f'<circle cx="{X(g):.1f}" cy="{Y(m):.1f}" r="{5 if tk in hl else 4.2}" fill="{col}" stroke="#fff" stroke-width="1.6"/>')
        s = side.get(tk, "start")
        if tk in label:
            o.append(t(X(g) + (7 if s == "start" else -7), Y(m) + dy.get(tk, 4), label[tk], 10.5, s, INK, 700 if tk in hl else 400))
    o.append(t(X(-29), Y(17), "Palantir（增速 96%，50.7x）超出坐标范围，未参与回归", 10, color=MUTED))
    return svg(w, h, "".join(o), "上市可比公司 EV/未来12个月收入 与增速散点图")


def private_marks() -> str:
    best = {}
    for r in rows("private_funding"):
        v = f(r["post_money_valuation_usd_b"])
        if v and (r["company"] not in best or r["date"] > best[r["company"]][1]):
            best[r["company"]] = (v, r["date"], r["valuation_basis"])
    skip = {"Snowflake", "Databricks", "Dremio", "Firebolt", "Weights & Biases", "dbt Labs"}
    items = sorted(((k, *v) for k, v in best.items() if k not in skip), key=lambda x: -x[1])[:12]
    zh = {"company-stated": "公司披露", "press-reported": "媒体报道"}
    ex = {"Scale AI": "隐含，Meta 购入 49%"}
    return hbars([(k, v, f"${v:g}B", BLUE if d >= "2025" else GREY, f"{d[:7]} · {ex.get(k, zh.get(b, b))}") for k, v, d, b in items],
                 lab=120, row=20, note_w=140, label="私营公司最新估值条形图")


def ma_years() -> str:
    yr = {}
    for r in rows("ma_deals"):
        yr[r["date"][:4]] = yr.get(r["date"][:4], 0) + 1
    ys = [str(y) for y in range(2014, 2027)]
    w, h, b = 700, 150, 22
    st = (w - 20) / len(ys)
    o = [f'<line x1="10" x2="{w - 10}" y1="{h - b}" y2="{h - b}" stroke="#9aa5af"/>']
    for i, y in enumerate(ys):
        v = yr.get(y, 0)
        hh = (h - b - 18) * v / 48
        x = 10 + st * i + (st - 24) / 2
        o.append(bar_v(x, h - b, 24, hh, VERM if y >= "2025" else BLUE) + t(x + 12, h - b - hh - 4, v, 11, "middle", weight=700))
        o.append(t(x + 12, h - 6, y, 10, "middle", MUTED))
    return svg(w, h, "".join(o), "按年份统计的并购交易数")


def ma_top() -> str:
    names = [("CrowdStrike", "Zscaler", "CrowdStrike → Zscaler"), ("Cisco", "Splunk", "Cisco → Splunk"),
             ("Meta", "Scale AI", "Meta → Scale AI（49%）"), ("IBM", "Confluent", "IBM → Confluent"),
             ("Salesforce", "Informatica", "Salesforce → Informatica"), ("Proofpoint", "Varonis", "Proofpoint → Varonis"),
             ("Palo Alto", "Applied Compute", "Palo Alto → Applied Compute"), ("Databricks", "Tabular", "Databricks → Tabular"),
             ("Veeam", "Securiti", "Veeam → Securiti"), ("Databricks", "MosaicML", "Databricks → MosaicML"),
             ("Databricks", "Neon", "Databricks → Neon"), ("Snowflake", "Observe", "Snowflake → Observe"),
             ("Everpure", "1touch", "Everpure → 1touch")]
    d = rows("ma_deals")
    zh = {"disclosed": "已披露", "press-reported": "媒体报道"}
    out = []
    for a, tg, n in names:
        r = next(x for x in d if x["acquirer"].startswith(a) and x["target"].startswith(tg))
        v = f(r["value_usd_m"]) / 1000
        vt = f"${v:.1f}B" if v >= 1 else f"${v * 1000:.0f}M"
        out.append((n, v, vt, VERM if a == "Everpure" else BLUE, f"{r['date'][:7]} · {zh[r['value_basis']]}{'，待完成' if r['status'] == 'pending' else ''}"))
    return hbars(out, lab=190, row=19, note_w=150, label="标志性数据行业交易金额")


def everpure_rev() -> str:
    fin = {(r["fiscal_period"], r["metric"]): f(r["value"]) for r in rows("company_financials") if r["company"].startswith("Everpure")}
    qs = [("Q3 FY2026", "2025 年 8–10 月"), ("Q2 FY2027", "2026 年 5–7 月"), ("Q3 FY2027", "2026 年 8–10 月")]
    w, h = 700, 104
    o = [f'<rect x="150" y="0" width="10" height="10" fill="{BLUE}"/>' + t(164, 9.5, "产品收入", 10.5) +
         f'<rect x="236" y="0" width="10" height="10" fill="{GREEN}"/>' + t(250, 9.5, "订阅服务收入", 10.5)]
    for i, (q, d) in enumerate(qs):
        y = 20 + i * 28
        p, s = fin[(q, "product_revenue")], fin[(q, "subscription_services_revenue")]
        k = 440 / 1460
        o.append(t(142, y + 9, q, 11, "end", weight=700) + t(142, y + 21, d, 9, "end", MUTED))
        o.append(f'<rect x="150" y="{y}" width="{p * k:.1f}" height="19" fill="{BLUE}"/>')
        o.append(f'<rect x="{152 + p * k:.1f}" y="{y}" width="{s * k:.1f}" height="19" fill="{GREEN}" rx="2"/>')
        o.append(t(156, y + 13.5, f"${p:.0f}M", 10.5, color="#fff", weight=700) + t(158 + p * k, y + 13.5, f"${s:.0f}M", 10.5, color="#fff", weight=700))
        o.append(t(158 + (p + s) * k, y + 13.5, f"合计 ${round(p + s, 1):,g}M" if p + s < 1000 else f"合计 ${p + s:,.0f}M", 10.5, weight=700))
    return svg(w, h, "".join(o), "Everpure 产品与订阅服务收入堆叠条形图")


def vector_cost() -> str:
    return hbars([("HNSW，全部放内存", 25600, "$25,600", VERM, "DRAM 3,200 GB"), ("HNSW，int8 压缩＋重打分", 7500, "$7,500", BLUE, "DRAM 896 GB ＋ NVMe 3.1 TB"),
                  ("DiskANN，图在闪存上", 1004, "$1,004", GREEN, "DRAM 64 GB ＋ NVMe 4.1 TB")], lab=160, row=23, note_w=170, label="十亿向量三种索引设计的介质成本")


def market() -> str:
    items = [("AI 基础设施（服务器＋存储）", 318, "2025 · IDC 估算"), ("数据与分析软件（含 DBMS）", 175.17, "2024 · Gartner 估算"),
             ("数据库管理系统 DBMS", 119.7, "2024 · Gartner 估算"), ("分析平台（含 BI、数据科学）", 41.92, "2024 · Gartner 估算"),
             ("数据管理（不含 DBMS）", 11.1, "2023 · Gartner 估算"), ("数据集成软件", 5.9, "2024 · Gartner 估算")]
    return hbars([(n, v, f"${v:g}B", BLUE, s) for n, v, s in items], lab=190, row=20, note_w=120, label="各细分市场规模")


CHARTS = {k: v for k, v in globals().items() if callable(v) and k in
          ("runrate", "dbx_valuation", "snow_growth", "snow_bridge", "cloud", "comps", "private_marks", "ma_years", "ma_top",
           "everpure_rev", "vector_cost", "market")}

if __name__ == "__main__":
    for name, fn in CHARTS.items():
        print(name, len(fn()))
    print("OLS", ols([p for p in comps_points() if p[2] < 40]))
