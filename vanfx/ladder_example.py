import cv2, numpy as np
from PIL import Image, ImageDraw
S = 4
W, H = 1280, 640
layer = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0))
d = ImageDraw.Draw(layer)
def grad_rect(x0, y0, x1, y1, stops):
    # vertical gradient (list of (t, rgb)), drawn row by row at 4x
    Y0, Y1 = int(y0 * S), int(y1 * S)
    for Y in range(Y0, Y1):
        t = (Y - Y0) / max(Y1 - Y0 - 1, 1)
        for (ta, ca), (tb, cb) in zip(stops, stops[1:]):
            if ta <= t <= tb:
                u = (t - ta) / max(tb - ta, 1e-6)
                c = tuple(int(ca[i] + (cb[i] - ca[i]) * u) for i in range(3)); break
        d.line([(x0 * S, Y), (x1 * S, Y)], fill=c + (255,))
ALU = [(0, (236, 239, 242)), (.18, (214, 219, 224)), (.6, (172, 178, 186)), (.9, (126, 132, 140)), (1, (88, 93, 100))]
DARK = [(0, (70, 74, 80)), (.25, (44, 47, 52)), (1, (22, 24, 28))]
ORANGE = [(0, (255, 150, 70)), (.4, (236, 108, 34)), (1, (176, 70, 18))]
ROOF = 99
# rack towers and crossbar ends
for x in (222, 482, 742):
    grad_rect(x - 9, ROOF - 19, x + 9, ROOF + 1, DARK)            # tower
    grad_rect(x - 13, ROOF - 23, x + 13, ROOF - 16, DARK)         # crossbar seen end-on
    grad_rect(x - 12, ROOF - 1, x + 12, ROOF + 2, [(0, (40, 42, 46)), (1, (60, 62, 66))])  # foot on the roof
# extension ladder lying on the rack: base section, fly section on top
def rail(x0, x1, y0, y1, rung_from):
    grad_rect(x0, y0, x1, y1, ALU)
    yc = (y0 + y1) / 2
    for x in np.arange(rung_from, x1 - 14, 48):                     # rung rivets along the rail
        r = 2.1 * S
        d.ellipse([x * S - r, yc * S - r, x * S + r, yc * S + r], fill=(96, 101, 108, 255))
        d.ellipse([x * S - r * .45, (yc - .6) * S - r * .45, x * S + r * .45, (yc - .6) * S + r * .45], fill=(205, 210, 215, 255))
    grad_rect(x0 - 2, y0 - 1, x0 + 11, y1 + 1, ORANGE)              # end caps
    grad_rect(x1 - 11, y0 - 1, x1 + 2, y1 + 1, ORANGE)
rail(150, 862, ROOF - 37, ROOF - 23, 178)      # base section
rail(196, 892, ROOF - 51, ROOF - 38, 222)      # fly section
small = layer.resize((W, H), Image.LANCZOS)
lay = np.array(small).astype(np.float32)
a = cv2.GaussianBlur(lay[..., 3] / 255, (0, 0), .45)[..., None]
rgb = cv2.GaussianBlur(lay[..., :3][..., ::-1], (0, 0), .45)
base = cv2.imread('pn_2x1.png').astype(np.float32)
out = base * (1 - a) + rgb * a
cv2.imwrite('pn_ladder_2x1.png', np.clip(out, 0, 255).astype(np.uint8))
cv2.imwrite('nvn-passenger.webp', np.clip(out, 0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 82])
cv2.imwrite('/tmp/ladder_zoom.png', np.clip(out, 0, 255).astype(np.uint8)[20:200, 100:960])
