import re, sys
g = open('/home/claude/shirts/gen2.py').read()
TEE = re.search(r'^TEE = "([^"]+)"', g, re.M).group(1)
LONG = re.search(r'^LONG = "([^"]+)"', g, re.M).group(1)
def tee(shirt, long, dark, W):
    n = int(shirt[1:], 16); rgb = [n >> 16, (n >> 8) & 255, n & 255]
    mix = lambda t, p: '#' + ''.join('%02x' % round(c + (t - c) * p) for c in rgb)
    rib, edge = (mix(255, .12), mix(255, .06)) if dark else (mix(0, .14), mix(0, .1))
    extra = (f'<path d="M396 372L357 380M4 372L43 380" stroke="{rib}" stroke-width="3"/>'
             '<path d="M330 50C346 120 360 250 372 384M70 50C54 120 40 250 28 384" fill="none" stroke="#000" stroke-opacity="0.06" stroke-width="10"/>') if long else \
            '<path d="M82 122L54 160M318 122L346 160" stroke="#000" stroke-opacity="0.08" stroke-width="2"/>'
    H = W * 435 / 400
    return (f'<svg width="{W}" height="{H:.0f}" viewBox="0 0 400 435" style="position:absolute;left:0;top:0">'
            f'<path d="{LONG if long else TEE}" fill="{shirt}" stroke="{edge}" stroke-width="1.5"/>'
            f'<path d="M150 22C170 58 230 58 250 22" fill="none" stroke="{rib}" stroke-width="9" stroke-linecap="round"/>{extra}'
            '<path d="M90 130C96 220 94 330 90 414M310 130C304 220 306 330 310 414" fill="none" stroke="#000" stroke-opacity="0.05" stroke-width="12"/></svg>')
def shirt(x, y, W, rot, col, long, dark, art):
    s = W / 552
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{W}px;height:{W * 435 / 400:.0f}px;transform:rotate({rot}deg);filter:drop-shadow(0 22px 26px rgba(26,11,58,.28))">'
            f'{tee(col, long, dark, W)}<img src="{art}" style="position:absolute;left:{177 * s:.1f}px;top:{142 * s:.1f}px;width:{207 * s:.1f}px"></div>')
LA = "panels-for-purpose-2027-tour-front_for-white-shirts_black-purple_300dpi.png"
DA = "panels-for-purpose-2027-tour-front_for-black-shirts_white-lilac_300dpi.png"
html = ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0}</style></head><body>'
        '<div style="position:relative;width:1200px;height:800px;overflow:hidden;background:radial-gradient(ellipse at 50% 38%,#f6f1ff 0%,#e4d8fc 62%,#d6c6f8 100%)">'
        + shirt(-140, -6, 880, -4, "#f7f7f5", False, False, LA)
        + shirt(462, -22, 880, 4, "#111214", True, True, DA)
        + '</div></body></html>')
open('scene.html', 'w').write(html)
