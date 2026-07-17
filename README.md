# VC Fluency

A free, self-guided **handbook** to venture capital — fund economics, portfolio math, returns metrics, funding stages, instruments, cap tables, term sheets, sourcing, diligence, valuation, exits, and the LP world — explained from first principles, with worked numerical examples and references.

Live at **https://vcfluency.com** · hosted on GitHub Pages.

## What this is

A single self-contained static page: `index.html` with inline CSS/JS. Fonts load from Google Fonts CDN. No build step to serve, no dependencies, no framework.

- **Design:** dark field-manual theme; Fraunces (display) / Inter (body) / JetBrains Mono (utility); a phase-banded track of twelve numbered chapters as the primary navigation.
- **Structure:** a topic handbook in four parts — *The Machine* (how a fund makes money), *The Deal* (instruments & mechanics), *The Craft* (source, judge, value, exit), and *The Ecosystem* (who funds the funders). Read front to back or jump to any chapter.
- **Routing:** client-side hash routing on slug routes — `#fund-economics`, `#portfolio-construction`, `#returns-metrics`, `#funding-stages`, `#instruments`, `#cap-tables`, `#term-sheets`, `#sourcing`, `#diligence`, `#valuation`, `#exits`, `#lp-world` (plus `#start` for the overview) — with back/forward support and shareable deep links.
- **References:** every chapter cites authoritative sources inline and closes with a "Further reading" list. UK/EU specifics (SEIS/EIS, ASAs, the British Business Bank, BVCA) are called out where they differ from the US default.
- **Accessibility:** responsive to mobile, visible keyboard focus, `prefers-reduced-motion` respected.

## Editing the content

Chapter prose lives in `chapters/<slug>.html` — one raw HTML fragment per chapter. `index.html` embeds each fragment inside a `<template id="tpl-<slug>">` block; the router clones the matching template into the page on navigation.

To rebuild `index.html` after editing a chapter fragment:

```bash
python3 build.py
```

The build validates each fragment and inlines all twelve into `index.html`. The deployed site remains a single self-contained file.

## Deploy (GitHub Pages)

1. Commit `index.html`, `CNAME`, and this `README.md` to the `main` branch of the repo (`github.com/dragosmc/vcfluency`).
2. Repo **Settings → Pages** → Build and deployment → Source: **Deploy from a branch** → `main` / `/ (root)` → Save. The site builds at `dragosmc.github.io/vcfluency`.
3. In **Custom domain**, enter `vcfluency.com` and Save. (The `CNAME` file in the repo already declares this and keeps it across deploys.)

## DNS (GoDaddy — must be done in your registrar account)

In GoDaddy → your domain → **Manage DNS**, add:

- **A** record, host `@` → GitHub Pages IPs (four records). Copy the current IPs from GitHub's official docs, "Managing a custom domain for your GitHub Pages site" — that page is the source of truth. As of writing they are `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`.
- **CNAME** record, host `www` → `dragosmc.github.io`

DNS propagation takes minutes to a few hours. Once the custom domain verifies in the Pages settings, tick **Enforce HTTPS**.

## Notes / possible follow-ups

- **OG image:** Open Graph and Twitter meta tags are set, but no social-preview image is included yet. Add an `og.png` (1200×630) at the repo root and reference it with `<meta property="og:image" content="https://vcfluency.com/og.png">` for rich link previews.
- Keep it a static site — no framework unless there's a clear reason.
- No analytics or trackers have been added.
