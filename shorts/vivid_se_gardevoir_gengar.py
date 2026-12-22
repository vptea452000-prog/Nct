"""RayquazaMG #13 (Mega Gardevoir vs Mega Gengar) — kiểu hiện hành: giữ hình gốc, chỉ đậm màu + nét,
nhanh/chậm từng cảnh + cắt đoạn thừa (SCENES trong se_gardevoir_gengar.py), chữ kiểu bình luận viên trận đấu. Video câm. Dưới 1 phút.
  python3 tools/render_fast.py shorts/vivid_se_gardevoir_gengar.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE13_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se13")
BASE = f"{ROOT}/shorts/se_gardevoir_gengar.py"
_B = runpy.run_path(BASE)
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se13_gardevoir_gengar.mp4"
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


# chữ bình luận trận đấu: X(tên cảnh đầu, tên cảnh kế tiếp sau đoạn chữ, …)
A = dict(_B["AT"], end=None)


def X(a, b, *k, **kw): return L(A[a], A[b], *k, **kw)


TEXT = (X("lake", "gengar", "MEGA GARDEVOIR", GRN, "VS MEGA GENGAR!", PUR, s1=112, s2=108, d=0.5)
        + X("gengar", "deflect", "GENGAR SNEAKS IN...", PUR, "SHADOW BALL!!", WHITE, s1=104, s2=108, d=1.0)
        + X("deflect", "mount", "SWATTED AWAY!", GRN, s1=116)
        + X("mount", "wave", "STRAIGHT THROUGH", WHITE, "3 MOUNTAINS?!", RED, s2=108, d=0.9)
        + X("wave", "grab", "GENGAR FROM THE DEEP!", PUR, "GARDEVOIR BLOCKS IT ALL!", GRN, s1=98, s2=88, d=1.5)
        + X("grab", "sea", "GOTCHA!", GRN, "PSYCHIC GRIP!", WHITE, s1=116, d=0.7)
        + X("sea", "crush", "THE SEA SPLITS OPEN!", CYAN, "HERE COME THE ROCKS!", WHITE, s1=100, s2=92, d=1.4)
        + X("crush", "grin", "CRUSHED!!!", RED, s1=128)
        + X("grin", "giant", "IS IT OVER...?", WHITE, "OH NO. THAT SMILE!", PUR, s2=100, d=0.8)
        + X("giant", "hold", "GENGAR GOES GIANT!", PUR, s1=108)
        + X("hold", "close", "GARDEVOIR HOLDS ON!", GRN, "WHAT POWER!!", YEL, s1=102, s2=108, d=0.8)
        + X("close", "hurl", "NOW IT'S UP CLOSE!", WHITE, "GENGAR LANDS ONE!", PUR, s2=100, d=1.5)
        + X("hurl", "cave", "INTO THE MOUNTAIN!", RED, s1=106)
        + X("cave", "hypno", "WATCH OUT...", WHITE, "BEHIND YOU!!", RED, s2=112, d=0.6)
        + X("hypno", "dream", "HYPNOSIS!!", YEL, s1=128)
        + X("dream", "eater", "WAIT... WHERE ARE WE?", WHITE, "SOMETHING'S WRONG", PUR, s1=96, s2=100, d=0.92)
        + X("eater", "awake", "DREAM EATER!!", PUR, s1=122)
        + X("awake", "sky", "IT'S ALL A DREAM!", WHITE, "GARDEVOIR KNOWS!", GRN, s2=100, d=0.5)
        + X("sky", "shatter", "POWER FROM THE SKY!", CYAN, "DIRECT HIT!!", YEL, s1=102, s2=112, d=1.41)
        + X("shatter", "rise", "THE DREAM SHATTERS!", WHITE, s1=102)
        + X("rise", "brawl", "GENGAR IS STILL UP!", PUR, s1=102)
        + X("brawl", "moon", "THEY'RE TRADING BLOWS!", WHITE, "TOO FAST TO FOLLOW!", YEL, s1=92, d=0.9)
        + X("moon", "charge", "THE MOON RISES...", CYAN, s1=108)
        + X("charge", "dark", "MOONBLAST", YEL, "IS CHARGING!", WHITE, s1=124, d=0.6)
        + X("dark", "clash", "GENGAR GOES ALL IN!", PUR, "MAX SHADOW BALL!", WHITE, s1=102, s2=100, d=0.9)
        + X("clash", "blast", "LIGHT VS SHADOW!", YEL, "WHO BREAKS FIRST?!", WHITE, s1=108, d=1.2)
        + X("blast", "last", "KABOOM!!!", RED, s1=132)
        + X("last", "final", "GENGAR WON'T QUIT!", PUR, "IT'S TRAPPED!!", GRN, s1=104, s2=108, d=1.0)
        + X("final", "down", "FINISHING BLOW!!!", YEL, s1=116)
        + X("down", "win", "GENGAR IS DOWN!", PUR, s1=112)
        + X("win", "end", "GARDEVOIR WINS!", GRN, "WHO'S NEXT? COMMENT!", WHITE, s1=112, s2=94, d=0.3))
PREVIEW = [round((S[i] + S[i + 1]) / 2 + 0.12, 2) for i in range(len(S) - 1)]
CAM = "frame"
FRAMING = [(c[0], "wide") for c in _B["CUTS"]]        # phim gốc đã đổi cỡ cảnh liên tục → giữ rộng, đủ hình
REUSE_TH = 0.3
