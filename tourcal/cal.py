import calendar
W, H = 600, 500
D = "'Inter Display','Inter',sans-serif"
def card(x, y, w, h, rot, month, year, highlight=None, finish=False, back=False):
    o = [f'<g transform="rotate({rot} {x + w/2} {y + h/2})" filter="url(#ds)">']
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="#fff"/>')
    hb = 70
    o.append(f'<path d="M{x} {y+22}a22 22 0 0 1 22-22h{w-44}a22 22 0 0 1 22 22v{hb-22}h-{w}z" fill="{"#3b1a78" if back else "url(#hd)"}"/>')
    for rx in (x + 62, x + w - 62):   # binder rings
        o.append(f'<rect x="{rx-6}" y="{y-14}" width="12" height="30" rx="6" fill="#2a1d45"/><rect x="{rx-3.5}" y="{y-12}" width="7" height="24" rx="3.5" fill="#d9cff2"/>')
    o.append(f'<text x="{x+28}" y="{y+47}" font-family="{D}" font-weight="800" font-size="27" letter-spacing="3" fill="#fff">{month}</text>')
    o.append(f'<text x="{x+w-28}" y="{y+47}" font-family="{D}" font-weight="600" font-size="22" letter-spacing="2" fill="#fff" fill-opacity=".75" text-anchor="end">{year}</text>')
    if not back:
        cw = (w - 40) / 7; gx = x + 20; gy = y + hb + 30
        for i, d in enumerate("SMTWTFS"):
            o.append(f'<text x="{gx + cw*i + cw/2:.1f}" y="{gy}" font-family="{D}" font-weight="700" font-size="15" fill="#9a93ad" text-anchor="middle">{d}</text>')
        first, days = calendar.monthrange(year, list(calendar.month_name).index(month.title()))
        col0 = (first + 1) % 7   # Monday=0 -> Sunday-first columns
        rh = (h - hb - 52) / 5.2
        for day in range(1, days + 1):
            idx = col0 + day - 1; r, c = divmod(idx, 7)
            cx = gx + cw*c + cw/2; cy = gy + 30 + rh*r
            if day == highlight:
                o.append(f'<circle cx="{cx:.1f}" cy="{cy-7:.1f}" r="21" fill="url(#sun)"/><circle cx="{cx:.1f}" cy="{cy-7:.1f}" r="16.5" fill="#ffd166" stroke="#f4a51c" stroke-width="2.5"/>')
                o.append(f'<text x="{cx:.1f}" y="{cy:.1f}" font-family="{D}" font-weight="800" font-size="19" fill="#3a2600" text-anchor="middle">{day}</text>')
            else:
                o.append(f'<text x="{cx:.1f}" y="{cy:.1f}" font-family="{D}" font-weight="600" font-size="18" fill="#2a2440" text-anchor="middle">{day}</text>')
    if finish:
        o.append(f'<g transform="translate({x+w-72} {y+hb+26})"><rect width="44" height="34" rx="5" fill="url(#chk)" stroke="#7012f4" stroke-width="3"/></g>')
    o.append('</g>')
    return "".join(o)
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*2}" height="{H*2}">',
'<defs>',
'<radialGradient id="bg" cx="70%" cy="20%" r="85%"><stop offset="0" stop-color="#2a1458"/><stop offset=".55" stop-color="#140f22"/><stop offset="1" stop-color="#0e1012"/></radialGradient>',
'<linearGradient id="hd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7012f4"/><stop offset="1" stop-color="#9b5cff"/></linearGradient>',
'<radialGradient id="sun"><stop offset="0" stop-color="#ffd166" stop-opacity=".9"/><stop offset="1" stop-color="#ffd166" stop-opacity="0"/></radialGradient>',
'<pattern id="chk" width="11" height="11" patternUnits="userSpaceOnUse"><rect width="11" height="11" fill="#fff"/><rect width="5.5" height="5.5" fill="#7012f4"/><rect x="5.5" y="5.5" width="5.5" height="5.5" fill="#7012f4"/></pattern>',
'<filter id="ds" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#000" flood-opacity=".45"/></filter>',
'</defs>',
f'<rect width="{W}" height="{H}" fill="url(#bg)"/>']
# soft light streaks for depth
svg.append('<circle cx="470" cy="70" r="170" fill="#9b5cff" fill-opacity=".10"/>')
# back card: July 2027, the finish; front card: June 2027 with the 21st (longest day) circled
svg.append(card(250, 58, 300, 300, 8, "JULY", 2027, back=True, finish=True))
svg.append(card(150, 72, 320, 330, -5, "JUNE", 2027, highlight=21))
svg.append('</svg>')
open('tour-cal.svg', 'w').write("\n".join(svg))
