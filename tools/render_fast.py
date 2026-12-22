"""Dựng trọn gói một Short RayquazaMG bằng nhiều tiến trình song song (máy 4 lõi: nhanh hơn ~1,5 lần so với 1 tiến trình 4 luồng):
  python3 tools/render_fast.py shorts/vivid_<tên>.py preview   → <OUT>_preview.jpg
  python3 tools/render_fast.py shorts/vivid_<tên>.py           → <OUT> (30 fps) → <OUT>_60fps.mp4 (RIFE, nhẹ) → in kết quả kiểm tra
Chạy lại cùng lệnh nếu bị ngắt: đoạn nào xong rồi thì bỏ qua."""
import glob, os, runpy, subprocess, sys
import cv2, numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = f"{ROOT}/tools"
K = int(os.environ.get("JOBS", os.cpu_count() or 4))
CFG = sys.argv[1]; C = runpy.run_path(CFG); B = runpy.run_path(C["BASE"]); OUT = C["OUT"]
ENV = dict(os.environ, OMP_NUM_THREADS=str(max(1, (os.cpu_count() or 4) // K)))


def pool(jobs, k=K):
    """jobs = [(lệnh, env thêm, file log)]; chạy tối đa k tiến trình cùng lúc, lỗi thì dừng."""
    run, todo = [], list(jobs)
    while todo or run:
        while todo and len(run) < k:
            cmd, ev, log = todo.pop(0); run.append((subprocess.Popen(cmd, env={**ENV, **ev}, stdout=open(log, "w"), stderr=subprocess.STDOUT), log))
        run[0][0].poll() if run else None
        for p, log in list(run):
            try: p.wait(timeout=1)
            except subprocess.TimeoutExpired: continue
            run.remove((p, log))
            if p.returncode:
                for q, _ in run: q.terminate()
                raise SystemExit(f"LỖI {log}:\n" + open(log).read()[-1500:])


def scan(path, size=(90, 160)):
    cap = cv2.VideoCapture(path); H, G = [], []
    while True:
        ok, f = cap.read()
        if not ok: break
        s = cv2.resize(f, size); h = cv2.calcHist([s], [0, 1, 2], None, [8, 8, 8], [0, 256] * 3).flatten(); H.append(h / h.sum())
        G.append(cv2.cvtColor(s, cv2.COLOR_BGR2GRAY).astype(np.float32))
    H = np.array(H); G = np.array(G)
    return H, 0.5 * np.abs(H[1:] - H[:-1]).sum(1), np.abs(G[1:] - G[:-1]).mean((1, 2))


mv = [sys.executable, f"{T}/manga_video.py", CFG]
base = OUT[:-4]
if "preview" in sys.argv:
    pool([(mv + ["preview"], {"SHARD": f"{i}/{K}"}, f"{base}_pv{i}.log") for i in range(K)])
    fs = sorted(glob.glob(f"{base}_pv*.png")); tiles = [cv2.imread(f) for f in fs]
    while len(tiles) % 10: tiles.append(np.zeros_like(tiles[0]))
    cv2.imwrite(f"{base}_preview.jpg", np.vstack([np.hstack(tiles[k:k + 10]) for k in range(0, len(tiles), 10)]))
    [os.remove(f) for f in fs]; print("preview:", f"{base}_preview.jpg"); sys.exit()

if not os.path.exists(OUT):
    pool([(mv, {"SHARD": f"{i}/{K}"}, f"{base}_r{i}.log") for i in range(K)])
    subprocess.run(mv, check=True, stdout=subprocess.DEVNULL)      # mọi đoạn đã có → chỉ ghép
print("ra 30 fps:", OUT, flush=True)

# điểm cắt: ranh giới cảnh của mình + chuyển cảnh có sẵn trong phim (đo trên bản dựng) → không nội suy qua đó
H, dh, dg = scan(OUT); n = len(H); fps = 30
mine = [int(np.ceil(c[0] * fps - 1e-6)) for c in B["CUTS"][1:]]
cuts = sorted(set(mine) | {i + 1 for i in range(n - 1) if dh[i] > 0.6})
txt = [int(np.ceil(g["from"] * fps - 1e-6)) for g in C["TEXT"] if g["from"] > 0]     # chữ hiện/đổi: hiện dứt khoát, không mờ chồng
at = ",".join(f"{c / fps:.4f}" for c in sorted(set(cuts) | set(txt)))
# chia đoạn nội suy tại điểm cắt, ~4 s mỗi đoạn
seg, last = [0], 0
for c in cuts:
    if c - last >= 4 * fps and n - c > 2 * fps: seg.append(c); last = c
seg.append(n)
PH = int(round(1080 * (B["CROP"][3] - B["CROP"][1]) / (B["CROP"][2] - B["CROP"][0]))); PY = int(C["PANEL_CY"] - PH / 2)
jobs, parts = [], []
os.makedirs(f"{base}_s", exist_ok=True)
for a, b in zip(seg, seg[1:]):
    pf = f"{base}_s/{a:05d}_{b:05d}.mp4"; parts.append((pf, b - a))
    ok = os.path.exists(pf + ".ok")
    if not ok:
        jobs.append((["bash", "-c", f'"{sys.executable}" "{T}/smooth_fps.py" "{OUT}" "{pf}" --start {a / fps:.5f} --end {b / fps:.5f} --crf 22 --maxrate 8M '
                      f'--cut 45 --hcut 0.45 --band {max(0, PY - 2)}:{min(1920, PY + PH + 2)} --cut-at {at} && touch "{pf}.ok"'], {}, pf + ".log"))
pool(jobs)
# ghép luồng H.264 thô rồi đóng gói lại → không nén lại, không rơi khung
raw = f"{base}_s/all.h264"
with open(raw, "wb") as w:
    for pf, _ in parts:
        w.write(subprocess.run(["ffmpeg", "-v", "error", "-i", pf, "-c", "copy", "-bsf:v", "h264_mp4toannexb", "-f", "h264", "-"], capture_output=True, check=True).stdout)
OUT60 = f"{base}_60fps.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-r", "60", "-i", raw, "-c", "copy", "-movflags", "+faststart", OUT60], check=True)
os.remove(raw)
H, dh, dg = scan(OUT60)
st = [i for i in range(1, len(H) - 1) if dh[i - 1] > 0.6 and dh[i] > 0.6 and 0.5 * np.abs(H[i - 1] - H[i + 1]).sum() < 0.3]
assert len(H) == 2 * n, f"thiếu khung: {len(H)} / {2 * n}"
print(f"XONG {OUT60}: {len(H)} khung, {len(H) / 60:.2f} s, {os.path.getsize(OUT60) / 1e6:.0f} MB, khung lặp {(dg < 0.4).mean():.1%}, khung lạc {[(i, round(i / 60, 2)) for i in st]}")
