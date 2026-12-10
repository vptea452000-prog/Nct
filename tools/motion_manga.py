"""Motion manga (2.5D) từ video hoạt hình: mỗi cảnh = 1 khung tĩnh tách 2 lớp.
  - Lớp nhân vật: tách nền (rembg isnet-anime / birefnet), làm nét ESRGAN x4, giữ màu, có viền sáng + bóng đổ.
  - Lớp nền: vá chỗ nhân vật bằng LaMa → bộ lọc manga đen trắng (nét mực + chấm tông) → nhuộm tối + quầng sáng đáy.
  - Máy quay: nền trôi chậm, nhân vật trôi nhanh hơn (thị sai), nhún nhẹ theo phách; bụi sáng, viền tối, hạt phim.
  - Chữ kể chuyện: Cinzel in hoa có chân, hiện từng chữ, từ khoá tô màu.
  python3 tools/motion_manga.py <cấu_hình.py> prep     # tách lớp, lưu vào thư mục WORK
  python3 tools/motion_manga.py <cấu_hình.py> [preview] # dựng video (preview = ảnh giữa mỗi cảnh)"""
import sys, os, math, subprocess, importlib.util
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
spec = importlib.util.spec_from_file_location("cfg", sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
MODE = sys.argv[2] if len(sys.argv) > 2 else "render"
W, H, FPS = 1080, 1920, getattr(C, "FPS", 30)
WORK = C.WORK; os.makedirs(WORK, exist_ok=True)
BEAT = 60.0 / C.BPM
FONT = os.path.join(ROOT, "assets/fonts/Cinzel.ttf")


def bt(k):
    """thời điểm (giây, tính từ đầu video ra) của phách k."""
    return k * BEAT


# ───────────────────────────── tách lớp ─────────────────────────────
def grab(t):
    cap = cv2.VideoCapture(C.SRC); n = int(round(t * C.SRC_FPS)); i = 0; fr = None
    while True:
        ok, f = cap.read()
        if not ok or i > n: break
        fr = f; i += 1
    x0, y0, x1, y1 = C.CROP
    fr = fr[y0:y1, x0:x1]
    return cv2.flip(fr, 1) if getattr(C, "FLIP", True) else fr


def clean_alpha(a, keep=0.03, touch_fade=60):
    a = a.astype(np.float32) / 255
    b = (a > 0.5).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(b)
    if n > 1:
        big = st[1:, cv2.CC_STAT_AREA].max()
        ok = np.zeros(n, bool); ok[1:] = st[1:, cv2.CC_STAT_AREA] >= keep * big
        m = cv2.dilate(ok[lab].astype(np.uint8), np.ones((9, 9), np.uint8))
        a = a * m
    a = np.where(a < 0.06, 0, a)
    # cạnh nhân vật chạm mép khung gốc → mờ dần (không bị đứt thẳng giữa màn hình)
    h, w = a.shape; r = touch_fade
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    f = np.ones_like(a)
    if a[-3:].max() > 0.5: f *= np.clip((h - 1 - ys) / r, 0, 1)
    if a[:3].max() > 0.5: f *= np.clip(ys / r, 0, 1)
    if a[:, :3].max() > 0.5: f *= np.clip(xs / r, 0, 1)
    if a[:, -3:].max() > 0.5: f *= np.clip((w - 1 - xs) / r, 0, 1)
    return a * f


def tint_bg(gray_rgb, tint, dark):
    g = gray_rgb.astype(np.float32) / 255
    col = np.array(tint, np.float32)[None, None] / 255           # BGR
    out = g * dark + (1 - g) * 0.0
    out = out * (0.55 + 0.45 * col) + col * 0.06
    return np.clip(out * 255, 0, 255).astype(np.uint8)


def prep():
    from rembg import new_session, remove
    from lama_fill import lama_fill
    from esrgan_fx import Sharpen
    from manga_filter import manga
    sh = Sharpen(); sess = {}
    import gc
    for i, P in enumerate(C.PANELS):
        if os.path.exists(f"{WORK}/p{i}_manga.png"): continue          # đã làm rồi
        fr = grab(P["t"])
        cv2.imwrite(f"{WORK}/p{i}_src.png", fr)
        up = sh.up4(fr)                                              # x4, nét
        cv2.imwrite(f"{WORK}/p{i}_up.png", up)
        if P.get("cut"):
            m = P["cut"]
            if m not in sess: sess.clear(); gc.collect(); sess[m] = new_session(m)   # 1 mô hình 1 lúc cho đỡ tốn RAM
            a = np.array(remove(Image.fromarray(fr[..., ::-1]), session=sess[m], only_mask=True))
            a = clean_alpha(a, P.get("keep", 0.03), P.get("fade", 60))
            np.save(f"{WORK}/p{i}_alpha.npy", a)
            hole = cv2.dilate((a > 0.08).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)))
            plate = lama_fill(fr, hole * 255, shadow=False)
        else:
            plate = fr
        cv2.imwrite(f"{WORK}/p{i}_plate.png", plate)
        mg = manga(sh.up4(plate), width=2600, accent=False)
        cv2.imwrite(f"{WORK}/p{i}_manga.png", mg)
        print("xong cảnh", i, P["t"], flush=True)


