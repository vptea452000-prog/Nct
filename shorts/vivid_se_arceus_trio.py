"""RayquazaMG #11 (Arceus vs Dialga, Palkia, Giratina) — kiểu hiện hành: giữ hình gốc, chỉ đậm màu + nét,
nhanh/chậm từng cảnh + cắt đoạn thừa (SCENES trong se_arceus_trio.py), chữ kiểu bình luận viên trận đấu. Video câm, ≤ 1 phút.
  python3 tools/manga_video.py shorts/vivid_se_arceus_trio.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE11_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se11")
BASE = f"{ROOT}/shorts/se_arceus_trio.py"
_B = runpy.run_path(BASE)
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se11_arceus_trio.mp4"
T0 = 0.0
TAIL = 0.6
T1 = _B["END"] + TAIL
MARGIN = 0
PANEL_CY = 1010                          # nguồn 4:5 → hình cao 1350, hạ xuống để dải chữ trên đủ chỗ
BG = "blur"
FULL = False
STYLE = "vivid"
STYLE_OPTS = dict(sat=1.3, con=1.06, gamma=0.96, clahe=1.6,
                  subject=dict(sat=1.35, val=0.92, models=("isnet-anime", "u2netp")))   # nhân vật đậm màu hơn nền
ESRGAN = True
ESRGAN_FULL = False
SHARPEN = 0.6
CHANNEL = "@RayquazaMG"
WHITE, RED, YEL, CYAN, GRN, PUR = (250, 250, 250), (235, 40, 40), (255, 214, 60), (110, 225, 255), (90, 235, 130), (200, 120, 255)
H1, H2 = 118, 228
S = [c[0] for c in _B["CUTS"]] + [_B["END"]]   # giây bắt đầu từng phân cảnh trên video ra


def L(a, b, l1, c1=WHITE, l2=None, c2=WHITE, s1=104, s2=96, d=0.45):
    g = [{"from": a, "to": b, "top": H1, "items": [{"text": l1, "size": s1, "color": c1}]}]
    if l2: g.append({"from": round(a + d, 2), "to": b, "top": H2, "items": [{"text": l2, "size": s2, "color": c2}]})
    return g


# chữ bình luận trận đấu
TEXT = (L(0.0, S[1], "LADIES AND GENTLEMEN...", WHITE, "ARCEUS VS THE CREATION TRIO!", YEL, s1=96, s2=84, d=0.7)
        + L(S[1], S[2], "DIALGA, PALKIA, GIRATINA", CYAN, "ALL POWERING UP!", WHITE, s1=92, s2=96)
        + L(S[2], S[3], "GIRATINA TAKES", RED, "TO THE SKY!", WHITE)
        + L(S[3], S[4], "ARCEUS SWITCHES TYPES", YEL, "WITH ITS PLATES!", WHITE, s1=96)
        + L(S[4], S[5], "JUDGMENT", YEL, "FROM THE HEAVENS!!", WHITE, s1=124, d=0.5)
        + L(S[5], S[6], "GIRATINA", RED, "TAKES A HIT!", WHITE, d=0.3)
        + L(S[6], S[7], "DIALGA ROARS BACK!", CYAN, s1=110)
        + L(S[7], S[8], "PALKIA JOINS IN", PUR, "IT'S 3 ON 1!", RED, d=0.4)
        + L(S[8], S[9], "SHADOW FORCE...", RED, "ARCEUS IS SURROUNDED", WHITE, s2=92)
        + L(S[9], S[10], "ROAR OF TIME!", CYAN, "SPACIAL REND!", PUR, s1=110, s2=110, d=0.9)
        + L(S[10], S[11], "ARCEUS ISN'T", WHITE, "EVEN FLINCHING", YEL)
        + L(S[11], S[12], "ARCEUS RISES", YEL, "ABOVE THEM ALL", WHITE, d=0.6)
        + L(S[12], S[13], "DIALGA CHARGES", CYAN, "FULL POWER!", WHITE, d=0.5)
        + L(S[13], S[14], "THE GROUND SHATTERS!", WHITE, s1=104)
        + L(S[14], S[15], "A BARRIER?!", YEL, "GIRATINA SLICES THROUGH!", RED, s1=110, s2=88, d=0.6)
        + L(S[15], S[16], "ALL THREE", WHITE, "AT ONCE!!", RED, s1=110, s2=120, d=0.4)
        + L(S[16], S[17], "WHAT A COMBO", YEL, "FROM THE TRIO!", WHITE)
        + L(S[17], S[18], "THE FIGHT MOVES", WHITE, "INTO THE CLOUDS!", CYAN)
        + L(S[18], S[19], "ALL-OUT ATTACK!", RED, "NOBODY'S HOLDING BACK", WHITE, s1=110, s2=90)
        + L(S[19], S[20], "ARCEUS SHINES", YEL, "LIKE THE SUN...", WHITE, d=0.6)
        + L(S[20], S[20] + 1.5, "FINAL JUDGMENT!!!", YEL, s1=118)
        + L(S[20] + 1.5, None, "WHAT A BATTLE!", YEL, "WHO WON? COMMENT BELOW", WHITE, s1=110, s2=88, d=0.6))
PREVIEW = sorted([round((S[i] + S[i + 1]) / 2, 2) for i in range(len(S) - 1)])
CAM = "frame"
FRAMING = [(c[0], sc[3]) for c, sc in zip(_B["CUTS"], _B["SCENES"])]
REUSE_TH = 0.3
