"""RayquazaMG #3 — kiểu chuẩn của kênh: truyện tranh màu, hình đủ bề ngang ở giữa, trên dưới cảnh mờ.
  python3 tools/manga_video.py shorts/comic_se_ash_walk.py [preview]"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE3_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se3")
BASE = f"{ROOT}/shorts/se_ash_walk_aura.py"
SRC = f"{SP}/src.mp4"
MUSIC = f"{SP}/nhac.mp3"
OUT = f"{SP}/se3_ash_walk_comic.mp4"
P = 0.6668
beat = lambda k: round(k * P, 3)
T0 = 0.0
TAIL = 0.8
T1 = beat(30) + TAIL
MARGIN = 0
PANEL_CY = 960
BG = "blur"
ESRGAN = True
STYLE = "comic"
FULL = False
CHANNEL = "@RayquazaMG"
WHITE, RED, YEL, CYAN, PUR = (250, 250, 250), (235, 40, 40), (255, 214, 60), (110, 225, 255), (200, 150, 255)
H1, H2 = 200, 200 + 128
TEXT = [{"from": 0.0, "to": beat(10), "top": H1, "items": [{"text": "MEWTWO:", "size": 120, "color": PUR}]},
        {"from": beat(0.5), "to": beat(10), "top": H2, "items": [
            {"text": "CLONED THE", "size": 96}, {"text": "STRONGEST POKEMON", "size": 96, "color": RED, "at": beat(2)}]},
        {"from": beat(10), "to": beat(15), "top": H1, "items": [{"text": "EVERYONE:", "size": 120, "color": YEL}]},
        {"from": beat(10.5), "to": beat(15), "top": H2, "items": [{"text": "TOO SCARED", "size": 96}, {"text": "TO MOVE", "size": 96, "at": beat(12)}]},
        {"from": beat(15), "to": beat(20), "top": H1, "items": [{"text": "THEN SOMEONE", "size": 110}]},
        {"from": beat(16), "to": beat(20), "top": H2, "items": [{"text": "WALKED IN...", "size": 96, "color": RED}]},
        {"from": beat(20), "to": beat(28), "top": H1, "items": [{"text": "ASH'S WALK AURA:", "size": 110, "color": CYAN}]},
        {"from": beat(21), "to": beat(28), "top": H2, "items": [
            {"text": "EVEN MEWTWO", "size": 96}, {"text": "WAS LOOKING", "size": 120, "color": RED, "at": beat(22)}]},
        {"from": beat(28), "to": None, "top": H1, "items": [
            {"text": "PSYDUCK:", "size": 120, "color": YEL}, {"text": "THOUGHT IT WAS HIM", "size": 96, "at": beat(28.5)},
            {"text": "WHO HAS MORE AURA?", "size": 96, "color": RED, "at": beat(29.5)}]}]
PREVIEW = [round(k * P, 3) for k in [0.6, 1.6, 2.6, 4.6, 6.4, 7.4, 8.6, 10.5, 11.5, 12.5, 13.5, 14.5, 16.0, 17.5, 19.0, 20.5, 21.5, 22.5, 24.5, 26.5, 28.5, 29.5, 30.5]]
