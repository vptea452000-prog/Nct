"""RayquazaMG #15 (Ceruledge vs Gengar) — giữ hình gốc, đậm màu + nét, dựng thẳng 60 khung/giây. Video câm.
Lời bình theo MẠCH CẢM XÚC (chủ kênh dặn 22/12/2026: "bình luận kiểu luồng cảm xúc vào, đừng kiểu máy móc"):
một người xem duy nhất bất an → sững sờ → hoảng ("sau lưng kìa!") → tức → hụt hẫng → van xin → vỡ oà → bỏ lửng; câu sau nối câu trước, cỡ chữ theo âm lượng giọng.
  python3 tools/render_fast.py shorts/vivid_se_ceruledge_gengar.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE15_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se15")
BASE = f"{ROOT}/shorts/se_ceruledge_gengar.py"
_B = runpy.run_path(BASE)
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se15_ceruledge_gengar.mp4"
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


TEXT = (V(1.4, 3.6333, ("CERULEDGE VS GENGAR...", WHITE, 94), ("I'M NOT READY FOR THIS!", YEL, 92, 2.1))
        + V(3.6333, 5.3, ("THAT SMILE...", PUR, 96), ("I HATE THAT SMILE!", PUR, 108, 4.3))
        + V(5.3, 6.2667, ("IT'S HUGE! MOVE!!", YEL, 116))
        + V(6.2667, 7.1, ("IT CUT IT AWAY?!", CYAN, 118))
        + V(7.1, 8.1667, ("OH MY GOD!!!", RED, 140))
        + V(8.1667, 10.4, ("NOT EVEN A SCRATCH.", WHITE, 98), ("HOW IS IT THIS COOL?!", CYAN, 100, 9.1))
        + V(10.4, 11.9, ("HUH? GENGAR...", WHITE, 92), ("WHERE DID IT GO?", WHITE, 98, 11.1))
        + V(11.9, 12.75, ("IT'S TOO QUIET...", WHITE, 84))
        + V(12.75, 13.9667, ("BEHIND YOU!!!", RED, 144))
        + V(13.9667, 15.15, ("TURN AROUND!!", RED, 116), ("PLEASE, TURN AROUND!!", RED, 100, 14.5))
        + V(15.35, 17.5667, ("DID IT GET HIT?", WHITE, 92), ("NO! IT GOT OUT!!!", YEL, 116, 16.1))
        + V(17.5667, 19.2333, ("GENGAR, STOP LAUGHING.", WHITE, 92), ("YOU MADE IT ANGRY.", CYAN, 104, 18.35))
        + V(19.2333, 21.2333, ("GO, CERULEDGE...", CYAN, 100), ("GO, GO, GOOO!!!", CYAN, 124, 20.1))
        + V(21.2333, 22.05, ("GOT IT!!!", YEL, 146))
        + V(22.05, 22.9667, ("...YOU'RE KIDDING ME.", WHITE, 88))
        + V(22.9667, 24.2, ("LOOK AT THOSE EYES...", CYAN, 94))
        + V(24.2, 27.4333, ("THE BLADES ARE BURNING!", RED, 92), ("IT'S LOST CONTROL!!", RED, 110, 25.6))
        + V(27.4333, 30.3333, ("JUST ONE HIT, COME ON!", WHITE, 94), ("IT KEEPS SLIPPING AWAY!", PUR, 92, 28.6))
        + V(30.3333, 32.0, ("IT'S PLAYING WITH US...", WHITE, 90), ("AND IT LOVES IT.", PUR, 98, 31.1))
        + V(32.35, 33.8, ("NOT THAT BIG ONE...", WHITE, 94), ("BLOCK IT!!!", RED, 132, 33.05))
        + V(33.8667, 34.7, ("IT'S HOLDING!!!", CYAN, 124))
        + V(34.7, 37.5667, ("DON'T BREAK...", WHITE, 92), ("DON'T YOU DARE BREAK!!", YEL, 98, 35.8))
        + V(37.5667, 38.6, ("...IT THREW IT AWAY.", WHITE, 90))
        + V(38.6333, 39.8, ("THE WHOLE SKY!!!", RED, 126))
        + V(39.8, 41.8333, ("OKAY. MY HEART...", WHITE, 90), ("FINISH IT, CERULEDGE!!", CYAN, 100, 40.7))
        + V(41.8333, 42.65, ("IT'S A TRAP!!", RED, 116))
        + V(42.6667, 44.1, ("SO CLOSE!!", YEL, 118), ("HOW DID THAT MISS?!", YEL, 100, 43.4))
        + V(44.1, 45.15, ("IT'S RIGHT ABOVE YOU!!", RED, 98))
        + V(45.1667, 46.9, ("HOLD OOOOON!!!", RED, 138))
        + V(46.9, None, ("THEY'RE BOTH STILL HERE.", WHITE, 88), ("...SO WHO WINS?", YEL, 108, 47.7)))
PREVIEW = [round(O(s), 2) for s in (1.6, 2.5, 3.3, 4.0, 4.9, 5.8, 6.5, 7.5, 8.6, 9.6, 10.7, 11.4, 12.3, 13.2, 14.3, 15.0, 15.6, 16.7, 17.9, 18.8, 19.7, 20.6, 21.6, 22.5,
                                    23.5, 24.8, 26.0, 27.0, 27.75, 28.5, 29.65, 30.8, 31.7, 32.7, 33.5, 34.3, 35.5, 36.8, 38.0, 38.9, 40.3, 41.5, 42.3, 43.0, 43.8, 44.5, 45.5, 46.6, 47.1, 48.3)]
CAM = "frame"
FRAMING = [(c[0], "wide") for c in _B["CUTS"]]
REUSE_TH = 0.3
