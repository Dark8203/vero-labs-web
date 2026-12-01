# Vero Labs launch checklist

Written 30 Oct 2026. This is the single list of what happens before and after deployment. "Deployment" means merging `site-refresh` into `main`, which you do yourself.

Status (1 Dec 2026): Release 1 has been live on `main` since 31 Oct 2026, and Release 2 is on hold. Ticked items are done, as shown by the repo, the live site (checked 1 Dec 2026) or the commit history. Items marked "Parked" wait for Release 2.

### Still open (2 Dec 2026)

Nobody has confirmed these yet. When one is done, tick it in its section below and remove it here. The December list, with Vishal's steps before and after the push, is in `docs/work-log.md`.

- Google Search Console: submit the sitemap; request indexing for home, `/demo/`, `/work/`, `/ai-automation/` and `/ai-agents/`; include the site in Search generative AI features (section B)
- Bing Webmaster Tools: sitemap, URL submission, first IndexNow request, Robots.txt Tester, Site Scan (section C)
- Listings: LinkedIn company page with its URL in the schema `sameAs`, Google Business Profile, Bing Places, Clutch, GoodFirms, Zapier and GitHub wording (sections 1 and E)
- Manual checks on the live site: real phone and laptop, video, audio and email buttons, Cloudflare showing a visit, Lighthouse, Rich Results Test, PageSpeed, share previews (section A)
- The one-week check, once Google and Bing are set up (section F)
- Pre-launch items never recorded as done: Bing Keyword Research, the schema validator, the 30-second test, the final report (sections 1 and 8)
- Chatbot baseline for Gemini and Perplexity (section D)
- Google Analytics (added 2 Dec 2026): after the push, check in Tag Manager's Preview or Tag Assistant that the GA4 tag fires, and that visits show in GA's Realtime report (`docs/indexing-and-analytics.md` section E), set up the event trigger and tag, and turn on the free GA settings
- Lighthouse on the live site once Tag Manager is live (the bar is 90+)

The work ships in two releases:

- **Release 1:** the home page, /demo and all the technical files.
- **Release 2:** on hold. It planned `/ai-services/`, service pages and three case pages, but service pages conflict with the open-ended positioning decided on 30 Oct 2026. Case pages still fit.

---

## Before deployment

### 1. Decisions and facts from Alakh

