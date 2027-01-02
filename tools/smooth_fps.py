"""Làm mượt chuyển động: video 30 khung/giây → 60 khung/giây, chèn khung trung gian bằng RIFE 4.9 (ONNX).
Anime vẽ 1 hình giữ 2–3 khung → chuyển động nhảy bậc. Ở đây bỏ các khung lặp, rồi vẽ khung trung gian rải đều thời gian
giữa hai hình vẽ liên tiếp. KHÔNG nội suy qua điểm cắt cảnh hay qua cú chuyển động quá nhanh/chớp sáng (dễ méo hình):
chỗ đó giữ nguyên khung gốc. Hình đứng yên lâu thì chỉ chuyển ở MAXG khung cuối (không trôi chậm cả đoạn).
Video QUAY CHẬM 2–4 lần (mỗi hình vẽ giữ 4–12 khung): dùng --maxg 12 để vẽ thêm trọn khoảng giữa hai hình → chậm mà mượt.
Quay chậm: thêm --cut-at <các giây cắt cảnh của mình> --cut 45 --hcut 0.45 → chỉ cấm nội suy ở điểm cắt thật và chuyển cảnh
rất mạnh; chuyển động nhanh / chớp sáng vẫn được vẽ thêm (không đứng hình rồi giật).
File nhẹ: --crf 20 --maxrate 10M (~60–70 MB/phút 1080x1920 60 khung/giây).
  python3 tools/smooth_fps.py vao.mp4 ra.mp4 [--crf 20] [--maxrate 10M] [--maxg 12] [--cut-at 2.572,5.144] [--cut 45] [--hcut 0.45] [--start giây] [--end giây]
Mô hình: /root/models/rife/rife49.onnx (huggingface yuvraj108c/rife-onnx, rife49_ensemble_True_scale_1_sim.onnx)."""
import argparse, os, subprocess
import cv2, numpy as np, onnxruntime as ort

DUP = 1.0          # chênh lệch TB (ảnh xám thu nhỏ, 0..255) dưới mức này = khung lặp
CUT = 25.0         # trên mức này giữa hai hình vẽ = cắt cảnh / chuyển động quá nhanh / chớp → không nội suy
HCUT = 0.7         # tương quan biểu đồ màu dưới mức này = cắt cảnh
MAXG = 3           # khoảng cách tối đa (khung 30 fps) được nội suy


