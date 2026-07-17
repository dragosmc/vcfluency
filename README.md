# VC Fluency

A free, self-guided 12-week plan for building end-to-end fluency in venture capital — fund economics, portfolio math, cap tables, term sheets, sourcing, diligence, valuation, and exits — learned by building.

Live at **https://vcfluency.com** · hosted on GitHub Pages.

## What this is

A single self-contained static page: `index.html` with inline CSS/JS. Fonts load from Google Fonts CDN. No build step, no dependencies, no framework.

- **Design:** dark field-manual theme; Fraunces (display) / Inter (body) / JetBrains Mono (utility); a phase-banded 12-week track as the primary navigation.
- **Routing:** client-side hash routing — `#w1`…`#w12`, `#passive`, `#rhythm`, `#capstone` — with back/forward support and shareable deep links.
- **Accessibility:** responsive to mobile, visible keyboard focus, `prefers-reduced-motion` respected.

## Deploy (GitHub Pages)

1. Commit `index.html`, `CNAME`, and this `README.md` to the `main` branch of the repo (`github.com/dragosmc/vcfluency`).
2. Repo **Settings → Pages** → Build and deployment → Source: **Deploy from a branch** → `main` / `/ (root)` → Save. The site builds at `dragosmc.github.io/vcfluency`.
3. In **Custom domain**, enter `vcfluency.com` and Save. (The `CNAME` file in the repo already declares this and keeps it across deploys.)

## DNS (GoDaddy — must be done in your registrar account)

In GoDaddy → your domain → **Manage DNS**, add:

- **A** record, host `@` → GitHub Pages IPs (four records). Copy the current IPs from GitHub's official docs, "Managing a custom domain for your GitHub Pages site" — that page is the source of truth. As of writing they are `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`.
- **CNAME** record, host `www` → `dragosmc.github.io`
- *(Optional)* a domain-verification `TXT` record if GitHub offers one, to prevent takeover.

DNS propagation takes minutes to a few hours. Once the custom domain verifies in the Pages settings, tick **Enforce HTTPS**.

## Notes / possible follow-ups

- **OG image:** Open Graph and Twitter meta tags are set, but no social-preview image is included yet. Add an `og.png` (1200×630) at the repo root and reference it with `<meta property="og:image" content="https://vcfluency.com/og.png">` for rich link previews.
- Keep it a static site — no framework unless there's a clear reason.
- No analytics or trackers have been added.
