"""Super Effective #1 — bản truyện tranh màu tràn khung dọc, máy quay tự bám nhân vật (kiểu bản thử Greninja chủ kênh duyệt).
Dùng nguyên cắt cảnh đúng phách + nhạc của shorts/se_rayquaza_now_then.py (155 BPM, drop ở phách 24 = 9,29 s = lúc sang 'BACK THEN').
  python3 tools/manga_video.py shorts/comic_se_rayquaza.py [preview]"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE1_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se1")
BASE = f"{ROOT}/shorts/se_rayquaza_now_then.py"
SRC = f"{SP}/src.mp4"
MUSIC = f"{SP}/nhac.mp3"
OUT = f"{SP}/se1_comic_mid.mp4"
P = 0.38715
beat = lambda k: round(k * P, 3)
T0 = 0.0
TAIL = 0.8
T1 = beat(56) + TAIL
MARGIN = 0                                    # hình đủ bề ngang (không cắt mất chi tiết 2 bên)
PANEL_CY = 960
BG = "blur"                                   # trên dưới: cảnh mờ ("black" = nền đen)
ESRGAN = True
STYLE = "comic"
FULL = False                                  # chủ kênh: tràn khung dọc mất nhiều chi tiết 2 bên → hình ở giữa
AUTO_FOCUS = True
FOCUS = [(beat(8), [(0.0, 0.62), (0.12, 0.70), (1.0, 0.68)])]   # cảnh ném bóng: máy bám quả bóng bay về phía máy quay (nửa phải)
# chỉnh tay: (giây bắt đầu cảnh, tâm ngang 0..1) hoặc (giây, [(tỉ lệ thời gian cảnh, tâm), …])
WHITE, RED, YEL, CYAN = (250, 250, 250), (235, 40, 40), (255, 214, 60), (110, 225, 255)
H1, H2 = 200, 200 + 128                      # tiêu đề, dòng bình luận
TEXT = [{"from": 0.0, "to": beat(16), "top": H1, "items": [{"text": "LEGENDS NOW:", "size": 120, "color": CYAN}]},
        {"from": beat(16), "to": beat(52), "top": H1, "items": [{"text": "BACK THEN:", "size": 120, "color": YEL}]},
        {"from": beat(2), "to": beat(8), "top": H2, "items": [
            {"text": "GETTING HEAD PATS", "size": 96}, {"text": "FROM KIDS", "size": 96, "at": beat(4)}]},
        {"from": beat(10), "to": beat(16), "top": H2, "items": [
            {"text": "GETTING BONKED", "size": 96}, {"text": "BY A POKÉ BALL", "size": 96, "at": beat(11)}]},
        {"from": beat(17), "to": beat(24), "top": H2, "items": [
            {"text": "A METEOR WAS ABOUT", "size": 96}, {"text": "TO HIT EARTH...", "size": 96, "at": beat(19)}]},
        {"from": beat(24), "to": beat(46), "top": H2, "items": [
            {"text": "RAYQUAZA", "size": 96}, {"text": "DELETED IT", "size": 120, "color": RED, "at": beat(25)}]},
        {"from": beat(46), "to": beat(52), "top": H2, "items": [
            {"text": "...AND AN ALIEN", "size": 96}, {"text": "CAME OUT OF IT", "size": 96, "color": RED, "at": beat(47)}]},
        {"from": beat(52), "to": None, "top": H1, "items": [
            {"text": "WHICH ERA WINS?", "size": 110}, {"text": "NOW OR THEN?", "size": 110, "color": YEL, "at": beat(53)}]}]
PREVIEW = [round(k * P, 3) for k in [0.6, 3.5, 8.6, 10.6, 13.0, 17.5, 21.0, 24.3, 26.5, 29.0, 31.0, 32.6, 35.0, 37.0, 39.0, 41.0, 43.0, 45.0, 47.5, 51.0, 52.6, 54.0, 55.0, 55.8]]
