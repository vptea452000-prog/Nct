"""RayquazaMG #28 (Hawlucha vs Scrafty, phần 3/3) — QUAY NGANG ĐẦY MÀN 9:16, đậm màu, 60 khung/giây, nhòe chuyển động, làm nét bằng bộ chuyên anime. Video câm.
Giọng kể = ÔNG BÌNH LUẬN VÕ ĐÀI bị trộm chuông: hò hét → "MAN, WHAT'S SO SPECIAL ABOUT IT?" → "THAT'S NOT MY RING." → "...KIDS?" → "UNTIL WE CLOSED THE GATE." → "KEEP THE BELL, KIDS. IT'S ON ME." (khép trò đùa RENTED).
  python3 tools/render_fast.py shorts/vivid_se_hawlucha_scrafty3.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE28_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se28")
BASE = f"{ROOT}/shorts/se_hawlucha_scrafty3.py"
_B = runpy.run_path(BASE); O = _B["at_src"]
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se28_hawlucha_scrafty3.mp4"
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


TEXT = (V(0, 19, "HE'S CHARGING WHAAAAT?!", YEL, 66)
        + V(19, 40, "HYPER BEAAAAM!!!", RED, 82)
        + V(40, 62, "MOVE, CHAMP! MOOOOVE!!", YEL, 66)
        + V(62, 83, "SPIN, BIRD, SPIN!!", PUR, 64)
        + V(83, 108, "DRILL VERSUS BEAM!!!", RED, 74)
        + V(108, 146, "PUUUUSH! PUUUUUSH!!!", ORG, 74)
        + V(146, 169, "HE'S GOING THROUGH IT!!!", YEL, 70)
        + V(169, 189, "...I SHOULD STAND BACK.", WHITE, 48)
        + V(189, 216, "THERE GOES THE BUILDING!!!", RED, 72)
        + V(216, 240, "HELLO? ANYBODY ALIVE?", WHITE, 48)
        + V(240, 271, "SO TIRED. ALL THREE OF US.", WHITE, 46)
        + V(271, 307, "WAIT. HE'S CHECKING THE BELL.", WHITE, 46)
        + V(307, 343, "MAN, WHAT'S SO SPECIAL ABOUT IT?", PUR, 46)
        + V(343, 361, "NOPE! ONE MORE ROUND!!", YEL, 62)
        + V(361, 380, "DRAIN PUUUUNCH!!!", CYAN, 76)
        + V(380, 400, "ARE THEY HOLDING HANDS?!", ORG, 58)
        + V(400, 419, "THROUGH THE CEILING!!", YEL, 66)
        + V(419, 457, "NOBODY LET GO NOW...", WHITE, 50)
        + V(457, 482, "WHAT IS HE LOOKING AT?", PUR, 48)
        + V(482, 508, "FORGET IT! THEY'RE OFF AGAIN!!", YEL, 60)
        + V(508, 530, "SLASH! BLOCK! FLIP!!", CYAN, 64)
        + V(530, 551, "OH, THAT WAS DIRTY!!!", RED, 70)
        + V(551, 572, "THE CHAMP TAKES OFF!!", YEL, 62)
        + V(572, 594, "DROPKICK FROM SPAAAACE!!!", RED, 72)
        + V(594, 618, "SCALES? WINGS? BOTH?!", CYAN, 60)
        + V(618, 636, "HIS EYES JUST CHANGED...", WHITE, 50)
        + V(636, 665, "BRAVE BIIIIRD!!!", CYAN, 82)
        + V(665, 685, "WHY IS HE LAUGHING?!", PUR, 56)
        + V(685, 712, "HEAD SMAAAASH!!!", ORG, 82)
        + V(712, 728, "THIS IS IT, FOLKS!!!", YEL, 68)
        + V(728, 753, "WOOOOOOOW!!!", RED, 82)
        + V(753, 785, "...ACTUAL FIREWORKS.", WHITE, 48)
        + V(785, 803, "UH-OH. HE'S FALLING.", WHITE, 50)
        + V(803, 835, "THE BELL! CATCH THE BELL!!!", RED, 72)
        + V(835, 868, "HE CAUGHT IT!! AND... HIM?!", YEL, 60)
        + V(868, 894, "HE SAVED THE THIEF.", WHITE, 48)
        + V(894, 930, "CHAMP? THE STADIUM'S THAT WAY.", WHITE, 48)
        + V(930, 960, "WAIT. THAT'S NOT MY RING.", WHITE, 48)
        + V(960, 994, "WHO BUILT THIS?", PUR, 48)
        + V(994, 1023, "...KIDS?", WHITE, 50)
        + V(1023, 1052, "THEY'VE BEEN WAITING FOR HIM.", WHITE, 48)
        + V(1052, 1094, "HE TOOK IT FOR THEM.", WHITE, 52)
        + V(1094, 1135, "THEY ONLY NEEDED A BELL.", WHITE, 48)
        + V(1135, 1172, "THEY EVEN DREW THE MATCH.", WHITE, 48)
        + V(1172, 1207, "MY CHAMP... AND THEIR HERO.", ORG, 50)
        + V(1207, 1245, "THEY WATCHED FROM THE FENCE.", WHITE, 48)
        + V(1245, 1290, "EVERY SINGLE MATCH.", WHITE, 48)
        + V(1290, 1325, "UNTIL WE CLOSED THE GATE.", WHITE, 46)
        + V(1325, 1352, "I NEVER NOTICED.", WHITE, 46)
        + V(1352, None, "KEEP THE BELL, KIDS. IT'S ON ME.", ORG, 54))
PREVIEW = [round(O(n / 30), 2) for n in (8, 70, 130, 260, 300, 470, 650, 790, 850, 940, 1010, 1070, 1150, 1230, 1320, 1370)]
CAM = "frame"
FRAMING = [(c[0], "wide") for c in _B["CUTS"]]
