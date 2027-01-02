"""RayquazaMG #22 (Groudon vs Kyogre vs Rayquaza) — giữ hình gốc, đậm màu + nét, dựng thẳng 60 khung/giây, đậm nét viền. Video câm.
Lời bình của một cư dân thành phố: "I PARKED RIGHT THERE..." → mất xe → van xin → mừng khi Rayquaza tới → nó cũng đánh luôn → ba con hóa Primal/Mega → "I'M MOVING TO MARS."
  python3 tools/render_fast.py shorts/vivid_se_primal_trio.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE22_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se22")
BASE = f"{ROOT}/shorts/se_primal_trio.py"
_B = runpy.run_path(BASE)
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se22_primal_trio.mp4"
T0 = 0.0
TAIL = 0.9
T1 = _B["END"] + TAIL
MARGIN = 0
PANEL_CY = 1010                          # nguồn 4:5 → hình cao 1350, hạ xuống để dải chữ trên đủ chỗ
BG = "blur"
FULL = False
STYLE = "vivid"
STYLE_OPTS = dict(sat=1.1, con=1.04, gamma=0.86, clahe=1.6,
                  subject=dict(sat=1.18, val=1.0, models=("isnet-anime", "u2netp")))   # nền hoàng hôn đã cam sẵn → tăng nền vừa, nhân vật đậm hơn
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


TEXT = (V(0.8, 1.4, ("I PARKED RIGHT THERE...", WHITE, 92))
        + V(1.4, 3.2, ("MY CAAAAAR!!!", RED, 146))
        + V(3.2, 5.3, ("THAT'S... THAT'S GROUDON?!", RED, 94))
        + V(5.3, 6.1, ("DON'T LOOK AT ME...", WHITE, 84))
        + V(6.1, 7.2, ("WHAT'S THAT IN THE BAY?", WHITE, 88))
        + V(7.2, 8.1, ("OH NO. OH NO. OH NO!!", CYAN, 100))
        + V(8.1, 9.1667, ("KYOOOOGRE!!!", CYAN, 148))
        + V(9.1667, 10.1333, ("IT BROKE THE WHOLE ROAD!!", RED, 96))
        + V(10.1333, 11.0333, ("IT BROUGHT THE WHOLE SEA!!", CYAN, 96))
        + V(11.0333, 12.1, ("PLEASE DON'T. PLEASE DON'T...", WHITE, 84))
        + V(12.1, 13.1, ("THEY DID IT!!!", YEL, 134))
        + V(13.1, 14.5, ("THERE GOES THE HARBOR.", WHITE, 88))
        + V(14.5, 15.55, ("SOMEBODY STOP THEM...", WHITE, 86))
        + V(15.55, 16.4667, ("TWO LIGHTS IN THE SKY?", GRN, 94))
        + V(16.4667, 17.5, ("RAYQUAZAAAAA!!!", GRN, 142))
        + V(17.5, 18.4667, ("SAVE US! SAVE US!!", YEL, 112))
        + V(18.4667, 19.3, ("DRAGON ASCEEEENT!!!", GRN, 124))
        + V(19.3, 20.35, ("IT'S OVER, RIGHT? ...RIGHT?", WHITE, 86))
        + V(20.35, 21.5667, ("WHY ARE YOU FIGHTING TOO?!", GRN, 92))
        + V(21.5667, 23.1333, ("GROUDON'S PEELING IT OFF!!", RED, 96))
        + V(23.1333, 24.0, ("THAT'S NOT A JUMP ROPE!!", YEL, 100))
        + V(24.0, 25.2, ("ORIGIN PUUULSE!!!", CYAN, 134))
        + V(25.2, 25.8, ("GROUDON'S DOWN!!", RED, 108))
        + V(25.8, 27.8667, ("NOPE. IT'S THROWING LAVA.", WHITE, 88), ("FLY! FLY! FLYYY!!", GRN, 112, 26.7))
        + V(27.8667, 29.2, ("KYOGRE HAD THAT READY!!", CYAN, 98))
        + V(29.2, 30.2, ("AND DOWN THEY GO...", WHITE, 88))
        + V(30.2, 31.4, ("IT'S SO QUIET HERE...", WHITE, 84))
        + V(31.4, 32.5, ("WHO PUT LAVA IN THE SEA?!", RED, 96))
        + V(32.5, 33.4, ("BACK UP! BACK UP!!", YEL, 110))
        + V(33.4, 34.3, ("SMACK! AND AGAIN!!", GRN, 116))
        + V(34.3, 35.4667, ("IT FLEW RIGHT THROUGH THAT?!", CYAN, 88))
        + V(35.4667, 36.7, ("WE DIDN'T HAVE A VOLCANO!!", RED, 92))
        + V(36.7, 39.5667, ("ALL THREE AT ONCE...", WHITE, 90), ("EVERYBODY RUUUUN!!!", YEL, 122, 38.1))
        + V(39.5667, 40.3, ("MY HOOOOOUSE!!!", RED, 156))
        + V(40.3, 41.9, ("DID WE LIVE?", WHITE, 88), ("WHY ARE THEY GLOWING?!", YEL, 102, 41.0))
        + V(41.9, 44.4667, ("THE GROUND IS MELTING...", WHITE, 88), ("PRIMAL GROUDOOOON!!!", RED, 120, 43.1))
        + V(44.4667, 47.1, ("AND THE SEA LIT UP...", WHITE, 88), ("PRIMAL KYOGREEEE!!!", CYAN, 122, 45.6))
        + V(47.1, 48.4333, ("MEGA RAYQUAZAAAA!!!", GRN, 126))
        + V(48.4333, None, ("OKAY. I'M MOVING TO MARS.", WHITE, 92)))
PREVIEW = [round(O(s), 2) for s in (1.1, 1.7, 2.6, 4.0, 5.0, 5.5, 6.6, 7.0, 7.7, 8.8, 9.5, 10.6, 11.3, 11.8, 12.4, 12.7, 13.4, 14.2, 15.2, 15.73, 16.1, 17.0, 18.0, 18.7, 19.0, 19.6, 20.5, 21.1, 22.3, 23.5,
                                    24.1, 24.9, 25.5, 26.1, 26.9, 27.7, 28.5, 29.6, 30.8, 31.8, 32.9, 33.5, 33.95, 34.6, 35.9, 36.2, 38.0, 39.0, 39.6, 39.95, 40.6, 41.3, 42.1, 43.8, 44.7, 45.7, 46.8, 47.3, 48.1, 48.6, 48.95, 49.08)]
CAM = "frame"
FRAMING = [(c[0], "wide") for c in _B["CUTS"]]
REUSE_TH = 0.3
