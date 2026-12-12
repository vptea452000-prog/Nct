"""RayquazaMG #4 — kiểu chuẩn của kênh: truyện tranh màu, hình đủ bề ngang ở giữa, trên dưới cảnh mờ.
Hình gốc gần vuông (1080x1018) → dải chữ trên chỉ cao ~450 px: tiêu đề ở y 140, dòng phụ ở y 265, mỗi nhóm 1 dòng.
  python3 tools/manga_video.py shorts/comic_se_rayquaza_deoxys.py [preview]"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE4_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se4")
BASE = f"{ROOT}/shorts/se_rayquaza_deoxys.py"
SRC = f"{SP}/src.mp4"
MUSIC = f"{SP}/nhac.mp3"
OUT = f"{SP}/se4_rayquaza_deoxys_comic.mp4"
P = 0.6096
beat = lambda k: round(k * P, 3)
T0 = 0.0
TAIL = 0.8
T1 = beat(32) + TAIL
MARGIN = 0
PANEL_CY = 960
BG = "blur"
ESRGAN = True
STYLE = "comic"
FULL = False
CHANNEL = "@RayquazaMG"
WHITE, RED, YEL, CYAN, GRN = (250, 250, 250), (235, 40, 40), (255, 214, 60), (110, 225, 255), (90, 235, 130)
H1, H2 = 140, 265
TEXT = [{"from": 0.0, "to": beat(14), "top": H1, "items": [{"text": "DEOXYS:", "size": 120, "color": RED}]},
        {"from": beat(1), "to": beat(8), "top": H2, "items": [{"text": "FELL FROM SPACE", "size": 96}]},
        {"from": beat(8), "to": beat(14), "top": H2, "items": [{"text": "FLEXING HIS POWER", "size": 96, "color": YEL}]},
        {"from": beat(14), "to": beat(24), "top": H1, "items": [{"text": "THOUGHT HE COULD ENTER", "size": 104}]},
        {"from": beat(16), "to": beat(24), "top": H2, "items": [{"text": "RAYQUAZA'S SKY...", "size": 100, "color": CYAN}]},
        {"from": beat(24), "to": beat(29), "top": H1, "items": [{"text": "RAYQUAZA:", "size": 120, "color": GRN}]},
        {"from": beat(25), "to": beat(29), "top": H2, "items": [{"text": "WHO LET YOU IN?", "size": 110, "color": RED}]},
        {"from": beat(29), "to": None, "top": H1, "items": [{"text": "WHO WINS?", "size": 120, "color": YEL}]},
        {"from": beat(29.5), "to": None, "top": H2, "items": [{"text": "DEOXYS OR RAYQUAZA?", "size": 96}]}]
PREVIEW = [round(k * P, 3) for k in [0.6, 1.6, 3.0, 4.5, 6.0, 8.3, 9.6, 11.3, 12.4, 13.4, 15.0, 17.0, 19.0, 20.5, 22.0, 23.5, 24.4, 25.5, 26.5, 28.0, 29.5, 30.5, 31.5, 32.4]]
DEFLICKER = [(beat(27), beat(29)), (beat(30), beat(32) + TAIL)]   # Rayquaza nạp đòn: ánh cực quang gốc nhấp nháy từng khung
