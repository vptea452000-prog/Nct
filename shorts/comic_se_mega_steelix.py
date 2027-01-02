"""RayquazaMG #9 (Mega Steelix vs Turtonator) — kiểu chuẩn của kênh: truyện tranh màu rõ như phim gốc, chấm bi ở mảng tối,
nét viền đen; hình đủ bề ngang ở giữa, trên dưới cảnh mờ; CAM="frame" với khung máy KHÁC NHAU theo từng phân cảnh
và tốc độ lệch nhẹ từng cảnh (xem SCENES trong se_mega_steelix.py). Video câm — chủ kênh tự ghép nhạc.
  python3 tools/manga_video.py shorts/comic_se_mega_steelix.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE9_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se9")
BASE = f"{ROOT}/shorts/se_mega_steelix.py"
_B = runpy.run_path(BASE)
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se9_mega_steelix.mp4"
T0 = 0.0
TAIL = 0.6
T1 = _B["END"] + TAIL
MARGIN = 0
PANEL_CY = 1010                     # nguồn 4:5 → hình cao 1350, hạ xuống để dải chữ trên đủ chỗ
BG = "blur"
ESRGAN = True
ESRGAN_FULL = False                 # nửa độ phân giải (chủ kênh chọn từ #7: nhanh gấp ~2)
SHARPEN = 0.6
STYLE = "cel"
FULL = False
CHANNEL = "@RayquazaMG"
WHITE, RED, YEL, CYAN, GRN, PUR = (250, 250, 250), (235, 40, 40), (255, 214, 60), (110, 225, 255), (90, 235, 130), (200, 120, 255)
H1, H2 = 118, 228
S = [c[0] for c in _B["CUTS"]] + [_B["END"]]   # giây bắt đầu từng phân cảnh trên video ra


def L(a, b, l1, c1=WHITE, l2=None, c2=WHITE, s1=120, s2=104, d=0.35):
    g = [{"from": a, "to": b, "top": H1, "items": [{"text": l1, "size": s1, "color": c1}]}]
    if l2: g.append({"from": round(a + d, 2), "to": b, "top": H2, "items": [{"text": l2, "size": s2, "color": c2}]})
    return g


TEXT = (L(0.0, S[2], "KIAWE'S TURTONATOR", RED, "VS BROCK'S STEELIX", CYAN, s1=100, s2=100, d=0.6)
        + L(S[2], S[4], "FLAMETHROWER!", RED, s1=124)
        + L(S[4], S[5], "STEELIX:", CYAN, "IS THAT ALL?", WHITE, d=0.5)
        + L(S[5], S[6], "STEELIX", CYAN, "CHARGES IN!", WHITE, d=0.4)
        + L(S[6], S[7], "BOOM!", YEL, s1=140)
        + L(S[7], S[9], "STILL", WHITE, "STANDING...", YEL, d=0.5)
        + L(S[9], S[11], "NOW STEELIX", CYAN, "IS ANGRY", RED, d=0.6)
        + L(S[11], S[12], "BROCK:", YEL, "TIME TO GET SERIOUS", WHITE, s2=96, d=0.5)
        + L(S[12], S[13], "KEY STONE...", PUR, s1=120)
        + L(S[13], S[14], "MEGA", PUR, "EVOLUTION!", CYAN, s2=124, d=0.8)
        + L(S[14], S[15], "MEGA STEELIX", CYAN, "ROCK SOLID", WHITE, d=0.5)
        + L(S[15], S[16], "KIAWE GOES", RED, "ALL OUT!", YEL, d=0.6)
        + L(S[16], S[17], "INFERNO", RED, "OVERDRIVE!!", YEL, s2=124, d=0.4)
        + L(S[17], S[18], "NOT EVEN", WHITE, "A SCRATCH", CYAN, d=0.9)
        + L(S[18], S[19], "COUNTER", CYAN, "ATTACK!", RED, d=0.3)
        + L(S[19], S[20], "KIAWE:", RED, "NO WAY...", WHITE, d=0.6)
        + L(S[20], S[21], "DIRECT HIT!", YEL, s1=124)
        + L(S[21], S[22], "EVEN ASH", WHITE, "CAN'T BELIEVE IT", YEL, d=0.5)
        + L(S[22], None, "MEGA STEELIX WINS!", CYAN, "BROCK IS BACK", YEL, s1=104, s2=116, d=0.8))
PREVIEW = sorted([round((S[i] + S[i + 1]) / 2, 2) for i in range(len(S) - 1)] + [])
CAM = "frame"
FRAMING = [(c[0], sc[3]) for c, sc in zip(_B["CUTS"], _B["SCENES"])]
REUSE_TH = 0.3
STYLE_OPTS = {"flat": "comic", "ink_thick": 7, "edge_w": 4, "edge_min": 200, "ink_min": 70,
              "dot_subject": ("isnet-anime", "u2netp"), "ink_min_subj": 45,   # nhân vật: không chấm bi, giữ đủ viền
              "auto_exp": 0.40, "exp_max": 2.0, "chroma_up": 0.15,
              "comic_opts": {"gamma": 0.9, "poster": 0.0, "smooth": 1, "sigma": 25,
                             "sat": 1.12, "paper": 0, "offset": 0,
                             "dot": 8, "dot_k": 0.5, "dot_lo": 0.0, "dot_hi": 0.42, "dot_keep": True, "dot_soft": 0.6,
                             "dot_L": 0.45, "dot_ramp": 0.3}}
