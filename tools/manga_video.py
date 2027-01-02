"""Biến video hoạt hình thành hoạt hình vẽ lại (mặc định manga đen trắng; STYLE = "comic" | "retro" | "duotone" | "neon" dùng tools/style_fx.py) (vẽ lại TỪNG khung, giữ nguyên chuyển động gốc):
nét mực đen đậm (nét vẽ sẵn của anime, làm nét bằng ESRGAN) + chấm tông xám theo độ sáng + mảng đen đặc, giấy trắng ngà.
Dựng theo danh sách cắt cảnh đúng phách của một cấu hình Shorts có sẵn (SEQ/CUTS, CROP, FLIP, bản đã xoá chữ).
  python3 tools/manga_video.py <cấu_hình_manga.py> [preview]"""
import sys, os, math, subprocess, importlib.util
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))


def load_cfg(p):
    s = importlib.util.spec_from_file_location(os.path.basename(p)[:-3], p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


C = load_cfg(sys.argv[1]); B = load_cfg(C.BASE)                 # B = cấu hình Shorts gốc (cắt cảnh, CROP…)
MODE = sys.argv[2] if len(sys.argv) > 2 else "render"
LAND = getattr(C, "LANDSCAPE", False)                    # quay ngang: dựng khung 1920x1080 đầy màn rồi xoay 90° thành file dọc 9:16 (người xem quay ngang điện thoại, đầu máy sang trái)
OW, OH, FPS = (1920, 1080, getattr(C, "FPS", 30)) if LAND else (1080, 1920, getattr(C, "FPS", 30))
VW, VH = 1080, 1920                                      # cỡ file xuất
SFPS = B.SRC_FPS
FONT = os.path.join(ROOT, "assets/fonts/Bangers.ttf")


# ───────────────────────── bộ lọc manga ─────────────────────────
def _uniform_screen(h, w, period, angle):
    """bản đồ ngưỡng chấm tròn, đã san phẳng về phân bố đều → tỉ lệ đen đúng bằng độ phủ yêu cầu."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    a = np.deg2rad(angle); u = xx * np.cos(a) + yy * np.sin(a); v = -xx * np.sin(a) + yy * np.cos(a)
    s = (np.cos(2 * np.pi * u / period) + np.cos(2 * np.pi * v / period))       # cao ở tâm chấm
    r = np.argsort(np.argsort(-s.ravel())).reshape(h, w).astype(np.float32) / (h * w)
    return r                                                                  # 0 = tâm chấm (đen trước)


class Manga:
    def __init__(self, size, period=5.5, angle=45, levels=None, ink_th=30, edge=0.85, ink_w=5):
        self.w, self.h = size
        self.scr = _uniform_screen(self.h, self.w, period, angle)
        self.hatch = None
        # (ngưỡng độ sáng L trên, độ phủ đen): sáng nhất → trắng, tối nhất → đen đặc
        self.levels = levels or [(0.70, 0.0), (0.54, 0.12), (0.38, 0.30), (0.22, 0.50), (0.10, 0.72), (0.0, 1.0)]   # đen đặc chỉ cho mảng rất tối → cảnh nước chớp sáng không nhấp nháy đen-trắng
        self.ink_th, self.edge, self.ink_w = ink_th, edge, ink_w
        self.ema = None
        rng = np.random.default_rng(3)
        self.grain = cv2.GaussianBlur(rng.normal(0, 1, (self.h, self.w)).astype(np.float32), (0, 0), 0.8) * 4

    def __call__(self, up):
        w, h = self.w, self.h
        img = cv2.resize(up, (w, h), interpolation=cv2.INTER_AREA)
        sm = cv2.bilateralFilter(img, 9, 50, 9)
        lab = cv2.cvtColor(sm, cv2.COLOR_BGR2LAB)
        L = lab[..., 0].astype(np.float32) / 255
        L = np.clip((L - 0.08) / 0.80, 0, 1) ** 0.9                         # kéo sáng phần giữa → truyện nhiều nền trắng
        L = cv2.GaussianBlur(L, (0, 0), 1.5)
        # ổn định độ sáng: cảnh gốc chớp sáng liên tục (lốc nước…) → kéo độ sáng trung bình về đường trung bình trượt của cảnh,
        # tránh cả mảng đổi trắng ↔ chấm ↔ đen nhấp nháy từng khung (không gây bóng ma vì chỉ dịch độ sáng, không trộn khung)
        mu = float(L.mean())
        self.ema = mu if self.ema is None else self.ema * 0.82 + mu * 0.18
        L = np.clip(L + np.clip(self.ema - mu, -0.18, 0.18), 0, 1)
        cov = np.zeros_like(L)
        for i, (lo, c) in enumerate(self.levels):
            hi = 1.01 if i == 0 else self.levels[i - 1][0]
            cov[(L >= lo) & (L < hi)] = c
        black = np.where(cov >= 0.999, 1.0, (self.scr < cov).astype(np.float32))
        # nét mực 1: nét vẽ tối sẵn có của anime (black-hat ở độ phân giải cao), làm dày
        g = cv2.cvtColor(up, cv2.COLOR_BGR2GRAY)
        sc = up.shape[1] / w
        k = max(7, int(round(sc * 7)) | 1)
        bh = cv2.morphologyEx(g, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
        ink = ((bh > self.ink_th) | (g < 38)).astype(np.uint8) * 255
        ink = cv2.morphologyEx(ink, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
        ink = cv2.dilate(ink, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (self.ink_w, self.ink_w)))
        ink = cv2.resize(ink, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
        ink = np.clip((ink - 0.15) / 0.3, 0, 1)
        # nét mực 2: ranh giới mảng màu/độ sáng (XDoG) → viền hình khối như nét bút
        gl = lab[..., 0].astype(np.float32) / 255
        g1 = cv2.GaussianBlur(gl, (0, 0), 1.1); g2 = cv2.GaussianBlur(gl, (0, 0), 1.1 * 1.6)
        d = (1 + 30) * g1 - 30 * g2
        xd = 1 - np.where(d >= 0.0, 1.0, 1 + np.tanh(18 * d))
        ed = cv2.Canny(cv2.GaussianBlur(lab, (3, 3), 0), 28, 70).astype(np.float32) / 255
        ed = cv2.GaussianBlur(cv2.dilate(ed, np.ones((2, 2), np.uint8)), (0, 0), 0.6)
        lines = np.clip(np.maximum(ink, np.maximum(xd * self.edge, ed * self.edge)), 0, 1)
        dark = np.clip(np.maximum(black, lines), 0, 1)
        paper = np.array([238, 243, 246], np.float32)                           # BGR giấy ngà
        out = paper[None, None] * (1 - dark[..., None]) + 14 * dark[..., None]
        out = out + self.grain[..., None] * (1 - dark[..., None])
        return np.clip(out, 0, 255).astype(np.uint8)


# ───────────────────────── dựng theo nhịp ─────────────────────────
TL = []
cuts = B.CUTS
SPD = {}                                               # tốc độ từng cảnh: CUTS có thể ghi (giây, (nguồn_đầu, nguồn_cuối), tốc_độ), vd 1.15 nhanh hơn, 0.9 chậm hơn
for i, cut in enumerate(cuts):
    a, sh = cut[0], cut[1]
    b = cuts[i + 1][0] if i + 1 < len(cuts) else B.END
    TL.append((a, b, sh))
    if len(cut) > 2: SPD[a] = float(cut[2])
T0, T1 = C.T0, C.T1                                    # khoảng thời gian (giây, theo video Shorts gốc) lấy làm bản thử


def src_time(t):
    for i, (a, b, sh) in enumerate(TL):
        if a <= t < b or (i == len(TL) - 1 and t >= a):
            s0, s1 = sh; span = s1 - s0; L = b - a
            if a in SPD: ts = s0 + (t - a) * SPD[a]           # tốc độ đặt tay cho cảnh này (không thêm khung, chỉ lặp/bỏ khung gốc)
            else: ts = s0 + (t - a) * span / L if L >= span * 0.95 and not getattr(B, "NO_STRETCH", False) else s0 + (t - a)   # NO_STRETCH: luôn đúng tốc độ thật, hết nguồn thì giữ khung cuối
            return min(max(ts, s0 + 0.6 / SFPS), s1 - 1.6 / SFPS), a, b
    raise ValueError(t)


def ease(x):
    x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)


class Src:
    """đọc khung gốc tuần tự theo chỉ số (video 60 fps tua lùi không chính xác)."""
    def __init__(self, path):
        self.path = path; self.cap = cv2.VideoCapture(path); self.i = -1; self.f = None

    def get(self, n):
        if n < self.i:
            self.cap = cv2.VideoCapture(self.path); self.i = -1
        while self.i < n:
            ok, f = self.cap.read()
            if not ok: break
            self.i += 1; self.f = f
        return self.f


def direct60(frame, compose, PW, PH):
    """Dựng thẳng 60 khung/giây từ nhịp vẽ thật (tools/cadence.py) — chuẩn từ #14, thay cho dựng 30 rồi nội suy:
      panels: làm nét + tô màu mỗi HÌNH VẼ đúng một lần (bỏ khung lặp của file gốc) → <OUT>_panels/<khung gốc>.jpg
      smooth: mỗi khung ra tính đúng thời điểm trên phim gốc (đã nhân tốc độ cảnh) → RIFE giữa hai hình vẽ liền nhau → ghép nền + chữ (chữ luôn nét) → mã hoá một lần
    Chạy lại sau khi ngắt: hình/đoạn đã xong được bỏ qua."""
    from cadence import plan
    base = C.OUT[:-4]; pdir = f"{base}_panels"; os.makedirs(pdir, exist_ok=True)
    i_, k_ = [int(x) for x in os.environ.get("SHARD", "0/1").split("/")]
    tl = [(a, b, s) for a, b, s in TL if a < T1 and b > T0]
    P = plan(C.SRC, B.CROP, [s for _, _, s in tl], SFPS, cache=f"{base}_cad.npz")
    if MODE == "panels":
        for (a, b, _), ks in zip(tl, P):
            j0 = round(len(ks) * i_ / k_); j1 = round(len(ks) * (i_ + 1) / k_)      # mỗi tiến trình một khúc liền nhau của cảnh → đọc video tuần tự
            for n, _, _ in ks[j0:j1]:
                pf = f"{pdir}/{n:06d}.jpg"
                if os.path.exists(pf): continue
                cv2.imwrite(pf + ".tmp.jpg", frame(a + 1e-3, n), [cv2.IMWRITE_JPEG_QUALITY, 98, cv2.IMWRITE_JPEG_SAMPLING_FACTOR, cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
                os.replace(pf + ".tmp.jpg", pf)
            print("panels", round(a, 2), flush=True)
        return
    from rife_half import Half
    from style_fx import crisp
    CR = getattr(C, "CRISP", dict(line=0.8, usm=0.8, clarity=0.25))      # đậm nét viền trên từng hình vẽ; None = tắt
    rife = Half(int(os.environ.get("OMP_NUM_THREADS", 4))); mem = {}
    MB = getattr(C, "MOTION_BLUR", 0.5)                                   # nhòe chuyển động ở pha nhanh: phần thời gian mỗi khung "màn trập" mở (0 = tắt, 0.5 = như máy quay phim — chủ kênh chọn 28/12/2026, dùng từ #24)

    def load(n):
        if n not in mem:
            while len(mem) >= 3: mem.pop(next(iter(mem)))
            im = cv2.imread(f"{pdir}/{n:06d}.jpg")
            if CR: im = crisp(im, **CR)
            mem[n] = im, rife.small(im)
        return mem[n]

    def panel_at(t):
        j = max(i for i, (a, _, _) in enumerate(tl) if a <= t + 1e-9 or i == 0)
        a, b, _ = tl[j]; ks = P[j]; ts = [x for _, x, _ in ks]
        # trải các hình của cảnh vừa khít thời lượng cảnh (hình cuối chỉ giữ nửa nhịp) → không khựng ở cuối cảnh
        step = float(np.median(np.diff(ts))) if len(ts) > 1 else 1.0
        x = ts[0] + (ts[-1] + 0.5 * step - ts[0]) * min(max((t - a) / (b - a), 0), 1)
        k = max(0, int(np.searchsorted(ts, x + 1e-6, side="right")) - 1)
        # giữa cảnh có cú đổi hình đột ngột: cũng trải các hình trước nó cho khít (hình cuối chỉ giữ nửa nhịp) → không đứng 4–5 khung rồi vọt (30/12/2026, #26)
        h0 = max([i for i in range(1, k + 1) if ks[i][2]], default=0); h1 = next((i for i in range(k + 1, len(ks)) if ks[i][2]), None); sq = 1.0
        if h1 and h1 - h0 >= 2 and not getattr(C, "HOLD_BEFORE_JUMP", False):
            sq = (ts[h1 - 1] + 0.5 * min(float(np.median(np.diff(ts[h0:h1]))), ts[h1] - ts[h1 - 1]) - ts[h0]) / (ts[h1] - ts[h0])
            x = ts[h0] + (x - ts[h0]) * sq; k = max(h0, int(np.searchsorted(ts, x + 1e-6, side="right")) - 1)
        if k + 1 >= len(ks) or ks[k + 1][2]: return load(ks[k][0])[0]         # hình cuối cảnh, hoặc ngay sau là chuyển cảnh/chớp → giữ nguyên hình
        st = max(ts[k], ts[k + 1] - 4 * SFPS / 30); w = (x - st) / (ts[k + 1] - st)         # hình đứng yên lâu: chỉ chuyển ở ~0,13 s cuối
        bl = MB * (ts[-1] + 0.5 * step - ts[0]) * sq / (tl[j][1] - tl[j][0]) / 60 / (ts[k + 1] - st)        # phần quãng đường đi trong lúc "màn trập" mở
        if not MB and w < 0.06: return load(ks[k][0])[0]
        if not MB and w > 0.94: return load(ks[k + 1][0])[0]
        (A, a), (B, b) = load(ks[k][0]), load(ks[k + 1][0])
        return rife(A, B, a, b, min(max(w, 0.02), 0.98), bl)

    F = 60; n = int(round((T1 - T0) * F)); PART = 150; sdir = f"{base}_d60"; os.makedirs(sdir, exist_ok=True)
    for s0 in range(0, n, PART):
        if (s0 // PART) % k_ != i_: continue
        if os.environ.get("ONLY") and str(s0 // PART) not in os.environ["ONLY"].split(","): continue      # thử vài đoạn 2,5 s
        pf = f"{sdir}/{s0:05d}_{min(n, s0 + PART):05d}.mp4"
        if os.path.exists(pf): continue
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{VW}x{VH}", "-r", str(F), "-i", "-",
                              "-c:v", "libx264", "-preset", "slow", "-crf", str(getattr(C, "CRF", 18)), "-maxrate", getattr(C, "MAXRATE", "18M"), "-bufsize", "18M", "-tune", "animation",   # trần 8M cũ làm mất nửa độ nét ở cảnh nhiều chuyển động
                              "-pix_fmt", "yuv420p", pf + ".tmp.mp4"], stdin=subprocess.PIPE)
        for f in range(s0, min(n, s0 + PART)):
            t = T0 + f / F; p.stdin.write(compose(panel_at(t), t).tobytes())
        p.stdin.close()
        assert p.wait() == 0; os.replace(pf + ".tmp.mp4", pf); print("đoạn 60", s0, "/", n, flush=True)


def main():
    from esrgan_fx import Sharpen, Anime6B
    sh = (Anime6B if getattr(C, "ESRGAN_MODEL", "") == "anime6b" else Sharpen)() if getattr(C, "ESRGAN", True) and MODE != "smooth" else None
    x0, y0, x1, y1 = B.CROP
    PW = OW - 2 * C.MARGIN; PH = int(round(PW * (y1 - y0) / (x1 - x0)))
    PX, PY = C.MARGIN, C.PANEL_CY - PH // 2
    FULL = getattr(C, "FULL", False)                     # cảnh tràn hết khung dọc 9:16 (không khung truyện)
    if FULL:
        PW, PH, PX, PY = OW, OH, 0, 0
    if LAND: FULL = False; PW, PH, PX, PY = OW, OH, 0, 0
    if FULL:
        CW = int(round((y1 - y0) * OW / OH))              # cửa sổ 9:16 trên ảnh gốc (cao bằng ảnh gốc)
    style = getattr(C, "STYLE", "manga")
    if style == "manga":
        mg = Manga((PW, PH), **getattr(C, "MANGA_OPTS", {}))
    elif style == "cel":                                        # tô màu đều (có trạng thái: bảng màu theo cảnh)
        from style_fx import Cel
        mg = Cel((PW, PH), **getattr(C, "STYLE_OPTS", {}))
    elif style == "vivid":                                      # giữ hình gốc, chỉ làm đậm màu + nét (chủ kênh chốt 12/2026, từ #10)
        from style_fx import subject_mask

        class _V:
            """STYLE_OPTS: sat (bão hoà), con (tương phản), gamma (<1 sáng hơn), clahe (tương phản cục bộ cho nét/chi tiết),
            subject = dict(sat=…, val=…): nhân vật đậm màu hơn nền (tách nền isnet-anime + u2netp)."""
            ema = None
            o = dict(sat=1.3, con=1.06, gamma=0.96, clahe=1.6, subject=None)
            o.update(getattr(C, "STYLE_OPTS", {}))
            cl = cv2.createCLAHE(clipLimit=o["clahe"], tileGridSize=(8, 8)) if o["clahe"] else None

            def __call__(self, crop):
                o = self.o
                img = cv2.resize(crop, (PW, PH), interpolation=cv2.INTER_AREA)
                if self.cl is not None:
                    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB); lab[..., 0] = self.cl.apply(lab[..., 0])
                    img = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
                f = img.astype(np.float32)
                f = np.clip((f - 128) * o["con"] + 128, 0, 255)
                if o["gamma"] != 1.0: f = 255.0 * (f / 255.0) ** o["gamma"]
                hsv = cv2.cvtColor(f.astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
                sat = np.full(hsv.shape[:2], o["sat"], np.float32); val = 1.0
                if o["subject"]:
                    m = subject_mask(img, o["subject"].get("models", ("isnet-anime", "u2netp")))
                    sat = sat * (1 + (o["subject"].get("sat", 1.2) - 1) * m)
                    val = 1 + (o["subject"].get("val", 0.95) - 1) * m
                hsv[..., 1] = np.clip(hsv[..., 1] * sat, 0, 255); hsv[..., 2] = np.clip(hsv[..., 2] * val, 0, 255)
                return cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
        mg = _V()
    elif style == "pixel":                                      # pixel art 16-bit (tools/pixel_fx.py): bảng màu cố định cả video, lưới khối đứng yên
        from pixel_fx import Pixel

        class _P:
            """PIXEL_SUBJECT = dict(sat=…, val=…, models=(…)): tách nhân vật khỏi nền → nhân vật màu đậm hơn nền
            (tăng bão hoà, hạ nhẹ độ sáng) trước khi hạ lưới khối; bảng màu ưu tiên thêm mẫu màu nhân vật."""
            ema = None
            px = Pixel(getattr(C, "PIXEL", "16bit"), **getattr(C, "PIXEL_OPTS", {}))
            so = getattr(C, "PIXEL_SUBJECT", None)

            def boost(self, img):
                if not self.so: return img, None
                from style_fx import subject_mask
                m = subject_mask(img, self.so.get("models", ("isnet-anime", "u2netp")))
                hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV).astype(np.float32)
                hsv[..., 1] = np.clip(hsv[..., 1] * (1 + (self.so.get("sat", 1.3) - 1) * m), 0, 255)
                hsv[..., 2] = np.clip(hsv[..., 2] * (1 + (self.so.get("val", 0.94) - 1) * m), 0, 255)
                return cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR), m

            def __call__(self, crop):
                return self.px.apply(self.boost(cv2.resize(crop, (PW, PH), interpolation=cv2.INTER_AREA))[0])
        mg = _P()
    else:                                                       # kiểu khác trong style_fx (comic, retro, duotone, neon)
        from style_fx import STYLES

        class _S:
            ema = None
            def __call__(self, crop): return STYLES[style](crop, (PW, PH), **getattr(C, "STYLE_OPTS", {}))
        mg = _S()
    src = Src(C.SRC)
    _f0 = src.get(0)                                           # OpenCV tự xoay theo cờ xoay của file → kiểm tra CROP theo khung đã xoay
    if x1 > _f0.shape[1] or y1 > _f0.shape[0]:
        raise SystemExit(f"CROP {B.CROP} vượt khung gốc {_f0.shape[1]}x{_f0.shape[0]} (file có cờ xoay? xem ffprobe rotation)")
    cache = {}; last = None
    font_cache = {}; state = {}

    def src_frame(n):
        f = src.get(n)[y0:y1, x0:x1]
        return cv2.flip(f, 1) if getattr(B, "FLIP", True) else f

    def up_of(n):
        nonlocal last
        if n in cache: return cache[n]
        f = src_frame(n)
        small = cv2.resize(f, (64, 55), interpolation=cv2.INTER_AREA).astype(np.float32)
        if last is not None and last[0].shape == small.shape and np.abs(small - last[0]).mean() < getattr(C, "REUSE_TH", 0.8):   # khung giữ (anime vẽ 2–3 khung/ảnh) → dùng lại
            cache[n] = last[1]; return last[1]
        fh, fw = f.shape[:2]
        half = f if FULL else cv2.resize(f, (fw // 2, fh // 2), interpolation=cv2.INTER_AREA)   # tràn khung dọc: làm nét x4 cả khung gốc
        if sh and getattr(C, "ESRGAN_FULL", False) and not FULL:   # làm nét từ ảnh gốc đủ độ phân giải rồi thu về x2 → nét, nhiều chi tiết hơn (chậm ~4 lần)
            u = cv2.resize(sh.up4(f), (fw * 2, fh * 2), interpolation=cv2.INTER_AREA)
        else:
            u = sh.up4(half) if sh else cv2.resize(f, (fw * 2, fh * 2), interpolation=cv2.INTER_CUBIC)
        cache[n] = u; last = (small, u)
        if len(cache) > (4 if os.environ.get("SHARD") else 48): cache.pop(next(iter(cache)))                # ảnh x4 cả khung ~17 MB → giữ ít cho đỡ RAM
        return u

    def up_land(n, a):
        """quay ngang: lấy cửa sổ 16:9 đứng yên của cảnh (FRAMING: "wide" = hết bề ngang, hoặc (z, tâm_x, tâm_y)) rồi mới làm nét → dồn hết độ nét vào phần được thấy."""
        f = src_frame(n); fh, fw = f.shape[:2]; z, fx, fy = framing.get(round(a, 3), (1.0, 0.5, 0.5))
        cw = min(fw / z, fh * OW / OH); ch = cw * OH / OW
        L = int(round(min(max(fx * fw - cw / 2, 0), fw - cw))); T = int(round(min(max(fy * fh - ch / 2, 0), fh - ch)))
        f = f[T:T + int(ch), L:L + int(cw)]
        iw = min(f.shape[1], getattr(C, "LAND_IN", 720))   # bề ngang đưa vào ESRGAN x4 (720 → 2880, thu về 1920)
        if iw < f.shape[1]: f = cv2.resize(f, (iw, iw * OH // OW), interpolation=cv2.INTER_AREA)
        return sh.up4(f) if sh else cv2.resize(f, (OW, OH), interpolation=cv2.INTER_CUBIC)

    wlast = [None]

    def up_win(n, cxs):
        """tràn khung dọc: chỉ làm nét x4 phần cửa sổ dọc quanh tâm cxs (px khung gốc) → nhanh ~2,5 lần so với cả khung."""
        f = src_frame(n); fh, fw = f.shape[:2]
        pad = 10; half = CW // 2 + pad
        L = int(round(min(max(cxs - half, 0), max(0, fw - 2 * half))))
        key = (n, L)
        if key in cache: return cache[key]
        win = f[:, L:L + 2 * half]
        small = cv2.resize(win, (48, 64), interpolation=cv2.INTER_AREA).astype(np.float32)
        wl = wlast[0]
        if wl is not None and wl[0] == L and np.abs(small - wl[1]).mean() < 0.8:      # khung giữ, cùng vị trí cửa sổ → dùng lại
            cache[key] = wl[2]; return wl[2]
        u = (sh.up4(win) if sh else cv2.resize(win, (win.shape[1] * 4, fh * 4), interpolation=cv2.INTER_CUBIC), L)
        cache[key] = u; wlast[0] = (L, small, u)
        if len(cache) > (4 if os.environ.get("SHARD") else 48): cache.pop(next(iter(cache)))
        return u

    # ── máy quay bám trọng tâm nhân vật (chỉ khi tràn khung dọc) ──
    track = {}
    if FULL and getattr(C, "AUTO_FOCUS", True):
        import json, hashlib
        tf = C.OUT.replace(".mp4", "_track.json")
        if os.path.exists(tf):
            track = {float(k): v for k, v in json.load(open(tf)).items()}
        else:
            from rembg import new_session, remove
            ses = new_session(getattr(C, "TRACK_MODEL", "birefnet-general-lite"))
            half_w = CW / 2 / (x1 - x0)
            for a, b, _ in TL:
                if b <= T0 or a >= T1: continue
                ts_ = np.arange(max(a, T0), min(b, T1), 0.12).tolist() + [min(b, T1) - 0.03]
                xs = []
                for tt in ts_:
                    f = src_frame(int(round(src_time(tt)[0] * SFPS)))
                    al = np.array(remove(Image.fromarray(f[..., ::-1]), session=ses, only_mask=True)).astype(np.float32) / 255
                    if not (0.01 < al.mean() < 0.55): xs.append(None); continue          # không có nhân vật rõ (khói/nước phủ kín) → giữ máy
                    # nhân vật anime có nét viền dày đặc, khói/nước/hiệu ứng thì ít nét → nhân thêm mật độ nét để bám đúng nhân vật
                    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
                    ink = (cv2.morphologyEx(g, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))) > 25).astype(np.float32)
                    dens = cv2.GaussianBlur(ink, (0, 0), 12); dens /= dens.max() + 1e-6
                    w = al ** 2 * dens; tot = w.sum()
                    if tot < 1e-3 * al.size: xs.append(None); continue
                    xs.append(float((w.sum(0) * np.arange(al.shape[1])).sum() / tot / al.shape[1]))
                good = [x for x in xs if x is not None]
                xs = [x if x is not None else (np.mean(good) if good else 0.5) for x in xs]
                xs = np.clip(np.array(xs), half_w, 1 - half_w)
                if len(xs) >= 3:                                         # làm mượt: máy lia êm, không giật theo từng khung
                    k = np.exp(-0.5 * (np.arange(-3, 4) / 1.4) ** 2); k /= k.sum()
                    xs = np.convolve(np.pad(xs, 3, mode="edge"), k, mode="valid")
                vmax = getattr(C, "PAN_SPEED", 0.25) * 0.12                # giới hạn tốc độ lia (tỉ lệ khung gốc mỗi mẫu 0,12 s)
                for j in range(1, len(xs)): xs[j] = xs[j - 1] + np.clip(xs[j] - xs[j - 1], -vmax, vmax)
                if xs.max() - xs.min() < 0.04: xs[:] = xs.mean()          # dao động nhỏ → giữ máy đứng yên
                track[round(a, 3)] = [ts_, xs.tolist()]
                print("bám nhân vật cảnh", round(a, 2), np.round(xs, 2).tolist(), flush=True)
            json.dump({str(k): v for k, v in track.items()}, open(tf, "w"))
            del ses

    # ── CAM = "frame": mỗi cảnh một khung máy ĐỨNG YÊN đặt sẵn từ đầu cảnh (không zoom/lia trong cảnh) ──
    # cảnh "wide" giữ như bản gốc, "close"/"medium" quay gần hơn vào nhân vật (dò bằng tách nền), xen kẽ theo FRAME_PATTERN.
    # Chỉnh tay: FRAMING = [(giây bắt đầu cảnh, "wide"|"close"|"medium"|(z, tâm_x 0..1, tâm_y 0..1))]
    framing = {}
    if getattr(C, "CAM", None) == "frame" and not FULL:
        import json
        ff = C.OUT.replace(".mp4", "_frame.json")
        info = {}
        kinds = [k for _, k in getattr(C, "FRAMING", [])]
        if len(kinds) >= len(TL) and all(k == "wide" or isinstance(k, (list, tuple)) for k in kinds):
            pass                                               # mọi cảnh đặt tay (rộng hoặc toạ độ) → khỏi dò nhân vật
        elif os.path.exists(ff):
            info = {float(k): v for k, v in json.load(open(ff)).items()}
        else:
            from rembg import new_session, remove
            ses = new_session(getattr(C, "TRACK_MODEL", "birefnet-general-lite"))
            for a, b, _ in TL:
                if b <= T0 or a >= T1: continue
                aa, bb = max(a, T0), min(b, T1)
                boxes, foc = [], []
                for tt in np.linspace(aa + 0.02, bb - 0.03, 4):
                    f = src_frame(int(round(src_time(tt)[0] * SFPS)))
                    sm = cv2.resize(f, (f.shape[1] // 2, f.shape[0] // 2), interpolation=cv2.INTER_AREA)
                    al = np.array(remove(Image.fromarray(sm[..., ::-1]), session=ses, only_mask=True)).astype(np.float32) / 255
                    if not (0.01 < al.mean() < 0.6): continue
                    m = al > 0.5; hh, ww = m.shape
                    cols = np.where(m.sum(0) > 0.02 * hh)[0]; rows = np.where(m.sum(1) > 0.02 * ww)[0]
                    if len(cols) < 3 or len(rows) < 3: continue
                    boxes.append([cols[0] / ww, rows[0] / hh, (cols[-1] + 1) / ww, (rows[-1] + 1) / hh])
                    g = cv2.cvtColor(sm, cv2.COLOR_BGR2GRAY)          # trọng tâm chi tiết (mặt, đầu: nét dày đặc) trong vùng nhân vật
                    ink = (cv2.morphologyEx(g, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))) > 25).astype(np.float32)
                    w_ = al ** 2 * (0.3 + cv2.GaussianBlur(ink, (0, 0), 10) / (cv2.GaussianBlur(ink, (0, 0), 10).max() + 1e-6))
                    foc.append([float((w_.sum(0) * np.arange(ww)).sum() / w_.sum() / ww), float((w_.sum(1) * np.arange(hh)).sum() / w_.sum() / hh)])
                if len(boxes) >= 2:
                    bx = np.array(boxes); info[round(a, 3)] = {"box": [bx[:, 0].min(), bx[:, 1].min(), bx[:, 2].max(), bx[:, 3].max()],
                                                               "foc": np.mean(foc, 0).tolist()}
            json.dump({str(k): v for k, v in info.items()}, open(ff, "w"))
            del ses
        pat = getattr(C, "FRAME_PATTERN", ["wide", "close", "wide", "medium"])
        manual = {round(k, 3): v for k, v in getattr(C, "FRAMING", [])}
        shots = [a for a, b, _ in TL if not (b <= T0 or a >= T1)]
        for i, a in enumerate(shots):
            kind = manual.get(round(a, 3), pat[i % len(pat)])
            if isinstance(kind, (list, tuple)): framing[round(a, 3)] = tuple(kind); continue
            d = info.get(round(a, 3))
            if kind == "wide" or d is None: framing[round(a, 3)] = (1.0, 0.5, 0.5); continue
            x0b, y0b, x1b, y1b = d["box"]; fx, fy = d["foc"]
            fit = 1 / (1.12 * max(x1b - x0b, y1b - y0b, 1e-3))      # phóng tối đa mà nhân vật vẫn nằm trọn trong khung
            z = float(np.clip(fit, 1.5, getattr(C, "ZOOM_MAX", 1.9))) if kind == "close" else float(np.clip(fit, 1.25, 1.4))
            hw = 0.5 / z
            cx = float(np.clip(fx, x1b - hw, x0b + hw)) if x1b - x0b <= 2 * hw else fx   # trọn nhân vật thì canh giữa nhân vật, không thì canh vào chi tiết
            cy = float(np.clip(fy, y1b - hw, y0b + hw)) if y1b - y0b <= 2 * hw else y0b + hw - 0.02   # nhân vật cao hơn khung → giữ phần đầu
            framing[round(a, 3)] = (z, float(np.clip(cx, hw, 1 - hw)), float(np.clip(cy, hw, 1 - hw)))
        for a in shots: print("khung máy cảnh", round(a, 2), np.round(framing[round(a, 3)], 2).tolist(), flush=True)

    def focus_at(t, a):
        for fb, fv in getattr(C, "FOCUS", []):                 # chỉnh tay (nếu có) ghi đè tự động
            if abs(a - fb) < 1e-3:
                if isinstance(fv, (list, tuple)):              # mốc lia trong cảnh: [(tỉ lệ thời gian cảnh 0..1, tâm ngang 0..1)]
                    b_ = next(bb for aa, bb, _ in TL if abs(aa - a) < 1e-3)
                    q = (t - a) / max(1e-6, b_ - a)
                    return float(np.interp(q, [k for k, _ in fv], [v for _, v in fv]))
                return fv
        tr = track.get(round(a, 3))
        if not tr: return 0.5
        return float(np.interp(t, tr[0], tr[1]))

    CHU = None
    if getattr(C, "CHU_JSON", None):                       # chữ nhiều kiểu, tự tránh nhân vật (tools/xep_chu.py)
        import json; from xep_chu import ve_chu; CHU = json.load(open(C.CHU_JSON))

    def text(img, t):
        if CHU is not None: ve_chu(img, t, CHU); return
        dr = ImageDraw.Draw(img)
        for g in C.TEXT:
            if not (g["from"] <= t < (g["to"] if g["to"] is not None else 1e9)): continue
            y = g["top"]
            for it in g["items"]:
                if it.get("at") is not None and t < it["at"]: continue
                sz = it["size"]; f = font_cache.setdefault(sz, ImageFont.truetype(getattr(C, "FONT_FILE", FONT), sz))
                tw = dr.textlength(it["text"], font=f); x = getattr(C, "TEXT_CX", OW / 2) - tw / 2
                pop = 1.0
                st = it.get("at", g["from"])
                k = ease((t - st) / 0.18)
                col = it.get("color", (250, 250, 250))
                dr.text((x, y + (1 - k) * 20), it["text"], font=f, fill=col + (int(255 * k),), stroke_width=it.get("stroke", 6),
                        stroke_fill=(0, 0, 0, int(255 * k)))
                y += int(sz * 1.08)

    def channel(img):
        """tên kênh mờ ở dải nền dưới (CHANNEL = "@Tên")."""
        if not getattr(C, "CHANNEL", None): return
        f = font_cache.setdefault("ch", ImageFont.truetype(getattr(C, "FONT_FILE", FONT), getattr(C, "CHANNEL_SIZE", 56)))
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.text((getattr(C, "CHANNEL_X", OW / 2), getattr(C, "CHANNEL_Y", 1760)), C.CHANNEL, font=f, anchor="mm", fill=(245, 245, 245, 130), stroke_width=3, stroke_fill=(0, 0, 0, 90))
        img.alpha_composite(lay)

    if style == "pixel":                                       # bảng màu pixel lấy mẫu đều trên cả video (cố định → không nhấp nháy màu)
        for tt in np.linspace(T0, min(T1, B.END) - 0.05, 48):
            im, m = mg.boost(cv2.resize(src_frame(int(round(src_time(tt)[0] * SFPS))), (PW, PH), interpolation=cv2.INTER_AREA))
            mg.px.feed(im)
            if m is not None:                                  # thêm mẫu màu nhân vật (x3) → bảng màu không bị nền nuốt màu nhân vật
                sm = mg.px._pre(mg.px._small(im))
                ms = cv2.resize(m, (sm.shape[1], sm.shape[0]), interpolation=cv2.INTER_AREA) > 0.5
                if ms.any(): mg.px.samples.append(np.repeat(sm[ms].reshape(-1, 3), 3, 0))
        mg.px.fit()

    def frame(t, n=None):
        """n: vẽ đúng khung gốc này (chế độ panels) và chỉ trả phần hình, chưa ghép nền/chữ."""
        ts, a, b = src_time(t)
        if n is not None: ts = n / SFPS
        if state.get("shot") != a: mg.ema = None; state["shot"] = a        # cảnh mới → đặt lại độ sáng trung bình
        # đẩy chậm trong cảnh + nhịp phóng lúc cắt
        z = 1.0 + 0.04 * ease((t - a) / max(0.5, b - a)) + 0.035 * (1 - ease((t - a) / 0.25))
        panx = 0.0
        if getattr(C, "CAM", None) == "smooth":                # máy quay mượt: không giật zoom lúc cắt; đẩy vào + lia ngang nhẹ, êm đầu êm cuối
            u_ = ease((t - a) / max(0.3, b - a))
            si = state.setdefault("shot_i", {}); si.setdefault(a, len(si))
            z = 1.03 + 0.05 * u_
            panx = (1 if si[a] % 2 else -1) * (u_ - 0.5) * 0.7      # tỉ lệ phần dư hai bên do phóng, đổi hướng mỗi cảnh
        if FULL:                                               # cửa sổ dọc 9:16 đặt theo trọng tâm nhân vật
            fw = x1 - x0; cxs = float(np.clip(focus_at(t, a) * fw, CW / 2, fw - CW / 2))
            u, L = up_win(int(round(ts * SFPS)), cxs)
            uh, uw = u.shape[:2]
            ch = uh / z; cw = ch * OW / OH
            cx = float(np.clip((cxs - L) * 4, cw / 2, uw - cw / 2)); cy = uh / 2      # ảnh làm nét x4
        elif LAND:
            u = up_land(int(round(ts * SFPS)), a)
        else:
            u = up_of(int(round(ts * SFPS)))
            uh, uw = u.shape[:2]
            cw, ch = uw / z, uh / z; cx, cy = uw / 2 + panx * (uw - uw / z), uh / 2
            if getattr(C, "CAM", None) == "frame":             # khung đứng yên cả cảnh
                z, fx, fy = framing.get(round(a, 3), (1.0, 0.5, 0.5))
                cw, ch = uw / z, uh / z; cx, cy = fx * uw, fy * uh
        crop = u if LAND else cv2.getRectSubPix(u, (int(cw), int(ch)), (cx, cy))
        # DEFLICKER = [(giây_đầu, giây_cuối), ...] (thời gian video): cảnh gốc tự nhấp nháy độ sáng từng khung (ánh sáng dập dồn)
        # → kéo độ sáng trung bình về đường trung bình trượt trước khi tô; bộ lọc tô bậc sẽ không khuếch đại thành giật hình
        if any(a_ <= t < b_ for a_, b_ in getattr(C, "DEFLICKER", [])):
            mu = float(crop.mean()) + 1e-3
            state["dfl"] = mu if state.get("dfl_shot") != a else state["dfl"] * 0.85 + mu * 0.15
            state["dfl_shot"] = a
            crop = np.clip(crop.astype(np.float32) * np.clip(state["dfl"] / mu, 0.75, 1.33), 0, 255).astype(crop.dtype)
        panel = mg(crop)
        if getattr(C, "SHARPEN", 0):                       # làm sắc nhẹ sau khi tô (unsharp mask)
            panel = cv2.addWeighted(panel, 1 + C.SHARPEN, cv2.GaussianBlur(panel, (0, 0), 1.2), -C.SHARPEN, 0)
        return panel if n is not None else compose(panel, t)

    def compose(panel, t):
        if FULL or LAND:
            can = panel
        elif getattr(C, "BG", None):                       # hình đủ bề ngang ở giữa, trên dưới là nền: "black" hoặc "blur" (chính cảnh đó phóng to, mờ, tối)
            if C.BG == "blur":
                kb = OH / PH; bw = int(PW * kb) + 2
                bg = cv2.resize(panel, (bw, OH + 2), interpolation=cv2.INTER_AREA)
                bx = (bw - OW) // 2
                can = (cv2.GaussianBlur(bg[1:OH + 1, bx:bx + OW], (0, 0), 30) * getattr(C, "BG_DIM", 0.45)).astype(np.uint8)
            else:
                can = np.full((OH, OW, 3), 0, np.uint8)
            can[PY:PY + PH, PX:PX + PW] = panel
        else:
            can = np.full((OH, OW, 3), 8, np.uint8)
            can[PY - 6:PY + PH + 6, PX - 6:PX + PW + 6] = 250                # viền khung truyện trắng
            can[PY - 2:PY + PH + 2, PX - 2:PX + PW + 2] = 0
            can[PY:PY + PH, PX:PX + PW] = panel
        img = Image.fromarray(can[..., ::-1]).convert("RGBA")
        channel(img); text(img, t)
        out = np.asarray(img.convert("RGB"))[..., ::-1].astype(np.float32)
        lt = t - T0
        out *= min(1.0, lt / 0.25) * (1 - ease((lt - (T1 - T0 - C.TAIL)) / C.TAIL))
        out = out.astype(np.uint8)
        return np.ascontiguousarray(cv2.rotate(out, cv2.ROTATE_90_CLOCKWISE)) if LAND else out

    if MODE in ("panels", "smooth"):
        return direct60(frame, compose, PW, PH)
    if MODE == "preview" and os.environ.get("SHARD"):          # xem thử chia nhiều tiến trình: mỗi tiến trình lưu các ô của mình
        i_, k_ = [int(x) for x in os.environ["SHARD"].split("/")]
        for j, x in list(enumerate(C.PREVIEW))[i_::k_]: cv2.imwrite(C.OUT.replace(".mp4", f"_pv{j:03d}.png"), cv2.resize(frame(T0 + x), (360, 640), interpolation=cv2.INTER_AREA))
        return
    if MODE == "preview":
        tiles = [cv2.resize(frame(T0 + x), (360, 640)) for x in C.PREVIEW]
        while len(tiles) % 6: tiles.append(np.zeros_like(tiles[0]))
        cv2.imwrite(C.OUT.replace(".mp4", "_preview.jpg"), np.vstack([np.hstack(tiles[k:k + 6]) for k in range(0, len(tiles), 6)]))
        big = frame(T0 + C.PREVIEW[len(C.PREVIEW) // 2]); cv2.imwrite(C.OUT.replace(".mp4", "_full.jpg"), big)
        print("preview xong"); return
    n = int(round((T1 - T0) * FPS)); silent = C.OUT.replace(".mp4", "_im.mp4")
    # dựng theo từng đoạn PART khung, mỗi đoạn một file riêng → máy khởi động lại thì chạy lại lệnh, đoạn đã xong được bỏ qua
    PART = 150; pdir = C.OUT.replace(".mp4", "_parts"); os.makedirs(pdir, exist_ok=True); parts = []
    # SHARD=i/k: tiến trình này chỉ dựng các đoạn thứ i, i+k, i+2k… rồi dừng (chạy k tiến trình song song, xem tools/render_parallel.sh)
    shard = [int(x) for x in os.environ["SHARD"].split("/")] if os.environ.get("SHARD") else None
    for s0 in range(0, n, PART):
        pf = os.path.join(pdir, f"part_{s0:05d}.mp4"); parts.append(pf)
        if shard and (s0 // PART) % shard[1] != shard[0]: continue
        if os.path.exists(pf): print("đã có đoạn", s0, flush=True); continue
        tmp = pf.replace(".mp4", "_tmp.mp4")
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{VW}x{VH}", "-r", str(FPS),
                              "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-tune", "animation", "-pix_fmt", "yuv420p", tmp],
                             stdin=subprocess.PIPE)
        for f in range(s0, min(n, s0 + PART)):
            p.stdin.write(frame(T0 + f / FPS).tobytes())
            if f % 30 == 0: print("khung", f, "/", n, flush=True)
        p.stdin.close(); p.wait(); os.replace(tmp, pf)
    if shard: print("xong phần", os.environ["SHARD"], flush=True); return
    lst = os.path.join(pdir, "list.txt"); open(lst, "w").write("".join(f"file '{x}'\n" for x in parts))
    # ghép bằng cách giải mã rồi mã hóa lại (ghép -c copy làm rơi ~1 khung mỗi chỗ nối → lệch tiếng dần về cuối)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c:v", "libx264", "-preset", "medium",
                    "-crf", "17", "-tune", "animation", "-pix_fmt", "yuv420p", "-r", str(FPS), silent], check=True)
    got = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", silent],
                             capture_output=True, text=True).stdout.strip())
    assert got == n, f"ghép thiếu khung: {got} / {n}"
    if not getattr(C, "MUSIC", None):    # chủ kênh tự ghép nhạc → xuất video câm (không có rãnh âm thanh)
        os.replace(silent, C.OUT); print("ra:", C.OUT); return
    mo = getattr(B, "MUSIC_OFFSET", 0.0)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-ss", f"{T0 + mo:.3f}", "-t", f"{T1 - T0:.3f}", "-i", C.MUSIC,
                    "-filter_complex", f"[1:a]afade=t=in:d=0.04,afade=t=out:st={T1 - T0 - C.TAIL:.3f}:d={C.TAIL:.3f},apad[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", C.OUT], check=True)
    print("ra:", C.OUT)


main()
