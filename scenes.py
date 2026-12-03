# Scene illustrations for THE DAYMARK (news-image-20261203).
# Each scene is drawn layered (sky / far / mid / foreground / detail) on a
# 2x canvas and downscaled, so edges stay clean at judging size. Only the
# 14 scenes the slate pictures are kept here; the fork's unused scenes
# from the 28 November edition were removed.
from PIL import Image, ImageDraw

SS = 2


def canvas(w, h):
    img = Image.new("RGB", (w * SS, h * SS), (240, 235, 220))
    return img, ImageDraw.Draw(img)


def sky(d, w, h, top, bottom, split=0.62):
    """Two-band sky with a soft horizon glow."""
    W, H = w * SS, h * SS
    for i in range(int(H * split)):
        t = i / max(1, int(H * split))
        c = tuple(int(top[j] + (bottom[j] - top[j]) * t) for j in range(3))
        d.line([(0, i), (W, i)], fill=c)


def sun(d, cx, cy, r, col=(250, 214, 120)):
    d.ellipse([cx * SS - r * SS, cy * SS - r * SS, cx * SS + r * SS,
               cy * SS + r * SS], fill=col)


def hills(d, w, h, base, col):
    W, H = w * SS, h * SS
    pts = [(0, H), (0, int(H * base))]
    for i, f in enumerate([0.94, 1.0, 0.9, 0.98, 0.92, 1.0, 0.95]):
        pts.append((int(W * (i + 1) / 7), int(H * base * f)))
    pts.append((W, H))
    d.polygon(pts, fill=col)


def tower_block(d, x, y, w, h, col, win=(250, 230, 150)):
    d.rectangle([x * SS, y * SS, (x + w) * SS, (y + h) * SS], fill=col)
    step = 7
    for wy in range(int(y) + 5, int(y + h) - 3, step):
        for wx in range(int(x) + 3, int(x + w) - 3, 6):
            d.rectangle([wx * SS, wy * SS, (wx + 2.4) * SS, (wy + 2.6) * SS],
                        fill=win)


def burst(d, cx, cy, r, col=(255, 176, 66), core=(255, 240, 190)):
    import math
    for k in range(12):
        a = k * math.pi / 6
        x2 = cx + r * 1.5 * math.cos(a)
        y2 = cy + r * 1.5 * math.sin(a)
        d.line([(cx * SS, cy * SS), (x2 * SS, y2 * SS)], fill=col,
               width=max(2, SS * 2))
    d.ellipse([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS],
              fill=core)


def smoke(d, cx, cy, col=(70, 66, 70)):
    for dx, dy, r in [(0, 0, 7), (7, -6, 9), (15, -10, 11), (24, -13, 13)]:
        d.ellipse([(cx + dx - r) * SS, (cy + dy - r) * SS,
                   (cx + dx + r) * SS, (cy + dy + r) * SS], fill=col)


def drone(d, cx, cy, s, col=(205, 212, 228)):
    d.line([(cx - s) * SS, (cy - s * 0.6) * SS, (cx + s) * SS,
            (cy + s * 0.6) * SS], fill=col, width=SS * 2)
    d.line([(cx - s) * SS, (cy + s * 0.6) * SS, (cx + s) * SS,
            (cy - s * 0.6) * SS], fill=col, width=SS * 2)
    d.ellipse([(cx - s * 0.38) * SS, (cy - s * 0.32) * SS,
               (cx + s * 0.38) * SS, (cy + s * 0.32) * SS], fill=col)