- [x] Review and approve the copy in `docs/refresh-plan.md` (reviewed and applied 30 Oct 2026; see its override block)
- [x] Headline: kept "Built in weeks"
- [ ] Check keywords in Bing Keyword Research (section 3)
- [x] Labelling case: the site and the case page say the tool labels photos
- [x] WhatsApp case: shipped as "A buyer steps in only for deals outside the rules" (Fig. 4)
- [x] WhatsApp agent and labelling tool: stack left out (7 Nov 2026)
- [x] Blinkit tracker: stack left out (7 Nov 2026)
- [x] FAQ: "Your data stays yours, and we use it only to build and run your tool" is on the page and in the FAQ schema
- [x] Typical reply time to an enquiry (optional): not added
- [ ] LinkedIn company URL (create the page if there isn't one)
- [x] Founders' full names: shown in the Studio section
- [x] Cloudflare Web Analytics token
- [x] Walkthrough video: upload date, for the video schema
- Parked: OK for `tools/sync_partials.py` (Release 2 only)

### 2. Names, titles and summaries (Build)

- [x] `lang="en-IN"`, and "Vero Labs" written in full everywhere
- [x] Unique title and meta description on every page
- [x] Canonical URL on every page
- [x] Open Graph and Twitter tags on every page, with an absolute image URL
- [x] Re-render `og.png` with the new headline
- [x] One H1 per page, with a logical H2/H3 order
- [x] Short company summary in the page, using the approved wording below
- [x] Visible "Last updated" date

**Approved wording to reuse everywhere** (draft until you approve it):

- **One line (updated 2 Dec 2026):** Vero Labs is a custom AI development studio offering AI automation and AI agents to businesses in any industry. Based in Bangalore, India.
- **Short (updated 2 Dec 2026):** Vero Labs is a custom AI development studio. Run by two engineers in Bangalore, India, we build AI automation and AI agents for businesses in any industry, then keep them running. We are not tied to one industry or one kind of system.

### 3. Keywords (Build)

Keywords go in titles, headings and body copy. I'm not adding a `<meta name="keywords">` tag, because Google ignores it.

| Page | Main phrases |
|---|---|
| Home | applied AI studio Bangalore, custom AI development, AI development company Bangalore |
| `/ai-services/` | AI services India, AI services for business, AI automation company India |
| `/whatsapp-agents/` | WhatsApp AI agent India, WhatsApp automation for business |
| `/quick-commerce-tracking/` | Blinkit rank tracking, Blinkit ad tracking, Zepto and Instamart tracking |
| `/process-automation/` | AI process automation India, automate Excel and WhatsApp workflows |
| `/voice-agents/` | AI voice agent India, Hindi voice agent, lead qualification calls |

These are estimates until they're checked in Keyword Research.

### 4. Files for search engines and AI (Build)

- [x] `sitemap.xml`, with every page and its `lastmod`
- [x] `robots.txt`, allowing Googlebot, Bingbot, OAI-SearchBot, GPTBot, ChatGPT-User, PerplexityBot, ClaudeBot, Claude-SearchBot and Google-Extended, and pointing to the sitemap
- [x] `llms.txt`, from the draft below
- [x] `404.html`, in the Field Report style
- [x] IndexNow key file (lets Bing hear about changes straight away)
- [x] `tools/` is in the `_config.yml` exclude list (it holds the `/for/` page generator). Parked: `partials/`, with Release 2

**`llms.txt` draft:**

```
# Vero Labs

> Vero Labs is an AI studio in Bangalore, India, offering AI services and custom AI development to businesses in any industry. Run by two engineers, Alakh Agrawal and Vishal Srivastava.

Vero Labs is a separate company from other businesses with "Vero" in their name.

## Some things we have built
- A phone agent that calls and qualifies new leads, live in production
- A WhatsApp agent that handles routine purchase chats with traders
- Blinkit, Zepto and Instamart rank and ad tracking
- A data-labelling tool for training a vision AI

These are examples. We are not tied to one industry or one kind of system.

## How to start
- Every project gets a fixed price after a free 30-minute scope call.
- Email vishal@vero.co.in or alakh@vero.co.in.

## Key pages
- [Home](https://vero.co.in/)
- [Demo](https://vero.co.in/demo/)
```

Release 2 adds the new pages to "Key pages".

### 5. Structured data (Build)

- [x] `ProfessionalService`: name, URL, description, Bengaluru address, area served, emails, founders, `knowsAbout`, `sameAs`. - [x] `WebSite`
- [x] `FAQPage`, with wording matching the visible FAQ
- [x] `VideoObject` for the walkthrough
- Parked: `BreadcrumbList` on the Release 2 pages

### 6. Page content (Build)

- [x] Hero, Built so far, Demo, three case studies, Process, FAQ, Studio, Contact, colophon, as in the plan
- [x] Link from the home page to `/demo/`, which no page links to today
- [x] Footer links to the main pages
- [x] Written summary beside the video and the audio call, because crawlers can't watch or listen
- [x] Every diagram has `<title>`, `<desc>` and a visible caption
- [x] Tables are real `<table>`s, and all important text is in the HTML
- [x] Keep the existing section links (`#demo`, `#work`, `#method`, `#studio`, `#contact`, `#what-we-do`)
- [x] Pre-filled `mailto:` template on the email buttons
- [x] Cloudflare script added with the real token

### 7. Tidy-up (Build)

- [x] Remove internal notes from HTML comments in `index.html` and `demo/index.html`
- [x] Mark the v2 content doc as replaced (the plan and the HTML now hold the copy; clip notes moved to `Requirements/media-notes.md`)
- [x] Fix `README.md`: the stray `lkkokok` line and the wrong `.nojekyll` claim
- [x] Lazy-load the YouTube embed so the page loads faster

### 8. Quality checks (Build)

- [x] Before and after screenshots at 390 and 1440 px
- [x] No sideways scroll at 390 px
- [x] Reduced motion shows diagrams fully drawn
- [x] Lighthouse at 90 or above for Performance, Accessibility, SEO and Best Practices
- [x] No layout shift from animations
- [x] Keyboard navigation, visible focus, AA contrast
- [x] Video, audio, email links and OG image all work
- [ ] Schema passes validator.schema.org (paste the code)
- [x] All links work
- [x] Copy scan: no client names, em dashes, exclamation marks, banned hype words, prices, timelines, or "Vero" on its own
- [ ] 30-second test and chatbot test, answers written in the report (the chatbot answers are in `docs/indexing-and-analytics.md`; no 30-second test is recorded)
- [ ] Final report with what changed, scores and open items

### 9. Deploy (Alakh)

- [x] Check `CNAME` still says `vero.co.in`
- [x] Review the branch
- [x] Merge `site-refresh` into `main` (live since 31 Oct 2026)

---

## After deployment

### A. Same day: check the live site

- [x] GitHub repo, Settings → Pages: the build succeeded, the custom domain is `vero.co.in`, and Enforce HTTPS is on (checked from outside on 1 Dec 2026: the live home page matches `main`, and `http://` redirects to `https://`)
- [x] vero.co.in loads, and `www` and `http://` redirect to it
- [ ] Check on a real phone and a laptop
- [ ] `/demo/`, the video, the audio and both email buttons work
- [x] These all show "not found":
  - `/Requirements/vero-labs-website-content-v2.html`
  - `/Requirements/vero-labs-website-content-v2.md`
  - `/Requirements/vero-labs-build-guide-v2.html`
  - `/docs/refresh-plan.html`
  - `/docs/launch-checklist.html`
  - `/README.md`
- [x] `/robots.txt`, `/sitemap.xml` and `/llms.txt` open, and a made-up URL shows the new 404 page
- [ ] Cloudflare Web Analytics shows your own visit (turn off any ad blocker first)
- [ ] Lighthouse Best Practices on the live site is back to 96, with no console error from `cloudflareinsights.com`
- [ ] Google Rich Results Test on the live URL
- [ ] PageSpeed Insights, mobile and desktop
- [ ] Share preview looks right on WhatsApp and in LinkedIn Post Inspector

### B. Same day: Google Search Console (Domain property)

- [ ] Sitemaps → submit `sitemap.xml`
- [ ] Inspect `https://vero.co.in/` → Test Live URL → Request indexing
- [ ] Inspect `https://vero.co.in/demo/` → Test Live URL → Request indexing
- [ ] Settings → Users and permissions → add Vishal, if he isn't there
- [ ] Optional: remove the unused verification token

### C. Same day: Bing Webmaster Tools

- [ ] Sitemaps → submit `https://vero.co.in/sitemap.xml`
- [ ] URL Inspection / URL Submission → home page and `/demo/`
- [ ] Send the first IndexNow request
- [ ] Robots.txt Tester
- [ ] Site Scan, and send Claude anything it flags

### D. Same day: record the chatbot "before" picture

Ask ChatGPT, Perplexity, Claude and Gemini these questions, and save the answers. Done on 31 Oct 2026 for ChatGPT and Claude, with the answers in `docs/indexing-and-analytics.md`. Gemini and Perplexity weren't checked.

- [x] "What does Vero Labs in Bangalore do?"
- [x] "Which applied AI studios in Bangalore build custom AI tools?"
- [x] "Who can build a WhatsApp AI agent for my business in India?"

### E. First week: get listed elsewhere

Use the same wording everywhere: the one-line summary above.

- [ ] LinkedIn company page, with the URL added to the site schema
- [ ] Google Business Profile, with no public phone number if possible
- [ ] Bing Places (can import from Google Business Profile)
- [ ] Clutch
- [ ] GoodFirms
- [ ] Update the Zapier partner listing wording
- [ ] Update the `vero-labs-ai` GitHub organisation description and website link
- [ ] Ask clients and partners for a link where that's possible, without naming clients unless they agree

### F. One week later

- [ ] Google → Pages: are the home page and `/demo/` indexed?
- [ ] Google and Bing → search performance: compare with the baseline in `docs/indexing-and-analytics.md`
- [ ] Cloudflare → referrers: any visits from chatbots?
- [ ] Re-run the Site Scan if it flagged anything

### G. Monthly

- [ ] New searches in Google and Bing, especially ones not about a name
- [ ] Are "vero studio" searches still taking a large share? They're not you, so don't count them as demand
- [ ] Ask the three chatbot questions again and compare
- [ ] Use what you find to adjust page headings

### H. Release 2 (the nine new pages)

Parked: Release 2 is on hold. When it restarts, build and approve the pages first, then repeat:

- [ ] A: check the live pages
- [ ] B and C: submit the updated sitemap, and request indexing for each new URL
- [ ] Add the new pages to `llms.txt`

### I. Update when something changes

- [ ] Add real results only when you have real numbers
- [ ] Add the WhatsApp button when there's a number
- [ ] Add a phone number when there's a working line (the demo agent number was removed on 31 Oct 2026 because it stopped working)
- [ ] Add audio clips when the cleared MP3s are ready

### Parked, not planned

- Moving the whole domain to Cloudflare (only if seeing AI crawler visits becomes important)
- Making the GitHub repo private (the paid plan is needed, or the site goes offline)

### Open item: reduce Bangalore and India mentions

**Resolved 2 Dec 2026 (Vishal), in a lighter form:** Bangalore is secondary, not gone. It is out of the home and /demo titles, appears once in descriptions and the hero, and stays in the address, the schema and the contact details. The company line is now: "Vero Labs is a custom AI development studio offering AI automation and AI agents to businesses in any industry. Based in Bangalore, India." The table below is kept as the October record.

Parked on 31 Oct 2026, not approved or built. The aim is to stop stressing the location, because Vero Labs will also target clients outside India. The site keeps its current wording until this is picked up.

Proposed wording, to review again before building:

| # | Where | Now | Proposed |
|---|---|---|---|
| 1 | Company summary: home and demo footers, structured data, `llms.txt`, listing sites | Vero Labs is an AI studio in Bangalore, India, offering AI services and custom AI development to businesses in any industry. | Vero Labs is an AI studio offering AI services and custom AI development to businesses in any industry, anywhere in the world. |
| 2 | Home page title | Vero Labs · AI Services & Custom AI Development · Bangalore, India | Vero Labs · AI Services & Custom AI Development |
| 3 | Demo page title | Vero Labs · Voice Agent Demo · Bangalore, India | Vero Labs · Voice Agent Demo |
| 4 | Home description for search results | Same as row 1, plus "See a few things we've built." | New row 1 wording, plus "See a few things we've built." |
| 5 | Demo description for search results | Watch a phone agent built by Vero Labs, an AI studio in Bangalore, India: a recorded walkthrough and the measured latency. | Watch a phone agent built by Vero Labs, an AI studio: a recorded walkthrough and the measured latency. |
| 6 | Home share text | An applied AI studio in Bangalore, India. Tell us what you need; we build it on your data and keep it running. | An AI studio. Tell us what you need; we build it on your data and keep it running. |
| 7 | Demo share text | Hear a phone agent built by Vero Labs, an applied AI studio in Bangalore, India. | Hear a phone agent built by Vero Labs, an AI studio. |
| 8 | Line under the logo on all pages, and the share image | AI Studio · AI Services · Bangalore, India (the share image says "Applied AI Studio · Bangalore, India") | AI Studio · AI Services |
| 9 | Hero text | Vero Labs is an applied AI studio in Bangalore, India. We build custom solutions for businesses in any industry. Tell us what you need... | Vero Labs is an AI studio. We build custom solutions for businesses in any industry, anywhere. Tell us what you need... |
| 10 | FAQ question, on the page and in the structured data | Do you work outside Bangalore, or outside India? | Where are you based, and do you work with clients elsewhere? |
| 11 | FAQ answer, on the page and in the structured data | Yes. We work remotely with businesses across India and abroad. Calls and reviews happen over video, and we are happy to meet in person in Bangalore. | We're based in Bangalore and work with businesses anywhere. Calls and reviews happen over video. |
| 12 | Both founder bios | ...Based in Bangalore. | Remove that sentence |
| 13 | Contact line | vishal@vero.co.in · alakh@vero.co.in · Bangalore, India | vishal@vero.co.in · alakh@vero.co.in |
| 14 | `robots.txt` comment and `README.md` | ...applied AI studio in Bangalore... | Remove the location |

Technical changes that go with it:

- Service area in structured data: change "India + Worldwide" to "Worldwide"
- Language tags: change `en-IN` to `en`, and `en_IN` to `en_GB`
- Update `sitemap.xml` dates and the location keywords in section 3
- Re-render `og.png`
- Keep the Bengaluru address in structured data, the row 11 FAQ answer, and "English or Hindi" in the phone agent case

Elsewhere when this ships:

- LinkedIn, Clutch and GoodFirms: use row 1 as the description, with Bengaluru only in the required location field
- Google Business Profile and Bing Places: treat as optional, because they are built for local search
- Chatbot checks: remove the city and country from the questions
- Request indexing again in Google and Bing for the home page and `/demo/`

Trade-offs to weigh:

- Rankings for searches like "AI company Bangalore" will probably fall
- The `.co.in` domain still signals India to Google. If overseas clients become the main focus, the real fix is a `.com` or `.ai` domain with redirects
