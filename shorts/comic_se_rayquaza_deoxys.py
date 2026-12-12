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
T1 = beat(28) + TAIL
MARGIN = 0
PANEL_CY = 960
BG = "blur"
ESRGAN = True
STYLE = "comic"
FULL = False
CHANNEL = "@RayquazaMG"
WHITE, RED, YEL, CYAN, GRN = (250, 250, 250), (235, 40, 40), (255, 214, 60), (110, 225, 255), (90, 235, 130)
H1, H2 = 140, 265
TEXT = [{"from": 0.0, "to": beat(10.25), "top": H1, "items": [{"text": "DEOXYS:", "size": 120, "color": RED}]},
        {"from": beat(0.5), "to": beat(4.5), "top": H2, "items": [{"text": "FELL FROM SPACE", "size": 96}]},
        {"from": beat(4.5), "to": beat(10.25), "top": H2, "items": [{"text": "FLEXING HIS POWER", "size": 96, "color": YEL}]},
        {"from": beat(10.25), "to": beat(20), "top": H1, "items": [{"text": "THOUGHT HE COULD ENTER", "size": 104}]},
        {"from": beat(12), "to": beat(20), "top": H2, "items": [{"text": "RAYQUAZA'S SKY...", "size": 100, "color": CYAN}]},
        {"from": beat(20), "to": beat(24), "top": H1, "items": [{"text": "RAYQUAZA:", "size": 120, "color": GRN}]},
        {"from": beat(21), "to": beat(24), "top": H2, "items": [{"text": "WHO LET YOU IN?", "size": 110, "color": RED}]},
        {"from": beat(24), "to": None, "top": H1, "items": [{"text": "WHO WINS?", "size": 120, "color": YEL}]},
        {"from": beat(24.5), "to": None, "top": H2, "items": [{"text": "DEOXYS OR RAYQUAZA?", "size": 96}]}]
PREVIEW = [round(k * P, 3) for k in [0.5, 1.6, 2.6, 3.5, 4.2, 5.0, 7.0, 8.5, 9.8, 11.0, 12.5, 14.0, 16.0, 18.0, 19.5, 20.5, 21.7, 23.0, 24.7, 26.0, 27.5, 28.5]]
DEFLICKER = [(beat(22), beat(24)), (beat(25), beat(28) + TAIL)]   # Rayquaza nạp đòn: ánh cực quang gốc nhấp nháy từng khung
CAM = "smooth"                      # không giật zoom lúc cắt; đẩy vào + lia ngang êm
REUSE_TH = 0.3                      # chỉ dùng lại ảnh làm nét khi khung gốc thật sự lặp → cảnh lia chậm không bị khựng
STYLE_OPTS = {"ink_thick": 9, "ink_th": 26}   # nét viền đậm hơn (~4–5 px)
