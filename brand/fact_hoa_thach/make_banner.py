"""Ảnh bìa kênh Fact Hóa Thạch — 2560x1440, chữ nằm trọn vùng an toàn 1546x423 (hiển thị trên mọi thiết bị)."""
import math, sys
EN = "en" in sys.argv[1:]
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

W, H = 2560, 1440
SAFE = (507, 508, 2053, 931)
IB = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
ISB = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
BONE = (237, 224, 196); RED = (200, 40, 30)
rng = np.random.default_rng(9)


def noise(w, h, scale, seed):
    r = np.random.default_rng(seed); out = np.zeros((h, w), np.float32); amp = 1.0
    for o in range(5):
        sx = max(2, int(w / (scale * 2 ** o))); sy = max(2, int(h / (scale * 2 ** o)))
        g = (r.random((sy, sx)) * 255).astype(np.uint8)
        out += np.asarray(Image.fromarray(g).resize((w, h), Image.BICUBIC), np.float32) / 255 * amp; amp *= 0.5
    return (out - out.min()) / (out.max() - out.min())


# nền: đá tối, ánh đỏ ở giữa
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
d = np.sqrt(((xx - W / 2) / (W * 0.55)) ** 2 + ((yy - H / 2) / (H * 0.55)) ** 2)
t = np.clip(1 - d, 0, 1)[..., None]
base = np.array([10, 6, 5]) * (1 - t) + np.array([92, 22, 14]) * t
n = noise(W, H, 7, 1)[..., None]; fine = noise(W, H, 90, 2)[..., None]
img = np.clip(base * (0.75 + 0.5 * n) * (0.9 + 0.2 * fine), 0, 255)
bg = Image.fromarray(img.astype(np.uint8)).convert("RGBA")
# vết nứt đá
cr = Image.new("L", (W, H), 0); dc = ImageDraw.Draw(cr)
for _ in range(40):
    x, y = rng.uniform(0, W), rng.uniform(0, H); a = rng.uniform(0, 6.28); pts = [(x, y)]
    for _ in range(12):
        a += rng.normal(0, 0.45); x += math.cos(a) * 70; y += math.sin(a) * 70; pts.append((x, y))
    dc.line(pts, fill=255, width=int(rng.uniform(2, 5)))
dark = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dark.putalpha(cr.point(lambda v: int(v * 0.5)))
bg.alpha_composite(dark)

# biểu tượng hai bên (chỉ hiện trên máy tính / TV), mờ dần vào nền
def icon(path, size, cx, cy, alpha=0.9):
    im = Image.open(path).convert("RGBA").resize((size, size), Image.LANCZOS)
    m = Image.new("L", (size, size), 0); ImageDraw.Draw(m).ellipse((0, 0, size, size), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(size * 0.06))
    rad = np.clip(1 - np.hypot(*np.meshgrid(np.linspace(-1, 1, size), np.linspace(-1, 1, size))) ** 3, 0, 1)
    m = ImageChops.multiply(m, Image.fromarray((rad * 255 * alpha).astype(np.uint8)))
    im.putalpha(m); bg.alpha_composite(im, (int(cx - size / 2), int(cy - size / 2)))

icon("avatar_1.png", 860, 250, 720, 0.95)          # sọ khủng long bên trái
icon("avatar_2.png", 820, 2310, 720, 0.95)         # ốc cúc bên phải

# quầng đỏ sau chữ
gl = Image.new("L", (W, H), 0); ImageDraw.Draw(gl).ellipse((700, 540, 1860, 900), fill=255)
glow = Image.new("RGBA", (W, H), RED + (0,)); glow.putalpha(gl.filter(ImageFilter.GaussianBlur(120)).point(lambda v: int(v * 0.45)))
bg.alpha_composite(glow)

# chữ
def text_center(txt, font, size, y, fill, spacing=0, shadow=True):
    f = ImageFont.truetype(font, size)
    widths = [f.getlength(ch) + spacing for ch in txt]; total = sum(widths) - spacing
    x = W / 2 - total / 2
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    cx = x
    for ch, w_ in zip(txt, widths):
        dl.text((cx, y), ch, font=f, fill=(0, 0, 0, 230), anchor="lm", stroke_width=10, stroke_fill=(0, 0, 0, 230)); cx += w_
    if shadow:
        bg.alpha_composite(lay.filter(ImageFilter.GaussianBlur(14)))
    d2 = ImageDraw.Draw(bg); cx = x
    for ch, w_ in zip(txt, widths):
        d2.text((cx, y), ch, font=f, fill=fill, anchor="lm"); cx += w_
    return x, total

x0, tw = text_center("FACT FOSSIL" if EN else "FACT HÓA THẠCH", IB, 150 if EN else 140, 670, BONE, spacing=14 if EN else 10)
# gạch đỏ hai bên phụ đề
dr = ImageDraw.Draw(bg)
text_center("SHOCKING FACTS FROM THE PREHISTORIC WORLD" if EN else "SỰ THẬT RÙNG RỢN VỀ THẾ GIỚI TIỀN SỬ", ISB, 44, 835, (230, 120, 95), spacing=6)
dr.line((x0 + 40, 785, x0 + tw - 40, 785), fill=RED, width=5)

# bụi / tàn lửa li ti
lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
for _ in range(260):
    x, y = rng.uniform(0, W), rng.uniform(0, H); r_ = rng.uniform(1, 3.5)
    c = (255, int(rng.uniform(110, 190)), 80, int(rng.uniform(60, 180)))
    dl.ellipse((x - r_, y - r_, x + r_, y + r_), fill=c)
bg.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.8)))

bg.convert("RGB").save("banner_en.png" if EN else "banner.png")
# bản xem thử: khung vùng an toàn (điện thoại) và vùng máy tính
pv = bg.convert("RGB").copy(); dp = ImageDraw.Draw(pv)
dp.rectangle(SAFE, outline=(0, 255, 120), width=6)
dp.rectangle((0, 508, 2560, 931), outline=(80, 160, 255), width=4)
pv.resize((1280, 720)).save("_banner_preview_en.jpg" if EN else "_banner_preview.jpg", quality=88)
