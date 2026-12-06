# Work log

The running record of decisions, what was built, what is live and what is open. Newest first. Internal:
`_config.yml` keeps `docs/` off vero.co.in, but the repo is public, so no client names here.

## Current version (2 Dec 2026)

- **Live on vero.co.in:** `origin/main` at `4fa7536` (26 Nov 2026).
- **Pushed on 2 Dec 2026:** items 1 to 4 (and 4b), the docs and the closing fixes, 11 commits in one push. The
  commit that adds this line is the last of them. What remains is Vishal's "after the push" list below. Vishal tests everything on a local server
  (`python -m http.server 8000`), then gives one go to push it all at once.

| Commit | What |
|---|---|
| `8fbe9de` | `?src=` tag carried into WhatsApp messages; the email asks how they heard about us |
| `39b3d94` | Sitemap and "Last updated" dates: home and /demo last changed 7 Nov |
| `c37d605` | Docs: launch checklist status, README structure, outreach pages doc |
| `f762b36` | Item 1: case studies and partners go public |
| `2c30319` | Item 2: purchase agent case rebuilt |
| `8b5f544` | Item 3: Google Analytics, consent for Europe, privacy page, events |
| `794abcb` | Item 4: SEO and AEO, two new pages, menu spacing |
| `fafa08b` | Docs: this log; README, checklist and refresh plan brought up to date |
| (after 4b) | Closing review: Partners in the home and /demo menus; fixes from a fresh review |
| (after `fafa08b`) | Item 4b: the phone agent's own case page; the home case trimmed |

## 2 Dec 2026: the six-item work list

