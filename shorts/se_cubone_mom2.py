"""RayquazaMG #30 — Chuyện của Cubone, PHẦN 2/3. Fan animation.
Cốt truyện: Cubone tập đánh vào gốc cây, gặp bạn cài hoa đem trả khúc xương → cười lại lần đầu, cùng ngắm hoàng hôn → bầy Mandibuzz quay lại, Cubone lấy thân che cho bạn đúng như mẹ ngày xưa.
Nguồn 1920x1080 ngang 16:9 (cờ xoay -90), 60 khung/giây → src_raw.mp4 bỏ cờ xoay, 30 khung/giây, 45,3 s. Giữ đủ cảnh."""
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
_S = [("bone", 0, 34, 1.22),
      ("train", 34, 171, 1.18),
      ("smash", 171, 253, 1.22),
      ("miss", 253, 348, 1.08),               # trượt tay, khúc xương bay mất
      ("meet", 348, 498, 1.15),               # bạn cài hoa trả lại khúc xương
      ("teach", 498, 607, 1.22),
      ("laugh", 607, 641, 1.06),
      ("wide", 641, 689, 1.22),
      ("walk", 689, 743, 1.06),
      ("rock", 743, 834, 1.12),
      ("sunset", 834, 963, 1.22),
      ("sleep", 963, 998, 1.06),
      ("flower", 998, 1025, 1.06),            # bóng đen lướt qua ở khung 1017
      ("wake", 1025, 1066, 1.22),
      ("block", 1066, 1107, 1.22),
      ("claw", 1107, 1148, 1.06),
      ("swing", 1148, 1183, 1.06),
      ("tumble", 1183, 1210, 1.06),
      ("stand", 1210, 1243, 1.06),
      ("shield", 1243, 1256, 1.06),           # che cho bạn
      ("slash", 1256, 1260, 1.00),
      ("flash", 1260, 1263, 1.00),
      ("hit", 1263, 1276, 1.20),
      ("down", 1276, 1312, 1.06),
      ("dark", 1312, 1358, 1.00)]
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