# ---------------------------------------------------------------- scenes
def s_jerusalem(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (240, 214, 168), (250, 240, 214))
    sun(d, w * 0.5, h * 0.24, 14, (250, 200, 110))
    gy = h * 0.85
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(206, 188, 150))
    # old-city wall + dome
    d.rectangle([0, (gy - h * 0.16) * SS, w * SS, gy * SS], fill=(216, 198, 160))
    for i in range(12):
        d.rectangle([(i * w / 12 + 3) * SS, (gy - h * 0.20) * SS,
                     (i * w / 12 + 10) * SS, (gy - h * 0.16) * SS],
                    fill=(216, 198, 160))
    cx = w * 0.30
    d.pieslice([(cx - w * 0.09) * SS, (gy - h * 0.46) * SS,
                (cx + w * 0.09) * SS, (gy - h * 0.20) * SS], 180, 360,
               fill=(196, 164, 60))
    d.rectangle([(cx - w * 0.09) * SS, (gy - h * 0.33) * SS,
                 (cx + w * 0.09) * SS, (gy - h * 0.16) * SS], fill=(226, 208, 168))
    # two podiums + rotation arrows
    for px, col in [(0.60, (44, 84, 148)), (0.82, (120, 120, 128))]:
        d.rectangle([(w * px - w * 0.055) * SS, (gy - h * 0.20) * SS,
                     (w * px + w * 0.055) * SS, gy * SS], fill=col)
        d.ellipse([(w * px - 6) * SS, (gy - h * 0.30) * SS,
                   (w * px + 6) * SS, (gy - h * 0.215) * SS], fill=(232, 198, 164))
    import math
    acx, acy, ar = w * 0.71, gy - h * 0.42, w * 0.085
    for a0 in (200, 20):
        d.arc([(acx - ar) * SS, (acy - ar * 0.62) * SS, (acx + ar) * SS,
               (acy + ar * 0.62) * SS], a0, a0 + 130, fill=(150, 44, 48),
              width=SS * 3)
    for ang in (330, 150):
        x = acx + ar * math.cos(math.radians(ang))
        y = acy + ar * 0.62 * math.sin(math.radians(ang))
        d.polygon([((x - 6) * SS, y * SS), ((x + 6) * SS, y * SS),
                   (x * SS, (y - 8) * SS)], fill=(150, 44, 48))
    return img.resize((w, h), Image.LANCZOS)


def s_hormuz(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (150, 178, 205), (226, 214, 188), split=0.45)
    sun(d, w * 0.10, h * 0.16, 10)
    d.rectangle([0, h * 0.45 * SS, w * SS, h * SS], fill=(58, 102, 138))
    for i in range(5):
        yy = h * (0.52 + i * 0.09)
        d.line([w * (0.04 + 0.07 * (i % 2)) * SS, yy * SS,
                w * (0.30 + 0.07 * (i % 2)) * SS, yy * SS],
               fill=(120, 168, 196), width=SS * 2)
    # tanker hull + superstructure
    hx, hy = w * 0.30, h * 0.52
    d.polygon([(hx * SS, hy * SS), ((hx + w * 0.52) * SS, hy * SS),
               ((hx + w * 0.46) * SS, (hy + h * 0.20) * SS),
               ((hx + w * 0.05) * SS, (hy + h * 0.20) * SS)],
              fill=(38, 42, 50))
    d.rectangle([hx * SS, (hy - h * 0.10) * SS, (hx + w * 0.52) * SS, hy * SS],
                fill=(176, 42, 48))
    d.rectangle([(hx + w * 0.40) * SS, (hy - h * 0.26) * SS,
                 (hx + w * 0.50) * SS, (hy - h * 0.10) * SS],
                fill=(238, 234, 224))
    # mine with spikes, labelled by a question mark buoy
    import math
    cx, cy, r = w * 0.86, h * 0.66, h * 0.13
    for k in range(8):
        a = k * math.pi / 4
        d.line([cx * SS, cy * SS, (cx + r * 1.7 * math.cos(a)) * SS,
                (cy + r * 1.7 * math.sin(a)) * SS], fill=(30, 32, 38),
               width=SS * 3)
    d.ellipse([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS],
              fill=(30, 32, 38))
    d.ellipse([(cx - r * 0.35) * SS, (cy - r * 0.35) * SS,
               (cx + r * 0.35) * SS, (cy + r * 0.35) * SS], fill=(90, 96, 106))
    return img.resize((w, h), Image.LANCZOS)


