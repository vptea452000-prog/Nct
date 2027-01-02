"""RayquazaMG #32 (Heracross đấu Pinsir) — QUAY NGANG ĐẦY MÀN 9:16, đậm màu, 60 khung/giây, nhòe chuyển động, làm nét bằng bộ chuyên anime. Video câm.
Giọng kể = CÁI CÂY cổ thụ cáu kỉnh bị hai con bọ phá nhà giành nhựa: càu nhàu → xót đồ (bãi cỏ, đầu gối, khúc gỗ, hòn đá) → bị đâm vào thân → "GONNA SNEEZE" → hắt hơi ra cả trận lũ nhựa → bó tay vì tụi nó vẫn tranh giọt cuối.
  python3 tools/render_fast.py shorts/vivid_se_heracross_pinsir.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE33_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se33")
BASE = f"{ROOT}/shorts/se_heracross_pinsir.py"
_B = runpy.run_path(BASE); O = _B["at_src"]
SRC = f"{SP}/src_goc.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se33_heracross_pinsir.mp4"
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
CHU = [(0, 28, "THESE TWO.|AGAIN.", "noi", YEL, dict(at=(590, 240), size=92)),
       (28, 48, "EVERY. SINGLE.|MORNING.", "noi", WHITE, dict(at=(960, 955), size=92)),
       (48, 72, "GUESS WHAT|THEY WANT.", "gian", WHITE),
       (72, 94, "MY SAP.", "diu", YEL, dict(at=(470, 430), size=200)),
       (94, 120, "YES, I'M THE TREE.|HELLO.", "noi", GREEN, dict(at=(1104, 215), size=100)),
       (120, 139, "MIND|MY ROOTS.", "noi", WHITE, dict(at=(330, 250), size=78)),
       (139, 155, "OFF HE|GOOOOES!!!", "het", ORG, dict(at=(420, 885), size=150)),
       (155, 172, "NOT MY|LEEEEAVES!!!", "het", RED, dict(at=(630, 900), size=130)),
       (172, 199, "WHAT IS THIS,|A DANCE?", "noi", WHITE, dict(at=(1253, 930), size=96)),
       (199, 216, "OH, NICE CATCH.", "noi", YEL, dict(at=(405, 930), size=100)),
       (216, 231, "...OR|NOOOOT!!!", "het", ORG, dict(at=(330, 910), size=140)),
       (236, 249, "MY LAAAAWN!!!", "don", RED, dict(at=(960, 905), size=150)),
       (249, 266, "200 YEARS...|GONE.", "gian", WHITE, dict(at=(1214, 195), size=116)),
       (266, 288, "NOW I'M CRYING SAP.", "diu", YEL),
       (288, 304, "YOU TOO,|HUH?", "diu", WHITE, dict(at=(1330, 205), size=120)),
       (312, 336, "STOP DIGGING|HOLES!!", "gian", ORG, dict(at=(1291, 185), size=92)),
       (336, 355, "THAT'S FOUR.", "noi", WHITE, dict(at=(1240, 190), size=108)),
       (355, 373, "THAT'S MY|MOOOOSS!!!", "het", RED, dict(at=(310, 240), size=108)),
       (373, 385, "...NICE HAT.", "diu", WHITE, dict(at=(490, 265), size=120)),
       (385, 399, "THE|ROOOOOT!!!", "het", ORG, dict(at=(700, 240), size=125)),
       (399, 432, "THAT ROOT IS|MY BAD KNEE.", "noi", WHITE, dict(at=(400, 220), size=94)),
       (437, 460, "HE HAS|WIIIINGS?!", "don", CYAN, dict(at=(420, 210), size=130)),
       (460, 476, "NOT IN|THE HOUSE!!", "gian", ORG, dict(at=(390, 230), size=108)),
       (476, 497, "DON'T DROP HIM|ON MY...", "gian", WHITE, dict(at=(400, 920), size=78)),
       (499, 520, "...FAVORITE|LOOOOG!!!", "don", RED, dict(at=(920, 925), size=150)),
       (520, 544, "TEN OUT OF TEN.|STILL MAD.", "noi", YEL, dict(at=(1249, 185), size=84)),
       (544, 559, "THE ROCK|TOOOO?!", "het", ORG, dict(at=(330, 230), size=122)),
       (559, 574, "HE WAS MY|FRIEND!!", "gian", WHITE, dict(at=(420, 200), size=104)),
       (574, 606, "GO SPIN|SOMEWHERE ELSE!!", "noi", CYAN, dict(at=(960, 960), size=80)),
       (606, 621, "WRONG|WAAAAY!!!", "het", ORG, dict(at=(330, 215), size=138)),
       (621, 639, "NOT THE|TRUUUUNK!!!", "don", RED, dict(at=(730, 905), size=125)),
       (643, 664, "OOOOOWWW!!!", "het", RED, dict(at=(936, 340), size=220)),
       (664, 693, "GREAT.|NOW I'M LEAKING.", "noi", YEL, dict(at=(450, 230), size=92)),
       (700, 733, "THERE'S PLENTY.|JUST SHARE IT.", "noi", WHITE, dict(at=(960, 900), size=78)),
       (733, 747, "EASY NOW...", "noi", GREEN, dict(at=(1040, 960), size=118)),
       (747, 761, "MEGA-|HOOOORN!!!", "don", YEL, dict(c2=(120, 255, 90), at=(430, 255), size=132)),
       (761, 788, "AND THE|GUILLOTIIIINE!!!", "don", ORG, dict(c2=(255, 90, 60), at=(960, 285), size=102)),
       (788, 813, "NOT UNDER|MEEEE!!!", "het", RED, dict(at=(960, 925), size=170)),
       (825, 862, "MY COUSINS|HEARD THAT.", "noi", WHITE, dict(at=(960, 900), size=116)),
       (862, 896, "ARE WE DONE?", "diu", WHITE, dict(at=(1104, 190), size=150)),
       (896, 915, "I'M EMPTY.", "noi", WHITE, dict(at=(960, 330), size=140)),
       (915, 930, "I'M GONNA|SNEEZE.", "cung", YEL, dict(at=(1225, 255), size=150)),
       (930, 967, "AAAA-|CHOOOOO!!!", "het", WHITE, dict(at=(960, 350), size=230)),
       (975, 1000, "...EXCUSE ME.", "diu", WHITE),
       (1001, 1037, "THERE. SAP|FOR EVERYONE.", "noi", WHITE, dict(at=(1085, 930), size=88)),
       (1044, None, "GUYS. NOT THE SAME|DROOOOP!!!", "het", YEL, dict(at=(1360, 965), size=100))]
PREVIEW = [round(O(n / 24), 2) for n in (4, 35, 61, 83, 105, 131, 162, 184, 219, 255, 299, 334, 378, 413, 479, 536, 563, 633, 686, 721, 755, 783, 805, 844, 888, 941, 976, 1020, 1057)]
CAM = "frame"
FRAMING = [(c[0], "wide") for c in _B["CUTS"]]
