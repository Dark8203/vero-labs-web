# Purchase agent showcase: build plan

> Executed inline by Claude (Vishal: no subagents unless asked), phase by phase, with checks after
> each. One commit for the whole item at the end; no push.

**Goal:** rebuild the purchase agent case study around the buying process, visibility and per-trader memory.

**Architecture:** the page stays one static HTML file with its inline style and script. The
replay's scenario data gains a `stage` per step, which drives a new process strip and Today bar.
The memory panel, memory exhibit and dashboard are static HTML filled by the same script.

**Tech stack:** HTML, CSS, vanilla JS. Node 24 for `node --check`; Python for file checks.

**Spec:** `docs/superpowers/specs/2026-12-02-purchase-agent-showcase-design.md`

## Global constraints

- Field Report visuals; the three fonts; no gradients, shadows or dark sections; work.css colours.
- `/work/` keeps its looser copy rules. The home case follows main-site rules. No em dashes, emoji or "!" in copy.
- The client is never named. Nothing from the agent repo's real data; only invented look-alikes.
- Dummy panels are tagged "Dummy data"; real figures are tagged "Measured".
- Every chat line has both `L(hi, en)` versions. Recording mode (`#video`) keeps working.
- 360 / 768 / 1280 with no sideways scroll; keyboard reachable; reduced motion honoured.

## Review focus

1. At 360 px the strip, the Today bar and the chat/record pair must not scroll sideways.
2. With reduced motion, counters and the strip change without animating, and nothing is hidden.
3. Switching language mid-replay resets cleanly, and new steps show the right language.
4. Recording mode plays every scenario, the new one included, with no script error.
5. Strip stages work by keyboard (Tab, Enter) and the live region announces only the step note.

## Checks run after every phase

- `node --check` on the page's extracted inline script: no syntax error.
- The copy scan on changed lines: no em dash, "!" or emoji, and no client name (the agent repo's name and company).
- A step-data scan (from Phase 2): every scenario step has a `stage`, and every stage is one of the seven keys or `sales`.

## Phase 1: copy and accuracy (case page, /work/ card, llms.txt)

**Files:** `work/whatsapp-purchase-agent/index.html` (head meta, `.head`, `.facts`, `sec` blocks),
`work/index.html` (card A), `llms.txt`.
- H1, lede and meta description reframed to procurement handled end to end.
- Facts: Status chip "Live on the client's WhatsApp".
- New sections: "Measured" (the four real figures from the spec), "Where it fits your business"
  (ending with the selling line, verbatim from the spec).
- "What we built" rewritten around the stages, with memory and "the AI reads, code decides prices".
- Control table: hand-reply pause "3 hours after the buyer's last message".
- "How it went": live now; "next: specs on the web" dropped. "What we learned": the reply-speed
  wording from the spec.
- `/work/` card A: chip "Live", description reframed. `llms.txt`: the WhatsApp line reframed.

## Phase 2: the process strip, the Today bar, memory in the replay

**Files:** the case page's inline style and script, plus its exhibit markup.
- `STAGES = ["req","offer","priced","negotiated","approved","erp","tracked"]` with labels
  Requirements, Offers, Priced, Negotiated, Approved, ERP, Tracked. Each step gets
  `stage: <key>`; the Distributor order's steps get `stage: "sales"`.
- `drawStrip(stageKey)` marks done, current and to come, and dims stages the scenario never reaches;
  in `sales` it shows "Sales example: same engine, different steps".
- Clicking a stage calls `jumpTo(stageKey)`: reset, then apply steps up to the first step of that stage.
- `TODAY` base counters (offers, agent handled %, buyer stepped in, escalated); steps may carry
  `tick: {offers: 1}` and the like; `drawToday()` renders them and resets on scenario change.
- The record panel gains a tab bar, Offers | Trader memory. Steps may carry `mem: [...]` (lines
  added) and `tab: "memory" | "offers"`. Deal agreed gains: the 10:00 requirement message (req),
  "Reads what it remembers about this trader" (memory tab) before the first reply, and at the
  end a new memory line, an ERP step and a follow-up step (tracked).
- Buyer steps in: "agent paused for this trader for 3 hours after the buyer's last message".

## Phase 3: "Stock list → quote" and "First chat vs two months in"

- New scenario key `lot` with a button between Deal agreed and Unusual offer: an invented
  1,200-row Excel list → grouped into priced lines → quotation drafted → buyer approves in the
  sheet → quote sent. Stages offer → priced → approved → tracked. Both languages.
- Memory exhibit after Exhibit A: a two-way toggle (First chat | Two months in). Each shows the
  memory card and the agent's reply to the same offer, as in the spec. Dummy data tag.

## Phase 4: Exhibit B, the owner's dashboard

- Load the `dataviz` skill first. Static markup: tiles, a 7-day stacked bar SVG (agent and buyer),
  escalations by reason (each a link that selects that scenario and scrolls to Exhibit A), the team
  table, and the Measured accuracy tile. Figures consistent with `TODAY`.

## Phase 5: home case, rules and files, final checks, commit

- Home `#case-whatsapp`: summary and prose reframed, the measured figures in place of "Numbers
  once it's run long enough to mean something", and the selling line. Fig. 4 stays. Main-site rules.
- `sitemap.xml` lastmod (home, /work/, the case page) and the home "Last updated" date.
- `docs/outreach-pages.md` (dummy-data rule, history row); CLAUDE.md and AGENTS.md (local only, identical).
- The design and this plan go to `docs/superpowers/specs/` and `docs/superpowers/plans/`.
- All checks; then one commit for item 2. No push.