# ───────────────────────────── dựng hình ─────────────────────────────
def load_panels():
    out = []
    for i, P in enumerate(C.PANELS):
        d = dict(P)
        up = cv2.imread(f"{WORK}/p{i}_up.png").astype(np.float32)
        mg = cv2.imread(f"{WORK}/p{i}_manga.png")
        d["bg"] = tint_bg(mg, P.get("tint", (120, 90, 60)), P.get("dark", 0.5)).astype(np.float32)
        if P.get("cut"):
            a = np.load(f"{WORK}/p{i}_alpha.npy")
            A = cv2.resize(a, (up.shape[1], up.shape[0]), interpolation=cv2.INTER_CUBIC)
            A = np.clip(A, 0, 1)
            ys, xs = np.nonzero(A > 0.1)
            y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
            pad = 160
            y0, x0 = max(0, y0 - pad), max(0, x0 - pad); y1, x1 = min(A.shape[0], y1 + pad), min(A.shape[1], x1 + pad)
            fg = up[y0:y1, x0:x1]; A = A[y0:y1, x0:x1]
            hsv = cv2.cvtColor(np.clip(fg, 0, 255).astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
            hsv[..., 1] = np.clip(hsv[..., 1] * P.get("sat", 1.15), 0, 255)
            fg = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32)
            if P.get("kill_hue"):                                     # bỏ mảnh nền sót (vd cỏ xanh) dính vào nhân vật
                h0, h1 = P["kill_hue"]
                bad = ((hsv[..., 0] >= h0) & (hsv[..., 0] <= h1) & (hsv[..., 1] > 70)).astype(np.float32)
                bad = cv2.GaussianBlur(cv2.dilate(bad, np.ones((15, 15), np.uint8)), (0, 0), 6)
                A = A * (1 - np.clip(bad * 1.5, 0, 1))
            glow = cv2.GaussianBlur(A, (0, 0), 28)
            glow = np.clip(glow * 1.6 - A * 0.9, 0, 1)
            d["fg"], d["A"], d["glow"] = fg, A, glow
            d["fg_box"] = (x1 - x0, y1 - y0)
            d["char_h"] = int(np.ptp(np.nonzero(A > 0.1)[0])) + 1
        else:
            d["full"] = up
        out.append(d)
    return out


def affine(src_w, src_h, cx, cy, scale, dx=0, dy=0, rot=0):
    """ma trận đưa tâm ảnh nguồn về (cx+dx, cy+dy) trên khung ra, phóng scale, xoay rot độ."""
    M = cv2.getRotationMatrix2D((src_w / 2, src_h / 2), rot, scale)
    M[0, 2] += cx + dx - src_w / 2; M[1, 2] += cy + dy - src_h / 2
    return M


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


