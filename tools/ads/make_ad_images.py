"""Render the ChatGPT ad images and page share images from HTML, in the site's own visual language.

Usage (Windows): python -X utf8 tools/ads/make_ad_images.py [--out DIR]
Needs Google Chrome. The chart and the voice lanes are drawn from real data:
- ai-automation: Vero Labs' Blinkit sweets tracker over Diwali week 2026 (own crawl of public search
  results, the same figures as the "Diwali on Blinkit" carousel): share of sponsored slots with no ad, by hour.
- ai-agents: the first 45 seconds of the unedited study-abroad call on /work/real-estate-lead-qualification/,
  read from that page's call-data block (voice envelope at 10 readings a second, and who spoke when). The WhatsApp
  lines are quoted from the purchase agent case's example chat (made up, as that page says) and labelled as an example.
Writes HTML sources to tools/ads/build/ and PNGs to assets/ads/ and assets/ (or everything to --out).
Sizes: square 1200x1200 and wide 1200x675 for ChatGPT Ads Manager; og 1200x630 for page share images.
"""
import argparse, json, os, re, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ap = argparse.ArgumentParser()
ap.add_argument("--out", help="write everything to this folder instead, for trying out changes")
args = ap.parse_args()
BUILD = os.path.join(args.out, "build") if args.out else os.path.join(ROOT, "tools", "ads", "build")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
os.makedirs(BUILD, exist_ok=True)

INK, INK2, INK3, FAINT = "#171715", "#55554F", "#6F6F69", "#E7E6DF"
RED, AMBER = "#C8371E", "#D19B3E"
MONO, SANS = "'IBM Plex Mono', monospace", "'Instrument Sans', Arial, sans-serif"

# Blinkit sweets searches, Diwali week 2026: share of sponsored slots (positions 1, 5, 9 ... 29) that
# appeared in results with no ad in them, per hour from 9:00 to 21:50 IST.
EMPTY = {
    "fri": [3.4, 3.3, 3.5, 4.4, 5.4, 5.8, 5.1, 4.5, 4.7, 6.4, 9.5, 10.1, 17.1],
    "diwali": [8.0, 9.3, 14.7, 15.5, 19.1, 19.7, 18.1, 22.7, 24.5, 28.5, 30.1, 31.5, 35.1],
}

page = open(os.path.join(ROOT, "work", "real-estate-lead-qualification", "index.html"), encoding="utf-8").read()
CALL = json.loads(re.search(r'<script[^>]*id="call-data"[^>]*>(.*?)</script>', page, re.S).group(1))


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def empty_chart(w, h, f):
    """Line chart: Diwali against the Friday before. f holds font sizes and stroke weights."""
    left, right, top, bottom = f["ylab"], f["endw"], f["tick"], f["tick"] + 22
    pw, ph = w - left - right, h - top - bottom
    X = lambda i: left + pw * i / 12
    Y = lambda v: top + ph * (1 - v / 40)
    o = ['<svg width="%d" height="%d" viewBox="0 0 %d %d" aria-hidden="true">' % (w, h, w, h)]
    for v in (0, 10, 20, 30, 40):
        o.append('<line x1="%d" x2="%.1f" y1="%.1f" y2="%.1f" stroke="%s" stroke-width="1"/>' % (left, left + pw, Y(v), Y(v), INK3 if v == 0 else FAINT))
        o.append('<text x="%d" y="%.1f" text-anchor="end" dominant-baseline="middle" font-family="%s" font-size="%d" fill="%s">%d%%</text>'
                 % (left - 14, Y(v), MONO, f["tick"], INK3, v))
    for i, lab in ((0, "9am"), (3, "12pm"), (6, "3pm"), (9, "6pm"), (12, "9pm")):
        o.append('<text x="%.1f" y="%d" text-anchor="middle" font-family="%s" font-size="%d" fill="%s">%s</text>'
                 % (X(i), h - 4, MONO, f["tick"], INK3, lab))
    pts = lambda k: " ".join("%.1f,%.1f" % (X(i), Y(v)) for i, v in enumerate(EMPTY[k]))
    o.append('<polyline fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round" points="%s"/>' % (INK3, f["thin"], pts("fri")))
    o.append('<polyline fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round" points="%s"/>' % (RED, f["thick"], pts("diwali")))
    ex = X(12)
    o.append('<circle cx="%.1f" cy="%.1f" r="%s" fill="%s"/>' % (ex, Y(35.1), f["dot"], RED))
    for v, num, lab, col, weight in ((35.1, "35%", "Diwali", RED, 500), (17.1, "17%", "Friday", INK2, 500)):
        o.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="%d" font-weight="%d" fill="%s">%s</text>'
                 % (ex + f["dot"] + 14, Y(v) + f["endnum"] * 0.34, MONO, f["endnum"], weight, col, num))
        o.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="%d" fill="%s">%s</text>'
                 % (ex + f["dot"] + 14, Y(v) + f["endnum"] * 0.34 + f["endlab"] + 8, SANS, f["endlab"], col, lab))
    o.append("</svg>")
    return "".join(o)


