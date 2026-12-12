"""Dựng video Shorts tiếng Anh từ video gốc + nhạc mới, theo cấu hình riêng từng video (shorts/<tên>.py).
- Xoá chữ gốc: mặt nạ tĩnh theo từng đoạn chữ (điểm sáng/đỏ xuất hiện >=50% số khung trong đoạn), vá nền.
- Dựng lại theo nhịp nhạc: mỗi cảnh gốc gán vào số phách; co giãn tốc độ cho vừa, phóng nhẹ khi cắt + đẩy chậm.
- Chữ mới: các khối xếp chồng (stack), canh lề 12% hai bên, tự xuống dòng; xuất hiện theo phách.
- Khổ ra 1080x1920 (9:16). Hình lật ngang so với bản gốc (mặc định; tắt bằng FLIP = False trong cấu hình).
  python3 tools/shorts_en.py shorts/<tên>.py <video_gốc> <nhạc> <video_ra> [preview]"""
import sys, subprocess, importlib.util
import numpy as np, cv2, librosa
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from text_layout import wrap
from smart_fill import smart_fill
LV = None                                            # vá bằng LaMa (nếu FILL = "lama")

CFG_PATH, SRC, MUSIC, OUT = sys.argv[1:5]
PREVIEW = "preview" in sys.argv[5:]
CLEAN_ONLY = any(a == "clean" or a.startswith("clean=") for a in sys.argv[5:])
# clean=<giây_đầu>-<giây_cuối>: chỉ vá lại đoạn này, phần còn lại lấy từ bản đã xoá chữ có sẵn
CLEAN_RANGE = next((tuple(map(float, a[6:].split("-"))) for a in sys.argv[5:] if a.startswith("clean=")), None)                 # chỉ xuất bản gốc đã xoá chữ (lưu đệm, dựng lại nhiều lần không phải vá lại)
CLEAN_SRC = SRC.rsplit(".", 1)[0] + "_clean.mp4"
import os
USE_CLEAN = (not CLEAN_ONLY) and os.path.exists(CLEAN_SRC)
spec = importlib.util.spec_from_file_location("cfg", CFG_PATH); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
FPS, OW, OH = 30, 1080, 1920
FONTS = {"b": "/usr/share/fonts/opentype/inter/Inter-Bold.otf", "xb": "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf",
         "sb": "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", "i": "/usr/share/fonts/opentype/inter/Inter-SemiBoldItalic.otf",
         "bi": "/usr/share/fonts/opentype/inter/Inter-BoldItalic.otf"}
F_EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
# Kiểu Pixel: mặc định "16bit" (chủ kênh chốt 12/2026). Đổi bằng PIXEL = "8bit" | "gb" | None trong cấu hình, hoặc đối số pixel=<kiểu> (pixel=off để tắt)
_pa = next((a[6:] for a in sys.argv[5:] if a.startswith("pixel=")), None)
PIXEL = (_pa if _pa != "off" else None) if _pa is not None else getattr(C, "PIXEL", "16bit")
FRAMES = "frames" in sys.argv[5:]                    # preview: lưu thêm từng khung cỡ thật
PIX = None
if PIXEL:
    from pixel_fx import Pixel
    PIX = Pixel(PIXEL, **getattr(C, "PIXEL_OPTS", {}))
# Làm nét cảnh gốc bị mờ (Real-ESRGAN): SHARPEN = [(giây_đầu, giây_cuối), …] theo thời gian video gốc
SH = None
if getattr(C, "SHARPEN", None):
    from esrgan_fx import Sharpen
    SH = Sharpen()
def sharpen(f, ts):
    if SH is None or not any(s0 <= ts < s1 for s0, s1 in C.SHARPEN):
        return f
    r = SH.restore(f, getattr(C, "SHARPEN_K", 4))
    r = cv2.addWeighted(r, 1.6, cv2.GaussianBlur(r, (0, 0), 2.2), -0.6, 0)          # thêm chút nét sau khi phục hồi
    lab = cv2.cvtColor(r, cv2.COLOR_BGR2LAB)                                         # tăng tương phản cục bộ (cảnh tối/nhạt trông rõ hơn)
    lab[..., 0] = cv2.createCLAHE(clipLimit=getattr(C, "SHARPEN_CLAHE", 2.0), tileGridSize=(8, 8)).apply(lab[..., 0])
    return cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
TB = getattr(C, "PIXEL_TEXT_BLOCK", 4)               # cỡ 1 điểm ảnh của chữ (px)
_FD = __file__.rsplit("/", 2)[0] + "/fonts/"
PFONTS = {"ps": _FD + "PressStart2P.ttf"}

