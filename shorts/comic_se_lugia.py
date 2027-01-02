"""RayquazaMG #2 — kiểu chuẩn của kênh: truyện tranh màu, hình đủ bề ngang ở giữa, trên dưới cảnh mờ.
  python3 tools/manga_video.py shorts/comic_se_lugia.py [preview]"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE2_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se2")
BASE = f"{ROOT}/shorts/se_lugia_aura.py"
SRC = f"{SP}/src.mp4"
MUSIC = f"{SP}/nhac.mp3"
OUT = f"{SP}/se2_lugia_comic.mp4"
P = 0.38715
beat = lambda k: round(k * P, 3)
T0 = 0.0
TAIL = 0.8
T1 = beat(46) + TAIL
MARGIN = 0
PANEL_CY = 960
BG = "blur"
ESRGAN = True
STYLE = "comic"
FULL = False
CHANNEL = "@RayquazaMG"
WHITE, RED, YEL, CYAN = (250, 250, 250), (235, 40, 40), (255, 214, 60), (110, 225, 255)
H1, H2 = 200, 200 + 128
TEXT = [{"from": 0.0, "to": beat(12), "top": H1, "items": [{"text": "THE 3 LEGENDARY BIRDS:", "size": 110, "color": YEL}]},
        {"from": beat(1), "to": beat(12), "top": H2, "items": [
            {"text": "GOING ALL OUT", "size": 96}, {"text": "3 VS 1", "size": 96, "color": RED, "at": beat(3)}]},
        {"from": beat(12), "to": beat(24), "top": H1, "items": [{"text": "LUGIA:", "size": 120, "color": CYAN}]},
        {"from": beat(12), "to": beat(20), "top": H2, "items": [
            {"text": "NOT EVEN TRYING", "size": 96}, {"text": "YET...", "size": 96, "at": beat(14)}]},
        {"from": beat(20), "to": beat(24), "top": H2, "items": [
            {"text": "UNTIL THEY", "size": 96}, {"text": "MADE HIM MAD", "size": 96, "color": RED, "at": beat(22)}]},
        {"from": beat(24), "to": beat(42), "top": H1, "items": [{"text": "LUGIA AT 1% POWER:", "size": 110, "color": CYAN}]},
        {"from": beat(25), "to": beat(42), "top": H2, "items": [
            {"text": "WIPES OUT", "size": 96}, {"text": "EVERYTHING", "size": 120, "color": RED, "at": beat(26)}]},
        {"from": beat(42), "to": None, "top": H1, "items": [
            {"text": "COULD THE 3 BIRDS", "size": 110}, {"text": "EVER WIN?", "size": 120, "color": YEL, "at": beat(43)}]}]
PREVIEW = [round(k * P, 3) for k in [0.6, 2.6, 4.6, 6.4, 8.4, 10.6, 13.0, 16.5, 18.5, 20.5, 22.5, 24.3, 26.0, 28.5, 30.5, 32.5, 35.0, 37.0, 39.0, 41.0, 43.0, 44.5, 45.5, 45.9]]
