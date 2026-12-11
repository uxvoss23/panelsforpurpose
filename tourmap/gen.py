import math
W, H = 600, 500
K, X0, Y0 = 18.5, 4, 44
LON0, LAT0 = -123.6, 42.6
def P(lon, lat):
    return (X0 + (lon - LON0) * K, Y0 + (LAT0 - lat) * 1.22 * K)
# rough outline of the land in frame: west coast, Mexico border, Texas Gulf coast, then the frame edges
outline = [(-124.3,42.6),(-124.2,42.0),(-124.4,40.4),(-123.8,39.0),(-122.5,37.6),(-121.9,36.6),(-120.6,34.6),(-118.5,34.0),(-117.1,32.5),
           (-114.8,32.5),(-111.0,31.3),(-108.2,31.3),(-106.5,31.8),(-104.5,29.6),(-103.2,29.0),(-101.4,29.8),(-99.5,27.5),(-97.4,25.9),
           (-97.2,27.6),(-96.0,28.6),(-94.7,29.4),(-93.8,29.7),(-92.5,29.6),(-90.5,29.6),(-90.5,42.6)]
poly = [P(*q) for q in outline]
def inside(x, y):
    c = False
    for i in range(len(poly)):
        x1, y1 = poly[i]; x2, y2 = poly[i - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
dots = []
step = 13
for gy in range(int(Y0) + 4, 470, step):
    for gx in range(int(X0) + 4, W, step):
        if inside(gx, gy): dots.append((gx, gy))
stops = [("Austin", -97.74, 30.27), ("San Antonio", -98.49, 29.42), ("Houston", -95.37, 29.76), ("Dallas", -96.80, 32.78),
         ("Arizona", -112.07, 33.45), ("Nevada", -115.14, 36.17), ("California", -118.6, 34.6), ("Utah", -111.89, 40.2), ("Colorado", -105.0, 39.74)]
pts = [P(lon, lat) for _, lon, lat in stops]
# smooth route through the stops (Catmull-Rom to Bezier)
def path(points):
    d = f"M{points[0][0]:.1f} {points[0][1]:.1f}"
    for i in range(len(points) - 1):
        p0 = points[i - 1] if i else points[i]; p1 = points[i]; p2 = points[i + 1]; p3 = points[i + 2] if i + 2 < len(points) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6); c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return d
route = path(pts)
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*2}" height="{H*2}">',
'<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#faf8ff"/><stop offset="1" stop-color="#e6def9"/></linearGradient>',
'<radialGradient id="sun"><stop offset="0" stop-color="#ffd166" stop-opacity=".95"/><stop offset=".45" stop-color="#ffd166" stop-opacity=".45"/><stop offset="1" stop-color="#ffd166" stop-opacity="0"/></radialGradient>',
'<radialGradient id="halo"><stop offset="0" stop-color="#7012f4" stop-opacity=".35"/><stop offset="1" stop-color="#7012f4" stop-opacity="0"/></radialGradient>',
'<pattern id="chk" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#fff"/><rect width="4" height="4" fill="#7012f4"/><rect x="4" y="4" width="4" height="4" fill="#7012f4"/></pattern>',
'<filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3"/></filter></defs>',
f'<rect width="{W}" height="{H}" fill="url(#bg)"/>']
svg.append('<g fill="#7012f4" fill-opacity=".16">' + "".join(f'<circle cx="{x}" cy="{y}" r="2.3"/>' for x, y in dots) + '</g>')
# the Rockies: a few soft peaks around Utah and Colorado
peaks = [(-108.4, 41.2, 28), (-106.2, 41.9, 34), (-110.4, 37.9, 24), (-103.4, 41.6, 22), (-107.6, 38.0, 22)]
for lon, lat, s in peaks:
    x, y = P(lon, lat)
    svg.append(f'<path d="M{x-s:.1f} {y+s*0.55:.1f} L{x:.1f} {y-s*0.7:.1f} L{x+s:.1f} {y+s*0.55:.1f} Z" fill="#c9b3ff" fill-opacity=".55"/>')
    svg.append(f'<path d="M{x-s*0.28:.1f} {y-s*0.34:.1f} L{x:.1f} {y-s*0.7:.1f} L{x+s*0.28:.1f} {y-s*0.34:.1f} L{x+s*0.1:.1f} {y-s*0.24:.1f} L{x-s*0.08:.1f} {y-s*0.3:.1f} Z" fill="#fff" fill-opacity=".9"/>')
# route: soft glow, then the dashed line
svg.append(f'<path d="{route}" fill="none" stroke="#9b5cff" stroke-width="12" stroke-opacity=".22" stroke-linecap="round" filter="url(#soft)"/>')
svg.append(f'<path d="{route}" fill="none" stroke="#7012f4" stroke-width="5" stroke-linecap="round" stroke-dasharray="1 11"/>')
svg.append(f'<path d="{route}" fill="none" stroke="#7012f4" stroke-width="3" stroke-linecap="round" stroke-dasharray="14 9" stroke-opacity=".9"/>')
for (name, _, _), (x, y) in reversed(list(zip(stops, pts))):
    if name == "Austin":
        svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="26" fill="url(#halo)"/><g transform="translate({x:.1f} {y:.1f}) skewX(-14)"><rect x="-11" y="-11" width="22" height="22" rx="5" fill="#7012f4" stroke="#fff" stroke-width="3"/></g>')
    elif name == "California":
        svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="40" fill="url(#sun)"/>')
        for a in range(0, 360, 30):
            r1, r2 = 19, 27; ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
            svg.append(f'<path d="M{x+ca*r1:.1f} {y+sa*r1:.1f} L{x+ca*r2:.1f} {y+sa*r2:.1f}" stroke="#f4a51c" stroke-width="3" stroke-linecap="round"/>')
        svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="#ffd166" stroke="#f4a51c" stroke-width="3"/>')
    elif name == "Colorado":
        svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="24" fill="url(#halo)"/><g transform="translate({x:.1f} {y:.1f}) skewX(-14)"><rect x="-13" y="-12" width="26" height="24" rx="4" fill="url(#chk)" stroke="#7012f4" stroke-width="3"/></g>')
    else:
        svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7.5" fill="#fff" stroke="#7012f4" stroke-width="3.5"/>')
svg.append('</svg>')
open('tour-map.svg', 'w').write("\n".join(svg))
print(len(dots), [(n, round(p[0]), round(p[1])) for (n, _, _), p in zip(stops, pts)])
