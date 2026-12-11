import re
g = open('/home/claude/shirts/gen2.py').read()
TEE = re.search(r'^TEE = "([^"]+)"', g, re.M).group(1)
LONG = re.search(r'^LONG = "([^"]+)"', g, re.M).group(1)
def tee(shirt, long, dark):
    n = int(shirt[1:], 16); rgb = [n >> 16, (n >> 8) & 255, n & 255]
    mix = lambda t, p: '#' + ''.join('%02x' % round(c + (t - c) * p) for c in rgb)
    rib, edge = (mix(255, .12), mix(255, .06)) if dark else (mix(0, .14), mix(0, .1))
    extra = ('<path d="M396 372L357 380M4 372L43 380" stroke="%s" stroke-width="3"/>' % rib) if long else '<path d="M82 122L54 160M318 122L346 160" stroke="#000" stroke-opacity="0.08" stroke-width="2"/>'
    return (f'<svg width="552" height="600" viewBox="0 0 400 435" style="position:absolute;left:24px;top:56px;filter:drop-shadow(0 18px 22px rgba(20,15,30,.18))">'
            f'<path d="{LONG if long else TEE}" fill="{shirt}" stroke="{edge}" stroke-width="1.5"/>'
            f'<path d="M150 22C170 58 230 58 250 22" fill="none" stroke="{rib}" stroke-width="9" stroke-linecap="round"/>{extra}'
            '<path d="M90 130C96 220 94 330 90 414M310 130C304 220 306 330 310 414" fill="none" stroke="#000" stroke-opacity="0.05" stroke-width="12"/></svg>')
LIGHT_ART = "panels-for-purpose-2027-tour-front_for-white-shirts_black-purple_300dpi.png"
DARK_ART = "panels-for-purpose-2027-tour-front_for-black-shirts_white-lilac_300dpi.png"
cells = [("White short sleeve", "#f7f7f5", False, False, "S 5 · M 8 · L 10 · XL 5 · 2XL 2"),
         ("Black short sleeve", "#111214", False, True, "S 5 · M 8 · L 10 · XL 5 · 2XL 2"),
         ("White long sleeve", "#f7f7f5", True, False, "S 5 · M 9 · L 9 · XL 5 · 2XL 2"),
         ("Black long sleeve", "#111214", True, True, "S 5 · M 8 · L 9 · XL 6 · 2XL 2")]
