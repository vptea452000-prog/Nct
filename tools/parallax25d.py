"""Video 2.5D (parallax) từ khung hình hoạt hình: cảnh gốc giữ màu, làm nét ESRGAN x4, nhân vật tách sạch đặt đúng chỗ,
nền dựng độ sâu (Depth Anything V2) để máy quay đẩy/lia vừa phải có thị sai thật. Không lọc manga, không khung nghiêng.
  python3 tools/parallax25d.py <cấu_hình.py> prep       # tách lớp + độ sâu, lưu vào WORK
  python3 tools/parallax25d.py <cấu_hình.py> preview    # ảnh kiểm tra từng cảnh
  python3 tools/parallax25d.py <cấu_hình.py>            # dựng video + nhạc
Cảnh (PANELS): t = giây trong video gốc, t0/t1 = giây trong video ra, cut = mô hình rembg (None = chỉ dùng độ sâu),
  win = (tâm x, tâm y) khung 9:16 theo tỉ lệ ảnh gốc, z0/z1 = phóng đầu/cuối, pan = (dx, dy) px khung ra,
  par = độ thị sai nền, fgk = nhân vật trôi thêm so với máy quay."""
import sys, os, math, subprocess, importlib.util, gc
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
spec = importlib.util.spec_from_file_location("cfg", sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
MODE = sys.argv[2] if len(sys.argv) > 2 else "render"
W, H = getattr(C, "SIZE", (1080, 1920)); FPS = getattr(C, "FPS", 30)
WORK = C.WORK; os.makedirs(WORK, exist_ok=True)
BEAT = 60.0 / C.BPM
FONT = os.path.join(ROOT, "assets/fonts/Cinzel.ttf")
DEPTH_MODEL = "/root/models/depth/da2s.onnx"


def bt(k):
    return k * BEAT


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def ease_io(x):                                              # mượt hơn smoothstep: bắt đầu/kết thúc rất êm
    x = min(max(x, 0.0), 1.0)
    return x * x * x * (x * (6 * x - 15) + 10)


# ───────────────────────────── chuẩn bị lớp ─────────────────────────────
def grab(t):
    cap = cv2.VideoCapture(C.SRC); n = int(round(t * C.SRC_FPS)); i = 0; fr = None
    while True:
        ok, f = cap.read()
        if not ok or i > n: break
        fr = f; i += 1
    x0, y0, x1, y1 = C.CROP
    fr = fr[y0:y1, x0:x1]
    return cv2.flip(fr, 1) if getattr(C, "FLIP", True) else fr


def guided(I, p, r, eps):
    """guided filter (He et al.): làm mép alpha bám theo nét vẽ của ảnh nét."""
    I = cv2.cvtColor(I, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    bf = lambda x: cv2.boxFilter(x, -1, (2 * r + 1, 2 * r + 1))
    mI, mp = bf(I), bf(p); cov = bf(I * p) - mI * mp; var = bf(I * I) - mI * mI
    a = cov / (var + eps); b = mp - a * mI
    return bf(a) * I + bf(b)


def keep_big(a, keep):
    b = (a > 0.5).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(b)
    if n <= 1: return a
    big = st[1:, cv2.CC_STAT_AREA].max()
    ok = np.zeros(n, bool); ok[1:] = st[1:, cv2.CC_STAT_AREA] >= keep * big
    return a * cv2.dilate(ok[lab].astype(np.uint8), np.ones((15, 15), np.uint8))


def depth_of(img):
    import onnxruntime as ort
    s = ort.InferenceSession(DEPTH_MODEL, providers=["CPUExecutionProvider"])
    h, w = img.shape[:2]; S = 518
    sc = S / max(h, w); nh, nw = int(round(h * sc / 14)) * 14, int(round(w * sc / 14)) * 14
    x = cv2.resize(img, (nw, nh), interpolation=cv2.INTER_AREA)[..., ::-1].astype(np.float32) / 255
    x = (x - np.array([0.485, 0.456, 0.406])) / np.array([0.229, 0.224, 0.225])
    d = s.run(None, {"pixel_values": x.transpose(2, 0, 1)[None].astype(np.float32)})[0][0]
    d = cv2.resize(d, (w, h), interpolation=cv2.INTER_CUBIC)
    lo, hi = np.percentile(d, 2), np.percentile(d, 98)
    d = np.clip((d - lo) / (hi - lo + 1e-6), 0, 1)                  # 1 = gần
    return cv2.GaussianBlur(d, (0, 0), 3)


def prep():
    from rembg import new_session, remove
    from lama_fill import lama_fill
    from esrgan_fx import Sharpen
    sh = Sharpen(); sess = {}
    for i, P in enumerate(C.PANELS):
        if os.path.exists(f"{WORK}/q{i}_depth.npy"): continue
        fr = grab(P["t"]); up = sh.up4(fr)
        cv2.imwrite(f"{WORK}/q{i}_up.png", up)
        if P.get("cut"):
            m = P["cut"]
            if m not in sess: sess.clear(); gc.collect(); sess[m] = new_session(m)
            a = np.array(remove(Image.fromarray(up[..., ::-1]), session=sess[m], only_mask=True)).astype(np.float32) / 255
            a = keep_big(a, P.get("keep", 0.03))
            a = np.clip(guided(up, a, 6, 1e-3), 0, 1)                 # mép bám nét vẽ
            lo = P.get("a_lo", 0.25); a = np.clip((a - lo) / (0.75 - lo), 0, 1)   # mép gọn, không loang
            if P.get("kill_hue"):
                hsv = cv2.cvtColor(up, cv2.COLOR_BGR2HSV)
                h0, h1 = P["kill_hue"]
                bad = ((hsv[..., 0] >= h0) & (hsv[..., 0] <= h1) & (hsv[..., 1] > 70)).astype(np.float32)
                a = a * (1 - cv2.GaussianBlur(cv2.dilate(bad, np.ones((9, 9), np.uint8)), (0, 0), 3))
            np.save(f"{WORK}/q{i}_alpha.npy", a.astype(np.float16))
            hole = cv2.resize((a > 0.05).astype(np.uint8), (fr.shape[1], fr.shape[0]), interpolation=cv2.INTER_AREA)
            hole = cv2.dilate((hole > 0).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17)))
            plate = sh.up4(lama_fill(fr, hole * 255, shadow=False))
        else:
            plate = up
        cv2.imwrite(f"{WORK}/q{i}_plate.png", plate)
        np.save(f"{WORK}/q{i}_depth.npy", depth_of(plate if P.get("cut") else up).astype(np.float16))
        print("xong cảnh", i, P["t"], flush=True)


