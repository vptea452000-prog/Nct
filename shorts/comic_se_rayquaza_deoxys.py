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
T1 = beat(36) + TAIL
MARGIN = 0
PANEL_CY = 960
BG = "blur"
ESRGAN = True
STYLE = "cel"                       # màu truyện chấm bi + nét đen + viền dáng nhân vật
FULL = False
CHANNEL = "@RayquazaMG"
WHITE, RED, YEL, CYAN, GRN = (250, 250, 250), (235, 40, 40), (255, 214, 60), (110, 225, 255), (90, 235, 130)
H1, H2 = 140, 265
TEXT = [{"from": 0.0, "to": beat(8), "top": H1, "items": [{"text": "SOMETHING FELL", "size": 110}]},
        {"from": beat(1), "to": beat(8), "top": H2, "items": [{"text": "FROM SPACE...", "size": 100, "color": CYAN}]},
        {"from": beat(8), "to": beat(18.25), "top": H1, "items": [{"text": "DEOXYS:", "size": 120, "color": RED}]},
        {"from": beat(8.5), "to": beat(12.5), "top": H2, "items": [{"text": "THE ALIEN POKEMON", "size": 96}]},
        {"from": beat(12.5), "to": beat(18.25), "top": H2, "items": [{"text": "FLEXING HIS POWER", "size": 96, "color": YEL}]},
        {"from": beat(18.25), "to": beat(28), "top": H1, "items": [{"text": "THOUGHT HE COULD ENTER", "size": 104}]},
        {"from": beat(20), "to": beat(28), "top": H2, "items": [{"text": "RAYQUAZA'S SKY...", "size": 100, "color": CYAN}]},
        {"from": beat(28), "to": beat(32), "top": H1, "items": [{"text": "RAYQUAZA:", "size": 120, "color": GRN}]},
        {"from": beat(29), "to": beat(32), "top": H2, "items": [{"text": "WHO LET YOU IN?", "size": 110, "color": RED}]},
        {"from": beat(32), "to": None, "top": H1, "items": [{"text": "WHO WINS?", "size": 120, "color": YEL}]},
        {"from": beat(32.5), "to": None, "top": H2, "items": [{"text": "DEOXYS OR RAYQUAZA?", "size": 96}]}]
PREVIEW = [round(k * P, 3) for k in [0.5, 1.5, 2.6, 3.5, 4.6, 5.8, 6.6, 7.5, 8.5, 9.6, 10.6, 11.5, 12.2, 13.0, 15.0, 17.0, 19.0, 20.5, 22.0, 24.0, 26.0, 27.5, 28.7, 29.7, 31.0, 32.5, 34.0, 36.4]]
DEFLICKER = [(beat(30), beat(32)), (beat(33), beat(36) + TAIL)]   # Rayquaza nạp đòn: ánh cực quang gốc nhấp nháy từng khung
CAM = "smooth"                      # không giật zoom lúc cắt; đẩy vào + lia ngang êm
REUSE_TH = 0.3                      # chỉ dùng lại ảnh làm nét khi khung gốc thật sự lặp → cảnh lia chậm không bị khựng
STYLE_OPTS = {"flat": "comic", "ink_thick": 7, "edge_w": 4, "edge_min": 200,
              "auto_exp": 0.40, "exp_max": 2.0, "chroma_up": 0.15,
              "comic_opts": {"gamma": 0.9, "poster": 0.0, "smooth": 1, "sigma": 25,
                             "sat": 1.12, "paper": 0, "offset": 0,
                             "dot": 12, "dot_k": 0.5, "dot_lo": 0.0, "dot_hi": 0.42, "dot_keep": True, "dot_soft": 0.6,
                             "dot_L": 0.45, "dot_ramp": 0.3}}
# bản 10: rõ như phim gốc + chấm bi to, rõ CHỈ ở mảng tối (vùng có ánh sáng để sạch) + nét đen
