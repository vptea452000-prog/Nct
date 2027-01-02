"""Xếp chữ phong phú cho Short quay ngang (từ #30): mỗi câu một cỡ, một chỗ, một kiểu chữ theo giọng, TỰ TRÁNH nhân vật.
  python3 tools/xep_chu.py mask shorts/vivid_<tên>.py   → dò vùng nhân vật trên file gốc (vài khung mỗi câu), lưu <SP>/mask_chu.npz
  python3 tools/xep_chu.py xep  shorts/vivid_<tên>.py   → chọn chỗ + cỡ cho từng câu, lưu shorts/chu_<tên>.json, in % chữ chạm nhân vật, xuất tờ ảnh <SP>/chu*.jpg
Cấu hình khai CHU = [(khung_đầu, khung_cuối|None, "lời|ngắt dòng", giọng, màu[, tuỳ chọn])]; giọng = khoá của GIONG.
manga_video.py vẽ chữ theo file json này (CHU_JSON)."""
import json, os, re, runpy, sys
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); FD = f"{ROOT}/assets/fonts"
# giọng → (font, cỡ muốn, cỡ nhỏ nhất, góc nghiêng tối đa, hiệu ứng vào)
GIONG = {"diu": ("CaveatBrush", 112, 78, 0, "mo"),             # thì thầm, dịu dàng
         "noi": ("LuckiestGuy", 98, 66, 4, "nay"),             # bình luận vui, đời thường
         "het": ("Bangers", 168, 92, 7, "rung"),               # hét
         "don": ("Knewave", 158, 88, 7, "dap"),                # tên đòn
         "ma": ("Creepster", 124, 74, 3, "mo"),                # bóng đen, điềm xấu
         "gian": ("PermanentMarker", 112, 66, 5, "nay"),       # quyết tâm, thúc giục
         "cung": ("Anton", 128, 74, 0, "dap")}                 # dứt khoát, căng
W, H = 1920, 1080
# vùng dùng được: chừa mép; góc trên phải + mép phải bị nút và tiêu đề của YouTube Shorts che (file dọc xoay 90°)
X0, X1, Y0, Y1 = 60, 1600, 50, 1040
CAM = [(0, 0, 560, 90), (900, 0, W, 165)]                      # tên kênh; cột nút Shorts
S = 4                                                          # xếp trên lưới 480x270


def font(name, size): return ImageFont.truetype(f"{FD}/{name}.ttf", int(size))


def sprite(lines, fname, size, color, color2=None, angle=0):
    """khối chữ nhiều dòng (dòng có từ kéo dài to hơn) → ảnh RGBA đã nghiêng."""
    big = [bool(re.search(r"([A-Z])\1\1", l)) for l in lines]
    fs = [font(fname, size * (1.0 if b or not any(big) else 0.62)) for b in big]
    sw = [max(5, int(f.size * 0.085)) for f in fs]
    box = [f.getbbox(l, stroke_width=s) for f, l, s in zip(fs, lines, sw)]
    ws = [b[2] - b[0] for b in box]; hs = [b[3] - b[1] for b in box]; gap = int(size * 0.02)
    w, h = max(ws) + 24, sum(hs) + gap * (len(lines) - 1) + 24
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sh = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); y = 8; o = max(4, int(size * 0.045))
    fill = Image.new("L", (w, h), 0); df = ImageDraw.Draw(fill)
    for l, f, s, b, bw, bh in zip(lines, fs, sw, box, ws, hs):
        x = (w - bw) // 2 - b[0]; yy = y - b[1]
        ds.text((x + o, yy + o), l, font=f, fill=(0, 0, 0, 150), stroke_width=s, stroke_fill=(0, 0, 0, 150))
        d.text((x, yy), l, font=f, fill=(12, 10, 16, 255), stroke_width=s, stroke_fill=(12, 10, 16, 255))
        df.text((x, yy), l, font=f, fill=255); y += bh + gap
    im = Image.alpha_composite(sh, im)
    c = np.zeros((h, w, 3), np.float32); c[:] = color
    if color2 is not None:
        k = np.linspace(0, 1, h)[:, None, None]; c = c * (1 - k) + np.array(color2, np.float32) * k
    c = Image.fromarray(np.dstack([c.astype(np.uint8), np.asarray(fill)]), "RGBA")
    im = Image.alpha_composite(im, c)
    return im.rotate(angle, expand=True, resample=Image.BICUBIC) if angle else im


