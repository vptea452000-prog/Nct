"""RayquazaMG #31 — Chuyện của Cubone, PHẦN 3/3. Fan animation.
Cốt truyện: nhớ lại cái ôm của mẹ, Cubone đứng dậy → tiến hóa thành Alolan Marowak → quét sạch bầy Mandibuzz bằng lửa xanh → ôm bạn; ngọn lửa hóa thành con bướm vàng bay lên trăng.
Nguồn 1920x1080 ngang 16:9 (cờ xoay -90), 60 khung/giây → src_raw.mp4 bỏ cờ xoay, 30 khung/giây, 26,3 s. Giữ đủ cảnh."""
CHANNEL = "RayquazaMG"
FLIP = False
SRC_FPS = 30
WM_BOX = None
CROP = (0, 0, 1920, 1080)
TEXT_SEGMENTS = []
TEXT_BAND = (0, 1)
SMART_FILL = False
MUSIC_OFFSET = 0.0
NO_STRETCH = True

F = lambda n: n / 30.0
# (tên, khung_đầu, khung_cuối, tốc_độ)
_S = [("eye", 0, 21, 1.00),
      ("mom", 21, 62, 1.00),                  # nhớ cái ôm của mẹ
      ("rise", 62, 90, 1.06),
      ("evolve", 90, 254, 1.10),              # tiến hóa
      ("mark", 254, 286, 1.22),
      ("ring", 286, 309, 1.06),               # vòng lửa xanh
      ("clash", 309, 344, 1.06),
      ("jab", 344, 365, 1.21),
      ("flash1", 365, 369, 1.00),
      ("hurt", 369, 377, 1.06),
      ("leap", 377, 404, 1.22),
      ("wheel", 404, 433, 1.06),
      ("slam", 433, 474, 1.11),
      ("three", 474, 499, 1.06),
      ("moon", 499, 527, 1.15),
      ("crack", 527, 554, 1.06),
      ("sky", 554, 583, 1.22),
      ("rock", 583, 599, 1.06),
      ("flash2", 599, 610, 1.00),
      ("boom", 610, 652, 1.06),
      ("after", 652, 694, 1.06),
      ("hug", 694, 735, 1.00),
      ("moth", 735, 788, 1.00)]               # ngọn lửa hóa thành bướm bay lên trăng
SCENES = [(n, F(a), F(b), v) for n, a, b, v in _S]
CUTS, AT, t = [], {}, 0.0
for name, s0, s1, sp in SCENES:
    AT[name] = round(t, 4); CUTS.append((round(t, 4), (s0, s1), sp)); t += (s1 - s0) / sp
SHOTS = [(s0, s1) for _, s0, s1, _ in SCENES]
END = round(t, 3)
TAIL = 3.0


def at_src(s):
    """giây trên video gốc → giây trên video ra (đặt chữ đúng khoảnh khắc)."""
    for name, s0, s1, sp in SCENES:
        if s < s1 - 1e-3: return round(AT[name] + max(0.0, s - s0) / sp, 3)
    return END
