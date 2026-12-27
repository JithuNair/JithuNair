import math
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONTS = Path("C:/Windows/Fonts")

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


CRAYONS = [("Python", "python", "#3776ab", "#fff", 292), ("Blender", "blender", "#f5a02a", "#331c00", 280), ("Flutter", "flutter", "#54c5f8", "#062b3d", 268),
           ("Dart", "dart", "#0b6fae", "#fff", 246), ("TypeScript", "typescript", "#2f6fbe", "#fff", 300),
           ("Next.js", "nextdotjs", None, None, 262), ("Unreal", "unrealengine", "#6b4fc8", "#fff", 254),
           ("Supabase", "supabase", "#3ecf8e", "#05301d", 286), ("Jupyter", "jupyter", "#f37626", "#331300", 272)]


# Simple Icons paths from the original profile artwork
ICONS = ['M14.25.18l.9.2.73.26.59.3.45.32.34.34.25.34.16.33.1.3.04.26.02.2-.01.13V8.5l-.05.63-.13.55-.21.46-.26.38-.3.31-.33.25-.35.19-.35.14-.33.1-.3.07-.26.04-.21.02H8.77l-.69.05-.59.14-.5.22-.41.27-.33.32-.27.35-.2.36-.15.37-.1.35-.07.32-.04.27-.02.21v3.06H3.17l-.21-.03-.28-.07-.32-.12-.35-.18-.36-.26-.36-.36-.35-.46-.32-.59-.28-.73-.21-.88-.14-1.05-.05-1.23.06-1.22.16-1.04.24-.87.32-.71.36-.57.4-.44.42-.33.42-.24.4-.16.36-.1.32-.05.24-.01h.16l.06.01h8.16v-.83H6.18l-.01-2.75-.02-.37.05-.34.11-.31.17-.28.25-.26.31-.23.38-.2.44-.18.51-.15.58-.12.64-.1.71-.06.77-.04.84-.02 1.27.05zm-6.3 1.98l-.23.33-.08.41.08.41.23.34.33.22.41.09.41-.09.33-.22.23-.34.08-.41-.08-.41-.23-.33-.33-.22-.41-.09-.41.09zm13.09 3.95l.28.06.32.12.35.18.36.27.36.35.35.47.32.59.28.73.21.88.14 1.04.05 1.23-.06 1.23-.16 1.04-.24.86-.32.71-.36.57-.4.45-.42.33-.42.24-.4.16-.36.09-.32.05-.24.02-.16-.01h-8.22v.82h5.84l.01 2.76.02.36-.05.34-.11.31-.17.29-.25.25-.31.24-.38.2-.44.17-.51.15-.58.13-.64.09-.71.07-.77.04-.84.01-1.27-.04-1.07-.14-.9-.2-.73-.25-.59-.3-.45-.33-.34-.34-.25-.34-.16-.33-.1-.3-.04-.25-.02-.2.01-.13v-5.34l.05-.64.13-.54.21-.46.26-.38.3-.32.33-.24.35-.2.35-.14.33-.1.3-.06.26-.04.21-.02.13-.01h5.84l.69-.05.59-.14.5-.21.41-.28.33-.32.27-.35.2-.36.15-.36.1-.35.07-.32.04-.28.02-.21V6.07h2.09l.14.01zm-6.47 14.25l-.23.33-.08.41.08.41.23.33.33.23.41.08.41-.08.33-.23.23-.33.08-.41-.08-.41-.23-.33-.33-.23-.41-.08-.41.08z', 'M12.51 13.214c.046-.8.438-1.506 1.03-2.006a3.424 3.424 0 0 1 2.212-.79c.85 0 1.631.3 2.211.79.592.5.983 1.206 1.028 2.005.045.823-.285 1.586-.865 2.153a3.389 3.389 0 0 1-2.374.938 3.393 3.393 0 0 1-2.376-.938c-.58-.567-.91-1.33-.865-2.152M7.35 14.831c.006.314.106.922.256 1.398a7.372 7.372 0 0 0 1.593 2.757 8.227 8.227 0 0 0 2.787 2.001 8.947 8.947 0 0 0 3.66.76 8.964 8.964 0 0 0 3.657-.772 8.285 8.285 0 0 0 2.785-2.01 7.428 7.428 0 0 0 1.592-2.762 6.964 6.964 0 0 0 .25-3.074 7.123 7.123 0 0 0-1.016-2.779 7.764 7.764 0 0 0-1.852-2.043h.002L13.566 2.55l-.02-.015c-.492-.378-1.319-.376-1.86.002-.547.382-.609 1.015-.123 1.415l-.001.001 3.126 2.543-9.53.01h-.013c-.788.001-1.545.518-1.695 1.172-.154.665.38 1.217 1.2 1.22V8.9l4.83-.01-8.62 6.617-.034.025c-.813.622-1.075 1.658-.563 2.313.52.667 1.625.668 2.447.004L7.414 14s-.069.52-.063.831zm12.09 1.741c-.97.988-2.326 1.548-3.795 1.55-1.47.004-2.827-.552-3.797-1.538a4.51 4.51 0 0 1-1.036-1.622 4.282 4.282 0 0 1 .282-3.519 4.702 4.702 0 0 1 1.153-1.371c.942-.768 2.141-1.183 3.396-1.185 1.256-.002 2.455.41 3.398 1.175.48.391.87.854 1.152 1.367a4.28 4.28 0 0 1 .522 1.706 4.236 4.236 0 0 1-.239 1.811 4.54 4.54 0 0 1-1.035 1.626', 'M14.314 0L2.3 12 6 15.7 21.684.013h-7.357zm.014 11.072L7.857 17.53l6.47 6.47H21.7l-6.46-6.468 6.46-6.46h-7.37z', 'M4.105 4.105S9.158 1.58 11.684.316a3.079 3.079 0 0 1 1.481-.315c.766.047 1.677.788 1.677.788L24 9.948v9.789h-4.263V24H9.789l-9-9C.303 14.5 0 13.795 0 13.105c0-.319.18-.818.316-1.105l3.789-7.895zm.679.679v11.787c.002.543.021 1.024.498 1.508L10.204 23h8.533v-4.263L4.784 4.784zm12.055-.678c-.899-.896-1.809-1.78-2.74-2.643-.302-.267-.567-.468-1.07-.462-.37.014-.87.195-.87.195L6.341 4.105l10.498.001z', 'M1.125 0C.502 0 0 .502 0 1.125v21.75C0 23.498.502 24 1.125 24h21.75c.623 0 1.125-.502 1.125-1.125V1.125C24 .502 23.498 0 22.875 0zm17.363 9.75c.612 0 1.154.037 1.627.111a6.38 6.38 0 0 1 1.306.34v2.458a3.95 3.95 0 0 0-.643-.361 5.093 5.093 0 0 0-.717-.26 5.453 5.453 0 0 0-1.426-.2c-.3 0-.573.028-.819.086a2.1 2.1 0 0 0-.623.242c-.17.104-.3.229-.393.374a.888.888 0 0 0-.14.49c0 .196.053.373.156.529.104.156.252.304.443.444s.423.276.696.41c.273.135.582.274.926.416.47.197.892.407 1.266.628.374.222.695.473.963.753.268.279.472.598.614.957.142.359.214.776.214 1.253 0 .657-.125 1.21-.373 1.656a3.033 3.033 0 0 1-1.012 1.085 4.38 4.38 0 0 1-1.487.596c-.566.12-1.163.18-1.79.18a9.916 9.916 0 0 1-1.84-.164 5.544 5.544 0 0 1-1.512-.493v-2.63a5.033 5.033 0 0 0 3.237 1.2c.333 0 .624-.03.872-.09.249-.06.456-.144.623-.25.166-.108.29-.234.373-.38a1.023 1.023 0 0 0-.074-1.089 2.12 2.12 0 0 0-.537-.5 5.597 5.597 0 0 0-.807-.444 27.72 27.72 0 0 0-1.007-.436c-.918-.383-1.602-.852-2.053-1.405-.45-.553-.676-1.222-.676-2.005 0-.614.123-1.141.369-1.582.246-.441.58-.804 1.004-1.089a4.494 4.494 0 0 1 1.47-.629 7.536 7.536 0 0 1 1.77-.201zm-15.113.188h9.563v2.166H9.506v9.646H6.789v-9.646H3.375z', 'M18.665 21.978C16.758 23.255 14.465 24 12 24 5.377 24 0 18.623 0 12S5.377 0 12 0s12 5.377 12 12c0 3.583-1.574 6.801-4.067 9.001L9.219 7.2H7.2v9.596h1.615V9.251l9.85 12.727Zm-3.332-8.533 1.6 2.061V7.2h-1.6v6.245Z', 'M12 0a12 12 0 1012 12A12 12 0 0012 0zm0 23.52A11.52 11.52 0 1123.52 12 11.52 11.52 0 0112 23.52zm7.13-9.791c-.206.997-1.126 3.557-4.06 4.942l-1.179-1.325-1.988 2a7.338 7.338 0 01-5.804-2.978 2.859 2.859 0 00.65.123c.326.006.678-.114.678-.66v-5.394a.89.89 0 00-1.116-.89c-.92.212-1.656 2.509-1.656 2.509a7.304 7.304 0 012.528-5.597 7.408 7.408 0 013.73-1.721c-1.006.573-1.57 1.507-1.57 2.29 0 1.262.76 1.109.984.923v7.28a1.157 1.157 0 00.148.256 1.075 1.075 0 00.88.445c.76 0 1.747-.868 1.747-.868V9.172c0-.6-.452-1.324-.905-1.572 0 0 .838-.149 1.484.346a5.537 5.537 0 01.387-.425c1.508-1.48 2.929-1.902 4.112-2.112 0 0-2.151 1.69-2.151 3.96 0 1.687.043 5.801.043 5.801.799.771 1.986-.342 3.059-1.441Z', 'M11.9 1.036c-.015-.986-1.26-1.41-1.874-.637L.764 12.05C-.33 13.427.65 15.455 2.409 15.455h9.579l.113 7.51c.014.985 1.259 1.408 1.873.636l9.262-11.653c1.093-1.375.113-3.403-1.645-3.403h-9.642z', 'M7.157 22.201A1.784 1.799 0 0 1 5.374 24a1.784 1.799 0 0 1-1.784-1.799 1.784 1.799 0 0 1 1.784-1.799 1.784 1.799 0 0 1 1.783 1.799zM20.582 1.427a1.415 1.427 0 0 1-1.415 1.428 1.415 1.427 0 0 1-1.416-1.428A1.415 1.427 0 0 1 19.167 0a1.415 1.427 0 0 1 1.415 1.427zM4.992 3.336A1.047 1.056 0 0 1 3.946 4.39a1.047 1.056 0 0 1-1.047-1.055A1.047 1.056 0 0 1 3.946 2.28a1.047 1.056 0 0 1 1.046 1.056zm7.336 1.517c3.769 0 7.06 1.38 8.768 3.424a9.363 9.363 0 0 0-3.393-4.547 9.238 9.238 0 0 0-5.377-1.728A9.238 9.238 0 0 0 6.95 3.73a9.363 9.363 0 0 0-3.394 4.547c1.713-2.04 5.004-3.424 8.772-3.424zm.001 13.295c-3.768 0-7.06-1.381-8.768-3.425a9.363 9.363 0 0 0 3.394 4.547A9.238 9.238 0 0 0 12.33 21a9.238 9.238 0 0 0 5.377-1.729 9.363 9.363 0 0 0 3.393-4.547c-1.712 2.044-5.003 3.425-8.772 3.425Z']
import random
navy='#172b49'
def path(d,fill='none',stroke='none',w=3,attr=''):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" {attr}/>'
def box(x,y,w,h,c,r=0,attr=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="{r}" {attr}/>'
def dot(x,y,r,c):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def group(s,x=0,y=0,a=0,k=1):
    return f'<g transform="translate({x} {y}) rotate({a}) scale({k})">{s}</g>'
def star(x,y,k,c):
    return group(path('M0 -27 Q3 -3 21 0 Q3 3 0 27 Q-4 3 -21 0 Q-4 -3 0 -27Z',c),x,y,9,k)
def center(s,x,y,z,f,c):
    return text(s,x,y,z,f,c,'middle')
def outline(d,c,w=3):
    return path(d,'none',c,w)
for mode in ['light','dark']:
    random.seed(14)
    dark=mode=='dark'
    bg,ink,blue,red,muted=('#19263a','#fff4d9','#8bc5ff','#ff8269','#c1cfe0') if dark else ('#fffbef',navy,'#2455b6','#df4129','#48607d')
    gold='#ffcd44'
    defs="""<defs><pattern id="grid" width="30" height="30" patternUnits="userSpaceOnUse"><path d="M30 0H0V30" stroke="#739ac7" stroke-opacity=".21" stroke-width="1.6" fill="none"/></pattern>
    <linearGradient id="shine" x2="0" y2="1"><stop stop-opacity=".25"/><stop offset=".22" stop-color="white" stop-opacity=".21"/><stop offset=".5" stop-opacity="0"/><stop offset="1" stop-opacity=".24"/></linearGradient>
    <filter id="wax" x="-15%" y="-30%" width="130%" height="160%"><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="6"/></filter></defs>"""
    def page(name,h,s):
        base=box(0,0,1000,h,bg)+box(0,0,1000,h,'url(#grid)')+path(f'M62 0V{h} M67 0V{h}','none','#eb7166',1.4,'opacity=".56"')
        for y in range(60,h,120):
            base+=dot(30,y,10,'#0d1117' if dark else '#d7d2c6')+dot(31,y+2,9,'#0d1117' if dark else '#fff')
        (OUT/f'{name}-{mode}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {h}" stroke-linecap="round" stroke-linejoin="round">'+defs+base+s+'</svg>')
    s=text('Jithu Nair',99,145,126,BOLD,ink)
    s+=group(path('M-7 -40L285 -44L280 -33L290 -27L284 5L0 9L4 -2L-10 -7Z',gold)+text('Former Child.',0,0,39,HAND,navy),111,218,-2)
    s+=text('Same curiosity. Bigger playground.',103,278,32,BODY,ink)
    # Die-cut smiling sun
    sun='M'+ ' '.join(f'{math.cos(i*math.pi/16)*(111 if i%2 else 84):.1f},{math.sin(i*math.pi/16)*(111 if i%2 else 84):.1f}' for i in range(32))+'Z'
    s+=group(path(sun,'#fcb62e','#fff',15)+path(sun,gold,navy,4)+dot(-25,-12,8,navy)+dot(25,-12,8,navy)+outline('M-36 10 Q0 68 36 10 M-41 15l10 -10 M31 5l10 10',navy,6)+dot(-51,3,9,'#ff8a55')+dot(51,3,9,'#ff8a55'),813,141,13)
    s+=star(687,47,.8,blue)+star(948,198,.65,red)+star(691,222,.5,blue)
    s+='<style>.draw{stroke-dasharray:1 1;animation:draw 1.5s cubic-bezier(.4,0,.5,1) both}.track{animation:draw 1.65s 1.5s linear both}.pop{animation:pop .23s ease-out both}@keyframes draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes pop{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:translateY(0)}}@media(prefers-reduced-motion:reduce){.draw,.pop{animation:none}}</style>'
    pts=[(324,481),(463,464),(605,437),(759,394),(911,323)]
    scrib=[]
    for i in range(421):
        u=i/420
        amp=64*(1-u)**.8*(.8+.2*math.sin(i*.071))
        a=u*math.pi*17
        scrib.append((159+165*u+amp*math.cos(a)*1.05,481+amp*math.sin(a+.35*math.sin(i*.05))))
    def curve(p): return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in p)
    s+=path(curve(scrib),'none',red,7,'class="draw" pathLength="1" filter="url(#wax)"')+path(curve(pts),'none',red,6,'class="draw track" pathLength="1"')
    icons=[box(-26,-9,52,25,red,3)+box(-20,-17,15,8,red)+box(5,-17,15,8,red)+outline('M-23 8H23',bg,2),
    ''.join(box(x,y,15,15,blue)+box(x+4,y+4,7,7,bg) for x,y in [(-19,-19),(4,-19),(-19,4)])+outline('M6 5h9v12M5 17h1',blue,5),
    ''.join(box(j*15-20,16-v,11,v,blue,2) for j,v in enumerate([18,29,43])),
    path('M-31 15L-7 -21L5 -3L14 -14L32 15Z','none',blue,4)+outline('M-17 -5l10 3 7 -7',blue),
    star(0,0,1,gold)+star(24,-18,.43,blue)]
    for i,((x,y),n) in enumerate(zip(pts,['LEGO data','QR codes','Media mix','Peak Ascent','Eddy'])):
        s+=f'<g class="pop" style="animation-delay:{[1.5,1.88,2.26,2.68,3.15][i]}s">'+group(icons[i],x,y-54,-5)+dot(x,y,12,red)+dot(x,y,6,bg)+center(n,x,y+46,26 if i<4 else 34,BOLD,ink if i<4 else red)+center(str([2019,2021,2023,2025,2026][i]),x,y+75,22,BODY,muted)+'</g>'
    page('journey',600,s)
    def title(n,label):
        return dot(127,49,24,blue)+center(n,127,57,23,BOLD,bg)+text(label,168,64,43,HAND,ink)
    s=text('I build AI systems that make it into production',105,39,34,BOLD,ink)
    s+=text('and side projects that make it past bedtime.',105,82,34,BOLD,ink)
    s+=outline('M656 94Q734 87 805 93',red,4)
    s+=text('From enterprise AI and large-scale machine learning',105,138,26,BODY,muted)
    s+=text('to open-source apps and multiplayer games.',105,173,26,BODY,muted)
    s+=group(title('01','My playground'),0,194)
    phone=box(-38,-62,76,124,navy,15)+box(-32,-55,64,108,'#fffcf0',10)+box(-13,-52,26,6,navy,3)+dot(0,-13,20,'#50ca93')+outline('M-10 -13l7 8 15 -17',navy,5)+box(-22,19,44,5,navy,2)+box(-22,31,31,5,navy,2)+star(54,-38,.65,navy)+star(-58,18,.45,navy)
    pad=path('M-66 -26Q-54 -49 -23 -33H23Q54 -49 66 -26L85 34Q85 71 56 53L30 24H-30L-56 53Q-85 71 -85 34Z','#fff7e1',navy,6)+outline('M-58 -5h30M-43 -20v30',navy,10)+dot(38,4,9,'#ed512c')+dot(56,-12,9,'#3870cd')+outline('M0 -34Q-14 -62 25 -63',navy,5)
    bot=box(-71,-10,142,32,navy,9)+box(-57,-40,114,91,navy,18)+box(-49,-32,98,75,'#fffbec',12)+outline('M0 -40V-61',navy,6)+dot(0,-63,9,navy)+box(-29,-15,12,23,navy,6)+box(17,-15,12,23,navy,6)+outline('M-12 20Q0 32 12 20',navy,5)
    for i,(name,art,color,lines,tag) in enumerate([('Applied AI',bot,'#cbbcf9',['Building intelligent','systems at scale.'],'GenAI · MLOps · Agents'),('Eddy',phone,'#a1e4c8',['An open-source','ADHD companion.'],'Flutter · Supabase'),('Game Development',pad,'#ffc2a1',['A co-op extraction','survival game.'],'Unreal Engine · Blender')]):
        card=box(-133,7,278,340,'#101928',5,'opacity=".17"')+box(-139,0,278,340,color,4)
        card+=path('M-57 -14H61L56 -7L61 1L55 12L60 20H-60L-56 13L-62 6L-56 -3Z','#ffdf81',attr='opacity=".85"')
        card+=group(art,0,99,[-8,8,-6][i])+center(name,0,207,26 if i==2 else 32,BOLD,navy)
        for j,l in enumerate(lines): card+=center(l,0,244+29*j,24,BODY,navy)
        card+=center(tag,0,317,19,HAND,navy)
        s+=group(card,235+i*295,311,[-2,1.5,-1][i])
    page('projects',690,s)
    s=title('02','My crayon box')
    s+=group(center('300M+ records processed.',0,0,23,HAND,blue)+center('Still counting crayons.',0,31,23,HAND,blue),754,36,-3)
    for i,(label,_,col,fg,_) in enumerate(CRAYONS):
        col,fg=col or '#39425c',fg or '#fff'
        shape='M0 24L43 5Q49 0 58 0H264Q277 0 277 10V46Q277 56 264 56H58Q49 56 43 51L0 32Z'
        c=group(path(shape,'#101928',attr='opacity=".17"'),3,5)+path(shape,col)+box(47,0,211,56,col,3)+box(47,0,211,56,'white',3,'opacity=".09"')+path(shape,'url(#shine)')
        c+=path('M53 2V54M60 2V54M247 2V54M254 2V54','none',fg,3,'opacity=".72"')
        c+=f'<path fill="{fg}" transform="translate(72 12) scale(1.3)" d="{ICONS[i]}"/>'+text(label,114,37,26,BOLD,fg)
        c+=''.join(dot(random.randint(48,266),random.randint(2,54),.8,'#ffffff40') for _ in range(130))
        s+=group(c,98+i%3*295,106+i//3*74,[1,-2,1,-1,1,-1,2,-1,1][i])
    page('tools',360,s)
    s=outline('M99 31H951',muted,1)+text("Let's build something.",104,125,45,HAND,ink)+outline('M110 147Q300 134 485 146',red,5)
    s+=path('M644 116C751 177 807 59 755 71S764 180 884 105','none',blue,3,'stroke-dasharray="8 9"')+path('M839 80L952 52L904 151L887 107Z',bg,blue,4)+outline('M887 107L952 52L873 100L872 127L890 115',blue,3)
    page('footer',210,s)