def call_svg(w, h, f, t1=45, head=4.6):
    """One lane per voice, like a voice note: a lane moves only while its speaker talks, and rests as a
    dotted line while the other side speaks. Bars are 0.2 s wide; the red line is the playhead."""
    env, turns = CALL["env10"], CALL["turns"]
    left, bottom = f["lanelab"], f["tick"] + 22
    pw = w - left
    lane = (h - bottom) / 2
    bins = t1 * 5
    step = pw / bins
    bw = max(2.0, step * 0.6)
    mid = {"a": lane / 2, "c": lane * 1.5}
    col = {"a": INK, "c": AMBER}

    def who(t):
        for tr in turns:
            if tr["a"] - 0.1 <= t <= tr["b"] + 0.1:
                return tr["s"]
        return ""

    o = ['<svg width="%d" height="%d" viewBox="0 0 %d %d" aria-hidden="true">' % (w, h, w, h)]
    o.append('<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke="%s" stroke-width="1"/>' % (left, w, lane, lane, FAINT))
    for b in range(bins):
        v = max(int(env[2 * b]), int(env[2 * b + 1]))
        s = who((b + 0.5) * 0.2)
        x = left + b * step + (step - bw) / 2
        for k in ("a", "c"):
            if s == k and v:
                bh = max(bw, v / 9 * (lane - 14))
                o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" rx="%.2f" fill="%s"/>' % (x, mid[k] - bh / 2, bw, bh, bw / 2, col[k]))
            else:
                o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" rx="%.2f" fill="#CFCEC6"/>' % (x, mid[k] - bw / 2, bw, bw, bw / 2))
    for k, lab, c in (("a", "Agent", INK), ("c", "Caller", "#9A6B1E")):
        o.append('<text x="0" y="%.1f" dominant-baseline="middle" font-family="%s" font-size="%d" font-weight="500" letter-spacing="1.5" fill="%s">%s</text>'
                 % (mid[k], MONO, f["tick"], c, lab.upper()))
    hx = left + head * 5 * step
    o.append('<line x1="%.1f" x2="%.1f" y1="2" y2="%.1f" stroke="%s" stroke-width="2"/>' % (hx, hx, 2 * lane - 2, RED))
    for sec in range(0, t1 + 1, 10):
        x = left + sec * 5 * step
        anchor = "start" if sec == 0 else "middle"
        o.append('<text x="%.1f" y="%d" text-anchor="%s" font-family="%s" font-size="%d" fill="%s">0:%02d</text>'
                 % (x, h - 4, anchor, MONO, f["tick"], INK3, sec))
    o.append("</svg>")
    return "".join(o)


FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500'
         '&family=Instrument+Sans:wght@400;500;600&family=Newsreader:opsz,wght@6..72,400;6..72,500&display=swap">')
CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { width: %(w)dpx; height: %(h)dpx; overflow: hidden; background: #F8F8F5; color: #171715; }
body { font-family: 'Instrument Sans', Arial, sans-serif; padding: %(pad)dpx; display: grid; %(grid)s }
.top { display: flex; justify-content: space-between; align-items: baseline; padding-bottom: %(toppad)dpx; border-bottom: 2px solid #171715;
       font: 500 %(mono)dpx/1 'IBM Plex Mono', monospace; letter-spacing: .14em; text-transform: uppercase; color: #55554F; }
.top .k { color: #C8371E; }
h1 { font: 500 %(h1)dpx/1.05 'Newsreader', Georgia, serif; letter-spacing: -.018em; text-wrap: balance; }
h1 em { font-style: normal; color: #C8371E; white-space: nowrap; }
.sub { margin-top: %(subgap)dpx; font: 400 %(sub)dpx/1.3 'Instrument Sans', Arial, sans-serif; color: #55554F; text-wrap: balance; }
.cap { display: flex; justify-content: space-between; align-items: baseline; gap: 16px; padding-bottom: %(capgap)dpx;
       font: 500 %(tiny)dpx/1.2 'IBM Plex Mono', monospace; letter-spacing: .1em; text-transform: uppercase; color: #55554F; }
.cap .tag { color: #2E6B3A; }
.cap .dot { display: inline-block; width: .62em; height: .62em; border-radius: 50%%; background: #2E6B3A; margin-right: .6em; }
.fig { min-height: 0; display: flex; flex-direction: column; }
.stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; padding-top: %(statpad)dpx; border-top: 1px solid #171715; }
.stats b { display: block; font: 500 %(statnum)dpx/1 'IBM Plex Mono', monospace; letter-spacing: -.01em; }
.stats span { display: block; margin-top: 10px; font: 400 %(statlab)dpx/1.2 'Instrument Sans', Arial, sans-serif; color: #55554F; }
.say { display: grid; grid-template-columns: auto auto 1fr; column-gap: 18px; row-gap: %(sayrow)dpx; align-items: baseline;
       margin-top: %(saygap)dpx; padding-top: %(saygap)dpx; border-top: 1px solid #E7E6DF; }
.say .t { font: 400 %(tiny)dpx/1 'IBM Plex Mono', monospace; color: #6F6F69; }
.say .s { font: 500 %(tiny)dpx/1 'IBM Plex Mono', monospace; letter-spacing: .1em; text-transform: uppercase; color: #171715; }
.say .s.c { color: #9A6B1E; }
.say q { font: 400 %(say)dpx/1.3 'Instrument Sans', Arial, sans-serif; quotes: none; }
.wa { display: grid; gap: %(bubgap)dpx; }
.bub { max-width: 86%%; padding: %(bubpad)s; font: 400 %(bub)dpx/1.3 'Instrument Sans', Arial, sans-serif; }
.bub.in { background: #EDECE6; justify-self: start; } .bub.out { background: #DDEBDF; justify-self: end; }
.bub small { display: block; font: 500 %(tiny)dpx/1 'IBM Plex Mono', monospace; letter-spacing: .08em; text-transform: uppercase; color: #55554F; margin-bottom: 7px; }
.foot { display: flex; justify-content: space-between; align-items: center; font: 500 %(mono)dpx/1 'IBM Plex Mono', monospace;
        letter-spacing: .12em; text-transform: uppercase; color: #55554F; }
.foot i { width: %(sq)dpx; height: %(sq)dpx; background: #C8371E; display: inline-block; margin-left: 14px; vertical-align: -3px; }
.col { display: flex; flex-direction: column; min-height: 0; }
"""

# Font sizes and spacing per canvas. Square images are shown small in a chat, so the text stays large.
SIZES = {
    "square": dict(w=1200, h=1200, pad=76, mono=22, toppad=22, h1=84, sub=31, subgap=16, tiny=18, capgap=18, statpad=26,
                   statnum=46, statlab=22, say=26, sayrow=14, saygap=20, bub=23, bubpad="12px 16px", bubgap=10, sq=20),
    "wide": dict(w=1200, h=675, pad=52, mono=17, toppad=16, h1=58, sub=22, subgap=12, tiny=14, capgap=14, statpad=18,
                 statnum=30, statlab=16, say=19, sayrow=10, saygap=14, bub=18, bubpad="10px 14px", bubgap=8, sq=16),
    "og": dict(w=1200, h=630, pad=48, mono=16, toppad=15, h1=55, sub=21, subgap=10, tiny=13, capgap=12, statpad=16,
               statnum=28, statlab=15, say=18, sayrow=9, saygap=12, bub=17, bubpad="9px 13px", bubgap=7, sq=15),
}
CHART_F = {
    "square": dict(ylab=64, endw=118, tick=19, thin=3, thick=5, dot=7, endnum=30, endlab=21),
    "wide": dict(ylab=50, endw=92, tick=14, thin=2.2, thick=4, dot=5.5, endnum=23, endlab=16),
    "og": dict(ylab=48, endw=88, tick=13, thin=2.2, thick=3.8, dot=5, endnum=22, endlab=15),
}
CALL_F = {"square": dict(lanelab=104, tick=17), "wide": dict(lanelab=82, tick=13), "og": dict(lanelab=78, tick=12)}

TOP = '<header class="top"><span class="k">%s</span><span>Vero Labs</span></header>'
FOOT = '<footer class="foot"><span>vero.co.in</span><span>Book a 30-minute scope call<i></i></span></footer>'
SPAN = '<div style="grid-column: 1 / -1">%s</div>'

AUTO_H1 = "Our tracker checked Blinkit <em>every 10 minutes</em> through Diwali week."
AUTO_CAP = '<div class="cap"><span>Sweets ad slots left empty, by hour</span><span class="tag">Measured</span></div>'
STATS = ('<div class="stats"><div><b>6,253</b><span>searches checked, 3 to 10 Nov</span></div>'
         '<div><b>223,364</b><span>product cards read</span></div>'
         '<div><b>54,582</b><span>sponsored tiles logged</span></div></div>')
STATS2 = ('<div class="stats" style="grid-template-columns: 1fr 1fr"><div><b>6,253</b><span>searches checked, 3 to 10 Nov</span></div>'
          '<div><b>223,364</b><span>product cards read</span></div></div>')

AG_H1 = "Agents that talk, price and book."
AG_SUB = "On WhatsApp and phone calls. Live with real clients."
CALL_CAP = '<div class="cap"><span><i class="dot"></i>Recorded call, unedited</span><span>first 45 seconds</span></div>'
t0, t1 = CALL["turns"][0], CALL["turns"][1]
SAY = ('<div class="say"><span class="t">0:00</span><span class="s c">Caller</span><q>%s</q>'
       '<span class="t">0:0%d</span><span class="s">Agent</span><q>%s</q></div>') % (esc(t0["t"]), int(t1["a"]), esc(t1["t"]))
WA_CAP = '<div class="cap"><span>WhatsApp</span><span>Example chat</span></div>'
# Quoted from the example chat on /work/whatsapp-purchase-agent/ (the trader's offer, then the agent's opening price).
WA = ('<div class="wa"><div class="bub in"><small>Trader</small>bhai 40 pc dell 5490 i5 8th 8/256 available, 14500 each</div>'
      '<div class="bub out"><small>Agent</small>Thanks, got all 40 from your sheet. For this mix we can do ₹12,180 per unit for all 40.</div></div>')


def automation(size):
    s, f = SIZES[size], CHART_F[size]
    if size == "square":
        grid = "grid-template-rows: auto auto 1fr auto auto; row-gap: 40px;"
        chart = empty_chart(s["w"] - 2 * s["pad"], 430, f)
        body = TOP % "AI automation" + "<h1>%s</h1>" % AUTO_H1 + '<div class="fig">%s%s</div>' % (AUTO_CAP, chart) + STATS + FOOT
    else:
        grid = "grid-template-columns: 0.92fr 1fr; grid-template-rows: auto 1fr auto; column-gap: 44px; row-gap: %dpx;" % (26 if size == "wide" else 22)
        cw = (s["w"] - 2 * s["pad"] - 44) * 1 / 1.92
        ch = s["h"] - 2 * s["pad"] - (150 if size == "wide" else 140)
        chart = empty_chart(int(cw), int(ch), f)
        left = '<div class="col" style="justify-content: space-between"><h1>%s</h1>%s</div>' % (AUTO_H1, STATS2)
        body = SPAN % (TOP % "AI automation") + left + '<div class="fig">%s%s</div>' % (AUTO_CAP, chart) + SPAN % FOOT
    return s, grid, body


def agents(size):
    s, f = SIZES[size], CALL_F[size]
    if size == "square":
        grid = "grid-template-rows: auto auto auto auto 1fr; row-gap: 34px;"
        lanes = call_svg(s["w"] - 2 * s["pad"], 250, f)
        body = (TOP % "AI agents" + '<div><h1>%s</h1><p class="sub">%s</p></div>' % (AG_H1, AG_SUB)
                + '<div class="fig">%s%s%s</div>' % (CALL_CAP, lanes, SAY)
                + '<div class="fig">%s%s</div>' % (WA_CAP, WA) + '<div style="align-self: end">%s</div>' % FOOT)
    else:
        grid = "grid-template-columns: 0.86fr 1fr; grid-template-rows: auto 1fr auto; column-gap: 44px; row-gap: %dpx;" % (26 if size == "wide" else 22)
        cw = int((s["w"] - 2 * s["pad"] - 44) * 1 / 1.86)
        lanes = call_svg(cw, 236 if size == "wide" else 214, f)
        left = '<div class="col" style="justify-content: space-between"><div><h1>%s</h1><p class="sub">%s</p></div><div>%s%s</div></div>' % (AG_H1, AG_SUB, WA_CAP, WA)
        body = SPAN % (TOP % "AI agents") + left + '<div class="fig">%s%s%s</div>' % (CALL_CAP, lanes, SAY) + SPAN % FOOT
    return s, grid, body


CHECK = """<script>
addEventListener('load', () => setTimeout(() => {
  const W = document.documentElement.offsetWidth, H = document.documentElement.offsetHeight, bad = [];
  for (const el of document.querySelectorAll('body *')) {
    const r = el.getBoundingClientRect();
    if (!r.width || !r.height) continue;
    if (r.left < -0.5 || r.top < -0.5 || r.right > W + 0.5 || r.bottom > H + 0.5) bad.push('outside:' + el.tagName + '.' + el.className);
    if (el.scrollWidth > el.clientWidth + 1 && getComputedStyle(el).overflow !== 'visible') bad.push('clip:' + el.tagName);
  }
  const texts = [...document.querySelectorAll('body *')].filter(el => [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()));
  for (let i = 0; i < texts.length; i++) for (let j = i + 1; j < texts.length; j++) {
    const A = texts[i], B = texts[j];
    if (A.contains(B) || B.contains(A)) continue;
    const r = A.getBoundingClientRect(), q = B.getBoundingClientRect();
    if (r.left < q.right - 1 && q.left < r.right - 1 && r.top < q.bottom - 1 && q.top < r.bottom - 1)
      bad.push('overlap:' + A.textContent.trim().slice(0, 18) + ' / ' + B.textContent.trim().slice(0, 18));
  }
  document.body.dataset.check = bad.length ? bad.join(' | ') : 'ok (' + texts.length + ' text items, none overlap)';
}, 800));
</script>"""


def html(s, grid, body):
    return ('<!doctype html><html><head><meta charset="utf-8">%s<style>%s</style></head><body>%s%s</body></html>'
            % (FONTS, CSS % dict(s, grid=grid), body, CHECK))


OUT = []
for slug, fn in (("ai-agents", agents), ("ai-automation", automation)):
    for size in SIZES:
        s, grid, body = fn(size)
        src = os.path.join(BUILD, "%s-%s.html" % (slug, size))
        open(src, "w", encoding="utf-8").write(html(s, grid, body))
        if args.out:
            png = os.path.join(args.out, ("og-%s.png" % slug) if size == "og" else ("%s-%s.png" % (slug, size)))
        else:
            png = os.path.join(ROOT, "assets", "og-%s.png" % slug) if size == "og" else os.path.join(ROOT, "assets", "ads", "%s-%s.png" % (slug, size))
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--window-size=%d,%d" % (s["w"], s["h"]), "--virtual-time-budget=6000", "--screenshot=" + png,
                        "file:///" + src.replace("\\", "/")], capture_output=True)
        dom = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--window-size=%d,%d" % (s["w"], s["h"]),
                              "--virtual-time-budget=6000", "--dump-dom", "file:///" + src.replace("\\", "/")],
                             capture_output=True, text=True, encoding="utf-8").stdout
        m = re.search(r'data-check="([^"]*)"', dom)
        OUT.append((png, m.group(1) if m else "no check"))
for p, chk in OUT:
    print(os.path.basename(p), os.path.getsize(p) if os.path.exists(p) else "MISSING", "layout:", chk)
