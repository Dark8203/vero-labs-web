# SEO and AEO: build plan

> Executed inline by Claude, phase by phase, with checks after each. One commit for item 4; no push.

**Goal:** home leads on custom AI development and AI automation; two supporting pages; consistent entity description; search details fixed.
**Spec:** `docs/superpowers/specs/2026-12-02-seo-aeo-design.md`

## Global constraints
- Home: main-site rules. `/ai-automation/` and `/ai-agents/`: the /work/ rules (Vishal). No client names; no em dashes, emoji or "!" in new copy.
- Facts come only from the site's existing pages: Blinkit (every 10 minutes, 9 AM to 10 PM, Telegram alerts, 447 searches in Bengaluru, Mumbai and Delhi, top 30 each, "Running daily", a free week), the WhatsApp agent's measured figures, the phone agent's latency (time to first audio 44 to 77 ms, a steady turn about 1.5 to 2.5 s), "How a project runs" from /work/.
- Section IDs on home stay. Each new page has the analytics head block, Privacy in the footer, breadcrumbs and a Service entry.
- One entity line everywhere: "Vero Labs is a custom AI development studio offering AI automation and AI agents to businesses in any industry. Based in Bangalore, India."

## Review focus
1. Search descriptions stay within about 160 characters.
2. No sentence copied verbatim between home, /work/ and the new pages.
3. Menus: "Case studies" reaches /work/ from home (both menus), /demo and the new pages; /work/ pages say "Case studies".
4. Structured data parses as JSON.
5. 360 px: no sideways scroll on the new pages.

## Phase 1: the two new pages
`ai-automation/index.html`, `ai-agents/index.html`: masthead with a contents menu, H1, a one-paragraph answer, who it suits, what we build, proof with links, the free offer, how a project runs, 4 questions, contact, last updated, colophon. Service and BreadcrumbList data.

## Phase 2: home and /demo
Title, description, og tags, hero sentence, menus (Case studies), links to the new pages, colophon, ProfessionalService `makesOffer` and `knowsAbout`, the entity line.

## Phase 3: /work/, /partners/, files and docs
Titles and descriptions; BreadcrumbList on /work/ pages; menu label; footer links to the new pages; sitemap; `llms.txt`; launch checklist (location item resolved), outreach doc, CLAUDE.md.

## Phase 4: checks, deliverable review, commit
JSON parse of every ld+json block, description lengths, copy scan, analytics block on the new pages, 360 px frame check, the deliverable-reviewer against the spec, fixes, one commit.