_SP = {}


def ve_chu(img, t, chu):
    """vẽ các câu đang hiện ở giây t lên ảnh RGBA 1920x1080, có hiệu ứng vào và mờ nhanh lúc ra."""
    for i, g in enumerate(chu):
        t1 = g["t1"] if g["t1"] is not None else 1e9
        if not g["t0"] <= t < t1: continue
        if i not in _SP: _SP[i] = sprite(g["lines"], g["font"], g["size"], tuple(g["color"]), g["color2"], g["angle"])
        im = _SP[i]; u = t - g["t0"]; fx = g["fx"]; k = lambda d: 1 - (1 - min(1.0, u / d)) ** 3
        sc, al, dx, dy = 1.0, min(1.0, (t1 - t) / 0.07), 0.0, 0.0
        if fx == "mo": al *= k(0.22); dy = (1 - k(0.3)) * 26
        elif fx == "nay": al *= k(0.08); sc = 1 + 0.10 * np.sin(np.pi * min(1, u / 0.26)) - 0.4 * (1 - k(0.14))
        elif fx == "dap": al *= k(0.08); sc = 1 + 0.75 * (1 - k(0.16))
        elif fx == "rung":
            al *= k(0.06); sc = 1 + 0.35 * (1 - k(0.14)); q = np.exp(-u / 0.16) * 13
            dx, dy = q * np.sin(u * 95), q * np.cos(u * 71)
        if abs(sc - 1) > 0.004: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
        if al < 0.995: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v, a=al: int(v * a)))
        x, y = int(round(g["cx"] + dx - im.width / 2)), int(round(g["cy"] + dy - im.height / 2))
        im = im.crop((max(0, -x), max(0, -y), min(im.width, W - x), min(im.height, H - y))); img.alpha_composite(im, (max(0, x), max(0, y)))


