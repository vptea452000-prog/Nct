"""RayquazaMG #26 (Hawlucha vs Scrafty, phần 1/3) — QUAY NGANG ĐẦY MÀN 9:16, đậm màu, 60 khung/giây, nhòe chuyển động, làm nét bằng bộ chuyên anime. Video câm.
Giọng kể = ÔNG BÌNH LUẬN VÕ ĐÀI bị trộm mất CHUÔNG (trận hài): hô hào → "SIR? PLEASE DON'T TOUCH THE BELL." → vừa bình luận vừa đòi chuông, đồ gì cũng "RENTED" → "WILL I GET MY BELL BACK? PART 2...". Phần 2, 3 giữ giọng và trò đùa cái chuông.
  python3 tools/render_fast.py shorts/vivid_se_hawlucha_scrafty1.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE26_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se26")
BASE = f"{ROOT}/shorts/se_hawlucha_scrafty1.py"
_B = runpy.run_path(BASE); O = _B["at_src"]
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se26_hawlucha_scrafty1.mp4"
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


TEXT = (V(0, 24, "DING DING!! HERE WE GOOOO!!!", YEL, 68)
        + V(24, 70, "FROM THE SKYYYY... HAWLUCHAAAA!!!", RED, 74)
        + V(70, 88, "WHAT. AN. ENTRANCE!!!", ORG, 66)
        + V(88, 131, "THE CHAMP IS HERE, FOLKS!!", YEL, 62)
        + V(131, 174, "AND HIS CHALLENGER IS... UH...", WHITE, 52)
        + V(174, 200, "SIR? PLEASE DON'T TOUCH THE BELL.", WHITE, 50)
        + V(200, 224, "...HE PUT IT IN HIS PANTS.", WHITE, 46)
        + V(224, 251, "DON'T SHRUG AT ME! I SAW YOU!!", ORG, 58)
        + V(251, 275, "HE'S RUNNING!! GET MY BELL!!!", RED, 72)
        + V(275, 301, "SORRY! 'SCUSE US! SORRY!!", YEL, 58)
        + V(301, 321, "NOT THE POPCORN!!!", ORG, 66)
        + V(321, 346, "GET HIM! THAT BELL IS RENTED!!", YEL, 62)
        + V(346, 369, "WING ATTAAAACK!!!", RED, 78)
        + V(369, 388, "AND HE'S OUTTA HERE!!", YEL, 62)
        + V(388, 407, "A FLAGPOLE?! OH, COME ON!!", ORG, 60)
        + V(407, 426, "THEY'RE ON THE ROOF NOW.", WHITE, 50)
        + V(426, 455, "IS HE... BREAKDANCING?!", PUR, 54)
        + V(455, 478, "WAIT... IS THAT A DRAGON?!", CYAN, 60)
        + V(478, 502, "DRAGON TAAAAAIL!!!", CYAN, 78)
        + V(502, 532, "FISTS! ELBOWS! PANTS!!", YEL, 64)
        + V(532, 553, "OH NO. NOT THE HEAD...", WHITE, 48)
        + V(553, 571, "HEADBUUUUTT!!!", YEL, 80)
        + V(571, 589, "OW. I FELT THAT ONE.", WHITE, 48)
        + V(589, 610, "STOP SMILING. GIVE IT BACK.", ORG, 52)
        + V(610, 628, "WHERE'D THE CHAMP GO?!", YEL, 60)
        + V(628, 648, "LEFT? ...RIGHT?", WHITE, 48)
        + V(648, 670, "...UP. LOOK UP.", PUR, 50)
        + V(670, 701, "FLYING PREEEESS!!!", RED, 78)
        + V(701, 719, "BLOCKED BY HIS PANTS?!", ORG, 60)
        + V(719, 736, "RIGHT IN THE CHIN!!!", RED, 70)
        + V(736, 754, "CAREFUL WITH THE BELL!!", YEL, 60)
        + V(754, 779, "DID HE JUST SHED HIS SKIN?! EWW!!", PUR, 56)
        + V(779, 798, "...WHY ARE HIS EYES RED?", WHITE, 48)
        + V(798, 822, "NO. NO NO NO NO!!", ORG, 62)
        + V(822, 841, "SUCKER PUUUUNCH!!!", RED, 80)
        + V(841, 866, "LET GO OF MY CHAMPION!!", YEL, 64)
        + V(866, 889, "THE BANNER WAS RENTED TOO!!!", RED, 68)
        + V(889, 932, "...THEY LEFT THE STADIUM.", WHITE, 46)
        + V(932, 959, "SOMEBODY STOP THAT TRAIN!!", YEL, 62)
        + V(959, 982, "MORE DANCING. OF COURSE.", WHITE, 50)
        + V(982, 1002, "ARE HIS PANTS ON FIRE?!", CYAN, 62)
        + V(1002, 1023, "DIRECT HIIIIT!!!", CYAN, 78)
        + V(1023, 1060, "LOOK AT HIM. JUST STROLLING.", ORG, 52)
        + V(1060, 1082, "PSST. BEHIND YOU.", PUR, 50)
        + V(1082, 1101, "FIST MEETS WIIIING!!!", RED, 74)
        + V(1101, 1116, "HE JUMPED OFF!!", YEL, 62)
        + V(1116, 1132, "HIS FOOT IS ON FIRE!!!", ORG, 70)
        + V(1132, 1144, "BLAZE KIIIICK!!!", RED, 82)
        + V(1144, None, "WILL I GET MY BELL BACK? PART 2...", WHITE, 54))
TEXT[-2]["to"] += 0.3; TEXT[-1]["from"] += 0.3      # tiếng hét cuối lấn qua lúc hình đứng lại
PREVIEW = [round(O(n / 30), 2) for n in (7, 62, 120, 190, 228, 292, 356, 384, 436, 494, 535, 598, 690, 706, 758, 790, 828, 920, 953, 992, 1072, 1102, 1141)] + [_B["END"] + 0.6]
CAM = "frame"
FRAMING = [(c[0], "wide") for c in _B["CUTS"]]
