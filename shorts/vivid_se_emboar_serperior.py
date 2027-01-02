"""RayquazaMG #16 (Emboar vs Serperior) — giữ hình gốc, đậm màu + nét, dựng thẳng 60 khung/giây. Video câm.
Lời bình theo MẠCH CẢM XÚC (chủ kênh dặn 22/12/2026: "bình luận kiểu luồng cảm xúc vào, đừng kiểu máy móc"):
một người xem duy nhất náo nức → xót → bất ngờ → choáng ngợp → xin dừng → tưởng hết → bùng dậy → lo → dịu lại; câu sau nối câu trước, cỡ chữ theo âm lượng giọng.
  python3 tools/render_fast.py shorts/vivid_se_emboar_serperior.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE16_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se16")
BASE = f"{ROOT}/shorts/se_emboar_serperior.py"
_B = runpy.run_path(BASE)
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se16_emboar_serperior.mp4"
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


TEXT = (V(0.0, 2.0667, ("EMBOAR VS SERPERIOR...", WHITE, 94), ("MY CHILDHOOD IS SHAKING!", YEL, 90, 0.7))
        + V(2.0667, 3.4333, ("IT'S COMING! LOOK OUT!!", RED, 100))
        + V(3.4333, 4.2, ("RIGHT IN THE FACE!!", RED, 116))
        + V(4.2, 5.5, ("BUT SERPERIOR...", GRN, 96), ("GRABS THE ARM!!", GRN, 112, 4.75))
        + V(5.5, 6.55, ("HOLD ON TO THAT TREE...", WHITE, 90))
        + V(6.55, 7.5, ("IT RIPPED IT OUT?!", YEL, 116))
        + V(7.5, 8.2, ("UH OH...", WHITE, 92))
        + V(8.2, 10.1333, ("HOT! HOT! HOT!!", RED, 122), ("SLIDE, SLIDE, SLIDE!!", GRN, 100, 9.2))
        + V(10.1333, 11.0, ("OH, THAT'S SMART.", CYAN, 94))
        + V(11.0, 11.8667, ("AND NOW IT'S MAD!!", GRN, 108))
        + V(11.8667, 13.0667, ("FIRE! LEAF! FIRE! LEAF!", YEL, 100))
        + V(13.0667, 14.0333, ("DIRECT HIT!!!", GRN, 130))
        + V(14.0333, 16.6, ("WAIT... IS THAT THE SUN?", WHITE, 88), ("IT'S SO BEAUTIFUL...", YEL, 94, 15.2))
        + V(16.6, 17.55, ("EMBOAR DOESN'T CARE.", RED, 98))
        + V(17.55, 19.1, ("FIRE ON EVERY SIDE!!", RED, 106))
        + V(19.1333, 20.0667, ("SOLAR BEAM!!!", YEL, 140))
        + V(20.0667, 20.7, ("...IT'S OVER.", WHITE, 90))
        + V(20.7, 22.1, ("IT'S STILL WALKING?!", RED, 110))
        + V(22.1, 22.87, ("NO, NO, DON'T...", WHITE, 98))
        + V(22.8667, 23.4, ("SLAAAAAM!!!", RED, 150))
        + V(23.4, 24.5667, ("STOP! THAT'S ENOUGH!", WHITE, 104))
        + V(24.5667, 25.4, ("IT GOT BACK UP.", GRN, 98))
        + V(25.4, 27.1, ("SOMETHING'S MOVING...", WHITE, 88), ("UNDER THE GROUND!!", GRN, 104, 26.1))
        + V(27.1, 28.4667, ("THE WHOLE FOREST!!!", GRN, 122))
        + V(28.4667, 31.15, ("EMBOAR CAN'T MOVE...", WHITE, 94), ("IT'S SWALLOWING IT!!", GRN, 102, 29.8))
        + V(31.15, 32.2, ("FIGHT BACK!!!", RED, 138))
        + V(32.2, 32.9, ("...THE FIRE'S OUT.", WHITE, 84))
        + V(32.9, 35.0, ("IS THAT REALLY IT?", WHITE, 90), ("NO. LOOK AT ITS EYES.", YEL, 98, 34.0))
        + V(35.45, 36.0667, ("...CRACK.", WHITE, 84))
        + V(36.0667, 37.3667, ("IT BROKE FREE!!!", RED, 134))
        + V(37.3667, 38.7333, ("MORE ROOTS?! COME ON!!", GRN, 100))
        + V(38.7333, 39.5667, ("THEN BURN IT ALL.", YEL, 102))
        + V(39.5667, 40.1333, ("GOOOOO!!!", RED, 150))
        + V(40.1333, 41.9, ("NOTHING CAN STOP IT!!", YEL, 108))
        + V(42.25, 42.9, ("THROUGH THE WALL!!!", RED, 118))
        + V(42.9, 44.1, ("FACE TO FACE...", WHITE, 96), ("THIS IS IT!!!", YEL, 126, 43.5))
        + V(44.1, 45.2, ("KABOOOOOM!!!", RED, 146))
        + V(45.8, 46.8667, ("...ARE THEY OKAY?", WHITE, 86))
        + V(46.8667, None, ("NEITHER ONE GAVE UP.", WHITE, 94), ("REST NOW, YOU TWO.", GRN, 102, 48.0)))
PREVIEW = [round(O(s), 2) for s in (.4, 1.3, 2.6, 3.65, 4.4, 5.1, 6.1, 7.0, 7.95, 8.6, 9.7, 10.7, 11.4, 12.3, 13.35, 14.8, 16.1, 17.1, 18.6, 19.6, 20.4, 21.3, 22.5, 22.95, 23.8,
                                    25.0, 25.8, 26.6, 27.4, 28.2, 29.3, 30.6, 31.6, 32.6, 33.3, 34.5, 35.7, 36.9, 37.9, 38.9, 39.35, 39.7, 40.6, 42.1, 42.6, 43.1, 43.8, 44.6, 46.4, 47.4, 48.7)][:50]
CAM = "frame"
FRAMING = [(c[0], "wide") for c in _B["CUTS"]]
REUSE_TH = 0.3