out = []
for i, (name, col, long, dark, sizes) in enumerate(cells):
    guides = ""
    if i == 0:
        guides = ('<div style="position:absolute;left:201px;top:178px;width:207px;border-top:1.5px solid #7012f4"></div>'
                  '<div style="position:absolute;left:201px;top:172px;height:12px;border-left:1.5px solid #7012f4"></div><div style="position:absolute;left:407px;top:172px;height:12px;border-left:1.5px solid #7012f4"></div>'
                  '<div style="position:absolute;left:270px;top:158px;font:700 13px Inter;color:#7012f4">14 in wide</div>'
                  '<div style="position:absolute;left:452px;top:130px;height:68px;border-left:1.5px dashed #7012f4"></div>'
                  '<div style="position:absolute;left:300px;top:130px;width:152px;border-top:1px dotted #7012f4"></div>'
                  '<div style="position:absolute;left:408px;top:198px;width:44px;border-top:1px dotted #7012f4"></div>'
                  '<div style="position:absolute;left:460px;top:156px;font:700 13px Inter;color:#7012f4;line-height:1.2">3.5 in<br>below<br>collar</div>'
                  )
    out.append(f'''<div class="cell"><div class="stage" style="background:{"#dedad3" if not dark else "#ecebe7"}">{tee(col, long, dark)}
<img src="{DARK_ART if dark else LIGHT_ART}" style="position:absolute;left:201px;top:198px;width:207px">{guides}</div>
<p class="name">{name} <span>· 30 shirts</span></p><p class="sizes">{sizes}</p></div>''')
html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;background:#fff;font-family:Inter,sans-serif;color:#0e1012}}
.wrap{{padding:48px 56px;width:1260px}}
h1{{margin:0;font:800 34px/1.1 Inter;letter-spacing:-.01em}} .sub{{margin:8px 0 28px;font:500 17px/1.4 Inter;color:#4a4458}}
.grid{{display:grid;grid-template-columns:600px 600px;gap:36px 60px}}
.stage{{position:relative;width:600px;height:690px;border-radius:14px;overflow:hidden}}
.name{{margin:14px 0 2px;font:700 19px Inter}} .name span{{font-weight:500;color:#5f596b}} .sizes{{margin:0;font:500 15px Inter;color:#4a4458}}
.foot{{margin-top:30px;font:500 15px/1.5 Inter;color:#4a4458}}
</style></head><body><div class="wrap">
<h1>Panels for Purpose · 2027 Tour shirts</h1>
<p class="sub">Front print only (1 location) · 14" wide × 3.4" tall · centered · top 3.5" below the collar · 120 shirts total</p>
<div class="grid">{"".join(out)}</div>
<p class="foot">Ink: white shirts in black #0E1012 + purple #7012F4 · black shirts in white #FFFFFF + lilac #9B5CFF. Mockup for placement only; use the attached PDF, EPS, SVG or PNG files for printing.</p>
</div></body></html>'''
open('mockup.html', 'w').write(html)

sheet = '''<!doctype html><html><head><meta charset="utf-8"><style>
@page{size:Letter;margin:0.6in}
body{font-family:Inter,sans-serif;color:#0e1012;font-size:11pt;line-height:1.45}
h1{font-size:20pt;margin:0 0 2pt;letter-spacing:-.01em} .sub{color:#5f596b;margin:0 0 16pt}
h2{font-size:12pt;margin:16pt 0 6pt;color:#7012f4;text-transform:uppercase;letter-spacing:.06em}
table{border-collapse:collapse;width:100%} th,td{border:1px solid #d9d5e3;padding:5pt 7pt;text-align:center} th{background:#f4effe;font-weight:700}
td:first-child,th:first-child{text-align:left} tr.total td{font-weight:700;background:#faf8ff}
ul{margin:4pt 0;padding-left:16pt} li{margin:2pt 0}
.sw{display:inline-block;width:10pt;height:10pt;border-radius:2pt;vertical-align:-1pt;margin-right:4pt;border:1px solid #ccc}
.contact{margin-top:18pt;padding-top:10pt;border-top:1px solid #d9d5e3;color:#4a4458}
</style></head><body>
<h1>Shirt order: Panels for Purpose · 2027 Tour</h1>
<p class="sub">Solar Fox · 120 screen-printed shirts · standard turnaround, needed before January</p>
<h2>Print</h2>
<ul><li>Front only, 1 print location. Nothing on the back or sleeves.</li>
<li>Size: 14" wide × 3.4" tall, centered, top of print 3.5" below the collar. Fine to scale down slightly on smaller sizes.</li>
<li>White shirts, 2 colors: <span class="sw" style="background:#0E1012"></span>black #0E1012 and <span class="sw" style="background:#7012F4"></span>purple #7012F4</li>
<li>Black shirts, 2 colors: <span class="sw" style="background:#FFFFFF"></span>white #FFFFFF and <span class="sw" style="background:#9B5CFF"></span>lilac #9B5CFF</li></ul>
<h2>Quantities</h2>
<table><tr><th>Shirt</th><th>S</th><th>M</th><th>L</th><th>XL</th><th>2XL</th><th>Total</th></tr>
<tr><td>White short sleeve</td><td>5</td><td>8</td><td>10</td><td>5</td><td>2</td><td>30</td></tr>
<tr><td>Black short sleeve</td><td>5</td><td>8</td><td>10</td><td>5</td><td>2</td><td>30</td></tr>
<tr><td>White long sleeve</td><td>5</td><td>9</td><td>9</td><td>5</td><td>2</td><td>30</td></tr>
<tr><td>Black long sleeve</td><td>5</td><td>8</td><td>9</td><td>6</td><td>2</td><td>30</td></tr>
<tr class="total"><td>Total</td><td>20</td><td>33</td><td>38</td><td>21</td><td>8</td><td>120</td></tr></table>
<h2>Please quote</h2>
<ul><li>Two shirt options: a budget shirt (like Gildan) and a softer shirt (like Bella+Canvas).</li>
<li>All-in price per shirt, including screen and setup fees, any underbase for the black shirts, and tax.</li>
<li>A proof before printing, and a sample shirt first if you offer that.</li></ul>
<h2>Files attached</h2>
<ul><li>panels-for-purpose-2027-tour-print-files.zip: PDF, EPS, SVG and 300 dpi PNG for white shirts (black + purple) and for black shirts (white + lilac)</li>
<li>panels-for-purpose-shirt-mockup.png: placement on each shirt</li></ul>
<p class="contact">Solar Fox · 737-377-0010 · info@solarfoxservices.com · solarfoxservices.com</p>
</body></html>'''
open('sheet.html', 'w').write(sheet)