rng = np.random.default_rng(7)
NP = 90
PART = dict(x=rng.uniform(0, W, NP), y=rng.uniform(0, H, NP), s=rng.uniform(1.5, 5.5, NP), v=rng.uniform(25, 90, NP),
            ph=rng.uniform(0, 6.28, NP), sw=rng.uniform(10, 40, NP))
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = np.clip(1.0 - 0.5 * (((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.48) / (H * 0.6)) ** 2), 0.4, 1)[..., None]
FLOOR = np.clip((yy - H * 0.55) / (H * 0.45), 0, 1)[..., None] ** 1.6


def focus_lines(seed, n=140, inner=0.34):
    r = np.random.default_rng(seed); img = np.zeros((H, W), np.float32)
    cx, cy = W / 2, H * 0.45; R = math.hypot(W, H)
    for _ in range(n):
        a = r.uniform(0, 2 * math.pi); r0 = r.uniform(inner, inner + 0.15) * R; wdt = r.uniform(2, 9)
        p0 = (cx + math.cos(a) * r0, cy + math.sin(a) * r0); p1 = (cx + math.cos(a) * R, cy + math.sin(a) * R)
        n_ = (-math.sin(a), math.cos(a))
        poly = np.array([[p0[0], p0[1]], [p1[0] + n_[0] * wdt * 4, p1[1] + n_[1] * wdt * 4], [p1[0] - n_[0] * wdt * 4, p1[1] - n_[1] * wdt * 4]], np.int32)
        cv2.fillPoly(img, [poly], 1.0)
    return cv2.GaussianBlur(img, (0, 0), 1.0)


LINES = [focus_lines(s) for s in range(4)]


def text_layer(P, lt):
    """chữ kể chuyện: hiện lần lượt từng chữ (mờ dần + nổi lên), mờ đi cuối cảnh."""
    words = P["text"]                                            # [(chữ, màu RGB|None)], "/" = xuống dòng
    size = P.get("size", 74)
    font = ImageFont.truetype(FONT, size); font.set_variation_by_name("Bold")
    lines, cur = [], []
    for w_, c_ in words:
        if w_ == "/": lines.append(cur); cur = []
        else: cur.append((w_, c_))
    if cur: lines.append(cur)
    sp = font.getlength(" ")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dg = ImageDraw.Draw(glow)
    lh = int(size * 1.28); y = P.get("ty", 1380) - lh * len(lines) // 2
    k = 0; dur = P["t1"] - P["t0"]
    for ln in lines:
        tw = sum(font.getlength(w_) for w_, _ in ln) + sp * (len(ln) - 1); x = (W - tw) / 2
        for w_, c_ in ln:
            st = 0.12 + k * 0.16
            a = ease((lt - st) / 0.28) * (1 - ease((lt - (dur - 0.30)) / 0.25))
            if a > 0.01:
                off = (1 - ease((lt - st) / 0.28)) * 18
                col = c_ or (245, 240, 230)
                dr.text((x, y + off), w_, font=font, fill=col + (int(255 * a),))
                dg.text((x, y + off), w_, font=font, fill=(0, 0, 0, int(230 * a)))
                if c_: dg.text((x, y + off), w_, font=font, fill=c_ + (int(200 * a),))
            x += font.getlength(w_) + sp; k += 1
        y += lh
    g = np.array(glow).astype(np.float32) / 255
    sh = cv2.GaussianBlur(g[..., 3], (0, 0), 9)
    colg = cv2.GaussianBlur(g[..., :3] * g[..., 3:4], (0, 0), 14)
    t = np.array(lay).astype(np.float32) / 255
    return t[..., :3][..., ::-1], t[..., 3:4], sh[..., None], colg[..., ::-1]


