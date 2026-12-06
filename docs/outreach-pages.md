# Work, partners and outreach pages

Written 1 Dec 2026, updated 2 Dec 2026. Until 1 Dec these pages were recorded only in commit
messages. This file keeps their rules and history in one place. `_config.yml` keeps `docs/` off
vero.co.in, but the GitHub repo is public, so never put prospect names here.

## The pages

Since 2 Dec 2026, `/work/` (the case studies) and `/partners/` are public. They are indexed, listed
in `sitemap.xml` and `llms.txt`, and linked from the home page's Work section and the footers of
home and `/demo`. The `/for/` pages stay hidden: `noindex`, out of the sitemap and `llms.txt`, and
unlinked. All of them use `work/work.css`, `work/work.js` and absolute paths.

| URL | What it's for |
|---|---|
| `/work/` | Index of recent builds, with a "Ways to start" block. The phone agent card links to `/#case-real-estate` on the main site |
| `/work/whatsapp-purchase-agent/` | WhatsApp purchase agent for a listed IT hardware refurbisher. Replay on dummy data, and a free prototype offer |
| `/work/quick-commerce-rank-tracker/` | Blinkit rank and ad tracker for a regional food brand, with a free one-week trial offer |
| `/work/qc-photo-labelling/` | Photo labelling tool for device quality checks |
| `/work/real-estate-lead-qualification/` | Phone agent for a real-estate developer: a three-call replay on dummy data and the walkthrough video (added 2 Dec 2026) |
| `/partners/` | For ERP and CRM implementers, CAs and agencies. They can refer a client for a fee agreed per project, or build AI for their clients with Vero Labs as their AI partner |
| `/for/<slug>-<code>/` | One page per prospect, made from `for/_template.html` |

## Copy rules

The owners approved looser rules for these pages (confirmed 9 Nov 2026, and kept when `/work/`
and `/partners/` went public on 2 Dec 2026). Clients have agreed to anonymous industry
descriptions, so those are allowed anywhere on the site, home included. Everything else in the
looser rules stays on these pages and never moves to home, `/demo` or the 404 page.

- Allowed here: build times ("about a week"), free offers (a prototype, a one-week trial),
  status labels ("Live", "Live in data capture"), and client descriptions such as "Listed IT
  hardware refurbisher" or "regional food brand". `/partners/` also names ERP and CRM products
  (Tally, ERPNext, Zoho, SAP Business One, Salesforce, HubSpot).
- Never: client names, customer audio, or a referral percentage. The fee is agreed per project.
- Replays use dummy data only.
- Dashboards and metrics on dummy data are allowed here, with no "Dummy data" tag: visitors read case data as illustrative (Vishal, 2 Dec 2026). The replay caption still says the chats are made up.
  This replaces build guide §7's ban on "invented metrics, fake dashboards" for these pages. Real
  measured figures are tagged "Measured". Home and /demo show real numbers only.
- Visuals follow the main site. `work/work.css` adds amber, green and chat colours for the replays.

## Channel tags (`?src=`)

Every shared link carries a `?src=` tag:

| Tag | Channel |
|---|---|
| `li` | LinkedIn |
| `x` | X |
| `pr` | Press |
| `em` | Email |
| `wa` | WhatsApp |
| `d2ci` | D2C Insider |

`work/work.js` reads the tag (letters, digits, `-` and `_`, up to 20 characters) and keeps it in
`sessionStorage` for the visit. It adds the tag to links between our own pages, and puts `[tag]`
in the email subject and the WhatsApp message, so each enquiry shows where it came from. The
email address and WhatsApp number are set once at the top of `work.js`. Since 2 Dec 2026 each page's head also turns the tag into standard campaign tags (`utm_source`, `utm_medium`, `utm_campaign=outreach`) for Google Analytics: see `docs/indexing-and-analytics.md` section E.

## Making a /for/ page

1. Copy `tools/for-accounts.example.json` to `tools/for-accounts.json` and add one entry per
   prospect. `.gitignore` keeps that file out of the repo, because it names prospects.
2. Run `python -X utf8 tools/make_for_page.py tools/for-accounts.json [slug ...]`. On Windows
   `-X utf8` is needed, or Hindi text crashes it.
3. It writes `for/<slug>-<code>/index.html` and prints the URL. The random four-character code
   stops people guessing other pages. Send the URL with a `?src=` tag.
