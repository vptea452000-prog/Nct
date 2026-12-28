"""Làm nét cảnh mờ bằng Real-ESRGAN (ONNX, đầu vào cố định 128x128 → x4), chạy theo ô chồng mép.
Cách dùng cho khung 1080x1440 mờ: thu nhỏ còn 1/k → ESRGAN x4 → đưa về cỡ cũ. Ảnh mờ thu nhỏ gần như không mất gì,
ESRGAN dựng lại nét/cạnh sắc → cảnh rõ hơn hẳn (hợp tranh minh hoạ; ảnh thật có thể hơi 'vẽ')."""
import os
import numpy as np, cv2, onnxruntime as ort

MODEL = "/root/models/esrgan/model.onnx"
T, PAD = 128, 9                                      # ô 128, chồng mép 9 px mỗi bên (đo: sai khác ở vết nối < 0,5/255 so với 32 px; khung 720x900 bớt 20% số ô)


class Sharpen:
    def __init__(self, threads=4):
        so = ort.SessionOptions(); so.intra_op_num_threads = int(os.environ.get("OMP_NUM_THREADS", threads))
        self.s = ort.InferenceSession(MODEL, so, providers=["CPUExecutionProvider"])
        self.inp = self.s.get_inputs()[0].name

    def up4(self, img):
        """img BGR uint8 (h, w) → (4h, 4w)."""
        h, w = img.shape[:2]; st = T - 2 * PAD
        ny, nx = -(-h // st), -(-w // st)
        src = cv2.copyMakeBorder(img, PAD, ny * st - h + PAD, PAD, nx * st - w + PAD, cv2.BORDER_REFLECT)
        src = src[..., ::-1].astype(np.float32) / 255
        out = np.zeros((ny * st * 4, nx * st * 4, 3), np.float32)
        tiles = [(y, x) for y in range(ny) for x in range(nx)]
        for i in range(0, len(tiles), 1):
            y, x = tiles[i]
            t = src[y * st:y * st + T, x * st:x * st + T].transpose(2, 0, 1)[None]
            r = self.s.run(None, {self.inp: t})[0][0].transpose(1, 2, 0)
            out[y * st * 4:(y + 1) * st * 4, x * st * 4:(x + 1) * st * 4] = r[PAD * 4:PAD * 4 + st * 4, PAD * 4:PAD * 4 + st * 4]
        out = np.clip(out[:h * 4, :w * 4], 0, 1)[..., ::-1]
        return (out * 255 + 0.5).astype(np.uint8)

    def restore(self, fr, k=3, mix=1.0):
        """Làm nét khung cùng cỡ: thu 1/k → x4 → về cỡ gốc; mix < 1 trộn lại với bản gốc."""
        H, W = fr.shape[:2]
        sm = cv2.resize(fr, (W // k, H // k), interpolation=cv2.INTER_AREA)
        up = cv2.resize(self.up4(sm), (W, H), interpolation=cv2.INTER_AREA)
        return up if mix >= 1 else cv2.addWeighted(up, mix, fr, 1 - mix, 0)


class Anime6B:
    """Real-ESRGAN x4plus_anime_6B (tools/anime6b_onnx.py): viền rõ, mảng sạch hơn hẳn cho anime. Chia ô 160 px: ~0,55 GB mỗi tiến trình (ô 320 tốn 1,6 GB → 4 tiến trình hết RAM)."""
    def __init__(self, threads=4):
        f = "/root/models/anime6b/a6b_x4.onnx"
        if not os.path.exists(f):
            import subprocess, sys
            subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "anime6b_onnx.py")], check=True)
        so = ort.SessionOptions(); so.intra_op_num_threads = int(os.environ.get("OMP_NUM_THREADS", threads)); so.enable_cpu_mem_arena = False
        self.s = ort.InferenceSession(f, so, providers=["CPUExecutionProvider"])

    def up4(self, img, step=160, pad=12):
        h, w = img.shape[:2]; ny, nx = max(1, round(h / step)), max(1, round(w / step)); out = np.zeros((h * 4, w * 4, 3), np.uint8)
        src = cv2.copyMakeBorder(img, pad, pad, pad, pad, cv2.BORDER_REFLECT)[..., ::-1].astype(np.float32) / 255
        ys = [round(h * i / ny) for i in range(ny + 1)]; xs = [round(w * i / nx) for i in range(nx + 1)]
        for y0, y1 in zip(ys, ys[1:]):
            for x0, x1 in zip(xs, xs[1:]):
                t = np.ascontiguousarray(src[y0:y1 + 2 * pad, x0:x1 + 2 * pad].transpose(2, 0, 1)[None])
                r = self.s.run(None, {"image": t})[0][0].transpose(1, 2, 0)[pad * 4:-pad * 4, pad * 4:-pad * 4, ::-1]
                out[y0 * 4:y1 * 4, x0 * 4:x1 * 4] = np.clip(r, 0, 1) * 255 + 0.5
        return out
