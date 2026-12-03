# Scene illustrations for THE SATURDAY LEDGER (news-image-20261128).
# Each scene is drawn layered (sky / far / mid / foreground / detail) on a
# 2x canvas and downscaled, so edges stay clean at judging size.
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
def s_kunar(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (168, 196, 224), (238, 226, 196))
    sun(d, w * 0.82, h * 0.2, 13)
    hills(d, w, h, 0.52, (128, 148, 128))
    hills(d, w, h, 0.66, (96, 118, 96))
    gy = h * 0.86
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(172, 156, 120))
    # school: long block, blue roof, flag
    sx, sy, sw, sh = w * 0.06, gy - h * 0.30, w * 0.44, h * 0.30
    d.rectangle([sx * SS, sy * SS, (sx + sw) * SS, gy * SS], fill=(238, 230, 208))
    d.polygon([(sx - 4) * SS, sy * SS, (sx + sw + 4) * SS, sy * SS,
               (sx + sw * 0.72) * SS, (sy - h * 0.10) * SS,
               (sx + sw * 0.28) * SS, (sy - h * 0.10) * SS], fill=(44, 84, 148))
    for i in range(5):
        wx = sx + 8 + i * (sw - 14) / 5
        d.rectangle([wx * SS, (sy + sh * 0.3) * SS, (wx + 9) * SS,
                     (sy + sh * 0.62) * SS], fill=(70, 96, 128))
    d.line([(sx + sw * 0.5) * SS, (sy - h * 0.10) * SS,
            (sx + sw * 0.5) * SS, (sy - h * 0.24) * SS], fill=(40, 40, 40), width=SS * 2)
    d.polygon([(sx + sw * 0.5) * SS, (sy - h * 0.24) * SS,
               (sx + sw * 0.5 + 13) * SS, (sy - h * 0.20) * SS,
               (sx + sw * 0.5) * SS, (sy - h * 0.16) * SS], fill=(190, 40, 44))
    d.text((sx + 6 * SS / SS, (sy + sh * 0.72) * SS), "", fill=(0, 0, 0))
    # depot with blast
    dx0, dy0 = w * 0.60, gy - h * 0.20
    d.rectangle([dx0 * SS, dy0 * SS, (dx0 + w * 0.20) * SS, gy * SS],
                fill=(150, 138, 116))
    d.polygon([(dx0 - 3) * SS, dy0 * SS, (dx0 + w * 0.20 + 3) * SS, dy0 * SS,
               (dx0 + w * 0.10) * SS, (dy0 - h * 0.08) * SS], fill=(96, 88, 74))
    burst(d, dx0 + w * 0.10, dy0 - h * 0.06, 11)
    smoke(d, dx0 + w * 0.13, dy0 - h * 0.16, (88, 82, 84))
    # ambulance foreground
    ax, ay = w * 0.60, gy + h * 0.02
    d.rectangle([ax * SS, ay * SS, (ax + w * 0.30) * SS, (ay + h * 0.10) * SS],
                fill=(246, 246, 244), outline=(150, 150, 150), width=SS)
    d.rectangle([(ax + w * 0.02) * SS, (ay - h * 0.055) * SS,
                 (ax + w * 0.13) * SS, ay * SS], fill=(246, 246, 244),
                outline=(150, 150, 150), width=SS)
    d.rectangle([(ax + w * 0.145) * SS, (ay + h * 0.028) * SS,
                 (ax + w * 0.175) * SS, (ay + h * 0.075) * SS], fill=(200, 40, 44))
    d.rectangle([(ax + w * 0.155) * SS, (ay + h * 0.018) * SS,
                 (ax + w * 0.165) * SS, (ay + h * 0.085) * SS], fill=(200, 40, 44))
    for wx in (ax + w * 0.06, ax + w * 0.24):
        d.ellipse([(wx - 5) * SS, (ay + h * 0.085) * SS, (wx + 5) * SS,
                   (ay + h * 0.135) * SS], fill=(40, 40, 44))
    return img.resize((w, h), Image.LANCZOS)


def s_taipei(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (150, 188, 228), (240, 230, 200))
    sun(d, w * 0.12, h * 0.18, 12)
    hills(d, w, h, 0.60, (140, 164, 140))
    gy = h * 0.88
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(196, 188, 168))
    # skyline
    for x, bw, bh, c in [(0.03, 0.10, 0.34, (104, 122, 148)),
                         (0.16, 0.08, 0.26, (122, 138, 160)),
                         (0.68, 0.09, 0.30, (110, 128, 152)),
                         (0.80, 0.11, 0.38, (96, 116, 144)),
                         (0.93, 0.06, 0.24, (122, 138, 160))]:
        tower_block(d, w * x, gy - h * bh, w * bw, h * bh, c)
    # Taipei 101: stacked tiers + spire
    cx = w * 0.52
    base = gy
    tierw = w * 0.085
    for i in range(5):
        th = h * 0.075
        tw_ = tierw * (1 - i * 0.07)
        d.rectangle([(cx - tw_ / 2) * SS, (base - th * (i + 1)) * SS,
                     (cx + tw_ / 2) * SS, (base - th * i) * SS],
                    fill=(88, 128, 116), outline=(60, 92, 84), width=SS)
    d.line([cx * SS, (base - h * 0.375) * SS, cx * SS, (base - h * 0.52) * SS],
           fill=(60, 92, 84), width=SS * 2)
    # ballot box foreground with check slip
    bx, by, bw, bh = w * 0.08, gy - h * 0.02, w * 0.30, h * 0.16
    d.rectangle([bx * SS, by * SS, (bx + bw) * SS, (by + bh) * SS],
                fill=(176, 42, 48))
    d.rectangle([(bx + bw * 0.12) * SS, (by - h * 0.10) * SS,
                 (bx + bw * 0.88) * SS, by * SS], fill=(248, 246, 238),
                outline=(160, 160, 160), width=SS)
    d.line([(bx + bw * 0.30) * SS, (by - h * 0.055) * SS,
            (bx + bw * 0.46) * SS, (by - h * 0.015) * SS], fill=(30, 122, 62),
           width=SS * 3)
    d.line([(bx + bw * 0.46) * SS, (by - h * 0.015) * SS,
            (bx + bw * 0.74) * SS, (by - h * 0.095) * SS], fill=(30, 122, 62),
           width=SS * 3)
    d.text(((bx + bw * 0.30) * SS, (by + bh * 0.28) * SS), "", fill=(255, 255, 255))
    # bunting: blue and green flags
    for i, col in enumerate([(36, 78, 160), (30, 140, 76)] * 4):
        fx = w * (0.60 + i * 0.045)
        d.polygon([(fx) * SS, (h * 0.06) * SS, (fx + w * 0.035) * SS,
                   (h * 0.06) * SS, (fx + w * 0.017) * SS, (h * 0.16) * SS],
                  fill=col)
    d.line([w * 0.595 * SS, h * 0.055 * SS, w * 0.975 * SS, h * 0.055 * SS],
           fill=(90, 90, 90), width=SS)
    return img.resize((w, h), Image.LANCZOS)