def s_kyiv2(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (140, 172, 208), (214, 224, 232))
    sun(d, w * 0.08, h * 0.18, h * 0.09)
    gy = h * 0.88
    for bx, bw, bh, col in [(0.0, 0.13, 0.36, (128, 140, 158)), (0.80, 0.09, 0.30, (134, 144, 160)),
                            (0.88, 0.12, 0.44, (124, 136, 154))]:
        d.rectangle([w * bx * SS, (gy - h * bh) * SS, w * (bx + bw) * SS, gy * SS], fill=col)
    # the embassy: strong stone block with dark windows and columns
    ex, ew = w * 0.20, w * 0.52
    etop = gy - h * 0.72
    d.rectangle([ex * SS, etop * SS, (ex + ew) * SS, gy * SS], fill=(219, 208, 182))
    d.rectangle([ex * SS, (etop - h * 0.05) * SS, (ex + ew) * SS, etop * SS], fill=(168, 156, 128))
    for i in range(4):
        wx = ex + ew * (0.10 + i * 0.24)
        d.rectangle([wx * SS, (etop + h * 0.12) * SS, (wx + ew * 0.13) * SS, (etop + h * 0.30) * SS], fill=(52, 60, 76))
        d.rectangle([wx * SS, (etop + h * 0.36) * SS, (wx + ew * 0.13) * SS, (etop + h * 0.52) * SS], fill=(52, 60, 76))
    for i in range(5):
        cx = ex + ew * (0.08 + i * 0.21)
        d.rectangle([cx * SS, (gy - h * 0.20) * SS, (cx + ew * 0.06) * SS, gy * SS], fill=(188, 176, 148))
    # blast: blackened roof centre-right, burst, thick smoke
    d.polygon([((ex + ew * 0.55) * SS, (etop - h * 0.05) * SS), ((ex + ew) * SS, (etop - h * 0.05) * SS),
               ((ex + ew) * SS, (etop + h * 0.16) * SS), ((ex + ew * 0.72) * SS, (etop + h * 0.10) * SS)], fill=(30, 28, 30))
    burst(d, ex + ew * 0.84, etop - h * 0.12, 13)
    smoke(d, ex + ew * 0.88, etop - h * 0.20, col=(40, 38, 42))
    # German flag, left
    px = w * 0.185
    d.line([px * SS, (gy - h * 0.66) * SS, px * SS, gy * SS], fill=(36, 36, 40), width=max(2, SS))
    fy = gy - h * 0.66
    d.rectangle([px * SS, fy * SS, (px + w * 0.06) * SS, (fy + h * 0.06) * SS], fill=(18, 18, 18))
    d.rectangle([px * SS, (fy + h * 0.06) * SS, (px + w * 0.06) * SS, (fy + h * 0.12) * SS], fill=(214, 0, 0))
    d.rectangle([px * SS, (fy + h * 0.12) * SS, (px + w * 0.06) * SS, (fy + h * 0.18) * SS], fill=(250, 200, 0))
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(110, 106, 98))
    return img.resize((w, h), Image.LANCZOS)
