"""RayquazaMG #32 — Heracross đấu Pinsir giành MỘT giọt nhựa cây (trận hài). Fan animation.
Cốt truyện: khoá sừng dưới gốc cây cổ thụ vì một giọt nhựa → ném, đào đất, gãy rễ gãy khúc gỗ vỡ đá → đâm gốc cây chảy nhựa → Megahorn gặp Guillotine nổ cả rừng → cây trút cả trận lũ nhựa → vẫn tranh nhau giọt cuối.
Nguồn (bản làm lại) 1920x1080, 24 khung/giây, 45 s, tác giả MIRARI ("KING OF THE TREE", logo góc dưới phải, giữ nguyên) → src_goc.mp4. Hai file 720p đầu là bản lật gương, bị vỡ ô vuông nên bỏ. Chủ kênh dặn nhanh + mượt hơn bản gốc: cảnh đánh 1,25, cảnh vẽ ít hình 1,34. Giữ đủ cảnh."""
CHANNEL = "RayquazaMG"
FLIP = False
SRC_FPS = 24
WM_BOX = None
CROP = (0, 0, 1920, 1080)
TEXT_SEGMENTS = []
TEXT_BAND = (0, 1)
SMART_FILL = False
MUSIC_OFFSET = 0.0
NO_STRETCH = True

F = lambda n: n / 24.0
# (tên, khung_đầu, khung_cuối, tốc_độ)
_S = [("clash", 0, 10, 1.10),
      ("flash1", 10, 13, 1.00),
      ("lock", 13, 48, 1.25),                 # khoá sừng xoay vòng
      ("glare", 48, 72, 1.25),
      ("drop", 72, 94, 1.25),                # giọt nhựa
      ("wide", 94, 120, 1.25),               # toàn cảnh cây cổ thụ
      ("toss", 120, 148, 1.25),               # Heracross hất Pinsir lên trời (máy lia liền)
      ("sky", 148, 172, 1.25),
      ("wait", 172, 199, 1.25),
      ("catch", 199, 230, 1.25),
      ("fall", 230, 233, 1.00),
      ("flash2", 233, 236, 1.00),
      ("crater", 236, 266, 1.25),
      ("drops", 266, 288, 1.34),
      ("leaf", 288, 312, 1.36),
      ("chase", 312, 355, 1.25),
      ("lift", 355, 385, 1.25),               # nhổ tảng rêu ném vào mặt (lia liền)
      ("block", 385, 432, 1.25),
      ("wings", 432, 459, 1.25),              # xoè cánh bay khỏi rễ cây (máy theo liền)
      ("fly", 459, 496, 1.25),
      ("log", 496, 520, 1.25),
      ("land", 520, 544, 1.25),
      ("burst", 544, 574, 1.25),
      ("spin", 574, 639, 1.25),               # quay ném, đẩy vào thân cây (lia liền)
      ("smash", 639, 693, 1.35),              # đập gốc cây, nhựa chảy ra
      ("dizzy", 693, 733, 1.25),
      ("face", 733, 760, 1.25),               # Megahorn
      ("scissor", 760, 788, 1.25),            # Guillotine
      ("charge", 788, 813, 1.25),
      ("flash3", 813, 819, 1.00),
      ("aerial", 819, 862, 1.25),
      ("lying", 862, 896, 1.33),
      ("flood", 896, 1001, 1.25),            # giọt rơi → lũ nhựa → vàng trắng cả màn
      ("puddle", 1001, 1044, 1.34),
      ("last", 1044, 1079, 1.25)]             # cùng với tay lấy giọt cuối
SCENES = [(n, F(a), F(b), v) for n, a, b, v in _S]
CUTS, AT, t = [], {}, 0.0
for name, s0, s1, sp in SCENES:
    AT[name] = round(t, 4); CUTS.append((round(t, 4), (s0, s1), sp)); t += (s1 - s0) / sp
SHOTS = [(s0, s1) for _, s0, s1, _ in SCENES]
END = round(t, 3)
TAIL = 1.9


def at_src(s):
    """giây trên video gốc → giây trên video ra (đặt chữ đúng khoảnh khắc)."""
    for name, s0, s1, sp in SCENES:
        if s < s1 - 1e-3: return round(AT[name] + max(0.0, s - s0) / sp, 3)
    return END