def s_kyiv(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (16, 22, 44), (58, 62, 92), split=0.9)
    # stars
    for i in range(40):
        x = (i * 67) % int(w)
        y = (i * 37) % int(h * 0.5)
        d.point((x * SS, y * SS), fill=(220, 224, 240))
    gy = h * 0.84
    # city silhouette
    for x, bw, bh in [(0.0, 0.14, 0.22), (0.15, 0.10, 0.30), (0.27, 0.13, 0.18),
                      (0.62, 0.11, 0.26), (0.75, 0.10, 0.34), (0.87, 0.13, 0.22)]:
        tower_block(d, w * x, gy - h * bh, w * bw, h * bh, (24, 28, 46),
                    win=(250, 214, 130))
    # dome
    d.pieslice([(w * 0.44) * SS, (gy - h * 0.34) * SS, (w * 0.58) * SS,
                (gy - h * 0.10) * SS], 180, 360, fill=(30, 34, 54))
    d.rectangle([(w * 0.44) * SS, (gy - h * 0.22) * SS, (w * 0.58) * SS,
                 gy * SS], fill=(24, 28, 46))
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(14, 16, 28))
    # drone swarm + tracers
    for cx, cy, s in [(0.15, 0.22, 13), (0.31, 0.14, 10), (0.45, 0.26, 14),
                      (0.61, 0.16, 10), (0.75, 0.24, 12), (0.88, 0.13, 9)]:
        drone(d, w * cx, h * cy, s, (200, 206, 224))
    for x0, x1 in [(0.06, 0.30), (0.55, 0.74), (0.80, 0.44)]:
        d.line([(w * x0) * SS, gy * SS, (w * x1) * SS, h * 0.22 * SS],
               fill=(255, 196, 90), width=SS * 2)
    burst(d, w * 0.30, h * 0.22, 7, col=(255, 170, 80))
    burst(d, w * 0.74, h * 0.24, 6, col=(255, 170, 80))
    return img.resize((w, h), Image.LANCZOS)


def s_moebye(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (240, 205, 160), (250, 236, 205))
    sun(d, w * 0.85, h * 0.22, 13, (250, 190, 110))
    hills(d, w, h, 0.55, (150, 156, 116))
    gy = h * 0.85
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(188, 170, 128))
    # village houses
    for x, hw_, hh_ in [(0.05, 0.16, 0.20), (0.66, 0.15, 0.18), (0.83, 0.13, 0.15)]:
        d.rectangle([(w * x) * SS, (gy - h * hh_) * SS, (w * (x + hw_)) * SS,
                     gy * SS], fill=(232, 220, 192))
        d.polygon([(w * (x - 0.015)) * SS, (gy - h * hh_) * SS,
                   (w * (x + hw_ + 0.015)) * SS, (gy - h * hh_) * SS,
                   (w * (x + hw_ / 2)) * SS, (gy - h * (hh_ + 0.09)) * SS],
                  fill=(150, 96, 60))
    # wedding arch with flowers
    ax = w * 0.40
    for lx in (ax, ax + w * 0.20):
        d.line([lx * SS, gy * SS, lx * SS, (gy - h * 0.34) * SS],
               fill=(110, 84, 52), width=SS * 3)
    d.line([ax * SS, (gy - h * 0.34) * SS, (ax + w * 0.20) * SS,
            (gy - h * 0.34) * SS], fill=(110, 84, 52), width=SS * 3)
    for i in range(7):
        fx = ax + i * w * 0.033
        col = (216, 84, 110) if i % 2 else (250, 240, 235)
        d.ellipse([(fx - 4) * SS, (gy - h * 0.36) * SS, (fx + 4) * SS,
                   (gy - h * 0.30) * SS], fill=col)
    # falling bomb + burst where the smoke rises
    bx2, by2 = w * 0.30, h * 0.13
    d.polygon([(bx2 - 3) * SS, (by2 - 9) * SS, (bx2 + 3) * SS, (by2 - 9) * SS,
               (bx2 + 3) * SS, (by2 + 5) * SS, (bx2) * SS, (by2 + 10) * SS,
               (bx2 - 3) * SS, (by2 + 5) * SS], fill=(52, 54, 62))
    d.polygon([(bx2 - 7) * SS, (by2 - 13) * SS, (bx2 + 7) * SS, (by2 - 13) * SS,
               (bx2 + 3) * SS, (by2 - 8) * SS, (bx2 - 3) * SS, (by2 - 8) * SS],
              fill=(52, 54, 62))
    d.line([(bx2 - 10) * SS, (by2 - 16) * SS, (bx2 + 14) * SS,
            (by2 + 14) * SS], fill=(200, 90, 60), width=SS)
    burst(d, w * 0.70, gy - h * 0.10, 6, col=(230, 120, 50))
    smoke(d, w * 0.76, gy - h * 0.18, (128, 122, 124))
    return img.resize((w, h), Image.LANCZOS)


