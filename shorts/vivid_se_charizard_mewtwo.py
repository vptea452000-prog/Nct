"""RayquazaMG #23 (Charizard vs Mewtwo) — QUAY NGANG ĐẦY MÀN 9:16 (hình + chữ xoay 90°), đậm màu, 60 khung/giây, làm nét bằng bộ chuyên anime. Video câm.
Chữ nhỏ như phụ đề sát mép dưới, mỗi lúc một dòng.
Lời bình của người huấn luyện Charizard: can không được → hò hét ra đòn → nó ngã, van xin dừng → "GET UP, BUDDY..." → nó đứng dậy cháy rực → nổ → thấy nó vẫn đứng trên đồi.
  python3 tools/render_fast.py shorts/vivid_se_charizard_mewtwo.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE23_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se23")
BASE = f"{ROOT}/shorts/se_charizard_mewtwo.py"
_B = runpy.run_path(BASE); O = _B["at_src"]
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se23_charizard_mewtwo.mp4"
LANDSCAPE = True
T0, TAIL = 0.0, _B["TAIL"]
T1 = _B["END"] + TAIL
MARGIN, PANEL_CY, FULL = 0, 540, False
STYLE = "vivid"
STYLE_OPTS = dict(sat=1.24, con=1.05, gamma=0.84, clahe=1.6,
                  subject=dict(sat=1.08, val=1.0, models=("isnet-anime", "u2netp")))   # núi đá tối, trời xanh xám → nâng sáng; Charizard vốn đã cam đậm → tăng nhẹ, quá tay sẽ thành đỏ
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


TEXT = (V(0, 39, "CHARIZARD... THAT'S MEWTWO.", WHITE, 48)
        + V(39, 66, "DON'T YOU DARE.", WHITE, 52)
        + V(66, 124, "...AND THERE HE GOES.", ORG, 52)
        + V(124, 174, "SLOW DOWN! SLOW DOOOWN!!", YEL, 62)
        + V(174, 197, "ONE INCH. JUST ONE MORE INCH...", WHITE, 46)
        + V(197, 223, "HIT HIM! HIT HIM! TAIL!!", ORG, 60)
        + V(223, 245, "MEWTWO'S USING ONE HAND?!", PUR, 56)
        + V(245, 278, "OKAY. DROP ON HIM, THEN!", ORG, 54)
        + V(278, 303, "TAKE THAAAAT!!!", YEL, 78)
        + V(303, 324, "...STILL ONE HAND.", WHITE, 46)
        + V(324, 358, "OH, NOW HE'S MAD.", ORG, 56)
        + V(358, 397, "BURN IT AAAALL!!!", RED, 74)
        + V(397, 450, "MEWTWO'S JUST... STANDING IN IT.", PUR, 50)
        + V(450, 477, "DID HE JUST BEND FIRE?!", PUR, 58)
        + V(477, 507, "WHY IS THE VALLEY FLOATING?", WHITE, 50)
        + V(507, 529, "BUDDY, MOOOOVE!!!", YEL, 72)
        + V(529, 579, "UNDER IT! OVER IT! THROUGH IT!!", YEL, 58)
        + V(579, 597, "IS HE SMILING?!", ORG, 54)
        + V(597, 624, "THAT'S MY CRAZY LIZARD!!", ORG, 60)
        + V(624, 645, "ABOVE YOU. ABOVE YOU!!", RED, 62)
        + V(645, 674, "SPIN AND HIT BACK!!!", ORG, 66)
        + V(674, 695, "WHO GOT WHO?!", WHITE, 62)
        + V(695, 722, "NO... HE'S FALLING.", WHITE, 48)
        + V(722, 772, "MEWTWO ISN'T EVEN TIRED.", PUR, 48)
        + V(772, 827, "PLEASE. THAT'S ENOUGH...", WHITE, 48)
        + V(827, 850, "NO, NO, NO, NOOOO!!!", RED, 70)
        + V(850, 880, "STOP IT!! HE'S DOWN!!!", RED, 72)
        + V(880, 911, "...BUDDY?", WHITE, 44)
        + V(911, 931, "GET UP. PLEASE.", WHITE, 46)
        + V(931, 957, "THAT'S IT. GET UP!!", ORG, 60)
        + V(957, 980, "ROOOOOAAAAR!!!", RED, 78)
        + V(980, 1006, "THE WHOLE MOUNTAIN CAUGHT FIRE!!", ORG, 56)
        + V(1006, 1033, "LOOK AT HIM BUUUURN!!!", YEL, 70)
        + V(1033, 1058, "EVERYTHING YOU'VE GOT LEFT...", WHITE, 50)
        + V(1058, 1086, "ONE SHOT, BUDDY.", ORG, 50)
        + V(1086, 1126, "I'M RIGHT HERE...", WHITE, 46)
        + V(1126, 1147, "LET IT GOOOO!!!", YEL, 74)
        + V(1147, 1174, "PUSH! PUSH! PUUUUSH!!!", RED, 74)
        + V(1174, 1203, "CHARIZAAAARD!!!", YEL, 78)
        + V(1203, 1248, "I CAN'T SEE HIM ANYWHERE...", WHITE, 46)
        + V(1248, None, "...HE'S STILL STANDING.", ORG, 52))
PREVIEW = [round(O(n / 30), 2) for n in (12, 30, 50, 80, 110, 128, 150, 166, 185, 204, 220, 236, 256, 272, 279, 283, 300, 330, 350, 366, 392, 404, 428, 444, 458, 474, 490, 498, 520, 536, 560, 574, 583, 592, 604, 640,
                                         648, 660, 671, 676, 681, 687, 705, 740, 756, 800, 824, 830, 846, 862, 900, 936, 955, 965, 984, 1000, 1012, 1024, 1050, 1070, 1080, 1092, 1104, 1120, 1140, 1150, 1165, 1176, 1181, 1195, 1230, 1265)]
CAM = "frame"
FRAMING = [(c[0], "wide") for c in _B["CUTS"][:-1]] + [(_B["AT"]["last"], (2.2, 0.23, 0.42))]   # cảnh cuối: đặt khung gần (đứng yên) để thấy rõ Charizard trên đồi
REUSE_TH = 0.3