Vishal's list, worked one at a time, one commit per item, pushed together at the end:
1. Take the hidden /work/ pages live. **Done.**
2. Rework the WhatsApp purchase agent showcase. **Done.**
3. Google Analytics. **Done** (Vishal's setup steps open, below).
4. SEO and AEO. **Done** (Vishal's off-site steps open, below).
4b. (Added 2 Dec) The phone agent's own case page. **Done.**
5. OpenAI Ads (ads in ChatGPT). **Prepared**; campaigns are Vishal's to launch (`docs/openai-ads.md`).
6. Optional: what else could be better, short of a revamp. **Not started.**

### Decisions

**Item 1: case studies public**
- `/work/` and `/partners/` are public, indexed and linked from the home page. `/for/` stays hidden.
- Their copy stays as built, under the looser /work/ rules.
- Clients have agreed to anonymous industry descriptions (such as "Listed IT hardware refurbisher"), so
  those are allowed anywhere on the site. Client names never.
- Approach "link it in": each home case links to its case study, plus "See all case studies".
- Process: one commit per item; nothing pushed until everything is tested locally.

**Item 2: purchase agent showcase**
- **Goal:** a business owner finishes the case thinking "this is meant for my business": procurement
  handled automatically, in order, with visibility into the pipeline and the team.
- **Approach B, process first:** a seven-stage strip that lights up as the replay plays (Requirements,
  Offers, Priced, Negotiated, Agreed, ERP, Tracked), a Today bar, a trader-memory tab, a new "Stock list →
  quote" chat, Exhibit B (first chat vs two months in), Exhibit C (owner's dashboard), measured figures,
  "Where it fits your business" and one selling line.
- **What the agent does:** it reads photos. It works out a reply in under 5 seconds, then waits 30 seconds
  by the client's request. Writing agreed deals to the ERP is built and waits only on the client's team.
  Status: live on the client's WhatsApp.
- **Approval and memory:** a buyer approved every deal only during UAT. Now routine deals are agreed by the
  agent and only exceptions go to a buyer. The buyer pause is 3 hours after the buyer's last message.
  Per-trader memory is shown: read before every reply, so the agent gets tailored to each trader.
- **Data on the page:** the measured numbers may be public. Dummy-data dashboards are allowed on /work/,
  with no "Dummy data" tags anywhere (visitors know case data is illustrative); the replay caption still
  says the chats are made up. The replay loads at its first step, not the finished chat.

**Item 3: analytics**
- Google Analytics through Google Tag Manager `GTM-NDGPLZ63` is the main analytics; Cloudflare Web
  Analytics stays as a backup. This overrides the 29 Oct decision.
- Consent: a banner for Europe only. Consent Mode keeps analytics off in the EEA, the UK and Switzerland
  until a visitor allows it; on elsewhere; advertising storage off everywhere.
- A `/privacy/` page, linked from every footer.
- Three code builds: `contact_click` (email, WhatsApp, phone), `exhibit_interaction` (clicks in case-study
  exhibits), and `?src=` turned into UTM tags in the head.
- GA cannot see AI crawlers (it only counts browsers that run its script, and drops known bots). People
  arriving from ChatGPT carry `utm_source=chatgpt.com`.

**Item 4: SEO and AEO**
- **Target searches:** custom AI development, AI automation, custom AI agency. Bangalore is secondary: out
  of titles, once in descriptions and the hero, kept in the address and contact.
- **Approach B:** home plus `/ai-automation/` (Blinkit tracker as proof) and `/ai-agents/` (WhatsApp and
  phone agents as proof). The new pages follow the looser /work/ rules.
- **"Case studies" in the top menu**, linking to /work/; on /work/ pages "Work" became "Case studies". The
  menu gaps were widened so two-word labels read as one item.
- **One company line everywhere:** "Vero Labs is a custom AI development studio offering AI automation and
  AI agents to businesses in any industry. Based in Bangalore, India."
- **Grounding:** Google says ordinary SEO applies to its AI features, Search ignores `llms.txt` (kept for
  other services), FAQ rich results ended in May 2026, and a site must be included in Search generative AI
  features in Search Console to appear in them.

**Item 4b: phone agent case page**
- Approach B (Vishal): `/work/real-estate-lead-qualification/` in the style of the other case pages, with a
  three-call replay (Visit booked, Not ready yet, Off-script question) in English and in Hindi + English, a
  six-stage strip and the Salesforce record filling in. It embeds the walkthrough video (Vishal: include the demo).
- Moved from the home case: Fig. 2, the silence clip (Exhibit C), "How we made it reliable", the technical
  details, the latency breakdown and the post-call payload. The home case keeps its ID, title, summary, problem,
  what we built, the CRM figure and a link; the home page went from 1,125 to 984 lines. Home figures and exhibits
  renumbered in order. The home Demo section (video and the unedited call) and /demo stay.
- /work/ card D, `/ai-agents/`, the sitemap and `llms.txt` point to the new page.
- **Redesign the same day (Vishal: "looks too much like the WhatsApp agent"):** direction C, a call console, showing
  the real unedited call already on the home page (the agent with a student, a study-abroad intake line on the same
  voice engine) in place of the three made-up calls. The real audio plays on Play only. Two voice lanes are drawn
  from the recording's loudness, with speakers told apart by voice pitch (agent about 180 to 250 Hz, caller about
  104 to 152 Hz). There is a playhead, level meters, captions revealed as each turn is spoken, the enquiry record
  filling at the moment each answer is said, reply gaps marked (measured 1.8 to 3.7 s, typical 3.1 s), and a full
  transcript. The transcript came from a local speech-to-text pass, cleaned by Claude. Vishal must check the six
  lines flagged in the build data before the push. The call is in English, so the language switch is gone from this exhibit.
- **Home Demo section shortened (Vishal):** only the recorded walkthrough stays; the unedited call's player moved off the
  home page and lives on the case study, with a home link: "Hear one unedited call, start to finish, with each voice drawn
  as it speaks". Home exhibits renumbered (sponsored slots is now Exhibit B).

**Item 5: ChatGPT ads (3 Dec 2026)**
- Vishal has OpenAI Ads Manager beta access. A click should lead to booking a 30-minute scope call or writing to Vishal.
- Built: `robots.txt` names OAI-AdsBot; ad images for both landing pages in OpenAI's sizes (square 1200x1200, wide
  1200x675) plus a share image for each (1200x630), made by `tools/ads/make_ad_images.py`; each landing page's share
  description fits the ad limit and points to its own image; "Book a 30-minute scope call" and "Write to us" sit under
  the intro and at the end of `/ai-agents/` and `/ai-automation/`.
