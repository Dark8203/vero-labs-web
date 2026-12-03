# ChatGPT ads (OpenAI Ads Manager): campaign brief

Item 5 of the 2 Dec 2026 work list. Written 3 Dec 2026. Vishal has Ads Manager beta access (ads.openai.com).
Facts below are from OpenAI's own pages, checked 3 Dec 2026: [ad policies](https://openai.com/policies/ad-policies/),
[the basics](https://help.openai.com/en/articles/20001207-ads-in-chatgpt-the-basics),
[creating ads](https://help.openai.com/en/articles/20001212-creating-ads-for-chatgpt-ads),
[availability](https://help.openai.com/en/articles/20001245), [measurement pixel](https://developers.openai.com/ads/measurement-pixel).

## How it works, in short

- An ad is a headline (up to 50 characters; 16 to 24 works best), a description (up to 100; 32 to 48 works best),
  an image (1200x1200 square or 1200x675 wide) and one landing page. We write them; OpenAI does not generate copy or images.
  "Add new ad" can prefill a draft from the page's metadata, so each landing page's share title, description and image are set for that.
- OpenAI matches ads to conversations using the conversation, the landing page, the ad copy and our context hints (not exact keywords).
- Ads show to ChatGPT Free and Go users only. Billing per view, per click, or for conversions (billed per click). OpenAI suggests starting
  manual CPC at about $3 to $5 USD. The India minimum daily budget is not on OpenAI's pages; check it in Ads Manager.
- Policy: claims truthful and matching the landing page; ads must not imitate ChatGPT or OpenAI; the landing page must not block
  OAI-AdsBot or OAI-SearchBot (`robots.txt` allows both by name); the destination is a website, not a chat link.
- Eligibility: the launch categories are "primarily limited to consumer verticals"; B2B services are not listed. The first ad review
  will show whether our category passes. If it is rejected, ask ads-support@openai.com.

## What a click should lead to

Book a 30-minute scope call, or write to Vishal (Vishal, 3 Dec 2026). Both landing pages have both buttons right under the intro and
again at the end. There is no booking calendar; the scope-call button opens a pre-filled email. Swap in a calendar link if one is made.

## Ad group: ai-agents

- **Landing URL:** `https://vero.co.in/ai-agents/?utm_source=chatgpt-ads&utm_medium=paid&utm_campaign=ai-agents`
- **Images to upload:** `assets/ads/ai-agents-square.png` (1200x1200) and `assets/ads/ai-agents-wide.png` (1200x675). Page share image: `assets/og-ai-agents.png`.

| Headline | Characters |
|---|---|
| AI agents for WhatsApp | 22 |
| Let AI work your WhatsApp | 25 |
| AI that calls every new lead | 28 |
| AI agents for chat and calls | 28 |

| Description | Characters |
|---|---|
| Prices offers, negotiates and books. See it live. | 49 |
| Live on a client's WhatsApp. Book a scope call. | 47 |
| Calls new leads in English or Hindi, fills the CRM. | 51 |
| Custom AI agents on your rules. 30-min scope call. | 50 |

**Context hints:** automate WhatsApp orders or supplier quotes; AI agent for WhatsApp Business; AI voice agent to call and qualify leads; Hindi or Hinglish voice bot for sales; automate purchase negotiation with traders; custom AI agent development.

## Ad group: ai-automation

- **Landing URL:** `https://vero.co.in/ai-automation/?utm_source=chatgpt-ads&utm_medium=paid&utm_campaign=ai-automation`
- **Images to upload:** `assets/ads/ai-automation-square.png` (1200x1200) and `assets/ads/ai-automation-wide.png` (1200x675). Page share image: `assets/og-ai-automation.png`.

| Headline | Characters |
|---|---|
| Automate the busywork | 21 |
| Custom AI on your data | 22 |
| AI automation, built for you | 28 |
| Track Blinkit every 10 min | 26 |

| Description | Characters |
|---|---|
| Hand repetitive work to AI. Book a 30-min call. | 47 |
| Tracking, reports and orders that run themselves. | 49 |
| Built on your own data and tools, kept running. | 47 |
| A free week of Blinkit tracking for your brand. | 47 |

**Context hints:** automate manual data entry or reports; AI automation for a small or mid-size business; custom AI development company; track product rank and ads on Blinkit, Zepto or Instamart; automate Excel and WhatsApp workflows; AI for operations teams.

## Measuring

- The landing URLs carry `utm_source=chatgpt-ads`, kept apart from ChatGPT's unpaid links (`utm_source=chatgpt.com`). GA shows them
  under source / medium `chatgpt-ads / paid`, and `contact_click` (once marked a key event) counts the enquiries.
- OpenAI's Measurement Pixel is not installed. It sets two cookies (30 and 365 days) and assumes consent unless told otherwise, so
  it would be wired into `consent.js` (consent off in Europe until allowed) and named on `/privacy/`. Add it only once ads run.

## Remaking the images

`python -X utf8 tools/ads/make_ad_images.py` renders all six images from HTML in the site's own style (needs Google Chrome).
