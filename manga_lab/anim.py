"""Manga chuyển động bản 2 — tách lớp, chuyển động mượt (không rung giật, không chớp):
  nền (đã vá chỗ trống) · quầng sáng sét · người khổng lồ + thuyền · Luffy · chữ hiệu ứng trái/phải · nốt nhạc.
  Máy quay đẩy chậm có thị sai (lớp gần trôi nhiều hơn lớp xa).
  python3 anim.py <ảnh> <masks.npz> <video_ra.mp4>"""
import sys, math, subprocess
import numpy as np, cv2

SRC, MASKS, OUT = sys.argv[1:4]
W, H, FPS, DUR = 1920, 1080, 30, 10.0
BEAT = 60 / 132.0
MARGIN = 1.10

im = cv2.imread(SRC); h0, w0 = im.shape[:2]
mk = dict(np.load(MASKS))
S = W * MARGIN / w0
BW, BH = int(w0 * S), int(h0 * S)

def up(a, interp=cv2.INTER_LANCZOS4):
    return cv2.resize(a, (BW, BH), interpolation=interp)

def tone(gray):                                   # giấy ngà, mực hơi nâu đen
    return np.dstack([gray * 0.95 + 0.025, gray * 0.95 + 0.03, gray * 0.92 + 0.045])

g0 = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
# nền: vá chỗ các lớp đã tách
hole = np.zeros_like(g0)
for k in mk:
    hole |= mk[k]