- The campaign brief, with ad copy within the limits, context hints, tagged landing URLs and the images, is
  `docs/openai-ads.md`. Vishal sets up the two ad groups in Ads Manager after the push.
- **Images redesigned (3 Dec, Vishal):** Vishal rejected the first set: the automation chart "looks so fake" and the voice
  bars (one caller block, four identical agent blocks) did not feel like talking. The new set uses real data
  for the chart and the call: the Diwali-week Blinkit chart in the style of Vishal's "Diwali on Blinkit" carousel (empty
  sponsored slots by hour, Diwali 35% against Friday 17% by 9 PM), and the first 45 seconds of the recorded unedited call
  as two voice-note lanes with its first two lines. The WhatsApp lines are quoted from the purchase agent's example chat
  and labelled "Example chat". `/ai-automation/` now states the Diwali figures, so the ad matches its landing page.
  Details and the Blinkit-name note in `docs/openai-ads.md`.
- Open: whether OpenAI's review accepts a B2B studio (launch categories are mainly consumer); the India minimum daily
  budget (not on OpenAI's pages); OpenAI's Measurement Pixel, only once ads run, wired into the consent banner.
- **Landing pages rebuilt proof-first (6 Dec, Vishal):** Vishal found both pages read like documents: the proof sat two
  to three phone screens down as paragraphs, and the ad's own picture was missing. Both now open with the exhibit beside
  the headline (on phones, under it): on `/ai-agents/` the recorded call's first 45 seconds as voice lanes that play
  on tap (nothing autoplays) with a WhatsApp chat tab, and on `/ai-automation/` the Diwali chart. Then proof cards
  with their numbers (tagged Measured where measured) and a link into each case study, the free offer in its own box, and the reference text, FAQ and
  contact. Vishal's choices: WhatsApp is the main button, booking a call second; the header has only Case studies and
  Contact on these two pages. A contact bar stays at the bottom of phones after the hero. Ads tagged `utm_content=ag1`
  or `ag2` (taken to be the two WhatsApp ads; Vishal to confirm in Ads Manager) open the chat tab first. New `landing.css` and `landing.js`; the page pushes a
  `section_view` event as each part is reached (Tag Manager setup in `docs/indexing-and-analytics.md` section E).
  Lighthouse on the local build: 99 to 100 on mobile and desktop. The tracker card's three numbers come from the
  tracker's own database for its first week, 7 to 13 Oct 2026 (completed checks without test runs): 1,119 searches,
  41,540 product cards, 9,934 sponsored tiles. Later history sits only on the tracker's server. The per-ad codes are in
  `docs/openai-ads.md`. Committed 6866d6a and pushed 7 Dec 2026.
- **WhatsApp number (7 Dec, Vishal):** every WhatsApp button now opens a chat with Vishal's number instead of Alakh's:
  the eight links on `/ai-agents/` and `/ai-automation/`, and `WHATSAPP` in `work/work.js` (case studies, `/partners/`
  and every `/for/` page).

**Earlier, 1 Dec 2026**
- `llms.txt` keeps the build times and model vendor names Alakh added on 7 Nov.
- The launch checklist was brought up to date, with a "Still open" list at its top.

### Where each item is recorded
- **Designs and plans:** `docs/superpowers/specs/` and `docs/superpowers/plans/` (items 2 and 4).
- **Analytics setup:** `docs/indexing-and-analytics.md` section E.
- **Copy rules and history** for /work/, /partners/, /for/ and the two new pages: `docs/outreach-pages.md`.
- **Launch and post-launch steps:** `docs/launch-checklist.md`.

## Open items (2 Dec 2026)

**Vishal, before the push**
- Test every item on the local server, including phone width (360 px) and the language switch on the
  purchase agent replay.
- Read the new Hindi + English chat lines on the purchase agent page (Claude wrote them).
- Listen to the phone case page's unedited call against its captions and transcript, especially the six lines
  flagged in the build data: "Hello?", "B.Tech", "Tomorrow evening works", "Does seven p.m. work?",
  "Just so you know, the first... Great." and "That's the easy version".
- Approve the privacy page line: "If you email us or message us on WhatsApp, we use your details only to
  reply and to work with you."
- Then give the go to push.

**Vishal, after the push**
- **Tag Manager:** a GA4 tag set up and published in `GTM-NDGPLZ63`. Then the event trigger and tag
  (section E). Check with Preview and GA Realtime.
- **Google Analytics:** mark `contact_click` as a key event; add custom dimensions; data retention 14
  months; link Search Console; an "AI assistants" channel group; an internal-traffic filter; enhanced
  measurement.
- **Search Console:** submit the sitemap; request indexing for home, `/ai-automation/`, `/ai-agents/` and
  `/work/`; make sure the site is included in Search generative AI features.
- **Bing Webmaster Tools:** submit the sitemap.
- **Off-site, with the company line:** a LinkedIn company page (then its URL in the home schema `sameAs`),
  a Google Business Profile, Bing Places, Clutch, GoodFirms.
- **Lighthouse:** rerun on the live site. Tag Manager and Analytics add script weight; the bar is 90+.

**Closing review (2 Dec):** a fresh review of items 1 to 4 against these decisions and the specs. Fixed: "your team approves
the deals" on the purchase page, the partners page's old WhatsApp wording and phone link, the /work/ intro (one replay
is a real recording now), /demo (no clips promised, exhibits renumbered, a link to the unedited call, Partners in the
menu), the labelling case's "Dummy photo" tag and opening line, `robots.txt`'s company line, the AI automation page's
marketplace claim, and the phone exhibit's label and latency note. Kept by Vishal's earlier decisions: deals "into the
ERP", "waits 30 seconds by design", and the old chat lines' "Thanks!".

