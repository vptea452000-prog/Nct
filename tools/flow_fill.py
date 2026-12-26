"""Vá vùng chữ cố định bằng hình THẬT từ các khung lân cận (theo luồng chuyển động), chỉ phần chưa từng lộ ra mới dùng LaMa.
Ý tưởng như ProPainter nhưng gọn: với mỗi khung f, tính optical flow (DIS) f→n trên vùng quanh dải chữ cho các khung n gần đó
(cùng cảnh). Flow bên trong dải chữ không tin được → nội suy theo cột từ hàng ngay trên/dưới dải. Điểm p trong vùng chữ được lấy
từ n(p + flow) nếu vị trí đó ở NGOÀI vùng chữ của n. Gom nhiều ứng viên → trung vị. Còn sót → bản LaMa sẵn có.
  python3 tools/flow_fill.py <video_gốc> <bản_LaMa_clean> <ra.mp4> <cfg.py>
cfg cần: TEXT_SEGMENTS (đoạn có 5 phần tử tuple = hình chữ nhật cố định), MASK_GROW, SHOTS (mọi điểm chuyển cảnh)."""
import sys, subprocess, importlib.util
import numpy as np, cv2

SRC, LAMA, OUT, CFG = sys.argv[1:5]
spec = importlib.util.spec_from_file_location("cfg", CFG); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
cap = cv2.VideoCapture(SRC); fps = cap.get(cv2.CAP_PROP_FPS); N = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
W, H = int(cap.get(3)), int(cap.get(4))
G = getattr(C, "MASK_GROW", 41) // 2 + 2
rects = [(s[4][0] - G, s[2] - G, s[4][1] + G, s[3] + G) for s in C.TEXT_SEGMENTS if len(s) >= 5 and isinstance(s[4], tuple)]
rects = [r for r in rects if getattr(C, "CROP", None) is None or (r[1] < C.CROP[3] and r[3] > C.CROP[1])]   # chỉ dải còn thấy sau khi CROP
STATIC = getattr(C, "MASK_MODE", "") == "static"     # mặt nạ đúng hình nét chữ (giống bản LaMa) thay cho cả khối
if STATIC:
    sys.path.insert(0, __file__.rsplit("/", 1)[0])
    from static_mask import static_text_mask
    segs = [s for s in C.TEXT_SEGMENTS if len(s) >= 5 and isinstance(s[4], tuple)]
    gmask = [static_text_mask(SRC, (s[4][0], s[2], s[4][1], s[3]), s[0], s[1], (H, W), getattr(C, "STATIC_SD", 40), getattr(C, "MASK_GROW", 25))
             for s in segs if getattr(C, "CROP", None) is None or (s[2] < C.CROP[3] and s[3] > C.CROP[1])]
    rects = [(s[4][0] - G, s[2] - G, s[4][1] + G, s[3] + G) for s in segs
             if getattr(C, "CROP", None) is None or (s[2] < C.CROP[3] and s[3] > C.CROP[1])]
KWIN = int(__import__("os").environ.get("FF_KWIN", 71))
ERR_TH = 16                                          # sai khác trung bình tối đa (0–255) quanh chữ để tin một khung lân cận
PAD = 110                                            # vùng tính flow quanh mỗi dải
OFFS = [o * max(1, int(round(fps / 30))) for o in (1, -1, 2, -2, 4, -4, 7, -7, 11, -11, 16, -16)]
bounds = sorted(set(int(round(a * fps)) for a, _ in C.SHOTS) | {0, N})
shot_of = np.searchsorted(bounds, np.arange(N), side="right") - 1

print("đọc vùng quanh dải chữ…", flush=True)
rois = []
for (x0, y0, x1, y1) in rects:
    rois.append((max(0, x0 - PAD), max(0, y0 - PAD), min(W, x1 + PAD), min(H, y1 + PAD)))
store = [[] for _ in rects]
for fi in range(N):
    ok, f = cap.read()
    if not ok:
        N = fi; break
    for k, (a, b, c, d) in enumerate(rois):
        store[k].append(f[b:d, a:c].copy())
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)