def s_melbourne(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (158, 192, 226), (242, 232, 204))
    sun(d, w * 0.14, h * 0.18, 12)
    gy = h * 0.86
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(178, 172, 158))
    for x, bw, bh, c in [(0.02, 0.10, 0.36, (108, 126, 150)),
                         (0.15, 0.08, 0.26, (126, 142, 162)),
                         (0.70, 0.09, 0.32, (102, 120, 146)),
                         (0.82, 0.12, 0.42, (94, 112, 140)),
                         (0.95, 0.05, 0.26, (126, 142, 162))]:
        tower_block(d, w * x, gy - h * bh, w * bw, h * bh, c)
    # parliament dome centre
    cx = w * 0.46
    d.rectangle([(cx - w * 0.11) * SS, (gy - h * 0.20) * SS,
                 (cx + w * 0.11) * SS, gy * SS], fill=(226, 214, 188))
    d.pieslice([(cx - w * 0.075) * SS, (gy - h * 0.40) * SS,
                (cx + w * 0.075) * SS, (gy - h * 0.16) * SS], 180, 360,
               fill=(64, 110, 92))
    d.rectangle([(cx - 2) * SS, (gy - h * 0.44) * SS, (cx + 2) * SS,
                 (gy - h * 0.36) * SS], fill=(64, 110, 92))
    for i in range(5):
        wx = cx - w * 0.09 + i * w * 0.04
        d.rectangle([wx * SS, (gy - h * 0.13) * SS, (wx + w * 0.018) * SS,
                     gy * SS], fill=(196, 184, 158))
    # blue wave foreground right
    pts = [(w * 0.60, gy + h * 0.10), (w * 0.70, gy - h * 0.02),
           (w * 0.80, gy + h * 0.08), (w * 0.90, gy - h * 0.03),
           (w * 1.0, gy + h * 0.06), (w * 1.0, h), (w * 0.60, h)]
    d.polygon([(x * SS, y * SS) for x, y in pts], fill=(44, 92, 168))

    # ballot box with red X slip, foreground on the wave
    bx, by, bw, bh = w * 0.63, gy - h * 0.13, w * 0.27, h * 0.15
    d.rectangle([bx * SS, by * SS, (bx + bw) * SS, (by + bh) * SS],
                fill=(52, 92, 160))
    d.rectangle([(bx + bw * 0.14) * SS, (by - h * 0.11) * SS,
                 (bx + bw * 0.86) * SS, by * SS], fill=(248, 246, 238),
                outline=(160, 160, 160), width=SS)
    d.line([(bx + bw * 0.30) * SS, (by - h * 0.095) * SS,
            (bx + bw * 0.68) * SS, (by - h * 0.02) * SS], fill=(196, 40, 44),
           width=SS * 3)
    d.line([(bx + bw * 0.68) * SS, (by - h * 0.095) * SS,
            (bx + bw * 0.30) * SS, (by - h * 0.02) * SS], fill=(196, 40, 44),
           width=SS * 3)
    return img.resize((w, h), Image.LANCZOS)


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


def s_riyadh(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (24, 30, 58), (84, 74, 84), split=0.9)
    for i in range(30):
        d.point((((i * 53) % int(w)) * SS, ((i * 29) % int(h * 0.45)) * SS),
                fill=(215, 220, 238))
    gy = h * 0.86
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(120, 100, 78))
    for x, bw, bh in [(0.04, 0.09, 0.30), (0.16, 0.07, 0.22), (0.72, 0.08, 0.26),
                      (0.83, 0.11, 0.36)]:
        tower_block(d, w * x, gy - h * bh, w * bw, h * bh, (30, 34, 54),
                    win=(250, 220, 140))
    # Kingdom-Centre-like tower with arch
    cx = w * 0.48
    d.polygon([(cx - w * 0.07) * SS, gy * SS, (cx - w * 0.045) * SS,
               (gy - h * 0.52) * SS, (cx + w * 0.045) * SS, (gy - h * 0.52) * SS,
               (cx + w * 0.07) * SS, gy * SS], fill=(34, 38, 60))
    d.pieslice([(cx - w * 0.038) * SS, (gy - h * 0.52) * SS,
                (cx + w * 0.038) * SS, (gy - h * 0.30) * SS], 0, 180,
               fill=(24, 30, 58))
    # missile trail + intercept burst
    d.line([(w * 0.06) * SS, (h * 0.10) * SS, (w * 0.40) * SS,
            (h * 0.34) * SS], fill=(255, 190, 100), width=SS * 2)
    d.line([(w * 0.88) * SS, gy * SS, (w * 0.46) * SS, (h * 0.38) * SS],
           fill=(170, 220, 255), width=SS * 2)
    burst(d, w * 0.43, h * 0.36, 10)
    return img.resize((w, h), Image.LANCZOS)


def s_falklands(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (170, 198, 224), (238, 234, 210), split=0.45)
    # sea
    d.rectangle([0, (h * 0.45) * SS, w * SS, h * SS], fill=(52, 104, 148))
    for i in range(9):
        y = h * (0.55 + i * 0.05)
        d.line([(w * (0.04 + (i % 3) * 0.06)) * SS, y * SS,
                (w * (0.30 + (i % 3) * 0.06)) * SS, y * SS],
               fill=(120, 176, 210), width=SS)
        d.line([(w * 0.62) * SS, y * SS, (w * 0.92) * SS, y * SS],
               fill=(120, 176, 210), width=SS)
    # oil rig centre
    cx, deck = w * 0.47, h * 0.52
    d.rectangle([(cx - w * 0.17) * SS, deck * SS, (cx + w * 0.17) * SS,
                 (deck + h * 0.05) * SS], fill=(60, 64, 72))
    for lx in (-0.14, -0.05, 0.05, 0.14):
        d.line([(cx + w * lx) * SS, (deck + h * 0.05) * SS,
                (cx + w * lx * 0.8) * SS, (h * 0.92) * SS],
               fill=(60, 64, 72), width=SS * 2)
    d.rectangle([(cx - w * 0.03) * SS, (deck - h * 0.24) * SS,
                 (cx + w * 0.03) * SS, deck * SS], fill=(80, 84, 94))
    d.polygon([(cx - w * 0.05) * SS, (deck - h * 0.24) * SS,
               (cx + w * 0.05) * SS, (deck - h * 0.24) * SS, cx * SS,
               (deck - h * 0.33) * SS], fill=(176, 42, 48))
    burst(d, cx, deck - h * 0.36, 5, col=(255, 150, 50))
    # gavel left foreground
    gx, gy2 = w * 0.13, h * 0.80
    d.line([(gx - 12) * SS, (gy2 - 12) * SS, (gx + 12) * SS, (gy2 + 12) * SS],
           fill=(120, 84, 44), width=SS * 5)
    d.rectangle([(gx + 4) * SS, (gy2 - 20) * SS, (gx + 18) * SS,
                 (gy2 - 6) * SS], fill=(150, 108, 56))
    d.rectangle([(w * 0.03) * SS, (h * 0.86) * SS, (w * 0.24) * SS,
                 (h * 0.90) * SS], fill=(120, 84, 44))
    return img.resize((w, h), Image.LANCZOS)


