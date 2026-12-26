"""Trả video gốc về nhịp vẽ thật. Phim anime vẽ 24 hình/giây nhưng file 30 khung/giây → cứ 4 khung lại lặp 1 khung (giật nhẹ, nội suy đè lên vẫn khựng).
Ở đây: tìm khung lặp, chỉ giữ các hình vẽ thật, đặt lại thời điểm cho đều (lệch tối đa 1 khung gốc), đánh dấu chỗ không được nội suy.
Từ #17: bỏ cả khung GẦN giống + chia nhịp theo quãng đường di chuyển (tốc độ chảy đều, hết đứng–vọt).
  plan(src, crop, scenes, fps) → mỗi cảnh: danh sách (khung gốc n, thời điểm đều t tính theo khung gốc, cắt_trước?)"""
import os
import cv2, numpy as np
from scipy.optimize import lsq_linear


def measure(path, crop, cache=None):
    """d[i] = khác biệt sáng TB giữa khung i-1 và i; c[i] = tương quan biểu đồ màu."""
    if cache and os.path.exists(cache): z = np.load(cache); return z["d"], z["c"]
    x0, y0, x1, y1 = crop; cap = cv2.VideoCapture(path); d, c, pg, ph = [], [], None, None
    while True:
        ok, f = cap.read()
        if not ok: break
        s = cv2.resize(f[y0:y1, x0:x1], (174, 218), interpolation=cv2.INTER_AREA)
        g = cv2.cvtColor(s, cv2.COLOR_BGR2GRAY).astype(np.float32)
        h = cv2.calcHist([cv2.cvtColor(s, cv2.COLOR_BGR2HSV)], [0, 1, 2], None, [16, 8, 8], [0, 180, 0, 256, 0, 256]); cv2.normalize(h, h)
        d.append(999.0 if pg is None else float(np.abs(g - pg).mean())); c.append(0.0 if pg is None else cv2.compareHist(ph, h, cv2.HISTCMP_CORREL))
        pg, ph = g, h
    d, c = np.array(d), np.array(c)
    if cache:
        tmp = f"{cache}.{os.getpid()}.npz"; np.savez(tmp, d=d, c=c); os.replace(tmp, cache)
    return d, c


def is_dup(d, i):
    """khung lặp: gần như không đổi, hoặc đổi rất ít so với các khung quanh nó."""
    nb = [d[j] for j in (i - 2, i - 1, i + 1, i + 2) if 0 <= j < len(d)]
    return d[i] < 0.12 or (d[i] < 0.9 and d[i] < 0.25 * np.median(nb))


def even(r):
    """r = khung gốc mà mỗi hình bắt đầu hiện; tìm t ∈ [r-1, r] sao cho bước giữa các hình đều nhất."""
    r = np.asarray(r, float); k = len(r)
    if k < 3: return r
    D = np.zeros((k - 2, k)); i = np.arange(k - 2); D[i, i], D[i, i + 1], D[i, i + 2] = 1, -2, 1
    A = np.vstack([D, 1e-3 * np.eye(k)]); b = np.concatenate([np.zeros(k - 2), 1e-3 * (r - 0.5)])
    return lsq_linear(A, b, bounds=(r - 1, r + 1e-9)).x


def near_dup(d, ks, hard, rel=0.3, maxgap=4):
    """bỏ thêm khung GẦN giống (file gốc nén/lặp: chỉ đổi nhẹ so với các hình quanh nó) — để lại thì hình đứng một nhịp rồi vọt gấp đôi."""
    keep = [0]
    for j in range(1, len(ks)):
        if not hard[j] and j + 1 < len(ks) and not hard[j + 1] and ks[j + 1] - ks[keep[-1]] <= maxgap:
            nb = [d[ks[q]] for q in range(max(0, j - 3), min(len(ks), j + 4)) if q != j and not hard[q]]
            if nb and d[ks[j]] < rel * np.percentile(nb, 75): continue
        keep.append(j)
    return keep


