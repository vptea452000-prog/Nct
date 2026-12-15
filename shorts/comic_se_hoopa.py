"""RayquazaMG #6 — kiểu chuẩn của kênh: truyện tranh màu rõ như phim gốc, chấm bi ở mảng tối, nét viền đen;
hình đủ bề ngang ở giữa (1080x907), trên dưới cảnh mờ; máy quay CAM="frame" (mỗi cảnh một khung đứng yên).
Sau khi dựng: python3 tools/smooth_fps.py → bản 60 khung/giây để đăng.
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
T1 = beat(44) + TAIL
MARGIN = 0
PANEL_CY = 960
BG = "blur"
ESRGAN = True
STYLE = "cel"
FULL = False
CHANNEL = "@RayquazaMG"
WHITE, RED, YEL, CYAN, GRN, PUR = (250, 250, 250), (235, 40, 40), (255, 214, 60), (110, 225, 255), (90, 235, 130), (200, 120, 255)
H1, H2 = 150, 280
TEXT = [{"from": 0.0, "to": beat(8), "top": H1, "items": [{"text": "HOOPA UNBOUND", "size": 120, "color": PUR}]},
        {"from": beat(1), "to": beat(8), "top": H2, "items": [{"text": "VS EVERY LEGENDARY", "size": 100}]},
        {"from": beat(8), "to": beat(16), "top": H1, "items": [{"text": "ONE RING...", "size": 120}]},
        {"from": beat(8.5), "to": beat(16), "top": H2, "items": [{"text": "ONE KNOCKOUT", "size": 110, "color": RED}]},
        {"from": beat(16), "to": beat(21.75), "top": H1, "items": [{"text": "EVEN KYOGRE", "size": 120, "color": CYAN}]},
        {"from": beat(16.5), "to": beat(21.75), "top": H2, "items": [{"text": "COULDN'T STOP HIM", "size": 104}]},
        {"from": beat(21.75), "to": beat(28), "top": H1, "items": [{"text": "THIS WAS", "size": 120}]},
        {"from": beat(22), "to": beat(28), "top": H2, "items": [{"text": "HIS FULL POWER...", "size": 108, "color": PUR}]},
        {"from": beat(28), "to": beat(33), "top": H1, "items": [{"text": "TOO MUCH POWER", "size": 116, "color": RED}]},
        {"from": beat(29), "to": beat(33), "top": H2, "items": [{"text": "FOR ONE POKEMON", "size": 104}]},
        {"from": beat(33), "to": beat(36), "top": H1, "items": [{"text": "SO THE BOTTLE", "size": 116, "color": CYAN}]},
        {"from": beat(33.5), "to": beat(36), "top": H2, "items": [{"text": "SEALED IT AWAY", "size": 108}]},
        {"from": beat(36), "to": beat(40), "top": H1, "items": [{"text": "NOW HE'S TINY", "size": 120}]},
        {"from": beat(37), "to": beat(40), "top": H2, "items": [{"text": "BUT STILL A MENACE", "size": 100, "color": YEL}]},
        {"from": beat(40), "to": None, "top": H1, "items": [{"text": "HOOPA UNBOUND", "size": 116, "color": PUR}]},
        {"from": beat(40.5), "to": None, "top": H2, "items": [{"text": "STRONGER THAN ARCEUS?", "size": 96, "color": YEL}]}]
PREVIEW = [round(k * P, 3) for k in [0.5, 1.3, 2.3, 3.2, 3.9, 5.0, 6.3, 7.1, 7.7, 8.5, 9.5, 10.3, 11.0, 12.0, 13.5, 15.2,
                                       15.7, 17.0, 19.0, 20.8, 22.5, 24.0, 25.3, 26.0, 26.7, 27.2, 27.7, 28.5, 30.0, 31.5,
                                       32.5, 33.2, 34.5, 37.0, 39.0, 41.0, 42.5, 43.5]]
CAM = "frame"                       # mỗi cảnh một khung máy đứng yên (cảnh như gốc xen cảnh quay gần), không zoom trong cảnh
REUSE_TH = 0.3
STYLE_OPTS = {"flat": "comic", "ink_thick": 7, "edge_w": 4, "edge_min": 200, "ink_min": 70,
              "auto_exp": 0.40, "exp_max": 2.0, "chroma_up": 0.15,
              "comic_opts": {"gamma": 0.9, "poster": 0.0, "smooth": 1, "sigma": 25,
                             "sat": 1.12, "paper": 0, "offset": 0,
                             "dot": 12, "dot_k": 0.5, "dot_lo": 0.0, "dot_hi": 0.42, "dot_keep": True, "dot_soft": 0.6,
                             "dot_L": 0.45, "dot_ramp": 0.3}}
