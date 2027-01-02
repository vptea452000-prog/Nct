"""RayquazaMG #6 — kiểu chuẩn của kênh: truyện tranh màu rõ như phim gốc, chấm bi ở mảng tối, nét viền đen;
hình đủ bề ngang ở giữa (1080x907), trên dưới cảnh mờ; máy quay CAM="frame" (mỗi cảnh một khung đứng yên).
Bản 3: đúng tốc độ thật, ít cắt; KHÔNG quay chậm, KHÔNG vẽ thêm khung (giữ 30 khung/giây như phim gốc).
  python3 tools/manga_video.py shorts/comic_se_hoopa.py [preview]"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE6_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se6")
BASE = f"{ROOT}/shorts/se_hoopa.py"
SRC = f"{SP}/src.mp4"
MUSIC = f"{SP}/nhac.mp3"
OUT = f"{SP}/se6_hoopa_comic.mp4"
P = 0.643
beat = lambda k: round(k * P, 3)
T0 = 0.0
TAIL = 0.8
T1 = beat(40) + TAIL
MARGIN = 0
PANEL_CY = 960
BG = "blur"
ESRGAN = True
ESRGAN_FULL = True                  # làm nét từ ảnh gốc đủ độ phân giải (nét hơn)
SHARPEN = 0.6                       # làm sắc nhẹ sau khi tô
STYLE = "cel"
FULL = False
CHANNEL = "@RayquazaMG"
WHITE, RED, YEL, CYAN, GRN, PUR = (250, 250, 250), (235, 40, 40), (255, 214, 60), (110, 225, 255), (90, 235, 130), (200, 120, 255)
H1, H2 = 150, 280
TEXT = [{"from": 0.0, "to": beat(5), "top": H1, "items": [{"text": "HOOPA UNBOUND", "size": 120, "color": PUR}]},
        {"from": beat(1), "to": beat(5), "top": H2, "items": [{"text": "VS EVERY LEGENDARY", "size": 100}]},
        {"from": beat(5), "to": beat(11), "top": H1, "items": [{"text": "ONE RING...", "size": 120}]},
        {"from": beat(5.5), "to": beat(11), "top": H2, "items": [{"text": "ONE KNOCKOUT", "size": 110, "color": RED}]},
        {"from": beat(11), "to": beat(14.75), "top": H1, "items": [{"text": "EVEN LUGIA", "size": 120, "color": CYAN}]},
        {"from": beat(11.5), "to": beat(14.75), "top": H2, "items": [{"text": "WENT DOWN", "size": 108}]},
        {"from": beat(14.75), "to": beat(22), "top": H1, "items": [{"text": "EVEN KYOGRE", "size": 120, "color": CYAN}]},
        {"from": beat(15.5), "to": beat(22), "top": H2, "items": [{"text": "COULDN'T STOP HIM", "size": 104}]},
        {"from": beat(22), "to": beat(24), "top": H1, "items": [{"text": "THIS WAS", "size": 120}]},
        {"from": beat(22.5), "to": beat(24), "top": H2, "items": [{"text": "HIS FULL POWER...", "size": 108, "color": PUR}]},
        {"from": beat(24), "to": beat(28), "top": H1, "items": [{"text": "TOO MUCH POWER", "size": 116, "color": RED}]},
        {"from": beat(25), "to": beat(28), "top": H2, "items": [{"text": "FOR ONE POKEMON", "size": 104}]},
        {"from": beat(28), "to": beat(32), "top": H1, "items": [{"text": "SO THE BOTTLE", "size": 116, "color": CYAN}]},
        {"from": beat(28.5), "to": beat(32), "top": H2, "items": [{"text": "SEALED IT AWAY", "size": 108}]},
        {"from": beat(32), "to": beat(37.75), "top": H1, "items": [{"text": "NOW HE'S TINY", "size": 120}]},
        {"from": beat(33), "to": beat(37.75), "top": H2, "items": [{"text": "BUT STILL A MENACE", "size": 100, "color": YEL}]},
        {"from": beat(37.75), "to": None, "top": H1, "items": [{"text": "HOOPA UNBOUND", "size": 116, "color": PUR}]},
        {"from": beat(38.25), "to": None, "top": H2, "items": [{"text": "STRONGER THAN ARCEUS?", "size": 96, "color": YEL}]}]
PREVIEW = [round(k * P, 3) for k in [0.5, 2.5, 4.0, 5.5, 7.0, 8.5, 10.0, 12.0, 14.0, 15.5, 17.5, 19.5, 21.0, 22.8, 24.8,
                                       26.5, 28.5, 30.5, 33.5, 36.8, 38.5, 40.5]]
CAM = "frame"                       # mỗi cảnh một khung máy đứng yên (cảnh như gốc xen cảnh quay gần), không zoom trong cảnh
FRAMING = [(beat(0), "wide"), (beat(11), "wide"), (beat(22), "wide"), (beat(24), "wide"),   # mạch phim dài nhiều cảnh → giữ như gốc
           (beat(32), "medium"), (beat(36), "wide"), (beat(37.75), "wide")]
REUSE_TH = 0.3
STYLE_OPTS = {"flat": "comic", "ink_thick": 7, "edge_w": 4, "edge_min": 200, "ink_min": 70,
              "dot_subject": ("isnet-anime", "u2netp"), "ink_min_subj": 45,   # nhân vật: không chấm bi, giữ đủ viền
              "auto_exp": 0.40, "exp_max": 2.0, "chroma_up": 0.15,
              "comic_opts": {"gamma": 0.9, "poster": 0.0, "smooth": 1, "sigma": 25,
                             "sat": 1.12, "paper": 0, "offset": 0,
                             "dot": 8, "dot_k": 0.5, "dot_lo": 0.0, "dot_hi": 0.42, "dot_keep": True, "dot_soft": 0.6,
                             "dot_L": 0.45, "dot_ramp": 0.3}}
