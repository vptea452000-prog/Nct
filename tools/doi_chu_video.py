"""Thay chữ tiếng Anh trên video ngắn bằng chữ tiếng Việt cùng vị trí, cùng kiểu (xoá chữ cũ bằng inpaint từng khung, vẽ chữ mới).
  python3 tools/doi_chu_video.py <video_vào> <video_ra>
Danh sách chữ và thời điểm đã dò cho video "Before Dinosaurs Ruled Earth" (1080x1920)."""
import sys, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from text_layout import wrap

SRC, OUT = sys.argv[1:3]
F_WHITE = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
F_RED = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
RED = (255, 77, 77)
WATERMARK = "FACTHOATHACH1509"          # tên kênh thay cho logo cũ (đã được chủ kênh gốc đồng ý)
WM_BOX = (350, 1500, 730, 1600)          # vùng logo cũ (x0, y0, x1, y1)

WHITE_TEXT = (0.0, 11.40, ["Ai cũng nghĩ khủng long", "là những sinh vật đáng sợ nhất", "từng sống trên Trái Đất..."])
RED_TEXT = [  # (bắt đầu, kết thúc, các dòng, tâm y, viết hoa)
    (1.90, 3.77, ["NHƯNG TRƯỚC KHỦNG LONG", "LÀ LOÀI GÌ?"], 1196),
    (3.77, 5.70, ["MỘT THỨ CÒN KỲ DỊ", "HƠN NHIỀU..."], 1196),
    (5.70, 7.63, ["CÓ LOÀI TRÔNG", "NHƯ QUÁI VẬT..."], 1196),
    (7.63, 9.43, ["VÀ CHÚNG THỐNG TRỊ TRÁI ĐẤT", "HÀNG TRIỆU NĂM..."], 1196),
    (9.43, 11.40, ["Thời kỳ đó là..."], 1199),
    (11.40, 99.0, ["KỶ PERMI..."], 960),
]


def text_mask(f, t):
    b, g, r = [f[..., k].astype(np.int16) for k in range(3)]
    m = np.zeros(f.shape[:2], np.uint8); wm = np.zeros_like(m)
    if t < WHITE_TEXT[1]:
        w = ((r > 185) & (g > 185) & (b > 185)).astype(np.uint8)
        wm[860:1060, 120:960] = w[860:1060, 120:960]   # chữ trắng: giữ cả dấu chấm nhỏ
    red = ((r > 150) & (g < 130) & (b < 130) & (r - g > 70)).astype(np.uint8)
    if t < 11.40:
        m[1120:1280, 120:960] |= red[1120:1280, 120:960]
    else:
        m[915:1005, 200:900] |= red[915:1005, 200:900]
    # bỏ đốm nhỏ (vảy, tia lửa trên nền), chỉ giữ nét chữ; nới 6 px để lấy cả bóng đổ của chữ cũ
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    keep = np.zeros_like(m)
    for k in range(1, n):
        if st[k, cv2.CC_STAT_AREA] >= 40:
            keep[lab == k] = 1
    keep |= wm
    return cv2.dilate(keep * 255, np.ones((13, 13), np.uint8))


def draw_lines(img, lines, cy, font, size, fill, stroke=0, line_h=None, shadow=True):
    fnt = ImageFont.truetype(font, size); line_h = line_h or int(size * 1.08)
    W = img.width; lines = wrap(lines, fnt, W)          # chừa lề hai bên, dài thì xuống dòng
    y0 = cy - line_h * len(lines) / 2
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i, l in enumerate(lines):
        y = y0 + i * line_h + line_h / 2
        d.text((W / 2, y), l, font=fnt, fill=(0, 0, 0, 200), anchor="mm", stroke_width=stroke + 3, stroke_fill=(0, 0, 0, 200))
    if shadow:
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(4)))
    d2 = ImageDraw.Draw(img)
    for i, l in enumerate(lines):
        y = y0 + i * line_h + line_h / 2
        d2.text((W / 2, y), l, font=fnt, fill=fill, anchor="mm", stroke_width=stroke, stroke_fill=(25, 10, 10))


def watermark_mask(path):
    """Logo mờ cố định: điểm sáng hơn lân cận ở phần lớn các khung."""
    x0, y0, x1, y1 = WM_BOX; cap = cv2.VideoCapture(path); acc = []; i = 0
    while True:
        ok, f = cap.read()
        if not ok:
            break
        if i % 3 == 0:
            a = cv2.cvtColor(f[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY).astype(np.float32)
            acc.append(a - cv2.GaussianBlur(a, (0, 0), 6) > 6)
        i += 1
    m = (np.mean(acc, 0) > 0.6).astype(np.uint8) * 255
    full = np.zeros((int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)), int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))), np.uint8)
    full[y0:y1, x0:x1] = cv2.dilate(m, np.ones((7, 7), np.uint8))
    ys, xs = np.nonzero(m)
    return full, (xs.min() + x0, ys.min() + y0, xs.max() + x0, ys.max() + y0)


def wm_layer(W, H, bbox):
    """Chữ tên kênh kiểu logo cũ: in hoa đậm, hẹp ngang, trắng mờ ~30%, cùng chiều cao và tâm."""
    x0, y0, x1, y1 = bbox; h = y1 - y0 + 1; cx = (x0 + x1) / 2; cy = (y0 + y1) / 2
    fnt = ImageFont.truetype(F_RED, 120)
    l, t, r, b = fnt.getbbox(WATERMARK)
    im = Image.new("L", (r - l + 10, b - t + 10), 0); ImageDraw.Draw(im).text((5 - l, 5 - t), WATERMARK, font=fnt, fill=255)
    tw = int(im.width * h / im.height * 0.78)                  # nén ngang cho giống chữ hẹp
    tw = min(tw, int((x1 - x0) * 1.15)); im = im.resize((tw, h), Image.LANCZOS)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    a = im.point(lambda v: int(v * 0.30))
    lay.paste(Image.new("RGBA", im.size, (235, 235, 235, 255)), (int(cx - tw / 2), int(cy - h / 2)), a)
    return lay


def main():
    cap = cv2.VideoCapture(SRC); fps = cap.get(cv2.CAP_PROP_FPS)
    WMM, wb = watermark_mask(SRC)
    W = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); H = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    pr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                           "-i", SRC, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "18", "-preset", "slow", "-pix_fmt", "yuv420p",
                           "-c:a", "copy", "-shortest", OUT], stdin=subprocess.PIPE)
    WML = wm_layer(W, H, wb)
    i = 0
    while True:
        ok, f = cap.read()
        if not ok:
            break
        t = i / fps
        m = text_mask(f, t) | WMM
        f = cv2.inpaint(f, m, 7, cv2.INPAINT_TELEA)
        img = Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB)).convert("RGBA")
        img.alpha_composite(WML)
        if t < WHITE_TEXT[1]:
            draw_lines(img, WHITE_TEXT[2], 958, F_WHITE, 52, (255, 255, 255), line_h=56)
        for a, b, lines, cy in RED_TEXT:
            if a <= t < b:
                draw_lines(img, lines, cy, F_RED, 44 if cy > 1100 else 50, RED, stroke=2, line_h=50)
        pr.stdin.write(cv2.cvtColor(np.asarray(img.convert("RGB")), cv2.COLOR_RGB2BGR).tobytes())
        i += 1
    pr.stdin.close(); pr.wait(); print("xong", OUT)


if __name__ == "__main__":
    main()
