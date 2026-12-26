"""Thử nghiệm kiểu truyện tranh màu (comic, Spider-Verse) (~10,9 s): vẽ lại từng khung đoạn phách 8–27 của PixelBeat #2 (Greninja/Altaria),
giữ nguyên cắt cảnh đúng phách của bản gốc. Nhạc cùng bài, cùng mốc thời gian."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = "/tmp/claude-0/-home-user-Nct/fbf3ea3f-4cd4-55d3-8d4c-11d2bbe1cd7c/scratchpad"
BASE = f"{ROOT}/shorts/pb_greninja_cooked.py"
SRC = f"{SP}/pb2/src_clean.mp4"
MUSIC = f"{SP}/pb2/nhac.mp3"
OUT = f"{SP}/mm1/comic_greninja_full.mp4"
P, P0 = 0.5714, 0.065
beat = lambda k: round(P0 + P * k, 3)
T0, T1 = beat(8), beat(27)                    # 4,64 → 15,49 s; drop ở phách 16 (giây 4,57 của bản thử)
TAIL = 0.6
MARGIN = 24                                   # khung truyện gần tràn ngang
PANEL_CY = 1000
ESRGAN = True
STYLE = "comic"
FULL = True                                   # cảnh tràn hết khung dọc (chủ kênh chọn)
AUTO_FOCUS = True                             # máy quay tự bám trọng tâm nhân vật (dò bằng tách nền)
FOCUS = []                                    # chỉnh tay nếu cần: [(giây bắt đầu cảnh, tâm ngang 0..1)]
WHITE, RED = (250, 250, 250), (235, 40, 40)
TEXT = [{"from": T0, "to": beat(16), "top": 300, "items": [
            {"text": "ALTARIA THOUGHT", "size": 104}, {"text": "IT HAD THIS...", "size": 104}]},
        {"from": beat(16), "to": None, "top": 300, "items": [
            {"text": "UNTIL GRENINJA", "size": 104, "at": beat(16)},
            {"text": "GOT SERIOUS", "size": 120, "color": RED, "at": beat(17)}]}]
PREVIEW = [0.6, 1.8, 3.0, 4.0, 4.9, 5.6, 6.3, 7.0, 7.9, 8.8, 9.6, 10.4]
