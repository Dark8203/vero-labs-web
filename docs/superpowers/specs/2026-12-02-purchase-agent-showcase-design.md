# Purchase agent showcase: design

Item 2 of the 2 Dec 2026 work list. Written 2 Dec 2026. Covers `/work/whatsapp-purchase-agent/`,
the home page's WhatsApp case (`#case-whatsapp`), and the rules and files that go with them.

## Intent

A business owner who buys from many suppliers finishes this case thinking "this is meant for my
business". If they plugged it in, their procurement would run on its own, stay in order, and
they would finally see what is happening and how their team is doing. The bottleneck in their
buying goes away. The laptop agent is the proof; the owner's buying process is the story.
(Vishal, 2 Dec.) The case should be immersive: a visitor clicks through it, not just reads it.

**Update (Vishal, 2 Dec):** a buyer approved every deal only during testing. The agent now agrees routine deals
itself, inside the limits the buyers set, and only exceptions go to a buyer (a lot above its limits, an unusual
offer). The copy, the strip's "Agreed" stage and the "Deal agreed" chat follow this.

**Update (Vishal, 2 Dec):** no "Dummy data" tags anywhere: visitors know case data is illustrative. The replay
caption still says the chats are made up. The replay loads at its first step, not the finished chat.

## Goals

- Show the whole buying process, not only a chat: requirements out, offers in, priced,
  negotiated, approved, into the ERP, tracked.
- Make visibility a selling point: what the owner sees each day about volume, the team and the agent.
- Keep and deepen the click-through replay.
- Use the real measured numbers where we have them.
- One line saying the same engine also sells: sales follow-ups, orders and customer
  coordination on WhatsApp.
- Fix what is out of date or wrong.

## Non-goals

- The real dashboard product. This page shows it on dummy data.
- SEO and AEO restructuring (item 4), Google Analytics (item 3), ad framing (item 5).
- A backend or live AI calls. The page stays static.
- New demo videos. The recording mode must keep working, but re-recording is not in scope.

## Anti-goals (a failure even if it works)

- The client named, or identifiable beyond "Listed IT hardware refurbisher, India".
- Any real chat, trader, price or file from the agent's repo. Only invented look-alikes.
- Claims the agent can't back.
- Dummy data that reads as real: every dummy panel carries the "Dummy data" tag.
- A slower or fiddlier replay, broken keyboard use, broken reduced motion, or sideways scroll at 360 px.

## Constraints

- Static HTML, CSS and JS. The page keeps `work/work.css`, `work/work.js`, its inline style
  and script, and absolute paths.
- Field Report visuals: paper `#F8F8F5`, the redline used sparingly, no gradients, shadows or
  dark sections, and the three fonts only. `work.css` adds amber, green and chat colours.
- Accessibility floor, 360 / 768 / 1280 clean, `prefers-reduced-motion` honoured, Lighthouse 90+.
- Copy: `/work/` keeps its looser rules. The home case follows the main-site rules: engineering
  numbers only, no timelines, no tool or vendor names beyond WhatsApp and file formats, no dummy
  data. No em dashes, emoji or exclamation marks on either.
- Rule change (Vishal, 2 Dec): dashboards and metrics on dummy data are allowed on `/work/`,
  tagged "Dummy data". This supersedes build guide §7's "invented metrics, fake dashboards" for
  `/work/`. Real measured numbers are labelled "Measured".
- The page detects India and shows Hindi + English chats; `?lang=en|hi` wins. Every new chat line
  needs both versions (`L(hi, en)`).
- The recording mode (`#video`, `card-screen`, `showCard`/`run`) keeps working.

## Approaches

- **A. Rework in place.** Keep the layout and replay; fix claims; add numbers, a dashboard, the
  fit section and the selling line below. Low risk; still reads as a chatbot demo first.
- **B. Process first. Picked (Vishal, 2 Dec).** A process strip across the top lights up as the
  replay plays. A running "Today" bar shows the owner's counters ticking. Then the dashboard,
  the fit section and the numbers. The owner reads "my buying is handled, and I can see it" in
  the first ten seconds. More work in the replay script.
- **C. Dashboard first.** Dropped: it leads with dummy data and buries the evidence.

## The design

### Exhibit A: the replay (process first)

```
[ Requirements → Offers → Priced → Negotiated → Approved → ERP → Tracked ]
  Today · Offers 37 · Agent handled 81% · Buyer stepped in 6 · Escalated 4 · Dummy data
┌ the chat ─────────────┐  ┌ this offer: the record ────────┐
│ ...                   │  │ (today's sheet panel, kept)    │
└───────────────────────┘  └────────────────────────────────┘
[ Deal agreed | Stock list → quote | Unusual offer | Buyer steps in | Distributor order ]
[ Play replay ] [ Next step ]
```

- **Process strip.** There are seven stages. Each replay step carries a `stage`, and the strip
  marks done, current and still to come. Clicking a stage plays the current scenario up to its
  first step there. It is keyboard reachable, with `aria-current` on the current stage. At 360 px
  it shows "Stage 3 of 7 · Priced" with the full strip scrollable.
- **Today bar.** A slim line of counters under the strip, on dummy data, tagged. Each
  scenario starts from the same base figures; steps that create an event tick a counter (a new
  offer, an escalation, a buyer stepping in). The figures reset when the scenario changes. With
  reduced motion, numbers change without animating.
