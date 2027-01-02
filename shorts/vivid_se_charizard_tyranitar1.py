"""RayquazaMG #24 (Charizard vs Tyranitar, phần 1) — QUAY NGANG ĐẦY MÀN 9:16, đậm màu, 60 khung/giây, nhòe chuyển động, làm nét bằng bộ chuyên anime. Video câm.
Giọng kể = CHARMANDER CON nói về bố: khoe bố → sợ → hò hét → "HE'S ALWAYS OKAY." → bố gục ("HIS FIRE IS SO SMALL...") → "NOW IT'S MY TURN." → "WILL HE MAKE IT? PART 2...". Phần 2 giữ giọng này.
  python3 tools/render_fast.py shorts/vivid_se_charizard_tyranitar1.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE24_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se24")
BASE = f"{ROOT}/shorts/se_charizard_tyranitar1.py"
_B = runpy.run_path(BASE); O = _B["at_src"]
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se24_charizard_tyranitar1.mp4"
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


TEXT = (V(0, 46, "THAT'S MY DAD.", ORG, 56)
        + V(46, 89, "HE ALWAYS COMES HOME.", WHITE, 50)
        + V(89, 131, "DAD! DAD! YOU'RE BACK!!", YEL, 60)
        + V(131, 160, "SHOW ME THE BIG ROAR!", YEL, 58)
        + V(160, 187, "MY TURN! IT'S MY TURN!", ORG, 54)
        + V(187, 209, "RAAAWR!!", ORG, 64)
        + V(209, 246, "...HE SAID I DID GOOD.", WHITE, 46)
        + V(246, 274, "HUH? WHY ARE THE ROCKS SHAKING?", WHITE, 50)
        + V(274, 302, "DAD... SOMETHING BIG IS COMING.", WHITE, 50)
        + V(302, 330, "TYRANITAAAAR!!!", RED, 78)
        + V(330, 359, "DAD GOT IN FRONT OF US.", ORG, 54)
        + V(359, 393, "BE CAREFUL, DAD!!", YEL, 60)
        + V(393, 428, "SHOW HIM THE BIG ROAR!!", ORG, 64)
        + V(428, 462, "BURN HIM UUUUP!!!", RED, 76)
        + V(462, 488, "MORE, DAD! MORE!!", YEL, 66)
        + V(488, 537, "IT DOESN'T EVEN HURT HIM...", PUR, 50)
        + V(537, 572, "TOO SLOW! MY DAD CAN FLY!!", ORG, 60)
        + V(572, 601, "HERE HE COOOOMES!!", YEL, 68)
        + V(601, 631, "SLAAAASH!!!", RED, 78)
        + V(631, 654, "AND ANOTHER ONE!!!", ORG, 70)
        + V(654, 676, "WHY IS HE SMILING...", PUR, 48)
        + V(676, 706, "OH! OH! THIS IS THE BIG ONE!!", YEL, 62)
        + V(706, 747, "FLARE BLIIIITZ!!!", RED, 78)
        + V(747, 778, "GO THROUGH HIIIIM!!!", ORG, 74)
        + V(778, 806, "DID YOU SEE THAT?! THAT'S MY DAD!!", ORG, 60)
        + V(806, 831, "DAD, LOOK OUT!!", RED, 70)
        + V(831, 847, "DAAAAD!!!", RED, 78)
        + V(847, 885, "HE'S OKAY. HE'S ALWAYS OKAY.", WHITE, 48)
        + V(885, 920, "HE LOOKED BACK AT US...", WHITE, 46)
        + V(920, 953, "...AND WENT RIGHT BACK IN!!", ORG, 64)
        + V(953, 991, "HE'S SINKING! DAD WON!!", YEL, 64)
        + V(991, 1020, "...WHY IS THE MOUNTAIN MOVING?", PUR, 50)
        + V(1020, 1056, "DUCK, DAD! DUCK!!", YEL, 66)
        + V(1056, 1077, "NOT HIS WING!!", RED, 68)
        + V(1077, 1098, "MOVE... PLEASE MOVE...", WHITE, 48)
        + V(1098, 1135, "DAAAADDYYYY!!!", RED, 80)
        + V(1135, 1179, "...DAD? WHERE ARE YOU?", WHITE, 46)
        + V(1179, 1222, "HE CAN'T LIFT HIS HEAD...", WHITE, 46)
        + V(1222, 1262, "HIS FIRE IS SO SMALL...", WHITE, 44)
        + V(1262, 1318, "I'M COMING! I'M COMING!!", YEL, 58)
        + V(1318, 1355, "WAKE UP, OKAY? WAKE UP...", WHITE, 48)
        + V(1355, 1384, "YOU ALWAYS GET UP...", WHITE, 46)
        + V(1427, 1471, "...HE'S HERE.", PUR, 48)
        + V(1471, 1494, "DAD PROTECTED ME.", WHITE, 50)
        + V(1494, 1528, "NOW IT'S MY TURN.", ORG, 58)
        + V(1528, 1547, "RAAAAAWR!!!", YEL, 72)
        + V(1547, 1576, "I'M NOT SCARED OF YOU!", ORG, 54)
        + V(1576, 1604, "...DAD? YOUR EYES ARE OPEN!", WHITE, 48)
        + V(1604, 1621, "HIS CLAWS MOVED!!", ORG, 64)
        + V(1621, 1644, "DAD, HURRYYYY!!!", RED, 78)
        + V(1644, None, "WILL HE MAKE IT? PART 2...", WHITE, 54))
PREVIEW = [round(O(n / 30), 2) for n in (20, 80, 160, 192, 230, 322, 350, 424, 497, 560, 608, 664, 735, 783, 838, 902, 962, 1008, 1066, 1160, 1245, 1300, 1370, 1410, 1460, 1512, 1552, 1595, 1640)] + [_B["END"] + 0.6]
CAM = "frame"
FRAMING = [(c[0], "wide") for c in _B["CUTS"]]
