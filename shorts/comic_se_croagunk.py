"""RayquazaMG #8 (Croagunk = One Punch Man) — kiểu chuẩn của kênh: truyện tranh màu rõ như phim gốc, chấm bi ở mảng tối,
nét viền đen; hình đủ bề ngang ở giữa, trên dưới cảnh mờ; CAM="frame" với khung máy KHÁC NHAU theo từng phân cảnh
và tốc độ lệch nhẹ từng cảnh (xem SCENES trong se_croagunk.py). Video câm — chủ kênh tự ghép nhạc.
  python3 tools/manga_video.py shorts/comic_se_croagunk.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE8_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se8")
BASE = f"{ROOT}/shorts/se_croagunk.py"
_B = runpy.run_path(BASE)
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se8_croagunk.mp4"
T0 = 0.0
TAIL = 0.6
T1 = _B["END"] + TAIL
MARGIN = 0
PANEL_CY = 960
BG = "blur"
ESRGAN = True
ESRGAN_FULL = False                 # nửa độ phân giải (chủ kênh chọn từ #7: nhanh gấp ~2)
SHARPEN = 0.6
STYLE = "cel"
FULL = False
CHANNEL = "@RayquazaMG"
WHITE, RED, YEL, CYAN, GRN, PUR = (250, 250, 250), (235, 40, 40), (255, 214, 60), (110, 225, 255), (90, 235, 130), (200, 120, 255)
H1, H2 = 150, 280
S = [c[0] for c in _B["CUTS"]] + [_B["END"]]   # giây bắt đầu từng phân cảnh trên video ra


def L(a, b, l1, c1=WHITE, l2=None, c2=WHITE, s1=120, s2=104, d=0.35):
    g = [{"from": a, "to": b, "top": H1, "items": [{"text": l1, "size": s1, "color": c1}]}]
    if l2: g.append({"from": round(a + d, 2), "to": b, "top": H2, "items": [{"text": l2, "size": s2, "color": c2}]})
    return g


TEXT = (L(0.0, S[1], "BROCK'S CROAGUNK", PUR, "VS TORTERRA", GRN, s1=108)
        + L(S[1], S[2], "ONE...", WHITE, "PUNCH.", RED, s2=130, d=1.0)
        + L(S[2], S[3], "TORTERRA", GRN, "IS DOWN!", RED, d=0.5)
        + L(S[3], S[4], "NEXT!", YEL, s1=130)
        + L(S[4], S[6], "TOXICROAK?", CYAN, "ONE PUNCH TOO!", RED, d=1.2)
        + L(S[6], S[7], "NOBODY", WHITE, "CAN STOP HIM...", YEL, d=0.4)
        + L(S[7], S[8], "EVERYONE:", WHITE, "WHAT?!", RED, d=0.3)
        + L(S[8], S[9], "TOO SLOW...", YEL, s1=120)
        + L(S[9], None, "BRO LITERALLY BECAME", WHITE, "ONE PUNCH MAN", RED, s1=100, s2=124, d=0.5))
PREVIEW = sorted([round((S[i] + S[i + 1]) / 2, 2) for i in range(len(S) - 1)] + [2.6, 4.2, 15.0, 16.8])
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
