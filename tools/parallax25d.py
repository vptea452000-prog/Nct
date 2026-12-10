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
            a = np.clip((a - 0.25) / 0.5, 0, 1)                       # mép gọn, không loang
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


def render_panel(P, t):
    cx, cy, k, u = camera(P, t)
    ih, iw = P["plate"].shape[:2]
    # nền: lấy mẫu theo máy quay + dịch thêm theo độ sâu (gần dịch nhiều hơn xa) → thị sai
    sx = cx + (GX - W / 2) * k; sy = cy + (GY - H / 2) * k
    dep = cv2.remap(P["depth"], sx, sy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    par = P.get("par", 0.25)
    pdx, pdy = P.get("pan", (0, 0)); dz = P.get("z1", 1.14) - P.get("z0", 1.06)
    off = (u - 0.5)
    mx = sx + dep * par * (pdx * k * off - (sx - cx) * dz * off * 1.6)
    my = sy + dep * par * (pdy * k * off - (sy - cy) * dz * off * 1.6)
    fr = cv2.remap(P["plate"], mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    if P.get("bg_blur"):
        fr = cv2.GaussianBlur(fr, (0, 0), P["bg_blur"])
    if "A" in P:
        # nhân vật: theo máy quay, trôi/phóng thêm một chút (lớp gần nhất)
        fgk = P.get("fgk", 0.20)
        kf = k / (1 + fgk * dz * off * 2)
        fx = cx + pdx * k * off * fgk * 2; fy = cy + pdy * k * off * fgk * 2
        ax = fx + (GX - W / 2) * kf; ay = fy + (GY - H / 2) * kf
        a = cv2.remap(P["A"], ax, ay, cv2.INTER_LINEAR, borderValue=0)[..., None]
        c = cv2.remap(P["up"], ax, ay, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
        if P.get("shadow", 0.35):                                    # bóng mềm sát lưng nhân vật tách nó khỏi nền
            sh = cv2.GaussianBlur(cv2.remap(P["A"], ax - 10 * kf, ay - 14 * kf, cv2.INTER_LINEAR, borderValue=0), (0, 0), 14)[..., None]
            fr = fr * (1 - sh * P.get("shadow", 0.35))
        fr = fr * (1 - a) + c * a
    return fr


yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = np.clip(1.0 - 0.32 * (((xx - W / 2) / (W * 0.6)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2), 0.55, 1)[..., None]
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
