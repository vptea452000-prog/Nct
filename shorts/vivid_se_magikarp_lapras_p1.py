"""RayquazaMG #17 phần 1 (Magikarp vs Lapras → Gyarados) — giữ hình gốc, đậm màu + nét, dựng thẳng 60 khung/giây. Video câm.
Lời bình theo mạch cảm xúc của một người xem: thấy buồn cười → bất ngờ → lo cho chú cá → cổ vũ → xót → nổi da gà khi tiến hoá; kết treo cho phần 2.
  python3 tools/render_fast.py shorts/vivid_se_magikarp_lapras_p1.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE17_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se17")
BASE = f"{ROOT}/shorts/se_magikarp_lapras_p1.py"
_B = runpy.run_path(BASE)
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se17_magikarp_lapras_p1.mp4"
T0 = 0.0
TAIL = 0.9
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


TEXT = (V(0.0, 1.5667, ("SUCH A PEACEFUL DAY...", WHITE, 90))
        + V(1.5667, 2.9, ("WAIT... WHO IS THAT?", WHITE, 98))
        + V(2.9, 3.7333, ("A MAGIKARP?!", YEL, 132))
        + V(3.7333, 5.5667, ("HEY, LITTLE GUY...", WHITE, 92), ("THAT'S A LAPRAS!!", CYAN, 112, 4.6))
        + V(5.97, 6.95, ("BONK!!!", YEL, 146))
        + V(6.95, 8.85, ("DID IT EVEN FEEL THAT?", WHITE, 92), ("HE'S SO PROUD THOUGH!", YEL, 92, 7.9))
        + V(8.85, 9.5333, ("OOH, A RAINBOW!", CYAN, 104))
        + V(9.5333, 10.1, ("HE'S NOT DONE...", WHITE, 92))
        + V(10.1, 11.05, ("BONK! AGAIN!!", YEL, 126))
        + V(11.05, 11.95, ("UM, BUDDY... BEHIND YOU.", WHITE, 88))
        + V(11.95, 12.65, ("SMAAACK!!!", RED, 146))
        + V(12.65, 13.5667, ("OH NO, HE'S SINKING...", WHITE, 92))
        + V(13.5667, 17.2333, ("STAY DOWN, LITTLE ONE...", WHITE, 88), ("NOPE. HE'S GOING BACK UP!", YEL, 92, 15.0))
        + V(17.2333, 17.95, ("LAPRAS HAD ENOUGH.", CYAN, 98))
        + V(17.95, 19.3, ("LAPRAS CAN FLY?!", CYAN, 122))
        + V(19.3, 20.05, ("BODY SLAAAAM!!!", RED, 140))
        + V(20.05, 20.7667, ("HE'S... SO HIGH UP.", WHITE, 92))
        + V(20.7667, 21.35, ("IS HE GONE?", WHITE, 90))
        + V(21.35, 22.35, ("NO! HE'S COMING BACK!!", YEL, 106))
        + V(22.35, 22.9667, ("HEAD FIRST!!!", RED, 126))
        + V(22.9667, 23.65, ("CRAAAACK!!!", YEL, 150))
        + V(23.65, 24.3, ("OKAY, THAT ONE HURT.", WHITE, 96))
        + V(24.3, 26.0, ("HE REALLY DID IT!", YEL, 100), ("...UH, LAPRAS IS MAD.", CYAN, 92, 25.2))
        + V(26.0, 26.95, ("THAT'S A HYDRO PUMP...", CYAN, 94))
        + V(26.95, 27.6333, ("SWIM!!! SWIM!!!", RED, 134))
        + V(27.6333, 28.2, ("HE DODGED IT!!", YEL, 112))
        + V(28.2, 29.1, ("IT'S CHASING HIM?!", RED, 108))
        + V(29.1, 30.55, ("NO... PLEASE, NO...", WHITE, 96))
        + V(31.6667, 34.6, ("HE'S SO TIRED.", WHITE, 86), ("HE GAVE IT EVERYTHING...", WHITE, 86, 33.0))
        + V(34.6, 36.0, ("...BUT HE'S NOT FINISHED.", YEL, 94))
        + V(36.0, 36.85, ("ONE LAST SPLASH...", WHITE, 94))
        + V(36.85, 37.35, ("IS HE...?!", YEL, 116))
        + V(37.35, 38.15, ("GYARADOS!!!", CYAN, 156))
        + V(38.15, None, ("YOUR TURN TO SWIM, LAPRAS.", WHITE, 86), ("TO BE CONTINUED...", YEL, 92, 38.5)))
PREVIEW = [round(O(s), 2) for s in (.6, 2.2, 3.2, 4.2, 5.1, 6.1, 7.4, 8.4, 9.1, 9.8, 10.5, 11.5, 12.2, 13.1, 14.2, 15.9, 17.6, 18.6, 19.4, 19.8, 20.4, 21.0, 21.8, 22.7, 23.05, 23.4, 24.0,
                                    24.8, 25.6, 26.4, 27.2, 27.9, 28.6, 29.9, 31.2, 32.3, 33.8, 35.3, 36.5, 37.0, 37.5, 37.8, 38.3, 38.7)]
CAM = "frame"
FRAMING = [(c[0], "wide") for c in _B["CUTS"]]
REUSE_TH = 0.3
