"""Trả video gốc về nhịp vẽ thật. Phim anime vẽ 24 hình/giây nhưng file 30 khung/giây → cứ 4 khung lại lặp 1 khung (giật nhẹ, nội suy đè lên vẫn khựng).
Ở đây: tìm khung lặp, chỉ giữ các hình vẽ thật, đặt lại thời điểm cho đều (lệch tối đa 1 khung gốc), đánh dấu chỗ không được nội suy.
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


def plan(path, crop, scenes, fps, cut=45.0, hcut=0.45, cache=None):
    d, c = measure(path, crop, cache); out = []
    for s0, s1 in scenes:
        i0, i1 = int(round(s0 * fps + 0.6)), int(round(s1 * fps - 1.6))       # lùi vào 1 khung hai đầu: không dính khung của cảnh kề
        ks = [i for i in range(i0, i1 + 1) if i == i0 or not is_dup(d, i)]
        hard = [k == i0 or d[k] > cut or c[k] < hcut for k in ks]
        t, a = [], 0
        for b in [j for j in range(1, len(ks)) if hard[j]] + [len(ks)]: t += list(even(ks[a:b])); a = b
        out.append([(n, float(x), bool(h)) for n, x, h in zip(ks, t, hard)])
    return out