def s_boat(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (148, 176, 204), (212, 222, 228), split=0.30)
    wy = h * 0.30
    d.rectangle([0, wy * SS, w * SS, h * SS], fill=(34, 78, 112))
    for i in range(30):
        x0 = (i * 41) % w
        yy = wy + ((i * 47) % int(h * 0.60))
        d.line([x0 * SS, yy * SS, (x0 + w * 0.045) * SS, yy * SS], fill=(96, 146, 180), width=max(1, SS))
    # capsized hull riding the surface, centre-left
    hx, htop, hbot = w * 0.10, h * 0.52, h * 0.74
    d.polygon([(hx) * SS, hbot * SS, (hx + w * 0.36) * SS, hbot * SS,
               (hx + w * 0.31) * SS, htop * SS, (hx + w * 0.05) * SS, htop * SS], fill=(150, 64, 44))
    d.rectangle([hx * SS, (hbot - h * 0.045) * SS, (hx + w * 0.36) * SS, hbot * SS], fill=(226, 228, 224))
    d.line([(hx + w * 0.05) * SS, htop * SS, (hx + w * 0.31) * SS, htop * SS], fill=(70, 34, 24), width=max(2, SS * 2))
    for i in range(7):
        cx = hx + w * (0.07 + i * 0.036)
        d.ellipse([(cx - 2.6) * SS, (htop - 6) * SS, (cx + 2.6) * SS, (htop - 0.8) * SS], fill=(24, 26, 30))
    # rescue ship, right, larger
    rx = w * 0.60
    d.polygon([(rx) * SS, (h * 0.62) * SS, (rx + w * 0.30) * SS, (h * 0.62) * SS,
               (rx + w * 0.25) * SS, (h * 0.76) * SS, (rx + w * 0.05) * SS, (h * 0.76) * SS], fill=(240, 242, 244))
    d.rectangle([rx * SS, (h * 0.585) * SS, (rx + w * 0.30) * SS, (h * 0.62) * SS], fill=(198, 50, 46))
    d.rectangle([(rx + w * 0.09) * SS, (h * 0.40) * SS, (rx + w * 0.20) * SS, (h * 0.585) * SS], fill=(230, 232, 236))
    d.rectangle([(rx + w * 0.115) * SS, (h * 0.46) * SS, (rx + w * 0.175) * SS, (h * 0.52) * SS], fill=(70, 90, 120))
    d.line([(rx + w * 0.145) * SS, (h * 0.22) * SS, (rx + w * 0.145) * SS, (h * 0.40) * SS], fill=(52, 54, 58), width=max(2, SS))
    cx, cy = w * 0.535, h * 0.70
    d.ellipse([(cx - 8) * SS, (cy - 8) * SS, (cx + 8) * SS, (cy + 8) * SS], outline=(236, 96, 44), width=max(2, SS * 2))
    return img.resize((w, h), Image.LANCZOS)
def s_capitol(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (110, 144, 188), (196, 210, 224))
    gy = h * 0.88
    cx = w * 0.5
    d.rectangle([w * 0.12 * SS, (gy - h * 0.10) * SS, w * 0.88 * SS, gy * SS], fill=(172, 174, 178))
    d.rectangle([w * 0.18 * SS, (gy - h * 0.20) * SS, w * 0.82 * SS, (gy - h * 0.10) * SS], fill=(188, 190, 194))
    for i in range(9):
        px = w * (0.225 + i * 0.062)
        d.rectangle([px * SS, (gy - h * 0.47) * SS, (px + w * 0.028) * SS, (gy - h * 0.20) * SS], fill=(238, 239, 241))
    d.rectangle([w * 0.20 * SS, (gy - h * 0.52) * SS, w * 0.80 * SS, (gy - h * 0.47) * SS], fill=(160, 164, 170))
    d.rectangle([(cx - w * 0.088) * SS, (gy - h * 0.68) * SS, (cx + w * 0.088) * SS, (gy - h * 0.52) * SS], fill=(200, 204, 208))
    d.pieslice([(cx - w * 0.118) * SS, (gy - h * 1.04) * SS, (cx + w * 0.118) * SS, (gy - h * 0.32) * SS],
               180, 360, fill=(148, 164, 182))
    for i in range(-2, 3):
        lx = cx + i * w * 0.038
        d.line([lx * SS, (gy - h * 0.70) * SS, lx * SS, (gy - h * 0.86 + abs(i) * h * 0.028) * SS], fill=(120, 136, 156), width=max(1, SS))
    d.rectangle([(cx - w * 0.013) * SS, (gy - h * 0.88) * SS, (cx + w * 0.013) * SS, (gy - h * 0.80) * SS], fill=(128, 142, 160))
    d.polygon([(cx - w * 0.013) * SS, (gy - h * 0.88) * SS, (cx + w * 0.013) * SS, (gy - h * 0.88) * SS,
               cx * SS, (gy - h * 0.99) * SS], fill=(110, 124, 142))
    px = w * 0.085
    d.line([px * SS, (gy - h * 0.58) * SS, px * SS, gy * SS], fill=(40, 40, 44), width=max(2, SS))
    fy = gy - h * 0.58
    for i in range(5):
        d.rectangle([px * SS, (fy + i * h * 0.024) * SS, (px + w * 0.085) * SS, (fy + (i + 1) * h * 0.024) * SS],
                    fill=(172, 30, 48) if i % 2 == 0 else (242, 242, 242))
    d.rectangle([px * SS, fy * SS, (px + w * 0.038) * SS, (fy + h * 0.048) * SS], fill=(52, 52, 104))
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(96, 100, 92))
    return img.resize((w, h), Image.LANCZOS)

