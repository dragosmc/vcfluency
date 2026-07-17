#!/usr/bin/env python3
import re, sys, pathlib

repo = pathlib.Path("/Users/dragos/work/vcfluency")
chapters = repo / "chapters"
index = repo / "index.html"

slugs = ["fund-economics","portfolio-construction","returns-metrics","funding-stages",
         "instruments","cap-tables","term-sheets","sourcing","diligence","valuation",
         "exits","lp-world"]

html = index.read_text()
problems = []
report = []

for slug in slugs:
    f = chapters / f"{slug}.html"
    frag = f.read_text().strip()
    # validation
    if "```" in frag:
        problems.append(f"{slug}: contains code fence")
    if "&lt;p class=\"lede\"" in frag:
        problems.append(f"{slug}: HTML is escaped, not raw")
    if not frag.startswith('<p class="lede">'):
        problems.append(f"{slug}: does not start with <p class=\"lede\"> (starts: {frag[:60]!r})")
    if "Further reading" not in frag:
        problems.append(f"{slug}: no 'Further reading' section")
    # count links
    nlinks = frag.count("<a href=")
    words = len(re.sub(r"<[^>]+>", " ", frag).split())
    report.append(f"  {slug:24} {words:5} words  {nlinks:2} links")
    # inline into template
    placeholder = f'<template id="tpl-{slug}"><p class="lede">Loading…</p></template>'
    if placeholder not in html:
        problems.append(f"{slug}: placeholder not found in index.html")
        continue
    html = html.replace(placeholder, f'<template id="tpl-{slug}">\n{frag}\n</template>')

if problems:
    print("VALIDATION PROBLEMS:")
    for p in problems: print("  -", p)
    sys.exit(1)

index.write_text(html)
print("Build OK. Inlined 12 chapters.\n")
print("\n".join(report))
print(f"\nindex.html now {len(html)} bytes; remaining 'Loading…' placeholders: {html.count('Loading…')}")
