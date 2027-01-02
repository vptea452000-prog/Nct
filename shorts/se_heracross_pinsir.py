"""RayquazaMG #32 — Heracross đấu Pinsir giành MỘT giọt nhựa cây (trận hài). Fan animation.
Cốt truyện: khoá sừng dưới gốc cây cổ thụ vì một giọt nhựa → ném, đào đất, gãy rễ gãy khúc gỗ vỡ đá → đâm gốc cây chảy nhựa → Megahorn gặp Guillotine nổ cả rừng → cây trút cả trận lũ nhựa → vẫn tranh nhau giọt cuối.
Nguồn 1280x720 ngang 16:9 (cờ xoay -90), 30 khung/giây → src_raw.mp4 bỏ cờ xoay, 40,4 s. Giữ đủ cảnh."""
CHANNEL = "RayquazaMG"
FLIP = False
SRC_FPS = 30
WM_BOX = None
CROP = (0, 0, 1280, 720)
TEXT_SEGMENTS = []
TEXT_BAND = (0, 1)
SMART_FILL = False
MUSIC_OFFSET = 0.0
NO_STRETCH = True

F = lambda n: n / 30.0
# (tên, khung_đầu, khung_cuối, tốc_độ)
_S = [("clash", 0, 12, 1.06),
      ("flash1", 12, 15, 1.00),
      ("lock", 15, 55, 1.06),                 # khoá sừng xoay vòng
      ("glare", 55, 82, 1.06),
      ("drop", 82, 107, 1.10),                # giọt nhựa
      ("wide", 107, 137, 1.06),               # toàn cảnh cây cổ thụ
      ("toss", 137, 169, 1.07),               # Heracross hất Pinsir lên trời (máy lia liền)
      ("sky", 169, 196, 1.06),
      ("wait", 196, 227, 1.06),
      ("catch", 227, 262, 1.06),
      ("fall", 262, 265, 1.00),
      ("flash2", 265, 269, 1.00),
      ("crater", 269, 303, 1.06),
      ("drops", 303, 328, 1.22),
      ("leaf", 328, 355, 1.22),
      ("chase", 355, 404, 1.06),
      ("lift", 404, 438, 1.06),               # nhổ tảng rêu ném vào mặt (lia liền)
      ("block", 438, 491, 1.06),
      ("wings", 491, 522, 1.06),              # xoè cánh bay khỏi rễ cây (máy theo liền)
      ("fly", 522, 564, 1.06),
      ("log", 564, 591, 1.06),
      ("land", 591, 619, 1.06),
      ("burst", 619, 653, 1.06),
      ("spin", 653, 727, 1.06),               # quay ném, đẩy vào thân cây (lia liền)
      ("smash", 727, 788, 1.22),              # đập gốc cây, nhựa chảy ra
      ("dizzy", 788, 833, 1.06),
      ("face", 833, 864, 1.06),               # Megahorn
      ("scissor", 864, 896, 1.06),            # Guillotine
      ("charge", 896, 924, 1.06),
      ("flash3", 924, 931, 1.00),
      ("aerial", 931, 980, 1.06),
      ("lying", 980, 1019, 1.22),
      ("flood", 1019, 1138, 1.07),            # giọt rơi → lũ nhựa → vàng trắng cả màn
      ("puddle", 1138, 1187, 1.22),
      ("last", 1187, 1212, 1.22)]             # cùng với tay lấy giọt cuối
SCENES = [(n, F(a), F(b), v) for n, a, b, v in _S]
CUTS, AT, t = [], {}, 0.0
for name, s0, s1, sp in SCENES:
    AT[name] = round(t, 4); CUTS.append((round(t, 4), (s0, s1), sp)); t += (s1 - s0) / sp
SHOTS = [(s0, s1) for _, s0, s1, _ in SCENES]
END = round(t, 3)
TAIL = 2.4


def at_src(s):
    """giây trên video gốc → giây trên video ra (đặt chữ đúng khoảnh khắc)."""
    for name, s0, s1, sp in SCENES:
        if s < s1 - 1e-3: return round(AT[name] + max(0.0, s - s0) / sp, 3)
    return END