def s_train(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (172, 190, 208), (224, 226, 220), split=0.7)
    gy = h * 0.80
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(150, 60, 52))
    d.rectangle([w * 0.06 * SS, (gy - h * 0.52) * SS, w * 0.78 * SS, (gy - h * 0.06) * SS], fill=(52, 84, 62))
    d.rectangle([w * 0.06 * SS, (gy - h * 0.52) * SS, w * 0.78 * SS, (gy - h * 0.42) * SS], fill=(44, 72, 54))
    for i in range(6):
        wx = w * (0.10 + i * 0.105)
        d.rectangle([wx * SS, (gy - h * 0.38) * SS, (wx + w * 0.06) * SS, (gy - h * 0.24) * SS], fill=(240, 226, 170))
    d.rectangle([w * 0.78 * SS, (gy - h * 0.46) * SS, w * 0.86 * SS, (gy - h * 0.06) * SS], fill=(44, 72, 54))
    for cx in (0.16, 0.34, 0.52, 0.70):
        d.ellipse([(w * cx - 4) * SS, (gy - 4) * SS, (w * cx + 4) * SS, (gy + 4) * SS], fill=(30, 30, 32))
    px = w * 0.93
    d.line([px * SS, (gy - h * 0.66) * SS, px * SS, gy * SS], fill=(40, 40, 44), width=max(1, SS))
    d.rectangle([px * SS, (gy - h * 0.66) * SS, (px + w * 0.055) * SS, (gy - h * 0.44) * SS], fill=(222, 41, 56))
    return img.resize((w, h), Image.LANCZOS)


def s_un(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (160, 182, 204), (222, 226, 224), split=0.7)
    gy = h * 0.86
    d.rectangle([w * 0.10 * SS, (gy - h * 0.58) * SS, w * 0.52 * SS, gy * SS], fill=(206, 210, 214))
    for i in range(5):
        wx = w * (0.14 + i * 0.072)
        d.rectangle([wx * SS, (gy - h * 0.50) * SS, (wx + w * 0.04) * SS, (gy - h * 0.10) * SS], fill=(96, 130, 160))
    # document with scales, right
    d.rectangle([w * 0.62 * SS, (gy - h * 0.62) * SS, w * 0.90 * SS, (gy - h * 0.04) * SS], fill=(246, 244, 236))
    d.line([w * 0.76 * SS, (gy - h * 0.52) * SS, w * 0.76 * SS, (gy - h * 0.30) * SS], fill=(70, 90, 140), width=max(2, SS))
    d.line([w * 0.665 * SS, (gy - h * 0.50) * SS, w * 0.855 * SS, (gy - h * 0.50) * SS], fill=(70, 90, 140), width=max(2, SS))
    for sx in (0.665, 0.855):
        d.polygon([(w * sx - 6) * SS, (gy - h * 0.36) * SS, (w * sx + 6) * SS, (gy - h * 0.36) * SS,
                   (w * sx) * SS, (gy - h * 0.44) * SS], fill=(70, 90, 140))
    d.rectangle([w * 0.70 * SS, (gy - h * 0.24) * SS, w * 0.82 * SS, (gy - h * 0.20) * SS], fill=(120, 130, 150))
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(140, 138, 128))
    return img.resize((w, h), Image.LANCZOS)


