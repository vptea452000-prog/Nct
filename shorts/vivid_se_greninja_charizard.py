"""RayquazaMG #21 (Ash-Greninja vs Mega Charizard X) — giữ hình gốc, đậm màu + nét, dựng thẳng 60 khung/giây, đậm nét viền. Video câm.
Lời bình của một fan chờ trận tái đấu Kalos: háo hức → đùa giữa trận → "THIS ONE'S FOR ASH..." → nín thở → tưởng thắng rồi "...OH." → đòi đấu lại ngay.
  python3 tools/render_fast.py shorts/vivid_se_greninja_charizard.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE21_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se21")
BASE = f"{ROOT}/shorts/se_greninja_charizard.py"
_B = runpy.run_path(BASE)
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se21_greninja_charizard.mp4"
T0 = 0.0
TAIL = 0.9
T1 = _B["END"] + TAIL
MARGIN = 0
PANEL_CY = 1010                          # nguồn 4:5 → hình cao 1350, hạ xuống để dải chữ trên đủ chỗ
BG = "blur"
FULL = False
STYLE = "vivid"
STYLE_OPTS = dict(sat=1.3, con=1.06, gamma=0.92, clahe=1.6,
                  subject=dict(sat=1.3, val=0.98, models=("isnet-anime", "u2netp")))   # vách đá tối: nâng sáng nhẹ; Greninja và lửa xanh đậm màu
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


TEXT = (V(0.0, 1.6667, ("THE KALOS REMATCH!!!", YEL, 110), ("THAT FIRE IS BLUE!!", CYAN, 102, .9))
        + V(1.6667, 2.9667, ("FASTER, GRENINJA!!", RED, 112))
        + V(2.9667, 3.6, ("WATER SHURIKEN!!!", CYAN, 122))
        + V(3.6, 5.8, ("UM... WHO CUT THAT ROCK IN HALF?", WHITE, 78))
        + V(5.8, 6.9333, ("IT SLICED EVERY SINGLE ONE!!", GRN, 88))
        + V(6.9333, 8.4333, ("THEN GET IN CLOSE!!", RED, 106), ("CLANG! CLANG! CLANG!!", YEL, 100, 7.3))
        + V(8.4333, 9.6, ("TOO FAST TO SEE...", WHITE, 92))
        + V(9.6, 10.6, ("THERE'S FIFTY OF THEM?!", CYAN, 102))
        + V(10.6, 11.4333, ("ALL TOASTED!!", GRN, 122))
        + V(11.4333, 12.1, ("NOPE. MISSED ONE.", WHITE, 96))
        + V(12.1, 12.7, ("RIGHT ON THE CHIN!!", RED, 112))
        + V(12.7, 13.3333, ("DEEP BREATH...", WHITE, 88))
        + V(13.3333, 14.1667, ("FLAMETHROWEEEER!!!", CYAN, 122))
        + V(14.1667, 15.0667, ("IT'S RUNNING THROUGH FIRE?!", YEL, 90))
        + V(15.0667, 16.1, ("BLADE MEETS CLAW!!!", GRN, 122))
        + V(16.1, 17.0333, ("EVEN THE WATER GOT SCARED.", WHITE, 84))
        + V(17.0333, 17.8667, ("GRENINJA STEPPED ON IT?!", YEL, 96))
        + V(17.8667, 18.5, ("SPLAAAASH!!!", CYAN, 146))
        + V(18.5, 19.8, ("KEEP MOVING, KEEP MOVING...", WHITE, 84), ("CLAWS! CLAWS!!", GRN, 112, 19.2))
        + V(19.8, 21.3, ("THOSE BRIDGES LOOKED OLD...", WHITE, 84), ("AND NOW THEY'RE GONE.", WHITE, 92, 20.55))
        + V(21.3, 21.9, ("WAIT, LIGHTNING?!", YEL, 110))
        + V(21.9, 22.5667, ("SPIN THAT WATER!!", CYAN, 114))
        + V(22.5667, 23.2, ("THUNDER PUUUNCH!!!", YEL, 128))
        + V(23.2, 24.0667, ("THAT PUNCH MOVED THE SEA.", WHITE, 86))
        + V(24.0667, 25.3333, ("YOU HIT ME, I HIT YOU!!", RED, 102))
        + V(25.3333, 26.4, ("MISSED... MISSED AGAIN...", WHITE, 88))
        + V(26.4, 27.1, ("CHARIZARD'S TURN!!", CYAN, 108))
        + V(27.1, 27.8667, ("DODGE! DODGE! DODGE!!", YEL, 102))
        + V(27.8667, 28.9333, ("...THAT'S A LONG WAY DOWN.", WHITE, 84))
        + V(28.9333, 29.9, ("IT WON'T LET GO...", WHITE, 90))
        + V(29.9, 30.6, ("BLAST BUUUURN!!!", RED, 142))
        + V(30.6, 32.9, ("THE FLOOR IS LAVA. FOR REAL.", WHITE, 82), ("LEFT! RIGHT! JUMP!!", YEL, 108, 31.7))
        + V(32.9, 34.3, ("THEN BRING THE OCEAN!!!", CYAN, 108))
        + V(34.3, 34.85, ("I CAN'T SEE...", WHITE, 84))
        + V(34.85, 35.8, ("DOUBLE TEAM!!!", CYAN, 136))
        + V(35.8, 36.75, ("GOTCHAAAA!!!", YEL, 150))
        + V(36.75, 37.5, ("UH... THE WATER'S BOILING.", WHITE, 86))
        + V(37.5, 38.3333, ("IT'S BACK, AND IT'S FURIOUS!!", GRN, 88))
        + V(38.3333, 40.0333, ("THIS ONE'S FOR ASH...", WHITE, 92), ("THE BIG ORANGE ONE!!!", YEL, 108, 39.2))
        + V(40.0333, 41.0667, ("THROW IIIIIT!!!", RED, 146))
        + V(41.0667, 42.0667, ("CHARIZARD'S GOT ONE TOO!!", CYAN, 96))
        + V(42.0667, 42.5667, ("COME ON, COME ON...", WHITE, 92))
        + V(42.5667, 43.1, ("NOOOOOW!!!", RED, 156))
        + V(43.1, 44.1, ("I FORGOT TO BREATHE.", WHITE, 84))
        + V(44.1, 45.4, ("IT LANDED! IT'S OKAY!!", CYAN, 104), ("...OH.", WHITE, 84, 44.8))
        + V(45.4, 46.4667, ("SO CHARIZARD IS...", WHITE, 88))
        + V(46.4667, None, ("REMATCH. RIGHT NOW!!", RED, 118)))
PREVIEW = [round(O(s), 2) for s in (.5, 1.2, 2.0, 2.7, 3.1, 4.0, 4.9, 6.0, 7.0, 7.35, 8.1, 8.9, 9.85, 10.2, 11.0, 11.65, 12.3, 13.0, 13.7, 14.6, 15.4, 15.66, 16.6, 17.4, 18.1, 18.7,
                                    19.4, 20.2, 21.0, 21.5, 22.3, 22.62, 23.6, 24.4, 25.7, 26.6, 27.4, 28.5, 29.1, 30.2, 31.2, 32.3, 33.3, 34.5, 35.0, 36.02, 36.4, 37.3, 37.9, 38.6, 39.6, 40.7, 41.5, 42.3, 42.65, 43.4, 44.4, 45.1, 46.0, 46.7)]
CAM = "frame"
FRAMING = [(c[0], "wide") for c in _B["CUTS"]]
REUSE_TH = 0.3
