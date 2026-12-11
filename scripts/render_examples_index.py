"""Tiny index page for the Pages site (fictional example memos only)."""
import sys
from pathlib import Path
items = sorted(p.name for p in Path(sys.argv[1]).glob("golden-*.html"))
links = "\n".join(f'<li><a href="{n}">{n[:-5]}</a></li>' for n in items)
print(f"""<!doctype html><meta charset="utf-8"><title>presidential-advisor-os — example memos</title>
<body style="font-family:system-ui;max-width:42rem;margin:3rem auto">
<h1>Example memos</h1><p>All cases are fictional test data (Republic of Aldoria). Not policy advice.</p>
<ul>{links}</ul></body>""")