# ───────────────────────────── dựng hình ─────────────────────────────
def load():
    out = []
    for i, P in enumerate(C.PANELS):
        d = dict(P)
        d["plate"] = cv2.imread(f"{WORK}/q{i}_plate.png")
        d["depth"] = np.load(f"{WORK}/q{i}_depth.npy").astype(np.float32)
        if P.get("cut"):
            d["up"] = cv2.imread(f"{WORK}/q{i}_up.png")
            d["A"] = np.load(f"{WORK}/q{i}_alpha.npy").astype(np.float32)
        if P.get("grade"):
            for k in ("plate", "up"):
                if k in d: d[k] = grade(d[k], **P["grade"])
        if "up" in d and P.get("ink", 0) > 0:                         # nét nhân vật đậm hơn: dò nét tối, làm dày rồi tô đậm
            g = cv2.cvtColor(d["up"], cv2.COLOR_BGR2GRAY)
            bh = cv2.morphologyEx(g, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
            ln = (bh > 28).astype(np.uint8)
            ln = cv2.dilate(ln, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (P.get("ink_w", 5),) * 2))
            ln = cv2.GaussianBlur(ln.astype(np.float32), (0, 0), 1.0)[..., None] * P["ink"]
            d["up"] = (d["up"] * (1 - ln) + np.array([18, 12, 16], np.float32) * ln).astype(np.uint8)
        if P.get("bg_dark"):                                          # nền tối, bớt màu, ngả lạnh → nhân vật nổi bật
            b = d["plate"].astype(np.float32) / 255
            gry = b.mean(axis=2, keepdims=True)
            b = gry + (b - gry) * P.get("bg_sat", 0.75)
            b = (b ** 1.15) * P["bg_dark"] * np.array(P.get("bg_tint", (1.1, 1.0, 0.9)), np.float32)
            d["plate"] = np.clip(b * 255, 0, 255).astype(np.uint8)
        if P.get("dof", 0) > 0:
            d["plate_blur"] = cv2.GaussianBlur(d["plate"], (0, 0), P["dof"])
        out.append(d)
    return out


