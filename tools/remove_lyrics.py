"""Xóa lyrics/phụ đề "đốt cứng" trong video gốc (chữ phát sáng giữa hình + logo kênh đăng lại) → clean.mp4 30 khung/giây.
  cd <thư mục làm việc có src.mp4> && python3 /home/user/Nct/tools/remove_lyrics.py ocr     # đọc chữ mọi khung → ocr.json (~0,35 s/khung)
  python3 /home/user/Nct/tools/remove_lyrics.py clean [t1,t2,... để thử vài khung → cltest2.jpg]   (~3 s/khung)
Bước clean: mặt nạ = khung chữ OCR (gộp ±WIN khung để bắt lúc chữ hiện/mờ) nới PAD px ôm cả quầng sáng; lấy HÌNH THẬT
từ khung lân cận (optical flow DIS, flow trong vùng chữ nội suy từ xung quanh), chỉ nhận khi khớp tốt ở vành quanh vùng chữ;
phần chưa từng lộ ra → LaMa (nửa độ phân giải). Sửa WM (hộp logo cố định), Y0 (bỏ qua chữ phía trên dải CROP) cho từng video.
Video #7: chữ đè lên mặt nhân vật suốt cả cảnh thì chỉ vá được gần đúng."""
import sys
if sys.argv[1] == "ocr":
    import cv2, json, numpy as np, sys
    from rapidocr_onnxruntime import RapidOCR
    ocr = RapidOCR()
    cap = cv2.VideoCapture("src.mp4"); out = []; prev = None; diffs = []
    i = 0
    while True:
        ok, f = cap.read()
        if not ok: break
        if i % 2 == 0:
            j = i // 2
            r, _ = ocr(f)
            boxes = [[[int(p[0]), int(p[1])] for p in x[0]] + [x[1], float(x[2])] for x in (r or [])]
            out.append(boxes)
            g = cv2.cvtColor(cv2.resize(f, (108, 120)), cv2.COLOR_BGR2GRAY).astype(np.float32)
            diffs.append(0.0 if prev is None else float(np.mean(np.abs(g - prev)))); prev = g
            if j % 60 == 0: print(j, flush=True)
        i += 1
    json.dump({"boxes": out, "diffs": diffs}, open("ocr.json", "w"))
    print("xong", len(out))

