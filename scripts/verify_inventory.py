#!/usr/bin/env python3
"""List every [VERIFY] marker in the English chapters with a stable id, its description and the sentence around it.

Usage: python3 scripts/verify_inventory.py out.json
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def markers(text: str):
    """Yield (start, end, note); notes may contain nested brackets such as links."""
    for m in re.finditer(r"`?\[VERIFY", text):
        i = text.index("[", m.start())
        depth, j = 0, i
        while True:
            depth += {"[": 1, "]": -1}.get(text[j], 0)
            j += 1
            if depth == 0:
                break
        yield m.start(), j, text[i + 1:j - 1].removeprefix("VERIFY").lstrip(": ").strip()


def main(out: str) -> None:
    rows = []
    for f in sorted((ROOT / "docs").rglob("*.md")):
        text = f.read_text(encoding="utf-8")
        ch = re.match(r"(ch\d+(?:-\d+)?)(?=-)", f.name)
        for n, (a, b, note) in enumerate(markers(text), 1):
            ls, le = text.rfind("\n", 0, a) + 1, text.find("\n", b)
            rows.append({"id": f"{ch.group(1) if ch else f.stem}-{n:02d}", "file": str(f.relative_to(ROOT)), "line": text.count("\n", 0, a) + 1,
                         "note": note, "before": text[max(ls, a - 420):a], "after": text[b:min(le if le > 0 else len(text), b + 160)]})
    Path(out).write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(rows), "markers")


if __name__ == "__main__":
    main(sys.argv[1])
