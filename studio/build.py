"""Draws the animated pictures for the profile README. Needs fonttools."""
import json, math, random
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = Path(__file__).parent
ART = HERE.parent / "art"
FONT = {k: TTFont(HERE / "fonts" / f) for k, f in {
    "bold": "B612-Bold.ttf", "mono": "B612Mono-Regular.ttf", "monob": "B612Mono-Bold.ttf",
    "stone": "KtavIvri-Regular.ttf", "ink": "KtavIvriCursive-Regular.ttf"}.items()}
STILL = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"

THEME = {
    "dark": dict(sky0="#0b1020", sky1="#1d1a33", ink="#f4efe6", dim="#a7a3b8", star="#ffffff",
                 mars0="#d9653b", mars1="#6e2418", marsd="#a83f24", marsbar="#ff9a62",
                 earth0="#3f86d8", earth1="#12305f", earthd="#5fae8f", earthbar="#7cc4ff",
                 hot="#ffe27a", on="#ffffff", flash="#ffffff",
                 stone0="#2b2620", stone1="#1a1713", cut="#e8c88f", guide="#5b5040",
                 panel="#121a2b", chip="#24324d", line="#3a4a6b"),
    "light": dict(sky0="#f7e9da", sky1="#dfe8f3", ink="#1d1b2b", dim="#5f5b70", star="#b9a48f",
                  mars0="#e0744a", mars1="#a8432a", marsd="#c4552f", marsbar="#c9481f",
                  earth0="#4a8fdd", earth1="#1f4f91", earthd="#79c0a3", earthbar="#1f6fc2",
                  hot="#e0a100", on="#ffffff", flash="#1d1b2b",
                  stone0="#efe4cf", stone1="#dccbab", cut="#4a3417", guide="#c4b18c",
                  panel="#edf2f9", chip="#ffffff", line="#b9c6da"),
}


def f(x):
    return f"{x:.1f}".rstrip("0").rstrip(".")


def text(font, s, size, x, y, anchor="start", track=0):
    """Return one path 'd' for a line of text, so no font is needed to view it."""
    ft = FONT[font]; gs = ft.getGlyphSet(); cmap = ft.getBestCmap()
    k = size / ft["head"].unitsPerEm
    names = [cmap[ord(c)] for c in s]
    width = sum(gs[n].width * k + track for n in names) - track
    x -= {"start": 0, "middle": width / 2, "end": width}[anchor]
    pen = SVGPathPen(gs, ntos=f)
    for n in names:
        gs[n].draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        x += gs[n].width * k + track
    return pen.getCommands()


def frame(w, h, title, css, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img"><title>{title}</title>'
            f'<style>{css}{STILL}</style><clipPath id="card"><rect width="{w}" height="{h}" rx="18"/></clipPath>'
            f'<g clip-path="url(#card)">{body}</g></svg>')


