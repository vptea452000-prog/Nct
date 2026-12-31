"""RayquazaMG #31 (Chuyện của Cubone, phần 3/3) — QUAY NGANG ĐẦY MÀN 9:16, đậm màu, 60 khung/giây, nhòe chuyển động, làm nét bằng bộ chuyên anime. Video câm.
Giọng kể = NGƯỜI MẸ (Marowak), cả sau khi mất vẫn ở bên con dưới hình con bướm vàng. "THE SKULL FITS NOW." và câu cuối về con bướm khép lại phần 1.
  python3 tools/render_fast.py shorts/vivid_se_cubone_mom3.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE31_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se31")
BASE = f"{ROOT}/shorts/se_cubone_mom3.py"
_B = runpy.run_path(BASE); O = _B["at_src"]
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se31_cubone_mom3.mp4"
LANDSCAPE = True
T0, TAIL = 0.0, _B["TAIL"]
T1 = _B["END"] + TAIL
MARGIN, PANEL_CY, FULL = 0, 540, False
STYLE = "vivid"
STYLE_OPTS = dict(sat=1.18, con=1.06, gamma=0.86, clahe=1.6,
                  subject=dict(sat=1.1, val=1.0, models=("isnet-anime", "u2netp")))   # cảnh đêm xanh vốn đã đậm → nâng sáng, tăng màu vừa để trời không gắt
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


TEXT = (V(0, 21, "YOU HEAR ME, DON'T YOU?", WHITE, 48)
        + V(21, 62, "I'M STILL HOLDING YOU.", WHITE, 50)
        + V(62, 90, "NOW GET UP.", WHITE, 56)
        + V(90, 119, "THAT'S IT. ON YOUR FEET.", WHITE, 50)
        + V(119, 146, "WHAT'S THAT LIGHT?", CYAN, 52)
        + V(146, 168, "OH. IT'S TIME.", WHITE, 50)
        + V(168, 190, "GROW, BABY! GROOOOOW!!!", YEL, 74)
        + V(190, 218, "HE'S BIGGER THAN MEEEE!!!", ORG, 72)
        + V(218, 237, "ALOLAN MAROWAAAAK!!!", CYAN, 80)
        + V(237, 262, "THE SKULL FITS NOW.", WHITE, 50)
        + V(262, 289, "IS THAT BONE ON FIRE?!", YEL, 60)
        + V(289, 314, "SPIN IT! SPIIIIN IT!!!", YEL, 72)
        + V(314, 329, "DUUUUCK!!", RED, 74)
        + V(329, 346, "SHADOW BOOOONE!!!", PUR, 78)
        + V(346, 369, "TELL THEM WHO RAISED YOU!!!", RED, 66)
        + V(369, 390, "BYE-BYE, BIRDIE!!", YEL, 62)
        + V(390, 411, "TWO MORE. GO GET THEM!!", WHITE, 56)
        + V(411, 434, "FLARE BLIIIITZ!!!", CYAN, 82)
        + V(434, 456, "I TAUGHT HIM THAT ONE!!", ORG, 60)
        + V(456, 474, "...NOT THE FIRE PART.", WHITE, 48)
        + V(474, 499, "ALL THREE. JUST LIKE THAT DAY.", WHITE, 50)
        + V(499, 527, "THAT LOOK. THAT'S MY LOOK.", WHITE, 52)
        + V(527, 554, "STONE EEEEEDGE!!!", RED, 82)
        + V(554, 583, "LOOK UP, BIRDIES.", WHITE, 52)
        + V(583, 599, "TOO LATE!!", YEL, 64)
        + V(612, 634, "NOBODY TOUCHES MY FAMILYYYY!!!", RED, 68)
        + V(634, 652, "...AND STAY GONE.", WHITE, 48)
        + V(652, 694, "IT'S OVER. PUT THE FIRE OUT.", WHITE, 48)
        + V(694, 715, "YOU KEPT HER SAFE.", WHITE, 48)
        + V(715, 740, "I'M SO PROUD OF YOU.", ORG, 50)
        + V(746, None, "KEEP LOOKING FOR BUTTERFLIES, OKAY?", YEL, 50))
PREVIEW = [round(O(n / 30), 2) for n in (10, 45, 75, 130, 200, 245, 275, 300, 335, 355, 420, 440, 495, 520, 570, 620, 680, 725, 770)]
CAM = "frame"
FRAMING = [(c[0], "wide") for c in _B["CUTS"]]