def s_nvidia(w, h):
    img, d = canvas(w, h)
    d.rectangle([0, 0, w * SS, h * SS], fill=(52, 54, 66))
    # big screen with a chip
    d.rectangle([w * 0.60 * SS, h * 0.10 * SS, w * 0.94 * SS, h * 0.62 * SS], fill=(24, 60, 40))
    cx, cy = w * 0.77, h * 0.36
    d.rectangle([(cx - 9) * SS, (cy - 9) * SS, (cx + 9) * SS, (cy + 9) * SS], fill=(118, 200, 90))
    for i in range(-1, 2):
        d.line([(cx + i * 6) * SS, (cy - 13) * SS, (cx + i * 6) * SS, (cy - 9) * SS], fill=(160, 220, 140), width=SS)
        d.line([(cx + i * 6) * SS, (cy + 9) * SS, (cx + i * 6) * SS, (cy + 13) * SS], fill=(160, 220, 140), width=SS)
    # hearing desk + seated figures
    d.rectangle([w * 0.04 * SS, h * 0.66 * SS, w * 0.96 * SS, h * 0.78 * SS], fill=(96, 70, 48))
    for i, fx in enumerate((0.12, 0.26, 0.40)):
        d.ellipse([(w * fx - 4.5) * SS, (h * 0.46) * SS, (w * fx + 4.5) * SS, (h * 0.46 + 9) * SS], fill=(222, 196, 168))
        d.rectangle([(w * fx - 5) * SS, (h * 0.56) * SS, (w * fx + 5) * SS, (h * 0.66) * SS], fill=(40, 42, 54))
    d.rectangle([0, h * 0.86 * SS, w * SS, h * SS], fill=(38, 38, 46))
    return img.resize((w, h), Image.LANCZOS)


def s_niger(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (226, 178, 110), (238, 208, 150), split=0.72)
    sun(d, w * 0.84, h * 0.26, h * 0.13, col=(244, 190, 96))
    gy = h * 0.78
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(178, 138, 88))
    for hx, hw2 in ((0.10, 0.16), (0.34, 0.13), (0.58, 0.15)):
        d.rectangle([w * hx * SS, (gy - h * 0.30) * SS, w * (hx + hw2) * SS, gy * SS], fill=(196, 164, 116))
        d.polygon([(w * (hx - 0.02)) * SS, (gy - h * 0.30) * SS, (w * (hx + hw2 + 0.02)) * SS, (gy - h * 0.30) * SS,
                   (w * (hx + hw2 / 2)) * SS, (gy - h * 0.58) * SS], fill=(150, 116, 70))
    smoke(d, w * 0.80, gy - h * 0.30, col=(90, 84, 78))
    return img.resize((w, h), Image.LANCZOS)


def s_kivu(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (168, 196, 210), (226, 230, 216), split=0.5)
    hills(d, w, h, 0.52, (96, 138, 92))
    gy = h * 0.84
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(150, 128, 92))
    # a line of small figures with bundles crossing the frame
    for i in range(6):
        fx = w * (0.10 + i * 0.13)
        fy = gy - h * 0.06 - (i % 2) * 1.5
        d.ellipse([(fx - 3) * SS, (fy - 12) * SS, (fx + 3) * SS, (fy - 6) * SS], fill=(36, 34, 36))
        d.rectangle([(fx - 2.4) * SS, (fy - 6) * SS, (fx + 2.4) * SS, (fy + 4) * SS], fill=(48, 44, 48))
        d.rectangle([(fx + 3) * SS, (fy - 11) * SS, (fx + 8) * SS, (fy - 5) * SS], fill=(200, 118, 56))
    return img.resize((w, h), Image.LANCZOS)


