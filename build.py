#!/usr/bin/env python3
"""Inline each chapters/<slug>.html fragment into its <template> in index.html.

Idempotent: replaces the whole <template id="tpl-<slug>">…</template> block, so
it can be re-run after editing any fragment (or after charts are injected).
"""
import re, sys, pathlib

repo = pathlib.Path(__file__).resolve().parent
chapters = repo / "chapters"
index = repo / "index.html"

CHAPTERS = ["fund-economics","portfolio-construction","returns-metrics","funding-stages",
            "instruments","cap-tables","term-sheets","sourcing","diligence","valuation",
            "exits","lp-world"]
REFS = ["glossary"]

html = index.read_text()
problems, report = [], []

for slug in CHAPTERS + REFS:
    frag = (chapters / f"{slug}.html").read_text().strip()
    if "```" in frag:
        problems.append(f"{slug}: contains code fence")
    if '&lt;p class="lede"' in frag:
        problems.append(f"{slug}: HTML is escaped, not raw")
    if not frag.startswith('<p class="lede">'):
        problems.append(f"{slug}: does not start with <p class=\"lede\"> (starts {frag[:50]!r})")
    if slug in CHAPTERS and "Further reading" not in frag:
        problems.append(f"{slug}: no 'Further reading' section")

    pat = re.compile(r'<template id="tpl-' + re.escape(slug) + r'">.*?</template>', re.S)
    if not pat.search(html):
        problems.append(f"{slug}: <template> block not found in index.html")
        continue
    html = pat.sub(lambda m, s=slug, f=frag: f'<template id="tpl-{s}">\n{f}\n</template>', html, count=1)

    words = len(re.sub(r"<[^>]+>", " ", frag).split())
    figs = frag.count('<figure class="fig"')
    report.append(f"  {slug:24} {words:5} words  {figs} chart(s)")

if problems:
    print("VALIDATION PROBLEMS:")
    for p in problems:
        print("  -", p)
    sys.exit(1)

index.write_text(html)
print(f"Build OK. Inlined {len(CHAPTERS)} chapters + {len(REFS)} reference page(s).\n")
print("\n".join(report))
print(f"\nindex.html now {len(html)} bytes; remaining 'Loading…': {html.count('Loading…')}")
