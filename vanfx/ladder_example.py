import cv2, numpy as np
from PIL import Image, ImageDraw
S = 4; W, H = 1280, 640
L = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
def grad(x0, y0, x1, y1, stops, a=255):
    Y0, Y1 = int(round(y0 * S)), int(round(y1 * S))
    for Y in range(Y0, Y1):
        t = (Y - Y0) / max(Y1 - Y0 - 1, 1)
        for (ta, ca), (tb, cb) in zip(stops, stops[1:]):
            if ta <= t <= tb:
                u = (t - ta) / max(tb - ta, 1e-6); c = tuple(int(ca[i] + (cb[i] - ca[i]) * u) for i in range(3)); break
        d.line([(x0 * S, Y), (x1 * S, Y)], fill=c + (a,))
ALU = [(0, (248, 250, 252)), (.25, (222, 226, 231)), (.7, (176, 182, 190)), (1, (120, 126, 134))]
ALU_D = [(0, (196, 201, 207)), (.5, (150, 156, 164)), (1, (104, 110, 118))]
RUNG = [(0, (170, 176, 184)), (1, (118, 124, 132))]
BLACK = [(0, (78, 82, 88)), (.3, (40, 43, 48)), (1, (18, 19, 22))]
ORANGE = [(0, (255, 162, 84)), (.35, (241, 112, 36)), (1, (178, 68, 16))]
ROOF = 99
LEGS = (232, 500, 768)
for x in LEGS:                                                    # rack legs and crossbars, seen end-on
    grad(x - 8, ROOF - 24, x + 8, ROOF, BLACK)
    grad(x - 15, ROOF - 3, x + 15, ROOF + 1, BLACK)
    grad(x - 16, ROOF - 30, x + 16, ROOF - 22, BLACK)
def section(x0, x1, top, rung_dx, start):
    far0, far1 = top, top + 4.5                                  # far rail, seen over the rungs
    near0, near1 = top + 9, top + 17                             # near rail
    grad(x0 + 6, far0, x1 - 6, far1, ALU_D)
    for x in np.arange(x0 + start, x1 - 10, rung_dx):            # rungs between the rails
        grad(x - 2.2, far1 - .5, x + 2.2, near0 + .5, RUNG)
        d.line([((x - 2.2) * S, (far1 - .5) * S), ((x - 2.2) * S, (near0 + .5) * S)], fill=(214, 218, 223, 255), width=S)
    grad(x0, near0, x1, near1, ALU)
    d.line([(x0 * S, (near0 + 1.2) * S), (x1 * S, (near0 + 1.2) * S)], fill=(255, 255, 255, 200), width=S)
    for x in np.arange(x0 + start, x1 - 10, rung_dx):            # rung rivets on the near rail
        r = 1.6 * S; yc = (near0 + near1) / 2
        d.ellipse([x * S - r, yc * S - r, x * S + r, yc * S + r], fill=(112, 118, 126, 255))
    grad(x0 - 3, far0 - 1, x0 + 12, near1 + 1, ORANGE)           # end caps
    grad(x1 - 12, far0 - 1, x1 + 3, near1 + 1, ORANGE)
section(150, 872, ROOF - 47, 34, 30)                             # base section, resting on the crossbars
section(188, 906, ROOF - 64, 34, 47)                             # fly section on top
for x in LEGS:                                                    # clamps holding the ladder down
    grad(x - 4, ROOF - 66, x + 4, ROOF - 29, BLACK)
    grad(x - 9, ROOF - 68, x + 9, ROOF - 63, BLACK)
lay = np.array(L.resize((W, H), Image.LANCZOS)).astype(np.float32)
a = cv2.GaussianBlur(lay[..., 3] / 255, (0, 0), .5)[..., None]
rgb = cv2.GaussianBlur(lay[..., :3][..., ::-1], (0, 0), .5)
rgb += np.random.default_rng(2).normal(0, 1.6, rgb.shape).astype(np.float32)
base = cv2.imread('pn_2x1.png').astype(np.float32)
# soft contact shadow on the roof edge under each leg
for x in LEGS:
    base[ROOF - 1:ROOF + 4, x - 20:x + 20] *= np.linspace(.82, 1, 5)[:, None, None]
out = np.clip(base * (1 - a) + rgb * a, 0, 255).astype(np.uint8)
cv2.imwrite('pn_ladder_2x1.png', out)
cv2.imwrite('/tmp/ladder2_zoom.png', cv2.resize(out[15:120, 120:940], None, fx=1.4, fy=1.4, interpolation=cv2.INTER_CUBIC))
