"""RayquazaMG #27 (Hawlucha vs Scrafty, phần 2/3) — QUAY NGANG ĐẦY MÀN 9:16, đậm màu, 60 khung/giây, nhòe chuyển động, làm nét bằng bộ chuyên anime. Video câm.
Giọng kể = ÔNG BÌNH LUẬN VÕ ĐÀI bị trộm chuông (nối phần 1): "THAT'S THE BELL THIEF!!!" → "DON'T PUNCH THE BELL!!!" → "NEW HOOD. SAME THIEF." → "WHO GETS THE BELL? PART 3...".
  python3 tools/render_fast.py shorts/vivid_se_hawlucha_scrafty2.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE27_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se27")
BASE = f"{ROOT}/shorts/se_hawlucha_scrafty2.py"
_B = runpy.run_path(BASE); O = _B["at_src"]
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se27_hawlucha_scrafty2.mp4"
LANDSCAPE = True
T0, TAIL = 0.0, _B["TAIL"]
T1 = _B["END"] + TAIL
MARGIN, PANEL_CY, FULL = 0, 540, False
STYLE = "vivid"
STYLE_OPTS = dict(sat=1.28, con=1.06, gamma=0.88, clahe=1.6,
                  subject=dict(sat=1.18, val=1.0, models=("isnet-anime", "u2netp")))   # cảnh đêm xanh trầm → nâng sáng + đậm màu; Scrafty cam sẵn → tăng vừa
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


TEXT = (V(0, 18, "THAT'S THE BELL THIEF!!!", RED, 70)
        + V(18, 42, "WHO GAVE HIM A FORCE FIELD?!", ORG, 60)
        + V(42, 68, "RIGHT INTO THE BILLBOARD!!!", YEL, 68)
        + V(68, 100, "HE THINKS HE'S WON...", WHITE, 50)
        + V(100, 125, "SHOWOFF.", WHITE, 48)
        + V(125, 152, "MY BELL! IT'S RIGHT THERE!!", ORG, 62)
        + V(152, 170, "WHAT'S THAT REFLECTION?", PUR, 50)
        + V(170, 187, "UH-OH, THIEF!!", YEL, 64)
        + V(187, 208, "THE CHAMP IS BAAAACK!!!", RED, 76)
        + V(208, 238, "PURPLE MEANS HE'S ANGRY!!", PUR, 62)
        + V(238, 258, "NOT BACK IN THE PANTS!!", ORG, 62)
        + V(258, 280, "SLAP! KICK! POISON! OW!!", YEL, 60)
        + V(280, 300, "THAT CAN'T BE LEGAL!!", ORG, 60)
        + V(300, 319, "A FORCE FIELD? AGAIN?!", WHITE, 54)
        + V(319, 344, "NOT ANYMOOOORE!!!", RED, 76)
        + V(344, 363, "FACE, MEET ROOF.", YEL, 62)
        + V(363, 387, "KEEP SWINGING, CHAMP!!", YEL, 60)
        + V(387, 411, "WATCH HIS LEFT HAND...", PUR, 50)
        + V(411, 437, "DID HE JUST SPIT ON HIM?!", ORG, 64)
        + V(437, 455, "...OH, YOU'VE DONE IT NOW.", WHITE, 48)
        + V(455, 497, "IS THAT... MEGA EVOLUTION?!", CYAN, 62)
        + V(497, 530, "MEGA HAWLUCHAAAA!!!", YEL, 82)
        + V(530, 548, "LOOK AT THOSE MUSCLES!!", ORG, 60)
        + V(548, 572, "DON'T PUNCH THE BELL!!!", RED, 74)
        + V(572, 595, "WHY ARE HIS PANTS SPARKLING?!", PUR, 56)
        + V(595, 616, "WHY DO YOU WANT IT SO BAD?!", YEL, 58)
        + V(616, 637, "NO. NOT YOU TOO...", WHITE, 50)
        + V(637, 655, "MEGA SCRAFTYYYY!!!", CYAN, 82)
        + V(655, 674, "NEW HOOD. SAME THIEF.", WHITE, 52)
        + V(674, 695, "DODGE IT! NOW HIT HIM!!", YEL, 60)
        + V(695, 728, "I CAN'T EVEN CALL THIS ONE!!", ORG, 60)
        + V(728, 751, "BOOT TO THE HOOOOD!!!", RED, 74)
        + V(751, 781, "STAY DOWN! AND DROP THE BELL!!", ORG, 60)
        + V(781, 801, "HE'S GOT HIM! HE'S GOT HIM!!", YEL, 62)
        + V(801, 828, "LIFTOOOOFF!!!", RED, 80)
        + V(828, 847, "THAT'S... REALLY HIGH.", WHITE, 48)
        + V(847, 865, "PILEDRIVEEEER!!!", RED, 82)
        + V(865, 888, "MY INSURANCE WON'T COVER THIS!!", ORG, 56)
        + V(888, 911, "THEY'RE STILL GOING?!", PUR, 54)
        + V(911, 931, "FIRE! WATER! FEATHERS!!", YEL, 62)
        + V(931, 950, "OKAY. EVERYBODY BREATHE.", WHITE, 48)
        + V(950, 975, "NOPE! BACK TO PUNCHING!!", ORG, 62)
        + V(975, 1002, "SOMEBODY PAY THIS BIRD MORE!!", YEL, 60)
        + V(1002, 1021, "GUT SHOOOOT!!!", RED, 78)
        + V(1021, 1040, "...HE TRAPPED HIS ARM.", WHITE, 48)
        + V(1040, 1060, "LET GO! LET GO! LET GO!!", YEL, 66)
        + V(1060, 1081, "WHAT IS THIS MOVE?!", PUR, 60)
        + V(1081, 1102, "AAAND THEY'RE GONE.", WHITE, 50)
        + V(1102, 1124, "BLUE CLAWS NOW? SURE!!", CYAN, 58)
        + V(1124, 1142, "BLOCK ALL OF THEEEEM!!!", YEL, 68)
        + V(1142, 1160, "I'M OUT OF WORDS.", WHITE, 48)
        + V(1160, 1184, "THAT'S A CONSTRUCTION SITE!!", ORG, 60)
        + V(1184, 1208, "HARD HATS, GENTLEMEN!!", YEL, 58)
        + V(1208, 1227, "HE'S GOT HIM MID-AIR!!", CYAN, 62)
        + V(1227, 1245, "DOWN THEY GOOOO!!!", RED, 74)
        + V(1245, 1264, "IS MY BELL OKAY?", WHITE, 48)
        + V(1264, 1281, "WHO THREW A PILLAR?!", ORG, 60)
        + V(1281, 1302, "STRAIGHT THROUGH IT!!!", YEL, 66)
        + V(1302, 1320, "FIRE MEETS ICEEEE!!!", CYAN, 78)
        + V(1320, 1336, "BOTH OF THEEEEM!!!", RED, 80)
        + V(1336, 1352, "...NOBODY MOVE.", WHITE, 48)
        + V(1352, None, "WHO GETS THE BELL? PART 3...", WHITE, 54))
PREVIEW = [round(O(n / 30), 2) for n in (9, 30, 60, 100, 145, 178, 192, 212, 248, 330, 428, 475, 505, 540, 562, 576, 642, 657, 705, 805, 858, 1030, 1112, 1175, 1250, 1310, 1345)] + [_B["END"] + 0.6]
CAM = "frame"
FRAMING = [(c[0], "wide") for c in _B["CUTS"]]
