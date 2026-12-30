#!/usr/bin/env python3
"""Build the English executive overview PDF, page for page the same as the Chinese one.

Source   : executive-overview/*.md  (same files, page ids and order as Chinese translation/executive-overview/)
Drawings : the shared drawing code, with the English labels from scripts/exec_overview_en.py; the 15 pictures are
           redrawn into executive-overview/pictures/ on every build
Output   : AI-Data-Atlas-executive-overview.pdf

The page machinery (macros, fitting, overflow check, bookmarks) is in zh_build_exec_overview.py. The build stops if a
label has no English, if the pages differ from the Chinese edition in id or order, or if any page overflows.

Usage: python3 scripts/build_exec_overview.py --fonts /path/to/node_modules/@fontsource
       (needs @fontsource/source-sans-3 and @fontsource/source-serif-4)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import exec_overview_en  # noqa: E402
import zh_build_exec_overview as shared  # noqa: E402
import zh_exec_overview_pictures as pictures  # noqa: E402

ROOT = shared.ROOT
SRC = ROOT / "executive-overview"

# English words are longer than Chinese ones, so type is set smaller and tighter to keep one topic on one page.
TIGHTER = """
body { font-size: 9.35pt; line-height: 1.4; }
.pg:not(.cover) { padding: 11mm 15mm 9mm; }
h1 { font-size: 18pt; line-height: 1.18; } .lead { font-size: 10.6pt; line-height: 1.34; }
h2 { font-size: 11.4pt; line-height: 1.3; } h3 { font-size: 10.2pt; line-height: 1.3; }
table { font-size: 8.5pt; line-height: 1.29; } th, td { padding: 2.1px 5px; }
.cap { font-size: 8.2pt; line-height: 1.3; }
.box { font-size: 9.1pt; line-height: 1.38; padding: 5px 9px; }
.kpi .v { font-size: 15.5pt; } .kpi .l { font-size: 8.7pt; line-height: 1.26; } .kpi .b { font-size: 7.7pt; line-height: 1.26; }
.fb { font-size: 8.1pt; line-height: 1.27; } .fb b { font-size: 9pt; line-height: 1.25; }
.stack { font-size: 8.5pt; line-height: 1.29; } .sr { grid-template-columns: 35mm 1fr; } .sr.w3 { grid-template-columns: 35mm 1fr 54mm; } .sr > .r { font-size: 8pt; } .sr > * { padding: 3px 7px; }
.toc { font-size: 9pt; line-height: 1.5; }
.qa, .terms { font-size: 8.7pt; line-height: 1.33; } .qa p, .terms p { margin-bottom: 3.6px; }
.small { font-size: 8.8pt; line-height: 1.36; }
.pic .lead { font-size: 10.4pt; } table.parts td { font-size: 8.3pt; line-height: 1.27; }
.status { font-size: 8.1pt; line-height: 1.32; }
.ft { line-height: 1.36; }
.nb { white-space: nowrap; } h1 { text-wrap: balance; } .lead, .cap, p, li, td { text-wrap: pretty; }
.cover .top .b { font-size: 33pt; line-height: 1.2; } .cover .top .c { line-height: 1.5; } .cover .low { font-size: 9.8pt; line-height: 1.7; }
"""


def css(base: str) -> str:
    for zh, en in (("'Noto Serif SC','WenQuanYi Zen Hei',serif", "'Source Serif 4',serif"), ("'Noto Sans SC','WenQuanYi Zen Hei',sans-serif", "'Source Sans 3',sans-serif"),
                   ("'Noto Sans SC'", "'Source Sans 3'"), ("与 Everpure 的关系", "For Everpure"), ("一句话记住", "Remember"), ("常见误区", "Common mistake")):
        assert zh in base, zh
        base = base.replace(zh, en)
    return base + TIGHTER


KEEP = re.compile(r"\b(?:20\d\d-\d\d(?:-\d\d)?|company-stated|press-reported|run-rate|on-premises|half-year|pre-money|post-money)\b")


def finish(h: str) -> str:
    """Never break a line inside a date or a figure's label. Drawings and tags are left alone."""
    parts = re.split(r"(<svg.*?</svg>|<[^>]+>)", h, flags=re.S)
    return "".join(p if p.startswith("<") else KEEP.sub(r'<span class="nb">\g<0></span>', p) for p in parts)


EN = {
    "html": "en-US", "src": SRC, "out": ROOT / "AI-Data-Atlas-executive-overview.pdf",
    "pictures": SRC / "pictures", "pic_parts": exec_overview_en.PARTS, "pic_rows": exec_overview_en.ROWS,
    "fonts": ("source-serif-4", "source-sans-3"), "css": css,
    "nowrap": 19, "zoom": 1.16,
    "parts": {"0": "Start here", "A": "The big picture", "B": "Technology foundations", "C": "The AI data stack", "D": "Key companies",
              "E": "Business, valuation and M&A", "F": "History and future", "G": "What it means for Everpure", "H": "Meeting toolkit"},
    "gap": "\u2002", "finish": finish, "fig": "Figure {}", "page": "page\u00a0{}", "picture": "Picture", "table": ("Part", "What it does", "How"),
    "refs": "<b>Read more</b>: Ch {}.", "sources": "<b>Sources</b>: {}", "see": "<b>See the original</b>: {}.", "see_sep": "; ",
    "running": "AI Data Atlas · Executive overview\u2002|\u2002Data as of 2026-12-03, checked 12-30", "title": "AI Data Atlas · Executive overview", "cover": "Cover",
    "subject": "AI Data Atlas executive overview (English), data as of 2026-12-03",
    "count": lambda text: f"{len(re.findall(r'[A-Za-z][A-Za-z’-]*', re.sub(r'https?://[^ )]+|<[^>]+>', ' ', text))):,} words",
}


def main() -> int:
    exec_overview_en.install()
    zh, en = shared.load_pages(), shared.load_pages(SRC)
    assert [p["id"] for p in en] == [p["id"] for p in zh][:len(en)], "page ids or order differ from the Chinese edition"
    if len(en) < len(zh):
        print(f"note: {len(en)} of {len(zh)} pages are written so far")
    EN["pictures"].mkdir(parents=True, exist_ok=True)
    pictures.build(out=EN["pictures"])
    return shared.main(EN)


if __name__ == "__main__":
    sys.exit(main())
