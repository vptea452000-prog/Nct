"""Vá chỗ chữ đã xoá bằng mô hình LaMa (ONNX, chạy CPU): tự vẽ lại nền phía sau chữ.
Ảnh được chia ô 512×512 (không phóng to/thu nhỏ để giữ nét), các ô chồng mép được trộn mềm."""
import numpy as np, cv2, onnxruntime as ort

MODEL = "/root/models/lama_fp32.onnx"
_S = None
T = 512


def _sess():
    global _S
    if _S is None:
        o = ort.SessionOptions(); o.intra_op_num_threads = 4
        _S = ort.InferenceSession(MODEL, o, providers=["CPUExecutionProvider"])
    return _S


def _run(tile, tm):
    msk = (tm > 0).astype(np.float32)[None, None]
    img = tile[..., ::-1].astype(np.float32).transpose(2, 0, 1)[None] / 255.0
    img = img * (1 - msk)                                        # LaMa cần vùng cần vá được xoá trắng (=0) trước khi đưa vào
    out = _sess().run(None, {"image": img, "mask": msk})[0][0].transpose(1, 2, 0)
    if out.max() <= 1.5:
        out = out * 255.0
    return np.clip(out, 0, 255)[..., ::-1]


def _starts(lo, hi, size, limit):
    """Vị trí các ô phủ đoạn [lo, hi) với ô dài `size`, chồng mép, nằm trong [0, limit)."""
    if hi - lo <= size:
        c = (lo + hi) // 2
        return [int(np.clip(c - size // 2, 0, limit - size))]
    n = int(np.ceil((hi - lo - 64) / (size - 64)))
    return [int(np.clip(round(lo + k * (hi - lo - size) / max(n - 1, 1)), 0, limit - size)) for k in range(n)]


def lama_fill(img, mask, shadow=True):
    if mask is None or not mask.any():
        return img
    m = (mask > 0).astype(np.uint8)
    if shadow:                                                    # gộp bóng đổ tối sát chữ vào vùng vá
        g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
        ring = cv2.dilate(m, np.ones((41, 41), np.uint8)) & (1 - m)
        dark = (g < cv2.blur(g, (71, 71)) - 10).astype(np.uint8)
        m = m | cv2.dilate(ring & dark, np.ones((9, 9), np.uint8))
    H, W = m.shape
    ys, xs = np.nonzero(m)
    y0, y1 = max(0, ys.min() - 40), min(H, ys.max() + 40)
    x0, x1 = max(0, xs.min() - 40), min(W, xs.max() + 40)
    acc = np.zeros((H, W, 3), np.float32); wsum = np.zeros((H, W), np.float32)
    ramp = np.minimum(np.arange(T) + 1, T - np.arange(T)).astype(np.float32)
    wt = np.minimum.outer(np.minimum(ramp, 48), np.minimum(ramp, 48)) / 48.0
    for ty in _starts(y0, y1, T, H):
        for tx in _starts(x0, x1, T, W):
            tm = m[ty:ty + T, tx:tx + T]
            if not tm.any():
                continue
            out = _run(img[ty:ty + T, tx:tx + T], tm)
            acc[ty:ty + T, tx:tx + T] += out * wt[..., None]; wsum[ty:ty + T, tx:tx + T] += wt
    fill = acc / np.maximum(wsum, 1e-6)[..., None]
    a = cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), 2)[..., None]
    a = a * (wsum[..., None] > 0)
    return np.clip(img * (1 - a) + fill * a, 0, 255).astype(np.uint8)