MOFF = getattr(C, "MUSIC_OFFSET", 0.0)               # bỏ qua đoạn đầu bản nhạc (giây) để chỗ nhạc bùng lên trùng ý đồ dựng
y, sr = librosa.load(MUSIC, sr=22050, mono=True, offset=MOFF)
_, beats = librosa.beat.beat_track(y=y, sr=sr, units="time")
B = list(beats)
def T(x):
    """Thời điểm: số thực = giây; số nguyên = chỉ số phách (0 → 0 s)."""
    return float(x) if isinstance(x, float) else (0.0 if x == 0 else B[x])


if hasattr(C, "CUTS"):                               # cắt theo danh sách tiếng nhấn mạnh (giây, cảnh) — cảnh có thể là (giây_đầu, giây_cuối) trong video gốc
    END = T(C.END); TAIL = getattr(C, "TAIL", 1.0); DUR = END + TAIL
    TL = [(T(c[0]), T(C.CUTS[i + 1][0]) if i + 1 < len(C.CUTS) else DUR, c[1]) for i, c in enumerate(C.CUTS)]
else:
    TL = [(0.0 if b == 0 else B[b], B[b + n], sh) for b, n, sh in C.PLAN]
    END = B[C.END_BEAT]; TAIL = getattr(C, "TAIL", 1.0); DUR = END + TAIL
TL = [(round(a * FPS) / FPS, round(b * FPS) / FPS, sh) for a, b, sh in TL]   # điểm cắt đúng ranh giới khung hình gần phách nhất
PUNCH = sorted(T(p) for p in getattr(C, "PUNCH", []))   # "cắt zoom": cùng cảnh nhưng nhảy cận hơn đúng tiếng nhạc


def ease(q):
    q = min(1.0, max(0.0, q)); return q * q * (3 - 2 * q)


# ---------------------------------------------------------------- xoá chữ gốc
def build_masks(cap, sfps, NF):
    masks = []
    for seg in C.TEXT_SEGMENTS:                      # (bắt đầu, kết thúc) hoặc (bắt đầu, kết thúc, y0, y1) nếu mỗi đoạn chữ ở một chiều cao khác
        a, e = seg[:2]; y0, y1 = seg[2:4] if len(seg) >= 4 else C.TEXT_BAND
        acc = None; n = 0
        for fi in range(int(a * sfps) + 2, max(int(a * sfps) + 3, int(min(e, NF / sfps) * sfps) - 1), 2):
            cap.set(cv2.CAP_PROP_POS_FRAMES, fi); ok, f = cap.read()
            if not ok:
                break
            b, g, r = [f[y0:y1, :, k].astype(np.int16) for k in range(3)]
            m = ((r > 205) & (g > 205) & (b > 205)) | ((r > 150) & (r - g > 80) & (r - b > 70))
            acc = m.astype(np.float32) if acc is None else acc + m; n += 1
        full = np.zeros((int(cap.get(4)), int(cap.get(3))), np.uint8)
        if len(seg) >= 5 and isinstance(seg[4], tuple) and getattr(C, "MASK_MODE", "") == "static":
            from static_mask import static_text_mask       # chữ đứng yên: mặt nạ đúng hình chữ (độ lệch thời gian thấp)
            masks.append(static_text_mask(SRC, (seg[4][0], y0, seg[4][1], y1), a, min(e, NF / sfps), full.shape,
                                          getattr(C, "STATIC_SD", 40), getattr(C, "MASK_GROW", 25)))
            continue
        if acc is not None:
            st = (acc / n >= 0.5).astype(np.uint8)
            k_, lab, stats, _ = cv2.connectedComponentsWithStats(st)
            keep = np.zeros_like(st)
            for k in range(1, k_):
                if stats[k, cv2.CC_STAT_AREA] >= 4 and stats[k, cv2.CC_STAT_HEIGHT] < 110:
                    keep[lab == k] = 1
            full[y0:y1] = keep
            if len(seg) >= 5 and isinstance(seg[4], tuple):  # vùng chữ cố định (x0, x1) trong dải: phủ cả khối, không cần dò màu
                full[y0:y1, seg[4][0]:seg[4][1]] = 1
            elif len(seg) >= 5 and seg[4]:                 # có cờ (emoji) sau chữ: phủ cả khung chữ + cờ (cờ không trắng/đỏ nên không tự dò được)
                xs = [(stats[k, 0], stats[k, 0] + stats[k, 2]) for k in range(1, k_)
                      if 18 <= stats[k, cv2.CC_STAT_HEIGHT] < 90 and stats[k, cv2.CC_STAT_WIDTH] <= 60 and stats[k, cv2.CC_STAT_AREA] >= 20]
                ys_ = np.nonzero(keep.any(1))[0]
                if xs and len(ys_):
                    xa = min(a_ for a_, _ in xs); xb = max(b_ for _, b_ in xs)
                    full[y0 + max(0, ys_.min() - 6):y0 + ys_.max() + 8, max(0, xa - 6):min(full.shape[1], xb + seg[4])] = 1
        g_ = getattr(C, "MASK_GROW", 15)
        masks.append(cv2.dilate(full * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (g_, g_))))
    return masks