def s_zapo(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (164, 186, 204), (224, 228, 224), split=0.66)
    gy = h * 0.84
    # cooling tower
    tx = w * 0.16
    d.polygon([(tx) * SS, gy * SS, (tx + w * 0.20) * SS, gy * SS,
               (tx + w * 0.155) * SS, (gy - h * 0.62) * SS, (tx + w * 0.045) * SS, (gy - h * 0.62) * SS], fill=(196, 198, 200))
    d.ellipse([(tx + w * 0.045) * SS, (gy - h * 0.68) * SS, (tx + w * 0.155) * SS, (gy - h * 0.56) * SS], fill=(168, 170, 174))
    # reactor block
    d.rectangle([w * 0.46 * SS, (gy - h * 0.40) * SS, w * 0.78 * SS, gy * SS], fill=(176, 178, 182))
    d.rectangle([w * 0.46 * SS, (gy - h * 0.46) * SS, w * 0.78 * SS, (gy - h * 0.40) * SS], fill=(150, 152, 158))
    # power lines
    for px in (0.86, 0.95):
        d.line([w * px * SS, (gy - h * 0.55) * SS, w * px * SS, gy * SS], fill=(70, 72, 78), width=max(1, SS))
        d.line([w * (px - 0.045) * SS, (gy - h * 0.50) * SS, w * (px + 0.045) * SS, (gy - h * 0.50) * SS], fill=(70, 72, 78), width=max(1, SS))
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(128, 130, 122))
    return img.resize((w, h), Image.LANCZOS)


def s_india(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (170, 190, 210), (226, 228, 220), split=0.62)
    gy = h * 0.86
    cx = w * 0.5
    # circular colonnade (Sansad Bhavan)
    d.rectangle([w * 0.16 * SS, (gy - h * 0.34) * SS, w * 0.84 * SS, gy * SS], fill=(216, 196, 164))
    for i in range(11):
        px = w * (0.185 + i * 0.058)
        d.rectangle([px * SS, (gy - h * 0.34) * SS, (px + w * 0.024) * SS, gy * SS], fill=(188, 164, 128))
    d.rectangle([w * 0.14 * SS, (gy - h * 0.40) * SS, w * 0.86 * SS, (gy - h * 0.34) * SS], fill=(198, 174, 138))
    d.pieslice([(cx - w * 0.13) * SS, (gy - h * 0.78) * SS, (cx + w * 0.13) * SS, (gy - h * 0.18) * SS], 180, 360, fill=(206, 182, 146))
    # tricolour on top
    d.line([cx * SS, (gy - h * 0.70) * SS, cx * SS, (gy - h * 0.44) * SS], fill=(60, 58, 56), width=max(1, SS))
    fy = gy - h * 0.70
    d.rectangle([cx * SS, fy * SS, (cx + w * 0.075) * SS, (fy + h * 0.075) * SS], fill=(244, 140, 60))
    d.rectangle([cx * SS, (fy + h * 0.075) * SS, (cx + w * 0.075) * SS, (fy + h * 0.15) * SS], fill=(246, 246, 244))
    d.rectangle([cx * SS, (fy + h * 0.15) * SS, (cx + w * 0.075) * SS, (fy + h * 0.225) * SS], fill=(60, 140, 70))
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(140, 134, 118))
    return img.resize((w, h), Image.LANCZOS)


