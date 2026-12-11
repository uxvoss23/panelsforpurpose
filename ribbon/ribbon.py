import math
def bez(p, t):
    mt = 1 - t
    return tuple(mt**3*p[0][i] + 3*mt*mt*t*p[1][i] + 3*mt*t*t*p[2][i] + t**3*p[3][i] for i in (0, 1))
def dbez(p, t):
    mt = 1 - t
    return tuple(3*mt*mt*(p[1][i]-p[0][i]) + 6*mt*t*(p[2][i]-p[1][i]) + 3*t*t*(p[3][i]-p[2][i]) for i in (0, 1))
S1 = [(56, 286), (70, 248), (88, 206), (100, 178)]      # left tail up to the crossing
S2 = [(100, 178), (113, 148), (136, 118), (134, 90)]    # crossing up the right side of the loop
S3 = [(134, 90), (132, 18), (68, 18), (66, 90)]          # over the top
S4 = [(66, 90), (64, 118), (87, 148), (100, 178)]       # down the left side to the crossing
S5 = [(100, 178), (112, 206), (130, 248), (144, 286)]   # crossing down to the right tail
W = 27
def sample(segs, n=48):
    pts = []
    for k, s in enumerate(segs):
        for j in range(n + 1):
            if k and j == 0: continue
            t = j / n; p = bez(s, t); d = dbez(s, t); L = math.hypot(*d) or 1
            pts.append((p, (d[0] / L, d[1] / L)))
    return pts
def lerp(c1, c2, f):
    a = [int(c1[i:i+2], 16) for i in (1, 3, 5)]; b = [int(c2[i:i+2], 16) for i in (1, 3, 5)]
    return '#' + ''.join('%02x' % round(x + (y - x) * f) for x, y in zip(a, b))
def col(stops, s):
    for (s0, c0), (s1, c1) in zip(stops, stops[1:]):
        if s0 <= s <= s1: return lerp(c0, c1, (s - s0) / (s1 - s0 or 1))
    return stops[-1][1]
def strand(segs, stops, cut_start=0, cut_end=0):
    pts = sample(segs); N = len(pts); edges = []
    for i, (p, t) in enumerate(pts):
        nx, ny = -t[1], t[0]
        a = [p[0] + nx * W / 2, p[1] + ny * W / 2]; b = [p[0] - nx * W / 2, p[1] - ny * W / 2]
        if i == 0 and cut_start: a[0] -= t[0] * cut_start; a[1] -= t[1] * cut_start; b[0] += t[0] * cut_start; b[1] += t[1] * cut_start
        if i == N - 1 and cut_end: a[0] += t[0] * cut_end; a[1] += t[1] * cut_end; b[0] -= t[0] * cut_end; b[1] -= t[1] * cut_end
        edges.append((a, b))
    quads = []
    for i in range(N - 1):
        (a0, b0), (a1, b1) = edges[i], edges[i + 1]
        c = col(stops, i / (N - 2))
        quads.append(f'<path d="M{a0[0]:.1f} {a0[1]:.1f}L{a1[0]:.1f} {a1[1]:.1f}L{b1[0]:.1f} {b1[1]:.1f}L{b0[0]:.1f} {b0[1]:.1f}Z" fill="{c}" stroke="{c}" stroke-width=".7"/>')
    outline = 'M' + 'L'.join(f'{a[0]:.1f} {a[1]:.1f}' for a, _ in edges) + 'L' + 'L'.join(f'{b[0]:.1f} {b[1]:.1f}' for _, b in reversed(edges)) + 'Z'
    side_a = 'M' + 'L'.join(f'{a[0]:.1f} {a[1]:.1f}' for a, _ in edges)
    side_b = 'M' + 'L'.join(f'{b[0]:.1f} {b[1]:.1f}' for _, b in edges)
    cap = f'M{edges[0][0][0]:.1f} {edges[0][0][1]:.1f}L{edges[0][1][0]:.1f} {edges[0][1][1]:.1f}' if cut_start else f'M{edges[-1][0][0]:.1f} {edges[-1][0][1]:.1f}L{edges[-1][1][0]:.1f} {edges[-1][1][1]:.1f}'
    outline_open = side_a + side_b + cap
    center = 'M' + 'L'.join(f'{p[0]:.1f} {p[1]:.1f}' for p, _ in pts)
    return ''.join(quads), outline, center, outline_open
back_q, back_o, _, back_l = strand([S1, S2, S3], [(0, '#6a1de6'), (.30, '#5612cf'), (.52, '#3b0a92'), (.72, '#4c10b8'), (.9, '#6e26ee'), (1, '#7f3bff')], cut_start=9)
front_q, front_o, front_c, front_l = strand([S4, S5], [(0, '#7f3bff'), (.25, '#8e4dff'), (.5, '#9a5eff'), (.75, '#7a30f6'), (1, '#6418e0')], cut_end=9)
# soft shadow the front strand casts where it crosses the back strand
shadow = f'<path d="M84 150Q100 178 112 206" fill="none" stroke="#1a0446" stroke-width="{W + 4}" stroke-linecap="round" opacity=".45" filter="url(#rb-blur)"/>'
sheen_front = '<path d="M70 104C74 130 90 160 101 184C112 210 126 246 138 276" fill="none" stroke="#c9a6ff" stroke-width="4" stroke-linecap="round" opacity=".55" filter="url(#rb-soft)"/>'
sheen_top = '<path d="M76 66C82 40 118 40 124 66" fill="none" stroke="#b78cff" stroke-width="3" stroke-linecap="round" opacity=".35" filter="url(#rb-soft)"/>'
svg = (f'<svg class="ribbon" viewBox="0 0 200 300" aria-hidden="true">'
       '<defs><filter id="rb-blur" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3.2"/></filter>'
       '<filter id="rb-soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="1.2"/></filter>'
       f'<clipPath id="rb-back"><path d="{back_o}"/></clipPath></defs>'
       f'<g>{back_q}<path d="{back_l}" fill="none" stroke="#2a0772" stroke-opacity=".55" stroke-width="1.1"/></g>{sheen_top}'
       f'<g clip-path="url(#rb-back)">{shadow}</g>'
       f'<g>{front_q}<path d="{front_l}" fill="none" stroke="#2a0772" stroke-opacity=".5" stroke-width="1.1"/></g>{sheen_front}</svg>')
open('ribbon.svg.inc', 'w').write(svg)
open('preview.html', 'w').write('<!doctype html><html><body style="margin:0;background:linear-gradient(180deg,#faf8ff,#e6def9);display:grid;place-items:center;height:100vh">'
    + svg.replace('class="ribbon"', 'style="width:300px;filter:drop-shadow(0 10px 18px rgba(40,10,90,.35))"') + '</body></html>')
print(len(svg))
