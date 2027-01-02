"""RayquazaMG #19 (Rayquaza vs Deoxys, đổi dạng) — giữ hình gốc, đậm màu + nét, dựng thẳng 60 khung/giây. Video câm.
Lời bình của một người xem: buồn cười khi bị nuốt → choáng vì đổi dạng → thót tim lúc rượt đuổi → "THERE'S NOWHERE TO RUN" đáp lại "THEN DON'T RUN" → vỡ khiên, lặng đi → hỏi người xem dạng kế tiếp.
  python3 tools/render_fast.py shorts/vivid_se_rayquaza_deoxys_forms.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE19_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se19")
BASE = f"{ROOT}/shorts/se_rayquaza_deoxys_forms.py"
_B = runpy.run_path(BASE)
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se19_rayquaza_deoxys.mp4"
T0 = 0.0
TAIL = 0.9
T1 = _B["END"] + TAIL
MARGIN = 0
PANEL_CY = 1010                          # nguồn 4:5 → hình cao 1350, hạ xuống để dải chữ trên đủ chỗ
BG = "blur"
FULL = False
STYLE = "vivid"
STYLE_OPTS = dict(sat=1.3, con=1.06, gamma=0.88, clahe=1.6,
                  subject=dict(sat=1.2, val=1.0, models=("isnet-anime", "u2netp")))   # cảnh đêm: nâng sáng, giữ Deoxys màu cam (không ngả đỏ)
ESRGAN = True
ESRGAN_FULL = False
SHARPEN = 0.6
CHANNEL = "@RayquazaMG"
WHITE, RED, YEL, CYAN, GRN, PUR = (250, 250, 250), (255, 78, 62), (255, 214, 60), (110, 225, 255), (90, 235, 130), (200, 120, 255)
H1, H2 = 118, 228
S = [c[0] for c in _B["CUTS"]] + [_B["END"]]
O = _B["at_src"]


def V(a, b, *lines):
    """lời bình từ giây gốc a đến b; mỗi dòng (chữ, màu, cỡ[, giây gốc hiện ra])."""
    f, to = O(a), (None if b is None else O(b)); g = []; y = H1
    for ln in lines:
        g.append({"from": O(ln[3]) if len(ln) > 3 else f, "to": to, "top": y, "items": [{"text": ln[0], "size": ln[2], "color": ln[1]}]}); y = H2
    return g


TEXT = (V(0.0, 1.5, ("WHO WOKE UP RAYQUAZA?", WHITE, 94))
        + V(1.5, 3.0667, ("DEOXYS... THAT'S A MOUTH.", YEL, 92))
        + V(3.0667, 3.6667, ("GULP.", RED, 128))
        + V(3.6667, 4.8333, ("WAIT, IT'S OUTSIDE?!", CYAN, 108))
        + V(4.8333, 5.9, ("BOOM! BOOM! BOOM!!", PUR, 124))
        + V(5.9, 7.5667, ("THAT'S ONE LONG DRAGON...", WHITE, 88), ("AND IT'S COMING FAST!!", YEL, 102, 6.75))
        + V(7.5667, 8.5667, ("JUUUUMP!!!", CYAN, 150))
        + V(8.5667, 9.2333, ("PHEW...", WHITE, 92))
        + V(9.2333, 10.7667, ("RAYQUAZA'S CHARGING UP...", GRN, 90))
        + V(10.7667, 11.4667, ("HYPER BEEEEAM!!!", GRN, 142))
        + V(11.4667, 13.1333, ("IT CHANGED SHAPE?!", PUR, 106), ("SPEED FORM. BYE!!", CYAN, 106, 12.3))
        + V(13.1333, 14.1, ("A HOLE IN THE CLOUDS!!", GRN, 100))
        + V(14.1, 14.8333, ("STRAIGHT THROUGH IT!!", CYAN, 104))
        + V(14.8333, 17.0667, ("DOWN... DOWN... DOWN...", WHITE, 90), ("IT'S RIGHT ON YOUR TAIL!!", GRN, 96, 15.9))
        + V(17.0667, 18.7333, ("DON'T TOUCH THE DRAGON...", WHITE, 90))
        + V(18.7333, 19.8, ("RIGHT IN THE BELLY!!!", PUR, 112))
        + V(19.8, 20.4, ("IT GRABBED IT?!", GRN, 118))
        + V(20.4, 21.4, ("THE SKY'S ON FIRE...", WHITE, 94))
        + V(21.4, 22.0667, ("DRACO METEOR!!!", RED, 138))
        + V(22.0667, 23.7333, ("NOT THE MOUNTAIN!!", YEL, 112))
        + V(23.7333, 25.2, ("RUN, DEOXYS, RUN!!", CYAN, 110))
        + V(25.2, 25.9333, ("KABLAAAAM!!!", RED, 148))
        + V(25.9333, 27.6, ("STUCK THE LANDING!", CYAN, 102))
        + V(27.6, 29.8333, ("UH... THE GROUND IS SHAKING.", WHITE, 84), ("IT'S EATING THE GROUND!!", GRN, 98, 28.5))
        + V(29.8333, 30.6, ("IT'S GAINING ON YOU...", WHITE, 94))
        + V(30.6, 31.5, ("WHAT IS THAT WAVE?!", RED, 112))
        + V(31.5, 33.7333, ("THERE'S NOWHERE TO RUN...", WHITE, 88))
        + V(33.7333, 35.4333, ("THEN DON'T RUN.", YEL, 98), ("IT'S CHANGING AGAIN!!", PUR, 104, 34.5))
        + V(35.4333, 36.4, ("DEFENSE FORM!!!", CYAN, 136))
        + V(36.4, 37.1, ("SHIELD UP!!", CYAN, 124))
        + V(37.1, 38.8, ("HOLD IT... HOLD IT!!!", YEL, 114))
        + V(38.8, 39.3667, ("OH NO. CRACKS.", WHITE, 98))
        + V(39.3667, 39.9333, ("SHATTERED!!!", RED, 148))
        + V(39.9333, 41.6, ("DIG YOUR FEET IN!!!", YEL, 112))
        + V(42.2, 43.8, ("...DEOXYS?", WHITE, 84))
        + V(43.8, 45.4667, ("THE KING OF THE SKY...", GRN, 94))
        + V(45.4667, 46.2, ("IT'S STILL UP!!", CYAN, 112))
        + V(46.2, None, ("WHICH FORM IS NEXT?!", PUR, 110)))
PREVIEW = [round(O(s), 2) for s in (.8, 1.8, 2.8, 3.3, 4.3, 5.0, 6.3, 7.2, 8.2, 8.45, 8.9, 9.9, 10.9, 11.7, 12.0, 12.8, 13.4, 14.3, 15.1, 16.4, 17.7, 19.3, 20.2, 20.9, 21.6, 22.4, 23.3, 24.2, 25.15, 25.5, 26.4,
                                    28.0, 29.0, 30.2, 31.0, 32.8, 34.0, 34.7, 36.2, 36.8, 37.9, 39.1, 39.45, 39.8, 40.3, 41.3, 42.9, 45.0, 45.8, 46.7)]
CAM = "frame"
FRAMING = [(c[0], "wide") for c in _B["CUTS"]]
REUSE_TH = 0.3