def fill_roi(k, fi):
    a, b, c, d = rois[k]; x0, y0, x1, y1 = rects[k]
    fr = store[k][fi]; h, w = fr.shape[:2]
    if STATIC:
        m = gmask[k][b:d, a:c] > 0
    else:
        m = np.zeros((h, w), bool); m[y0 - b:y1 - b, x0 - a:x1 - a] = True
    ys, xs = np.nonzero(m)
    g0 = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
    GY, GX = np.mgrid[0:h, 0:w].astype(np.float32)
    mu = m.astype(np.uint8)
    ring = (cv2.dilate(mu, np.ones((15, 15), np.uint8)) - cv2.dilate(mu, np.ones((5, 5), np.uint8))).astype(np.float32)
    # khoảng sáng–tối có thật quanh mỗi điểm (không tính nét chữ): điểm lấy từ khung khác mà tối/sáng hơn hẳn mọi thứ xung quanh → bỏ
    bigm = cv2.dilate(mu, np.ones((5, 5), np.uint8)) > 0
    KN = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (KWIN, KWIN))
    lo = cv2.erode(np.where(bigm, 255, g0).astype(np.uint8), KN).astype(np.int16)
    hi = cv2.dilate(np.where(bigm, 0, g0).astype(np.uint8), KN).astype(np.int16)
    cands = []
    for o in OFFS:
        n = fi + o
        if n < 0 or n >= N or shot_of[n] != shot_of[fi]:
            continue
        g1 = cv2.cvtColor(store[k][n], cv2.COLOR_BGR2GRAY)
        fl = cv2.resize(dis.calc(cv2.resize(g0, (w // 2, h // 2)), cv2.resize(g1, (w // 2, h // 2)), None), (w, h)) * 2.0   # flow nửa độ phân giải
        if STATIC:                                     # flow trên nét chữ không tin được → lấy trung bình có trọng số từ nền thật quanh đó
            ok_ = (~cv2.dilate(m.astype(np.uint8), np.ones((7, 7), np.uint8)).astype(bool)).astype(np.float32)
            num = cv2.GaussianBlur(fl * ok_[..., None], (0, 0), 10); den = cv2.GaussianBlur(ok_, (0, 0), 10)
            fl = np.where(m[..., None], num / np.maximum(den, 1e-3)[..., None], fl)
        else:
            # nội suy flow trong dải theo cột từ hàng ngay trên / dưới dải (flow trong dải bị chữ tĩnh kéo về 0)
            r0, r1 = y0 - b - 4, y1 - b + 3
            top, bot = fl[max(0, r0)], fl[min(h - 1, r1)]
            t = ((np.arange(h) - r0) / max(1, r1 - r0)).clip(0, 1)[:, None, None]
            fi_ = top[None] * (1 - t) + bot[None] * t
            fl = np.where(m[..., None], fi_, fl)
        qx = xs + fl[ys, xs, 0]; qy = ys + fl[ys, xs, 1]
        inside = (qx >= 0) & (qx < w - 1) & (qy >= 0) & (qy < h - 1)
        qxi, qyi = np.clip(qx.round().astype(int), 0, w - 1), np.clip(qy.round().astype(int), 0, h - 1)
        valid = inside & ~m[qyi, qxi]                  # chỗ tương ứng ở khung n KHÔNG bị chữ che
        if valid.sum() < 20:
            continue
        mx = GX + fl[..., 0]; my = GY + fl[..., 1]     # ánh xạ cả vùng (không chỉ nét chữ) để kiểm tra độ khớp quanh chữ
        warped = cv2.remap(store[k][n], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        vm = np.zeros((h, w), bool); vm[ys[valid], xs[valid]] = True
        # kiểm tra cục bộ: quanh nét chữ, hình khung n đã dịch phải trùng hình khung hiện tại; chỗ flow sai (vùng phẳng, vật che khuất) → bỏ
        e = np.abs(warped.astype(np.float32) - fr.astype(np.float32)).max(-1) * ring
        err = cv2.GaussianBlur(e, (0, 0), 7) / np.maximum(cv2.GaussianBlur(ring, (0, 0), 7), 0.05)
        vm &= err < ERR_TH
        gw = cv2.cvtColor(warped, cv2.COLOR_BGR2GRAY).astype(np.int16)
        vm &= (gw >= lo - 28) & (gw <= hi + 28)
        if vm.sum() < 20:
            continue
        cands.append((warped, vm))
        if len(cands) >= 4:
            break
    return m, cands


r_ = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                       "-c:v", "libx264", "-crf", "12", "-preset", "medium", "-pix_fmt", "yuv420p", OUT], stdin=subprocess.PIPE)
used = np.zeros(N, bool)                             # chỉ xử lý các đoạn video dựng thật sự dùng (CUTS), còn lại giữ bản LaMa
for _, sh in getattr(C, "CUTS", []):
    s0, s1 = sh if isinstance(sh, tuple) else C.SHOTS[sh]
    used[max(0, int(s0 * fps) - 2):min(N, int(s1 * fps) + 3)] = True
if not used.any():
    used[:] = True
lam = cv2.VideoCapture(LAMA); stat = []
for fi in range(N):
    ok, out = lam.read()
    if not ok:
        break
    for k, (a, b, c, d) in enumerate(rois if used[fi] else []):
        m, cands = fill_roi(k, fi)
        roi = out[b:d, a:c].astype(np.float32)
        if cands:
            acc = np.zeros_like(roi); got = np.zeros(m.shape, bool)
            for cw, vm in cands:                          # khung gần nhất ưu tiên (ít sai lệch nhất), không trộn trung vị cho khỏi nhoè
                take = vm & ~got
                acc[take] = cw[take]; got |= take
            got &= m
            soft = cv2.GaussianBlur(got.astype(np.float32), (0, 0), 2.0) * got
            roi = roi * (1 - soft[..., None]) + acc * soft[..., None]
            stat.append(got.sum() / max(1, m.sum()))
        else:
            stat.append(0.0)
        out[b:d, a:c] = np.clip(roi, 0, 255).astype(np.uint8)
    r_.stdin.write(out.tobytes())
    if fi % 200 == 0:
        print(f"{fi}/{N} · lấy được hình thật trung bình {100 * np.mean(stat[-200:]):.0f}% vùng chữ", flush=True)
r_.stdin.close(); r_.wait()
print(f"xong {OUT} · trung bình {100 * np.mean(stat):.0f}% vùng chữ lấy từ hình thật, còn lại LaMa")