def xem(cfg, name):
    """ghép chữ lên khung gốc ở giữa mỗi câu → tờ ảnh xem nhanh (không cần làm nét)."""
    ch = json.load(open(f"{ROOT}/shorts/chu_{name}.json")); cap = cv2.VideoCapture(cfg["SRC"]); F = []
    while True:
        ok, f = cap.read()
        if not ok: break
        F.append(cv2.resize(f, (960, 540)))
    T = []
    for r, g in zip(cfg["CHU"], ch):
        e = r[1] if r[1] is not None else len(F) - 1; n = (r[0] + e) // 2
        img = Image.fromarray(cv2.resize(F[min(n, len(F) - 1)], (W, H))[..., ::-1]).convert("RGBA")
        end = g["t1"] if g["t1"] is not None else g["t0"] + 1.5
        ve_chu(img, max((g["t0"] + end) / 2, min(g["t0"] + .3, end - .09)), ch); T.append(cv2.resize(np.asarray(img.convert("RGB"))[..., ::-1], (640, 360), interpolation=cv2.INTER_AREA))
    R = []                                                                 # câu đặt tay hoặc chạm nhân vật → xem lúc đầu / giữa / cuối
    for r, g in zip(cfg["CHU"], ch):
        if g["hit"] <= .10 and not (len(r) > 5 and "at" in r[5]): continue
        e = r[1] if r[1] is not None else len(F); end = g["t1"] if g["t1"] is not None else g["t0"] + 1.5
        for q in (.05, .5, .92):
            img = Image.fromarray(cv2.resize(F[min(int(r[0] + q * (e - r[0])), len(F) - 1)], (W, H))[..., ::-1]).convert("RGBA")
            ve_chu(img, (g["t0"] + end) / 2, ch); R.append(cv2.resize(np.asarray(img.convert("RGB"))[..., ::-1], (640, 360), interpolation=cv2.INTER_AREA))
    while len(R) % 6: R.append(np.zeros((360, 640, 3), np.uint8))
    if R: cv2.imwrite(f"{cfg['SP']}/chu_ky.jpg", cv2.resize(np.vstack([np.hstack(R[q:q + 6]) for q in range(0, len(R), 6)]), None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA), [1, 90])
    while len(T) % 4: T.append(np.zeros_like(T[0]))
    for j in range(0, len(T), 24): cv2.imwrite(f"{cfg['SP']}/chu{j // 24}.jpg", np.vstack([np.hstack(T[q:q + 4]) for q in range(j, min(j + 24, len(T)), 4)]), [1, 88])
    print("tờ ảnh:", (len(T) + 23) // 24)


def splits(text):
    """các cách ngắt dòng (1–3 dòng); có dấu | thì theo đúng dấu."""
    if "|" in text: return [text.split("|")]
    w = text.split(); n = len(w); out = [[text]]
    if n >= 2: out += sorted(([" ".join(w[:i]), " ".join(w[i:])] for i in range(1, n)), key=lambda l: abs(len(l[0]) - len(l[1])))[:2]
    if n >= 4: out += sorted(([" ".join(w[:i]), " ".join(w[i:j]), " ".join(w[j:])] for i in range(1, n - 1) for j in range(i + 1, n)), key=lambda l: max(map(len, l)) - min(map(len, l)))[:1]
    return out


def mask(cfg):
    """mỗi câu dò 4 khung bằng u2netp (nhanh) + 2 khung bằng isnet-anime (chậm, bắt nhân vật anime rõ hơn)."""
    sys.path.insert(0, f"{ROOT}/tools"); from style_fx import subject_mask
    cap = cv2.VideoCapture(cfg["SRC"]); total = int(cap.get(7)); need = {}
    for a, b, *_ in cfg["CHU"]:
        L = (b if b is not None else total) - 1 - a
        for q, slow in ((0.05, 0), (0.2, 1), (0.5, 0), (0.85, 1)): n = int(a + q * L); need[n] = need.get(n, 0) | slow
    N, M = [], []; i = 0
    while True:
        ok, f = cap.read()
        if not ok: break
        if i in need:
            f = cv2.resize(f, (640, 360), interpolation=cv2.INTER_AREA)
            m = subject_mask(f, ("isnet-anime", "u2netp") if need[i] else ("u2netp",))
            N.append(i); M.append((cv2.resize(m, (W // S, H // S)) * 255).astype(np.uint8)); print(i, flush=True)
        i += 1
    np.savez_compressed(f"{cfg['SP']}/mask_chu.npz", n=N, m=np.array(M)); print("mask:", len(N))


def xep(cfg, name):
    z = np.load(f"{cfg['SP']}/mask_chu.npz"); N, M = z["n"], z["m"].astype(np.float32) / 255; O = cfg["O"]; fps = cfg["_B"].get("SRC_FPS", 30)               # CHU ghi theo số khung của nguồn
    ban = np.zeros((H // S, W // S), np.float32)
    for a, b, c, d in CAM: ban[b // S:d // S, a // S:c // S] = 1
    out = []; prev = None
    for k, row in enumerate(cfg["CHU"]):
        a, b, text, g, col = row[:5]; op = row[5] if len(row) > 5 else {}
        fn, want, least, tilt, fx = GIONG[g]; want = op.get("size", want); least = min(least, want)
        e = b if b is not None else int(N[-1])
        idx = np.where((N >= a - 2) & (N <= e + 2))[0]
        occ = M[idx].max(0) * 0.5 + M[idx].mean(0) * 0.5                   # chỗ nhân vật đi qua trong lúc chữ hiện
        cam = ban.copy()                                                   # câu khác hiện cùng lúc → không đè
        for (a2, b2, *_), p in zip(cfg["CHU"], out):
            if p and a2 < e and (b2 if b2 is not None else 1e9) > a:
                bw, bh = p["box"]; cam[max(0, (p["cy"] - bh // 2) // S - 3):(p["cy"] + bh // 2) // S + 3, max(0, (p["cx"] - bw // 2) // S - 3):(p["cx"] + bw // 2) // S + 3] = 1
        occ = cv2.dilate(occ, np.ones((5, 5), np.uint8)); I = cv2.integral(occ); J = cv2.integral(cam)
        ang = op.get("angle", (1 if k % 2 else -1) * tilt); best = None
        if "at" in op:                                                     # chỉnh tay: đúng chỗ + đúng cỡ đã khai
            ls = splits(text)[0]; w, h = sprite(ls, fn, want, (255, 255, 255), angle=ang).size; cx, cy = op["at"]
            x, y = max(0, int(cx - w / 2) // S), max(0, int(cy - h / 2) // S)
            best = (0, cx, cy, int(want), ls, float(occ[y:y + h // S, x:x + w // S].mean()), (w, h))
        for sz in () if best else np.unique(np.linspace(least, want, 8).astype(int)):
            for ls in splits(text):
                im = sprite(ls, fn, sz, (255, 255, 255), angle=ang); w, h = im.size[0] // S, im.size[1] // S
                x = np.arange(X0 // S, X1 // S - w, 6); y = np.arange(Y0 // S, Y1 // S - h, 6)
                if not len(x) or not len(y): continue
                yy, xx = np.meshgrid(y, x, indexing="ij")
                box = lambda I: (I[yy + h, xx + w] - I[yy, xx + w] - I[yy + h, xx] + I[yy, xx]) / (w * h)
                hit, bad = box(I), box(J); cx, cy = (xx + w / 2) * S, (yy + h / 2) * S
                s = 1.25 * sz / want - 7.0 * np.maximum(hit - 0.01, 0) - 30 * bad - 0.05 * (len(ls) - 1)
                if prev: s = s - 0.45 * np.exp(-(((cx - prev[0]) / 380) ** 2 + ((cy - prev[1]) / 230) ** 2))   # đừng lặp chỗ câu trước
                s = s - 0.10 * ((cx - 860) / 800) ** 2                     # nhẹ tay kéo về gần giữa cho dễ đọc
                q = np.unravel_index(np.argmax(s), s.shape)
                if best is None or s[q] > best[0]: best = (float(s[q]), int(cx[q]), int(cy[q]), int(sz), ls, float(hit[q]), (w * S, h * S))
        _, cx, cy, sz, ls, hit, bx = best; prev = (cx, cy)
        out.append(dict(t0=O(a / fps), t1=None if b is None else O(b / fps), lines=ls, font=fn, size=sz, color=list(col), color2=op.get("c2"),
                        angle=ang, cx=cx, cy=cy, fx=op.get("fx", fx), hit=round(hit, 3), box=bx))
        print(f"{out[-1]['t0']:6.2f} {g:5s} cỡ {sz:3d} ({cx:4d},{cy:4d}) chạm {hit:4.0%} {'<<<' if hit > .12 else ''} {' / '.join(ls)}")
    p = f"{ROOT}/shorts/chu_{name}.json"; json.dump(out, open(p, "w"), ensure_ascii=False, indent=0); print("lưu", p)


if __name__ == "__main__":
    c = runpy.run_path(sys.argv[2])
    nm = os.path.basename(sys.argv[2])[6:-3]
    if sys.argv[1] == "mask": mask(c)
    else: xep(c, nm); xem(c, nm)
