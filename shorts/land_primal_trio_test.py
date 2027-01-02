"""Mẫu thử kiểu QUAY NGANG ĐẦY MÀN (chủ kênh yêu cầu 28/12/2026, dùng từ #23): file 9:16, hình + chữ xoay 90° để người xem quay ngang điện thoại.
Lấy đoạn va chạm ba bên → Mega Rayquaza của #22. Chữ nhỏ, nằm sát mép dưới như phụ đề, mỗi lúc một dòng.
Chữ và hình né nút YouTube: nút like/bình luận đè lên góc trên-phải, tên video đè lên mép phải của hình ngang → chữ canh giữa sát mép dưới, không quá x ≈ 1500.
  python3 tools/render_fast.py shorts/land_primal_trio_test.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.environ.get("SE22_DIR", "/tmp/claude-0/s/431131707615/scratchpad/se22")
OUTD = os.environ.get("LAND_DIR", "/tmp/claude-0/s/431131707615/scratchpad/land"); os.makedirs(OUTD, exist_ok=True)
BASE = f"{ROOT}/shorts/se_primal_trio.py"
_B = runpy.run_path(BASE); AT = _B["AT"]; O = _B["at_src"]
SRC = f"{SP}/src_raw.mp4"; MUSIC = None; OUT = f"{OUTD}/land_test.mp4"
LANDSCAPE = True
T0, T1, TAIL = AT["bang"], AT["eyes"], 0.3
MARGIN, PANEL_CY, FULL = 0, 540, False
STYLE = "vivid"
STYLE_OPTS = dict(sat=1.1, con=1.04, gamma=0.86, clahe=1.6, subject=dict(sat=1.18, val=1.0, models=("isnet-anime", "u2netp")))
ESRGAN = True; SHARPEN = 0.6
CHANNEL, CHANNEL_SIZE, CHANNEL_X, CHANNEL_Y = "@RayquazaMG", 34, 330, 44
TEXT_CX, TEXT_BOTTOM = 960, 1040           # giữa hình; mép dưới của chữ
WHITE, RED, YEL, CYAN, GRN = (250, 250, 250), (255, 78, 62), (255, 214, 60), (110, 225, 255), (90, 235, 130)


def V(a, b, text, color, size):
    """lời bình từ giây gốc a đến b. Cỡ 46 thì thầm, 54 thường, 62–76 hét."""
    return [{"from": O(a), "to": O(b), "top": TEXT_BOTTOM - int(size * 1.08), "items": [{"text": text, "size": size, "color": color, "stroke": 6}]}]


TEXT = (V(39.6667, 40.3, "MY HOOOOOUSE!!!", RED, 76)
        + V(40.3, 41.0, "DID WE LIVE?", WHITE, 46) + V(41.0, 41.9, "WHY ARE THEY GLOWING?!", YEL, 56)
        + V(41.9, 43.1, "THE GROUND IS MELTING...", WHITE, 48) + V(43.1, 44.4667, "PRIMAL GROUDOOOON!!!", RED, 66)
        + V(44.4667, 45.6, "AND THE SEA LIT UP...", WHITE, 48) + V(45.6, 47.1, "PRIMAL KYOGREEEE!!!", CYAN, 66)
        + V(47.1, 48.4333, "MEGA RAYQUAZAAAA!!!", GRN, 70))
CAM = "frame"
# (z, tâm_x, tâm_y): cửa sổ 16:9 đứng yên của từng cảnh
_FY = dict(bang=0.52, orbs=0.45, primalg=0.33, primalk=0.45, mega=0.42)
FRAMING = [(AT[k], (1.0, 0.5, v)) for k, v in _FY.items()]
FRAMING = [(c[0], "wide") for c in _B["CUTS"] if c[0] not in {f[0] for f in FRAMING}] + FRAMING
PREVIEW = [round(O(s) - T0, 2) for s in (39.75, 40.2, 40.5, 41.2, 41.7, 42.1, 42.6, 43.2, 44.0, 44.6, 45.2, 45.8, 46.3, 46.9, 47.2, 47.5, 47.9, 48.3)]
