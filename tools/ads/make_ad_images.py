"""Render the ChatGPT ad images and page share images from HTML, in the site's own visual language.

Usage (Windows): python -X utf8 tools/ads/make_ad_images.py
Needs Google Chrome. Writes HTML sources to tools/ads/build/ and PNGs to assets/ads/ and assets/.
Sizes: square 1200x1200 and wide 1200x675 for ChatGPT Ads Manager; og 1200x630 for page share images.
"""
import os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BUILD = os.path.join(ROOT, "tools", "ads", "build")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
os.makedirs(BUILD, exist_ok=True)
os.makedirs(os.path.join(ROOT, "assets", "ads"), exist_ok=True)

FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500'
         '&family=Instrument+Sans:wght@400;500;600&family=Newsreader:opsz,wght@6..72,400;6..72,500&display=swap">')
CSS = """
* { box-sizing: border-box; margin: 0; }
html, body { width: %(w)dpx; height: %(h)dpx; overflow: hidden; background: #F8F8F5; color: #171715; }
body { font-family: 'Instrument Sans', Arial, sans-serif; padding: %(pad)dpx; display: grid; gap: %(gap)dpx; %(grid)s }
.top { display: flex; justify-content: space-between; align-items: center; padding-bottom: 18px; border-bottom: 2px solid #171715;
       font: 500 %(mono)dpx/1 'IBM Plex Mono', monospace; letter-spacing: .14em; text-transform: uppercase; }
.top b { font-weight: 500; color: #C8371E; }
h1 { font: 500 %(h1)dpx/1.04 'Newsreader', Georgia, serif; letter-spacing: -.02em; }
.sub { margin-top: 18px; font: 400 %(sub)dpx/1.35 'Instrument Sans', Arial, sans-serif; color: #55554F; }
.card { border: 2px solid #171715; background: #FFFFFF; padding: %(cpad)dpx; display: grid; gap: %(cgap)dpx; align-content: start; min-height: 0; }
.foot { display: flex; justify-content: space-between; align-items: center; font: 500 %(mono)dpx/1 'IBM Plex Mono', monospace;
        letter-spacing: .12em; text-transform: uppercase; color: #55554F; }
.foot i { width: 22px; height: 22px; background: #C8371E; display: inline-block; }
.bub { max-width: 82%%; padding: 14px 18px; font: 400 %(bub)dpx/1.3 'Instrument Sans', Arial, sans-serif; }
.bub.in { background: #F1F1EC; justify-self: start; } .bub.out { background: #DDEBDF; justify-self: end; }
.bub small { display: block; font: 500 %(tiny)dpx/1 'IBM Plex Mono', monospace; letter-spacing: .08em; text-transform: uppercase; color: #A32C16; margin-bottom: 6px; }
.lanes { display: grid; gap: 10px; padding-top: 6px; border-top: 1px solid #D9D9D4; }
.lane { display: flex; align-items: center; gap: 4px; height: %(lane)dpx; border-bottom: 1px solid #ECEBE4; }
.lane i { flex: 1; min-width: 2px; background: currentColor; }
.lane.a { color: #171715; } .lane.c { color: #D19B3E; }
.lab { font: 500 %(tiny)dpx/1 'IBM Plex Mono', monospace; letter-spacing: .1em; text-transform: uppercase; color: #55554F; width: 90px; flex: none; }
.row { display: flex; align-items: center; gap: 14px; padding: 12px 0; border-top: 1px solid #D9D9D4; font: 400 %(bub)dpx/1.2 'Instrument Sans', Arial, sans-serif; }
.row:first-of-type { border-top: 0; }
.tick { width: 26px; height: 26px; border: 2px solid #2E6B3A; color: #2E6B3A; display: grid; place-items: center; font: 600 16px/1 'Instrument Sans'; flex: none; }
.row em { margin-left: auto; font: 500 %(tiny)dpx/1 'IBM Plex Mono', monospace; letter-spacing: .08em; text-transform: uppercase; font-style: normal; color: #55554F; }
svg { display: block; width: 100%%; height: auto; }
"""
SIZES = {
    "square": dict(w=1200, h=1200, pad=80, gap=44, grid="grid-template-rows: auto auto 1fr auto;", mono=22, h1=104, sub=34, cpad=34, cgap=18, bub=28, tiny=17, lane=60, bw=9),
    "wide": dict(w=1200, h=675, pad=56, gap=26, grid="grid-template-columns: 1.05fr 1fr; grid-template-rows: auto 1fr auto; column-gap: 48px;", mono=17, h1=72, sub=25, cpad=24, cgap=12, bub=21, tiny=13, lane=40, bw=6),
    "og": dict(w=1200, h=630, pad=52, gap=24, grid="grid-template-columns: 1.05fr 1fr; grid-template-rows: auto 1fr auto; column-gap: 48px;", mono=17, h1=70, sub=24, cpad=22, cgap=11, bub=20, tiny=13, lane=36, bw=6),
}
WAVE_A = [3, 6, 9, 7, 4, 0, 0, 5, 8, 10, 8, 6, 3, 0, 0, 0, 0, 0, 0, 0, 0, 4, 7, 9, 6, 3, 0, 0, 6, 9, 7, 4]
WAVE_C = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 6, 8, 5, 7, 4, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
def fine(wave):
    out = []
    for i, v in enumerate(wave):
        out += [v, max(0, v - (2 if i % 2 else 1))] if v else [0, 0]
    return out

