"""Thử nghiệm 'manga chuyển động' từ một khung truyện tĩnh (không cần tách lớp):
biến dạng cục bộ (nhún theo nhịp trống, tóc/mây lượn, chữ hiệu ứng đập theo nhịp, nhân vật thở),
máy quay đẩy chậm + rung ở phách mạnh, đường tốc độ, chớp sáng, quầng sáng, lấp lánh, hạt giấy.
  python3 tools/manga_anim.py <ảnh> <video_ra.mp4>
Toạ độ vùng hiệu ứng tính theo khung gốc 1080x608 (khung thử: Luffy Gear 5 đánh trống)."""
import sys, math, subprocess
import numpy as np, cv2

SRC, OUT = sys.argv[1], sys.argv[2]
W, H, FPS, DUR = 1920, 1080, 30, 10.0
BPM = 132.0; BEAT = 60 / BPM

img0 = cv2.imread(SRC)
h0, w0 = img0.shape[:2]
M = 1.12                                            # chừa lề cho máy quay
S = W * M / w0
big = cv2.resize(img0, (int(w0 * S), int(h0 * S)), interpolation=cv2.INTER_LANCZOS4)
big = cv2.addWeighted(big, 1.35, cv2.GaussianBlur(big, (0, 0), 1.2), -0.35, 0)     # làm nét lại nét mực
BH, BW = big.shape[:2]
gray = cv2.cvtColor(big, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
paper = np.dstack([gray * 0.96 + 0.02, gray * 0.95 + 0.025, gray * 0.92 + 0.03])  # giấy hơi ngà
ys, xs = np.mgrid[0:BH, 0:BW].astype(np.float32)
P = lambda x, y: (x * S, y * S)                       # toạ độ khung gốc → ảnh lớn


def blob(cx, cy, rx, ry):
    cx, cy = P(cx, cy); rx, ry = rx * S, ry * S
    d = ((xs - cx) / rx) ** 2 + ((ys - cy) / ry) ** 2
    w = np.clip(1 - d, 0, 1); return w * w * (3 - 2 * w), cx, cy


W_LUF, LCX, LCY = blob(640, 300, 260, 330)            # Luffy
W_HAIR, HCX, HCY = blob(600, 170, 170, 150)           # tóc / mây trắng quanh đầu
W_SFX1, S1X, S1Y = blob(165, 190, 210, 190)           # chữ ドン bên trái
W_SFX2, S2X, S2Y = blob(950, 280, 120, 300)           # chữ ドンカカ bên phải
W_GIA, GX, GY = blob(360, 500, 260, 150)              # người khổng lồ phía dưới


def beat_env(t, sharp=9.0):
    ph = (t % BEAT) / BEAT
    return math.exp(-ph * sharp)


def strong(t):                                        # phách mạnh: mỗi 4 phách
    return int(t / BEAT) % 4 == 0


def warp_maps(t):
    b = beat_env(t)
    dx = np.zeros_like(xs); dy = np.zeros_like(ys)
    # Luffy nhún theo nhịp: bật lên + nén/giãn
    bob = -math.sin(2 * math.pi * t / BEAT) * 9 * S / 1.9
    sq = 0.035 * (b - 0.35)
    dx += W_LUF * (xs - LCX) * sq
    dy += W_LUF * (bob - (ys - LCY) * sq * 0.8)
    # tóc / mây trắng lượn sóng liên tục
    dx += W_HAIR * 5 * np.sin(ys * 0.018 / S * 1.9 + t * 5.0)
    dy += W_HAIR * 4 * np.cos(xs * 0.016 / S * 1.9 + t * 4.2)
    # chữ hiệu ứng đập theo nhịp (phóng to rồi về)
    for wg, cx, cy, amp in ((W_SFX1, S1X, S1Y, 0.10), (W_SFX2, S2X, S2Y, 0.08)):
        k = amp * b
        dx += -wg * (xs - cx) * k / (1 + k); dy += -wg * (ys - cy) * k / (1 + k)
    # người khổng lồ thở chậm
    k = 0.012 * math.sin(2 * math.pi * t * 0.45)
    dx += W_GIA * (xs - GX) * k; dy += W_GIA * (ys - GY) * k * 1.4
    return xs - dx, ys - dy


def camera(t):
    q = t / DUR
    z = 1.0 + 0.10 * (q * q * (3 - 2 * q))            # đẩy chậm vào Luffy
    cx = BW / 2 + (LCX - BW / 2) * 0.35 * q; cy = BH / 2 + (LCY - BH / 2) * 0.35 * q
    sh = 0.0
    if strong(t):
        sh = 10 * math.exp(-((t % BEAT) / BEAT) * 6)
    cx += sh * math.sin(t * 91); cy += sh * math.cos(t * 77)
    return z, cx, cy


rng = np.random.default_rng(7)
SPARK = [(rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(0, DUR), rng.uniform(0.8, 1.6), rng.uniform(6, 16)) for _ in range(70)]
ANG = rng.uniform(0, 2 * np.pi, 90)


def render(t):
    mx, my = warp_maps(t)
    frame_big = cv2.remap(paper, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    # quầng sáng mặt trời sau lưng Luffy (Nika), đập theo nhịp
    b = beat_env(t, 5)
    g = np.exp(-(((xs - LCX) / (330 * S)) ** 2 + ((ys - LCY) / (360 * S)) ** 2))
    glow = g[..., None] * np.array([0.10, 0.55, 1.0]) * (0.20 + 0.25 * b)          # BGR vàng cam
    frame_big = 1 - (1 - frame_big) * (1 - glow * 0.75)                            # screen
    # máy quay
    z, cx, cy = camera(t)
    A = np.float32([[z * W / (BW / M), 0, W / 2 - z * W / (BW / M) * cx], [0, z * W / (BW / M), H / 2 - z * W / (BW / M) * cy]])
    fr = cv2.warpAffine(frame_big, A, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    # toạ độ Luffy trên khung ra
    lx, ly = A[0, 0] * LCX + A[0, 2], A[1, 1] * LCY + A[1, 2]
    ov = np.zeros((H, W), np.float32)
    # đường tập trung (focus lines) ở rìa khung vào phách mạnh — chỉ vùng ngoài, không cắt qua nhân vật
    if strong(t):
        a = math.exp(-((t % BEAT) / BEAT) * 5)
        for k, an in enumerate(ANG[:60]):
            r0 = 700 + 90 * ((k * 37) % 4); r1 = 1600
            p0 = (int(lx + r0 * math.cos(an)), int(ly + r0 * math.sin(an))); p1 = (int(lx + r1 * math.cos(an)), int(ly + r1 * math.sin(an)))
            cv2.line(ov, p0, p1, a, 2 + k % 3, cv2.LINE_AA)
        fr = fr * (1 - ov[..., None] * 0.8)
    # nốt nhạc ♪ bay lên theo tiếng trống (đen, viền trắng)
    notes = np.zeros((H, W), np.float32); halo = np.zeros((H, W), np.float32)
    for j in range(14):
        t0 = j * BEAT * 2.3 % DUR; u = ((t - t0) % 3.2) / 3.2
        side = -1 if j % 2 else 1
        x = (lx - 620 if side < 0 else lx + 460) + 70 * math.sin(t * 2.2 + j) + (j % 3) * 60
        y = ly + 260 - u * 520
        a_ = math.sin(math.pi * u)
        sz = 22 + (j % 3) * 8
        cv2.ellipse(notes, (int(x), int(y)), (int(sz * 0.62), int(sz * 0.45)), -25, 0, 360, a_, -1, cv2.LINE_AA)
        cv2.line(notes, (int(x + sz * 0.55), int(y)), (int(x + sz * 0.55), int(y - sz * 2.0)), a_, 5, cv2.LINE_AA)
        cv2.line(notes, (int(x + sz * 0.55), int(y - sz * 2.0)), (int(x + sz * 1.3), int(y - sz * 1.5)), a_, 6, cv2.LINE_AA)
    halo = cv2.dilate(notes, np.ones((9, 9), np.uint8))
    fr = fr * (1 - halo[..., None]) + halo[..., None] * 0.97
    fr = fr * (1 - notes[..., None])
    # chớp sáng ở phách mạnh
    if strong(t) and (t % BEAT) < 0.05:
        fr = fr * 0.82 + 0.18
    # mở đầu: khung trượt vào từ đen; kết: tối dần
    fade = min(1, t / 0.5) * min(1, (DUR - t) / 0.6)
    fr = fr * fade
    # hạt giấy
    fr = fr + rng.normal(0, 0.018, (H, W, 1))
    return (np.clip(fr, 0, 1) * 255).astype(np.uint8)


def audio(path):
    sr = 48000; n = int(DUR * sr); tt = np.arange(n) / sr; y = np.zeros(n)
    k = 0
    while k * BEAT < DUR:
        t0 = k * BEAT; i = int(t0 * sr); m = min(n - i, int(0.6 * sr)); u = np.arange(m) / sr
        if k % 2 == 0:                                                             # "tùng": trống trầm
            y[i:i + m] += 0.9 * np.sin(2 * np.pi * (70 - 25 * u / 0.6) * u) * np.exp(-u / 0.18)
        else:                                                                      # "cắc": gõ tang
            nz = np.random.default_rng(k).normal(0, 1, m)
            y[i:i + m] += 0.35 * nz * np.exp(-u / 0.025) + 0.3 * np.sin(2 * np.pi * 1800 * u) * np.exp(-u / 0.03)
        k += 1
    y = y / np.abs(y).max() * 0.8
    y *= np.minimum(1, np.minimum(tt / 0.3, (DUR - tt) / 0.6))
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "f64le", "-ar", str(sr), "-ac", "1", "-i", "-", path], stdin=subprocess.PIPE)
    p.stdin.write(y.astype(np.float64).tobytes()); p.stdin.close(); p.wait()


if __name__ == "__main__":
    wav = OUT.rsplit(".", 1)[0] + ".wav"
    audio(wav)
    pr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", wav, "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", OUT],
                          stdin=subprocess.PIPE)
    for f in range(int(DUR * FPS)):
        pr.stdin.write(render(f / FPS).tobytes())
    pr.stdin.close(); pr.wait()
    print("xong", OUT)
