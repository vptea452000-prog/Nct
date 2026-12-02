"""Dựng lại video ngắn khủng long theo nhịp một bản nhạc mới (bỏ nhạc và nhịp cũ).
- Cảnh lấy từ video gốc (đã xoá chữ tiếng Anh, thay logo), giữ thứ tự, co giãn cho khớp ô nhịp.
- Chữ tiếng Việt đổi đúng đầu ô nhịp; đoạn kỷ Permi chuyển cảnh theo từng phách, có nhịp phóng nhẹ.
  python3 tools/edit_theo_nhac.py <video_gốc> <nhạc> <video_ra>"""
import sys, subprocess, importlib.util
import numpy as np, cv2, librosa
from PIL import Image

SRC, MUSIC, OUT = sys.argv[1:4]
sys.argv = [sys.argv[0], SRC, OUT]
spec = importlib.util.spec_from_file_location("dcv", __file__.replace("edit_theo_nhac.py", "doi_chu_video.py"))
D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)

FPS = 30
y, sr = librosa.load(MUSIC, sr=22050, mono=True)
_, beats = librosa.beat.beat_track(y=y, sr=sr, units="time")
B = list(beats)
bar = lambda k: B[4 * k]

# cảnh gốc (giây trong video gốc) — tách theo điểm cắt đã dò
SHOTS = [(0.0, 1.9), (1.9, 3.77), (3.77, 5.7), (5.7, 7.63), (7.63, 9.43), (9.43, 11.4),
         (11.4, 13.0), (13.0, 13.97), (13.97, 14.93), (14.93, 15.8), (15.8, 16.8), (16.8, 17.43), (17.43, 18.38)]
# dòng thời gian mới: (bắt đầu, kết thúc, cảnh) — 6 cảnh đầu mỗi cảnh 1 ô nhịp; đoạn Permi theo phách
TL = [(0.0, bar(1), 0), (bar(1), bar(2), 1), (bar(2), bar(3), 2), (bar(3), bar(4), 3), (bar(4), bar(5), 4), (bar(5), bar(6), 5)]
b0 = 4 * 6
perm = [(6, 2), (7, 1), (8, 1), (9, 1), (10, 1), (11, 1), (12, 2)]
k = b0
for sh, n in perm:
    TL.append((B[k], B[k + n], sh)); k += n
END = B[k]; TAIL = 0.8; DUR = END + TAIL

WHITE = (B[0], bar(6), D.WHITE_TEXT[2])
REDS = [(bar(1), bar(2), D.RED_TEXT[0][2], 1196), (bar(2), bar(3), D.RED_TEXT[1][2], 1196), (bar(3), bar(4), D.RED_TEXT[2][2], 1196),
        (bar(4), bar(5), D.RED_TEXT[3][2], 1196), (bar(5), bar(6), D.RED_TEXT[4][2], 1199), (bar(6), DUR, D.RED_TEXT[5][2], 960)]


def src_time(t):
    for a, b, sh in TL:
        if a <= t < b or (sh == TL[-1][2] and t >= a):
            s0, s1 = SHOTS[sh]
            span = s1 - s0; L = b - a
            if L >= span * 0.95:                      # ô dài hơn cảnh: quay chậm cho vừa
                return s0 + (t - a) * span / L, a, sh
            return s0 + (t - a), a, sh                # ô ngắn: lấy phần đầu cảnh, tốc độ thật
    return SHOTS[-1][1] - 0.04, TL[-1][0], TL[-1][2]


def pop(t, a, dur=0.18):
    q = min(1.0, max(0.0, (t - a) / dur)); return q * q * (3 - 2 * q)


def main():
    n_out = int(DUR * FPS)
    plan = [src_time(i / FPS) for i in range(n_out)]
    cap = cv2.VideoCapture(SRC); sfps = cap.get(cv2.CAP_PROP_FPS)
    W = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); H = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    WMM, wb = D.watermark_mask(SRC); WML = D.wm_layer(W, H, wb)
    wav = OUT.rsplit(".", 1)[0] + "_nhac.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", MUSIC, "-t", f"{DUR:.3f}", "-af", f"afade=t=out:st={END:.3f}:d={TAIL}", "-ar", "48000", wav], check=True)
    pr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", wav, "-c:v", "libx264", "-crf", "18", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                           "-shortest", OUT], stdin=subprocess.PIPE)
    cur_i, cur = -1, None; clean_cache = {}
    for i, (ts, seg_a, sh) in enumerate(plan):
        t = i / FPS
        want = min(int(round(ts * sfps)), int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) - 1)
        while cur_i < want:
            ok, f = cap.read()
            if not ok:
                break
            cur_i += 1; cur = f
        if cur_i not in clean_cache:
            clean_cache.clear()
            m = D.text_mask(cur, cur_i / sfps) | WMM
            clean_cache[cur_i] = cv2.inpaint(cur, m, 7, cv2.INPAINT_TELEA)
        fr = clean_cache[cur_i]
        # nhịp phóng nhẹ ở mỗi lần cắt cảnh (đoạn Permi) và đầu mỗi ô nhịp
        z = 1.0 + 0.045 * (1 - pop(t, seg_a, 0.28)) if sh >= 6 else 1.0 + 0.02 * (1 - pop(t, seg_a, 0.35))
        if z > 1.0005:
            M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, z); fr = cv2.warpAffine(fr, M, (W, H), borderMode=cv2.BORDER_REFLECT)
        img = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).convert("RGBA")
        img.alpha_composite(WML)
        if WHITE[0] <= t < WHITE[1]:
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
            D.draw_lines(lay, WHITE[2], 958, D.F_WHITE, 52, (255, 255, 255), line_h=56)
            a = pop(t, WHITE[0], 0.4) * (1 - pop(t, WHITE[1] - 0.15, 0.15))
            lay.putalpha(lay.getchannel("A").point(lambda v: int(v * a)))
            img.alpha_composite(lay)
        for a0, a1, lines, cy in REDS:
            if a0 <= t < a1:
                q = pop(t, a0, 0.16)
                lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
                D.draw_lines(lay, lines, cy, D.F_RED, 44 if cy > 1100 else 50, D.RED, stroke=2, line_h=50)
                s_ = 1.18 - 0.18 * q                    # chữ bật vào đúng phách
                if abs(s_ - 1) > 1e-3:
                    lay = lay.resize((int(W * s_), int(H * s_)), Image.BICUBIC)
                    ox, oy = (lay.width - W) // 2, int(cy * s_ - cy)
                    lay = lay.crop((ox, oy, ox + W, oy + H))
                lay.putalpha(lay.getchannel("A").point(lambda v: int(v * q)))
                img.alpha_composite(lay)
        out = np.asarray(img.convert("RGB")).astype(np.float32)
        if t > END:
            out *= max(0.0, 1 - (t - END) / TAIL)
        pr.stdin.write(cv2.cvtColor(out.astype(np.uint8), cv2.COLOR_RGB2BGR).tobytes())
    pr.stdin.close(); pr.wait()
    print(f"xong {OUT} · dài {DUR:.2f}s · nhịp {60 / np.median(np.diff(B)):.1f} BPM")


if __name__ == "__main__":
    main()
