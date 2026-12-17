#!/usr/bin/env python3
"""Sync manuals from the naglyad.com site build into docs/.

Usage: python3 tools/sync_docs.py [path-to-site-build/dokumentatsiia]
Copies every *.md page, turns links to other manual pages into relative
links inside this repository and normalises punctuation.
"""
import os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1] if len(sys.argv) > 1 else
           Path.home() / "Projects/sites/naglyad-com-site/landing/site/dist-prod/dokumentatsiia")
DST = ROOT / "docs"
BASE = "https://naglyad.com/dokumentatsiia/"
LINK = re.compile(r"\]\(" + re.escape(BASE) + r"([^)#\s]+?\.md)(#[^)\s]*)?\)")

def main():
    pages = sorted(p for p in SRC.rglob("*.md") if "_site" not in p.parts and "_astro" not in p.parts)
    known = {p.relative_to(SRC).as_posix() for p in pages}
    if DST.exists():
        shutil.rmtree(DST)
    missing = set()
    for p in pages:
        rel = p.relative_to(SRC).as_posix()
        out_rel = "README.md" if rel == "index.md" else rel
        out = DST / out_rel
        out.parent.mkdir(parents=True, exist_ok=True)
        text = p.read_text(encoding="utf-8")

        def fix(m):
            target, anchor = m.group(1), m.group(2) or ""
            if target not in known:
                missing.add(target)
                return m.group(0)
            target = "README.md" if target == "index.md" else target
            r = os.path.relpath(DST / target, out.parent).replace(os.sep, "/")
            return f"]({r}{anchor})"

        text = LINK.sub(fix, text)
        text = text.replace("—", "-").replace("–", "-")
        text = text.replace("https://t.me/naglyad_pro", "https://naglyad.com/kontakty")
        out.write_text(text.rstrip() + "\n", encoding="utf-8")
    print(f"pages: {len(pages)}; unresolved links: {sorted(missing)}")

if __name__ == "__main__":
    main()