def render_panel(P, t):
    """khung BGR float 0..255 của cảnh P tại thời điểm t (giây, toàn video)."""
    lt = t - P["t0"]; u = lt / (P["t1"] - P["t0"])
    cam = P.get("cam", {})
    # nhún theo phách
    ph = (t / BEAT) % 1.0; pulse = math.exp(-ph * 7) * P.get("pulse", 0.012)
    shake = 0.0
    for hb in P.get("hits", []):
        d = t - bt(hb)
        if 0 <= d < 0.35: shake = max(shake, (1 - d / 0.35) * 18)
    sx, sy = (math.sin(t * 91) * shake, math.cos(t * 77) * shake)
    # nền
    bg = P["bg"]; bh, bw = bg.shape[:2]
    s_cover = max(W / bw, H / bh) * 1.10
    bz = s_cover * (1 + cam.get("bg_zoom", 0.05) * ease(u))
    bdx, bdy = cam.get("bg_pan", (-30, 0))
    M = affine(bw, bh, W / 2, H / 2, bz, bdx * (u - 0.5) * 2 + sx * 0.5, bdy * (u - 0.5) * 2 + sy * 0.5)
    fr = cv2.warpAffine(bg, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    gc = np.array(P.get("glow_col", (255, 200, 80)), np.float32)[None, None]
    fr = fr + FLOOR * gc * 0.30 * (1 + 0.6 * pulse / 0.012 * 0.3)
    if P.get("lines"):
        L = LINES[int(t * 12) % 4]
        fr = fr * (1 - L[..., None] * 0.55) + L[..., None] * 230 * P["lines"]
    if "full" in P:                                                 # khung truyện: ảnh màu đặt trong ô có viền
        img = P["full"]; ih, iw = img.shape[:2]
        pw, phh = P.get("panel_w", 930), P.get("panel_h", 800)
        rot = P.get("panel_rot", -2.0)
        z = max(pw / iw, phh / ih) * (1 + cam.get("fg_zoom", 0.12) * ease(u) + pulse)
        inner = np.zeros((phh, pw, 3), np.float32)
        Mi = affine(iw, ih, pw / 2, phh / 2, z, *cam.get("img_pan", (0, 0)))
        inner = cv2.warpAffine(img, Mi, (pw, phh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        b = 14
        card = np.full((phh + 2 * b, pw + 2 * b, 3), 238, np.float32); card[b:-b, b:-b] = inner
        card[:4] = card[-4:] = 10; card[:, :4] = card[:, -4:] = 10
        cy = P.get("cy", 860)
        Mc = affine(card.shape[1], card.shape[0], W / 2, cy, 1.0, sx, sy + (1 - ease(lt / 0.4)) * 60, rot)
        warped = cv2.warpAffine(card, Mc, (W, H), flags=cv2.INTER_LINEAR)
        mk = cv2.warpAffine(np.ones(card.shape[:2], np.float32), Mc, (W, H), flags=cv2.INTER_LINEAR)[..., None]
        shd = cv2.GaussianBlur(cv2.warpAffine(mk[..., 0], np.float32([[1, 0, 18], [0, 1, 26]]), (W, H)), (0, 0), 18)[..., None]
        fr = fr * (1 - shd * 0.6)
        fr = fr * (1 - mk) + warped * mk
    else:
        fg, A, gl = P["fg"], P["A"], P["glow"]; fh, fw = A.shape
        z = P.get("height", 1100) / P["char_h"] * (1 + cam.get("fg_zoom", 0.08) * ease(u) + pulse)
        fdx, fdy = cam.get("fg_pan", (40, 0))
        cx, cy = P.get("cx", W / 2), P.get("cy", 900)
        intro = (1 - ease(lt / 0.45)) * cam.get("rise", 50)
        M = affine(fw, fh, cx, cy, z, fdx * (u - 0.5) * 2 + sx, fdy * (u - 0.5) * 2 + sy + intro)
        a = cv2.warpAffine(A, M, (W, H), flags=cv2.INTER_LINEAR)[..., None]
        g = cv2.warpAffine(gl, M, (W, H), flags=cv2.INTER_LINEAR)[..., None]
        Ms = M.copy(); Ms[0, 2] += 26; Ms[1, 2] += 34
        sha = cv2.GaussianBlur(cv2.warpAffine(A, Ms, (W, H), flags=cv2.INTER_LINEAR), (0, 0), 16)[..., None]
        c = cv2.warpAffine(fg, M, (W, H), flags=cv2.INTER_LINEAR)
        rim = np.array(P.get("rim", (255, 230, 150)), np.float32)[None, None]
        fr = fr * (1 - sha * 0.55)
        fr = fr + g * rim * (0.55 + 0.25 * math.sin(t * 5.0))
        fr = fr * (1 - a) + c * a
    # bụi sáng
    dust = np.zeros((H, W), np.float32)
    for k in range(NP):
        x = (PART["x"][k] + math.sin(t * 0.9 + PART["ph"][k]) * PART["sw"][k]) % W
        y = (PART["y"][k] - t * PART["v"][k]) % H
        fl = 0.55 + 0.45 * math.sin(t * 3 + PART["ph"][k] * 3)
        cv2.circle(dust, (int(x), int(y)), int(PART["s"][k]), fl, -1, cv2.LINE_AA)
    dust = cv2.GaussianBlur(dust, (0, 0), 2.2)[..., None]
    fr = fr + dust * gc * 0.9
    fr = fr * VIG
    return fr


def compose(panels, t):
    cur = [P for P in panels if P["t0"] <= t < P["t1"]] or [panels[-1]]
    P = cur[0]; fr = render_panel(P, t)
    i = panels.index(P)
    XF = 0.22
    if i + 1 < len(panels) and not panels[i + 1].get("hard") and t > P["t1"] - XF:
        a = ease((t - (P["t1"] - XF)) / XF)
        fr = fr * (1 - a) + render_panel(panels[i + 1], t) * a
    # chớp trắng ở drop (giảm tuyến tính ~0,3 s ≈ 10 khung, không phải chớp 1 khung)
    for hb in getattr(C, "FLASH", []):
        d = t - bt(hb)
        if 0 <= d < 0.32: fr = fr + (1 - d / 0.32) * 130
    # chữ
    lt = t - P["t0"]
    if P.get("text"):
        rgb, a, sh, cg = text_layer(P, lt)
        fr = fr * (1 - sh * 0.75) + cg * 255 * 0.9
        fr = fr * (1 - a) + rgb * 255 * a
    # mờ đầu / cuối
    fr = fr * min(1.0, t / 0.25) * (1 - ease((t - (C.END - C.TAIL)) / C.TAIL))
    grain = rng.normal(0, 5, (H // 2, W // 2)).astype(np.float32)
    fr = fr + cv2.resize(grain, (W, H))[..., None]
    return np.clip(fr, 0, 255).astype(np.uint8)


def render():
    panels = load_panels()
    if MODE == "preview":
        tiles = []
        for P in panels:
            for f in P.get("pv", [0.6]):
                t = P["t0"] + (P["t1"] - P["t0"]) * f
                tiles.append(cv2.resize(compose(panels, t), (W // 3, H // 3)))
        while len(tiles) % 5: tiles.append(np.zeros_like(tiles[0]))
        rows = [np.hstack(tiles[k:k + 5]) for k in range(0, len(tiles), 5)]
        cv2.imwrite(f"{WORK}/preview.jpg", np.vstack(rows)); print(f"{WORK}/preview.jpg"); return
    n = int(round(C.END * FPS)); silent = f"{WORK}/video.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", silent], stdin=subprocess.PIPE)
    for f in range(n):
        p.stdin.write(compose(panels, f / FPS).tobytes())
        if f % 30 == 0: print("khung", f, "/", n, flush=True)
    p.stdin.close(); p.wait()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-ss", f"{C.MUSIC_START:.3f}", "-t", f"{C.END:.3f}", "-i", C.MUSIC,
                    "-filter_complex", f"[1:a]afade=t=in:d=0.04,afade=t=out:st={C.END - C.TAIL:.3f}:d={C.TAIL:.3f}[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", C.OUT], check=True)
    print("ra:", C.OUT)


if MODE == "prep": prep()
else: render()
