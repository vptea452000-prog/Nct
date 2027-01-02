"""RayquazaMG #24 — Charizard vs Tyranitar, PHẦN 1/2. Fan animation.
Cốt truyện: Charizard bố về hang, dạy con phun lửa → Tyranitar tới → bố đánh hết sức → bị đá đè gục → Charmander con đứng ra che cho bố → Tyranitar tụ Hyper Beam (hết phần 1).
Nguồn 1280x720 ngang 16:9 (cờ xoay -90) → src_raw.mp4 bỏ cờ xoay, 30 khung/giây, 54,8 s (cách làm: xem #23). Không bỏ cảnh nào; cảnh bay/khói tua nhẹ, cú va chạm và đoạn con khóc chậm lại."""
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
_S = [("fly", 0, 46, 1.08),                 # Charizard bay trên sông dung nham
      ("cave", 46, 89, 1.12),               # hang của cả bầy
      ("land", 89, 131, 1.12),
      ("teach", 131, 146, 1.00),            # bố cúi xuống con
      ("roar1", 146, 174, 1.00),            # bố gầm mẫu
      ("tiny", 174, 209, 0.97),             # con phun đốm lửa bé
      ("nuzzle", 209, 246, 1.00),           # dụi đầu
      ("shake", 246, 274, 1.05),            # hòn đá rung
      ("foot", 274, 302, 1.05),             # bàn chân khổng lồ
      ("ttar", 302, 330, 0.92),             # Tyranitar hiện ra
      ("shield", 330, 359, 1.00),           # bố chắn trước cả đàn
      ("go", 359, 393, 1.12),
      ("weave", 393, 428, 1.00),            # lách qua cột đá
      ("fire1", 428, 462, 1.00),
      ("fire2", 462, 503, 1.00),            # phun lửa, Tyranitar bước ra khỏi lửa
      ("stomp", 503, 537, 1.02),            # dựng cột đá
      ("dodge", 537, 572, 0.97),
      ("rush", 572, 601, 1.00),
      ("claw1", 601, 606, 0.80),
      ("flash1", 606, 609, 0.55),           # chém 1 (trắng đen)
      ("cut1", 609, 631, 0.98),
      ("claw2", 631, 646, 0.92),
      ("hit2", 646, 652, 0.75),             # chém 2
      ("grin", 652, 676, 1.00),             # Tyranitar cười
      ("wrap", 676, 706, 0.97),             # cuộn cánh, bốc cháy
      ("face", 706, 710, 0.75),
      ("blitz", 710, 747, 1.00),            # Flare Blitz lao xuống
      ("push", 747, 778, 1.02),
      ("flash2", 778, 785, 0.62),           # nổ (trắng đen)
      ("boom", 785, 806, 1.02),
      ("tail", 806, 831, 0.88),             # quật đuôi
      ("wall", 831, 847, 0.85),             # văng vào vách đá
      ("tumble", 847, 885, 1.02),
      ("look", 885, 920, 1.00),             # ngoái nhìn hang
      ("again", 920, 953, 1.02),
      ("throw", 953, 991, 1.05),            # quật Tyranitar lún xuống đất
      ("mount", 991, 1020, 1.05),           # đỉnh núi nổ, đá bay
      ("rocks", 1020, 1056, 0.97),          # né đá
      ("hurt", 1056, 1077, 0.90),           # trúng đá
      ("eye", 1077, 1081, 0.60),
      ("big", 1081, 1098, 0.88),            # tảng đá khổng lồ
      ("flash3", 1098, 1104, 0.60),         # trúng (trắng đen)
      ("drop", 1104, 1135, 0.98),           # rơi xuống vực
      ("fog", 1135, 1179, 1.12),
      ("try", 1179, 1222, 1.05),            # cố ngẩng đầu
      ("flame", 1222, 1262, 1.15),          # lửa đuôi leo lét
      ("run", 1262, 1318, 1.05),            # con chạy tới
      ("hug", 1318, 1355, 1.02),
      ("cry", 1355, 1384, 0.97),
      ("close", 1384, 1427, 1.10),          # áp mặt vào bố
      ("shadow", 1427, 1471, 1.10),         # bóng Tyranitar
      ("stand", 1471, 1515, 0.97),          # con dang tay che bố
      ("small", 1515, 1528, 0.90),
      ("ember", 1528, 1558, 0.92),          # đốm lửa vào ngực Tyranitar
      ("dadeye", 1558, 1576, 1.00),
      ("mirror", 1576, 1604, 1.00),         # hình con trong mắt bố
      ("grip", 1604, 1621, 0.88),           # vuốt bấu đất
      ("beam", 1621, 1644, 0.72)]           # Hyper Beam sắp bắn
SCENES = [(n, F(a), F(b), v) for n, a, b, v in _S]
CUTS, AT, t = [], {}, 0.0
for name, s0, s1, sp in SCENES:
    AT[name] = round(t, 4); CUTS.append((round(t, 4), (s0, s1), sp)); t += (s1 - s0) / sp
SHOTS = [(s0, s1) for _, s0, s1, _ in SCENES]
END = round(t, 3)
TAIL = 2.2


def at_src(s):
    """giây trên video gốc → giây trên video ra (đặt chữ đúng khoảnh khắc)."""
    for name, s0, s1, sp in SCENES:
        if s < s1 - 1e-3: return round(AT[name] + max(0.0, s - s0) / sp, 3)
    return END
