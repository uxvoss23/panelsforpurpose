import sys; sys.path.insert(0, '/home/claude/qr')
from qr import encode, svg_path
import numpy as np, cv2
for url in ['https://claude.ai/artifact/1SQHMKnaGWZenm4bfcQ82t#add-name', 'HELLO WORLD 123', 'https://solarfoxservices.com']:
    G, v, m = encode(url, 'M')
    n = len(G); q = 4; s = 10
    img = np.full(((n + 2 * q) * s, (n + 2 * q) * s), 255, np.uint8)
    for y in range(n):
        for x in range(n):
            if G[y][x]: img[(y + q) * s:(y + q + 1) * s, (x + q) * s:(x + q + 1) * s] = 0
    val, pts, _ = cv2.QRCodeDetector().detectAndDecode(img)
    print('v', v, 'mask', m, 'size', n, 'decoded:', repr(val), 'OK' if val == url else 'FAIL')
    if url.startswith('https://claude'): cv2.imwrite('/home/claude/qr/qr_test.png', img)