hole = cv2.dilate(hole, np.ones((7, 7), np.uint8))
bg0 = cv2.inpaint(g0, hole, 6, cv2.INPAINT_TELEA).astype(np.float32)
# chỗ vá: thêm lại chấm tông (lấy mẫu từ một vùng nền sạch, lát kín) để không lộ vết nhoè
patch = g0[380:440, 820:880].astype(np.float32)
tile = np.tile(patch, (h0 // 60 + 1, w0 // 60 + 1))[:h0, :w0]
tex = tile - tile.mean()
smooth = cv2.GaussianBlur(bg0, (0, 0), 4)
k = np.clip((235 - smooth) / 60, 0, 1) * np.clip((smooth - 60) / 60, 0, 1)        # chỉ vùng xám mới có chấm
fill = np.clip(smooth + tex * k * 1.1, 0, 255)
hm = cv2.GaussianBlur(hole.astype(np.float32) / 255, (0, 0), 1.5)
bgn = (g0 * (1 - hm) + fill * hm).astype(np.uint8)

def sharp(a):
    return cv2.addWeighted(a, 1.3, cv2.GaussianBlur(a, (0, 0), 1.2), -0.3, 0)

G = sharp(up(g0).astype(np.float32) / 255)
BG = tone(np.clip(sharp(up(bgn).astype(np.float32) / 255), 0, 1))
FG = tone(np.clip(G, 0, 1))

def layer(name, feather=1.6):
    a = cv2.GaussianBlur(up(mk[name], cv2.INTER_LINEAR).astype(np.float32) / 255, (0, 0), feather)
    return np.dstack([FG, a])                     # RGBA float

LAY = {k: layer(k) for k in ("giant", "luffy", "sfx_l", "sfx_r")}

def centroid(name):
    ys, xs = np.nonzero(mk[name]); return xs.mean() * S, ys.mean() * S

C = {k: centroid(k) for k in LAY}
LP = (650 * S, 330 * S)                            # tâm xoay của Luffy

# quầng sáng quanh các tia sét trắng (thuộc nền)
gb = cv2.GaussianBlur(g0.astype(np.float32) / 255, (0, 0), 2)
bolt = ((gb > 0.9) & (hole == 0)).astype(np.float32)
bolt[:, 540:] = 0; bolt[430:, :] = 0
BOLT = up(cv2.GaussianBlur(bolt, (0, 0), 9), cv2.INTER_LINEAR)
BOLT = BOLT / (BOLT.max() + 1e-6)

yy, xx = np.mgrid[0:BH, 0:BW].astype(np.float32)
HAIR = np.clip(1 - (((xx - 600 * S) / (190 * S)) ** 2 + ((yy - 150 * S) / (170 * S)) ** 2), 0, 1) ** 1.5
SUN = np.exp(-(((xx - LP[0]) / (300 * S)) ** 2 + ((yy - LP[1]) / (340 * S)) ** 2))

ease = lambda q: q * q * (3 - 2 * q)

def drum(t, attack=0.04, decay=0.32):             # nhịp trống mượt: lên nhanh vừa phải, tắt êm
    ph = t % BEAT
    return (1 - math.exp(-ph / attack)) * math.exp(-ph / decay)

def M_rot_trans(cx, cy, ang, s, dx, dy):
    a = math.radians(ang); c, sn = math.cos(a) * s, math.sin(a) * s
    return np.array([[c, -sn, cx - c * cx + sn * cy + dx], [sn, c, cy - sn * cx - c * cy + dy], [0, 0, 1]], np.float64)

def cam(t, depth):
    q = ease(t / DUR)
    z = 1 + 0.075 * q * depth
    tx = BW / 2 + (LP[0] - BW / 2) * 0.30 * q * depth + 18 * math.sin(t * 0.35) * depth * S / 2
    ty = BH / 2 + (LP[1] - BH / 2) * 0.30 * q * depth
    k = (W / (BW / MARGIN)) * z
    return np.array([[k, 0, W / 2 - k * tx], [0, k, H / 2 - k * ty], [0, 0, 1]], np.float64)

def put(dst, rgba, M):
    w = cv2.warpAffine(rgba, M[:2], (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    a = w[..., 3:4]
    return dst * (1 - a) + w[..., :3] * a

NOTES = [(i, (-1) ** i) for i in range(8)]

def frame(t):
    d = drum(t)
    # nền + sét sáng nhẹ, nhấp nháy êm
    fl = 0.55 + 0.25 * math.sin(t * 3.1) + 0.2 * math.sin(t * 7.3 + 1)
    bgc = BG * (1 - SUN[..., None] * 0) + 0
    glow = BOLT[..., None] * np.array([0.35, 0.75, 1.0]) * 0.22 * fl + SUN[..., None] * np.array([0.15, 0.6, 1.0]) * (0.10 + 0.10 * d)
    bgc = 1 - (1 - bgc) * (1 - glow)
    out = cv2.warpAffine(bgc, cam(t, 0.6)[:2], (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    # người khổng lồ + thuyền: dập dềnh chậm, gần máy quay hơn (thị sai lớn)
    gx, gy = C["giant"]
    Mg = M_rot_trans(gx, gy + 120 * S, 0.6 * math.sin(t * 1.9), 1.0, 0, 4 * S / 2 * math.sin(t * 1.9 + 0.5))
    out = put(out, LAY["giant"], cam(t, 1.25) @ Mg)
    # Luffy: bồng bềnh theo nhịp trống (2 phách / chu kỳ), xoay nhẹ, tóc mây lượn
    ph = 2 * math.pi * t / (2 * BEAT)
    dy = -13 * S / 2 * (0.5 - 0.5 * math.cos(ph)) - 3 * S / 2 * d
    dx = 4 * S / 2 * math.sin(ph / 2)
    ang = 1.6 * math.sin(ph + 0.7)
    sc = 1 + 0.012 * d
    hd = HAIR * 3.2 * S / 2
    mx = xx - hd * np.sin(yy * 0.012 / S * 2 + t * 3.0)
    my = yy - hd * np.cos(xx * 0.011 / S * 2 + t * 2.6)
    luf = cv2.remap(LAY["luffy"], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    out = put(out, luf, cam(t, 1.0) @ M_rot_trans(LP[0], LP[1], ang, sc, dx, dy))
    # chữ hiệu ứng: đập nhẹ theo từng tiếng trống, trôi rất chậm
    for k, amp, drift in (("sfx_l", 0.016, -1), ("sfx_r", 0.016, 1)):
        cx, cy = C[k]
        Ms = M_rot_trans(cx, cy, 0.3 * drift * math.sin(t * 0.8), 1 + amp * d, drift * 2 * S / 2 * math.sin(t * 0.5), 0)
        out = put(out, LAY[k], cam(t, 1.15) @ Ms)
    # nốt nhạc ♪ bay lên chậm (vẽ trên khung ra)
    Mc = cam(t, 1.0)
    lx, ly = Mc[0, 0] * LP[0] + Mc[0, 2], Mc[1, 1] * LP[1] + Mc[1, 2]
    nm = np.zeros((H, W), np.float32)
    for i, side in NOTES:
        life = 4.0; u = ((t + i * 1.13) % life) / life
        a = math.sin(math.pi * u) ** 2
        x = lx + side * (430 + 60 * (i % 3)) + 30 * math.sin(t * 1.4 + i)
        y = ly + 280 - u * 460
        sz = 20 + 6 * (i % 3)
        cv2.ellipse(nm, (int(x), int(y)), (int(sz * 0.62), int(sz * 0.45)), -25, 0, 360, a, -1, cv2.LINE_AA)
        cv2.line(nm, (int(x + sz * 0.55), int(y)), (int(x + sz * 0.55), int(y - sz * 2.0)), a, 5, cv2.LINE_AA)
        cv2.line(nm, (int(x + sz * 0.55), int(y - sz * 2.0)), (int(x + sz * 1.3), int(y - sz * 1.5)), a, 6, cv2.LINE_AA)
    halo = cv2.GaussianBlur(cv2.dilate(nm, np.ones((9, 9), np.uint8)), (0, 0), 1.5)
    out = out * (1 - halo[..., None]) + halo[..., None] * 0.97
    out = out * (1 - nm[..., None] * 0.92)
    # viền tối + mở/đóng
    out = out * VIG * min(1, t / 0.7) * min(1, (DUR - t) / 0.8)
    return (np.clip(out, 0, 1) * 255).astype(np.uint8)

vy, vx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = (1 - 0.35 * np.clip((((vx - W / 2) / (W * 0.62)) ** 2 + ((vy - H / 2) / (H * 0.62)) ** 2) - 0.45, 0, 1))[..., None]

def audio(path):
    sr = 48000; n = int(DUR * sr); tt = np.arange(n) / sr; y = np.zeros(n); k = 0
    while k * BEAT < DUR:
        i = int(k * BEAT * sr); m = min(n - i, int(0.6 * sr)); u = np.arange(m) / sr
        if k % 2 == 0:
            y[i:i + m] += 0.9 * np.sin(2 * np.pi * (70 - 25 * u / 0.6) * u) * np.exp(-u / 0.18)
        else:
            nz = np.random.default_rng(k).normal(0, 1, m)
            y[i:i + m] += 0.3 * nz * np.exp(-u / 0.025) + 0.3 * np.sin(2 * np.pi * 1800 * u) * np.exp(-u / 0.03)
        k += 1
    y = y / np.abs(y).max() * 0.8 * np.minimum(1, np.minimum(tt / 0.3, (DUR - tt) / 0.8))
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "f64le", "-ar", str(sr), "-ac", "1", "-i", "-", path], stdin=subprocess.PIPE)
    p.stdin.write(y.tobytes()); p.stdin.close(); p.wait()

if __name__ == "__main__":
    if len(sys.argv) > 4 and sys.argv[4] == "preview":
        fr = [frame(t) for t in (1.5, 3.0, 4.6, 7.2)]
        s = np.vstack([np.hstack([cv2.resize(f, (960, 540)) for f in fr[:2]]), np.hstack([cv2.resize(f, (960, 540)) for f in fr[2:]])])
        cv2.imwrite(OUT, s); sys.exit()
    wav = OUT.rsplit(".", 1)[0] + ".wav"; audio(wav)
    pr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", wav, "-c:v", "libx264", "-crf", "20", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                           "-shortest", OUT], stdin=subprocess.PIPE)
    for f in range(int(DUR * FPS)):
        pr.stdin.write(frame(f / FPS).tobytes())
    pr.stdin.close(); pr.wait(); print("xong", OUT)
