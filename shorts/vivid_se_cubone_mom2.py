"""RayquazaMG #30 (Chuyện của Cubone, phần 2/3) — QUAY NGANG ĐẦY MÀN 9:16, đậm màu, 60 khung/giây, nhòe chuyển động, làm nét bằng bộ chuyên anime. Video câm.
Giọng kể = NGƯỜI MẸ (Marowak), cả sau khi mất vẫn ở bên con dưới hình con bướm vàng. "NOT THAT SHADOW." và "HE'S DOING WHAT I DID." gọi lại phần 1.
  python3 tools/render_fast.py shorts/vivid_se_cubone_mom2.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE30_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se30")
BASE = f"{ROOT}/shorts/se_cubone_mom2.py"
_B = runpy.run_path(BASE); O = _B["at_src"]
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se30_cubone_mom2.mp4"
LANDSCAPE = True
T0, TAIL = 0.0, _B["TAIL"]
T1 = _B["END"] + TAIL
MARGIN, PANEL_CY, FULL = 0, 540, False
STYLE = "vivid"
STYLE_OPTS = dict(sat=1.18, con=1.05, gamma=0.92, clahe=1.4,
                  subject=dict(sat=1.1, val=1.0, models=("isnet-anime", "u2netp")))   # ngày + hoàng hôn vốn đã đậm, đoạn cuối trời tím tối → tăng màu vừa, nâng sáng nhẹ
ESRGAN = True
ESRGAN_MODEL = "anime6b"                 # bộ làm nét chuyên anime (từ #23)
LAND_IN = 640
SHARPEN = 0.3
CRF, MAXRATE = 17, "26M"
CHANNEL, CHANNEL_SIZE, CHANNEL_X, CHANNEL_Y = "@RayquazaMG", 34, 330, 44
WHITE, RED, YEL, CYAN, ORG, PUR = (250, 250, 250), (255, 92, 70), (255, 214, 60), (110, 225, 255), (255, 160, 60), (214, 150, 255)
PINK = (255, 150, 185)

# chữ nhiều kiểu (từ #30): (khung_đầu, khung_cuối, lời ("|" = ngắt dòng), giọng, màu[, tuỳ chọn]); chỗ đặt do tools/xep_chu.py tự chọn → shorts/chu_<tên>.json
CHU_JSON = f"{ROOT}/shorts/chu_se_cubone_mom2.json"
TEXT = []
CHU = [(0, 34, "WHAT DID THAT TREE|DO TO YOU?!", "noi", YEL, dict(at=(500, 880))),
       (34, 60, "MY BABY GOT|SOME MOVES!!", "noi", WHITE),
       (60, 82, "ELBOWS UP. LIKE I DID.", "gian", CYAN),
       (82, 106, "YEEEES!|AGAIN!!", "het", ORG),
       (106, 131, "NOW PUT YOUR|TAIL INTO IT!", "noi", WHITE),
       (131, 152, "OH, THE TREE FELT|THAAAAT!!!", "het", RED),
       (152, 171, "THAT'S MY SWING.", "diu", WHITE),
       (171, 196, "OKAY. NOW YOU'RE|JUST ANGRY.", "gian", WHITE, dict(at=(1300, 860), size=84)),
       (196, 222, "EASY!|EASYYYY!!", "het", RED, dict(at=(480, 930), size=124)),
       (222, 253, "...I KNOW.|I MISS YOU TOO.", "diu", WHITE, dict(at=(1400, 255), size=84)),
       (253, 291, "ONE MORE.|SHOW ME.", "gian", WHITE),
       (291, 310, "WHOOOOPS!!!", "don", YEL, dict(at=(400, 620), size=116)),
       (310, 348, "THERE GOES|MY BONE...", "noi", WHITE),
       (348, 386, "HEY. EVERYONE|MISSES SOMETIMES.", "diu", WHITE),
       (386, 424, "WAIT.|WHO'S THAT?", "cung", PINK),
       (424, 455, "OH,|SHE BROUGHT|IT BACK!!", "noi", YEL, dict(at=(1080, 280), size=86)),
       (455, 480, "SAY THANK YOU, HONEY.", "diu", WHITE, dict(at=(650, 125), size=84)),
       (480, 498, "IS HE|BLUSHING?!", "don", PINK, dict(at=(985, 200), size=92)),
       (498, 532, "AND NOW HE'S|SHOWING OFF.", "noi", WHITE),
       (532, 563, "HE'S TEACHING HER|MY SWING!!", "noi", YEL),
       (563, 586, "SPIN|ATTAAAACK!!!", "don", CYAN, dict(at=(800, 175), size=130)),
       (586, 607, "NAILED IT.|SORT OF.", "gian", WHITE),
       (607, 641, "HE'S... LAUGHING.", "diu", YEL),
       (641, 689, "I THOUGHT I'D NEVER|SEE THAT AGAIN.", "diu", WHITE),
       (689, 743, "WALK HER HOME.|BE POLITE.", "noi", WHITE),
       (743, 790, "HE SAVED HER|A SEAT.", "diu", WHITE),
       (790, 834, "HE'S NOT ALONE|ANYMORE.", "diu", WHITE),
       (866, 935, "I COULD WATCH THIS|FOREVER.", "diu", WHITE),
       (963, 998, "SLEEP WELL, YOU TWO.", "diu", WHITE),
       (1010, 1036, "NO.|NOT THAT SHADOW.", "ma", PUR, dict(at=(740, 165), size=96)),
       (1036, 1054, "WAKE|UUUUP!!!", "het", RED),
       (1054, 1076, "THEY CAME|BAAAACK!!!", "ma", RED, dict(at=(340, 890), size=140)),
       (1076, 1107, "HE STOPPED|IIIIT!!!", "het", YEL),
       (1107, 1148, "DON'T LET GO|OF THAT BONE!!", "gian", ORG),
       (1148, 1166, "LEFT SIDE!|SWIIIING!!!", "het", RED, dict(at=(400, 230), size=140)),
       (1166, 1186, "THAT'S MY|BOYYYYY!!!", "don", YEL),
       (1186, 1210, "GET UP! THERE'S|ANOTHER ONE!!", "cung", RED),
       (1210, 1229, "SHE'S RIGHT|BEHIND YOU!!", "cung", RED),
       (1229, 1256, "HE'S DOING WHAT I DID...", "diu", WHITE, dict(at=(1000, 965), size=100)),
       (1284, 1312, "...NO.|NOT YOU.", "diu", WHITE),
       (1312, 1338, "OPEN YOUR EYES,|BABY.", "diu", WHITE),
       (1338, None, "PLEASE.|PART 3...", "diu", YEL, dict(at=(1050, 900), size=136))]
PREVIEW = [round(O(n / 30), 2) for n in (15, 140, 240, 335, 460, 575, 625, 760, 880, 985, 1060, 1095, 1175, 1235, 1290, 1345)]
CAM = "frame"
FRAMING = [(c[0], "wide") for c in _B["CUTS"]]