def lane(cls, label, wave):
    wave = fine(wave)
    bars = "".join('<i style="height:%d%%"></i>' % (v * 10) for v in wave)
    return '<div class="lane %s"><span class="lab">%s</span>%s</div>' % (cls, label, bars)

BUB = ['<div class="bub in"><small>Trader</small>40 pcs Dell 5490, i5, 8/256 · 14,500 each</div>',
       '<div class="bub out"><small>Agent</small>Thanks. For this mix we can do 12,180 a unit.</div>',
       '<div class="bub in"><small>Trader</small>12,900 final</div>']
LANES = '<div class="lanes">' + lane("a", "Agent", WAVE_A) + lane("c", "Caller", WAVE_C) + '</div>'
AGENTS_VIS = '<div class="card">' + "".join(BUB) + LANES + '</div>'
AGENTS_VIS_W = '<div class="card">' + BUB[0] + BUB[1] + LANES + '</div>'
CHART = ('<svg viewBox="0 0 400 150" aria-hidden="true">'
         '<line x1="0" x2="400" y1="40" y2="40" stroke="#C8371E" stroke-width="2" stroke-dasharray="6 6"/>'
         '<polyline fill="none" stroke="#171715" stroke-width="3" points="0,110 40,90 80,60 120,35 160,30 200,50 240,95 280,70 320,38 360,32 400,28"/>'
         '<circle cx="240" cy="95" r="7" fill="#C8371E"/></svg>')
ROWS = ['<div class="row"><span class="tick">&#10003;</span>Rank and ad slots checked<em>every 10 min</em></div>',
        '<div class="row"><span class="tick">&#10003;</span>Alert sent when a product slips<em>12:40</em></div>',
        '<div class="row"><span class="tick">&#10003;</span>Report in the team sheet<em>09:00</em></div>']
AUTO_VIS = '<div class="card">' + CHART + "".join(ROWS) + '</div>'
AUTO_VIS_W = '<div class="card">' + CHART + ROWS[0] + ROWS[1] + '</div>'
PAGES = {
    "ai-agents": dict(kicker="AI agents", h1="Agents that talk, price and book.",
                      sub="On WhatsApp and phone calls, on your rules. Live with real clients.", vis=AGENTS_VIS, vis_w=AGENTS_VIS_W),
    "ai-automation": dict(kicker="AI automation", h1="Your team's busywork, done by AI.",
                          sub="Tracking, reports and orders, on your own data. Running daily.", vis=AUTO_VIS, vis_w=AUTO_VIS_W),
}

def page(slug, size):
    p, s = PAGES[slug], SIZES[size]
    top = '<div class="top"><span>Vero Labs</span><b>%s</b></div>' % p["kicker"]
    text = '<div><h1>%s</h1><p class="sub">%s</p></div>' % (p["h1"], p["sub"])
    foot = '<div class="foot"><span>vero.co.in</span><span>Book a 30-minute scope call <i></i></span></div>'
    if size == "square":
        body = top + text + p["vis"] + foot
    else:
        body = ('<div style="grid-column:1 / -1">' + top + '</div>' + text + p["vis_w"]
                + '<div style="grid-column:1 / -1">' + foot + '</div>')
    return '<!doctype html><html><head><meta charset="utf-8">%s<style>%s</style></head><body>%s</body></html>' % (FONTS, CSS % s, body)

OUT = []
for slug in PAGES:
    for size in SIZES:
        src = os.path.join(BUILD, "%s-%s.html" % (slug, size))
        open(src, "w", encoding="utf-8").write(page(slug, size))
        png = os.path.join(ROOT, "assets", "og-%s.png" % slug) if size == "og" else os.path.join(ROOT, "assets", "ads", "%s-%s.png" % (slug, size))
        s = SIZES[size]
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--window-size=%d,%d" % (s["w"], s["h"]), "--virtual-time-budget=6000", "--screenshot=" + png,
                        "file:///" + src.replace("\\", "/")], capture_output=True)
        OUT.append(png)
for p in OUT:
    print(os.path.relpath(p, ROOT), os.path.getsize(p) if os.path.exists(p) else "MISSING")
