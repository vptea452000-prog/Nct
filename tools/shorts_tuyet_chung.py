"""Video ngắn "Loài vật tuyệt chủng ở đất nước bạn": thay chữ tiếng Việt (kèm cờ), thêm tên kênh, dựng lại theo nhịp nhạc mới.
  python3 tools/shorts_tuyet_chung.py <video_gốc> <nhạc> <video_ra> [preview] [en]
  en = bản tiếng Anh giọng "thách thức, kéo bình luận" (nội dung giữ nguyên, câu chữ viết lại)"""
import sys, subprocess
import numpy as np, cv2, librosa
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from text_layout import wrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SRC, MUSIC, OUT = sys.argv[1:4]
PREVIEW = "preview" in sys.argv[4:]
EN = "en" in sys.argv[4:]
FPS = 30
F_T = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
F_EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
CHANNEL = "FACTHOATHACH1509"
OW, OH = 1080, 1920                     # khổ ra luôn là dọc 9:16 (Shorts)

# ---- chữ gốc: (giây bắt đầu, kết thúc trong video gốc, dải y cần xoá, có cờ không)
SRC_TEXT = [(0.0, 5.47, (640, 800), False), (1.10, 2.57, (840, 970), False), (3.47, 5.47, (850, 925), False),
            (5.47, 17.60, (725, 800), False), (7.27, 17.60, (864, 924), True),
            (17.60, 24.63, (680, 770), False), (19.67, 24.63, (890, 952), True),
            (24.63, 33.63, (683, 752), False), (27.50, 33.63, (880, 936), True),
            (33.63, 99.0, (688, 748), False), (35.80, 99.0, (852, 916), True)]

# ---- cảnh gốc
SHOTS = [(0.0, 3.0), (3.0, 5.47), (5.47, 7.63), (7.63, 9.73), (9.73, 17.6), (17.6, 18.53), (18.53, 19.53), (19.53, 20.6),
         (20.6, 24.63), (24.63, 27.63), (27.63, 28.33), (28.33, 30.63), (30.63, 33.63), (33.63, 36.63), (36.63, 39.63), (39.63, 42.6)]

y, sr = librosa.load(MUSIC, sr=22050, mono=True)
_, beats = librosa.beat.beat_track(y=y, sr=sr, units="time")
B = list(beats)
bar = lambda k: B[4 * k]
# dòng thời gian mới theo phách: (phách bắt đầu, số phách, cảnh)
PLAN = [(0, 4, 0), (4, 4, 1),                          # mở đầu: 2 ô nhịp
        (8, 4, 2), (12, 2, 3), (14, 6, 4),              # Hổ răng kiếm: 3 ô
        (20, 2, 5), (22, 2, 6), (24, 2, 7), (26, 6, 8),  # Chim Moa: 3 ô
        (32, 4, 9), (36, 1, 10), (37, 4, 11), (41, 3, 12),    # Voi: 3 ô
        (44, 4, 13), (48, 4, 14), (52, 4, 15)]           # Andrewsarchus: 3 ô
if EN:
    PLAN = [(0, 4, 0), (4, 4, 1),
            (8, 4, 2), (12, 4, 3), (16, 8, 4),                    # Smilodon: 4 ô
            (24, 2, 5), (26, 2, 6), (28, 2, 7), (30, 10, 8),      # Moa: 4 ô
            (40, 5, 9), (45, 1, 10), (46, 4, 11), (50, 6, 12),    # Palaeoloxodon: 4 ô
            (56, 5, 13), (61, 5, 14), (66, 8, 15)]                # Andrewsarchus 3,5 ô + câu hỏi kết
TL = [(0.0 if b == 0 else B[b], B[b + n], sh) for b, n, sh in PLAN]
END = B[74] if EN else B[56]; TAIL = 0.9; DUR = END + TAIL

