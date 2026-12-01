# SEO and AEO: design

Item 4 of the 2 Dec 2026 work list. Written 2 Dec 2026.

## Intent

People who don't know the name should find Vero Labs when they search for custom AI development,
AI automation or a custom AI agency, and answer engines (ChatGPT, Perplexity, Gemini, Claude, Google's
AI Overviews) should be able to recommend it. Bangalore is a secondary signal, not the lead (Vishal,
2 Dec). This comes before advertising in ChatGPT (item 5).

**Changes on approval (Vishal, 2 Dec):** (1) the two new pages follow the looser /work/ rules (build times, free
offers, status labels and vendor names allowed; client names still never). (2) A "Case studies" item in the top
menu links to /work/: both home menus, /demo, the new pages; on the /work/ pages the "Work" item is renamed "Case studies".

## Goals

- The home page leads on custom AI development and AI automation. Bangalore stays, but in second place.
- Two supporting pages (approach B, Vishal): `/ai-automation/` with the Blinkit tracker as its proof,
  and `/ai-agents/` for WhatsApp and phone agents, with the procurement agent and the phone agent as proof.
- One consistent description of the company everywhere: pages, structured data, `llms.txt` and the
  profiles Vishal sets up on other sites.
- Fix the small things: search descriptions within about 160 characters, a /work/ title people
  would search for, breadcrumbs, internal links.

## Non-goals

- Pages for every query variation. Google treats that as scaled content abuse when the aim is to
  manipulate rankings or AI answers ([Google's AI features guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)).
- New AI text files or "special" markup. Google says Search doesn't use them; `llms.txt` stays and
  gets the new pages, because other services may read it (same guide).
- Relying on FAQ rich results. Google stopped showing them in May 2026
  ([Search Central updates](https://developers.google.com/search/updates)). The FAQ answers stay as page content.
- Paid search, new share images, and the off-site profiles themselves (Vishal's).

## Anti-goals

- Thin or keyword-stuffed pages. Every new page must carry first-hand evidence from our own builds.
- The same sentences copied across home, /work/ and the new pages. Each tells its part in its own words and links on.
- Lost section IDs on the home page (Google links to them), or breaks in the main-site copy rules.

## Constraints

- Main-site rules on home; the two new pages follow the /work/ rules (Vishal). On both: engineering numbers only, no prices or timelines, no
  em dashes, emoji or exclamation marks, no "Vero" on its own. Blinkit and WhatsApp are already named on
  the home page, so they may be named here. Field Report visuals, relative paths, `styles.css`, `main.js`
  and `consent.js`.
- Every new page carries the analytics head block and the footer Privacy link.
- Accessibility floor, 360 / 768 / 1280, reduced motion, Lighthouse 90+.

## Approaches

- **A. Home page only:** sharpen the home page for all the target searches. Cheapest; one page stretched across several searches.
- **B. Home plus two supporting pages. Picked (Vishal, 2 Dec):** home leads on custom AI development,
  `/ai-automation/` and `/ai-agents/` each answer one kind of search, with case studies as proof.
- (Dropped earlier: the nine Release 2 pages. Too many for two people to keep honest, and close to the scaled-content line.)

## The design

### Home
- **Title:** "Vero Labs · Custom AI Development & AI Automation" (Bangalore leaves the title).
- **Search description**, about 155 characters: custom AI development and AI automation for businesses
  in any industry, AI agents and tools run in production, based in Bangalore, India.
- **The hero's first sentence answers "who are you"**: a custom AI development studio that builds AI
  automation and AI agents for businesses in any industry, in India and abroad. Bangalore follows, once.
- **The headline stays:** "Custom AI for your business. Built in weeks. Run in production."
- **"Built so far" and the footer** link to the two new pages. The section IDs stay.
- **Structured data:** the ProfessionalService entry names the two services (Service entries pointing
  at the new pages). The address stays.

### `/ai-automation/`
- **Title:** "AI Automation for Business · Vero Labs". **H1:** "AI automation for the work your team does by hand."
- **Order:** a one-paragraph answer (what AI automation is and what we build); who it suits; what we
  automate (tracking marketplaces, reading orders and offers from chats and email, turning sheets into
  reports, labelling data for vision AI); the proof, the Blinkit tracker with its engineering numbers
  and a link to its case study, and the labelling tool in a line; how a project runs (no price; build
  times allowed under the /work/ rules); 3 to 4 questions and answers; the contact; "Last updated".
- **Structured data:** Service and BreadcrumbList.

### `/ai-agents/`
- **Title:** "AI Agents for WhatsApp and Phone · Vero Labs". **H1:** "AI agents that work your WhatsApp chats and phone calls."
- **Order:** a one-paragraph answer; who it suits; what the agents do (read any format, price and
  negotiate within rules, remember each contact, hand exceptions to a person, call and qualify leads);
  the proof, the WhatsApp procurement agent with its measured figures and a link to its case study, and
  the phone agent with its measured latency and links to /demo and the home case; the selling line;
  how a project runs; 3 to 4 questions and answers; the contact; "Last updated".
- **Structured data:** Service and BreadcrumbList.

### Around the site
- **Search descriptions within about 160 characters** on home, /demo, /work/, the three case pages and /partners/.
- **/work/ title:** "Case studies: custom AI and AI automation · Vero Labs".
- **BreadcrumbList** on the /work/ pages.
- **Links:** the new pages link to the case studies, and the case studies link back to the matching new page.
- **Files:** `sitemap.xml` and `llms.txt` gain the two pages.
- **Docs:** the parked "reduce Bangalore mentions" item is resolved as "secondary", with the titles
  dropping it and the address kept, recorded in `docs/launch-checklist.md`.

## Vishal's part (outside the code)

1. Search Console: submit the sitemap, then request indexing for home, `/ai-automation/`, `/ai-agents/` and `/work/`.
2. Search Console: make sure the site is included in Search generative AI features. Google says a site
   must be, to appear in AI Overviews and AI Mode (same guide).
3. Bing Webmaster Tools: submit the sitemap. ChatGPT search draws on third-party search providers
   ([OpenAI](https://help.openai.com/en/articles/9237897-chatgpt-search)); `robots.txt` already allows OAI-SearchBot.
4. Link Search Console to GA and turn on the free GA settings (item 3).
5. Off-site, with the same one-line description: a LinkedIn company page, a Google Business Profile
   (where Bangalore helps), Clutch and GoodFirms.

## Calls made by Claude

1. (Changed by Vishal: the new pages follow the looser /work/ rules.)
2. URLs `/ai-automation/` and `/ai-agents/`.
3. The home headline stays; only the title, description and the hero's first sentence change.
4. The FAQ markup stays on the home page (harmless), but nothing depends on it.
5. Bangalore: out of titles; once in each description and hero; kept in the address and contact.
