"""RayquazaMG #29 (Chuyện của Cubone, phần 1/3) — QUAY NGANG ĐẦY MÀN 9:16, đậm màu, 60 khung/giây, nhòe chuyển động, làm nét bằng bộ chuyên anime. Video câm.
Giọng kể = NGƯỜI MẸ (Marowak), cả sau khi mất vẫn ở bên con dưới hình con bướm vàng. "I SAID I'D STAY CLOSE." khi con bướm quay lại (cài cho cảnh cuối phần 3).
  python3 tools/render_fast.py shorts/vivid_se_cubone_mom1.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE29_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se29")
BASE = f"{ROOT}/shorts/se_cubone_mom1.py"
_B = runpy.run_path(BASE); O = _B["at_src"]
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se29_cubone_mom1.mp4"
LANDSCAPE = True
T0, TAIL = 0.0, _B["TAIL"]
T1 = _B["END"] + TAIL
MARGIN, PANEL_CY, FULL = 0, 540, False
STYLE = "vivid"
STYLE_OPTS = dict(sat=1.18, con=1.05, gamma=0.94, clahe=1.4,
                  subject=dict(sat=1.1, val=1.0, models=("isnet-anime", "u2netp")))   # đồng cỏ nắng vốn đã vàng tươi → tăng màu vừa phải, nhân vật cam giữ màu cam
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


TEXT = (V(0, 27, "BIG BATTLE TODAY, BABY?", WHITE, 52)
        + V(27, 52, "CUBONE VERSUS... A BUTTERFLY.", WHITE, 52)
        + V(52, 82, "AND THE BUTTERFLY WINS!!", CYAN, 60)
        + V(82, 110, "RUN TO MAMA! FASTER! FASTER!!", YEL, 60)
        + V(110, 140, "SUPER EFFECTIVE HUUUUG!!!", RED, 68)
        + V(140, 191, "WHEN DID YOU GET SO HEAVY?", WHITE, 50)
        + V(191, 229, "STAY THIS SMALL. JUST A BIT LONGER.", WHITE, 48)
        + V(229, 255, "...WHAT WAS THAT SHADOW?", PUR, 50)
        + V(255, 280, "STAY BEHIND MAMA.", WHITE, 54)
        + V(280, 305, "MANDIBUZZ. ONE... TWO...", WHITE, 50)
        + V(305, 327, "...THREE.", WHITE, 48)
        + V(327, 344, "NOT MY CHIIIILD!!!", RED, 76)
        + V(344, 363, "BONE CLUUUUB!!!", CYAN, 76)
        + V(363, 384, "COME ON THEN! WHO'S NEXT?!", YEL, 64)
        + V(384, 410, "GET AWAY FROM HIIIIM!!!", RED, 74)
        + V(410, 432, "WAIT. ONE GOT PAST ME.", WHITE, 50)
        + V(432, 452, "GET DOOOOWN!!!", RED, 82)
        + V(482, 519, "...GOT YOU.", WHITE, 46)
        + V(519, 560, "SHHH. IT'S OVER. THEY'RE LEAVING.", WHITE, 46)
        + V(560, 598, "ARE YOU HURT? LET ME SEE YOU.", WHITE, 48)
        + V(598, 624, "GOOD. NOT A SCRATCH.", WHITE, 48)
        + V(624, 658, "MAMA'S JUST... A LITTLE TIRED.", WHITE, 46)
        + V(658, 682, "DON'T CRY.", WHITE, 46)
        + V(682, 716, "YOU WERE SO BRAVE TODAY.", WHITE, 46)
        + V(716, 756, "I'M NOT GOING FAR. I PROMISE.", WHITE, 46)
        + V(806, 850, "SEE? I SAID I'D STAY CLOSE.", YEL, 48)
        + V(850, 900, "THERE YOU ARE, LITTLE ONE.", YEL, 48)
        + V(900, 940, "GO ON. IT'S YOURS NOW.", WHITE, 48)
        + V(940, 982, "HOLD IT TIGHT...", WHITE, 46)
        + V(982, 1024, "...JUST LIKE I HELD YOU.", WHITE, 50)
        + V(1024, 1062, "TRY IT ON.", WHITE, 48)
        + V(1062, 1094, "A LITTLE BIG.", WHITE, 48)
        + V(1094, None, "YOU'LL GROW INTO IT. PART 2...", YEL, 52))
PREVIEW = [round(O(n / 30), 2) for n in (40, 130, 240, 322, 350, 425, 470, 640, 720, 770, 840, 960, 1000, 1115)]
CAM = "frame"
FRAMING = [(c[0], "wide") for c in _B["CUTS"]]
