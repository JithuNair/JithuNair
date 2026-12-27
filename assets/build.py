"""Builds the profile artwork. Run: python build.py <folder of simple-icons SVGs>
Text is converted to outlines because GitHub blocks web fonts inside images."""
import math, re, sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONTS = Path("C:/Windows/Fonts")
ICONS = Path(sys.argv[1])
OUT = Path(__file__).parent
BOLD = instantiateVariableFont(TTFont(FONTS / "bahnschrift.ttf"), {"wght": 700, "wdth": 100})
BODY = instantiateVariableFont(TTFont(FONTS / "bahnschrift.ttf"), {"wght": 400, "wdth": 100})
HAND = TTFont(FONTS / "segoeprb.ttf")


def text(s, x, y, size, font, fill, anchor="start", extra=""):
    glyphs, cmap = font.getGlyphSet(), font.getBestCmap()
    k = size / font["head"].unitsPerEm
    names = [cmap[ord(c)] for c in s]
    width = sum(glyphs[n].width for n in names) * k
    x -= {"start": 0, "middle": width / 2, "end": width}[anchor]
    pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for n in names:
        glyphs[n].draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        x += glyphs[n].width * k
    return f'<path fill="{fill}" d="{pen.getCommands()}" {extra}/>'


THEMES = {
    "light": dict(ink="#1f2328", soft="#59636e", wax="#d9432f", bg="#ffffff", next="#24292f", box="#f2b632", boxink="#3b2a00"),
    "dark": dict(ink="#f0f6fc", soft="#9198a1", wax="#ff7a66", bg="#0d1117", next="#e6edf3", box="#d99e1f", boxink="#241900"),
}
# label, repo creation date as a decimal year, y
POINTS = [("Lego data", 2019.30, 318), ("QR codes", 2021.84, 284), ("Media mix", 2023.27, 240),
          ("Peak Ascent", 2025.55, 160), ("Eddy", 2026.43, 104)]


def banner(t):
    px = lambda yr: 310 + (yr - 2019.3) * 88
    pts = [(px(yr), y) for _, yr, y in POINTS]
    scribble = []
    for i in range(421):
        u = i / 420
        amp = 64 * (1 - u) ** 0.8 * (0.8 + 0.2 * math.sin(i * 0.071))
        a = u * 2 * math.pi * 8.5
        scribble.append((105 + 205 * u + amp * math.cos(a) * 1.05, 318 + amp * math.sin(a + 0.35 * math.sin(i * 0.05))))
    path = lambda p: "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in p)
    dots = ""
    for i, ((name, yr, _), (x, y)) in enumerate(zip(POINTS, pts)):
        last = i == len(POINTS) - 1
        dx = {"Lego data": 52, "Peak Ascent": 24}.get(name, 8)  # keeps labels off the line
        d = f'style="animation-delay:{2.0 + i * 0.28:.2f}s"'
        dots += f'<g class="pop" {d}><circle cx="{x:.1f}" cy="{y}" r="{13 if last else 9}" fill="{t["wax"] if last else t["bg"]}" stroke="{t["wax"]}" stroke-width="5"/>'
        if last:
            dots += text(name, x + 16, y - 30, 44, BOLD, t["wax"], "end")
        else:
            dots += text(name, x + dx, y + 55, 27, BODY, t["ink"], "middle") + text(str(int(yr)), x + dx, y + 83, 22, BODY, t["soft"], "middle")
        dots += "</g>"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 450" role="img" aria-label="Jithu Nair. Former child, now data scientist.">
<style>
.draw{{stroke-dasharray:1;animation:draw 1.5s cubic-bezier(.4,0,.5,1) both}}
.line{{animation-duration:1.3s;animation-delay:1.45s;animation-timing-function:cubic-bezier(.2,.6,.3,1)}}
.pop{{animation:pop .35s ease-out both}}
@keyframes draw{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}
@keyframes pop{{from{{opacity:0}}to{{opacity:1}}}}
@media (prefers-reduced-motion:reduce){{.draw,.pop{{animation:none}}}}
</style>
<filter id="wax" x="-10%" y="-20%" width="120%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="7" result="r"/><feColorMatrix in="n" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -7 4.7"/><feComposite in="r" operator="in"/></filter>
{text("Jithu Nair", 34, 132, 132, BOLD, t["ink"])}
<g fill="none" stroke="{t["wax"]}" stroke-linecap="round" stroke-linejoin="round">
<path class="draw" pathLength="1" stroke-width="9" filter="url(#wax)" d="{path(scribble)}"/>
<path class="draw line" pathLength="1" stroke-width="6" d="{path([scribble[-1]] + pts[1:])}"/>
</g>
{dots}
{text("former child", 34, 430, 36, HAND, t["wax"])}
{text("data scientist", 966, 428, 36, BOLD, t["ink"], "end")}
</svg>'''


# label, icon, wax colour (None = theme), label colour, height
CRAYONS = [("Python", "python", "#3776ab", "#fff", 292), ("Blender", "blender", "#f5a02a", "#331c00", 280), ("Flutter", "flutter", "#54c5f8", "#062b3d", 268),
           ("Dart", "dart", "#0b6fae", "#fff", 246), ("TypeScript", "typescript", "#2f6fbe", "#fff", 300),
           ("Next.js", "nextdotjs", None, None, 262), ("Unreal", "unrealengine", "#6b4fc8", "#fff", 254),
           ("Supabase", "supabase", "#3ecf8e", "#05301d", 286), ("Jupyter", "jupyter", "#f37626", "#331300", 272)]


def crayons(t):
    out, w, base = "", 90, 330
    for i, (label, icon, col, ink, h) in enumerate(CRAYONS):
        col, ink = col or t["next"], ink or t["bg"]
        x, top = 36 + i * (928 - w) / (len(CRAYONS) - 1), base - h
        c = x + w / 2
        d = re.search(r'<path d="([^"]+)"', (ICONS / f"{icon}.svg").read_text()).group(1)
        out += f'''<g><path fill="{col}" d="M{c-15:.1f} {top+6}Q{c:.1f} {top-6} {c+15:.1f} {top+6}L{x+w-10:.1f} {top+52}H{x+10:.1f}Z"/>
<rect x="{x:.1f}" y="{top+48}" width="{w}" height="{base-top}" rx="5" fill="{col}"/>
<path d="M{x:.1f} {top+62}h{w}M{x:.1f} {top+70}h{w}" stroke="{ink}" stroke-opacity=".55" stroke-width="3"/>
<path fill="{ink}" transform="translate({c-19:.1f} {top+82}) scale(1.58)" d="{d}"/>
<g transform="translate({c+12:.1f} {base+34}) rotate(-90)">{text(label, 0, 0, 35, BOLD, ink)}</g></g>
'''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 440" role="img" aria-label="A box of crayons labelled Python, Blender, Flutter, Dart, TypeScript, Next.js, Unreal Engine, Supabase and Jupyter">
{out}<path fill="{t["box"]}" d="M14 372H986V428Q986 440 974 440H26Q14 440 14 428Z"/>
{text("tech I use", 500, 418, 38, HAND, t["boxink"], "middle")}
</svg>'''


for name, t in THEMES.items():
    (OUT / f"banner-{name}.svg").write_text(banner(t), encoding="utf-8")
    (OUT / f"crayons-{name}.svg").write_text(crayons(t), encoding="utf-8")
