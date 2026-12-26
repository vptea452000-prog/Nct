"""RayquazaMG #10 (Greninja vs Blastoise) — kiểu chuẩn của kênh: truyện tranh màu rõ như phim gốc, chấm bi ở mảng tối,
nét viền đen; hình đủ bề ngang ở giữa, trên dưới cảnh mờ; CAM="frame" với khung máy KHÁC NHAU theo từng phân cảnh
và tốc độ lệch nhẹ từng cảnh (xem SCENES trong se_greninja_blastoise.py). Video câm — chủ kênh tự ghép nhạc.
  python3 tools/manga_video.py shorts/comic_se_greninja_blastoise.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE10_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se10")
BASE = f"{ROOT}/shorts/se_greninja_blastoise.py"
_B = runpy.run_path(BASE)
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se10_greninja_blastoise.mp4"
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


TEXT = (L(0.0, S[1], "GRENINJA", CYAN, "VS BLASTOISE", WHITE, s1=124, s2=112, d=0.6)
        + L(S[1], S[2], "HYDRO PUMP!", CYAN, s1=124)
        + L(S[2], S[3], "TOO SLOW!", WHITE, "WATER SHURIKEN", CYAN, d=0.5)
        + L(S[3], S[4], "BLASTOISE", CYAN, "TANKS IT", YEL, d=0.4)
        + L(S[4], S[5], "DOUBLE", PUR, "TEAM!", WHITE, s2=124, d=0.4)
        + L(S[5], S[6], "BLASTOISE:", CYAN, "I SEE ALL OF YOU", WHITE, s2=96, d=0.5)
        + L(S[6], S[7], "NINJA", WHITE, "ESCAPE", PUR, d=0.4)
        + L(S[7], S[8], "FACE", YEL, "TO FACE", WHITE, d=0.3)
        + L(S[8], S[9], "SEND HIM", RED, "FLYING!", YEL, d=0.6)
        + L(S[9], S[10], "STILL NOT", WHITE, "DONE...", RED, d=0.6)
        + L(S[10], S[11], "FOCUS...", RED, s1=124)
        + L(S[11], S[12], "FINAL", YEL, "SHOWDOWN", RED, s2=120, d=0.5)
        + L(S[12], S[12] + 1.1, "CRITICAL HIT!!", YEL, s1=124)
        + L(S[12] + 1.1, None, "GRENINJA WINS!", CYAN, "GG BLASTOISE", WHITE, s1=112, s2=108, d=0.8))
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