**Settled by Vishal (2 Dec)**
- The Zepto and Instamart claim and the labelling tool's wording on home stay as they are.
- Bangalore appears only on the home page. Every other page's line under the logo is "AI Studio · AI Services",
  footers drop the location, and /demo's description drops "in Bangalore". Facts about the work keep their city
  (the Blinkit scan's cities, the student on the real call). The spelling is always Bangalore.
- The 404 page has a footer with the Privacy link.
- Before the push: Vishal tested everything locally, read the Hindi + English lines, listened to the call against
  its captions and approved the privacy line. Then gave the go to push.
- After the push, Lighthouse on the live site (mobile): home 96 / 100 / 96 / 100, /ai-agents/ 99 / 100 / 100 / 100, the phone
  case 97 / 96 / 93 / 100 (performance / accessibility / best practices / SEO). Fixed the same day: the /work/ muted label
  colour (now #6F6F69, 4.75:1 on paper) and the missing favicon on the /work/ pages, /partners/ and the /for/ template.
  Then on the purchase page: chat speaker names in the darker redline, timestamps and inactive tabs in the darker ink.
  Rechecked live: the phone case 91 / 100 / 96 / 100 and the WhatsApp case 91 / 100 / 100 / 100, contrast passing, consoles clean.
- Still open, small: the two new pages' email links skip the "How did you hear about us" line.

**Small, deferred**
- The dashboard's team table names "Arjun" while the English replay's buyer is "Sam".
- Seeing AI crawler visits needs the domain's DNS on Cloudflare (AI Crawl Control). Parked.
- Older checklist items: the chatbot baseline for Gemini and Perplexity, the one-week check, Bing keyword
  research, the schema validator.
