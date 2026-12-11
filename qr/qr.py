# Minimal QR Code encoder (byte mode), after Project Nayuki's reference design.
ECC = {'L': [-1,7,10,15,20,26,18,20,24,30,18], 'M': [-1,10,16,26,18,24,16,18,22,22,26],
       'Q': [-1,13,22,18,26,18,24,18,22,20,24], 'H': [-1,17,28,22,16,22,28,26,26,24,28]}
BLK = {'L': [-1,1,1,1,1,1,2,2,2,2,4], 'M': [-1,1,1,1,2,2,4,4,4,5,5],
       'Q': [-1,1,1,2,2,4,4,6,6,8,8], 'H': [-1,1,1,2,4,4,4,5,6,8,8]}
FMT = {'L': 1, 'M': 0, 'Q': 3, 'H': 2}
def raw_modules(v):
    r = (16 * v + 128) * v + 64
    if v >= 2:
        na = v // 7 + 2; r -= (25 * na - 10) * na - 55
        if v >= 7: r -= 36
    return r
def data_cw(v, e): return raw_modules(v) // 8 - ECC[e][v] * BLK[e][v]
def gmul(x, y):
    z = 0
    for i in reversed(range(8)):
        z = (z << 1) ^ ((z >> 7) * 0x11D); z ^= ((y >> i) & 1) * x
    return z & 0xFF
def rs_div(deg):
    r = [0] * (deg - 1) + [1]; root = 1
    for _ in range(deg):
        for j in range(deg):
            r[j] = gmul(r[j], root)
            if j + 1 < deg: r[j] ^= r[j + 1]
        root = gmul(root, 2)
    return r
def rs_rem(data, div):
    r = [0] * len(div)
    for b in data:
        f = b ^ r.pop(0); r.append(0)
        for i, c in enumerate(div): r[i] ^= gmul(c, f)
    return r
