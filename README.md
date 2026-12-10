# Kugi AI website

Static site, no build step. Cloudflare Pages serves the repo root.

- Production: https://kugiai.pages.dev (branch `main`)
- Staging: branch `staging` at https://staging.kugiai.pages.dev (not indexed)
- Old address handofflabs.pages.dev redirects here via `_worker.js`.

## Workflow
1. Change `staging`, check the staging link.
2. Merge into `main`; production updates in about a minute.

## When kugiai.com is bought
Replace `https://kugiai.pages.dev` with https://kugiai.com in all HTML files, robots.txt, sitemap.xml and llms.txt, add the domain in Cloudflare Pages, and point `_worker.js` redirects at it.
