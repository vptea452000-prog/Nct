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
_S = [("bell", 0, 17, 1.06),                # gõ chuông
      ("dive", 17, 70, 1.06),               # Hawlucha lao từ trời xuống sân
      ("flash1", 70, 74, 1.00),
      ("land", 74, 88, 1.06),
      ("pose", 88, 131, 1.06),
      ("eye", 131, 174, 1.22),              # liếc sang bên
      ("steal", 174, 218, 1.07),            # Scrafty vứt búa, giấu chuông vào quần
      ("shrug", 218, 251, 1.22),            # nhún vai "ai, tôi á?"
      ("run", 251, 275, 1.06),
      ("crowd", 275, 315, 1.06),            # chạy qua khán đài
      ("popcorn", 315, 321, 1.06),
      ("chase", 321, 331, 1.06),
      ("near", 331, 349, 1.06),
      ("flash2", 349, 352, 1.00),
      ("hit1", 352, 369, 1.06),
      ("pole", 369, 405, 1.06),             # bám cột cờ
      ("roof", 405, 426, 1.06),
      ("dance", 426, 455, 1.06),            # breakdance
      ("dragon", 455, 498, 1.06),           # Dragon Tail
      ("block", 498, 532, 1.06),            # đánh giáp lá cà
      ("grip", 532, 555, 1.22),
      ("flash3", 555, 559, 1.00),           # húc đầu
      ("bonk", 559, 589, 1.06),
      ("grin", 589, 608, 1.22),
      ("speed", 608, 630, 1.06),
      ("look", 630, 646, 1.22),
      ("shade", 646, 665, 1.22),            # bóng chim trên mái
      ("moon", 665, 701, 1.13),
      ("slam", 701, 718, 1.06),             # trùm quần đỡ đòn
      ("slash", 718, 736, 1.06),
      ("shed", 736, 780, 1.06),             # lột da (Shed Skin)
      ("redeye", 780, 797, 1.06),
      ("fist", 797, 822, 1.06),
      ("punch", 822, 841, 1.06),            # Sucker Punch
      ("grab", 841, 859, 1.06),
      ("banner", 859, 889, 1.06),           # xuyên thủng băng rôn
      ("city", 889, 932, 1.15),
      ("train", 932, 982, 1.06),            # đáp xuống nóc tàu
      ("wave", 982, 1002, 1.06),
      ("flash4", 1002, 1005, 1.00),
      ("boom", 1005, 1023, 1.06),
      ("stroll", 1023, 1060, 1.06),
      ("behind", 1060, 1080, 1.06),
      ("clash", 1080, 1093, 1.06),
      ("jump", 1093, 1118, 1.06),
      ("spark", 1118, 1134, 1.06),          # chân bốc lửa
      ("blaze", 1134, 1144, 1.06)]          # Blaze Kick sát mặt Scrafty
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