else:
    import cv2, json, numpy as np, subprocess, sys, time
    sys.path.insert(0, "/home/user/Nct/tools")
    from lama_fill import lama_fill
    D = json.load(open("ocr.json")); B = D["boxes"]; N = len(B)
    PAD, WIN, Y0, R = 60, 5, 95, 30
    WM = (412, 948, 670, 1012)
    KER = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * PAD + 1, 2 * PAD + 1))
    _mc = {}
    def mask(j):
        if j in _mc: return _mc[j]
        m = np.zeros((1200, 1080), np.uint8)
        for k in range(max(0, j - WIN), min(N, j + WIN + 1)):
            for b in B[k]:
                pts = np.array(b[:4], np.int32)
                if pts[:, 1].mean() < Y0: continue
                cv2.fillPoly(m, [pts], 255)
        m = cv2.dilate(m, KER); cv2.rectangle(m, WM[:2], WM[2:], 255, -1)
        _mc[j] = m; return m
    frames = []
    cap = cv2.VideoCapture("src.mp4"); i = 0
    while True:
        ok, f = cap.read()
        if not ok: break
        if i % 2 == 0: frames.append(f)
        i += 1
    N = min(N, len(frames))
    GX, GY = np.meshgrid(np.arange(1080, dtype=np.float32), np.arange(1200, dtype=np.float32))
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    small = lambda f: cv2.cvtColor(cv2.resize(f, (270, 300), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
    gs = [None] * N
    def g(j):
        if gs[j] is None: gs[j] = small(frames[j])
        return gs[j]

    def fill(j):
        f = frames[j]; m = mask(j)
        if not m.any(): return f, 0.0
        out = f.copy(); hole = m > 0; total = hole.sum()
        ring = (cv2.dilate(m, np.ones((2 * R + 1, 2 * R + 1), np.uint8)) > 0) & ~hole
        ms = cv2.resize(m, (270, 300), interpolation=cv2.INTER_NEAREST)
        for d in [1, -1, 2, -2, 3, -3, 4, -4, 6, -6, 8, -8, 11, -11, 15, -15, 20, -20]:
            n = j + d
            if d == 0 or n < 0 or n >= N or not hole.any(): continue
            fl = dis.calc(g(j), g(n), None)                          # j → n
            for c in range(2):                                       # flow trong vùng chữ không tin → nội suy từ xung quanh
                ch = fl[..., c]; lo, hi = ch.min(), ch.max(); sc = 255 / max(hi - lo, 1e-3)
                u8 = ((ch - lo) * sc).astype(np.uint8)
                fl[..., c] = np.where(ms > 0, cv2.inpaint(u8, ms, 5, cv2.INPAINT_TELEA).astype(np.float32) / sc + lo, ch)
            fu = cv2.resize(fl, (1080, 1200)) * 4.0
            gx, gy = GX, GY  #(np.arange(1080, dtype=np.float32), np.arange(1200, dtype=np.float32))
            mx, my = gx + fu[..., 0], gy + fu[..., 1]
            wn = cv2.remap(frames[n], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            wm = cv2.remap(mask(n), mx, my, cv2.INTER_NEAREST, borderValue=255)
            err = np.abs(wn.astype(np.int16) - f.astype(np.int16)).mean(2)
            er = err[ring]
            if DBG: print("  d", d, "med", round(float(np.median(er)), 1), "p90", round(float(np.percentile(er, 90)), 1))
            if ring.any() and (np.median(er) > 8 or np.percentile(er, 90) > 30): continue   # khác cảnh / lệch nhiều → bỏ
            take = hole & (wm == 0) & (mx >= 0) & (mx < 1080) & (my >= 0) & (my < 1200)
            if take.sum() < 50: continue
            out[take] = wn[take]; hole &= ~take
        left = hole.sum() / total
        if hole.any():
            hm = cv2.dilate(hole.astype(np.uint8) * 255, np.ones((7, 7), np.uint8))
            lo = lama_fill(cv2.resize(out, (540, 600), interpolation=cv2.INTER_AREA),
                           cv2.resize(hm, (540, 600), interpolation=cv2.INTER_NEAREST), shadow=False)   # nửa độ phân giải: nhanh ~3 lần
            lu = cv2.resize(lo, (1080, 1200), interpolation=cv2.INTER_CUBIC); hb = hm > 0; out[hb] = lu[hb]
        # trộn mềm mép vùng vá
        al = cv2.GaussianBlur((m > 0).astype(np.float32), (0, 0), 3)[..., None]
        return np.clip(f * (1 - al) + out * al, 0, 255).astype(np.uint8), left

    DBG = len(sys.argv) > 3
    if len(sys.argv) > 2:
        outs = []
        for t in map(float, sys.argv[2].split(",")):
            j = int(round(t * 30)); r, left = fill(j); print(t, "còn LaMa", round(left, 2))
            outs.append(np.vstack([cv2.resize(frames[j], (432, 480)), cv2.resize(r, (432, 480))]))
        cv2.imwrite("cltest2.jpg", np.hstack(outs)); sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1200", "-r", "30",
                          "-i", "-", "-c:v", "libx264", "-crf", "12", "-preset", "medium", "-pix_fmt", "yuv420p", "clean.mp4"], stdin=subprocess.PIPE)
    t0 = time.time()
    for j in range(N):
        r, left = fill(j); p.stdin.write(r.tobytes())
        if j % 30 == 0: print(j, "/", N, round(time.time() - t0), "s  còn LaMa", round(left, 2), flush=True)
        if j > 40: gs[j - 40] = None; frames[j - 40] = None if j - 40 >= 0 else None
    p.stdin.close(); p.wait(); print("xong")
