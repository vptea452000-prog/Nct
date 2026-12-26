"""RayquazaMG #14 (Greninja vs Lucario) — giữ hình gốc, đậm màu + nét, dựng thẳng 60 khung/giây. Video câm.
Lời bình theo MẠCH CẢM XÚC (chủ kênh dặn 22/12/2026: "bình luận kiểu luồng cảm xúc vào, đừng kiểu máy móc"):
một người xem duy nhất nín thở → hét → van xin → thì thầm → im lặng → vỡ oà → lặng đi; câu sau nối câu trước, cỡ chữ theo âm lượng giọng.
  python3 tools/render_fast.py shorts/vivid_se_greninja_lucario.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE14_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se14")
BASE = f"{ROOT}/shorts/se_greninja_lucario.py"
_B = runpy.run_path(BASE)
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se14_greninja_lucario.mp4"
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
S = [c[0] for c in _B["CUTS"]] + [_B["END"]]
O = _B["at_src"]


def V(a, b, *lines):
    """lời bình từ giây gốc a đến b; mỗi dòng (chữ, màu, cỡ[, giây gốc hiện ra])."""
    f, to = O(a), (None if b is None else O(b)); g = []; y = H1
    for ln in lines:
        g.append({"from": O(ln[3]) if len(ln) > 3 else f, "to": to, "top": y, "items": [{"text": ln[0], "size": ln[2], "color": ln[1]}]}); y = H2
    return g


TEXT = (V(0.0, 1.2, ("GRENINJA VS LUCARIO...", WHITE, 98), ("I'VE WAITED SO LONG!", YEL, 96, 0.3))
        + V(1.2, 2.43, ("OHHH, I FELT THAT!!", RED, 114))
        + V(2.43, 4.5, ("LOOK AT THEM GO...", WHITE, 100), ("NOBODY'S BACKING DOWN!", YEL, 92, 3.35))
        + V(4.5, 5.7667, ("I CAN'T EVEN BLINK!!", WHITE, 108))
        + V(5.7667, 7.0, ("WAIT, THE LEGS...", WHITE, 96), ("OHH, THAT'S BRUTAL!!", RED, 104, 6.3))
        + V(7.0, 8.1333, ("LUCARIO, NOOO!!!", RED, 124))
        + V(8.1333, 9.9333, ("AND GRENINJA...", CYAN, 100), ("WON'T LET UP!", CYAN, 108, 8.95))
        + V(9.9333, 11.1667, ("GET UP, LUCARIO...", WHITE, 96), ("PLEASE, GET UP!!", YEL, 112, 10.3))
        + V(11.1667, 12.1, ("THAT WAS SO CLOSE...", WHITE, 92))
        + V(12.1, 12.70, ("YESSSS!!!", YEL, 140))
        + V(12.70, 14.0333, ("NO, NO, NO...", WHITE, 104), ("IT'S SURROUNDED!", RED, 106, 13.1))
        + V(14.0333, 16.0667, ("WHY IS IT...", WHITE, 92), ("CLOSING ITS EYES?", WHITE, 98, 14.7))
        + V(16.0667, 17.0, ("SHHH...", WHITE, 84))
        + V(17.0, 17.9333, ("IT'S LISTENING.", CYAN, 92))
        + V(18.6, 19.5667, ("FOUND YOU.", CYAN, 136))
        + V(19.7, 21.83, ("IT CAUGHT THE KICK?!", YEL, 104), ("I'M SCREAMING!!!", RED, 116, 20.7))
        + V(21.83, 24.1333, ("INTO THE WATERFALL!!!", RED, 104), ("...IS IT OVER?", WHITE, 92, 23.0))
        + V(24.1333, 27.0, ("NO. LUCARIO KNOWS.", WHITE, 100), ("IT'S NOT OVER YET.", YEL, 104, 25.5))
        + V(27.0, 29.2667, ("THERE IT IS...", CYAN, 100), ("I'VE GOT CHILLS!!", CYAN, 112, 28.2))
        + V(29.2667, 31.6667, ("EVERYTHING THEY HAVE...", WHITE, 92), ("ON ONE LAST SHOT!", YEL, 108, 30.5))
        + V(31.6667, 33.1333, ("COME OOOOON!!!", RED, 136))
        + V(33.1333, 33.90, ("...TIME JUST STOPPED.", WHITE, 84))
        + V(33.90, 36.4667, ("BOOOOOOM!!!", RED, 150))
        + V(36.95, 39.6, ("WHO'S STILL STANDING?", WHITE, 92), ("WAIT... BOTH OF THEM?!", YEL, 98, 38.1))
        + V(39.6, 40.45, ("ONE MORE PUNCH...", WHITE, 100))
        + V(40.45, 41.4, ("THEY STOPPED.", CYAN, 112))
        + V(41.4, None, ("NOBODY LOST TODAY.", WHITE, 98), ("THAT'S RESPECT.", YEL, 112, 42.4)))
PREVIEW = [round(O(s), 2) for s in (.35, 1.0, 1.36, 2.2, 3.0, 4.2, 5.2, 6.1, 6.75, 7.7, 8.7, 9.6, 10.3, 11.0, 11.6, 12.5, 13.0, 13.8, 14.5, 15.7, 16.6, 17.5, 18.3, 18.95, 20.2, 21.5,
                                    22.6, 23.8, 24.9, 26.3, 27.8, 28.95, 29.9, 31.3, 32.5, 33.6, 34.6, 35.6, 37.8, 39.0, 39.9, 40.9, 41.9, 43.4)]
CAM = "frame"
FRAMING = [(c[0], "wide") for c in _B["CUTS"]]
REUSE_TH = 0.3
