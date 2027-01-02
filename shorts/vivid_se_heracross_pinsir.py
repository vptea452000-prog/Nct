"""RayquazaMG #32 (Heracross đấu Pinsir) — QUAY NGANG ĐẦY MÀN 9:16, đậm màu, 60 khung/giây, nhòe chuyển động, làm nét bằng bộ chuyên anime. Video câm.
Giọng kể = CÁI CÂY cổ thụ cáu kỉnh bị hai con bọ phá nhà giành nhựa: càu nhàu → xót đồ (bãi cỏ, đầu gối, khúc gỗ, hòn đá) → bị đâm vào thân → "GONNA SNEEZE" → hắt hơi ra cả trận lũ nhựa → bó tay vì tụi nó vẫn tranh giọt cuối.
  python3 tools/render_fast.py shorts/vivid_se_heracross_pinsir.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE32_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se32")
BASE = f"{ROOT}/shorts/se_heracross_pinsir.py"
_B = runpy.run_path(BASE); O = _B["at_src"]
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se32_heracross_pinsir.mp4"
LANDSCAPE = True
T0, TAIL = 0.0, _B["TAIL"]
T1 = _B["END"] + TAIL
MARGIN, PANEL_CY, FULL = 0, 540, False
STYLE = "vivid"
STYLE_OPTS = dict(sat=1.10, con=1.05, gamma=0.90, clahe=1.3,
                  subject=dict(sat=1.18, val=1.03, models=("isnet-anime", "u2netp")))   # rừng vốn đã xanh đậm → nền tăng màu ít cho khỏi gắt; xanh Heracross và nâu Pinsir đậm hơn nền
ESRGAN = True
ESRGAN_MODEL = "anime6b"                 # bộ làm nét chuyên anime (từ #23)
LAND_IN = 640
SHARPEN = 0.3
CRF, MAXRATE = 17, "26M"
CHANNEL, CHANNEL_SIZE, CHANNEL_X, CHANNEL_Y = "@RayquazaMG", 34, 330, 44
WHITE, RED, YEL, CYAN, ORG, PUR = (250, 250, 250), (255, 92, 70), (255, 214, 60), (110, 225, 255), (255, 160, 60), (214, 150, 255)
GREEN = (185, 255, 120)

# chữ nhiều kiểu (từ #30): (khung_đầu, khung_cuối, lời ("|" = ngắt dòng), giọng, màu[, tuỳ chọn]); chỗ đặt do tools/xep_chu.py tự chọn → shorts/chu_<tên>.json
CHU_JSON = f"{ROOT}/shorts/chu_se_heracross_pinsir.json"
TEXT = []
CHU = [(0, 32, "THESE TWO.|AGAIN.", "noi", YEL, dict(at=(1330, 240), size=92)),
       (32, 55, "EVERY. SINGLE.|MORNING.", "noi", WHITE, dict(at=(960, 955), size=92)),
       (55, 82, "GUESS WHAT|THEY WANT.", "gian", WHITE),
       (82, 107, "MY SAP.", "diu", YEL, dict(at=(410, 430), size=200)),
       (107, 137, "YES, I'M THE TREE.|HELLO.", "noi", GREEN, dict(at=(490, 215), size=100)),
       (137, 159, "MIND|MY ROOTS.", "noi", WHITE, dict(at=(240, 185), size=78)),
       (159, 177, "OFF HE|GOOOOES!!!", "het", ORG, dict(at=(400, 885), size=150)),
       (177, 196, "NOT MY|LEEEEAVES!!!", "het", RED, dict(at=(1290, 900), size=130)),
       (196, 227, "WHAT IS THIS,|A DANCE?", "noi", WHITE, dict(at=(370, 930), size=96)),
       (227, 246, "OH, NICE CATCH.", "noi", YEL, dict(at=(1400, 930), size=100)),
       (246, 263, "...OR|NOOOOT!!!", "het", ORG, dict(at=(330, 900), size=140)),
       (269, 284, "MY LAAAAWN!!!", "don", RED, dict(at=(960, 905), size=150)),
       (284, 303, "200 YEARS...|GONE.", "gian", WHITE, dict(at=(430, 195), size=116)),
       (303, 328, "NOW I'M CRYING SAP.", "diu", YEL),
       (328, 346, "YOU TOO,|HUH?", "diu", WHITE, dict(at=(265, 205), size=120)),
       (355, 382, "STOP DIGGING|HOLES!!", "gian", ORG, dict(at=(400, 185), size=92)),
       (382, 404, "THAT'S FOUR.", "noi", WHITE, dict(at=(400, 190), size=108)),
       (404, 424, "THAT'S MY|MOOOOSS!!!", "het", RED, dict(at=(315, 195), size=108)),
       (424, 438, "...NICE HAT.", "diu", WHITE, dict(at=(1430, 265), size=120)),
       (438, 454, "THE|ROOOOOT!!!", "het", ORG, dict(at=(930, 240), size=125)),
       (454, 491, "THAT ROOT IS|MY BAD KNEE.", "noi", WHITE, dict(at=(325, 200), size=94)),
       (497, 523, "HE HAS|WIIIINGS?!", "don", CYAN, dict(at=(410, 210), size=130)),
       (523, 541, "NOT IN|THE HOUSE!!", "gian", ORG, dict(at=(400, 925), size=108)),
       (541, 565, "DON'T DROP HIM|ON MY...", "gian", WHITE, dict(at=(400, 930), size=78)),
       (567, 591, "...FAVORITE|LOOOOG!!!", "don", RED, dict(at=(1000, 925), size=150)),
       (591, 619, "TEN OUT OF TEN.|STILL MAD.", "noi", YEL, dict(at=(365, 185), size=84)),
       (619, 636, "THE ROCK|TOOOO?!", "het", ORG, dict(at=(275, 220), size=122)),
       (636, 653, "HE WAS MY|FRIEND!!", "gian", WHITE, dict(at=(400, 210), size=104)),
       (653, 689, "GO SPIN|SOMEWHERE ELSE!!", "noi", CYAN, dict(at=(960, 960), size=80)),
       (689, 707, "WRONG|WAAAAY!!!", "het", ORG, dict(at=(320, 205), size=138)),
       (707, 727, "NOT THE|TRUUUUNK!!!", "don", RED, dict(at=(1190, 905), size=125)),
       (731, 755, "OOOOOWWW!!!", "het", RED, dict(at=(900, 340), size=220)),
       (755, 788, "GREAT.|NOW I'M LEAKING.", "noi", YEL, dict(at=(445, 225), size=92)),
       (796, 833, "THERE'S PLENTY.|JUST SHARE IT.", "noi", WHITE, dict(at=(960, 900), size=78)),
       (833, 849, "EASY NOW...", "noi", GREEN, dict(at=(880, 960), size=118)),
       (849, 865, "MEGA-|HOOOORN!!!", "don", YEL, dict(c2=(120, 255, 90), at=(430, 255), size=132)),
       (865, 896, "AND THE|GUILLOTIIIINE!!!", "don", ORG, dict(c2=(255, 90, 60), at=(960, 285), size=102)),
       (896, 924, "NOT UNDER|MEEEE!!!", "het", RED, dict(at=(960, 925), size=170)),
       (938, 980, "MY COUSINS|HEARD THAT.", "noi", WHITE, dict(at=(960, 900), size=116)),
       (980, 1019, "ARE WE DONE?", "diu", WHITE, dict(at=(560, 190), size=150)),
       (1019, 1040, "I'M EMPTY.", "noi", WHITE, dict(at=(960, 330), size=140)),
       (1040, 1058, "I'M GONNA|SNEEZE.", "cung", YEL, dict(at=(420, 255), size=150)),
       (1058, 1099, "AAAA-|CHOOOOO!!!", "het", WHITE, dict(at=(960, 350), size=230)),
       (1108, 1137, "...EXCUSE ME.", "diu", WHITE),
       (1138, 1179, "THERE. SAP|FOR EVERYONE.", "noi", WHITE, dict(at=(835, 930), size=88)),
       (1187, None, "GUYS. NOT THE SAME|DROOOOP!!!", "het", YEL, dict(at=(375, 905), size=118))]
PREVIEW = [round(O(n / 30), 2) for n in (5, 40, 70, 95, 120, 150, 185, 210, 250, 290, 340, 380, 430, 470, 545, 610, 640, 720, 780, 820, 858, 890, 915, 960, 1010, 1070, 1110, 1160, 1200)]
CAM = "frame"
FRAMING = [(c[0], "wide") for c in _B["CUTS"]]