def grade(img, sat=1.0, gamma=1.0, con=1.0):
    x = img.astype(np.float32) / 255
    x = np.clip((x - 0.5) * con + 0.5, 0, 1) ** gamma
    hsv = cv2.cvtColor((x * 255).astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[..., 1] = np.clip(hsv[..., 1] * sat, 0, 255)
    return cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)


GX, GY = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))


def camera(P, t):
    """ánh xạ khung ra → ảnh nguồn (x4): tâm cửa sổ, tỉ lệ (px nguồn / px ra)."""
    lt = t - P["t0"]; u = ease_io(lt / (P["t1"] - P["t0"]))
    ih, iw = P["plate"].shape[:2]
    base = min(ih / H, iw / W)                                       # cửa sổ vừa khít ảnh nguồn khi z = 1
    z = P.get("z0", 1.06) + (P.get("z1", 1.14) - P.get("z0", 1.06)) * u
    k = base / z
    pdx, pdy = P.get("pan", (0, 0))
    cx = P["win"][0] * iw + (u - 0.5) * pdx * k
    cy = P["win"][1] * ih + (u - 0.5) * pdy * k
    # rung tay rất nhẹ cho có hồn
    cx += math.sin(t * 1.3) * 2.0 * k; cy += math.cos(t * 1.1) * 1.5 * k
    for hb in P.get("hits", []):                                     # giật máy ở phách mạnh
        d = t - bt(hb)
        if 0 <= d < 0.3:
            amp = (1 - d / 0.3) ** 2 * 10 * k
            cx += math.sin(d * 80) * amp; cy += math.cos(d * 67) * amp
    return cx, cy, k, u


def D(P, d, off):
    """độ dời trên màn hình (px khung ra) của lớp có độ sâu d: quay vòng quanh điểm trục (pivot).
    Lớp gần trôi một chiều, lớp xa trôi ngược chiều → cảm giác máy quay lượn quanh nhân vật (2.5D)."""
    ox, oy = P.get("orb", (0, 0)); pv = P.get("pivot", 0.85)
    return ox * off * (d - pv), oy * off * (d - pv)


