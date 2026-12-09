# Handoff Labs website

Static one-page site. No build step.

- Production: https://handofflabs.pages.dev (branch `main`)
- Staging: the `staging` branch, published by Cloudflare Pages at https://staging.handofflabs.pages.dev (not indexed by search engines)

## Workflow
1. Make changes on `staging`, push, check the staging link.
2. When it looks right, merge `staging` into `main`. Production updates in about a minute.

## When the domain is bought
Replace `https://handofflabs.pages.dev` with the new domain in index.html, robots.txt, sitemap.xml and llms.txt, add the domain in Cloudflare Pages, and redirect handofflabs.pages.dev to it.
