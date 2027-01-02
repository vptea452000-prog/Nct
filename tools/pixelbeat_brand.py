"""Bộ nhận diện kênh PixelBeat (pixel art thật: vẽ trên lưới nhỏ rồi phóng nearest).
Xuất: avatar 800x800 (chữ PB), avatar_text 800x800 (PIXEL/BEAT), banner 2560x1440 (vùng an toàn 1546x423 ở giữa), watermark trong suốt.
  python3 tools/pixelbeat_brand.py <thư_mục_ra>"""
import sys, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts", "PressStart2P.ttf")
OUT = sys.argv[1] if len(sys.argv) > 1 else "brand/pixelbeat"
os.makedirs(OUT, exist_ok=True)

BG0, BG1 = (14, 10, 34), (52, 16, 82)              # đêm tím than → tím
MAG, CYA, YEL, WHI = (255, 61, 168), (41, 227, 255), (255, 216, 74), (255, 255, 255)
SUN = [(255, 216, 74), (255, 160, 60), (255, 96, 110), (230, 50, 150)]
OUTL, SHAD = (12, 6, 24), (90, 20, 110)
BAYER = (np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) + 0.5) / 16


def sky(w, h, horizon=None):
    """Nền dải màu kiểu pixel (dither Bayer giữa các bậc màu) + sao."""
    a = np.zeros((h, w, 3), np.uint8); steps = 6
    hz = horizon or h
    for y in range(h):
        q = min(1, y / max(1, hz)) * (steps - 1)
        for x in range(w):
            k = int(q) + (1 if (q % 1) > BAYER[y % 4, x % 4] else 0)
            t = min(k, steps - 1) / (steps - 1)
            a[y, x] = [int(BG0[c] + (BG1[c] - BG0[c]) * t) for c in range(3)]
    rnd = random.Random(7)
    for _ in range(w * h // 90):
        x, y = rnd.randrange(w), rnd.randrange(int(hz * 0.85))
        a[y, x] = rnd.choice([WHI, CYA, (200, 190, 255)])
    for _ in range(w * h // 1400):                   # sao chữ thập
        x, y = rnd.randrange(2, w - 2), rnd.randrange(2, int(hz * 0.7))
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            a[y + dy, x + dx] = WHI
    return a


def sun(a, cx, cy, r, cut_from=0.15):
    """Mặt trời sọc ngang (nửa dưới cắt sọc dày dần)."""
    h, w = a.shape[:2]
    for y in range(max(0, cy - r), min(h, cy + r)):
        dy = y - cy
        rel = (dy + r) / (2 * r)
        if rel > 0.5 + cut_from:                      # sọc trống ở nửa dưới
            band = int((rel - 0.5) * 12)
            if (y - cy) % max(3, 6 - band) < 1 + band // 2:
                continue
        col = SUN[min(3, int(rel * 4))]
        hw = int((r * r - dy * dy) ** 0.5)
        a[y, max(0, cx - hw):min(w, cx + hw)] = col


def grid(a, horizon, vx, col=(160, 40, 170)):
    """Sàn lưới phối cảnh từ đường chân trời."""
    h, w = a.shape[:2]
    a[horizon:] = (20, 6, 40)
    y, gap = horizon, 1.0
    while y < h:
        a[int(y)] = col; gap *= 1.45; y += gap
    im = Image.fromarray(a); d = ImageDraw.Draw(im)       # đường hội tụ về điểm tụ (vẽ liền, không đứt)
    for k in range(-30, 31):
        d.line([(vx + k * 2, horizon), (vx + k * 26, h + (h - horizon))], fill=col, width=1)
    a[:] = np.asarray(im)
    a[horizon] = MAG


def mountains(a, horizon, seed=3):
    h, w = a.shape[:2]; rnd = random.Random(seed)
    hgt = 0; prof = []
    for x in range(w):
        hgt = max(0, min(14, hgt + rnd.choice([-1, 0, 0, 1, 1]) if x % 2 == 0 else hgt))
        prof.append(hgt)
    for x, ph in enumerate(prof):
        a[horizon - ph:horizon, x] = (36, 10, 60)
        if ph:
            a[horizon - ph, x] = (110, 40, 150)


def eq(a, x0, x1, ybase, hmax, seed=5, bw=3, gap=1):
    """Cột equalizer: khối vuông, màu theo độ cao (xanh → vàng → hồng)."""
    rnd = random.Random(seed); x = x0; i = 0
    while x + bw <= x1:
        f = 0.35 + 0.65 * abs(np.sin(i * 0.55 + 0.6)) * (0.6 + 0.4 * rnd.random())
        n = max(1, int(hmax * f / 2))
        for j in range(n):
            t = j / max(1, hmax / 2 - 1)
            col = CYA if t < 0.45 else (YEL if t < 0.75 else MAG)
            a[ybase - 2 * j - 1, x:x + bw] = col
        x += bw + gap; i += 1


def text_layer(txt, size, fill, k, outline=True, shadow=True, grad=None):
    """Chữ pixel: vẽ ở cỡ gốc (bội số 8) không khử răng cưa, viền + bóng đổ, trả về RGBA đã phóng xk."""
    f = ImageFont.truetype(FD, size)
    l, t, r, b = f.getbbox(txt)
    W, H = r - l + 6, b - t + 6
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m); d.fontmode = "1"
    d.text((2 - l, 2 - t), txt, font=f, fill=255)
    M = np.asarray(m) > 0
    import cv2
    O = cv2.dilate(M.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    S = np.zeros_like(O); S[2:, 2:] = O[:-2, :-2]
    a = np.zeros((H, W, 4), np.uint8)
    if shadow:
        a[S & ~O] = SHAD + (255,)
    if outline:
        a[O] = OUTL + (255,)
    if grad:                                          # tô 2 màu theo hàng (nửa trên sáng)
        ys = np.nonzero(M.any(1))[0]; mid = (ys.min() + ys.max()) / 2 if len(ys) else 0
        for y in range(H):
            row = M[y]; a[y][row] = (grad[0] if y < mid else grad[1]) + (255,)
            if y == int(ys.min()) if len(ys) else False:
                a[y][row] = WHI + (255,)
    else:
        a[M] = fill + (255,)
    return Image.fromarray(a).resize((W * k, H * k), Image.NEAREST)


def paste_c(img, lay, cx, cy):
    img.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))


