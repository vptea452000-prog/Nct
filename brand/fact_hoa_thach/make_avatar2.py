"""Avatar Fact Hóa Thạch — bản 2, đồ họa phẳng nét gọn (skia): sọ T-rex · ốc cúc · dấu chân 3 ngón."""
import math
import numpy as np, skia
from PIL import Image

N = 1024
BONE = "#EDE0C4"; BONE_D = "#B9A584"; INK = "#1A0E0A"; RED = "#C8281E"; RED_D = "#5A0F0B"


def col(h, a=255):
    h = h.lstrip("#"); return skia.ColorSetARGB(a, int(h[:2], 16), int(h[2:4], 16), int(h[4:], 16))


def P(h, a=255, stroke=None, blur=0, shader=None):
    p = skia.Paint(AntiAlias=True, Color=col(h, a))
    if stroke: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeJoin(skia.Paint.kRound_Join); p.setStrokeCap(skia.Paint.kRound_Cap)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if shader: p.setShader(shader)
    return p


def radial_bg(c, c0, c1, cy=0.45):
    sh = skia.GradientShader.MakeRadial((N / 2, N * cy), N * 0.62, [col(c0), col(c1)])
    c.drawRect(skia.Rect.MakeWH(N, N), skia.Paint(Shader=sh))


def path(pts, close=True, smooth=True):
    p = skia.Path(); p.moveTo(*pts[0])
    if smooth and len(pts) > 2:
        n = len(pts)
        for i in range(1, n + (1 if close else 0)):
            p0 = pts[(i - 1) % n]; p1 = pts[i % n]
            pm = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
            if i == 1 and not close: p.lineTo(*pm)
            p.quadTo(p0[0], p0[1], pm[0], pm[1]) if i > 1 or close else None
        if not close: p.lineTo(*pts[-1])
    else:
        for q in pts[1:]: p.lineTo(*q)
    if close: p.close()
    return p


def save(surf, name):
    Image.fromarray(surf.makeImageSnapshot().toarray()[..., :3][..., ::-1][..., ::-1]).save(name)


# ------------------------------------------------------------------ 1. sọ T-rex
def skull():
    s = skia.Surface(N, N); c = s.getCanvas()
    radial_bg(c, "#3A0C08", "#0C0505")
    c.drawCircle(N / 2, N / 2, 380, P(RED, 70, blur=120))
    sk = path([(210, 420), (300, 330), (430, 300), (560, 318), (690, 352), (800, 400), (872, 452), (884, 500), (866, 548),
               (790, 560), (640, 572), (470, 590), (360, 610), (285, 640), (232, 610), (205, 520)])
    jaw = path([(330, 640), (450, 628), (620, 612), (780, 596), (850, 600), (836, 640), (740, 676), (560, 712), (420, 724), (330, 700), (300, 668)])
    c.save(); c.translate(N / 2, N / 2); c.scale(1.12, 1.12); c.translate(-N / 2 - 30, -N / 2 + 20)
    for p_ in (jaw, sk):
        c.drawPath(p_, P("#000000", 160, blur=18))
    bone = skia.GradientShader.MakeLinear([(0, 300), (0, 730)], [col(BONE), col(BONE_D)])
    # răng
    teeth_u = [(x, 572 - (x - 470) * 0.10 if x > 470 else 590) for x in range(380, 840, 44)]
    for x, y in teeth_u:
        c.drawPath(path([(x - 16, y - 6), (x + 16, y - 6), (x + 2, y + 50)], smooth=False), P(BONE))
        c.drawPath(path([(x - 16, y - 6), (x + 16, y - 6), (x + 2, y + 50)], smooth=False), P(INK, stroke=5))
    for x in range(420, 800, 46):
        y = 640 - (x - 420) * 0.07
        c.drawPath(path([(x - 15, y + 8), (x + 15, y + 8), (x + 4, y - 40)], smooth=False), P(BONE))
        c.drawPath(path([(x - 15, y + 8), (x + 15, y + 8), (x + 4, y - 40)], smooth=False), P(INK, stroke=5))
    c.drawPath(jaw, P(BONE, shader=bone)); c.drawPath(jaw, P(INK, stroke=12))
    c.drawPath(sk, P(BONE, shader=bone)); c.drawPath(sk, P(INK, stroke=12))
    # các hốc sọ: hốc mắt, hốc trước mắt, lỗ mũi, hốc thái dương, hốc hàm
    holes = [path([(372, 420), (418, 392), (462, 410), (470, 462), (440, 520), (400, 516), (378, 470)]),
             path([(520, 420), (620, 400), (700, 432), (690, 488), (600, 508), (530, 486)]),
             path([(776, 420), (820, 428), (826, 458), (790, 462)]),
             path([(250, 452), (312, 420), (340, 470), (318, 548), (262, 556), (240, 500)]),
             path([(560, 650), (660, 636), (690, 660), (600, 684)])]
    for h in holes:
        c.drawPath(h, P(RED_D)); c.drawPath(h, P(RED, 255, blur=22)); c.drawPath(h, P(INK, stroke=10))
    c.drawCircle(436, 456, 16, P("#FFB347", 255, blur=6)); c.drawCircle(436, 456, 8, P("#FFF1C2"))   # ánh mắt
    # vết nứt / đường khớp
    for ln in ([(470, 330), (500, 380), (480, 420)], [(700, 360), (720, 400)], [(300, 600), (330, 560)]):
        c.drawPath(path(ln, close=False, smooth=False), P(INK, 200, stroke=5))
    c.restore()
    return s