def render_panel(P, t):
    cx, cy, k, u = camera(P, t)
    off = (u - 0.5)
    sx = cx + (GX - W / 2) * k; sy = cy + (GY - H / 2) * k
    dep = cv2.remap(P["depth"], sx, sy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    ddx, ddy = D(P, dep, off)
    dz = P.get("z1", 1.14) - P.get("z0", 1.06)
    par = P.get("par", 0.25)
    mx = sx - ddx * k - dep * par * (sx - cx) * dz * off * 1.6
    my = sy - ddy * k - dep * par * (sy - cy) * dz * off * 1.6
    fr = cv2.remap(P["plate"], mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    if "plate_blur" in P:                                            # độ sâu trường ảnh: xa thì mờ
        fb = cv2.remap(P["plate_blur"], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
        w_ = np.clip((P.get("focus", 0.75) - dep) / 0.5, 0, 1)[..., None]
        fr = fr * (1 - w_) + fb * w_
    if "A" in P:
        fd = P.get("fg_depth", 1.0)
        fdx, fdy = D(P, fd, off)
        # nhún nhẹ như đang thở + lắc rất nhẹ quanh chân nhân vật
        br = 1 + P.get("breath", 0.012) * math.sin(2 * math.pi * t / (BEAT * 2))
        kf = k / (1 + P.get("fgk", 0.2) * dz * off * 2) / br
        fx = cx - fdx * k; fy = cy - fdy * k
        piv_y = H * 0.95
        ax = fx + (GX - W / 2) * kf
        ay = fy + (GY - piv_y) * kf * (1 / (1 + P.get("breath", 0.012) * 0.5 * math.sin(2 * math.pi * t / (BEAT * 2)))) + (piv_y - H / 2) * kf
        a = cv2.remap(P["A"], ax, ay, cv2.INTER_LINEAR, borderValue=0)
        c = cv2.remap(P["up"], ax, ay, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
        if P.get("halo", 0) > 0:                                      # quầng sáng mềm sau lưng nhân vật
            hl = cv2.GaussianBlur(cv2.resize(a, (W // 4, H // 4)), (0, 0), 14)
            hl = cv2.resize(hl, (W, H))[..., None]
            fr = fr + hl * np.array(P.get("halo_col", (255, 200, 120)), np.float32) * P["halo"]
        sh = cv2.GaussianBlur(cv2.remap(P["A"], ax - 16 * kf, ay - 20 * kf, cv2.INTER_LINEAR, borderValue=0), (0, 0), 18)[..., None]
        fr = fr * (1 - sh * P.get("shadow", 0.5))
        a3 = a[..., None]
        sw = P.get("stroke", 0)
        if sw > 0:                                                    # viền ngoài đậm quanh nhân vật
            ol = cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * sw + 1, 2 * sw + 1)))
            ol = cv2.GaussianBlur(ol, (0, 0), 0.8)[..., None]
            fr = fr * (1 - ol) + np.array(P.get("stroke_col", (14, 10, 12)), np.float32) * ol
        rim = P.get("rim", 0)
        if rim > 0:                                                   # viền sáng một phía (ánh sáng ngược)
            sh_a = np.roll(np.roll(a, 7, axis=1), 5, axis=0)
            edge = np.clip(a - sh_a, 0, 1)[..., None]
            c = c + edge * np.array(P.get("rim_col", (255, 235, 190)), np.float32) * rim
        fr = fr * (1 - a3) + c * a3
    # hạt bụi 3 lớp độ sâu (xa/giữa/gần) trôi theo cùng chuyển động máy → tăng chiều sâu
    if P.get("dust", True):
        fr = dust_layers(P, fr, t, off)
    return fr


PR = np.random.default_rng(11)
DUST = [dict(n=60, d=0.1, r=(1.5, 3), b=0.6, blur=1.2, v=12),
        dict(n=30, d=0.9, r=(3, 6), b=0.5, blur=2.5, v=30),
        dict(n=7, d=1.6, r=(22, 40), b=0.16, blur=12, v=60)]
for L in DUST:
    L["x"] = PR.uniform(0, 1, L["n"]); L["y"] = PR.uniform(0, 1, L["n"]); L["s"] = PR.uniform(*L["r"], L["n"]); L["ph"] = PR.uniform(0, 6.3, L["n"])


def dust_layers(P, fr, t, off):
    col = np.array(P.get("dust_col", (200, 225, 255)), np.float32)
    acc = np.zeros((H // 2, W // 2), np.float32)
    for L in DUST:
        lay = np.zeros((H // 2, W // 2), np.float32)
        dx, dy = D(P, L["d"], off)
        for j in range(L["n"]):
            x = (L["x"][j] * W + dx + math.sin(t * 0.7 + L["ph"][j]) * 20) % W
            y = (L["y"][j] * H + dy - t * L["v"]) % H
            fl = 0.6 + 0.4 * math.sin(t * 2.3 + L["ph"][j] * 5)
            cv2.circle(lay, (int(x / 2), int(y / 2)), max(1, int(L["s"][j] / 2)), fl, -1, cv2.LINE_AA)
        acc += cv2.GaussianBlur(lay, (0, 0), L["blur"] / 2) * L["b"]
    return fr + cv2.resize(acc, (W, H))[..., None] * col


yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = np.clip(1.0 - 0.5 * (((xx - W / 2) / (W * 0.6)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2), 0.35, 1)[..., None]
rng = np.random.default_rng(7)


def zoom_blur(fr, amt):
    """nhoè phóng (chuyển cảnh kiểu đẩy máy nhanh), amt 0..1."""
    if amt <= 0.01: return fr
    acc = fr.copy(); n = 7
    for j in range(1, n):
        s = 1 + amt * 0.10 * j / n
        M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, s)
        acc += cv2.warpAffine(fr, M, (W, H), borderMode=cv2.BORDER_REFLECT)
    return acc / n


def text_layer(P, lt):
    words = P["text"]; size = P.get("size", 72)
    font = ImageFont.truetype(FONT, size); font.set_variation_by_name("Bold")
    lines, cur = [], []
    for w_, c_ in words:
        if w_ == "/": lines.append(cur); cur = []
        else: cur.append((w_, c_))
    if cur: lines.append(cur)
    sp = font.getlength(" ")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
    shd = Image.new("L", (W, H), 0); ds = ImageDraw.Draw(shd)
    lh = int(size * 1.3); y = P.get("ty", int(H * 0.77)) - lh * len(lines) // 2
    k = 0; dur = P["t1"] - P["t0"]
    for ln in lines:
        tw = sum(font.getlength(w_) for w_, _ in ln) + sp * (len(ln) - 1); x = (W - tw) / 2
        for w_, c_ in ln:
            st = 0.15 + k * 0.14
            a = ease((lt - st) / 0.3) * (1 - ease((lt - (dur - 0.28)) / 0.22))
            if a > 0.01:
                off = (1 - ease((lt - st) / 0.3)) * 14
                dr.text((x, y + off), w_, font=font, fill=(c_ or (248, 244, 236)) + (int(255 * a),),
                        stroke_width=2, stroke_fill=(10, 10, 14, int(200 * a)))
                ds.text((x, y + off), w_, font=font, fill=int(235 * a), stroke_width=6)
            x += font.getlength(w_) + sp; k += 1
        y += lh
    t = np.array(lay).astype(np.float32) / 255
    s = cv2.GaussianBlur(np.array(shd).astype(np.float32) / 255, (0, 0), 10)[..., None]
    return t[..., :3][..., ::-1], t[..., 3:4], s


def compose(panels, t):
    i = max([j for j, P in enumerate(panels) if P["t0"] <= t] or [0]); i = min(i, len(panels) - 1)
    P = panels[i]; fr = render_panel(P, t)
    # chuyển cảnh: nhoè phóng ngắn quanh điểm cắt (cắt đúng phách)
    TB = 0.13
    if i + 1 < len(panels) and t > P["t1"] - TB: fr = zoom_blur(fr, (t - (P["t1"] - TB)) / TB)
    if i > 0 and t < P["t0"] + TB: fr = zoom_blur(fr, 1 - (t - P["t0"]) / TB)
    for hb in getattr(C, "FLASH", []):
        d = t - bt(hb)
        if 0 <= d < 0.3: fr = fr + (1 - d / 0.3) * 90
    if P.get("text"):
        rgb, a, s = text_layer(P, t - P["t0"])
        fr = fr * (1 - s * 0.55)
        fr = fr * (1 - a) + rgb * 255 * a
    fr = fr * VIG
    fr = fr * min(1.0, t / 0.25) * (1 - ease((t - (C.END - C.TAIL)) / C.TAIL))
    fr = fr + cv2.resize(rng.normal(0, 3, (H // 2, W // 2)).astype(np.float32), (W, H))[..., None]
    return np.clip(fr, 0, 255).astype(np.uint8)


def render():
    panels = load()
    if MODE == "preview":
        tiles = []
        for P in panels:
            for f in P.get("pv", [0.05, 0.95]):
                tiles.append(cv2.resize(compose(panels, P["t0"] + (P["t1"] - P["t0"]) * f), (W // 3, H // 3)))
        while len(tiles) % 6: tiles.append(np.zeros_like(tiles[0]))
        cv2.imwrite(f"{WORK}/preview25.jpg", np.vstack([np.hstack(tiles[k:k + 6]) for k in range(0, len(tiles), 6)]))
        print(f"{WORK}/preview25.jpg"); return
    n = int(round(C.END * FPS)); silent = f"{WORK}/video25.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", silent], stdin=subprocess.PIPE)
    for f in range(n):
        p.stdin.write(compose(panels, f / FPS).tobytes())
        if f % 60 == 0: print("khung", f, "/", n, flush=True)
    p.stdin.close(); p.wait()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-ss", f"{C.MUSIC_START:.3f}", "-t", f"{C.END:.3f}", "-i", C.MUSIC,
                    "-filter_complex", f"[1:a]afade=t=in:d=0.04,afade=t=out:st={C.END - C.TAIL:.3f}:d={C.TAIL:.3f}[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", C.OUT], check=True)
    print("ra:", C.OUT)


if MODE == "prep": prep()
else: render()