4. A `/for/` page has to be committed to go live, which also makes it readable on GitHub. Read
   it before committing, and keep anything said in confidence off it.

`proof` picks the case the page links to: `whatsapp`, `qcom` or `labelling`.

## History

From the commit messages. Alakh made every change up to 26 Nov 2026.

| Date | Change |
|---|---|
| 7 Nov 2026 | `/work/` case pages and `/partners/` added, noindex and unlinked (`eddda74`) |
| 7 Nov 2026 | Partners: the fixed 10% referral fee became a fee agreed per project, with no percentage quoted (`e76302b`, `55f3cca`) |
| 7 Nov 2026 | Status labels: labelling tool "Live in data capture", phone agent "Live" (`9d5c3f5`) |
| 7 Nov 2026 | OpenAI Partner Network membership added, toned down to a headline and one line, then framed as a credential with "frontier stack, any model" (`bfa3c24` to `e0b189a`) |
| 7 Nov 2026 | "India and abroad", "recent builds" in place of "four in 2026", WhatsApp multimedia, tech stack hidden (`5888c68`, also on the main site) |
| 11 Nov 2026 | Partners: "your AI partner" in place of working under the partner's brand, and CRM implementers added (`8aeeac7`) |
| 26 Nov 2026 | Purchase agent replay: offers as photos, Excel and PDF, and chats in English and in Hindi mixed with English (`4fa7536`) |
| 1 Dec 2026 | `work.js`: the `?src=` tag goes into WhatsApp messages too, and the email asks how they heard about us |
| 2 Dec 2026 | `/work/` and `/partners/` made public: noindex removed, added to `sitemap.xml` and `llms.txt`, linked from the home Work section (one link per case and "See all case studies") and the home and `/demo` footers. Copy unchanged |
| 2 Dec 2026 | Purchase agent case rebuilt around procurement (design: `docs/superpowers/specs/2026-12-02-purchase-agent-showcase-design.md`): a process strip and Today bar on the replay, a trader-memory tab, a new "Stock list → quote" chat, a memory exhibit, an owner's dashboard on dummy data, measured figures, "Where it fits your business" and the selling line. Status "Live"; buyer pause 3 hours; the home case reworded to match |
| 2 Dec 2026 | Phone case page Exhibit A rebuilt as a call console on the real unedited call (agent and student), with lanes and captions synced to the audio and a full transcript |
| 2 Dec 2026 | The phone agent's own case page, `/work/real-estate-lead-qualification/`; the home phone case trimmed to the depth of the others |
| 2 Dec 2026 | New public pages `/ai-automation/` and `/ai-agents/` (item 4) follow these looser rules too (Vishal); the /work/ menu item is now "Case studies", and the case pages link to the matching new page |
| 2 Dec 2026 | Google Analytics (Tag Manager with Consent Mode) on /work/, /partners/ and the /for/ template; a Privacy link in their footers |
| 2 Dec 2026 | Routine deals agreed by the agent itself (buyer approval of every deal was for testing only); only exceptions go to a buyer, across the case page, the /work/ card and llms.txt |
| 3 Dec 2026 | `/ai-agents/` and `/ai-automation/`: new share images and ChatGPT ad images (`tools/ads/make_ad_images.py`): the Diwali Blinkit tracker chart (measured), the recorded call's first 45 seconds and a WhatsApp exchange labelled "Example chat". `/ai-automation/` states the Diwali figures (6,253 searches, 35% of sponsored slots empty by 9 PM against 17% on the Friday) |
| 6 Dec 2026 | `/ai-agents/` and `/ai-automation/` rebuilt proof-first: the exhibit beside the headline (the recorded call's first 45 seconds with a WhatsApp chat tab; the Diwali chart), proof cards with their numbers (tagged Measured where they were measured) linking to the case studies, the free offer boxed, WhatsApp as the main button, a header with only Case studies and Contact, and a contact bar on phones (Vishal). Styles and script in `landing.css` and `landing.js` |
| 7 Dec 2026 | WhatsApp buttons go to Vishal's number instead of Alakh's: `WHATSAPP` in `work/work.js` (/work/, /partners/, /for/) and the links on `/ai-agents/` and `/ai-automation/` (Vishal) |