def encode(text, ecl='M', mask=None):
    data = text.encode('utf-8')
    for v in range(1, 11):
        cap = data_cw(v, ecl) * 8
        if 4 + 8 + len(data) * 8 <= cap: break
    else: raise ValueError('too long')
    bits = [0, 1, 0, 0] + [(len(data) >> i) & 1 for i in reversed(range(8))]
    for b in data: bits += [(b >> i) & 1 for i in reversed(range(8))]
    bits += [0] * min(4, cap - len(bits)); bits += [0] * ((-len(bits)) % 8)
    pad = 0xEC
    while len(bits) < cap:
        bits += [(pad >> i) & 1 for i in reversed(range(8))]; pad ^= 0xEC ^ 0x11
    cws = [int(''.join(map(str, bits[i:i + 8])), 2) for i in range(0, len(bits), 8)]
    nb, el, raw = BLK[ecl][v], ECC[ecl][v], raw_modules(v) // 8
    nshort = nb - raw % nb; slen = raw // nb; div = rs_div(el); blocks = []; k = 0
    for i in range(nb):
        dat = cws[k:k + slen - el + (0 if i < nshort else 1)]; k += len(dat)
        ecc = rs_rem(dat, div)
        if i < nshort: dat = dat + [0]
        blocks.append(dat + ecc)
    allcw = []
    for i in range(len(blocks[0])):
        for j, blk in enumerate(blocks):
            if i != slen - el or j >= nshort: allcw.append(blk[i])
    size = v * 4 + 17
    M = [[False] * size for _ in range(size)]; F = [[False] * size for _ in range(size)]
    def setf(x, y, d): M[y][x] = d; F[y][x] = True
    for i in range(size): setf(6, i, i % 2 == 0); setf(i, 6, i % 2 == 0)
    for (cx, cy) in [(3, 3), (size - 4, 3), (3, size - 4)]:
        for dy in range(-4, 5):
            for dx in range(-4, 5):
                xx, yy = cx + dx, cy + dy
                if 0 <= xx < size and 0 <= yy < size: setf(xx, yy, max(abs(dx), abs(dy)) not in (2, 4))
    if v > 1:
        na = v // 7 + 2; step = (v * 8 + na * 3 + 5) // (na * 4 - 4) * 2
        pos = list(reversed([size - 7 - i * step for i in range(na - 1)] + [6]))
        for i in range(na):
            for j in range(na):
                if (i, j) in [(0, 0), (0, na - 1), (na - 1, 0)]: continue
                for dy in range(-2, 3):
                    for dx in range(-2, 3): setf(pos[i] + dx, pos[j] + dy, max(abs(dx), abs(dy)) != 1)
    def fmt(m):
        d = FMT[ecl] << 3 | m; r = d
        for _ in range(10): r = (r << 1) ^ ((r >> 9) * 0x537)
        b = (d << 10 | r) ^ 0x5412; g = lambda i: (b >> i) & 1 == 1
        for i in range(6): setf(8, i, g(i))
        setf(8, 7, g(6)); setf(8, 8, g(7)); setf(7, 8, g(8))
        for i in range(9, 15): setf(14 - i, 8, g(i))
        for i in range(8): setf(size - 1 - i, 8, g(i))
        for i in range(8, 15): setf(8, size - 15 + i, g(i))
        setf(8, size - 8, True)
    fmt(0)
    i = 0; right = size - 1
    while right >= 1:
        if right == 6: right = 5
        for vert in range(size):
            for j in range(2):
                x = right - j; up = ((right + 1) & 2) == 0
                y = size - 1 - vert if up else vert
                if not F[y][x] and i < len(allcw) * 8:
                    M[y][x] = (allcw[i >> 3] >> (7 - (i & 7))) & 1 == 1; i += 1
        right -= 2
    masks = [lambda x, y: (x + y) % 2 == 0, lambda x, y: y % 2 == 0, lambda x, y: x % 3 == 0, lambda x, y: (x + y) % 3 == 0,
             lambda x, y: (x // 3 + y // 2) % 2 == 0, lambda x, y: x * y % 2 + x * y % 3 == 0,
             lambda x, y: (x * y % 2 + x * y % 3) % 2 == 0, lambda x, y: ((x + y) % 2 + x * y % 3) % 2 == 0]
    def apply(m):
        out = [row[:] for row in M]
        for y in range(size):
            for x in range(size):
                if not F[y][x] and masks[m](x, y): out[y][x] = not out[y][x]
        return out
    def penalty(G):
        p = 0
        for rows in (G, [list(c) for c in zip(*G)]):
            for row in rows:
                run = 1
                for a, b in zip(row, row[1:]):
                    if a == b: run += 1
                    else:
                        if run >= 5: p += run - 2
                        run = 1
                if run >= 5: p += run - 2
        for y in range(size - 1):
            for x in range(size - 1):
                if G[y][x] == G[y][x + 1] == G[y + 1][x] == G[y + 1][x + 1]: p += 3
        dark = sum(map(sum, G)); p += abs(dark * 20 - size * size * 10) // (size * size) * 10
        return p
    best = None
    for m in ([mask] if mask is not None else range(8)):
        fmt(m); G = apply(m)
        for y in range(size):
            for x in range(size):
                if F[y][x]: G[y][x] = M[y][x]
        sc = penalty(G)
        if best is None or sc < best[0]: best = (sc, m, G)
    return best[2], v, best[1]
def svg_path(G, x0=0, y0=0, unit=1.0):
    d = ''
    for y, row in enumerate(G):
        x = 0
        while x < len(row):
            if row[x]:
                s = x
                while x < len(row) and row[x]: x += 1
                d += f'M{x0 + s * unit:.3f} {y0 + y * unit:.3f}h{(x - s) * unit:.3f}v{unit:.3f}h{-(x - s) * unit:.3f}z'
            else: x += 1
    return d
