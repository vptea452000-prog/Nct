"""RayquazaMG #7 (Ash vs mọi huyền thoại) — kiểu chuẩn của kênh: truyện tranh màu rõ như phim gốc, chấm bi ở mảng tối, nét viền đen;
hình đủ bề ngang ở giữa (1080x907), trên dưới cảnh mờ; máy quay CAM="frame" (mỗi cảnh một khung đứng yên).
Video gốc đã có nhạc + lyrics + thoại → tiếng chỉ còn GIỌNG THOẠI (tách bằng UVR-MDX-NET-Voc_FT), lyrics cũ đã xóa,
lời thoại viết lại kiểu kênh ở dải trên; đúng tốc độ thật, 30 khung/giây, giữ nguyên mạch phim (không cắt đứt câu thoại).
  python3 tools/manga_video.py shorts/comic_se_ash_legends.py [preview]"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE7_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se7")
BASE = f"{ROOT}/shorts/se_ash_legends.py"
SRC = f"{SP}/clean.mp4"                  # video gốc đã xóa lyrics + logo (30 khung/giây)
MUSIC = f"{SP}/voc.flac"                 # CHỈ giọng thoại (đã tách bỏ nhạc) — chủ kênh tự ghép nhạc
OUT = f"{SP}/se7_ash_legends.mp4"
T0 = 0.0
TAIL = 0.6
T1 = 45.9 + TAIL
MARGIN = 0
PANEL_CY = 960
BG = "blur"
ESRGAN = True
ESRGAN_FULL = False                 # làm nét nửa độ phân giải (nhanh gấp ~2, chủ kênh chọn cho #7)
SHARPEN = 0.6                       # làm sắc nhẹ sau khi tô
STYLE = "cel"
FULL = False
CHANNEL = "@RayquazaMG"
WHITE, RED, YEL, CYAN, GRN, PUR = (250, 250, 250), (235, 40, 40), (255, 214, 60), (110, 225, 255), (90, 235, 130), (200, 120, 255)
H1, H2 = 150, 280


def L(a, b, l1, c1=WHITE, l2=None, c2=WHITE, s1=120, s2=104, d=0.25):
    """Một câu thoại = 1–2 dòng chữ Bangers ở dải trên; dòng 2 hiện trễ d giây (như chữ chạy theo lời nói)."""
    g = [{"from": a, "to": b, "top": H1, "items": [{"text": l1, "size": s1, "color": c1}]}]
    if l2: g.append({"from": round(a + d, 2), "to": b, "top": H2, "items": [{"text": l2, "size": s2, "color": c2}]})
    return g


# thời gian = lúc nhân vật bắt đầu nói (nhận dạng giọng) → hết câu / câu kế tiếp; *lời dẫn* màu vàng
TEXT = (L(0.00, 0.95, "LUGIA!", CYAN, s1=130)
        + L(1.00, 5.00, "HOOPA CALLS", PUR, "SOMETHING STRONG TO HELP!", WHITE, s2=88, d=0.9)
        + L(5.10, 6.85, "WE'VE GOTTA", WHITE, "GO NOW!", RED, d=1.0)
        + L(6.90, 8.70, "YOU CAN DO IT", WHITE, "LUGIA!", CYAN, d=1.05)
        + L(8.80, 10.30, "HEY,", WHITE, "I'LL GO WITH YOU!", WHITE, d=0.4)
        + L(10.40, 11.70, "ASH IS", YEL, "IN TROUBLE...", RED, d=0.2)
        + L(11.75, 13.65, "THANKS A LOT", WHITE, "LUGIA!", CYAN, d=1.05)
        + L(13.70, 15.15, "WE'VE GOTTA", WHITE, "FIGHT, TOO!", RED, d=0.55)
        + L(15.20, 17.05, "HOOPA", PUR, "FIGHT WITH YOU!", WHITE, d=0.6)
        + L(17.10, 19.40, "ALAA...", PUR, "HOOPA RING!", PUR, d=0.85)
        + L(19.45, 20.95, "WE NEED", WHITE, "YOUR POWER!", GRN, d=0.75)
        + L(21.00, 21.72, "LET'S GO!", RED, s1=130)
        + L(21.78, 24.40, "USE", WHITE, "DRAGON PULSE!", CYAN, d=0.4)
        + L(24.50, 27.40, "HERE", YEL, "THEY ARE...", YEL)
        + L(27.45, 29.85, "LEGENDARY", RED, "POKEMON!", YEL, d=1.5)
        + L(29.88, 32.15, "BARAZ!", YEL, "YOU GOTTA HURRY!", WHITE, d=1.05)
        + L(32.20, 34.50, "RAYQUAZA!", GRN, "USE TWISTER!", WHITE, d=1.2)
        + L(34.58, 36.28, "LATIAS!", RED, "LATIOS!", CYAN, d=1.15)
        + L(36.30, 36.85, "PSYCHIC!", PUR, s1=130)
        + L(36.88, 38.08, "OKAY,", WHITE, "THAT'S IT!", RED, d=0.5)
        + L(38.12, 40.45, "PIKA!", YEL, "VERY GOOD!", WHITE, d=0.95)
        + L(40.75, 43.40, "ASH PROTECTED", YEL, "EVERYONE", WHITE)
        + L(43.45, None, "ASH VS EVERY LEGEND", RED, "WHO WAS THE MVP?", YEL, s1=104, s2=100, d=0.4))
PREVIEW = [0.5, 2.5, 6.0, 7.5, 9.5, 11.0, 12.5, 14.5, 16.0, 18.0, 20.0, 22.5, 25.5, 28.0, 30.5, 33.0, 35.0, 37.5, 39.0, 41.0,
           42.5, 44.0, 45.3, 45.8]
CAM = "frame"                       # mỗi cảnh một khung máy đứng yên (cảnh như gốc xen cảnh quay gần), không zoom trong cảnh
FRAMING = [(0.0, "wide")]                # giữ nguyên mạch phim gốc (thoại liền), khung như gốc
REUSE_TH = 0.3
STYLE_OPTS = {"flat": "comic", "ink_thick": 7, "edge_w": 4, "edge_min": 200, "ink_min": 70,
              "dot_subject": ("isnet-anime", "u2netp"), "ink_min_subj": 45,   # nhân vật: không chấm bi, giữ đủ viền
              "auto_exp": 0.40, "exp_max": 2.0, "chroma_up": 0.15,
              "comic_opts": {"gamma": 0.9, "poster": 0.0, "smooth": 1, "sigma": 25,
                             "sat": 1.12, "paper": 0, "offset": 0,
                             "dot": 8, "dot_k": 0.5, "dot_lo": 0.0, "dot_hi": 0.42, "dot_keep": True, "dot_soft": 0.6,
                             "dot_L": 0.45, "dot_ramp": 0.3}}
