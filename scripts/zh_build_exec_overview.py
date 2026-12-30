#!/usr/bin/env python3
"""Build the executive overview PDF. This file holds the machinery and the Chinese edition's strings;
build_exec_overview.py reuses all of it for the English edition.

Source   : Chinese translation/executive-overview/*.md  (one file per part, one `=== id` block per printed page)
Charts   : scripts/zh_exec_overview_charts.py (vector SVG drawn from data/*.csv)
Diagrams : scripts/zh_exec_overview_diagrams.py, plus the {{flow}}, {{stack}} and {{kpi}} macros
Pictures : scripts/zh_exec_overview_pictures.py (run it first if a drawing changes)
Output   : Chinese translation/AI-Data-Atlas-zh-executive-overview.pdf

Every block is exactly one A4 page, so contents page numbers are exact. The renderer measures each page and the
build fails if any page overflows.

Usage: python3 scripts/zh_build_exec_overview.py --fonts /path/to/node_modules/@fontsource
"""
from __future__ import annotations

import argparse
import html
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import markdown
from pypdf import PdfReader, PdfWriter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from zh_exec_overview_charts import CHARTS  # noqa: E402
from zh_exec_overview_diagrams import DIAGRAMS  # noqa: E402
from zh_exec_overview_pictures import OUT as PIC_DIR, PARTS as PIC_PARTS, ROWS as PIC_ROWS  # noqa: E402
from svgkit import C as PIC_COLORS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
# Everything that differs between languages. build_exec_overview.py has the English counterpart.
ZH = {
    "html": "zh-CN", "src": ROOT / "Chinese translation" / "executive-overview",
    "out": ROOT / "Chinese translation" / "AI-Data-Atlas-zh-executive-overview.pdf",
    "pictures": PIC_DIR, "pic_parts": {n: nm for n, (nm, _) in PIC_PARTS.items()}, "pic_rows": PIC_ROWS,
    "fonts": ("noto-serif-sc", "noto-sans-sc"), "css": lambda css: css,
    "nowrap": 11, "zoom": 1.12,                     # a first table column no longer than this never wraps; largest page scale
    "parts": {"0": "先看这里", "A": "全局图景", "B": "技术基础", "C": "AI 数据栈", "D": "关键公司",
              "E": "商业、估值与并购", "F": "历史与未来", "G": "对 Everpure 的启示", "H": "会议工具箱"},
    "gap": "　", "finish": lambda h: h, "fig": "图 {}", "page": "第 {} 页", "picture": "图解", "table": ("部件", "它做什么", "怎么做到"),
    "refs": "<b>深入阅读</b>：第 {} 章。", "sources": "<b>资料</b>：{}", "see": "<b>看原件</b>：{}。", "see_sep": "；",
    "running": "AI 数据图谱 · 高管速览　|　数据截至 2026-12-03，12-30 核对", "title": "AI 数据图谱 · 高管速览", "cover": "封面",
    "subject": "AI Data Atlas executive overview (Simplified Chinese), data as of 2026-12-03",
    "count": lambda text: f"{len(re.findall(r'[\u4e00-\u9fff]', text)):,} Chinese characters",
}

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body { font-family: 'Noto Serif SC','WenQuanYi Zen Hei',serif; font-size: 10.5pt; line-height: 1.6; color: #1f2a35; }
.pg { width: 210mm; height: 297mm; padding: 11mm 16mm 9mm; position: relative; break-after: page; display: flex; flex-direction: column; overflow: hidden; }
.pg:last-child { break-after: auto; }
.hd { display: flex; justify-content: space-between; font: 400 7.6pt 'Noto Sans SC',sans-serif; color: #5b6670; border-bottom: .6pt solid #c8d1d9; padding-bottom: 3px; flex: none; }
.hd b { color: #0072B2; }
.bd { flex: 1 1 0; min-height: 0; overflow: visible; padding-top: 9px; display: flex; flex-direction: column; justify-content: space-between; gap: 7px; }
.bd > * { margin: 0; flex: none; }
.ft { flex: none; border-top: .6pt solid #c8d1d9; padding-top: 3px; margin-top: 7px; font: 400 7pt/1.45 'Noto Sans SC',sans-serif; color: #5b6670; display: flex; gap: 10px; }
.ft .s { flex: 1; } .ft .n { font-size: 9pt; color: #0b3c66; font-weight: 700; }
h1 { font: 700 19pt/1.3 'Noto Sans SC',sans-serif; color: #0b3c66; }
.lead { font: 700 11.2pt/1.5 'Noto Sans SC',sans-serif; color: #0072B2; border-left: 3px solid #0072B2; padding-left: 8px; }
h2 { font: 700 12pt/1.4 'Noto Sans SC',sans-serif; color: #0b3c66; }
h3 { font: 700 10.7pt/1.4 'Noto Sans SC',sans-serif; color: #0b3c66; margin: 0 0 2px; }
p { margin: 0; } p + p { margin-top: 4px; }
strong { font-weight: 700; color: #12202c; }
ul, ol { margin: 0; padding-left: 1.25em; } li { margin: 1.5px 0; } li::marker { color: #0072B2; }
table { border-collapse: collapse; width: 100%; font: 400 9pt/1.42 'Noto Sans SC',sans-serif; }
th { text-align: left; font-weight: 700; color: #0b3c66; border-bottom: 1pt solid #0b3c66; padding: 2.5px 5px; vertical-align: bottom; }
td { border-bottom: .5pt solid #d5dce3; padding: 2.8px 5px; vertical-align: top; }
td:first-child { font-weight: 700; color: #12202c; }
td, th { word-break: normal; overflow-wrap: break-word; }
.cap { font: 400 8.6pt/1.4 'Noto Sans SC',sans-serif; color: #5b6670; text-align: left; }
.cap b { color: #1f2a35; }
.fig > .cap { margin-top: 3px; }
.box { padding: 6px 10px; font-size: 10.1pt; line-height: 1.52; border-radius: 3px; }
.box > *:first-child::before { font-family: 'Noto Sans SC',sans-serif; font-weight: 700; margin-right: 6px; }
.ev { background: #fff6e3; } .ev > p:first-child::before { content: '与 Everpure 的关系'; color: #9a5b00; }
.key { background: #e9f3fa; } .key > p:first-child::before { content: '一句话记住'; color: #005a8d; }
.warn { background: #fdeee6; } .warn > p:first-child::before { content: '常见误区'; color: #a84300; }
.note { background: #f2f4f6; } .note > p:first-child::before { content: none; }
.cols { display: grid; gap: 14px; } .c2 { grid-template-columns: 1fr 1fr; } .c3 { grid-template-columns: 1fr 1fr 1fr; }
.c21 { grid-template-columns: 1.55fr 1fr; } .c12 { grid-template-columns: 1fr 1.55fr; }
.cols > div > * + * { margin-top: 4px; }
svg.chart, svg.dia { width: 100%; height: auto; display: block; font-family: 'Noto Sans SC','WenQuanYi Zen Hei',sans-serif; }
.kpis { display: grid; gap: 8px; } .kpi { border-top: 2px solid #0072B2; padding-top: 4px; font-family: 'Noto Sans SC',sans-serif; }
.kpi .v { font-size: 17pt; font-weight: 700; line-height: 1.2; color: #0b3c66; } .kpi .l { font-size: 9.2pt; line-height: 1.35; color: #1f2a35; } .kpi .b { font-size: 8pt; line-height: 1.35; color: #5b6670; }
.flow { display: flex; align-items: stretch; font-family: 'Noto Sans SC',sans-serif; }
.fb { flex: 1 1 0; background: #eef4f9; border-top: 2px solid #0072B2; padding: 4px 5px 5px; font-size: 8.6pt; line-height: 1.38; }
.fb b { display: block; font-size: 9.6pt; color: #0b3c66; } .fb.hot { background: #fff0e0; border-color: #D55E00; }
.ar { flex: none; width: 13px; position: relative; } .ar::after { content: ''; position: absolute; left: 4px; top: 50%; margin-top: -4px; border: 4px solid transparent; border-left: 6px solid #5b6670; }
.stack { font-family: 'Noto Sans SC',sans-serif; font-size: 9pt; line-height: 1.42; display: grid; gap: 3px; }
.sr { display: grid; grid-template-columns: 31mm 1fr; background: #f1f5f9; } .sr.w3 { grid-template-columns: 31mm 1fr 52mm; }
.sr > * { padding: 4px 8px; } .sr > b { background: #0b3c66; color: #fff; display: flex; align-items: center; } .sr > .r { color: #5b6670; border-left: 1px solid #d5dce3; font-size: 8.4pt; }
.sr.hot > b { background: #D55E00; } .sr.hot { background: #fff3e8; }
.toc { font-family: 'Noto Sans SC',sans-serif; columns: 2; column-gap: 10mm; font-size: 9.6pt; line-height: 1.6; }
.toc .tp { font-weight: 700; color: #0b3c66; border-bottom: .8pt solid #0b3c66; margin: 7px 0 2px; break-after: avoid; } .toc .tp:first-child { margin-top: 0; }
.toc a { display: flex; color: #1f2a35 !important; text-decoration: none; padding: .8px 0; } .toc a i { flex: 1; border-bottom: .5pt dotted #9aa5af; margin: 0 4px 4px; } .toc a span { font-variant-numeric: tabular-nums; }
.cover { padding: 0; background: #fff; } .cover .top { background: #0b3c66; color: #fff; padding: 46mm 22mm 20mm; font-family: 'Noto Sans SC',sans-serif; }
.cover .top .a { font-size: 12pt; color: #bcd6ea; } .cover .top .b { font-size: 34pt; font-weight: 700; line-height: 1.3; margin: 6mm 0 4mm; } .cover .top .c { font-size: 13pt; line-height: 1.7; }
.cover .low { padding: 16mm 22mm; font-family: 'Noto Sans SC',sans-serif; font-size: 10pt; line-height: 1.9; } .cover .low b { color: #0b3c66; }
.qa { columns: 2; column-gap: 8mm; font-size: 9.3pt; line-height: 1.5; } .qa p { break-inside: avoid; margin: 0 0 4.5px; } .qa em { font-style: normal; color: #005a8d; }
.terms { columns: 2; column-gap: 8mm; font-size: 9.3pt; line-height: 1.5; } .terms p { break-inside: avoid; margin: 0 0 4px; }
h1 .pt { display: inline-block; font-size: 11.5pt; line-height: 1; vertical-align: 4px; background: #0b3c66; color: #fff; padding: 4px 7px 5px; border-radius: 3px; margin-right: 9px; }
.pic .bd { gap: 5px; } .pic .lead { font-size: 10.8pt; }
table.parts td { padding: 2.2px 5px; font-size: 8.7pt; line-height: 1.38; } table.parts td:first-child { width: 24px; } table.parts td:nth-child(2) { white-space: nowrap; color: #12202c; } table.parts b { font-weight: 700; }
.ball { display: inline-block; min-width: 17px; height: 17px; border-radius: 9px; color: #fff; font-size: 8pt; line-height: 17px; text-align: center; padding: 0 3px; font-weight: 700; }
.status { background: none; border-top: .6pt solid #c8d1d9; border-radius: 0; padding: 4px 0 0; font: 400 8.5pt/1.45 'Noto Sans SC',sans-serif; color: #46505b; }
.ft a, .bd a { color: #0b5cad; text-decoration: none; }
.toc a.sub { color: #5b6670 !important; padding-left: 10px; font-size: 92%; }
.small { font-size: 9.6pt; line-height: 1.52; }
.grp > * + * { margin-top: 5px; }
code { font-family: 'Noto Sans SC',sans-serif; font-size: 92%; }
sup { font-size: 70%; line-height: 0; }
"""


# Keep each heading with the block below it, then nudge each page's scale (0.94 to L['zoom']) so it fills the sheet evenly.
FIT_JS = """
window.fitPages = () => document.querySelectorAll('.bd').forEach((b) => {
  const wrap = (els) => { const g = document.createElement('div'); g.className = 'grp'; els[0].before(g); els.forEach((e) => g.append(e)); };
  const lead = b.querySelector(':scope > .lead');
  if (lead) wrap([b.querySelector(':scope > h1'), lead]);
  [...b.querySelectorAll(':scope > h2')].forEach((h) => { const n = h.nextElementSibling; if (!n) return; const m = n.nextElementSibling;
    wrap(m && m.classList.contains('cap') ? [h, n, m] : [h, n]); });
  const pg = b.parentElement, H = (e) => e.getBoundingClientRect().height;
  const room = pg.querySelector('.ft').getBoundingClientRect().top - pg.querySelector('.hd').getBoundingClientRect().bottom - 9;
  b.querySelectorAll('table').forEach((tb) => { const c = [...tb.querySelectorAll('tbody td:first-child')];
    if (c.length && Math.max(...c.map((x) => x.textContent.length)) <= NOWRAP) c.forEach((x) => { x.style.whiteSpace = 'nowrap'; }); });
  for (let z = ZMAX; z >= 0.94; z -= 0.01) {
    b.style.zoom = z.toFixed(2);
    const k = [...b.children];
    if (k.reduce((s, e) => s + H(e), 0) + (8 * (k.length - 1) + 12) * z <= room) break;
  }
});
"""


def macro(text: str, store: dict[str, str], L: dict) -> str:
    def hold(h: str) -> str:
        k = f"HOLD{len(store)}HOLD"
        store[k] = h
        return f"\n\n{k}\n\n"

    def parts(s, sep):
        return [p.strip() for p in s.strip().split(sep) if p.strip()]

    def flow(m):
        out = []
        for i, b in enumerate(parts(m.group(1), "→")):
            hot = b.startswith("!")
            a, _, c = b.lstrip("!").partition("|")
            out.append(('<i class="ar"></i>' if i else "") + f'<div class="fb{" hot" if hot else ""}"><b>{a.strip()}</b>{c.strip()}</div>')
        return hold(f'<div class="flow">{"".join(out)}</div>')

    def stack(m):
        out = []
        for b in parts(m.group(1), "\n"):
            hot = b.startswith("!")
            c = [x.strip() for x in b.lstrip("!").split("|")]
            third = f'<span class="r">{c[2]}</span>' if len(c) > 2 else ""
            out.append(f'<div class="sr{" w3" if third else ""}{" hot" if hot else ""}"><b>{c[0]}</b><span>{c[1]}</span>{third}</div>')
        return hold(f'<div class="stack">{"".join(out)}</div>')

    def kpi(m):
        n, body = m.group(1), m.group(2)
        out = []
        for b in parts(body, "\n"):
            v, l, basis = [x.strip() for x in b.split("|")]
            out.append(f'<div class="kpi"><div class="v">{v}</div><div class="l">{l}</div><div class="b">{basis}</div></div>')
        return hold(f'<div class="kpis" style="grid-template-columns:repeat({n},1fr)">{"".join(out)}</div>')

    def figure(m):
        kind, name, cap = m.group(1), m.group(2), m.group(3).strip()
        h = (CHARTS[name]() if kind == "chart" else DIAGRAMS[name]())
        store["n"] = str(int(store.get("n", "0")) + 1)
        return hold(f'<div class="fig">{h}<div class="cap"><b>{L["fig"].format(store["n"])}</b>{L["gap"]}{cap}</div></div>')

    # no gap between a bold run ending in full-width punctuation and the Chinese text after it
    text = re.sub(r"(\*\*[^*\n]+[。：？！]\*\*) (?=\S)", r"\1", text)
    text = re.sub(r"\{\{flow:(.*?)\}\}", flow, text, flags=re.S)
    text = re.sub(r"\{\{stack:(.*?)\}\}", stack, text, flags=re.S)
    text = re.sub(r"\{\{kpi(\d):(.*?)\}\}", kpi, text, flags=re.S)
    def picture(m):
        """A 图解 drawing with its caption; the parts table is printed separately by {{rows:...}}."""
        name, cap = m.group(1), m.group(2).strip()
        h = (L["pictures"] / f"{name}.svg").read_text(encoding="utf-8")
        store["n"] = str(int(store.get("n", "0")) + 1)
        return hold(f'<div class="fig pic">{h}<div class="cap"><b>{L["fig"].format(store["n"])}</b>{L["gap"]}{cap}</div></div>')

    def rows(m):
        out = []
        for name in m.group(1).split(","):
            for n, what, how in L["pic_rows"][name.strip()]:
                nm, role = L["pic_parts"][n], PIC_PARTS[n][1]
                out.append(f'<tr><td><span class="ball" style="background:{PIC_COLORS[role][3]}">{n}</span></td><td><b>{nm}</b></td><td>{what}</td><td>{how}</td></tr>')
        return hold(f'<table class="parts"><thead><tr><th></th>{"".join(f"<th>{h}</th>" for h in L["table"])}</tr></thead><tbody>{"".join(out)}</tbody></table>')

    text = re.sub(r"\{\{pic:(\w+)\|(.*?)\}\}", picture, text, flags=re.S)
    text = re.sub(r"\{\{rows:([\w, ]+)\}\}", rows, text)
    text = re.sub(r"\{\{(chart|dia):(\w+)\|(.*?)\}\}", figure, text, flags=re.S)
    text = re.sub(r"^:::cols (\w+)$", r'\n<div class="cols \1" markdown="1">\n<div markdown="1">\n', text, flags=re.M)
    text = re.sub(r"^\|\|\|$", '\n</div>\n<div markdown="1">\n', text, flags=re.M)
    text = re.sub(r"^:::/cols$", "\n</div>\n</div>\n", text, flags=re.M)
    text = re.sub(r"^:::(ev|key|warn|note|status)$", r'\n<div class="box \1" markdown="1">\n', text, flags=re.M)
    text = re.sub(r"^:::(toc|qa|terms|small)$", r'\n<div class="\1" markdown="1">\n', text, flags=re.M)
    text = re.sub(r"^:::$", "\n</div>\n", text, flags=re.M)
    return text


def load_pages(src: Path = ZH["src"]) -> list[dict]:
    pages = []
    for fp in sorted(src.glob("[0-9]*.md")):
        for block in re.split(r"^=== ", fp.read_text(encoding="utf-8"), flags=re.M)[1:]:
            head, _, body = block.partition("\n")
            pid, part = head.split()
            meta = {}
            while (m := re.match(r"(title|lead|src|refs|toc|see): (.*)\n", body)):
                meta[m.group(1)] = m.group(2)
                body = body[m.end():]
            pages.append({"id": pid, "part": part, "body": body.strip(), "file": fp.name, **meta})
    return pages


def render(pages: list[dict], fonts: Path | None, L: dict = ZH) -> str:
    links = []
    for fam in L["fonts"]:
        for w in ("400", "700"):
            p = fonts / fam / f"{w}.css" if fonts else None
            if p and p.exists():
                links.append(f'<link rel="stylesheet" href="{p.as_uri()}">')
    store: dict[str, str] = {}
    number = {q["id"]: j for j, q in enumerate(pages, 1)}
    out = []
    for i, p in enumerate(pages, 1):
        if p["id"] == "cover":
            out.append(f'<section class="pg cover" id="p-cover">{p["body"]}</section>')
            continue
        body = re.sub(r"\[\[p:([\w-]+)\]\]", lambda m: f'<a href="#p-{m.group(1)}">{L["page"].format(number[m.group(1)])}</a>', p["body"])
        if "[[TOC]]" in body:
            rows, cur = [], None
            for j, q in enumerate(pages, 1):
                if q["id"] in ("cover", "toc"):
                    continue
                if q["part"] != cur:
                    cur = q["part"]
                    rows.append(f'<div class="tp">{cur + L["gap"] if cur != "0" else ""}{L["parts"][cur]}</div>')
                sub = ' class="sub"' if q["id"].startswith("pic-") else ""
                rows.append(f'<a href="#p-{q["id"]}"{sub}>{html.escape(q.get("toc", q["title"]))}<i></i><span>{j}</span></a>')
            store["TOCHOLD"] = f'<div class="toc">{"".join(rows)}</div>'
            body = body.replace("[[TOC]]", "\n\nTOCHOLD\n\n")
        h = markdown.markdown(macro(body, store, L), extensions=["extra", "sane_lists"])
        for k, v in store.items():
            if k != "n":
                h = h.replace(f"<p>{k}</p>", v)
        assert "HOLD" not in h, f"unexpanded placeholder on page {p['id']}"
        for bad in (":::", "{{", "|||"):
            assert bad not in h, f"unexpanded macro {bad!r} on page {p['id']}"
        h = L["finish"](h)
        lead = f'<div class="lead">{p["lead"]}</div>' if p.get("lead") else ""
        refs = L["refs"].format(p["refs"]) if p.get("refs") else ""
        src = L["finish"](L["sources"].format(p["src"].replace("`", ""))) if p.get("src") else ""
        see = ""
        if p.get("see"):
            found = re.findall(r"\s*(.+?) (https?://[^\s；;]+)[；;]?", p["see"])
            see = L["gap"] + L["see"].format(L["see_sep"].join(f'<a href="{u}">{html.escape(n)}</a>' for n, u in found))
        is_pic = p["id"].startswith("pic-")
        tag = (f'{p["part"]} · ' if p["part"] != "0" else "") + L["parts"][p["part"]] + (f' · {L["picture"]}' if is_pic else "")
        out.append(f'<section class="pg{" pic" if is_pic else ""}" id="p-{p["id"]}"><div class="hd"><b>{tag}</b><span>{L["running"]}</span></div>'
                   f'<div class="bd"><h1>{f'<span class="pt">{L["picture"]}</span>' if is_pic else ""}{p["title"]}</h1>{lead}{h}</div>'
                   f'<div class="ft"><span class="s">{refs}{L["gap"] if refs and src else ""}{src}{see}</span><span class="n">{i}</span></div></section>')
    return (f'<!DOCTYPE html><html lang="{L["html"]}"><head><meta charset="utf-8"><title>{L["title"]}</title>{"".join(links)}'
            f"<style>{L['css'](CSS)}</style></head><body>{''.join(out)}<script>{FIT_JS.replace('NOWRAP', str(L['nowrap'])).replace('ZMAX', str(L['zoom']))}</script></body></html>")


def main(L: dict = ZH) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fonts", type=Path, default=None)
    ap.add_argument("--out", type=Path, default=L["out"])
    ap.add_argument("--keep", type=Path, default=None)
    a = ap.parse_args()
    build = a.keep or Path(tempfile.mkdtemp(prefix="zhexec-"))
    build.mkdir(parents=True, exist_ok=True)
    pages = load_pages(L["src"])
    page_html = build / "overview.html"
    page_html.write_text(render(pages, a.fonts, L), encoding="utf-8")
    r = subprocess.run(["node", str(ROOT / "scripts" / "zh_exec_overview_render.js"), str(page_html), str(a.out)],
                       check=True, capture_output=True, text=True)
    fit = json.loads(r.stdout)
    bad = [x for x in fit if x["over"] > 1]
    for x in fit:
        if x["over"] > 1 or x["free"] > 130:
            print(f'  {x["id"]:<14} zoom={x.get("zoom")} over={x["over"]:>4}px free={x["free"]:>4}px')
    reader = PdfReader(str(a.out))
    assert len(reader.pages) == len(pages), f"{len(reader.pages)} PDF pages for {len(pages)} source pages"
    w = PdfWriter(clone_from=str(a.out))
    parent, cur = None, None
    for i, p in enumerate(pages):
        if p["id"] == "cover":
            w.add_outline_item(L["cover"], 0)
            continue
        if p["part"] != cur:
            cur = p["part"]
            parent = w.add_outline_item(("" if cur == "0" else cur + L["gap"]) + L["parts"][cur], i)
        w.add_outline_item(p.get("toc", p["title"]), i, parent=parent)
    w.page_mode = "/UseOutlines"
    w.add_metadata({"/Title": L["title"], "/Subject": L["subject"]})
    w.compress_identical_objects()
    with open(a.out, "wb") as fh:
        w.write(fh)
    drawn = {n: set(re.findall(r'data-n="(\d+)"', (L["pictures"] / f"{n}.svg").read_text(encoding="utf-8"))) for n in L["pic_rows"]}
    for n, r_ in L["pic_rows"].items():      # every number drawn is explained, and the reverse
        assert drawn[n] == {str(x[0]) for x in r_} or (n == "mvcc" and drawn[n] == {"6"}), f"{n}: drawn {drawn[n]} vs table {[x[0] for x in r_]}"
        assert any(f"{{{{pic:{n}|" in q["body"] for q in pages), f"picture {n} is not used"
    print(f"{a.out.name}: {len(pages)} pages, {a.out.stat().st_size / 1e6:.1f} MB, {L['count'](' '.join(p['body'] for p in pages))}, {len(bad)} overflowing pages")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
