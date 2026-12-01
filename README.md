# Vero Labs

Website for [Vero Labs](https://github.com/Dark8203), an applied AI studio in Bangalore.
This is the v2 "Field Report" design: a light, editorial, print-inspired system defined by
`Requirements/vero-labs-build-guide-v2.md`, which still governs visuals. Copy now follows
`docs/refresh-plan.md` (section C) and lives in the HTML; the v2 content deck is superseded.
Launch steps are in `docs/launch-checklist.md`, and the running record of decisions, commits and open
items is `docs/work-log.md`. `_config.yml` keeps `Requirements/`, `docs/`
and this README off the public site.

Hand-written static site: no framework, no build step, no bundler. The main site (home and
/demo) uses relative paths, so it works unchanged at a GitHub Pages project site, a user site,
or a custom domain. The `work/`, `partners/` and `for/` pages use absolute paths and assume
vero.co.in.

## Structure

```
/
├── index.html          # the field report: masthead, hero, sections 01-07
├── demo/index.html     # the demo annex: walkthrough, Fig. 1, latency table
├── 404.html            # not-found page (absolute paths, because it serves at any URL)
├── styles.css          # design tokens + components + responsive + motion states
├── main.js             # progressive enhancement: sticky bar, reveals, schematic draw-in
├── consent.js          # analytics helpers: Europe-only consent banner and site events
├── work/               # case studies with replays on dummy data, plus work.css and work.js
├── partners/           # page for ERP and CRM implementers, CAs and agencies
├── for/_template.html  # template for unlisted per-conversation pages
├── ai-automation/      # search page: AI automation, Blinkit tracker as proof
├── ai-agents/          # search page: AI agents for WhatsApp and phone
├── privacy/            # privacy notice: analytics, cookies, the on/off switch
├── robots.txt, sitemap.xml, llms.txt   # for search engines and AI assistants
├── <key>.txt           # IndexNow key file
├── CNAME               # vero.co.in
├── _config.yml         # keeps internal docs off the public site (GitHub Pages runs Jekyll)
├── docs/, Requirements/   # internal plans and notes (kept off the site)
├── tools/              # make_for_page.py, which builds the for/ pages (kept off the site)
├── README.md
└── assets/
    ├── favicon.svg     # ink "V·L" monogram
    ├── og.png          # social share image (1200x630), rendered from og-source markup
    ├── og.svg          # editable fallback source for the OG image
    └── audio/          # call clips (see "Dropping in the media assets")
```

`work/`, `partners/`, `ai-automation/` and `ai-agents/` are public and linked from the home page. The `for/` pages are noindex,
out of the sitemap and not linked from anywhere. Rules and history for all three are in
`docs/outreach-pages.md`.

## Dropping in the media assets

The swap instructions, the audio clip lists and the clip quarantine rules are in
`Requirements/media-notes.md`.

## Run locally

```bash
python3 -m http.server 8000
```

Open <http://localhost:8000>. Check the three breakpoints (360 / 768 / 1280) with the
device toolbar and the "emulate prefers-reduced-motion" rendering option. Without
JavaScript, or with reduced motion on, everything is visible and static.

## Design notes

- "Ink on paper, one red pen": soft paper-white page end to end (`#F8F8F5`, a deliberate,
  owner-approved softening of the build guide's pure `#FFFFFF`; neutral, not cream),
  near-black warm ink, a single redline accent used sparingly (CTAs, links, the live path
  in figures, one number per evidence block). No gradients, no shadows, no dark sections.
- Fonts: Newsreader (display), Instrument Sans (body), IBM Plex Mono (data and labels),
  one Google Fonts request with `display=swap`.
- The two schematics are hand-authored inline SVG in a print style, with wide and tall
  variants swapped by CSS at 720px.
- Section 7 of the build guide is a list of explicit negative constraints. Run it
  literally before any ship, along with the copy guardrails in `docs/refresh-plan.md`
  (no em dashes, no emoji, no exclamation marks, no client names, no outcome metrics).

## Regenerating og.png

`assets/og.png` is a 1200x630 render of the OG card with the real web fonts. To
regenerate after edits, recreate the card markup (same tokens as the site), then:

```bash
chrome --headless=new --window-size=1200,630 --hide-scrollbars \
  --virtual-time-budget=10000 --screenshot=assets/og.png og-source.html
```

`assets/og.svg` is an editable fallback source using local serif/mono stacks.

## Analytics

Google Analytics runs through Google Tag Manager with Consent Mode: off in the EEA, the UK and
Switzerland until a visitor allows it, on elsewhere. Cloudflare Web Analytics is the backup. Setup
and the Tag Manager steps: `docs/indexing-and-analytics.md` section E.

## Deploy (GitHub Pages)

GitHub Pages serves `main` from the repo root ("Deploy from a branch", folder `/ (root)`),
so a push to `main` goes live straight away. There is no build step.

The custom domain is set up: `CNAME` holds `vero.co.in`, DNS points at GitHub Pages, and
HTTPS is enforced.
