"""RayquazaMG #26 — Hawlucha vs Scrafty, PHẦN 1/3 (trận hài). Fan animation.
Cốt truyện: Hawlucha ra sân hoành tráng → Scrafty trộm chuông võ đài giấu vào quần rồi chạy → rượt qua khán đài, lên mái, rơi khỏi sân, đánh trên nóc tàu → Hawlucha tung Blaze Kick (hết phần 1).
Nguồn 1280x720 ngang 16:9 (cờ xoay -90) → src_raw.mp4 bỏ cờ xoay, 30 khung/giây, 38,1 s (cách làm: xem #23). Giữ đủ cảnh; đoạn toàn cảnh thành phố tua nhẹ."""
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
_S = [("bell", 0, 17, 0.92),                # gõ chuông
      ("dive", 17, 70, 0.98),               # Hawlucha lao từ trời xuống sân
      ("flash1", 70, 74, 0.60),
      ("land", 74, 88, 1.00),
      ("pose", 88, 131, 0.98),
      ("eye", 131, 174, 1.08),              # liếc sang bên
      ("steal", 174, 218, 0.88),            # Scrafty vứt búa, giấu chuông vào quần
      ("shrug", 218, 251, 0.95),            # nhún vai "ai, tôi á?"
      ("run", 251, 275, 0.92),
      ("crowd", 275, 315, 0.92),            # chạy qua khán đài
      ("popcorn", 315, 321, 0.92),
      ("chase", 321, 331, 0.90),
      ("near", 331, 349, 0.92),
      ("flash2", 349, 352, 0.55),
      ("hit1", 352, 369, 0.92),
      ("pole", 369, 405, 0.90),             # bám cột cờ
      ("roof", 405, 426, 1.00),
      ("dance", 426, 455, 0.92),            # breakdance
      ("dragon", 455, 498, 0.92),           # Dragon Tail
      ("block", 498, 532, 0.88),            # đánh giáp lá cà
      ("grip", 532, 555, 0.90),
      ("flash3", 555, 559, 0.60),           # húc đầu
      ("bonk", 559, 589, 0.95),
      ("grin", 589, 608, 0.90),
      ("speed", 608, 630, 0.92),
      ("look", 630, 646, 0.95),
      ("shade", 646, 665, 1.00),            # bóng chim trên mái
      ("moon", 665, 701, 0.97),
      ("slam", 701, 718, 0.88),             # trùm quần đỡ đòn
      ("slash", 718, 736, 0.90),
      ("shed", 736, 780, 0.97),             # lột da (Shed Skin)
      ("redeye", 780, 797, 0.88),
      ("fist", 797, 822, 0.90),
      ("punch", 822, 841, 0.88),            # Sucker Punch
      ("grab", 841, 859, 0.95),
      ("banner", 859, 889, 0.98),           # xuyên thủng băng rôn
      ("city", 889, 932, 1.15),
      ("train", 932, 982, 1.00),            # đáp xuống nóc tàu
      ("wave", 982, 1002, 0.90),
      ("flash4", 1002, 1005, 0.55),
      ("boom", 1005, 1023, 0.95),
      ("stroll", 1023, 1060, 1.00),
      ("behind", 1060, 1080, 0.90),
      ("clash", 1080, 1093, 0.80),
      ("jump", 1093, 1118, 0.95),
      ("spark", 1118, 1134, 0.88),          # chân bốc lửa
      ("blaze", 1134, 1144, 0.60)]          # Blaze Kick sát mặt Scrafty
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
