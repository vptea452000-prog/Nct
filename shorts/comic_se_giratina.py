"""RayquazaMG #5 — kiểu chuẩn của kênh: truyện tranh màu rõ như phim gốc, chấm bi ở mảng tối, nét viền đen;
hình đủ bề ngang ở giữa (1080x1014), trên dưới cảnh mờ; máy quay CAM="frame" (mỗi cảnh một khung đứng yên).
Dải chữ trên cao ~450 px: tiêu đề ở y 140, dòng phụ ở y 265, mỗi nhóm 1 dòng.
  python3 tools/manga_video.py shorts/comic_se_giratina.py [preview]"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE5_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se5")
BASE = f"{ROOT}/shorts/se_giratina.py"
SRC = f"{SP}/src.mp4"
MUSIC = f"{SP}/nhac.mp3"
OUT = f"{SP}/se5_giratina_comic.mp4"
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
H1, H2 = 140, 265
TEXT = [{"from": 0.0, "to": beat(8), "top": H1, "items": [{"text": "DIALGA & PALKIA", "size": 112, "color": CYAN}]},
        {"from": beat(1), "to": beat(8), "top": H2, "items": [{"text": "CHAINED BY TEAM GALACTIC", "size": 96, "color": RED}]},
        {"from": beat(8), "to": beat(16), "top": H1, "items": [{"text": "NOBODY COULD", "size": 116}]},
        {"from": beat(8.5), "to": beat(16), "top": H2, "items": [{"text": "FREE THEM...", "size": 104, "color": YEL}]},
        {"from": beat(16), "to": beat(24.5), "top": H1, "items": [{"text": "UNTIL THE GROUND", "size": 110}]},
        {"from": beat(17), "to": beat(24.5), "top": H2, "items": [{"text": "STARTED MOVING...", "size": 100, "color": PUR}]},
        {"from": beat(24.5), "to": beat(32), "top": H1, "items": [{"text": "SOMETHING WAS", "size": 112}]},
        {"from": beat(25.75), "to": beat(32), "top": H2, "items": [{"text": "WATCHING...", "size": 108, "color": RED}]},
        {"from": beat(32), "to": beat(40), "top": H1, "items": [{"text": "GIRATINA:", "size": 124, "color": RED}]},
        {"from": beat(33.5), "to": beat(40), "top": H2, "items": [{"text": "HANDS OFF MY BROTHERS", "size": 100, "color": YEL}]},
        {"from": beat(40), "to": None, "top": H1, "items": [{"text": "CAN ANYONE", "size": 120}]},
        {"from": beat(40.5), "to": None, "top": H2, "items": [{"text": "STOP GIRATINA?", "size": 110, "color": YEL}]}]
PREVIEW = [round(k * P, 3) for k in [0.5, 1.7, 3.0, 3.7, 4.5, 5.5, 6.2, 7.2, 9.0, 11.0, 13.0, 14.7, 15.7, 16.5, 17.5, 18.2,
                                       19.0, 19.7, 20.5, 22.7, 24.7, 25.4, 26.1, 27.2, 28.5, 29.5, 30.5, 31.5, 32.7, 33.7,
                                       34.2, 34.7, 35.5, 36.5, 37.5, 38.5, 39.2, 39.7, 40.5, 42.5]]
DEFLICKER = [(beat(41), beat(44) + TAIL)]   # cảnh bụi cuối: phim gốc chớp sáng/tối từng khung (60↔95) → làm đều
CAM = "frame"                       # mỗi cảnh một khung máy đứng yên (cảnh như gốc xen cảnh quay gần), không zoom trong cảnh
REUSE_TH = 0.3
STYLE_OPTS = {"flat": "comic", "ink_thick": 7, "edge_w": 4, "edge_min": 200,
              "auto_exp": 0.40, "exp_max": 2.0, "chroma_up": 0.15,
              "comic_opts": {"gamma": 0.9, "poster": 0.0, "smooth": 1, "sigma": 25,
                             "sat": 1.12, "paper": 0, "offset": 0,
                             "dot": 12, "dot_k": 0.5, "dot_lo": 0.0, "dot_hi": 0.42, "dot_keep": True, "dot_soft": 0.6,
                             "dot_L": 0.45, "dot_ramp": 0.3}}
