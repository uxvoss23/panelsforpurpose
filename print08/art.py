import json, subprocess
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from PIL import Image
S = json.load(open('/home/claude/pfp-gen/shapes.json'))
WB, WP = S['wm_black'], S['wm_purple']
f = TTFont('/usr/share/fonts/opentype/inter/Inter-ExtraBoldItalic.otf')
gs, cmap, upm = f.getGlyphSet(), f.getBestCmap(), f['head'].unitsPerEm
k = 207 / (1765 - 73.9)                 # mockup px per art unit (14 in = 207 px)
size, ls, cx, base = 13 / k, 7.5 / k, 880, 430 + 55 / k
s = size / upm
text = "2027 TOUR"
adv = [gs[cmap[ord(ch)]].width * s for ch in text]
total = sum(adv) + ls * (len(text) - 1)
x = cx - total / 2
d = ""
for ch, a in zip(text, adv):
    pen = SVGPathPen(gs)
    gs[cmap[ord(ch)]].draw(TransformPen(pen, (s, 0, 0, -s, x, base)))
    d += pen.getCommands()
    x += a + ls
def art(c1, c2):
    rib = (f'<g transform="translate(1745 540) scale(1.35)"><path d="M-14 40L8 -6C16 -22 12 -40 0 -44C-12 -40 -16 -22 -8 -6L14 40" '
           f'fill="none" stroke="{c2}" stroke-width="9"/></g>')
    return (f'<path d="{WB}" fill="{c1}" fill-rule="evenodd"/><path d="{WP}" fill="{c2}" fill-rule="evenodd"/>'
            f'<path d="M90 624C600 654 1260 654 1712 592C1260 694 600 696 90 624Z" fill="{c2}"/>{rib}<path d="{d}" fill="{c1}"/>')
# measure the true bounds once
probe = f'<svg xmlns="http://www.w3.org/2000/svg" width="1900" height="560" viewBox="0 400 1900 560">{art("#000", "#000")}</svg>'
open('/tmp/probe.svg', 'w').write(probe)
subprocess.run(['rsvg-convert', '-w', '3800', '-h', '1120', '/tmp/probe.svg', '-o', '/tmp/probe.png'], check=True)
bx = Image.open('/tmp/probe.png').getchannel('A').getbbox()
x0, y0, x1, y1 = bx[0] / 2, 400 + bx[1] / 2, bx[2] / 2, 400 + bx[3] / 2
W_IN = 14.0; H_IN = W_IN * (y1 - y0) / (x1 - x0)
print(f"art bounds {x0:.1f},{y0:.1f} to {x1:.1f},{y1:.1f}  ->  {W_IN} x {H_IN:.2f} in")
for name, c1, c2 in (("for-white-shirts_black-purple", "#0E1012", "#7012F4"), ("for-black-shirts_white-lilac", "#FFFFFF", "#9B5CFF")):
    base_name = f"panels-for-purpose-2027-tour-front_{name}"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_IN}in" height="{H_IN:.3f}in" viewBox="{x0:.2f} {y0:.2f} {x1 - x0:.2f} {y1 - y0:.2f}">'
           f'<title>Panels for Purpose 2027 Tour, front print, {W_IN:.0f} in wide</title>{art(c1, c2)}</svg>')
    open(base_name + ".svg", "w").write(svg)
    subprocess.run(['rsvg-convert', '-f', 'pdf', base_name + '.svg', '-o', base_name + '.pdf'], check=True)
    subprocess.run(['rsvg-convert', '-f', 'eps', base_name + '.svg', '-o', base_name + '.eps'], check=True)
    subprocess.run(['rsvg-convert', '-w', str(int(W_IN * 300)), base_name + '.svg', '-o', base_name + '_300dpi.png'], check=True)
    im = Image.open(base_name + '_300dpi.png'); im.save(base_name + '_300dpi.png', dpi=(300, 300)); print(base_name, im.size)