def title(word1="PIXEL", word2="BEAT", size=16, k=8):
    a = text_layer(word1, size, None, k, grad=[(140, 245, 255), CYA])
    b = text_layer(word2, size, None, k, grad=[(255, 150, 210), MAG])
    sp = size * k // 8 * -3                           # ghép sát (bỏ bớt viền chồng)
    L = Image.new("RGBA", (a.width + b.width + sp, max(a.height, b.height)), (0, 0, 0, 0))
    L.alpha_composite(a, (0, 0)); L.alpha_composite(b, (a.width + sp, 0))
    return L


# ------------------------------------------------------------- avatar PB (100x100 x8)
def avatar():
    n, k = 100, 8
    a = sky(n, n, horizon=72)
    sun(a, 50, 46, 30)
    grid(a, 72, 50); mountains(a, 72)
    eq(a, 14, 87, 98, 16, seed=11)
    img = Image.fromarray(a).resize((n * k, n * k), Image.NEAREST).convert("RGBA")
    pb = title("P", "B", size=24, k=k)
    paste_c(img, pb, 400, 360)
    return img


def avatar_text():
    n, k = 100, 8
    a = sky(n, n, horizon=74)
    sun(a, 50, 44, 28)
    grid(a, 74, 50); mountains(a, 74, seed=9)
    eq(a, 14, 87, 98, 14, seed=4)
    img = Image.fromarray(a).resize((n * k, n * k), Image.NEAREST).convert("RGBA")
    paste_c(img, text_layer("PIXEL", 16, None, 6, grad=[(140, 245, 255), CYA]), 400, 300)
    paste_c(img, text_layer("BEAT", 16, None, 6, grad=[(255, 150, 210), MAG]), 400, 430)
    return img


# ------------------------------------------------------------- banner 2560x1440 (320x180 x8)
def banner():
    w, h, k = 320, 180, 8
    hz = 124
    a = sky(w, h, horizon=hz)
    sun(a, 160, 96, 44)
    grid(a, hz, 160); mountains(a, hz, seed=21)
    eq(a, 66, 120, 112, 22, seed=2)                   # equalizer hai bên chữ (trong vùng an toàn)
    eq(a, 200, 254, 112, 22, seed=8)
    img = Image.fromarray(a).resize((w * k, h * k), Image.NEAREST).convert("RGBA")
    paste_c(img, title(size=16, k=8), 1280, 640)
    paste_c(img, text_layer("PIXEL ANIME EDITS * SYNCED TO THE BEAT", 8, YEL, 4, shadow=False), 1280, 850)
    return img