def s_blackfriday(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (206, 216, 232), (246, 240, 224), split=0.35)
    gy = h * 0.88
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(168, 160, 148))
    # storefront
    d.rectangle([(w * 0.05) * SS, (h * 0.22) * SS, (w * 0.62) * SS, gy * SS],
                fill=(238, 232, 216))
    d.polygon([(w * 0.03) * SS, (h * 0.22) * SS, (w * 0.64) * SS, (h * 0.22) * SS,
               (w * 0.58) * SS, (h * 0.12) * SS, (w * 0.09) * SS, (h * 0.12) * SS],
              fill=(176, 42, 48))
    for i in range(3):
        wx = w * (0.10 + i * 0.17)
        d.rectangle([wx * SS, (h * 0.34) * SS, (wx + w * 0.13) * SS,
                     (h * 0.62) * SS], fill=(120, 160, 196))
        d.rectangle([(wx + w * 0.035) * SS, (h * 0.42) * SS,
                     (wx + w * 0.095) * SS, (h * 0.54) * SS],
                    fill=(250, 214, 90), outline=(176, 42, 48), width=SS)
    # rising chart right
    pts = [(0.68, 0.78), (0.76, 0.66), (0.83, 0.70), (0.90, 0.50), (0.97, 0.34)]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        d.line([(w * x1) * SS, (h * y1) * SS, (w * x2) * SS, (h * y2) * SS],
               fill=(30, 122, 62), width=SS * 4)
    d.polygon([(w * 0.97) * SS, (h * 0.34) * SS, (w * 0.90) * SS,
               (h * 0.36) * SS, (w * 0.955) * SS, (h * 0.44) * SS],
              fill=(30, 122, 62))
    return img.resize((w, h), Image.LANCZOS)


def s_crete(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (168, 200, 228), (244, 236, 208), split=0.4)
    sun(d, w * 0.86, h * 0.16, 11)
    hills(d, w, h, 0.42, (168, 158, 128))
    d.rectangle([0, (h * 0.48) * SS, w * SS, h * SS], fill=(46, 102, 152))
    for i in range(8):
        y = h * (0.58 + i * 0.05)
        d.line([(w * (0.05 + (i % 4) * 0.05)) * SS, y * SS,
                (w * (0.26 + (i % 4) * 0.05)) * SS, y * SS],
               fill=(130, 184, 214), width=SS)
    # rescue boat
    bx, by = w * 0.34, h * 0.66
    d.polygon([(bx - w * 0.20) * SS, by * SS, (bx + w * 0.22) * SS, by * SS,
               (bx + w * 0.14) * SS, (by + h * 0.13) * SS,
               (bx - w * 0.12) * SS, (by + h * 0.13) * SS], fill=(240, 240, 238))
    d.rectangle([(bx - w * 0.20) * SS, by * SS, (bx + w * 0.22) * SS,
                 (by + h * 0.035) * SS], fill=(216, 84, 40))
    d.rectangle([(bx - w * 0.02) * SS, (by - h * 0.13) * SS,
                 (bx + w * 0.12) * SS, by * SS], fill=(248, 248, 246))
    d.rectangle([(bx + w * 0.005) * SS, (by - h * 0.105) * SS,
                 (bx + w * 0.06) * SS, (by - h * 0.05) * SS], fill=(90, 130, 170))
    d.line([(bx + w * 0.05) * SS, (by - h * 0.13) * SS,
            (bx + w * 0.05) * SS, (by - h * 0.22) * SS], fill=(70, 70, 70),
           width=SS * 2)
    d.polygon([(bx + w * 0.05) * SS, (by - h * 0.22) * SS,
               (bx + w * 0.11) * SS, (by - h * 0.19) * SS,
               (bx + w * 0.05) * SS, (by - h * 0.16) * SS], fill=(36, 84, 160))
    # life rings in water
    for cx, cy in [(0.16, 0.82), (0.80, 0.78)]:
        d.ellipse([(w * cx - 9) * SS, (h * cy - 9) * SS, (w * cx + 9) * SS,
                   (h * cy + 9) * SS], outline=(240, 240, 240), width=SS * 4)
        d.ellipse([(w * cx - 9) * SS, (h * cy - 9) * SS, (w * cx + 9) * SS,
                   (h * cy + 9) * SS], outline=(216, 60, 44), width=SS * 2)
    return img.resize((w, h), Image.LANCZOS)


def s_macys(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (164, 196, 228), (244, 238, 216), split=0.7)
    gy = h * 0.88
    for x, bw, bh, c in [(0.0, 0.10, 0.55, (130, 142, 160)),
                         (0.12, 0.08, 0.42, (146, 156, 172)),
                         (0.82, 0.09, 0.50, (124, 138, 156)),
                         (0.93, 0.07, 0.38, (146, 156, 172))]:
        tower_block(d, w * x, gy - h * bh, w * bw, h * bh, c)
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(150, 146, 140))
    # big balloon: round body + basket, smaller balloon behind
    cx, cy, r = w * 0.40, h * 0.34, h * 0.21
    d.ellipse([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS],
              fill=(216, 84, 40))
    d.pieslice([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS],
               200, 320, fill=(240, 160, 60))
    d.line([(cx - r * 0.5) * SS, (cy + r * 0.85) * SS, (cx - 6) * SS,
            (cy + r * 1.35) * SS], fill=(90, 80, 70), width=SS)
    d.line([(cx + r * 0.5) * SS, (cy + r * 0.85) * SS, (cx + 6) * SS,
            (cy + r * 1.35) * SS], fill=(90, 80, 70), width=SS)
    d.rectangle([(cx - 9) * SS, (cy + r * 1.35) * SS, (cx + 9) * SS,
                 (cy + r * 1.62) * SS], fill=(120, 84, 44))
    cx2, cy2, r2 = w * 0.68, h * 0.26, h * 0.13
    d.ellipse([(cx2 - r2) * SS, (cy2 - r2) * SS, (cx2 + r2) * SS,
               (cy2 + r2) * SS], fill=(64, 110, 180))
    d.rectangle([(cx2 - 6) * SS, (cy2 + r2 * 1.3) * SS, (cx2 + 6) * SS,
                 (cy2 + r2 * 1.55) * SS], fill=(120, 84, 44))
    # crowd dots along street
    for i in range(26):
        x = (i * 37) % int(w)
        y = gy + (i * 13) % int(h * 0.09)
        col = [(176, 42, 48), (36, 78, 160), (30, 140, 76), (230, 180, 60)][i % 4]
        d.ellipse([(x - 3) * SS, (y - 3) * SS, (x + 3) * SS, (y + 3) * SS],
                  fill=col)
    # 100 banner
    d.rectangle([(w * 0.60) * SS, (h * 0.62) * SS, (w * 0.80) * SS,
                 (h * 0.74) * SS], fill=(24, 42, 72))
    return img.resize((w, h), Image.LANCZOS)