def soften(d, c, ks, hard, top=70.0, hmin=0.4, near=0.55):
    """máy quay lướt / lửa ập vào rất nhanh cũng đổi hình mạnh như cắt cảnh, nhưng các hình quanh nó cũng đổi mạnh; cắt cảnh thật thì đứng lẻ.
    → chỗ nào là chuyển động liền thì cho nội suy lại (không đứng khựng từng hình)."""
    out = list(hard)
    for j in range(1, len(ks)):
        if not hard[j] or d[ks[j]] > top or c[ks[j]] < hmin: continue
        side = [np.max([d[ks[q]] for q in r]) if len(r) else 0.0 for r in (range(max(1, j - 2), j), range(j + 1, min(len(ks), j + 3)))]
        if min(min(side), 45.0) >= near * min(d[ks[j]], 50.0): out[j] = False
    return out


def travel(path, crop, pairs, cache=None):
    """quãng đường di chuyển TB (px, thang rộng 1080) giữa hai hình vẽ liền nhau."""
    got = {}
    if cache and os.path.exists(cache): z = np.load(cache); got = {(int(a), int(b)): float(m) for a, b, m in z["m"]}
    need = [p for p in pairs if p not in got]
    if need:
        want = {n for p in need for n in p}; x0, y0, x1, y1 = crop; w = 270; h = round(w * (y1 - y0) / (x1 - x0))
        dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); cap = cv2.VideoCapture(path); G = {}; n = 0
        while cap.grab():
            if n in want: G[n] = cv2.cvtColor(cv2.resize(cap.retrieve()[1][y0:y1, x0:x1], (w, h), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
            n += 1
        for a, b in need: got[a, b] = float(np.hypot(*np.moveaxis(dis.calc(G[a], G[b], None), 2, 0)).mean()) * 1080 / w
        if cache:
            tmp = f"{cache}.{os.getpid()}.npz"; np.savez(tmp, m=np.array([(a, b, m) for (a, b), m in got.items()])); os.replace(tmp, cache)
    return [got[p] for p in pairs]


def flow_even(r, m, early=1.7, late=0.9):
    """chia thời gian theo quãng đường: tốc độ (quãng đường / thời gian) đổi từ từ, không đứng rồi vọt; mỗi hình lệch gốc < 2 khung."""
    r = np.asarray(r, float); k = len(r); t0 = even(r)
    if k < 4: return t0
    m = np.asarray(m, float) + 1.5; g = np.diff(t0); i = np.arange(k - 1)
    W = np.exp(-0.5 * ((i[:, None] - i[None]) / 1.8) ** 2); v = (W @ m) / (W @ g)
    want = np.clip(m / v, 0.55 * g, 1.8 * g)
    D = np.zeros((k - 1, k)); D[i, i], D[i, i + 1] = -1, 1
    q = 0.12; A = np.vstack([D, q * np.eye(k)]); b = np.concatenate([want, q * t0])
    t = lsq_linear(A, b, bounds=(r - early, r + late)).x
    return t if np.diff(t).min() > 0.35 else t0


def plan(path, crop, scenes, fps, cut=45.0, hcut=0.45, cache=None, legacy=False):
    d, c = measure(path, crop, cache); segs = []
    for s0, s1 in scenes:
        i0, i1 = int(round(s0 * fps + 0.6)), int(round(s1 * fps - 1.6))       # lùi vào 1 khung hai đầu: không dính khung của cảnh kề
        ks = [i for i in range(i0, i1 + 1) if i == i0 or not is_dup(d, i)]
        hard = [k == i0 or d[k] > cut or c[k] < hcut for k in ks]
        if not legacy: kp = near_dup(d, ks, hard); ks, hard = [ks[j] for j in kp], [hard[j] for j in kp]
        if not legacy: hard = soften(d, c, ks, hard)
        cutp = [0] + [j for j in range(1, len(ks)) if hard[j]] + [len(ks)]
        segs.append((ks, hard, list(zip(cutp[:-1], cutp[1:]))))
    if not legacy:
        pairs = [(ks[j], ks[j + 1]) for ks, _, sg in segs for a, b in sg for j in range(a, b - 1)]
        M = dict(zip(pairs, travel(path, crop, pairs, cache and cache.replace("_cad", "_mv"))))
    out = []
    for ks, hard, sg in segs:
        t = []
        for a, b in sg:
            t += list(even(ks[a:b]) if legacy else flow_even(ks[a:b], [M[ks[j], ks[j + 1]] for j in range(a, b - 1)]))
        out.append([(n, float(x), bool(h)) for n, x, h in zip(ks, t, hard)])
    return out