def build_wm_mask(cap, sfps, NF):
    """Logo mờ cố định của kênh gốc (nếu cấu hình WM_BOX): điểm sáng hơn lân cận ở phần lớn các khung."""
    if not getattr(C, "WM_BOX", None):
        return None
    x0, y0, x1, y1 = C.WM_BOX; acc = []
    for fi in range(0, NF, 3):
        cap.set(cv2.CAP_PROP_POS_FRAMES, fi); ok, f = cap.read()
        if not ok:
            break
        a = cv2.cvtColor(f[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY).astype(np.float32)
        acc.append(a - cv2.GaussianBlur(a, (0, 0), 6) > 5)
    m = (np.mean(acc, 0) > 0.5).astype(np.uint8) * 255
    full = np.zeros((int(cap.get(4)), int(cap.get(3))), np.uint8)
    full[y0:y1, x0:x1] = cv2.dilate(m, np.ones((9, 9), np.uint8))
    return full


def mask_at(ts, masks):
    m = None
    for seg, mk in zip(C.TEXT_SEGMENTS, masks):
        a, e = seg[:2]
        if a - 0.2 <= ts < e + 0.08:
            m = mk if m is None else (m | mk)
    return m


# ---------------------------------------------------------------- chữ mới
_emo = {}
def emoji(ch, h):
    if (ch, h) not in _emo:
        f = ImageFont.truetype(F_EMO, 109)
        im = Image.new("RGBA", (160, 140), (0, 0, 0, 0)); ImageDraw.Draw(im).text((10, 10), ch, font=f, embedded_color=True)
        im = im.crop(im.getbbox()); _emo[(ch, h)] = im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
    return _emo[(ch, h)]


def layout(el):
    """el: dict(text, size, font, color, emoji, stroke) → danh sách dòng đã ngắt + chiều cao."""
    fnt = ImageFont.truetype(FONTS[el.get("font", "b")], el["size"])
    extra = (emoji(el["emoji"], int(el["size"] * 0.95)).width + 12) if el.get("emoji") else 0
    lines = wrap([el["text"]], fnt, OW, extra)
    lh = int(el["size"] * 1.22)
    return fnt, lines, lh


def draw_el(img, el, top, alpha):
    fnt, lines, lh = layout(el)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    color = el.get("color", (255, 255, 255)); stroke = el.get("stroke", 4)
    for i, l in enumerate(lines):
        yc = top + i * lh + lh / 2
        tw = fnt.getlength(l); last = i == len(lines) - 1
        fe = emoji(el["emoji"], int(el["size"] * 0.95)) if el.get("emoji") and last else None
        x = OW / 2 - (tw + ((fe.width + 12) if fe else 0)) / 2
        d.text((x, yc), l, font=fnt, fill=color + (255,), anchor="lm", stroke_width=stroke, stroke_fill=(10, 8, 8, 255))
        if fe:
            lay.alpha_composite(fe, (int(x + tw + 12), int(yc - fe.height / 2)))
    sh = lay.filter(ImageFilter.GaussianBlur(5)); sh = Image.composite(Image.new("RGBA", img.size, (0, 0, 0, 255)), Image.new("RGBA", img.size, (0, 0, 0, 0)), sh.getchannel("A").point(lambda v: int(v * 0.55)))
    for L in (sh, lay):
        if alpha < 0.999:
            L.putalpha(L.getchannel("A").point(lambda v: int(v * alpha)))
        img.alpha_composite(L)
    return len(lines) * lh


PF = {"ps": (_FD + "PressStart2P.ttf", 8, 7), "silk": (_FD + "Silkscreen.ttf", 8, 5), "silkb": (_FD + "Silkscreen-Bold.ttf", 8, 5)}


def pix_layout(el):
    """Font pixel vẽ đúng cỡ gốc 8 px rồi phóng nguyên lần k (nét vuông đều); k theo cỡ chữ, tự giảm nếu một từ quá dài."""
    big = el.get("font", "b") in ("xb",)
    path, N, cap = PF[getattr(C, "PIXEL_FONT_TITLE", "ps") if big else getattr(C, "PIXEL_FONT", "ps")]
    fnt = ImageFont.truetype(path, N)
    k = max(3, round(el["size"] * 0.72 * getattr(C, "PIXEL_TEXT_SCALE", 1.0) / cap))
    eh = N + 2; ew = pix_emoji(el["emoji"], eh).width + 2 if el.get("emoji") else 0
    longest = max(fnt.getlength(w) for w in el["text"].split())
    while k > 3 and longest * k > OW * 0.84:
        k -= 1
    lines = wrap([el["text"]], fnt, OW / k, ew)
    return fnt, lines, N + 4, eh, k


_pemo = {}
def pix_emoji(ch, h):
    if (ch, h) not in _pemo:
        im = emoji(ch, 120); im = im.resize((max(1, round(im.width * h / im.height)), h), Image.BOX)
        a = np.asarray(im).copy(); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); _pemo[(ch, h)] = Image.fromarray(a)
    return _pemo[(ch, h)]