# ------------------------------------------------------------------ 2. ốc cúc (ammonite)
def ammonite():
    s = skia.Surface(N, N); c = s.getCanvas()
    radial_bg(c, "#2A1A12", "#0A0706")
    cx, cy, R, b = N / 2, N / 2 + 6, 390, 0.19
    c.drawCircle(cx, cy, R + 30, P(RED, 120, blur=60))
    r = lambda th: R * math.exp(-b * th)
    def pt(th, rr): return (cx + rr * math.cos(th - 0.6), cy + rr * math.sin(th - 0.6))
    # từng vòng xoắn: vùng giữa r(θ) và r(θ+2π)
    T = 6 * math.pi
    outer = [pt(t, r(t)) for t in np.linspace(0, T, 600)]
    inner = [pt(t, r(t + 2 * math.pi)) for t in np.linspace(T, 0, 600)]
    shell = skia.Path(); shell.moveTo(*outer[0])
    for q in outer[1:] + inner: shell.lineTo(*q)
    shell.close()
    c.drawPath(shell, P("#000000", 150, blur=20))
    grad = skia.GradientShader.MakeRadial((cx - 120, cy - 140), R * 1.4, [col("#F3D9A4"), col("#C58A45"), col("#6E4520")])
    c.drawPath(shell, skia.Paint(AntiAlias=True, Shader=grad))
    # gân ngang trên mỗi vòng (cong hình chữ S nhẹ)
    for t in np.linspace(0.15, T - 0.3, 95):
        r0, r1 = r(t + 2 * math.pi), r(t)
        a = pt(t, r0); m = pt(t + 0.06, (r0 + r1) / 2); e = pt(t + 0.02, r1)
        p_ = skia.Path(); p_.moveTo(*a); p_.quadTo(*m, *e)
        w = max(2.0, 7 * r1 / R)
        c.drawPath(p_, P("#5A3618", 230, stroke=w)); c.drawPath(p_, P("#FFF0C8", 90, stroke=w * 0.35))
    # rãnh xoắn
    groove = skia.Path(); groove.moveTo(*outer[0])
    for q in outer[1:]: groove.lineTo(*q)
    c.drawPath(groove, P(INK, stroke=10)); c.drawPath(shell, P(INK, stroke=12))
    # vùng tâm
    c.drawCircle(*pt(T, 0), r(T) + 4, P("#3B2210"))
    return s


# ------------------------------------------------------------------ 3. dấu chân khủng long ăn thịt
def footprint():
    s = skia.Surface(N, N); c = s.getCanvas()
    radial_bg(c, "#B8452E", "#3A0D08", cy=0.5)
    # hạt đá
    rng = np.random.default_rng(4)
    for _ in range(2500):
        x, y = rng.uniform(0, N), rng.uniform(0, N)
        c.drawCircle(x, y, rng.uniform(0.6, 2.2), P("#000000" if rng.random() < 0.6 else "#FFD9B0", int(rng.uniform(15, 45))))
    cx, cy = N / 2, 640
    def toe(ang, L, w):
        a = math.radians(ang - 90); ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux
        base = (cx + ux * 20, cy + uy * 20)
        pts = []
        for t, ww in ((0, 1.0), (0.3, 1.0), (0.6, 0.9), (0.82, 0.7), (0.95, 0.42)):
            pts.append((base[0] + ux * L * t + nx * w * ww / 2, base[1] + uy * L * t + ny * w * ww / 2))
        tip = (base[0] + ux * (L + 55), base[1] + uy * (L + 55))
        pts.append(tip)
        for t, ww in ((0.95, 0.42), (0.82, 0.7), (0.6, 0.9), (0.3, 1.0), (0, 1.0)):
            pts.append((base[0] + ux * L * t - nx * w * ww / 2, base[1] + uy * L * t - ny * w * ww / 2))
        return path(pts)
    toes = [toe(-36, 270, 150), toe(0, 310, 158), toe(36, 270, 150)]
    heel = skia.Path(); heel.addOval(skia.Rect.MakeXYWH(cx - 150, cy - 40, 300, 230))
    shape = heel
    for t in toes: shape = skia.Op(shape, t, skia.PathOp.kUnion_PathOp)
    c.save(); c.translate(0, 10)
    c.drawPath(shape, P("#000000", 170, blur=30))
    deep = skia.GradientShader.MakeRadial((cx, cy - 120), 420, [col("#F4E6C8"), col("#D8C29A")])
    c.drawPath(shape, skia.Paint(AntiAlias=True, Shader=deep))
    c.drawPath(shape, P("#6B4A2C", 140, stroke=26, blur=10))     # bóng lõm ở mép
    c.drawPath(shape, P(INK, stroke=12))
    c.restore()
    return s


for i, fn in enumerate([skull, ammonite, footprint], 1):
    surf = fn()
    arr = surf.makeImageSnapshot().toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)
    Image.fromarray(arr[..., :3]).save(f"avatar_{i}.png")
from PIL import ImageDraw
prev = Image.new("RGB", (3 * 360 + 40, 400), (240, 240, 240))
for i in range(3):
    im = Image.open(f"avatar_{i + 1}.png").resize((340, 340), Image.LANCZOS)
    m = Image.new("L", (340, 340), 0); ImageDraw.Draw(m).ellipse((0, 0, 339, 339), fill=255)
    prev.paste(im, (20 + i * 360, 30), m)
prev.save("_preview.jpg", quality=90)
