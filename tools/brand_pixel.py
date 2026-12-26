"""Pixel-art channel branding: avatar (800x800) + banner (2560x1440).

Everything is drawn at low resolution on a fixed 16-bit-style palette with
ordered dithering, then scaled up nearest-neighbour so the pixels stay crisp.
Original artwork (moon, rain, water-shuriken emblem) - no character art.

  python3 tools/brand_pixel.py OUT_DIR [NAME_LINE1] [NAME_LINE2] [TAGLINE]
"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(ROOT, "assets/fonts/PressStart2P-Regular.ttf")
SCALE = 5

def hx(s): return np.array([int(s[i:i + 2], 16) for i in (1, 3, 5)], np.uint8)
P = {k: hx(v) for k, v in dict(
    ink="#050816", n0="#070b1f", n1="#0d1838", n2="#16295a", b3="#1f4590",
    b4="#2c6bc4", c5="#46a7e8", c6="#8fd6ff", w7="#e8f6ff", m0="#9cc4e0",
    m1="#cfe6f5", red="#e0304a", dred="#8a1530", pink="#ff7a96",
    cream="#f2e6b8").items()}

BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 + 1 / 32

def bayer(h, w): return np.tile(BAYER, (h // 4 + 1, w // 4 + 1))[:h, :w]

def ramp(v, names):
    """v in [0,1] (HxW) -> dithered colour from a list of palette names."""
    h, w = v.shape
    x = np.clip(v, 0, 1) * (len(names) - 1)
    i = np.floor(x).astype(int)
    f = x - i
    i = np.where(f > bayer(h, w), i + 1, i).clip(0, len(names) - 1)
    lut = np.stack([P[n] for n in names])
    return lut[i]

def noise(h, w, cell, seed, octaves=3):
    rng = np.random.default_rng(seed)
    out = np.zeros((h, w))
    amp, tot = 1.0, 0
    for o in range(octaves):
        c = max(2, cell >> o)
        g = rng.random((h // c + 2, w // c + 2))
        im = Image.fromarray((g * 255).astype(np.uint8)).resize(
            ((w // c + 2) * c, (h // c + 2) * c), Image.BICUBIC)
        out += amp * np.asarray(im, float)[:h, :w] / 255
        tot += amp
        amp *= 0.5
    return out / tot

def dilate(m, r=1):
    o = m.copy()
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if dx * dx + dy * dy <= r * r + r:
                o |= np.roll(np.roll(m, dy, 0), dx, 1)
    return o

def paste(img, mask, col):
    img[mask] = P[col] if isinstance(col, str) else col[mask]

# ---------------------------------------------------------------- elements
def moon(img, cx, cy, r, seed=3):
    h, w, _ = img.shape
    yy, xx = np.mgrid[:h, :w]
    d = np.hypot(xx - cx, yy - cy)
    glow = (d >= r) & (d < r * 1.35)
    gv = 1 - (d - r) / (r * 0.35)
    g = ramp(gv * 0.9, ["n2", "b3", "b4", "c5"])
    keep = glow & (gv * 0.9 > bayer(h, w) * 0.6)
    img[keep] = g[keep]
    disc = d < r
    lv = 1 - np.hypot(xx - (cx - r * .35), yy - (cy - r * .35)) / (r * 1.9)
    cr = noise(h, w, max(4, r // 3), seed)
    v = np.clip(lv * 0.9 + 0.25 - (cr > 0.56) * 0.35, 0, 1)
    m = ramp(v, ["c6", "m0", "m1", "w7"])
    img[disc] = m[disc]
    rim = disc & (d > r - 1.2)
    img[rim] = P["w7"]

def rain(img, n, seed, ymin=0, ymax=None, col="c6", col2="c5", ln=(5, 14), skip=None):
    h, w, _ = img.shape
    ymax = h if ymax is None else ymax
    rng = np.random.default_rng(seed)
    for _ in range(n):
        x, y = rng.integers(0, w), rng.integers(ymin - 10, ymax)
        L = rng.integers(*ln)
        c = col if rng.random() < 0.55 else col2
        for k in range(L):
            yy, xx = y + k, x - k // 4
            if ymin <= yy < ymax and 0 <= xx < w and (skip is None or not skip[yy, xx]):
                img[yy, xx] = P[c]

def stars(img, n, seed, ymax):
    h, w, _ = img.shape
    rng = np.random.default_rng(seed)
    for _ in range(n):
        x, y = rng.integers(0, w), rng.integers(0, ymax)
        img[y, x] = P["w7" if rng.random() < .4 else "c6"]

def shuriken(img, cx, cy, R, rot=20.0, blades=4, rv=0.27):
    """Original 4-point water-shuriken star with a slight swirl. Returns its mask."""
    h, w, _ = img.shape
    S = 4
    big = Image.new("L", (w * S, h * S), 0)
    pts = []
    for b in range(blades):
        th = rot + b * 360 / blades
        st = 360 / blades
        for t in np.linspace(0, 1, 16, endpoint=False):     # tip -> valley (deep concave)
            r = rv + (1 - rv) * (1 - t) ** 2.4
            pts.append((th + st * 0.5 * t, R * r))
        for t in np.linspace(0, 1, 16, endpoint=False):     # valley -> next tip (shallower)
            r = rv + (1 - rv) * t ** 1.5
            pts.append((th + st * 0.5 + st * 0.5 * t, R * r))
    xy = [(S * (cx + r * math.cos(math.radians(a))), S * (cy + r * math.sin(math.radians(a)))) for a, r in pts]
    ImageDraw.Draw(big).polygon(xy, fill=255)
    m = np.asarray(big.resize((w, h), Image.BOX)) > 110
    yy, xx = np.mgrid[:h, :w]
    d = np.hypot(xx - cx, yy - cy)
    ang = np.degrees(np.arctan2(yy - cy, xx - cx))
    st = 360 / blades
    phi = (ang - rot + st / 2) % st - st / 2                 # angle from nearest tip axis
    img[dilate(m, 1) & ~m] = P["ink"]
    rr = np.clip(d / R, 0, 1)
    light = ramp(np.clip(1.05 - rr * 0.7, 0, 1), ["c5", "c6", "w7"])
    dark = ramp(np.clip(0.9 - rr * 0.8, 0, 1), ["b3", "b4", "c5"])
    L = m & (phi < 0)
    D = m & (phi >= 0)
    img[L] = light[L]
    img[D] = dark[D]
    # bright ridge along each tip axis
    img[m & (np.abs(phi) * d * math.pi / 180 < 0.6) & (rr > 0.25)] = P["w7"]
    hub = d < R * 0.2
    img[dilate(hub, 1) & ~hub & m] = P["ink"]
    img[hub] = P["red"]
    img[hub & (yy > cy + R * 0.04)] = P["dred"]
    img[d < R * 0.09] = P["n1"]
    gy, gx = int(round(cy - R * 0.12)), int(round(cx - R * 0.09))
    img[gy, gx] = P["pink"]
    return dilate(m, 1)

def text_layer(w, h, s, x, y, size, top, bot, outline=True, shadow=1):
    """Pixel text with vertical colour ramp, ink outline and drop shadow."""
    ft = ImageFont.truetype(FONT, size)
    im = Image.new("L", (w, h), 0)
    dr = ImageDraw.Draw(im)
    dr.fontmode = "1"
    dr.text((x, y), s, font=ft, fill=255)
    m = np.asarray(im) > 0
    yy = np.mgrid[:h, :w][0]
    v = np.clip((yy - y) / size, 0, 1)
    fill = ramp(1 - v, [bot, top])
    out = dilate(m, 1) if outline else m
    sh = np.roll(np.roll(out, shadow, 0), shadow, 1) if shadow else np.zeros_like(m)
    return m, fill, out, sh

def draw_text(img, *a, **k):
    m, fill, out, sh = text_layer(img.shape[1], img.shape[0], *a, **k)
    img[sh & ~out] = P["ink"]
    img[out & ~m] = P["ink"]
    img[m] = fill[m]
    return out | sh

def up(img, s=SCALE):
    return Image.fromarray(img).resize((img.shape[1] * s, img.shape[0] * s), Image.NEAREST)

# ---------------------------------------------------------------- products
def avatar():
    N = 160
    yy, xx = np.mgrid[:N, :N]
    d = np.hypot(xx - N / 2, yy - N / 2)
    img = ramp(np.clip(1 - d / 115, 0, 1) ** 1.3, ["n0", "n1", "n2", "b3"])
    stars(img, 26, 5, N)
    moon(img, 80, 80, 54)
    rain(img, 70, 11, ln=(5, 12))
    shuriken(img, 80, 80, 62, rot=12)
    return up(img)

def banner(l1, l2, tag):
    W, H = 512, 288
    HOR = 178
    yy, xx = np.mgrid[:H, :W]
    sky_v = (yy / HOR) ** 1.4 + (noise(H, W, 40, 7) - 0.5) * 0.55
    sky = ramp(np.clip(sky_v, 0, 1), ["n0", "n1", "n2", "b3", "b4"])
    img = sky.copy()
    stars(img, 60, 9, HOR - 40)
    moon(img, 418, 70, 46)
    # water: dark dithered gradient, ripple dashes, moonlight glitter column
    wv = (yy - HOR) / (H - HOR)
    wat = ramp(np.clip(0.75 - wv * 0.75 + (noise(H, W, 30, 21) - 0.5) * 0.3, 0, 1), ["n0", "n1", "n2", "b3"])
    img[HOR:] = wat[HOR:]
    rng = np.random.default_rng(31)
    for _ in range(520):
        y = rng.integers(HOR + 3, H)
        k = (y - HOR) / (H - HOR)
        x = rng.integers(0, W)
        L = int(2 + k * 10 * rng.random())
        img[y, x:x + L] = P["b3" if rng.random() < .6 else "b4"]
    MX = 418
    for _ in range(420):
        y = rng.integers(HOR + 3, H)
        k = (y - HOR) / (H - HOR)
        sp = 16 + 46 * k
        x = int(MX + rng.normal(0, sp * 0.45))
        L = int(2 + 9 * k * rng.random() + 2)
        if abs(x - MX) < sp * 1.2:
            c = "w7" if abs(x - MX) < sp * 0.3 and rng.random() < .5 else ("c6" if rng.random() < .6 else "c5")
            img[y, max(0, x):min(W, x + L)] = P[c]
    # glowing horizon
    for k, c in [(-2, "b4"), (-1, "c5"), (0, "w7"), (1, "c6"), (2, "c5"), (3, "b4")]:
        row = HOR + k
        msk = bayer(1, W)[0] < (1.0 if abs(k) <= 1 else 0.55)
        img[row, msk] = P[c]
    rng = np.random.default_rng(4)
    for x in rng.integers(0, W, 40):
        img[HOR - 1 - rng.integers(0, 3), x] = P["w7"]
    # safe area (all devices) = 1546x423 at 2560 -> centred box
    sx0 = (W - 1546 / SCALE) / 2
    cy = H / 2
    em = shuriken(img, int(sx0 + 31), int(cy), 30, rot=24)
    tx = int(sx0 + 66)
    tm = draw_text(img, l1, tx, int(cy - 36), 24, "w7", "c5")
    tm |= draw_text(img, l2, tx, int(cy - 7), 24, "pink", "red")
    tm |= draw_text(img, tag, tx + 1, int(cy + 23), 8, "w7", "c6")
    rain(img, 260, 13, 0, HOR - 2, skip=tm | em)
    rain(img, 90, 17, HOR + 4, H, col="b4", col2="c5", ln=(3, 7), skip=tm | em)
    return up(img)

def mockup(av, bn, name, handle):
    """Rough profile-page preview: desktop crop of the banner + round avatar."""
    W = 1600
    page = Image.new("RGB", (W, 900), (15, 15, 15))
    crop = bn.crop((0, (1440 - 423) // 2, 2560, (1440 + 423) // 2)).resize((W - 80, round((W - 80) * 423 / 2560)), Image.LANCZOS)
    page.paste(crop, (40, 30))
    a = av.resize((260, 260), Image.LANCZOS)
    m = Image.new("L", (260, 260), 0)
    ImageDraw.Draw(m).ellipse((0, 0, 259, 259), fill=255)
    y0 = 30 + crop.height + 40
    page.paste(a, (60, y0), m)
    dr = ImageDraw.Draw(page)
    f1 = ImageFont.truetype(os.path.join(ROOT, "assets/fonts/Bangers.ttf"), 72)
    dr.text((360, y0 + 40), name, font=f1, fill=(240, 240, 240))
    dr.text((362, y0 + 135), handle, font=ImageFont.truetype(FONT, 22), fill=(150, 150, 150))
    return page

if __name__ == "__main__":
    out = sys.argv[1]
    l1 = sys.argv[2] if len(sys.argv) > 2 else "SUPER"
    l2 = sys.argv[3] if len(sys.argv) > 3 else "EFFECTIVE!"
    tag = sys.argv[4] if len(sys.argv) > 4 else "BATTLE EDITS ON THE BEAT"
    os.makedirs(out, exist_ok=True)
    av, bn = avatar(), banner(l1, l2, tag)
    av.save(os.path.join(out, "avatar_800.png"))
    bn.save(os.path.join(out, "banner_2560x1440.png"))
    mockup(av, bn, f"{l1.title()} {l2.title()}".strip(), "@" + (l1.title() + l2.title()).replace(" ", "").replace("!", "")).save(
        os.path.join(out, "preview.jpg"), quality=92)
    print("saved", out)
