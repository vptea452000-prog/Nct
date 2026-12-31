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
TEXT_CX, TEXT_BOTTOM = 960, 1040
WHITE, RED, YEL, CYAN, ORG, PUR = (250, 250, 250), (255, 92, 70), (255, 214, 60), (110, 225, 255), (255, 160, 60), (214, 150, 255)


def V(a, b, text, color, size):
    """lời bình từ KHUNG gốc a đến b. Cỡ 46 thì thầm, 54 thường, 62–78 hét."""
    return [{"from": O(a / 30), "to": None if b is None else O(b / 30), "top": TEXT_BOTTOM - int(size * 1.08),
             "items": [{"text": text, "size": size, "color": color, "stroke": 6}]}]


TEXT = (V(0, 34, "WHAT DID THAT TREE DO TO YOU?!", YEL, 60)
        + V(34, 60, "MY BABY GOT SOME MOVES!!", YEL, 58)
        + V(60, 82, "ELBOWS UP. LIKE I DID.", WHITE, 52)
        + V(82, 106, "YEEEES! AGAIN!!", ORG, 64)
        + V(106, 131, "NOW PUT YOUR TAIL INTO IT!", WHITE, 54)
        + V(131, 152, "OH, THE TREE FELT THAAAAT!!!", RED, 68)
        + V(152, 171, "THAT'S MY SWING.", WHITE, 50)
        + V(171, 196, "OKAY. NOW YOU'RE JUST ANGRY.", WHITE, 50)
        + V(196, 222, "EASY! EASYYYY!!", RED, 68)
        + V(222, 253, "...I KNOW. I MISS YOU TOO.", WHITE, 46)
        + V(253, 291, "ONE MORE. SHOW ME.", WHITE, 52)
        + V(291, 310, "WHOOOOPS!!!", YEL, 74)
        + V(310, 348, "THERE GOES MY BONE...", WHITE, 50)
        + V(348, 386, "HEY. EVERYONE MISSES SOMETIMES.", WHITE, 48)
        + V(386, 424, "WAIT. WHO'S THAT?", PUR, 52)
        + V(424, 455, "OH, SHE BROUGHT IT BACK!!", YEL, 56)
        + V(455, 480, "SAY THANK YOU, HONEY.", WHITE, 50)
        + V(480, 498, "IS HE BLUSHING?!", ORG, 58)
        + V(498, 532, "AND NOW HE'S SHOWING OFF.", WHITE, 50)
        + V(532, 563, "HE'S TEACHING HER MY SWING!!", YEL, 58)
        + V(563, 586, "SPIN ATTAAAACK!!!", CYAN, 76)
        + V(586, 607, "NAILED IT. SORT OF.", WHITE, 50)
        + V(607, 641, "HE'S... LAUGHING.", ORG, 54)
        + V(641, 689, "I THOUGHT I'D NEVER SEE THAT AGAIN.", WHITE, 46)
        + V(689, 743, "WALK HER HOME. BE POLITE.", WHITE, 50)
        + V(743, 790, "NO, THE ROCK FIRST? OKAY.", WHITE, 48)
        + V(790, 834, "HE'S NOT ALONE ANYMORE.", WHITE, 48)
        + V(866, 935, "I COULD WATCH THIS FOREVER.", ORG, 50)
        + V(963, 998, "SLEEP WELL, YOU TWO.", WHITE, 46)
        + V(1010, 1036, "NO. NOT THAT SHADOW.", PUR, 52)
        + V(1036, 1054, "WAKE UUUUP!!!", RED, 82)
        + V(1054, 1076, "THEY CAME BAAAACK!!!", RED, 74)
        + V(1076, 1107, "HE STOPPED IIIIT!!!", YEL, 78)
        + V(1107, 1148, "DON'T LET GO OF THAT BONE!!", ORG, 62)
        + V(1148, 1166, "LEFT SIDE! SWIIIING!!!", RED, 72)
        + V(1166, 1186, "THAT'S MY BOYYYYY!!!", YEL, 78)
        + V(1186, 1210, "GET UP! THERE'S ANOTHER ONE!!", RED, 62)
        + V(1210, 1229, "SHE'S RIGHT BEHIND YOU!!", RED, 64)
        + V(1229, 1256, "HE'S DOING WHAT I DID...", WHITE, 52)
        + V(1284, 1312, "...NO. NOT YOU.", WHITE, 48)
        + V(1312, 1338, "OPEN YOUR EYES, BABY.", WHITE, 46)
        + V(1338, None, "PLEASE. PART 3...", WHITE, 48))
PREVIEW = [round(O(n / 30), 2) for n in (15, 140, 240, 335, 460, 575, 625, 760, 880, 985, 1060, 1095, 1175, 1235, 1290, 1345)]
CAM = "frame"
FRAMING = [(c[0], "wide") for c in _B["CUTS"]]
