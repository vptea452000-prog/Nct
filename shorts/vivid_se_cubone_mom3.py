"""RayquazaMG #31 (Chuyện của Cubone, phần 3/3) — QUAY NGANG ĐẦY MÀN 9:16, đậm màu, 60 khung/giây, nhòe chuyển động, làm nét bằng bộ chuyên anime. Video câm.
Giọng kể = NGƯỜI MẸ (Marowak), cả sau khi mất vẫn ở bên con dưới hình con bướm vàng. "THE SKULL FITS NOW." và câu cuối về con bướm khép lại phần 1.
  python3 tools/render_fast.py shorts/vivid_se_cubone_mom3.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE31_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se31")
BASE = f"{ROOT}/shorts/se_cubone_mom3.py"
_B = runpy.run_path(BASE); O = _B["at_src"]
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se31_cubone_mom3.mp4"
LANDSCAPE = True
T0, TAIL = 0.0, _B["TAIL"]
T1 = _B["END"] + TAIL
MARGIN, PANEL_CY, FULL = 0, 540, False
STYLE = "vivid"
STYLE_OPTS = dict(sat=1.18, con=1.06, gamma=0.86, clahe=1.6,
                  subject=dict(sat=1.1, val=1.0, models=("isnet-anime", "u2netp")))   # cảnh đêm xanh vốn đã đậm → nâng sáng, tăng màu vừa để trời không gắt
ESRGAN = True
ESRGAN_MODEL = "anime6b"                 # bộ làm nét chuyên anime (từ #23)
LAND_IN = 640
SHARPEN = 0.3
CRF, MAXRATE = 17, "26M"
CHANNEL, CHANNEL_SIZE, CHANNEL_X, CHANNEL_Y = "@RayquazaMG", 34, 330, 44
WHITE, RED, YEL, CYAN, ORG, PUR = (250, 250, 250), (255, 92, 70), (255, 214, 60), (110, 225, 255), (255, 160, 60), (214, 150, 255)
PINK = (255, 150, 185)

# chữ nhiều kiểu (từ #30): (khung_đầu, khung_cuối, lời ("|" = ngắt dòng), giọng, màu[, tuỳ chọn]); chỗ đặt do tools/xep_chu.py tự chọn → shorts/chu_<tên>.json
CHU_JSON = f"{ROOT}/shorts/chu_se_cubone_mom3.json"
TEXT = []
CHU = [(0, 21, "YOU HEAR ME,|DON'T YOU?", "diu", WHITE),
       (21, 62, "I'M STILL|HOLDING YOU.", "diu", WHITE, dict(at=(370, 330), size=108)),
       (62, 90, "NOW GET UP.", "gian", WHITE, dict(at=(960, 975), size=112)),
       (90, 119, "THAT'S IT.|ON YOUR FEET.", "gian", WHITE),
       (119, 146, "WHAT'S THAT|LIGHT?", "noi", CYAN),
       (146, 168, "OH. IT'S TIME.", "diu", WHITE),
       (168, 190, "GROW, BABY!|GROOOOOW!!!", "het", YEL),
       (190, 218, "HE'S BIGGER|THAN MEEEE!!!", "het", ORG),
       (218, 237, "ALOLAN|MARO-|WAAAAK!!!", "don", CYAN, dict(c2=(60, 255, 170), at=(400, 400), size=136)),
       (237, 262, "THE SKULL|FITS NOW.", "gian", WHITE, dict(at=(400, 420), size=104)),
       (262, 289, "IS THAT BONE|ON FIRE?!", "noi", YEL),
       (289, 314, "SPIN IT!|SPIIIIN IT!!!", "het", YEL, dict(at=(450, 240), size=136)),
       (314, 329, "DUUUUCK!!", "het", RED),
       (329, 346, "SHADOW|BOOOONE!!!", "ma", PUR, dict(size=176)),
       (346, 369, "TELL THEM|WHO RAISED YOU!!!", "gian", RED),
       (369, 390, "BYE-BYE,|BIRDIE!!", "noi", YEL, dict(at=(440, 790), size=122)),
       (390, 411, "TWO MORE.|GO GET THEM!!", "gian", WHITE),
       (411, 434, "FLARE|BLIIIITZ!!!", "don", YEL, dict(c2=(255, 90, 40), at=(480, 850), size=166)),
       (434, 456, "I TAUGHT HIM|THAT ONE!!", "noi", ORG),
       (456, 474, "...NOT THE FIRE PART.", "diu", WHITE),
       (474, 499, "ALL THREE.|JUST LIKE THAT DAY.", "cung", WHITE),
       (499, 527, "THAT LOOK.|THAT'S MY LOOK.", "gian", WHITE, dict(at=(440, 925), size=96)),
       (527, 554, "STONE|EEEEEDGE!!!", "don", YEL, dict(c2=(255, 110, 50), at=(1000, 840), size=180)),
       (554, 583, "LOOK UP, BIRDIES.", "ma", WHITE),
       (583, 599, "TOO LATE!!", "cung", YEL, dict(at=(840, 880), size=180)),
       (612, 634, "NOBODY TOUCHES|MY FAMILYYYY!!!", "het", RED),
       (634, 652, "...AND|STAY GONE.", "gian", WHITE),
       (652, 694, "IT'S OVER.|PUT THE FIRE OUT.", "diu", WHITE),
       (694, 715, "YOU KEPT HER SAFE.", "diu", WHITE),
       (715, 740, "I'M SO PROUD|OF YOU.", "diu", YEL, dict(at=(292, 505), size=96)),
       (746, None, "KEEP LOOKING FOR|BUTTERFLIES, OKAY?", "diu", YEL, dict(at=(415, 650), size=100))]
PREVIEW = [round(O(n / 30), 2) for n in (10, 45, 75, 130, 200, 245, 275, 300, 335, 355, 420, 440, 495, 520, 570, 620, 680, 725, 770)]
CAM = "frame"
FRAMING = [(c[0], "wide") for c in _B["CUTS"]]
