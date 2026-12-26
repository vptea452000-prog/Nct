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

    def __call__(self, A, B, a, b, t):
        """A, B: hình đủ nét; a, b = small(A), small(B); t ∈ (0, 1)."""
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
        return np.clip(out + am * hi + 0.5, 0, 255).astype(np.uint8)
