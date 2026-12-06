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

Book a 30-minute scope call, or write to Vishal (Vishal, 3 Dec 2026). Since 6 Dec 2026 (Vishal) WhatsApp is the main button and
"Book a 30-min call" the second, under the headline, in the free-offer box (WhatsApp only), at the end, and in a bar that stays at
the bottom of phones. There is no booking calendar; the call button opens a pre-filled email. Swap in a calendar link if one is made.

Each landing page opens with the same evidence as its ad image: `/ai-automation/` the Diwali chart, `/ai-agents/` the recorded
call (it plays on tap) with a WhatsApp chat tab. Ads tagged `utm_content=ag1` or `ag2` open the chat tab first, on the understanding that those are
the two WhatsApp ads (Vishal, 6 Dec 2026). Every other visit opens on the call. If the ad numbering changes, change the two
codes in the small script at the end of the exhibit in `ai-agents/index.html`.

### Ad codes, as set up in Ads Manager

Each ad keeps the clean destination URL (`https://vero.co.in/ai-agents/` or `https://vero.co.in/ai-automation/`) and carries
its tags in the ad's Tracking parameters field. ag3 and ag4 were rewritten after a policy rejection on 3 Dec; their codes stay.

| Ad | Tracking parameters | Opens on |
|---|---|---|
| ag1 · AI agents for WhatsApp | `utm_source=chatgpt-ads&utm_medium=paid&utm_campaign=ai-agents&utm_content=ag1` | WhatsApp chat tab |
| ag2 · Let AI work your WhatsApp | `utm_source=chatgpt-ads&utm_medium=paid&utm_campaign=ai-agents&utm_content=ag2` | WhatsApp chat tab |
| ag3 · AI agents for chat and calls | `utm_source=chatgpt-ads&utm_medium=paid&utm_campaign=ai-agents&utm_content=ag3` | Phone call tab |
| ag4 · AI that calls every new lead | `utm_source=chatgpt-ads&utm_medium=paid&utm_campaign=ai-agents&utm_content=ag4` | Phone call tab |
| au1 · Track Blinkit every 10 min | `utm_source=chatgpt-ads&utm_medium=paid&utm_campaign=ai-automation&utm_content=au1` | Diwali chart |
| au2 · Automate the busywork | `utm_source=chatgpt-ads&utm_medium=paid&utm_campaign=ai-automation&utm_content=au2` | Diwali chart |
| au3 · Custom AI on your data | `utm_source=chatgpt-ads&utm_medium=paid&utm_campaign=ai-automation&utm_content=au3` | Diwali chart |
| au4 · AI automation, built for you | `utm_source=chatgpt-ads&utm_medium=paid&utm_campaign=ai-automation&utm_content=au4` | Diwali chart |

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
Add `--out <folder>` to render drafts somewhere else first. The script prints a layout check for each image (nothing
outside the frame, no text overlapping).

Redesigned 3 Dec 2026, after the first set's made-up chart and voice bars were rejected:
- **AI automation:** real data only. Our Diwali-week Blinkit sweets tracker, drawn like the "Diwali on Blinkit" carousel.
  The chart is the share of sponsored slots left empty each hour, Diwali against the Friday before (35% and 17% by 9 PM),
  with the totals 6,253 searches, 223,364 product cards and 54,582 sponsored tiles. The hourly figures sit in the script.
  `/ai-automation/` states the same figures, so the ad's claims match its landing page.
- **AI agents:** the first 45 seconds of the recorded, unedited study-abroad call (one of our team plays the student),
  read from the phone case page's `call-data` block and drawn as two voice-note lanes, agent and caller, with the call's
  first two lines. The WhatsApp exchange is quoted word for word from the purchase agent case's example chat, which is
  made up, and the image labels it "Example chat". The image shows an incoming call, so it suits the WhatsApp and
  "chat and calls" headlines better than "AI that calls every new lead".

The automation image names Blinkit. OpenAI's ad policies say advertisers may use only intellectual property they own or
are authorized to use and must not suggest an affiliation. The image names it as a fact, with no logo. If review objects,
change `AUTO_H1` to say "a quick-commerce app" and render again.