def s_myanmar(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (166, 190, 208), (224, 228, 218), split=0.55)
    hills(d, w, h, 0.55, (110, 146, 100))
    gy = h * 0.82
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(104, 102, 98))
    d.line([0, (gy + h * 0.06) * SS, w * SS, (gy + h * 0.06) * SS], fill=(230, 226, 200), width=max(1, SS))
    # bus tilted off the road shoulder
    bx, by = w * 0.30, gy - h * 0.06
    d.rectangle([bx * SS, (by - h * 0.40) * SS, (bx + w * 0.42) * SS, by * SS], fill=(214, 120, 44))
    d.rectangle([bx * SS, (by - h * 0.40) * SS, (bx + w * 0.42) * SS, (by - h * 0.30) * SS], fill=(240, 200, 90))
    for i in range(5):
        wx = bx + w * (0.04 + i * 0.078)
        d.rectangle([wx * SS, (by - h * 0.27) * SS, (wx + w * 0.05) * SS, (by - h * 0.14) * SS], fill=(70, 84, 100))
    for cx in (0.38, 0.64):
        d.ellipse([(w * cx - 4) * SS, (by - 3) * SS, (w * cx + 4) * SS, (by + 5) * SS], fill=(30, 30, 32))
    return img.resize((w, h), Image.LANCZOS)


SCENES = {'jerusalem': s_jerusalem, 'hormuz': s_hormuz}
SCENES.update({'kyiv2': s_kyiv2, 'boat': s_boat, 'train': s_train,
               'capitol': s_capitol, 'un': s_un,
               'nvidia': s_nvidia, 'niger': s_niger, 'kivu': s_kivu,
               'zapo': s_zapo, 'india': s_india, 'myanmar': s_myanmar})


def s_clipper(w, h):
    # Europa Clipper at its Earth gravity-assist: gold bus, white dish,
    # dark solar wings, the Earth's limb below. Drawn for the mid strip,
    # so the silhouette carries the story at 40 px tall.
    img, d = canvas(w, h)
    d.rectangle([0, 0, w * SS, h * SS], fill=(10, 16, 34))
    for i in range(26):
        sx, sy = (i * 53) % w, (i * 31) % int(h * 0.8)
        d.ellipse([sx * SS, sy * SS, (sx + 1.4) * SS, (sy + 1.4) * SS], fill=(214, 222, 238))
    # Earth limb along the bottom
    d.ellipse([(-w * 0.25) * SS, (h * 0.52) * SS, (w * 1.25) * SS, (h * 1.9) * SS], fill=(52, 102, 168))
    d.arc([(-w * 0.25) * SS, (h * 0.52) * SS, (w * 1.25) * SS, (h * 1.9) * SS], 180, 360, fill=(150, 196, 240), width=max(2, SS * 2))
    # the spacecraft: gold body, big dish, dark solar wings
    cx, cy = w * 0.52, h * 0.40
    d.rectangle([(cx - w * 0.30) * SS, (cy - h * 0.10) * SS, (cx - w * 0.045) * SS, (cy + h * 0.10) * SS], fill=(38, 52, 96))
    d.rectangle([(cx + w * 0.045) * SS, (cy - h * 0.10) * SS, (cx + w * 0.30) * SS, (cy + h * 0.10) * SS], fill=(38, 52, 96))
    d.rectangle([(cx - w * 0.035) * SS, (cy - h * 0.15) * SS, (cx + w * 0.035) * SS, (cy + h * 0.15) * SS], fill=(216, 164, 60))
    d.ellipse([(cx - w * 0.085) * SS, (cy - h * 0.46) * SS, (cx + w * 0.085) * SS, (cy - h * 0.10) * SS], fill=(232, 234, 238))
    d.ellipse([(cx - w * 0.055) * SS, (cy - h * 0.40) * SS, (cx + w * 0.055) * SS, (cy - h * 0.16) * SS], fill=(188, 194, 204))
    return img.resize((w, h), Image.LANCZOS)


SCENES.update({'kyiv2': s_kyiv2, 'boat': s_boat, 'train': s_train,
               'capitol': s_capitol, 'clipper': s_clipper, 'un': s_un,
               'nvidia': s_nvidia, 'niger': s_niger, 'kivu': s_kivu,
               'zapo': s_zapo, 'india': s_india, 'myanmar': s_myanmar})