def thumb(f):
    g = cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (108, 192), interpolation=cv2.INTER_AREA).astype(np.float32)
    hsv = cv2.cvtColor(cv2.resize(f, (108, 192), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2HSV)
    h = cv2.calcHist([hsv], [0, 1, 2], None, [16, 8, 8], [0, 180, 0, 256, 0, 256]); cv2.normalize(h, h)
    return g, h


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("src"); ap.add_argument("out")
    ap.add_argument("--start", type=float, default=0); ap.add_argument("--end", type=float, default=1e9)
    ap.add_argument("--model", default="/root/models/rife/rife49.onnx")
    ap.add_argument("--maxg", type=int, default=MAXG, help="số khung tối đa trước hình kế tiếp được nội suy")
    ap.add_argument("--cut", type=float, default=CUT); ap.add_argument("--hcut", type=float, default=HCUT)
    ap.add_argument("--cut-at", default="", help="các giây cắt cảnh (cách nhau dấu phẩy): không nội suy qua đó")
    ap.add_argument("--crf", type=float, default=17, help="chất lượng x264 (cao hơn = file nhẹ hơn)")
    ap.add_argument("--maxrate", default="", help="trần bitrate, vd 9M (giữ file nhẹ)")
    ap.add_argument("--band", default="", help="y0:y1 vùng hình; RIFE chỉ chạy trong vùng này, ngoài vùng (nền mờ + chữ) trộn thẳng → nhanh hơn, chữ không méo")
    a = ap.parse_args()
    cut_at = [float(x) for x in a.cut_at.split(",") if x.strip()]
    cap = cv2.VideoCapture(a.src); fps = cap.get(cv2.CAP_PROP_FPS); n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    i0, i1 = int(round(a.start * fps)), min(n, int(round(a.end * fps)))
    # lượt 1: tìm hình vẽ mới (khung khác khung trước) và chỗ không được nội suy
    keys, cut_after, prev = [], {}, None
    cap.set(cv2.CAP_PROP_POS_FRAMES, i0)
    for i in range(i0, i1):
        ok, f = cap.read()
        if not ok: i1 = i; break
        g, h = thumb(f)
        if prev is None or np.abs(g - prev[0]).mean() >= DUP:
            if prev is not None:
                d = np.abs(g - prev[0]).mean(); c = cv2.compareHist(prev[1], h, cv2.HISTCMP_CORREL)
                hard = any(keys[-1] < np.ceil(t * fps - 1e-6) <= i for t in cut_at)   # khung đầu cảnh mới nằm trong khoảng này
                cut_after[keys[-1]] = hard or d > a.cut or c < a.hcut
            keys.append(i); prev = (g, h)
    so = ort.SessionOptions(); so.intra_op_num_threads = int(os.environ.get("OMP_NUM_THREADS", 4))
    ses = ort.InferenceSession(a.model, so, providers=["CPUExecutionProvider"])
    W, H = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    y0, y1 = [int(v) for v in a.band.split(":")] if a.band else (0, H)
    pw, ph = (-W) % 32, (-(y1 - y0)) % 32

    def prep(f):
        f = cv2.copyMakeBorder(f, 0, ph, 0, pw, cv2.BORDER_REPLICATE)
        return np.ascontiguousarray((f[..., ::-1].astype(np.float32) / 255).transpose(2, 0, 1)[None])

    def interp(fa, fb, t):
        o = ses.run(None, {"img0": prep(fa[y0:y1]), "img1": prep(fb[y0:y1]), "timestep": np.array([t], np.float32)})[0][0]
        mid = np.clip(o.transpose(1, 2, 0)[:y1 - y0, :W, ::-1] * 255 + 0.5, 0, 255).astype(np.uint8)
        if not a.band: return mid
        out = cv2.addWeighted(fa, 1 - t, fb, t, 0); out[y0:y1] = mid
        return out

    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                            "-r", str(fps * 2), "-i", "-", "-ss", str(i0 / fps), "-t", str((i1 - i0) / fps), "-i", a.src,
                            "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-preset", "slow", "-crf", str(a.crf),
                            "-tune", "animation", *(["-maxrate", a.maxrate, "-bufsize", f"{2 * float(a.maxrate.rstrip('Mm'))}M"] if a.maxrate else []), "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", a.out],
                           stdin=subprocess.PIPE)
    cap.set(cv2.CAP_PROP_POS_FRAMES, i0)
    ks = set(keys); prev_k, prev_f, made = None, None, 0

    def emit(ka, fa, kb, fb, upto):              # khung ra cho vị trí x ∈ [ka, upto) bước 0,5
        nonlocal made
        st = max(ka, kb - a.maxg) if fb is not None else None
        for x2 in range(2 * ka, 2 * upto):
            x = x2 / 2
            if fb is None or cut_after.get(ka) or x <= st:
                enc.stdin.write(fa.tobytes())
            else:
                enc.stdin.write(interp(fa, fb, (x - st) / (kb - st)).tobytes()); made += 1
    for i in range(i0, i1):
        ok, f = cap.read()
        if not ok: break
        if i in ks:
            if prev_k is not None: emit(prev_k, prev_f, i, f, i)
            prev_k, prev_f = i, f
        if i % 60 == 0: print("khung", i, "/", i1, "đã vẽ thêm", made, flush=True)
    emit(prev_k, prev_f, i1, None, i1)
    enc.stdin.close(); enc.wait()
    print("ra:", a.out, "hình vẽ:", len(keys), "khung vẽ thêm:", made)


if __name__ == "__main__":
    main()