def hero(c):
    samples = json.loads((HERE / "eco2.json").read_text())["samples"]
    n, dt = len(samples), 0.7
    total, step = n * dt, 100 / n
    W, H, R, CY = 1200, 520, 420, 770
    MX, EX = 260, 940
    rnd = random.Random(20)

    def level(v):                       # log scale: 400 ppm to 40,000 ppm
        return max(0.03, math.log(v / 400) / math.log(100))

    def place(cx, k, r):
        a = math.radians(-33 + 66 * k / (n - 1))
        return cx + r * math.sin(a), CY - r * math.cos(a), math.degrees(a)

    css = (f".b{{fill:var(--c);animation:b {f(total)}s linear infinite,c {f(total)}s linear infinite;transform-origin:0 0}}"
           f"@keyframes b{{0%{{transform:scaleY(0)}}{step*.35:.2f}%{{transform:scaleY(1.08)}}"
           f"{step*1.2:.2f}%{{transform:scaleY(1)}}{100-step*3.2:.2f}%{{transform:scaleY(1);opacity:1}}"
           f"{100-step*2:.2f}%,100%{{transform:scaleY(0);opacity:0}}}}"
           f"@keyframes c{{0%,{step:.2f}%{{fill:{c['flash']}}}{step*3:.2f}%,100%{{fill:var(--c)}}}}"
           f".r{{opacity:0;animation:r {f(total)}s step-end infinite}}.r.s{{opacity:1}}"
           f"@keyframes r{{0%{{opacity:1}}{step:.4f}%,100%{{opacity:0}}}}"
           f".p{{opacity:0;animation:p {f(total)}s linear infinite}}"
           f"@keyframes p{{0%{{opacity:1;transform:translateX(0)}}{step:.3f}%{{opacity:1;transform:translateX({EX-MX}px)}}"
           f"{step+.01:.3f}%,100%{{opacity:0;transform:translateX({EX-MX}px)}}}}"
           f".u{{animation:u {f(total)}s infinite}}"
           f"@keyframes u{{0%{{transform:translateY(0);animation-timing-function:cubic-bezier(.33,.67,.67,1)}}"
           f"{step/2:.3f}%{{transform:translateY(var(--h));animation-timing-function:cubic-bezier(.33,0,.67,.33)}}"
           f"{step:.3f}%,100%{{transform:translateY(0)}}}}"
           f".t{{animation:t 4s ease-in-out infinite alternate}}@keyframes t{{to{{opacity:.15}}}}")
    o = [f'<defs><linearGradient id="sky" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{c["sky0"]}"/><stop offset="1" stop-color="{c["sky1"]}"/></linearGradient>']
    for p in ("mars", "earth"):
        o.append(f'<radialGradient id="{p}" cx=".42" cy=".1" r=".75"><stop stop-color="{c[p+"0"]}"/><stop offset="1" stop-color="{c[p+"1"]}"/></radialGradient>')
    o.append(f'<clipPath id="cm"><circle cx="{MX}" cy="{CY}" r="{R}"/></clipPath><clipPath id="ce"><circle cx="{EX}" cy="{CY}" r="{R}"/></clipPath>')
    for ch in "0123456789:,":
        o.append(f'<path id="d{ord(ch)}" d="{text("monob", ch, 40, 0, 0)}"/>')
    o.append(f'</defs><rect width="{W}" height="{H}" fill="url(#sky)"/>')
    for i in range(90):
        x, y = rnd.uniform(0, W), rnd.uniform(0, 420)
        tw = f' class="t" style="animation-delay:-{rnd.uniform(0,8):.1f}s"' if i % 3 == 0 else ""
        o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{rnd.choice([.8,1,1.3,1.8])}" fill="{c["star"]}" opacity="{rnd.uniform(.3,.9):.2f}"{tw}/>')
    # planets
    o.append(f'<circle cx="{MX}" cy="{CY}" r="{R}" fill="url(#mars)"/><g clip-path="url(#cm)" fill="{c["marsd"]}" opacity=".55">')
    for x, y, r in [(95, 440, 26), (175, 395, 12), (420, 430, 20), (385, 385, 9), (60, 505, 14), (480, 500, 30), (300, 372, 7), (140, 500, 9)]:
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{f(r*.55)}"/>')
    o.append(f'</g><circle cx="{EX}" cy="{CY}" r="{R}" fill="url(#earth)"/><g clip-path="url(#ce)" fill="{c["earthd"]}" opacity=".42">'
             '<path d="M690 470c40-40 70-30 88-58s52-30 60-12-22 34-14 56-40 34-46 64H680z"/>'
             '<path d="M1010 352c30 4 66 10 90 30s60 40 70 78-40 20-58 2-50-6-60-34-54-36-42-76z"/></g>')
    # bars
    for who, cx, lag in (("mars", MX, 0), ("earth", EX, 1)):
        for k, (_, v) in enumerate(samples):
            x, y, a = place(cx, k, R - 1)
            h = level(v) * 135
            col = c["hot"] if v > 30000 else c[who + "bar"]
            o.append(f'<g transform="translate({f(x)} {f(y)}) rotate({f(a+180)})"><rect class="b" x="-3.6" width="7.2" height="{f(h)}" rx="2" style="--c:{col};animation-delay:{f((k+lag)*dt-total)}s"/></g>')
    # packets: one 10-minute sample in flight at a time
    for k, (_, v) in enumerate(samples):
        lv = level(v)
        x, y, _ = place(MX, k, R + lv * 135)
        for g in range(9):
            r = (3.5 + 8 * lv) * (1 - g * .1)
            delay = k * dt - total + g * .016
            col = c["hot"] if v > 30000 else c["marsbar"]
            o.append(f'<g class="p" style="animation-delay:{delay:.3f}s"><g class="u" style="--h:{f(178-y)}px;animation-delay:{delay:.3f}s">'
                     f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{col}" opacity="{(1-g/9)**1.6:.2f}"/></g></g>')
    # readouts
    adv = FONT["monob"].getGlyphSet()["zero"].width * 40 / FONT["monob"]["head"].unitsPerEm

    def digits(s, cx, y, scale=1.0):
        steps = [adv * (.7 if ch in ",:" else 1) for ch in s]
        w = sum(steps) * scale
        return f'<g transform="translate({f(cx-w/2)} {y}) scale({scale})">' + "".join(
            f'<use href="#d{ord(ch)}" x="{f(sum(steps[:i]) - (adv*.15 if ch in ",:" else 0))}"/>' for i, ch in enumerate(s)) + "</g>"

    peak = max(range(n), key=lambda i: samples[i][1])
    for cx, name, lag in ((MX, "MARS, LIVE", 0), (EX, "EARTH, 10 MINUTES LATER", 1)):
        o.append(f'<g fill="{c["on"]}"><path d="{text("mono", name, 14, cx, 408, "middle", 2)}"/><path opacity=".85" d="{text("mono", "ppm eCO2", 14, cx, 476, "middle", 1)}"/>')
        for k, (t, v) in enumerate(samples):
            s = " s" if k == peak - lag else ""
            o.append(f'<g class="r{s}" style="animation-delay:{f((k+lag)*dt-total)}s">{digits(f"{v:,}", cx, 454)}{digits(t, cx, 502, .42)}</g>')
        o.append("</g>")
    o.append(f'<path fill="{c["ink"]}" d="{text("bold", "Danny Dahan", 72, 600, 96, "middle", -1)}"/>')
    o.append(f'<path fill="{c["dim"]}" d="{text("mono", "Data and AI platforms, and telemetry for a simulated Mars mission", 19, 600, 134, "middle")}"/>')
    return frame(W, H, "Sensor readings leave Mars and reach Earth ten minutes later", css, "".join(o))


def letters(c):
    W, H, T = 600, 340, 16
    css = (f".s,.i{{transform-box:fill-box;transform-origin:center;animation:s {T}s ease-in-out infinite}}.i{{opacity:0;animation-name:i}}"
           "@keyframes s{0%,38%{transform:scaleX(1);opacity:1}41%{transform:scaleX(0);opacity:1}41.1%,88.9%{transform:scaleX(0);opacity:0}89%{transform:scaleX(0);opacity:1}92%,100%{transform:scaleX(1);opacity:1}}"
           "@keyframes i{0%,41%{transform:scaleX(0);opacity:0}41.1%{transform:scaleX(0);opacity:1}44%,86%{transform:scaleX(1);opacity:1}88.9%{transform:scaleX(0);opacity:1}89%,100%{transform:scaleX(0);opacity:0}}"
           f".o{{stroke-dasharray:1;stroke-dashoffset:0;opacity:0;animation:o {T}s linear infinite}}"
           "@keyframes o{0%{stroke-dashoffset:1;opacity:1}14%{stroke-dashoffset:0;opacity:1}20%,100%{stroke-dashoffset:0;opacity:0}}")
    o = [f'<defs><linearGradient id="st" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{c["stone0"]}"/><stop offset="1" stop-color="{c["stone1"]}"/></linearGradient></defs><rect width="{W}" height="{H}" fill="url(#st)"/>']
    rnd = random.Random(7)
    for _ in range(140):
        o.append(f'<circle cx="{f(rnd.uniform(0,W))}" cy="{f(rnd.uniform(0,H))}" r="{rnd.choice([.6,.9,1.4])}" fill="{c["guide"]}" opacity=".5"/>')
    rows = [8, 7, 7]
    k = 0
    for r, cnt in enumerate(rows):
        base = 104 + r * 92
        o.append(f'<path d="M36 {base+14}H564" stroke="{c["guide"]}" stroke-width="1"/>')
        for q in range(cnt):
            x = 564 - (q + .5) * 528 / cnt            # right to left
            ch = chr(0x10900 + k)
            stone, ink = text("stone", ch, 66, x, base, "middle"), text("ink", ch, 66, x, base, "middle")
            dl = f"{k*.16-T:.2f}s"
            o.append(f'<path class="s" style="animation-delay:{dl}" fill="{c["cut"]}" d="{stone}"/>'
                     f'<path class="i" style="animation-delay:{dl}" fill="{c["cut"]}" d="{ink}"/>'
                     f'<path class="o" pathLength="1" style="animation-delay:{dl}" fill="none" stroke="{c["hot"]}" stroke-width="2.5" d="{stone}"/>')
            k += 1
    return frame(W, H, "The 22 Paleo-Hebrew letters turn from carved to handwritten", css, "".join(o))


def pipeline(c):
    W, H = 600, 340
    places = ["Habitat 1", "Habitat 2", "Airlock", "Outside"]
    cols = [c["marsbar"], c["hot"], c["earthd"], c["earthbar"]]
    css = (".w{animation:w 2.4s linear infinite}@keyframes w{from{stroke-dashoffset:44}to{stroke-dashoffset:0}}"
           ".l{animation:l 2.4s ease-in-out infinite}@keyframes l{0%,30%,100%{opacity:.25}10%{opacity:1}}"
           ".g{transform-box:fill-box;transform-origin:bottom;animation:g 4.8s ease-in-out infinite alternate}@keyframes g{from{transform:scaleY(.25)}to{transform:scaleY(1)}}")
    o = [f'<rect width="{W}" height="{H}" fill="{c["panel"]}"/>']
    for i, (p, col) in enumerate(zip(places, cols)):
        y = 58 + i * 68
        path = f"M146 {y}C220 {y} 210 {152+i*8} 280 {152+i*8}"
        out = f"M348 {152+i*8}C400 {152+i*8} 400 {152+i*8} 440 {152+i*8}"
        for d in (path, out):
            o.append(f'<path d="{d}" fill="none" stroke="{c["line"]}" stroke-width="2"/>'
                     f'<path class="w" style="animation-delay:-{i*.5}s" d="{d}" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round" stroke-dasharray="0.1 21.9"/>')
        o.append(f'<rect x="28" y="{y-21}" width="118" height="42" rx="7" fill="{c["chip"]}" stroke="{c["line"]}"/>'
                 f'<circle class="l" style="animation-delay:-{i*.6}s" cx="46" cy="{y}" r="5" fill="{col}"/>'
                 f'<path fill="{c["ink"]}" d="{text("mono", p, 12.5, 59, y+4.5)}"/>')
    o.append(f'<rect x="280" y="126" width="68" height="76" rx="9" fill="{c["chip"]}" stroke="{c["line"]}" stroke-width="2"/>'
             f'<path fill="{c["ink"]}" d="{text("monob", "MQTT", 15, 314, 169, "middle")}"/>'
             f'<rect x="440" y="96" width="132" height="136" rx="9" fill="{c["chip"]}" stroke="{c["line"]}" stroke-width="2"/>')
    hs = [44, 70, 38, 92, 60, 82, 50, 74]
    for i, h in enumerate(hs):
        o.append(f'<rect class="g" style="animation-delay:-{(i*1.7)%9.6:.1f}s" x="{456+i*13}" y="{218-h}" width="9" height="{h}" rx="2" fill="{cols[i%4]}"/>')
    for x, s in ((314, "base station"), (506, "dashboard")):
        o.append(f'<path fill="{c["dim"]}" d="{text("mono", s, 12.5, x, 256, "middle")}"/>')
    return frame(W, H, "Four sensor nodes feed one base station and a dashboard", css, "".join(o))


ART.mkdir(exist_ok=True)
for name, draw in (("hero", hero), ("letters", letters), ("pipeline", pipeline)):
    for theme, colours in THEME.items():
        (ART / f"{name}-{theme}.svg").write_text(draw(colours))