YEL = (255, 216, 77)
if not EN:
    NEW_TEXT = [  # (bắt đầu, kết thúc, dòng, tâm y, cỡ, giãn dòng, emoji cuối dòng, mờ dần vào, màu)
        (B[0], B[8], ["Loài vật tuyệt chủng", "ở đất nước bạn"], 721, 62, 74, None, 0.35),
        (B[1], B[4], ["Quê bạn từng là nơi", "cực kỳ nguy hiểm"], 902, 50, 62, None, 0.25),
        (B[5], B[8], ["Bình luận quốc gia của bạn nhé"], 886, 50, 60, None, 0.25),
        (B[8], B[20], ["Hổ răng kiếm"], 762, 64, 70, None, 0.12),
        (B[10], B[20], ["Mỹ"], 894, 44, 50, "🇺🇸", 0.6),
        (B[20], B[32], ["Chim Moa"], 717, 64, 70, None, 0.12),
        (B[24], B[32], ["New Zealand"], 921, 44, 50, "🇳🇿", 0.6),
        (B[32], B[44], ["Voi Palaeoloxodon"], 714, 64, 70, None, 0.12),
        (B[36], B[44], ["Ấn Độ"], 908, 44, 50, "🇮🇳", 0.6),
        (B[44], DUR, ["Andrewsarchus"], 717, 64, 70, None, 0.12),
        (B[48], DUR, ["Mông Cổ"], 882, 44, 50, "🇲🇳", 0.6),
    ]
else:
    IT = "/usr/share/fonts/opentype/inter/Inter-SemiBoldItalic.otf"
    def animal(s0, s1, name, ny, country, cy, flag, fact, fy, comment, emo):
        return [(B[s0], B[s1], [name], ny, 64, 70, None, 0.12),
                (B[s0 + 2], B[s1], [country], cy, 44, 50, flag, 0.6),
                (B[s0 + 5], B[s1], [fact], fy, 40, 48, None, 0.3, YEL),
                (B[s0 + 9], B[s1], [comment], fy + 66, 38, 46, emo, 0.35, (255, 255, 255), IT)]
    NEW_TEXT = [
        (B[0], B[8], ["Bet you didn't know THIS", "lived in your country"], 721, 60, 74, "👀", 0.35),
        (B[1], B[4], ["Your backyard was", "a death zone"], 902, 50, 62, None, 0.25),
        (B[5], B[8], ["Find your country", "& drop it in the comments"], 902, 46, 58, "👇", 0.25),
        *animal(8, 24, "Smilodon", 762, "USA", 894, "🇺🇸", "Fangs as long as a kitchen knife", 960,
                "Honestly? I wouldn't last 5 seconds", "💀"),
        *animal(24, 40, "Moa", 717, "New Zealand", 921, "🇳🇿", "Taller than a basketball hoop", 985,
                "A bird looking DOWN at you... no thanks", "😳"),
        *animal(40, 56, "Palaeoloxodon", 714, "India", 908, "🇮🇳", "Bigger than any elephant alive", 972,
                "The coolest giant nobody talks about", "🐘"),
        *animal(56, 70, "Andrewsarchus", 717, "Mongolia", 882, "🇲🇳", "Its skull was nearly 3 feet long", 946,
                "Personally? This one gives me nightmares", "😨"),
        (B[70], DUR, ["Which one would you", "NOT want to meet?"], 760, 60, 72, "👇", 0.25),
        (B[71], DUR, ["Tell me in the comments"], 900, 44, 52, None, 0.3, YEL),
    ]


def src_time(t):
    for a, b, sh in TL:
        if a <= t < b or (sh == TL[-1][2] and t >= a):
            s0, s1 = SHOTS[sh]; span = s1 - s0; L = b - a
            return (s0 + (t - a) * span / L if L >= span * 0.95 else s0 + (t - a)), a, sh
    return SHOTS[-1][1] - 0.05, TL[-1][0], TL[-1][2]


STATIC = []                                                   # hình dạng từng dòng chữ gốc lúc hiện rõ nhất


