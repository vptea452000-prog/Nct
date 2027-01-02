"""Khử ô vuông do nén (nguồn 720p nhẹ dung lượng) trước khi làm nét — không thì bộ làm nét phóng to luôn cả ô vuông.
  python3 tools/khu_khoi.py vao.mp4 ra.mp4 [a-b[:dốc] ...]
Cả video: khử nhẹ (fspp). Các đoạn khung a-b (kể cả b) bị vỡ nặng: khử mạnh, giữ viền; ":dốc" = số khung mạnh dần từ a (dùng khi a nằm giữa cảnh)."""
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import cv2, numpy as np

cv2.setNumThreads(1)


def manh(x):
    y = cv2.cvtColor(x, cv2.COLOR_BGR2YCrCb).astype(np.float32); L = y[..., 0]
    for _ in range(2): L = cv2.bilateralFilter(L, 0, 16, 7)
    c = [cv2.bilateralFilter(cv2.GaussianBlur(y[..., k], (0, 0), 3), 0, 14, 12) for k in (1, 2)]
    return cv2.cvtColor(np.clip(np.dstack([L] + c), 0, 255).astype(np.uint8), cv2.COLOR_YCrCb2BGR)


def doc(f, vf, w, h):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f, "-vf", vf, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE, bufsize=w * h * 3)
    while len(b := p.stdout.read(w * h * 3)) == w * h * 3: yield np.frombuffer(b, np.uint8).reshape(h, w, 3)


if __name__ == "__main__":
    src, out = sys.argv[1:3]; R = []
    for s in sys.argv[3:]:
        s, _, d = s.partition(":"); a, b = map(int, s.split("-")); R.append((a, b, int(d or 0)))
    c = cv2.VideoCapture(src); w, h, fps = int(c.get(3)), int(c.get(4)), c.get(5)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", f"{fps:g}", "-i", "-", "-c:v", "libx264", "-crf", "7", "-preset", "veryfast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)

    def lam(t):
        i, nhe, nang = t
        for a, b, d in R:
            if a <= i <= b:
                k = min(1.0, (i - a + 1) / d) if d else 1.0; m = manh(nang)
                return m if k >= 1 else cv2.addWeighted(m, k, nhe, 1 - k, 0)
        return nhe
    n = 0
    with ThreadPoolExecutor(4) as P:
        batch = []
        def xa():
            global n
            for f in P.map(lam, batch): enc.stdin.write(f.tobytes()); n += 1
            batch.clear()
        for t in zip(range(10 ** 9), doc(src, "fspp=quality=4:qp=14", w, h), doc(src, "fspp=quality=5:qp=34", w, h)):
            batch.append(t)
            if len(batch) == 32: xa()
        xa()
    enc.stdin.close(); enc.wait(); print("xong", n, "khung →", out)