def watermark():
    return text_layer("PIXELBEAT", 8, WHI, 5, shadow=False)


if __name__ == "__main__":
    avatar().convert("RGB").save(f"{OUT}/pixelbeat_avatar_800.png")
    avatar_text().convert("RGB").save(f"{OUT}/pixelbeat_avatar_text_800.png")
    banner().convert("RGB").save(f"{OUT}/pixelbeat_banner_2560x1440.png")
    watermark().save(f"{OUT}/pixelbeat_watermark.png")
    print("xong", OUT)


# ------------------------------------------------------------- bản có ảnh cảnh phim (ảnh do chủ kênh cung cấp → chuyển pixel 16-bit)
def _pix(img_rgb, W, H, block=8, colors=40):
    import cv2
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from pixel_fx import Pixel
    fr = cv2.resize(cv2.cvtColor(np.asarray(img_rgb), cv2.COLOR_RGB2BGR), (W, H), interpolation=cv2.INTER_CUBIC)
    P = Pixel("16bit", block=block, colors=colors, dither=0.25, outline=0.35)
    P.feed(fr); P.fit()
    return Image.fromarray(cv2.cvtColor(P.apply(fr), cv2.COLOR_BGR2RGB)).convert("RGBA")


def dialog_box(img, x0, y0, x1, y1, k=8):
    """Khung hội thoại kiểu game: nền tím than gần đặc, viền trắng 1 điểm + viền hồng trong, góc vát."""
    W, H = (x1 - x0) // k, (y1 - y0) // k
    a = np.zeros((H, W, 4), np.uint8)
    a[:, :] = BG0 + (225,)
    a[0, 1:-1] = a[-1, 1:-1] = a[1:-1, 0] = a[1:-1, -1] = WHI + (255,)
    a[2, 2:-2] = a[-3, 2:-2] = a[2:-2, 2] = a[2:-2, -3] = MAG + (255,)
    for (y, x) in ((0, 0), (0, -1), (-1, 0), (-1, -1)):
        a[y, x] = (0, 0, 0, 0)
    img.alpha_composite(Image.fromarray(a).resize((W * k, H * k), Image.NEAREST), (x0, y0))


def banner_scene(src):
    img = _pix(Image.open(src).convert("RGB"), 2560, 1440)
    dialog_box(img, 600, 560, 1960, 896)
    paste_c(img, title(size=16, k=8), 1280, 690)
    paste_c(img, text_layer("PIXEL ANIME EDITS * SYNCED TO THE BEAT", 8, YEL, 4, shadow=False), 1280, 820)
    return img


def avatar_scene(src, box, pb=True):
    im = Image.open(src).convert("RGB").crop(box)
    img = _pix(im, 800, 800, block=8, colors=32)
    n, k = 100, 8
    yy, xx = np.mgrid[0:n, 0:n] + 0.5
    r = np.hypot(xx - 50, yy - 50)
    ring = np.zeros((n, n, 4), np.uint8)
    ang = (np.arctan2(yy - 50, xx - 50) + np.pi) / (2 * np.pi)
    col = np.where((ang < 0.5)[..., None], np.array(CYA), np.array(MAG))
    ring[(r >= 46) & (r < 49)] = np.concatenate([col, np.full((n, n, 1), 255)], 2)[(r >= 46) & (r < 49)]
    ring[(r >= 45) & (r < 46)] = OUTL + (255,)
    ring[r >= 49] = BG0 + (255,)
    img.alpha_composite(Image.fromarray(ring).resize((n * k, n * k), Image.NEAREST))
    if pb:
        paste_c(img, title("P", "B", size=8, k=10), 400, 640)
    return img


if __name__ == "__main__" and len(sys.argv) > 2:
    S = sys.argv[2]
    banner_scene(S).convert("RGB").save(f"{OUT}/pixelbeat_banner_giratina_2560x1440.png")
    avatar_scene(S, (300, 0, 444, 144)).convert("RGB").save(f"{OUT}/pixelbeat_avatar_giratina_pb_800.png")
    avatar_scene(S, (300, 0, 444, 144), pb=False).convert("RGB").save(f"{OUT}/pixelbeat_avatar_giratina_800.png")
    print("xong bản có ảnh", OUT)
