"""Nội suy RIFE: tính chuyển động ở nửa cỡ (bắt chuyển động lớn tốt hơn, nhanh ~3,5 lần) rồi áp lên hình ĐỦ NÉT.
Lấy trường dịch chuyển + mặt nạ ngay trong mô hình (tự tạo rife49_flow.onnx từ rife49.onnx nếu chưa có)."""
import os
import cv2, numpy as np

DIR = "/root/models/rife"; OUTS = ["/Add_26_output_0", "/Add_27_output_0", "/Sigmoid_output_0"]


def sharp(im):
    """độ nét của hình (phương sai Laplace)."""
    return float(cv2.Laplacian(cv2.cvtColor(im.astype(np.float32), cv2.COLOR_BGR2GRAY), cv2.CV_32F).var())


def model():
    f = f"{DIR}/rife49_flow.onnx"
    if not os.path.exists(f):
        import onnx
        m = onnx.load(f"{DIR}/rife49.onnx")
        for n in OUTS: m.graph.output.append(onnx.helper.make_tensor_value_info(n, 1, None))
        tmp = f"{f}.{os.getpid()}"; onnx.save(m, tmp); os.replace(tmp, f)
    return f


class Half:
    def __init__(self, threads=1, scale=0.5):
        import onnxruntime as ort
        so = ort.SessionOptions(); so.intra_op_num_threads = threads; self.sc = scale
        self.ses = ort.InferenceSession(model(), so, providers=["CPUExecutionProvider"])

    def small(self, im):
        h, w = im.shape[:2]; s = cv2.resize(im, tuple(max(32, round(x * self.sc / 32) * 32) for x in (w, h)), interpolation=cv2.INTER_AREA)
        return np.ascontiguousarray((s[..., ::-1].astype(np.float32) / 255).transpose(2, 0, 1)[None])

    def __call__(self, A, B, a, b, t, blur=0.0):
        """A, B: hình đủ nét; a, b = small(A), small(B); t ∈ (0, 1). blur: độ dài vệt nhòe theo hướng chuyển động, tính bằng phần của quãng A→B (0 = tắt)."""
        h, w = A.shape[:2]; g0, g1, m = self.ses.run(OUTS, {"img0": a, "img1": b, "timestep": np.array([t], np.float32)})
        X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))

        def warp(im, g):
            d = g[0].transpose(1, 2, 0).copy(); d[..., 0] -= np.linspace(-1, 1, d.shape[1], dtype=np.float32)[None]; d[..., 1] -= np.linspace(-1, 1, d.shape[0], dtype=np.float32)[:, None]
            d = cv2.resize(d, (w, h), interpolation=cv2.INTER_LINEAR)
            return cv2.remap(im, X + d[..., 0] * (w - 1) / 2, Y + d[..., 1] * (h - 1) / 2, cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        k = cv2.resize(m[0, 0], (w, h), interpolation=cv2.INTER_LINEAR)[..., None]; wa, wb = warp(A, g0), warp(B, g1)
        # chỗ hai hình dời tới không khớp nhau → nghiêng hẳn về một bên thay vì trộn (trộn = bóng mờ chồng hai nét); chỗ khớp → trộn như cũ
        q = np.clip((cv2.GaussianBlur(np.abs(wa - wb).max(2), (0, 0), 3)[..., None] - 12) / 28, 0, 1) * 0.6          # 0,6 và độ dốc 7: nét như chọn hẳn 100 % mà không vọt hình
        k = k * (1 - q) + q / (1 + np.exp(-7 * (cv2.GaussianBlur(k, (0, 0), 4)[..., None] - 0.5)))
        out = np.clip(wa * k + wb * (1 - k), 0, 255)
        # dời hình làm mềm nét → làm sắc vừa đủ bằng hai hình vẽ hai bên (hết cảnh nét – mờ xen kẽ giữa hình vẽ và khung vẽ thêm)
        goal = 0.9 * ((1 - t) * sharp(A) + t * sharp(B)); hi = out - cv2.GaussianBlur(out, (0, 0), 1.0); am = 0.0
        while am < 1.2 and sharp(np.clip(out + am * hi, 0, 255)) < goal: am += 0.15
        out = np.clip(out + am * hi + 0.5, 0, 255).astype(np.uint8)
        return streak(out, g1[0] - g0[0], blur) if blur else out


def streak(im, d, blur, free=6.0, top=26.0):
    """nhòe chuyển động như máy quay: kéo mỗi điểm theo đúng hướng nó đang đi. d = dịch chuyển A→B (thang -1..1, dấu ngược không quan trọng).
    Vệt ngắn hơn `free` px thì để nguyên → cảnh chậm vẫn nét hoàn toàn; dài nhất `top` px."""
    h, w = im.shape[:2]; d = cv2.GaussianBlur(np.ascontiguousarray(d.transpose(1, 2, 0)), (0, 0), 3)
    v = cv2.resize(d, (w, h), interpolation=cv2.INTER_LINEAR) * np.float32([(w - 1) / 2 * blur, (h - 1) / 2 * blur])
    L = np.hypot(v[..., 0], v[..., 1]); v *= (np.clip(L - free, 0, top) / np.maximum(L, 1e-3))[..., None]
    lm = float(np.percentile(np.clip(L - free, 0, top), 99))
    if lm < 1: return im
    k = int(np.clip(np.ceil(lm / 2), 3, 13)) | 1; X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); acc = np.zeros((h, w, 3), np.float32)
    for s in np.linspace(-0.5, 0.5, k, dtype=np.float32): acc += cv2.remap(im, X + s * v[..., 0], Y + s * v[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return (acc / k + 0.5).astype(np.uint8)