def build_static(cap, sfps, NF, W):
    for a, e, (y0, y1), flag in SRC_TEXT:
        tref = min(e, 42.4) - 0.35
        cap.set(cv2.CAP_PROP_POS_FRAMES, min(NF - 1, int(tref * sfps))); ok, f = cap.read()
        b_, g_, r_ = [f[y0:y1, :, k].astype(np.int16) for k in range(3)]
        band = ((r_ > 195) & (g_ > 195) & (b_ > 195)).astype(np.uint8)
        n, lab, st, _ = cv2.connectedComponentsWithStats(band)
        keep = np.zeros_like(band); xs = []
        for k in range(1, n):
            x, yy, w, h, area = st[k]
            if area >= 3 and h < 90:
                keep[lab == k] = 1
                if h >= 24 and w <= 52:                       # nét chữ — sọc/dải trắng của cờ thấp hoặc rộng nên bị loại
                    xs.append((x, x + w))
        m = np.zeros((f.shape[0], W), np.uint8); m[y0:y1] = keep
        if flag and xs:
            x1 = max(e_ for _, e_ in xs)
            m[y0:y1, x1 + 4:min(W, x1 + 112)] = 1                 # cờ rộng ~70 px, cách chữ ~18 px
        STATIC.append(cv2.dilate(m * 255, np.ones((15, 15), np.uint8)))


def mask_for(f, ts):
    m = np.zeros(f.shape[:2], np.uint8)
    for (a, e, _, flag), sm in zip(SRC_TEXT, STATIC):
        pre = 3.2 if flag else 0.7                        # chữ gốc hiện mờ dần trước mốc dò được
        if a - pre <= ts < e + 0.05:
            m |= sm
    return m


_emo = {}
def emoji(ch, h):
    if (ch, h) not in _emo:
        f = ImageFont.truetype(F_EMO, 109)
        im = Image.new("RGBA", (160, 140), (0, 0, 0, 0)); ImageDraw.Draw(im).text((10, 10), ch, font=f, embedded_color=True)
        im = im.crop(im.getbbox()); im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
        _emo[(ch, h)] = im
    return _emo[(ch, h)]


def draw_block(img, lines, cy, size, lh, flag, alpha, color=(255, 255, 255), font=None):
    fnt = ImageFont.truetype(font or F_T, size); W = img.width
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay); ds = ImageDraw.Draw(sh)
    n0 = len(lines)
    lines = wrap(lines, fnt, W, (emoji(flag, int(size * 0.95)).width + 14) if flag else 0)   # chừa lề hai bên, dài thì xuống dòng
    y0 = cy - lh * n0 / 2 + lh / 2                       # giữ dòng đầu tại chỗ, dòng tách thêm đi xuống dưới
    for i, l in enumerate(lines):
        y = y0 + i * lh
        tw = fnt.getlength(l); fw = 0
        last = i == len(lines) - 1
        if flag and last:
            fe = emoji(flag, int(size * 0.95)); fw = fe.width + 14
        x = W / 2 - (tw + fw) / 2
        ds.text((x + 2, y + 3), l, font=fnt, fill=(0, 0, 0, 200), anchor="lm", stroke_width=3, stroke_fill=(0, 0, 0, 160))
        d.text((x, y), l, font=fnt, fill=color + (255,), anchor="lm")
        if flag and last:
            lay.alpha_composite(fe, (int(x + tw + 14), int(y - fe.height / 2)))
    sh = sh.filter(ImageFilter.GaussianBlur(4))
    for L in (sh, lay):
        if alpha < 0.999:
            L.putalpha(L.getchannel("A").point(lambda v: int(v * alpha)))
        img.alpha_composite(L)


def channel_layer(W, H, y=None):
    fnt = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf", 40)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    l, t, r, b = fnt.getbbox(CHANNEL); tw = r - l
    tmp = Image.new("L", (tw + 20, b - t + 20), 0); ImageDraw.Draw(tmp).text((10 - l, 10 - t), CHANNEL, font=fnt, fill=255)
    tmp = tmp.resize((int(tmp.width * 0.82), tmp.height), Image.LANCZOS)
    lay.paste(Image.new("RGBA", tmp.size, (235, 235, 235, 255)), (int(W / 2 - tmp.width / 2), int(y if y is not None else H * 0.895)), tmp.point(lambda v: int(v * 0.32)))
    return lay


def ease(q):
    q = min(1.0, max(0.0, q)); return q * q * (3 - 2 * q)


