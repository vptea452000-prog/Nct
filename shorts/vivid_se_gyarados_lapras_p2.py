"""RayquazaMG #18 = #17 phần 2 (Gyarados vs Lapras) — giữ hình gốc, đậm màu + nét, dựng thẳng 60 khung/giây. Video câm.
Lời bình nối tiếp phần 1, cùng một người xem: hả hê trả đòn → bất ngờ vì Lapras đánh trả → chết lặng khi bị đóng băng (gọi lại "LITTLE GUY") → vỡ oà → câu chốt thương mến.
  python3 tools/render_fast.py shorts/vivid_se_gyarados_lapras_p2.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE18_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se18")
BASE = f"{ROOT}/shorts/se_gyarados_lapras_p2.py"
_B = runpy.run_path(BASE)
SRC = f"{SP}/src_raw.mp4"
MUSIC = None                             # chủ kênh tự ghép nhạc → video câm
OUT = f"{SP}/se18_gyarados_lapras_p2.mp4"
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


TEXT = (V(0.0, 1.6, ("REMEMBER THAT LITTLE FISH?", WHITE, 86))
        + V(1.6, 3.1667, ("LOOK AT HIM NOW!!!", CYAN, 132))
        + V(3.1667, 4.2, ("ROOOOAAAR!!!", RED, 146))
        + V(4.2, 5.6667, ("LAPRAS, SAY SORRY. NOW.", WHITE, 90))
        + V(5.6667, 6.6, ("HERE COMES THE TAIL...", WHITE, 94))
        + V(6.6, 7.8667, ("PAYBACK!!!", YEL, 146))
        + V(7.8667, 9.3, ("HE'S DIVING AFTER LAPRAS!", CYAN, 94))
        + V(9.3, 10.6333, ("DON'T LOOK DOWN...", WHITE, 90))
        + V(10.6333, 11.9333, ("POINT BLANK?!", RED, 126))
        + V(11.9333, 13.3, ("HE JUST SWAM THROUGH IT!", YEL, 96))
        + V(13.55, 14.6, ("INTO THE GROUND!!!", RED, 122))
        + V(14.6, 15.9333, ("A WHIRLPOOL?!", CYAN, 118))
        + V(15.9333, 17.35, ("UP! UP! UP!!!", YEL, 138))
        + V(17.35, 18.5333, ("LAPRAS IS FREEZING IT?!", CYAN, 100))
        + V(18.5333, 19.9, ("ICE CAN'T HOLD HIM!!", YEL, 110))
        + V(19.9, 21.1667, ("IS LAPRAS... SLEDDING?", WHITE, 92))
        + V(21.1667, 22.6, ("NOT ANYMORE!!!", RED, 130))
        + V(22.6, 23.9333, ("THE WATER'S GOING CRAZY...", WHITE, 86))
        + V(23.9333, 25.4333, ("DRAGON DANCE!!!", PUR, 134))
        + V(25.4333, 26.6333, ("HE'S SO FAST NOW!!", YEL, 110))
        + V(26.6333, 27.9667, ("RIGHT THROUGH THE ICE!!!", RED, 104))
        + V(27.9667, 29.2333, ("HE'S TURNING AROUND...", WHITE, 92))
        + V(29.2333, 30.2, ("LAPRAS, WHAT'S THE PLAN?", WHITE, 88))
        + V(30.2, 30.9333, ("A WALL OF ICE!!", CYAN, 118))
        + V(30.9333, 32.4, ("WHAT WALL?!", YEL, 140))
        + V(32.4, 34.1667, ("YOU'RE DONE, LAPRAS!!", YEL, 104))
        + V(34.1667, 35.6333, ("SHEER COLD!!!", CYAN, 148))
        + V(35.6333, 37.6667, ("NO... HE'S TURNING TO ICE...", WHITE, 86))
        + V(38.0, 39.3, ("...HEY. LITTLE GUY?", WHITE, 84))
        + V(39.3, 40.6, ("LAPRAS THINKS IT WON.", CYAN, 90))
        + V(41.2, 43.0333, ("HIS EYE JUST MOVED!!", YEL, 110))
        + V(43.0333, 44.2, ("BREAK IT! BREAK IT!!", RED, 114))
        + V(44.2, 45.6, ("HE'S OUT!!! HE'S OUT!!!", YEL, 116))
        + V(45.6, 46.5667, ("HYDRO PUMP TO THE FACE!", CYAN, 94))
        + V(46.5667, 48.45, ("DON'T SINK ON ME AGAIN...", WHITE, 88), ("HE'S STILL SWIMMING!!", YEL, 98, 47.6))
        + V(48.45, 49.2667, ("FROM BELOW!!!", RED, 134))
        + V(49.2667, 50.4667, ("THEY CAN BARELY MOVE...", WHITE, 90))
        + V(50.4667, 51.3667, ("THIS IS FOR EVERYTHING...", YEL, 92))
        + V(51.3667, 52.2, ("LET IT ALL OUT!!!", RED, 124))
        + V(52.2, 52.8, ("BAAAAAANG!!!", YEL, 152))
        + V(52.8, 53.5, ("LAPRAS IS DOWN!!", CYAN, 112))
        + V(53.5, None, ("NOT BAD FOR A MAGIKARP.", YEL, 94)))
PREVIEW = [round(O(s), 2) for s in (.8, 1.65, 2.6, 3.8, 5.0, 6.2, 7.2, 8.1, 8.7, 10.0, 11.1, 12.6, 13.0, 13.8, 15.2, 16.0, 16.8, 18.0, 19.1, 20.4, 21.5, 23.3, 25.2, 26.1, 27.2, 28.5,
                                    29.6, 30.7, 31.8, 33.5, 34.3, 35.4, 36.6, 38.6, 39.8, 41.0, 41.7, 43.8, 45.0, 46.2, 47.0, 48.0, 48.95, 50.0, 51.0, 51.95, 52.4, 53.2, 53.7)]
CAM = "frame"
FRAMING = [(c[0], "wide") for c in _B["CUTS"]]
REUSE_TH = 0.3