- **Scenarios:**
  - **Deal agreed:** gains a first step, the agent's 10:00 requirement message to traders who
    deal in that model (Requirements). It ends with the deal written to the ERP (ERP) and an
    order-tracking row (Tracked).
  - **Stock list → quote (new):** a trader sends a large Excel list (invented, about 1,200 rows).
    The agent groups it into priced lines, drafts the quotation, a buyer approves it in the
    sheet, and the agent sends the quote.
  - **Unusual offer, Buyer steps in:** kept, stages added.
  - **Distributor order:** kept, still tagged Example. It backs the selling line.
- The chat, the record panel, the language toggle, the photo and the Excel and PDF attachments
  all stay as they are.

### Memory: the agent gets to know each trader (Vishal, 2 Dec)

The agent keeps a memory for each trader. It reads it before it replies to that trader or
handles them in any way, and adds to it as it goes. Over time it becomes tailored to each trader.
- **In the replay:** the record panel's tab bar switches between "Offers" and "Trader memory".
  In "Deal agreed", before its first reply, the agent opens the trader's memory (step: "Reads what
  it remembers about this trader"): writes in Hinglish, deals in Dell and Lenovo 8th gen and up,
  quotes +GST, ships from Delhi, promised more 5490s last week. The reply uses it. At the end, a new
  line is written (a promise or a term) and a follow-up is set (Tracked).
- **"First chat vs two months in"** (a small exhibit with a two-way toggle, dummy data): the same
  offer from the same trader. In the first chat, the agent asks for the terms it doesn't know.
  Two months in, its memory card is full: it greets them in their language, skips the terms it
  already knows, mentions what they promised, and sends only the requirements that fit what they
  deal in.
- **In "What we built":** one item on memory: what it remembers, that it reads it before every
  reply, and that buyers' notes feed it.

### Exhibit B: the owner's dashboard (dummy data)

- **Tiles:** messages and offers today; agent handled versus buyer share; buyer stepped in;
  escalations; median reply time; median time from first message to outcome.
- **Last 7 days:** offers per day, split agent and buyer (inline SVG bars).
- **Escalations by reason:** unknown model, outside the price band, large lot, a question for a
  person. Each reason links to the replay that shows it.
- **Team:** per buyer: approvals, chats taken over, median time to approve.
- **Accuracy:** the real measured figures, tagged "Measured" (below).
- Charts are built with the `dataviz` skill.

### Measured (real numbers)

- 200 live trader messages, labelled by hand: 92 of 92 offers found, 99% of items read right,
  98% of prices right.
- A 1,475-row stock register turned into 128 priced lines.
- Every trader message gets a record.
- Reply speed: works out each reply in under 5 seconds, then waits 30 seconds by design so a
  trader can finish sending.

### Copy on the case page

- **H1 and lede:** reframed from "an agent that handles laptop offers" to procurement handled
  end to end, with the laptop buyer as the case.
- **Facts:** Client unchanged. Built in: about 3 weeks to a live WhatsApp demo. Status: "Live on
  the client's WhatsApp". Runs on: unchanged.
- **"Where it fits your business"** (new): the shape of the job, with no invented clients. It
  fits any business that buys from many suppliers over WhatsApp: distributors restocking,
  manufacturers buying material, traders and refurbishers. It ends with the selling line: "The
  same engine works the other way round too: sales follow-ups, order taking and customer
  coordination on WhatsApp."
- **"What we built"** rewritten around the stages: requirements sent to each trader at their
  usual hour, at most once in 3 days; any format, photos included; large lists quoted as a whole;
  prices from the client's ERP or buying sheet; negotiation on a ladder below the walk-away; every
  deal approved by a buyer; deals into the ERP; memory of what each trader promised; "the AI
  reads, code decides prices"; a buyer replying from the app pauses the agent.
- **The buyer pause is 3 hours** after the buyer's last message (Vishal, 2 Dec). It was 12 hours,
  in the control table and in the "Buyer steps in" chat.
- **Kept and updated:** the control sheet, "How it went" (live now; drop "next: specs on the
  web"), "What we learned" (the reply-speed wording above), and the offer section `#start`.

### Home case (`#case-whatsapp`)

- The same story, short, under main-site rules: the procurement framing, the measured numbers
  in place of "Numbers once it's run long enough to mean something", and the selling line.
- Fig. 4 and its caption stay. The link to the case study (item 1) stays. No dashboard on home.

### Around the page

- `/work/` index, card A: status chip "Live"; description reframed to procurement.
- `llms.txt`: the WhatsApp line reframed to a procurement agent.
- `sitemap.xml`: `lastmod` for the pages that change.
- Rules: CLAUDE.md and AGENTS.md (local) and `docs/outreach-pages.md` record the dummy-data rule
  and a history row. This design goes to `docs/superpowers/specs/` in the item's commit.

## Left to the builder

- The dummy figures, kept consistent between the Today bar and the dashboard.
- Which step of each scenario carries which stage.
- CSS details within the constraints, and chart styling under the `dataviz` skill.
- New Hinglish lines follow the page's existing voice; Vishal checks them before the push.

## Calls made by Claude (for Vishal to check)

1. The record panel stays beside the chat; the owner's view is the Today bar plus Exhibit B, not a
   replacement for the record.
2. A new "Stock list → quote" scenario. Cut it if the page feels long.
3. Dummy panels keep a "Dummy data" tag, as the replay does; real numbers are tagged "Measured".
4. The dashboard stays off the home page.
5. Escalation reasons in the dashboard link into the replay.
6. Stages a scenario never reaches are dimmed and not clickable for it. For example, "Unusual
   offer" ends with the buyer and never reaches the ERP.
7. For "Distributor order", the strip dims and reads "Sales example: same engine, different
   steps", so the procurement stages don't mislabel a sales chat.