def s_montevideo(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (30, 40, 74), (90, 84, 110), split=0.5)
    gy = h * 0.62
    # stadium bowl + floodlights
    d.pieslice([(w * 0.06) * SS, (gy - h * 0.30) * SS, (w * 0.94) * SS,
                (gy + h * 0.24) * SS], 0, 180, fill=(52, 58, 78))
    d.pieslice([(w * 0.13) * SS, (gy - h * 0.22) * SS, (w * 0.87) * SS,
                (gy + h * 0.20) * SS], 0, 180, fill=(70, 78, 100))
    for fx in (0.10, 0.90):
        d.line([(w * fx) * SS, (gy - h * 0.05) * SS, (w * fx) * SS,
                (gy - h * 0.42) * SS], fill=(200, 204, 214), width=SS * 2)
        for k in range(3):
            sun(d, w * fx + (k - 1) * 7, gy - h * 0.44, 3.4, (255, 244, 190))
    # pitch
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(34, 116, 62))
    d.rectangle([0, (gy + h * 0.10) * SS, w * SS, (gy + h * 0.13) * SS],
                fill=(44, 132, 72))
    d.line([(w * 0.5) * SS, gy * SS, (w * 0.5) * SS, h * SS],
           fill=(240, 240, 235), width=SS * 2)
    d.ellipse([(w * 0.5 - 16) * SS, (gy + h * 0.13) * SS,
               (w * 0.5 + 16) * SS, (gy + h * 0.33) * SS],
              outline=(240, 240, 235), width=SS * 2)
    # trophy centre
    tx, ty = w * 0.5, gy + h * 0.16
    d.polygon([(tx - 13) * SS, ty * SS, (tx + 13) * SS, ty * SS,
               (tx + 8) * SS, (ty + h * 0.13) * SS, (tx - 8) * SS,
               (ty + h * 0.13) * SS], fill=(240, 196, 60))
    d.arc([(tx - 22) * SS, (ty + 2) * SS, (tx - 4) * SS, (ty + h * 0.10) * SS],
          90, 270, fill=(240, 196, 60), width=SS * 3)
    d.arc([(tx + 4) * SS, (ty + 2) * SS, (tx + 22) * SS, (ty + h * 0.10) * SS],
          270, 90, fill=(240, 196, 60), width=SS * 3)
    d.rectangle([(tx - 3) * SS, (ty + h * 0.13) * SS, (tx + 3) * SS,
                 (ty + h * 0.19) * SS], fill=(240, 196, 60))
    d.rectangle([(tx - 11) * SS, (ty + h * 0.19) * SS, (tx + 11) * SS,
                 (ty + h * 0.225) * SS], fill=(200, 158, 44))
    # ball
    d.ellipse([(w * 0.80 - 8) * SS, (h * 0.84 - 8) * SS, (w * 0.80 + 8) * SS,
               (h * 0.84 + 8) * SS], fill=(246, 246, 244), outline=(60, 60, 60),
              width=SS)
    return img.resize((w, h), Image.LANCZOS)


def s_pretoria(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (172, 198, 226), (246, 238, 214))
    sun(d, w * 0.12, h * 0.16, 11)
    gy = h * 0.86
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(186, 176, 152))
    # union-buildings-like block with two towers
    d.rectangle([(w * 0.16) * SS, (gy - h * 0.24) * SS, (w * 0.84) * SS,
                 gy * SS], fill=(228, 216, 190))
    for tx in (0.20, 0.74):
        d.rectangle([(w * tx) * SS, (gy - h * 0.40) * SS,
                     (w * (tx + 0.06)) * SS, gy * SS], fill=(220, 206, 176))
        d.pieslice([(w * tx) * SS, (gy - h * 0.50) * SS,
                    (w * (tx + 0.06)) * SS, (gy - h * 0.34) * SS], 180, 360,
                   fill=(150, 96, 60))
    for i in range(9):
        wx = w * (0.24 + i * 0.065)
        d.rectangle([wx * SS, (gy - h * 0.16) * SS, (wx + w * 0.02) * SS,
                     (gy - h * 0.04) * SS], fill=(110, 100, 84))
    # flag-draped coffin on steps, foreground
    sx0, sy0 = w * 0.30, gy + h * 0.015
    d.rectangle([(sx0 - w * 0.06) * SS, (sy0 + h * 0.075) * SS,
                 (sx0 + w * 0.46) * SS, (sy0 + h * 0.10) * SS], fill=(160, 148, 124))
    d.rectangle([sx0 * SS, sy0 * SS, (sx0 + w * 0.40) * SS,
                 (sy0 + h * 0.07) * SS], fill=(36, 110, 66))
    d.rectangle([sx0 * SS, (sy0 + h * 0.028) * SS, (sx0 + w * 0.40) * SS,
                 (sy0 + h * 0.045) * SS], fill=(250, 244, 230))
    d.polygon([sx0 * SS, sy0 * SS, (sx0 + w * 0.13) * SS, (sy0 + h * 0.035) * SS,
               sx0 * SS, (sy0 + h * 0.07) * SS], fill=(36, 78, 160))
    d.polygon([sx0 * SS, sy0 * SS, (sx0 + w * 0.13) * SS, (sy0 + h * 0.035) * SS,
               sx0 * SS, (sy0 + h * 0.07) * SS], outline=(240, 196, 60))
    # wreath
    d.ellipse([(w * 0.80 - 11) * SS, (gy - 11) * SS, (w * 0.80 + 11) * SS,
               (gy + 11) * SS], outline=(52, 110, 60), width=SS * 4)
    for i, col in enumerate([(216, 84, 110), (240, 196, 60), (250, 240, 235)]):
        d.ellipse([(w * 0.80 + (i - 1) * 8 - 3) * SS, (gy - 13) * SS,
                   (w * 0.80 + (i - 1) * 8 + 3) * SS, (gy - 7) * SS], fill=col)
    return img.resize((w, h), Image.LANCZOS)


