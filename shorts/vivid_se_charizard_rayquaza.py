"""RayquazaMG #12 (Mega Charizard X vs Rayquaza) — kiểu hiện hành: giữ hình gốc, chỉ đậm màu + nét,
nhanh/chậm từng cảnh + cắt đoạn thừa (SCENES trong se_charizard_rayquaza.py), chữ kiểu bình luận viên trận đấu. Video câm. Xong thì nội suy 60 khung/giây (tools/smooth_fps.py).
  python3 tools/manga_video.py shorts/vivid_se_charizard_rayquaza.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE12_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se12")
BASE = f"{ROOT}/shorts/se_charizard_rayquaza.py"
_B = runpy.run_path(BASE)
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se12_charizard_rayquaza.mp4"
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
H = S[7]                                    # cảnh H dài (tốc độ 1,1): nổ → quấn quanh → lốc xoáy
TEXT = (L(0.0, S[1], "WELCOME TO THE SKY ARENA!", WHITE, "CHARIZARD X VS RAYQUAZA!", CYAN, s1=88, s2=90, d=0.7)
        + L(S[1], S[2], "RAYQUAZA STRIKES FIRST!", GRN, "WHAT A COLLISION!", WHITE, s1=96, d=0.8)
        + L(S[2], S[3], "WHERE DID IT GO...?", WHITE, "BLUE FLARE CHARGING!", CYAN, s1=100, s2=96, d=0.6)
        + L(S[3], S[4], "POINT-BLANK HIT!!", CYAN, s1=112)
        + L(S[4], S[5], "RAYQUAZA HITS BACK", GRN, "CHARGING UP...", YEL, s1=100, d=0.7)
        + L(S[5], S[6], "DRACO METEOR!!", YEL, s1=124)
        + L(S[6], S[7], "CHARIZARD DODGES...", CYAN, "NOT THIS ONE!", RED, d=1.0)
        + L(H, H + 1.5, "BOOM!! DIRECT HIT!", RED, s1=112)
        + L(H + 1.5, H + 4.7, "RAYQUAZA COILS IN", GRN, "NO ESCAPE!", WHITE, d=0.5)
        + L(H + 4.7, S[8], "A TWISTER?!", WHITE, s1=120)
        + L(S[8], S[9], "CHARIZARD BREAKS FREE!", CYAN, s1=96)
        + L(S[9], S[10], "NECK AND NECK!", WHITE, "WHAT SPEED!!", YEL, s1=110, s2=110, d=0.5)
        + L(S[10], S[11], "RAYQUAZA FIRES...", GRN, "HYPER BEAM!!", YEL, s2=116, d=0.5)
        + L(S[11], S[12], "FLAME VS BEAM!", CYAN, "WHO BREAKS FIRST?!", WHITE, s1=110, d=0.7)
        + L(S[12], S[13], "CHARIZARD SURVIVES!", CYAN, s1=104)
        + L(S[13], S[14], "RAYQUAZA GOES AGAIN!", GRN, "LOCKED ON...", WHITE, s1=100, d=0.6)
        + L(S[14], S[15], "IT BLASTS THROUGH!", CYAN, "STRAIGHT UP!", WHITE, d=0.8)
        + L(S[15], S[16], "THIS IS IT...", WHITE, "EVERYTHING ON THE LINE!", YEL, s2=88, d=0.6)
        + L(S[16], S[17], "MAXIMUM IMPACT!!!", RED, s1=118)
        + L(S[17], S[18], "...", WHITE, "IS IT OVER?", WHITE, d=0.5)
        + L(S[18], None, "WHAT A BATTLE!", YEL, "WHO WON? COMMENT BELOW", WHITE, s1=110, s2=88, d=0.6))
PREVIEW = sorted([round((S[i] + S[i + 1]) / 2, 2) for i in range(len(S) - 1)])
CAM = "frame"
FRAMING = [(c[0], sc[3]) for c, sc in zip(_B["CUTS"], _B["SCENES"])]
REUSE_TH = 0.3
