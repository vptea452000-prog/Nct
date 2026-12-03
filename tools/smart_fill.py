"""Vá chỗ chữ đã xoá cho tự nhiên hơn inpaint thường:
  nền (màu, sáng tối) = inpaint Telea làm mịn  +  chi tiết (lông, tuyết, lá…) mượn từ vùng sát trên/dưới dòng chữ,
  rồi trộn mềm ở mép. Mượn từ chính khung hình nên chuyển động theo cảnh, không nhấp nháy."""
import numpy as np, cv2


def deshadow(img, core, sigmas=(5, 8, 12, 17, 24, 32)):
    """Khử bóng đổ (drop shadow / glow tối) của chữ gốc.
    Mô hình: ảnh = nền × (1 − α), α = min(k·S, 0.97), S = vết chữ làm mờ (độ loang σ).
    Trả về (ảnh đã bù sáng chỗ bóng nhạt, mặt nạ chỗ bóng đậm cần vá)."""
    f = img.astype(np.float32); c = core.astype(np.float32)
    lum = f.mean(axis=2)
    far = cv2.dilate(core, np.ones((151, 151), np.uint8))
    w = (1 - far).astype(np.float32)
    bg = cv2.GaussianBlur(lum * w, (0, 0), 45) / np.maximum(cv2.GaussianBlur(w, (0, 0), 45), 1e-3)
    near_core = cv2.dilate(core, np.ones((5, 5), np.uint8)) > 0
    best = None
    ks = np.linspace(0.2, 8, 40)
    for sg in sigmas:
        S = cv2.GaussianBlur(c, (0, 0), sg)
        ring = (S > 0.01) & ~near_core & (far > 0) & (bg > 25)
        if ring.sum() < 300:
            continue
        y = np.clip(lum[ring] / np.maximum(bg[ring], 1), 0, 1.5); x = S[ring]
        idx = np.random.default_rng(0).choice(len(x), min(len(x), 20000), replace=False); y, x = y[idx], x[idx]
        errs = [np.mean((y - (1 - np.minimum(k * x, 0.97))) ** 2) for k in ks]
        j = int(np.argmin(errs))
        if best is None or errs[j] < best[0]:
            best = (errs[j], sg, ks[j], S)
    if best is None:
        return img, np.zeros_like(core)
    _, sg, k, S = best
    alpha = np.minimum(k * S, 0.97)
    if alpha.max() < 0.05:
        return img, np.zeros_like(core)
    heavy = (alpha > 0.5).astype(np.uint8)                          # bóng đậm: không bù được → vá
    out = f / np.maximum(1 - np.minimum(alpha, 0.5), 0.5)[..., None]
    return np.clip(out, 0, 255).astype(np.uint8), heavy


def text_core(img, m):
    """Nét chữ thật bên trong vùng xoá: điểm rất sáng hoặc đỏ đậm."""
    b, g, r = [img[..., k].astype(np.int16) for k in range(3)]
    t = ((r > 200) & (g > 200) & (b > 200)) | ((r > 150) & (r - g > 80) & (r - b > 70))
    return (t & (m > 0)).astype(np.uint8)


def smart_fill(img, mask, shifts=(70, 110, 150, 190), text_core_fn=None):
    if mask is None or not mask.any():
        return img
    m = (mask > 0).astype(np.uint8)
    core = text_core(img, m) if text_core_fn is None else text_core_fn(img, m)
    img, heavy = deshadow(img, core)                                 # bù sáng bóng nhạt loang ra ngoài; bóng đậm gộp vào vùng vá
    m = m | cv2.dilate(heavy, np.ones((5, 5), np.uint8))
    base = cv2.inpaint(img, m * 255, 9, cv2.INPAINT_TELEA).astype(np.float32)
    low = cv2.GaussianBlur(base, (0, 0), 7)
    f = img.astype(np.float32)
    hi_src = base - cv2.GaussianBlur(base, (0, 0), 7)              # lớp chi tiết (tính trên ảnh đã vá để không dính viền chữ)
    H, W = m.shape
    donor = np.zeros_like(f); got = np.zeros((H, W), np.float32)
    big = cv2.dilate(m, np.ones((31, 31), np.uint8))
    for s in shifts:
        for sgn in (-1, 1):                                         # mượn từ phía trên rồi phía dưới, xa dần
            dy = sgn * s
            M = np.float32([[1, 0, 0], [0, 1, dy]])
            sh_hi = cv2.warpAffine(hi_src, M, (W, H), borderMode=cv2.BORDER_REFLECT)
            sh_m = cv2.warpAffine(big, M, (W, H), borderMode=cv2.BORDER_CONSTANT, borderValue=1)
            ok = (m > 0) & (sh_m == 0) & (got == 0)
            donor[ok] = sh_hi[ok]; got[ok] = 1
    hi = donor * 0.9                                                # giảm nhẹ để không lộ đường lặp
    out = low + hi
    # chỗ không mượn được chi tiết: giữ inpaint thường
    out = np.where(got[..., None] > 0, out, base)
    out = np.clip(out, 0, 255).astype(np.uint8)
    # hoà liền mép (Poisson): giữ chi tiết bên trong, màu/độ sáng ở mép tự khớp với nền ngoài → không còn viền khung
    cm = cv2.dilate(m, np.ones((13, 13), np.uint8))
    cm[:3] = 0; cm[-3:] = 0; cm[:, :3] = 0; cm[:, -3:] = 0
    res = img
    n, lab, st, _ = cv2.connectedComponentsWithStats(cm)
    for k in range(1, n):
        x, y, w, h, area = st[k]
        if area < 30:
            continue
        reg = ((lab == k) * 255).astype(np.uint8)
        try:
            res = cv2.seamlessClone(out, res, reg, (int(x + w / 2), int(y + h / 2)), cv2.NORMAL_CLONE)
        except cv2.error:
            a = (reg[..., None] > 0); res = np.where(a, out, res)
    return res