def s_spain(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (172, 198, 226), (240, 228, 198))
    sun(d, w * 0.88, h * 0.18, 11)
    gy = h * 0.88
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(196, 178, 148))
    # seat bars: PP blue 134, PSOE red 115, Vox green 53 (of 350)
    bx, bw = w * 0.06, w * 0.52
    for i, (frac, col) in enumerate([(134 / 350, (36, 84, 148)),
                                     (115 / 350, (196, 52, 56)),
                                     (53 / 350, (52, 130, 66))]):
        yy = h * (0.16 + i * 0.19)
        d.rectangle([bx * SS, yy * SS, (bx + bw) * SS, (yy + h * 0.13) * SS],
                    fill=(232, 228, 216))
        d.rectangle([bx * SS, yy * SS, (bx + bw * frac / 0.55) * SS,
                     (yy + h * 0.13) * SS], fill=col)
    # majority line at 176/350
    mx = bx + bw * (176 / 350) / 0.55
    d.line([mx * SS, h * 0.10 * SS, mx * SS, h * 0.66 * SS],
           fill=(26, 28, 34), width=SS * 2)
    # ballot box with check slip
    x0, y0 = w * 0.68, h * 0.34
    d.polygon([(x0 * SS, y0 * SS), ((x0 + w * 0.24) * SS, y0 * SS),
               ((x0 + w * 0.20) * SS, gy * SS), ((x0 + w * 0.04) * SS, gy * SS)],
              fill=(176, 42, 48))
    d.rectangle([x0 * SS, (y0 - h * 0.05) * SS, (x0 + w * 0.24) * SS, y0 * SS],
                fill=(140, 32, 38))
    d.rectangle([(x0 + w * 0.07) * SS, (y0 - h * 0.30) * SS,
                 (x0 + w * 0.17) * SS, (y0 - h * 0.02) * SS],
                fill=(252, 250, 244), outline=(150, 146, 134))
    d.line([((x0 + w * 0.09) * SS), (y0 - h * 0.16) * SS,
            ((x0 + w * 0.115) * SS), (y0 - h * 0.09) * SS], fill=(36, 110, 62),
           width=SS * 3)
    d.line([((x0 + w * 0.115) * SS), (y0 - h * 0.09) * SS,
            ((x0 + w * 0.155) * SS), (y0 - h * 0.22) * SS], fill=(36, 110, 62),
           width=SS * 3)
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


def s_losangeles(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (196, 206, 224), (240, 230, 200))
    gy = h * 0.80
    for i, (fx, fh, col) in enumerate([(0.06, 0.42, (110, 122, 142)),
                                       (0.20, 0.55, (88, 100, 122)),
                                       (0.36, 0.38, (122, 134, 154)),
                                       (0.52, 0.60, (80, 92, 114)),
                                       (0.70, 0.44, (104, 116, 136)),
                                       (0.84, 0.52, (94, 106, 128))]):
        tower_block(d, w * fx, gy - h * fh, w * 0.13, h * fh, col)
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(120, 108, 92))
    # ground crack zigzag
    pts = [(0, gy + h * 0.08), (w * 0.22, gy + h * 0.13), (w * 0.38, gy + h * 0.07),
           (w * 0.55, gy + h * 0.14), (w * 0.72, gy + h * 0.08), (w, gy + h * 0.12)]
    for a, b in zip(pts, pts[1:]):
        d.line([a[0] * SS, a[1] * SS, b[0] * SS, b[1] * SS], fill=(40, 36, 32),
               width=SS * 3)
    return img.resize((w, h), Image.LANCZOS)


def s_bern(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (176, 200, 226), (240, 230, 202))
    hills(d, w, h, 0.55, (140, 160, 138))
    gy = h * 0.86
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(198, 182, 150))
    # ballot paper with Swiss cross and YES tick
    x0, y0 = w * 0.34, h * 0.10
    d.rectangle([x0 * SS, y0 * SS, (x0 + w * 0.32) * SS, (y0 + h * 0.62) * SS],
                fill=(252, 250, 244), outline=(150, 146, 134), width=SS)
    cx, cy = x0 + w * 0.16, y0 + h * 0.20
    d.rectangle([(cx - w * 0.035) * SS, (cy - h * 0.11) * SS,
                 (cx + w * 0.035) * SS, (cy + h * 0.11) * SS], fill=(196, 40, 44))
    d.rectangle([(cx - w * 0.075) * SS, (cy - h * 0.05) * SS,
                 (cx + w * 0.075) * SS, (cy + h * 0.05) * SS], fill=(196, 40, 44))
    d.line([(x0 + w * 0.08) * SS, (y0 + h * 0.47) * SS,
            (x0 + w * 0.14) * SS, (y0 + h * 0.55) * SS], fill=(36, 110, 62),
           width=SS * 4)
    d.line([(x0 + w * 0.14) * SS, (y0 + h * 0.55) * SS,
            (x0 + w * 0.25) * SS, (y0 + h * 0.38) * SS], fill=(36, 110, 62),
           width=SS * 4)
    return img.resize((w, h), Image.LANCZOS)


def s_bologna(w, h):
    img, d = canvas(w, h)
    d.rectangle([0, 0, w * SS, h * SS], fill=(58, 110, 70))
    # clay-green court lines + net
    d.rectangle([w * 0.08 * SS, h * 0.10 * SS, w * 0.92 * SS, h * 0.90 * SS],
                outline=(245, 244, 238), width=SS * 2)
    d.line([w * 0.08 * SS, h * 0.5 * SS, w * 0.92 * SS, h * 0.5 * SS],
           fill=(30, 34, 40), width=SS * 5)
    d.line([w * 0.5 * SS, h * 0.10 * SS, w * 0.5 * SS, h * 0.90 * SS],
           fill=(245, 244, 238), width=SS)
    # trophy
    tx, ty = w * 0.5, h * 0.30
    d.polygon([((tx - w * 0.07) * SS, ty * SS), ((tx + w * 0.07) * SS, ty * SS),
               ((tx + w * 0.045) * SS, (ty + h * 0.20) * SS),
               ((tx - w * 0.045) * SS, (ty + h * 0.20) * SS)], fill=(240, 196, 60))
    d.arc([((tx - w * 0.13) * SS), (ty - h * 0.02) * SS, (tx * SS),
           ((ty + h * 0.18) * SS)], 270, 90, fill=(240, 196, 60), width=SS * 3)
    d.arc([(tx * SS), (ty - h * 0.02) * SS, ((tx + w * 0.13) * SS),
           ((ty + h * 0.18) * SS)], 90, 270, fill=(240, 196, 60), width=SS * 3)
    d.rectangle([(tx - w * 0.02) * SS, (ty + h * 0.20) * SS,
                 (tx + w * 0.02) * SS, (ty + h * 0.30) * SS], fill=(240, 196, 60))
    # ball
    d.ellipse([(w * 0.78 - 6) * SS, (h * 0.68 - 6) * SS, (w * 0.78 + 6) * SS,
               (h * 0.68 + 6) * SS], fill=(214, 226, 90))
    return img.resize((w, h), Image.LANCZOS)


