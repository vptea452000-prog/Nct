"""RayquazaMG #10 bản thử kiểu PIXEL 16-bit (Greninja vs Blastoise) — cùng cắt cảnh, khung máy, tốc độ và lời như bản truyện tranh
(shorts/comic_se_greninja_blastoise.py), chỉ đổi kiểu hình: pixel đậm của kênh (khối 7 px, 32 màu phẳng lấy từ chính video,
không viền đen, không dither, màu tươi sáng) + chữ font pixel Press Start 2P. Không cần ESRGAN (hình hạ về lưới khối).
  python3 tools/manga_video.py shorts/pixel_se_greninja_blastoise.py [preview]"""
import os, runpy, copy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_C = runpy.run_path(f"{ROOT}/shorts/comic_se_greninja_blastoise.py")
globals().update({k: v for k, v in _C.items() if k.isupper()})
OUT = _C["OUT"].replace(".mp4", "_pixel.mp4")
STYLE = "pixel"
PIXEL = "16bit"
PIXEL_OPTS = dict(block=7, colors=40, dither=0.0, outline=0.0, sat=1.6, con=1.04, gamma=0.92)   # pixel đậm kênh, màu đậm hơn (chủ kênh dặn ở #10)
PIXEL_SUBJECT = dict(sat=1.75, val=0.86, models=("isnet-anime", "u2netp"))   # nhân vật đậm màu hơn nền nữa
ESRGAN = False
SHARPEN = 0                              # làm sắc sau khi tô sẽ làm nhoè mép khối pixel
FONT_FILE = f"{ROOT}/fonts/PressStart2P.ttf"
CHANNEL_SIZE = 32
TOP1, TOP2 = 130, 216                    # dải trên 0–335 (hình 4:5 cao 1350) → chữ pixel ở giữa dải
TEXT = copy.deepcopy(_C["TEXT"])
for g in TEXT:
    g["top"] = TOP1 if g["top"] == _C["H1"] else TOP2
    for it in g["items"]:
        it["size"] = 64 if it["size"] >= 112 else 56     # bội số 8 → nét pixel vuông đều
        it["stroke"] = 8
