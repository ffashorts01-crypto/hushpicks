# HushPicks — hushpicks.com

Static Astro site (research-based reviews of 18+ platforms: AI companions, fan platforms, cam sites, adult dating).

## Commands
- `npm install`
- `npm run dev` — local dev server
- `npm run build` — builds to `dist/` and runs `scripts/postbuild.mjs` (writes `dist/_redirects`, checks unique titles/descriptions, canonicals, one h1, internal links/anchors, rel="sponsored" on /go/ links)
- `npm run preview` — serve `dist/` locally

## Data pipeline
- `tools/build_data.py` holds every platform fact with its source URL + check date, the pros/cons (linked to fact ids), the 20 scoring signals and the score maths.
  Run `python3 tools/build_data.py` → regenerates `src/data/platforms.json`, `src/data/facts/*.json`, `docs/facts.csv`, `docs/scoring-inputs.csv`, `src/data/affiliates.json`.
- `tools/make_charts.py` (run after build_data.py) writes neutral SVG charts/diagrams to `public/img/charts/`; pages embed them with `components/Figure.astro` (alt text required).
- Facts for services we do not rate (e.g. Character.AI) live in `EXTRA` in build_data.py → `src/data/extra_facts.json` + `docs/extra-facts.csv`; cite with `components/ExtSrc.astro`.
- Unverified facts are not stated; unconfirmed signals count as "not met" (see /how-we-rate/).
- Re-check facts before changing a date: update the fact text/source in `tools/build_data.py` and `D`.

## Affiliate links
- Only file to edit: `src/data/affiliates.json`. Per platform set `url` (affiliate link), `network`, `subid_param`, and `status: "active"`.
- CTAs always point to `/go/<id>/`. At build, `_redirects` sends `/go/<id>/` (302) to `url` when active, otherwise to the plain homepage (`fallback`).
- `/go/*` is disallowed in robots.txt and sent with `X-Robots-Tag: noindex` (`public/_headers`).
- Re-running `build_data.py` keeps `url/network/status/subid_param` already entered.

## Analytics
- `src/data/site.json` → `analytics`.
  - Cloudflare Web Analytics (cookieless): easiest is enabling it in the Pages dashboard (auto-inject); or put the token in `cfBeaconToken`.
  - Umami: set `enabled: true`, `websiteId`, `src`. It loads only after "Accept all" in the consent banner; CTAs carry `data-umami-event="outbound-click"` + platform/slot/page.

## Compliance features
- 18+ age gate (cookie `hp_age` + localStorage, 1 year). Content stays in HTML for crawlers.
- Consent banner appears only when a cookie-based tool (Umami) is enabled; "Privacy choices" link in footer.
- Schema.org: Organization + BreadcrumbList on every page, ItemList on hubs/best-of. No Review markup until real review pages exist.

## Open TODOs before launch
- Affiliate URLs (all `TODO`), contact email (`contactEmail` in site.json), operator / legal details in privacy + terms (+ legal review), analytics tokens.

## Deploy (Cloudflare Pages, Direct Upload)
```
npm run build
CLOUDFLARE_API_TOKEN=... CLOUDFLARE_ACCOUNT_ID=... npx wrangler pages deploy dist --project-name hushpicks
```
Then attach custom domain `hushpicks.com` (and `www`) in the Pages project.

## Automatic articles (GitHub Actions + Qwen)
See `SETUP_RU.md`. `pipeline/queue.json` (built by `tools/build_queue.py`) → `pipeline/run.mjs` (Qwen draft from verified facts, guards, LLM audit, build) → `pipeline/publish.mjs` (Pages deploy, IndexNow, live check). Articles are stored as `src/data/auto/*.json` and rendered by `src/pages/[...auto].astro`. Workflow: `.github/workflows/article.yml` (daily 07:00 UTC / 08:00 Berlin in winter). Each run writes the English article and localized German (`/de/<path>/`) and Russian (`/ru/<path>/`) versions of the same piece. If a localization fails the fact check, the English article is still published.

## Locales (`/de/`, `/ru/`)
German pages live under `/de/` and Russian pages under `/ru/`, with the same slugs as English (one exception: the German token calculator is `/de/tools/token-rechner/`). Shared chrome (nav, footer, age gate, cookie banner, review/list/guide templates) is locale-aware. Paired pages emit `hreflang` (`en`, `de`, `ru`, `x-default`) when a translation exists. Auto-generated articles (`src/data/auto/*.json`) are rendered at `/<path>/` and, when `locales.de` / `locales.ru` are present in the JSON, also at `/de/<path>/` and `/ru/<path>/` (`src/pages/de/[...auto].astro`, `src/pages/ru/[...auto].astro`).