def s_lusail(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (24, 34, 58), (58, 66, 92), split=0.7)
    for fx, fy in [(0.12, 0.14), (0.34, 0.08), (0.58, 0.16), (0.82, 0.10)]:
        sun(d, w * fx, h * fy, 2.2, col=(240, 240, 230))
    gy = h * 0.78
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(52, 54, 62))
    d.line([0, gy * SS, w * SS, gy * SS], fill=(240, 240, 235), width=SS * 2)
    # floodlit F1-style car silhouette
    cx, cy = w * 0.30, gy - h * 0.10
    d.polygon([(cx * SS, cy * SS), ((cx + w * 0.34) * SS, cy * SS),
               ((cx + w * 0.30) * SS, (cy - h * 0.12) * SS),
               ((cx + w * 0.10) * SS, (cy - h * 0.12) * SS)], fill=(196, 40, 44))
    d.rectangle([(cx + w * 0.02) * SS, (cy - h * 0.04) * SS,
                 (cx + w * 0.36) * SS, (cy - h * 0.005) * SS], fill=(30, 32, 38))
    d.rectangle([(cx - w * 0.03) * SS, (cy - h * 0.16) * SS,
                 (cx + w * 0.005) * SS, cy * SS], fill=(30, 32, 38))
    for wx in (cx + w * 0.05, cx + w * 0.28):
        d.ellipse([(wx - w * 0.045) * SS, (cy - h * 0.02) * SS,
                   (wx + w * 0.045) * SS, (cy + h * 0.07) * SS], fill=(16, 16, 20))
    # floodlight pylons
    for fx in (0.68, 0.90):
        d.line([w * fx * SS, gy * SS, w * fx * SS, h * 0.22 * SS],
               fill=(200, 204, 210), width=SS * 2)
        d.ellipse([(w * fx - 9) * SS, (h * 0.16 - 5) * SS, (w * fx + 9) * SS,
                   (h * 0.16 + 5) * SS], fill=(250, 240, 190))
    return img.resize((w, h), Image.LANCZOS)


def s_kamchatka(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (160, 188, 216), (238, 226, 196))
    # snow volcano
    d.polygon([(w * 0.08 * SS, h * 0.72 * SS), (w * 0.38 * SS, h * 0.10 * SS),
               (w * 0.68 * SS, h * 0.72 * SS)], fill=(110, 124, 140))
    d.polygon([(w * 0.30 * SS, h * 0.24 * SS), (w * 0.38 * SS, h * 0.10 * SS),
               (w * 0.46 * SS, h * 0.24 * SS), (w * 0.41 * SS, h * 0.30 * SS),
               (w * 0.35 * SS, h * 0.30 * SS)], fill=(248, 248, 246))
    smoke(d, w * 0.40, h * 0.10, col=(150, 148, 150))
    d.rectangle([0, h * 0.72 * SS, w * SS, h * SS], fill=(70, 110, 140))
    # seismograph trace over the sea band
    import math
    pts = []
    for i in range(41):
        x = w * (0.04 + 0.92 * i / 40)
        amp = 0.03 + 0.10 * math.exp(-((i - 22) ** 2) / 18.0)
        y = h * 0.86 + (amp * h if i % 2 else -amp * h)
        pts.append((x * SS, y * SS))
    d.line(pts, fill=(250, 214, 90), width=SS * 2)
    return img.resize((w, h), Image.LANCZOS)


def s_gaza(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (188, 198, 214), (240, 230, 204))
    gy = h * 0.84
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(188, 170, 142))
    # aid tent with red cross + flag
    x0 = w * 0.16
    d.polygon([(x0 * SS, gy * SS), ((x0 + w * 0.20) * SS, h * 0.30 * SS),
               ((x0 + w * 0.40) * SS, gy * SS)], fill=(240, 238, 230))
    d.polygon([((x0 + w * 0.20) * SS, h * 0.30 * SS),
               ((x0 + w * 0.40) * SS, gy * SS), ((x0 + w * 0.30) * SS, gy * SS)],
              fill=(214, 210, 198))
    cx, cy = x0 + w * 0.20, h * 0.52
    d.rectangle([(cx - w * 0.018) * SS, (cy - h * 0.10) * SS,
                 (cx + w * 0.018) * SS, (cy + h * 0.10) * SS], fill=(196, 40, 44))
    d.rectangle([(cx - w * 0.05) * SS, (cy - h * 0.045) * SS,
                 (cx + w * 0.05) * SS, (cy + h * 0.045) * SS], fill=(196, 40, 44))
    d.line([(w * 0.72 * SS), h * 0.14 * SS, (w * 0.72 * SS), gy * SS],
           fill=(90, 88, 84), width=SS * 2)
    d.polygon([(w * 0.72 * SS), h * 0.14 * SS, ((w * 0.72 + 26) * SS),
               (h * 0.14 + h * 0.07) * SS, ((w * 0.72) * SS),
               (h * 0.14 + h * 0.14) * SS], fill=(240, 238, 230),
              outline=(150, 146, 134))
    cx2, cy2 = w * 0.72 + 9, h * 0.14 + h * 0.07
    d.rectangle([(cx2 - 2.4) * SS, (cy2 - 5) * SS, (cx2 + 2.4) * SS,
                 (cy2 + 5) * SS], fill=(196, 40, 44))
    d.rectangle([(cx2 - 5) * SS, (cy2 - 2.4) * SS, (cx2 + 5) * SS,
                 (cy2 + 2.4) * SS], fill=(196, 40, 44))
    return img.resize((w, h), Image.LANCZOS)


def s_kohlu(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (176, 196, 220), (240, 228, 198))
    hills(d, w, h, 0.50, (150, 148, 128))
    hills(d, w, h, 0.66, (116, 112, 94))
    gy = h * 0.84
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(150, 128, 100))
    # two trucks on the road
    for fx, col in [(0.16, (70, 76, 88)), (0.52, (96, 84, 70))]:
        x0, y0 = w * fx, gy - h * 0.20
        d.rectangle([x0 * SS, y0 * SS, (x0 + w * 0.26) * SS, (y0 + h * 0.16) * SS], fill=col)
        d.polygon([((x0 + w * 0.26) * SS, (y0 + h * 0.05) * SS),
                   ((x0 + w * 0.34) * SS, (y0 + h * 0.05) * SS),
                   ((x0 + w * 0.34) * SS, (y0 + h * 0.16) * SS),
                   ((x0 + w * 0.26) * SS, (y0 + h * 0.16) * SS)], fill=col)
        for wx in (x0 + w * 0.05, x0 + w * 0.24):
            d.ellipse([(wx - w * 0.028) * SS, (y0 + h * 0.13) * SS,
                       (wx + w * 0.028) * SS, (y0 + h * 0.21) * SS], fill=(24, 24, 28))
    return img.resize((w, h), Image.LANCZOS)


