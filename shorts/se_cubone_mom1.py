"""RayquazaMG #29 — Chuyện của Cubone, PHẦN 1/3. Fan animation.
Cốt truyện: bé Cubone chơi với con bướm vàng, chạy vào lòng mẹ Marowak → bầy Mandibuzz kéo tới, mẹ đánh lại rồi lấy thân che cho con → mẹ mất → con bướm quay lại, bé đội hộp sọ của mẹ.
Nguồn 1920x1080 ngang 16:9 (cờ xoay -90), 60 khung/giây → src_raw.mp4 bỏ cờ xoay, 30 khung/giây, 37,5 s. Giữ đủ cảnh."""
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
_S = [("play", 0, 82, 1.06),                  # bướm đậu lên mũi
      ("run", 82, 191, 1.15),                 # chạy vào lòng mẹ
      ("hug", 191, 273, 1.06),                # bóng đen lướt qua ở khung 230
      ("birds", 273, 327, 1.11),
      ("fight", 327, 410, 1.06),
      ("look", 410, 432, 1.06),               # mẹ thấy một con lao vào bé
      ("shield", 432, 519, 1.12),             # lấy thân che cho con
      ("fall", 519, 682, 1.00),               # ôm con rồi ngã xuống
      ("tears", 682, 791, 1.00),
      ("skull", 791, 900, 1.12),              # hộp sọ + con bướm
      ("reach", 900, 982, 1.00),
      ("memory", 982, 1024, 1.00),
      ("wear", 1024, 1124, 1.00)]             # đội hộp sọ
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
