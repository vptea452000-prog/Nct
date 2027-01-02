"""RayquazaMG #20 (Mega Rayquaza đen vs Mewtwo) — giữ hình gốc, đậm màu + nét, dựng thẳng 60 khung/giây. Video câm.
Lời bình của một người xem hay nói đùa để đỡ sợ: xin được thở → "GREAT. NOW THERE'S A STORM." → tưởng yên khi trời nắng, tưởng là sao → Mewtwo nói "THESE ARE MINE." → tưởng xong rồi → hai bên cùng tung hết → hỏi người xem chọn ai.
  python3 tools/render_fast.py shorts/vivid_se_rayquaza_mewtwo.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE20_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se20")
BASE = f"{ROOT}/shorts/se_rayquaza_mewtwo.py"
_B = runpy.run_path(BASE)
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se20_rayquaza_mewtwo.mp4"
T0 = 0.0
TAIL = 0.9
T1 = _B["END"] + TAIL
MARGIN = 0
PANEL_CY = 1010                          # nguồn 4:5 → hình cao 1350, hạ xuống để dải chữ trên đủ chỗ
BG = "blur"
FULL = False
STYLE = "vivid"
STYLE_OPTS = dict(sat=1.3, con=1.06, gamma=0.88, clahe=1.6,
                  subject=dict(sat=1.2, val=1.0, models=("isnet-anime", "u2netp")))   # cảnh tối: nâng sáng, Rayquaza đen không chìm vào nền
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


TEXT = (V(0.0, 1.5, ("MEWTWO SWINGS FIRST!!", PUR, 106))
        + V(1.5, 2.6333, ("CAN WE BREATHE, PLEASE?", WHITE, 92))
        + V(2.6333, 3.8, ("THE TAIL! THE TAIL!!", YEL, 110))
        + V(3.8, 5.3667, ("...IT DIDN'T EVEN BLINK.", WHITE, 86))
        + V(5.3667, 6.0667, ("BARRIER!!!", PUR, 148))
        + V(6.0667, 6.8667, ("THROUGH SOLID ROCK?!", RED, 106))
        + V(6.8667, 7.7, ("UH... RED EYES. RED EYES!", YEL, 94))
        + V(7.7, 8.4333, ("IT LIFTED A MOUNTAIN.", WHITE, 94))
        + V(8.4333, 10.2667, ("AND NOW IT'S THROWING IT!!", PUR, 94), ("RAYQUAZA DODGES EVERYTHING!", GRN, 86, 9.35))
        + V(10.2667, 10.9667, ("CRUSH IT!!!", PUR, 142))
        + V(10.9667, 11.6667, ("WHY IS THE ROCK GLOWING?", WHITE, 88))
        + V(11.6667, 12.4, ("BECAUSE IT'S MAD!!!", GRN, 118))
        + V(12.4, 14.0333, ("GREAT. NOW THERE'S A STORM.", WHITE, 86))
        + V(14.0333, 15.4, ("WHAT IS IT TURNING INTO...", WHITE, 86), ("A GHOST DRAGON?!", CYAN, 118, 14.7))
        + V(15.4, 16.1333, ("RIGHT ON TOP OF MEWTWO!!", RED, 96))
        + V(16.1333, 17.2667, ("MEWTWO GOT OUT...", WHITE, 92), ("AND VANISHED?!", PUR, 112, 16.7))
        + V(17.2667, 17.9667, ("RIGHT!!", PUR, 124))
        + V(17.9667, 18.6, ("TOP!!", PUR, 138))
        + V(18.6, 19.2, ("BELOW!!!", PUR, 150))
        + V(19.2, 20.4, ("AND... UP YOU GO!!!", PUR, 122))
        + V(20.4, 21.6, ("OH. IT'S SUNNY UP HERE.", CYAN, 92))
        + V(21.6, 22.2, ("WAIT, DUCK!!", YEL, 116))
        + V(22.2, 23.6, ("THAT BEAM CUT THE SKY!!!", YEL, 104))
        + V(23.6, 24.9, ("HIGHER... EVEN HIGHER...", WHITE, 88), ("GUYS, THAT'S SPACE.", CYAN, 98, 24.3))
        + V(24.9, 25.9, ("WHAT IS IT CHARGING?!", GRN, 100))
        + V(26.4, 27.2, ("HA. IT MISSED.", PUR, 98))
        + V(27.2, 28.6667, ("PRETTY STARS...", WHITE, 84), ("THOSE AREN'T STARS!!!", RED, 114, 27.9))
        + V(28.6667, 29.9667, ("IT'S RAINING METEORS!!!", RED, 108))
        + V(29.9667, 31.5667, ("MEWTWO JUST SAID...", WHITE, 88), ("THESE ARE MINE.", PUR, 112, 30.7))
        + V(31.5667, 32.5, ("RETURN TO SENDER...", PUR, 100))
        + V(32.5, 33.1, ("FIIIIRE!!!", RED, 154))
        + V(33.1, 34.3, ("HIT! HIT! HIT! HIT!!!", YEL, 122))
        + V(34.3, 34.9, ("THAT'S IT, RIGHT?", WHITE, 88))
        + V(34.9, 35.9, ("NOPE. IT'S CLIMBING.", GRN, 100))
        + V(35.9, 36.6, ("A RING OF FIRE...", YEL, 96))
        + V(36.6, 37.2333, ("IT GREW WINGS?!", GRN, 128))
        + V(37.2333, 38.1, ("MEWTWO ISN'T RUNNING.", WHITE, 92))
        + V(38.1, 38.7333, ("IS THAT A BLACK HOLE?!", PUR, 108))
        + V(38.7333, 39.8667, ("DRAGON ASCENT!!!", GRN, 138))
        + V(39.8667, 41.1667, ("ONLY ONE OF THEM WALKS AWAY...", WHITE, 80))
        + V(41.1667, None, ("WHO'S YOUR WINNER?!", RED, 116)))
PREVIEW = [round(O(s), 2) for s in (.3, 1.0, 2.0, 3.0, 3.5, 4.8, 5.42, 5.6, 5.9, 6.5, 7.3, 8.1, 8.7, 9.8, 10.7, 11.4, 12.1, 13.6, 14.4, 14.9, 15.5, 16.4, 16.95, 17.35, 18.03, 18.8, 19.4, 20.0,
                                    21.0, 21.75, 22.5, 24.0, 24.7, 25.5, 26.8, 27.5, 28.3, 29.3, 30.3, 31.2, 32.0, 32.8, 33.5, 34.6, 35.2, 36.3, 37.0, 37.6, 38.4, 39.4, 40.5, 41.3)]
CAM = "frame"
FRAMING = [(c[0], "wide") for c in _B["CUTS"]]
REUSE_TH = 0.3