def render_frame(cur, cur_i, sfps, t, seg_a, sh, W, H, CH):
    fr = cv2.inpaint(cur, mask_for(cur, cur_i / sfps), 7, cv2.INPAINT_TELEA)
    z = 1.0 + 0.03 * (1 - ease((t - seg_a) / 0.3))                 # nhịp phóng nhẹ ở mỗi lần cắt
    if z > 1.0005:
        fr = cv2.warpAffine(fr, cv2.getRotationMatrix2D((W / 2, H / 2), 0, z), (W, H), borderMode=cv2.BORDER_REFLECT)
    # đặt khung gốc vào khổ 9:16: phủ ngang, trên/dưới là nền mờ phóng từ chính cảnh
    k = OW / W; nh = int(round(H * k)); oy = (OH - nh) // 2
    if (W, H) != (OW, OH):
        kb = max(OW / W, OH / H)
        bg = cv2.resize(fr, (int(W * kb) + 1, int(H * kb) + 1), interpolation=cv2.INTER_AREA)
        bx, by = (bg.shape[1] - OW) // 2, (bg.shape[0] - OH) // 2
        bg = cv2.GaussianBlur(bg[by:by + OH, bx:bx + OW], (0, 0), 28) * 0.5
        canvas = bg.astype(np.uint8)
        canvas[oy:oy + nh] = cv2.resize(fr, (OW, nh), interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
        fr = canvas
    img = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).convert("RGBA")
    img.alpha_composite(CH)
    for item in NEW_TEXT:
        a0, a1, lines, cy, size, lh, flag, fin = item[:8]
        color = item[8] if len(item) > 8 else (255, 255, 255)
        font = item[9] if len(item) > 9 else None
        if a0 <= t < a1:
            al = ease((t - a0) / fin) * (1 - ease((t - (a1 - 0.12)) / 0.12) if a1 < DUR else 1)
            draw_block(img, lines, oy + cy * k, size, lh, flag, al, color, font)
    out = np.asarray(img.convert("RGB")).astype(np.float32)
    if t > END:
        out *= max(0.0, 1 - (t - END) / TAIL)
    return cv2.cvtColor(out.astype(np.uint8), cv2.COLOR_RGB2BGR)


def main():
    cap = cv2.VideoCapture(SRC); sfps = cap.get(cv2.CAP_PROP_FPS); NF = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    W = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); H = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    CH = channel_layer(OW, OH, (OH - H * OW / W) / 2 + H * OW / W * 0.895)
    build_static(cap, sfps, NF, W); cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
    n_out = int(DUR * FPS); plan = [src_time(i / FPS) for i in range(n_out)]
    if PREVIEW:
        ts_ = [B[i] + 0.5 for i in (2, 6, 11, 14, 19, 33, 38, 49, 54, 63, 67, 72)]
        tiles = []
        for t in ts_:
            s, a, sh = src_time(t); cap.set(cv2.CAP_PROP_POS_FRAMES, min(NF - 1, int(round(s * sfps)))); ok, f = cap.read()
            tiles.append(cv2.resize(render_frame(f, int(round(s * sfps)), sfps, t, a, sh, W, H, CH), (270, 480)))
        rows = [np.hstack(tiles[i:i + 6]) for i in (0, 6)]
        cv2.imwrite(OUT, np.vstack(rows)); print("END", END); return
    wav = OUT.rsplit(".", 1)[0] + "_nhac.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", MUSIC, "-t", f"{DUR:.3f}", "-af", f"afade=t=out:st={END:.3f}:d={TAIL}", "-ar", "48000", wav], check=True)
    pr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                           "-i", wav, "-c:v", "libx264", "-crf", "19", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                           "-shortest", OUT], stdin=subprocess.PIPE)
    cur_i, cur, last = -1, None, None
    for i, (ts, seg_a, sh) in enumerate(plan):
        want = min(int(round(ts * sfps)), NF - 1)
        while cur_i < want:
            ok, f = cap.read()
            if not ok:
                break
            cur_i += 1; cur = f
        pr.stdin.write(render_frame(cur, cur_i, sfps, i / FPS, seg_a, sh, W, H, CH).tobytes())
    pr.stdin.close(); pr.wait(); print(f"xong {OUT} · {DUR:.2f}s")


if __name__ == "__main__":
    main()