def pix_draw_el(img, el, top, prog):
    """Chữ pixel: không khử răng cưa, viền đen cứng 1 điểm + bóng đổ, hiện dần kiểu đánh máy. top: px trên khung thật."""
    fnt, lines, lh, eh, k = pix_layout(el)
    W = int(np.ceil(OW / k)); H = len(lines) * lh + 4; color = el.get("color", (255, 255, 255))
    n = int(np.ceil(sum(len(l) for l in lines) * prog)) if prog < 1 else 10 ** 6
    txt = Image.new("L", (W, H), 0); d = ImageDraw.Draw(txt); d.fontmode = "1"; emo = []
    for i, l in enumerate(lines):
        y0 = 2 + i * lh + 2; tw = fnt.getlength(l); last = i == len(lines) - 1
        fe = pix_emoji(el["emoji"], eh) if el.get("emoji") and last else None
        x = round(W / 2 - (tw + ((fe.width + 2) if fe else 0)) / 2)
        vis = l[:max(0, n)]; n -= len(l)
        if vis:
            d.text((x, y0), vis, font=fnt, fill=255)
        if fe and n >= 0:
            emo.append((fe, (int(x + tw + 2), y0 + 4 - fe.height // 2)))
    m = np.asarray(txt) > 0
    if m.any() or emo:
        ol = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        sh = np.zeros_like(ol); sh[1:, 1:] = ol[:-1, :-1]
        a = np.zeros((H, W, 4), np.uint8)
        a[sh & ~ol] = (0, 0, 0, 140); a[ol] = (12, 10, 18, 255); a[m] = color + (255,)
        lay = Image.fromarray(a)
        for fe, pos in emo:
            lay.alpha_composite(fe, pos)
        lay = lay.resize((W * k, H * k), Image.NEAREST)
        ox = (OW - W * k) // 2
        img.alpha_composite(lay.crop((-ox if ox < 0 else 0, 0, min(W * k, OW - ox), H * k)), (max(0, ox), int(top) - 2 * k))
    return len(lines) * lh * k


def pix_panel(img, box, fill=(16, 14, 38), alpha=236, edge=(120, 235, 255), b=6):
    """Khung hội thoại kiểu game 16-bit (góc vát theo khối, viền sáng + viền tối, bóng đổ) — dùng làm nền chữ che vùng đã xoá chữ gốc."""
    x0, y0, x1, y1 = box
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    def notched(o, col):                               # hình chữ nhật vát mỗi góc 1 khối
        X0, Y0, X1, Y1 = x0 + o, y0 + o, x1 - o, y1 - o
        d.rectangle((X0 + b, Y0, X1 - b, Y1), fill=col); d.rectangle((X0, Y0 + b, X1, Y1 - b), fill=col)
    d.rectangle((x0 + 2 * b, y1 + 1, x1 + b, y1 + b), fill=(0, 0, 0, 120)); d.rectangle((x1 + 1, y0 + 2 * b, x1 + b, y1 + b), fill=(0, 0, 0, 120))
    notched(0, (8, 6, 16, 255)); notched(b // 2, edge + (255,)); notched(b // 2 + b, (8, 6, 16, 255)); notched(2 * b, fill + (alpha,))
    img.alpha_composite(lay)


def _hud_val(keys, t):
    ks = [(T(a), v) for a, v in keys]
    if t <= ks[0][0]:
        return ks[0][1]
    for (a, va), (b, vb) in zip(ks[:-1], ks[1:]):
        if a <= t < b:
            return va + (vb - va) * (t - a) / max(1e-6, b - a)
    return ks[-1][1]


def pix_hud(img, t):
    """Thanh máu kiểu game 16-bit (thiết kế riêng của kênh) kể diễn biến trận: máu tụt khi trúng đòn, hồi khi 'BOND', về 0 → FAINTED.
    C.HUD = dict(y=px, bars=[dict(name=…|names=[(t, tên)], side="left"/"right", keys=[(t, hp 0–100)], glow=[(t0, t1)], ko=t)])"""
    H = C.HUD
    if not (T(H.get("from", 0.0)) <= t < (T(H["to"]) if H.get("to") is not None else DUR)):
        return
    fnt = ImageFont.truetype(PFONTS["ps"], 8); W, Hh = OW // TB, OH // TB
    lay = Image.new("RGBA", (W, Hh), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); d.fontmode = "1"
    y0 = H.get("y", 372) // TB; BW = H.get("w", 100); BH = 7
    blink = int(t * 8) % 2 == 0
    for bar in H["bars"]:
        hp = max(0.0, min(100.0, _hud_val(bar["keys"], t)))
        name = bar.get("name", "")
        for a, nm in bar.get("names", []):
            if t >= T(a):
                name = nm
        glow = any(T(a) <= t < T(b) for a, b in bar.get("glow", []))
        x0 = W // 2 - 7 - BW if bar["side"] == "left" else W // 2 + 7
        def txt(x, y, s, col):
            for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1), (1, 1)):
                d.text((x + dx, y + dy), s, font=fnt, fill=(12, 10, 18, 255))
            d.text((x, y), s, font=fnt, fill=col)
        txt(x0 if bar["side"] == "left" else x0 + BW - int(fnt.getlength(name)), y0, name, (255, 255, 255, 255))
        by = y0 + 11
        d.rectangle((x0 - 1, by - 1, x0 + BW + 1, by + BH + 1), fill=(12, 10, 18, 255))      # khung
        d.rectangle((x0, by, x0 + BW, by + BH), fill=(46, 44, 66, 255))
        col = (96, 222, 104) if hp > 50 else (250, 206, 64) if hp > 22 else (240, 72, 72)
        if glow:
            col = (120, 235, 255) if blink else (200, 250, 255)
        n = int(round(BW * hp / 100))
        if n > 0 and not (hp <= 22 and hp > 0 and not glow and not blink):           # máu thấp: nhấp nháy
            d.rectangle((x0 + (BW - n if bar["side"] == "right" else 0), by, x0 + (BW if bar["side"] == "right" else n), by + BH), fill=col + (255,))
            hx0 = x0 + (BW - n if bar["side"] == "right" else 0)
            d.line((hx0, by + 1, hx0 + n, by + 1), fill=tuple(min(255, c + 70) for c in col) + (255,))   # ánh sáng trên thanh
        for k in range(1, 10):                                                          # vạch chia ô
            d.line((x0 + k * BW // 10, by, x0 + k * BW // 10, by + BH), fill=(12, 10, 18, 120))
        if glow:
            s = "BOND!"; txt(x0 + (0 if bar["side"] == "left" else BW - int(fnt.getlength(s))), by + BH + 4, s, (120, 235, 255, 255) if blink else (255, 255, 255, 255))
        ko = bar.get("ko")                                # ko = t | (t0, t1): chữ hạ gục chỉ hiện trong khoảng (đối thủ mới xuất hiện sau đó)
        k0, k1 = ko if isinstance(ko, tuple) else (ko, None)
        if ko is not None and t >= T(k0) and (k1 is None or t < T(k1)):
            s = bar.get("ko_text", "FAINTED"); txt(x0 + (0 if bar["side"] == "left" else BW - int(fnt.getlength(s))), by + BH + 4, s, (240, 72, 72, 255))
    vs = "VS"; txt(W // 2 - int(fnt.getlength(vs)) // 2, y0 + 10, vs, (255, 214, 74, 255))
    img.alpha_composite(lay.resize((OW, OH), Image.NEAREST))


def pix_draw_texts(img, t):
    if getattr(C, "HUD", None):
        pix_hud(img, t)
    for g in C.TEXT:
        a0, a1 = T(g["from"]), (T(g["to"]) if g["to"] is not None else DUR)
        if not (a0 <= t < a1 - 0.06):
            continue
        if g.get("panel"):
            pix_panel(img, g["panel"], edge=g.get("panel_edge", (120, 235, 255)))
        top = g["top"]
        for el in g["items"]:
            ta = T(el["at"]) if el.get("at") is not None else a0
            fnt, lines, lh, eh, k = pix_layout(el)
            if t >= ta:
                dur = min(0.4, max(el.get("fade", 0.2), 0.012 * len(el["text"])))
                pix_draw_el(img, el, top, min(1.0, (t - ta) / dur))
            top += len(lines) * lh * k + el.get("gap", 14)


def draw_texts(img, t):
    if PIX is not None:
        return pix_draw_texts(img, t)
    for g in C.TEXT:
        a0, a1 = T(g["from"]), (T(g["to"]) if g["to"] is not None else DUR)
        if not (a0 <= t < a1):
            continue
        out_a = 1 - ease((t - (a1 - 0.12)) / 0.12) if g["to"] is not None else 1
        top = g["top"]
        for el in g["items"]:
            ta = T(el["at"]) if el.get("at") is not None else a0
            h = sum(layout(el)[2] for _ in [0]) * len(layout(el)[1])
            if t >= ta:
                al = ease((t - ta) / el.get("fade", 0.2)) * out_a
                pop = 1.0
                draw_el(img, el, top, al)
            top += h + el.get("gap", 14)


def channel_layer():
    if PIX is not None:                              # logo kênh bằng font pixel
        fnt = ImageFont.truetype(PFONTS["ps"], 8); lay = Image.new("RGBA", (OW // TB, OH // TB), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); d.fontmode = "1"
        d.text((lay.width // 2, C.CHANNEL_Y // TB + 4), C.CHANNEL, font=fnt, fill=(235, 235, 235, 95), anchor="mm")
        return lay.resize((OW, OH), Image.NEAREST)
    fnt = ImageFont.truetype(FONTS["xb"], 40); lay = Image.new("RGBA", (OW, OH), (0, 0, 0, 0))
    l, t, r, b = fnt.getbbox(C.CHANNEL)
    tmp = Image.new("L", (r - l + 20, b - t + 20), 0); ImageDraw.Draw(tmp).text((10 - l, 10 - t), C.CHANNEL, font=fnt, fill=255)
    tmp = tmp.resize((int(tmp.width * 0.82), tmp.height), Image.LANCZOS)
    lay.paste(Image.new("RGBA", tmp.size, (235, 235, 235, 255)), (int(OW / 2 - tmp.width / 2), C.CHANNEL_Y), tmp.point(lambda v: int(v * 0.32)))
    return lay


# ---------------------------------------------------------------- dựng
SFPS = getattr(C, "SRC_FPS", 30)
def src_time(t):
    for i, (a, b, sh) in enumerate(TL):
        if a <= t < b or (i == len(TL) - 1 and t >= a):
            s0, s1 = C.SHOTS[sh] if isinstance(sh, int) else sh; span = s1 - s0; L = b - a
            ts = s0 + (t - a) * span / L if L >= span * 0.95 else s0 + (t - a)
            # giữ trong cảnh, cách hai mép ~1,5 khung: thời điểm cắt cảnh gốc chỉ chính xác ±1 khung, làm tròn có thể lấy nhầm
            # khung đầu cảnh kế tiếp → lóe 1 khung lúc chuyển cảnh
            ts = min(max(ts, s0 + 0.6 / SFPS), s1 - 1.6 / SFPS)
            return ts, a, b, (s0, s1)
    return C.SHOTS[-1][1] - 0.05, TL[-1][0], TL[-1][1], C.SHOTS[-1]


def to_916(fr):
    h, w = fr.shape[:2]
    if (w, h) == (OW, OH):
        return fr
    k = OW / w; nh = int(round(h * k)); oy = (OH - nh) // 2
    kb = max(OW / w, OH / h); bg = cv2.resize(fr, (int(w * kb) + 1, int(h * kb) + 1), interpolation=cv2.INTER_AREA)
    bx, by = (bg.shape[1] - OW) // 2, (bg.shape[0] - OH) // 2
    canvas = (cv2.GaussianBlur(bg[by:by + OH, bx:bx + OW], (0, 0), 28) * 0.5).astype(np.uint8)
    canvas[oy:oy + nh] = cv2.resize(fr, (OW, nh), interpolation=cv2.INTER_CUBIC); return canvas


WMM = None


_FB = {}
def frost_band(fr, y0, y1, feather=60):
    """Dải kính mờ ngang (mép trên/dưới mềm): làm mờ mạnh + tối nhẹ, giữ màu cảnh."""
    H = fr.shape[0]
    if (y0, y1, H) not in _FB:
        yy = np.arange(H, dtype=np.float32)
        a = np.clip(np.minimum((yy - (y0 - feather)) / feather, ((y1 + feather) - yy) / feather), 0, 1)
        _FB[(y0, y1, H)] = (a * a * (3 - 2 * a))[:, None, None]
    a = _FB[(y0, y1, H)]
    ys, ye = max(0, y0 - feather - 60), min(H, y1 + feather + 60)
    out = fr.astype(np.float32)
    bl = cv2.GaussianBlur(fr[ys:ye], (0, 0), 22).astype(np.float32) * 0.6
    out[ys:ye] = out[ys:ye] * (1 - a[ys:ye]) + bl * a[ys:ye]
    return out.astype(np.uint8)


def render(cur, ts, t, a, b, masks, CH):
    if USE_CLEAN:
        return finish(cur, t, a, b, CH, ts)
    m = mask_at(ts, masks)
    if WMM is not None:
        m = WMM if m is None else (m | WMM)
    if LV is not None:
        fr = LV.fill(int(round(ts * LV.sfps)), cur)
    else:
        fr = smart_fill(cur, m) if getattr(C, "SMART_FILL", True) else (cv2.inpaint(cur, m, 7, cv2.INPAINT_TELEA) if m is not None and m.any() else cur)
    return finish(fr, t, a, b, CH, ts)


def crop_src(fr):
    """CROP = (x0, y0, x1, y1): chỉ lấy vùng hình thật của video gốc (bỏ viền đen / khung sẵn có) trước khi dựng 9:16."""
    c = getattr(C, "CROP", None)
    return fr[c[1]:c[3], c[0]:c[2]] if c else fr


def finish(fr, t, a, b, CH, ts=0.0):
    fr = crop_src(fr)
    # NOFLIP: các đoạn cảnh gốc (giây) có chữ in sẵn trong hình (bảng so sánh kích thước…) → giữ nguyên chiều để chữ không bị ngược
    if getattr(C, "FLIP", True) and not any(s0 - 0.07 <= ts < s1 + 0.07 for s0, s1 in getattr(C, "NOFLIP", [])):   # dung sai ~2 khung (mốc cảnh gốc làm tròn) · lật ngang so với bản gốc (sau khi đã xoá chữ gốc, trước khi viết chữ mới)
        fr = cv2.flip(fr, 1)
    fr = to_916(fr)
    pu = [p for p in PUNCH if a + 0.05 < p <= t + 1e-6]      # các lần cắt zoom đã qua trong cảnh này
    ap = pu[-1] if pu else a
    z = (1.0 + 0.035 * (1 - ease((t - ap) / 0.3)) + 0.04 * ease((t - a) / max(0.5, b - a))) * (1.13 ** min(len(pu), 2))   # nhịp phóng khi cắt + đẩy chậm
    cy = C.ZOOM_CY
    fr = cv2.warpAffine(fr, cv2.getRotationMatrix2D((OW / 2, cy), 0, z), (OW, OH), borderMode=cv2.BORDER_REFLECT)
    if getattr(C, "FROST_BAND", None):                 # dải kính mờ cố định sau phần chữ (che sạch dấu vết chữ cũ)
        fr = frost_band(fr, *C.FROST_BAND)
    if PIX is not None:
        fr = PIX.apply(fr)
    img = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).convert("RGBA")
    img.alpha_composite(CH); draw_texts(img, t)
    out = np.asarray(img.convert("RGB")).astype(np.float32)
    if t > END:
        out *= max(0.0, 1 - (t - END) / TAIL)
    if t < 0.3:
        out *= t / 0.3
    return cv2.cvtColor(out.astype(np.uint8), cv2.COLOR_RGB2BGR)


def fit_pixel(cap):
    """Bảng màu pixel cố định cho cả video: lấy mẫu ~48 khung rải đều."""
    if PIX is None:
        return
    n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    for fi in np.linspace(0, n - 1, 48).astype(int):
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(fi)); ok, f = cap.read()
        if ok:
            PIX.feed(to_916(crop_src(f)))
    PIX.fit(); cap.set(cv2.CAP_PROP_POS_FRAMES, 0); print("pixel:", PIXEL, len(PIX.pal) if PIX.pal is not None else "không giảm", "màu")


def main():
    cap = cv2.VideoCapture(SRC); sfps = cap.get(cv2.CAP_PROP_FPS); NF = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    global WMM, LV
    if USE_CLEAN:                                    # đã có bản xoá chữ sẵn: dựng thẳng từ đó
        cap = cv2.VideoCapture(CLEAN_SRC); masks = None; CH = channel_layer(); print("dùng bản đã xoá chữ", CLEAN_SRC)
        fit_pixel(cap)
        return build(cap, sfps, NF, masks, CH)
    masks = build_masks(cap, sfps, NF); WMM = build_wm_mask(cap, sfps, NF); CH = channel_layer()
    if getattr(C, "FILL", "") == "lama":
        from lama_video import LamaVideo
        def mfn(fi):
            mk = mask_at(fi / sfps, masks)
            if WMM is not None:
                mk = WMM if mk is None else (mk | WMM)
            return mk
        cuts = sorted(set([a for a, _ in C.SHOTS] + [g[0] for g in C.TEXT_SEGMENTS] + [g[1] for g in C.TEXT_SEGMENTS]))
        LV = LamaVideo(SRC, sfps, NF, mfn, cuts)
    if CLEAN_ONLY:
        W, H = int(cap.get(3)), int(cap.get(4))
        pr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(sfps), "-i", "-",
                               "-c:v", "libx264", "-crf", "12", "-preset", "medium", "-pix_fmt", "yuv420p", CLEAN_SRC], stdin=subprocess.PIPE)
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        old = None
        if CLEAN_RANGE:
            os.replace(CLEAN_SRC, CLEAN_SRC + ".old.mp4"); old = cv2.VideoCapture(CLEAN_SRC + ".old.mp4")
        for fi in range(NF):
            ok, f = cap.read()
            if not ok:
                break
            if old is not None:
                _, of = old.read()
                if not (CLEAN_RANGE[0] <= fi / sfps <= CLEAN_RANGE[1]) and of is not None:
                    pr.stdin.write(of.tobytes()); continue
            m = mask_at(fi / sfps, masks)
            if WMM is not None:
                m = WMM if m is None else (m | WMM)
            fr = LV.fill(fi, f) if LV is not None else smart_fill(f, m)
            pr.stdin.write(fr.tobytes())
            if fi % 100 == 0:
                print(f"{fi}/{NF}", flush=True)
        pr.stdin.close(); pr.wait(); print("xong", CLEAN_SRC); return
    return build(cap, sfps, NF, masks, CH)


def build(cap, sfps, NF, masks, CH):
    if PREVIEW:
        tiles = []
        for bt in C.PREVIEW_BEATS:
            t = T(bt) + 0.45; ts, a, b, sh = src_time(t)
            fi = min(NF - 1, int(round(ts * sfps))); cap.set(cv2.CAP_PROP_POS_FRAMES, fi); ok, f = cap.read()
            f = sharpen(f, fi / sfps)
            full = render(f, fi / sfps, t, a, b, masks, CH)
            if FRAMES:
                cv2.imwrite(OUT.rsplit(".", 1)[0] + f"_{len(tiles):02d}.png", full)
            tiles.append(cv2.resize(full, (270, 480), interpolation=cv2.INTER_AREA))
        while len(tiles) % 6:
            tiles.append(np.zeros_like(tiles[0]))
        cv2.imwrite(OUT, np.vstack([np.hstack(tiles[i:i + 6]) for i in range(0, len(tiles), 6)]))
        print(f"END {END:.2f}s"); return
    wav = OUT.rsplit(".", 1)[0] + "_nhac.wav"
    fin = "afade=t=in:st=0:d=0.25," if MOFF > 0 else ""
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{MOFF:.3f}", "-i", MUSIC, "-t", f"{DUR:.3f}", "-af", f"{fin}afade=t=out:st={END:.3f}:d={TAIL}", "-ar", "48000", wav], check=True)
    pr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                           "-i", wav, "-c:v", "libx264", "-crf", "19", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                           "-shortest", OUT], stdin=subprocess.PIPE)
    cap.set(cv2.CAP_PROP_POS_FRAMES, 0); pos = [0]; cache = {}

    def get(fi):                                     # đọc khung theo chỉ số (giữ vài khung gần nhất)
        fi = max(0, min(fi, NF - 1))
        if fi in cache:
            return cache[fi]
        if fi < pos[0] or fi > pos[0] + 60:
            cap.set(cv2.CAP_PROP_POS_FRAMES, fi); pos[0] = fi
        f = None
        while pos[0] <= fi:
            ok, f = cap.read()
            if not ok:
                break
            cache[pos[0]] = sharpen(f, pos[0] / sfps) if USE_CLEAN else f; pos[0] += 1
        for k in [k for k in cache if k < fi - 3]:
            del cache[k]
        return cache.get(fi, f)

    for i in range(int(DUR * FPS)):
        t = i / FPS; ts, a, b, sh = src_time(t)
        p = ts * sfps; f0 = int(p); w = p - f0
        nob = any(a_ <= ts < b_ for a_, b_ in getattr(C, "NOBLEND", []))   # hoạt hình vẽ 2 khung/lần, chuyển động nhanh: trộn khung ra bóng ma → lấy khung gần nhất
        if USE_CLEAN and not nob and 0.12 < w < 0.88 and (f0 + 1) / sfps < sh[1]:   # quay chậm: trộn 2 khung liền kề cho mượt
            cur = cv2.addWeighted(get(f0), 1 - w, get(f0 + 1), w, 0); fi = f0
        else:
            fi = min(int(round(p)), NF - 1); cur = get(fi)
        pr.stdin.write(render(cur, fi / sfps, t, a, b, masks, CH).tobytes())
    pr.stdin.close(); pr.wait(); print(f"xong {OUT} · {DUR:.2f}s")


if __name__ == "__main__":
    main()