def s_truce(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (168, 188, 216), (238, 226, 196))
    gy = h * 0.80
    # skyline with a gold dome
    for bx, bw, bh, col in [(0.02, 0.16, 0.30, (88, 96, 116)), (0.20, 0.12, 0.22, (104, 110, 128)),
                            (0.60, 0.14, 0.26, (92, 100, 120)), (0.78, 0.18, 0.34, (84, 92, 112))]:
        d.rectangle([w * bx * SS, (gy - h * bh) * SS, w * (bx + bw) * SS, gy * SS], fill=col)
    dx = w * 0.44
    d.rectangle([(dx - w * 0.07) * SS, (gy - h * 0.30) * SS, (dx + w * 0.07) * SS, gy * SS], fill=(96, 104, 124))
    d.polygon([((dx - w * 0.05) * SS, (gy - h * 0.30) * SS), ((dx + w * 0.05) * SS, (gy - h * 0.30) * SS),
               (dx * SS, (gy - h * 0.40) * SS)], fill=(196, 156, 44))
    d.ellipse([((dx - w * 0.018) * SS, (gy - h * 0.45) * SS), ((dx + w * 0.018) * SS, (gy - h * 0.405) * SS)], fill=(216, 176, 60))
    # ground + dashed front line
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(148, 138, 112))
    for i in range(9):
        x0 = w * (0.03 + i * 0.105)
        d.line([x0 * SS, (gy + h * 0.10) * SS, (x0 + w * 0.055) * SS, (gy + h * 0.10) * SS], fill=(176, 42, 48), width=max(2, int(h * 0.02 * SS)))
    # white flag on a pole, right of centre
    px = w * 0.70
    d.line([px * SS, (gy - h * 0.52) * SS, px * SS, (gy + h * 0.06) * SS], fill=(40, 40, 44), width=max(2, int(w * 0.012 * SS)))
    d.rectangle([px * SS, (gy - h * 0.52) * SS, (px + w * 0.20) * SS, (gy - h * 0.36) * SS], fill=(246, 246, 242))
    d.rectangle([px * SS, (gy - h * 0.52) * SS, (px + w * 0.20) * SS, (gy - h * 0.36) * SS], outline=(120, 120, 116), width=SS)
    return img.resize((w, h), Image.LANCZOS)


SCENES = {"kunar": s_kunar, "taipei": s_taipei, "kyiv": s_kyiv,
          "moebye": s_moebye, "melbourne": s_melbourne,
          "jerusalem": s_jerusalem, "riyadh": s_riyadh,
          "falklands": s_falklands, "blackfriday": s_blackfriday,
          "crete": s_crete, "macys": s_macys, "montevideo": s_montevideo,
          "pretoria": s_pretoria, "spain": s_spain, "hormuz": s_hormuz,
          "losangeles": s_losangeles, "bern": s_bern, "bologna": s_bologna,
          "lusail": s_lusail, "kamchatka": s_kamchatka, "gaza": s_gaza, "kohlu": s_kohlu, "truce": s_truce}


# ------------------------------------------------- 3 December 2026 scenes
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


def s_rassvet(w, h):
    img, d = canvas(w, h)
    d.rectangle([0, 0, w * SS, h * SS], fill=(14, 20, 42))
    for i in range(22):
        sx, sy = (i * 61) % w, (i * 37) % int(h * 0.85)
        d.ellipse([sx * SS, sy * SS, (sx + 1.5) * SS, (sy + 1.5) * SS], fill=(220, 226, 240))
    cx, cy = w * 0.5, h * 0.46
    d.rectangle([(cx - 13) * SS, (cy - 9) * SS, (cx + 13) * SS, (cy + 9) * SS], fill=(206, 210, 218))
    d.rectangle([(cx - 40) * SS, (cy - 7) * SS, (cx - 15) * SS, (cy + 7) * SS], fill=(62, 94, 178))
    d.rectangle([(cx + 15) * SS, (cy - 7) * SS, (cx + 40) * SS, (cy + 7) * SS], fill=(62, 94, 178))
    d.line([cx * SS, (cy + 9) * SS, cx * SS, (cy + 16) * SS], fill=(200, 204, 212), width=max(1, SS))
    d.ellipse([(cx - 2.5) * SS, (cy + 16) * SS, (cx + 2.5) * SS, (cy + 21) * SS], fill=(240, 200, 90))
    return img.resize((w, h), Image.LANCZOS)

def s_estonia(w, h):
    img, d = canvas(w, h)
    sky(d, w, h, (176, 192, 208), (226, 228, 222), split=0.6)
    gy = h * 0.80
    d.rectangle([0, gy * SS, w * SS, h * SS], fill=(150, 152, 140))
    # fence line with a closed gate
    for i in range(9):
        px = w * (0.04 + i * 0.115)
        d.line([px * SS, (gy - h * 0.44) * SS, px * SS, gy * SS], fill=(70, 72, 76), width=max(1, SS))
    for fy in (0.16, 0.30):
        d.line([0, (gy - h * fy) * SS, w * SS, (gy - h * fy) * SS], fill=(90, 92, 96), width=max(1, SS))
    d.rectangle([w * 0.42 * SS, (gy - h * 0.44) * SS, w * 0.60 * SS, gy * SS], outline=(60, 62, 66), width=max(2, SS))
    # Estonian flag: blue / black / white
    px = w * 0.86
    d.line([px * SS, (gy - h * 0.72) * SS, px * SS, gy * SS], fill=(40, 40, 44), width=max(1, SS))
    fy = gy - h * 0.72
    d.rectangle([px * SS, fy * SS, (px + w * 0.10) * SS, (fy + h * 0.10) * SS], fill=(72, 116, 206))
    d.rectangle([px * SS, (fy + h * 0.10) * SS, (px + w * 0.10) * SS, (fy + h * 0.20) * SS], fill=(20, 20, 20))
    d.rectangle([px * SS, (fy + h * 0.20) * SS, (px + w * 0.10) * SS, (fy + h * 0.30) * SS], fill=(242, 242, 242))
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


SCENES.update({"kyiv2": s_kyiv2, "boat": s_boat, "capitol": s_capitol,
               "train": s_train, "un": s_un, "nvidia": s_nvidia,
               "niger": s_niger, "kivu": s_kivu, "zapo": s_zapo,
               "rassvet": s_rassvet, "estonia": s_estonia,
               "india": s_india, "myanmar": s_myanmar})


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


SCENES.update({'clipper': s_clipper})
