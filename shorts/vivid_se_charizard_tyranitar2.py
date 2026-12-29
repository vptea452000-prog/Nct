"""RayquazaMG #25 (Charizard vs Tyranitar, phần 2) — QUAY NGANG ĐẦY MÀN 9:16, đậm màu, 60 khung/giây, nhòe chuyển động, làm nét bằng bộ chuyên anime. Video câm.
Giọng kể = CHARMANDER CON (nối phần 1): "DAD'S FIRE IS GOING OUT..." → "I KNEW HE'D STAND UP." → "IT'S COMING RIGHT AT ME!!!" → "...DAD?" → hò hét → "RAWR! LIKE THAT, DAD?" → "DAD ALWAYS COMES HOME."
  python3 tools/render_fast.py shorts/vivid_se_charizard_tyranitar2.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE25_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se25")
BASE = f"{ROOT}/shorts/se_charizard_tyranitar2.py"
_B = runpy.run_path(BASE); O = _B["at_src"]
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se25_charizard_tyranitar2.mp4"
LANDSCAPE = True
T0, TAIL = 0.0, _B["TAIL"]
T1 = _B["END"] + TAIL
MARGIN, PANEL_CY, FULL = 0, 540, False
STYLE = "vivid"
STYLE_OPTS = dict(sat=1.12, con=1.05, gamma=0.88, clahe=1.4,
                  subject=dict(sat=1.08, val=1.0, models=("isnet-anime", "u2netp")))   # hoàng hôn vốn đã đậm → chỉ nâng sáng vùng tím tối, tăng màu nhẹ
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


TEXT = (V(0, 12, "DAD'S FIRE IS GOING OUT...", WHITE, 50)
        + V(12, 26, "...IT'S BLUE?!", CYAN, 62)
        + V(26, 48, "HE'S GETTING UP!!", YEL, 62)
        + V(48, 69, "LOUDER, DAD!! LOUDERRR!!!", ORG, 72)
        + V(69, 88, "WHY IS HE GLOWING?!", WHITE, 54)
        + V(88, 113, "DAD?! I CAN'T SEE YOU!!", YEL, 60)
        + V(113, 156, "HIS WINGS... THEY'RE CHANGING...", CYAN, 48)
        + V(156, 184, "I KNEW HE'D STAND UP.", WHITE, 48)
        + V(184, 214, "COME ON, DAAAAAD!!!", RED, 76)
        + V(214, 239, "...IS THAT HIM?", WHITE, 46)
        + V(239, 257, "HIS EYES ARE RED...", RED, 52)
        + V(257, 303, "IT'S COMING RIGHT AT ME!!!", YEL, 68)
        + V(303, 343, "HE STOPPED IT! WITH ONE HAND!!", ORG, 66)
        + V(343, 360, "...DAD?", WHITE, 46)
        + V(360, 400, "MEGA CHARIZAAAARD X!!!", CYAN, 78)
        + V(400, 428, "MISSED! HE'S TOO FAST NOW!!", ORG, 60)
        + V(428, 447, "DRAGON CLAAAAW!!!", RED, 78)
        + V(447, 465, "THAT'S FOR HIS WING!!", ORG, 64)
        + V(465, 485, "HA! NOT THIS TIME!!", YEL, 62)
        + V(485, 514, "RIGHT IN THE BELLYYYY!!!", RED, 74)
        + V(514, 543, "HE'S STILL STANDING?!", PUR, 54)
        + V(543, 565, "LEFT! RIGHT! KEEP GOING!!", YEL, 60)
        + V(565, 592, "BURN IT ALL DOWNNNN!!!", CYAN, 80)
        + V(592, 614, "NOW THAT'S A BIG ROAR!!", ORG, 64)
        + V(614, 643, "WHERE'S HE GOING?", WHITE, 50)
        + V(643, 671, "WOW... THAT'S MY DAD UP THERE.", WHITE, 46)
        + V(671, 690, "ONE LAST HIT...", CYAN, 52)
        + V(690, 714, "BLUE FLARE BLIIIITZ!!!", RED, 78)
        + V(714, 743, "HE'S NOT SMILING ANYMORE.", PUR, 52)
        + V(743, 768, "GOOOOOO, DAAAAAD!!!", YEL, 76)
        + V(768, 782, "TAKE THAAAAT!!!", RED, 82)
        + V(782, 825, "BYE BYE, TYRANITAR!!", ORG, 64)
        + V(825, 866, "DON'T TOUCH MY FAMILY AGAIN.", WHITE, 50)
        + V(866, 885, "WE DID IT, DAD!", ORG, 56)
        + V(885, 929, "THAT'S MY DAAAAAAD!!!", YEL, 80)
        + V(929, 949, "RAWR! LIKE THAT, DAD?", ORG, 54)
        + V(949, 972, "...HE SAID I WAS BRAVE.", WHITE, 46)
        + V(972, None, "DAD ALWAYS COMES HOME.", ORG, 50))
PREVIEW = [round(O(n / 30), 2) for n in (4, 20, 60, 80, 105, 130, 170, 200, 252, 295, 320, 380, 422, 440, 470, 498, 528, 560, 582, 605, 630, 660, 682, 692, 708, 738, 755, 775, 800, 850, 878, 910, 940, 965, 995)]
CAM = "frame"
FRAMING = [(c[0], "wide") for c in _B["CUTS"]]
