"""RayquazaMG #28 — Hawlucha vs Scrafty, PHẦN 3/3 (hết). Fan animation.
Cốt truyện: Hyper Beam đấu mũi khoan → cả hai kiệt sức, Scrafty ngắm cái chuông → đánh trận cuối trên trời → Hawlucha chụp được chuông và cứu Scrafty → Scrafty chỉ về võ đài tự làm của ba bé Scraggy còn thiếu cái chuông → hồi tưởng: mấy bé chỉ được xem từ ngoài hàng rào.
Nguồn 1280x720 ngang 16:9 (cờ xoay -90), 60 khung/giây → src_raw.mp4 bỏ cờ xoay, 30 khung/giây, 45,9 s. Giữ đủ cảnh; đoạn kết để chậm cho kịp cảm xúc."""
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
_S = [("charge", 0, 19, 0.90),
      ("beam", 19, 40, 0.95),               # Hyper Beam
      ("dodge", 40, 83, 0.95),              # Hawlucha xoay thành mũi khoan
      ("beam2", 83, 90, 0.90),
      ("flash1", 90, 94, 0.60),
      ("push", 94, 169, 1.00),
      ("tower", 169, 189, 1.00),            # tòa nhà nổ
      ("flash2", 189, 192, 0.55),
      ("cloud", 192, 228, 1.10),
      ("after", 228, 271, 1.05),
      ("rest", 271, 343, 1.00),             # Scrafty ngồi ngắm chuông
      ("again", 343, 392, 0.95),
      ("wings", 392, 400, 0.90),
      ("ceiling", 400, 457, 0.98),          # xuyên trần nhà, nắm tay nhau trên trời
      ("eye", 457, 482, 0.90),              # võ đài phản chiếu trong mắt
      ("brawl", 482, 530, 0.93),
      ("knee", 530, 540, 0.90),
      ("dark", 540, 551, 0.90),
      ("leap", 551, 565, 0.95),
      ("high", 565, 585, 0.95),
      ("kick", 585, 608, 0.95),
      ("scale", 608, 618, 0.90),
      ("bird", 618, 665, 0.95),             # Brave Bird
      ("rock", 665, 722, 0.93),             # Head Smash
      ("meet", 722, 728, 0.85),
      ("flash3", 728, 732, 0.65),
      ("boom", 732, 765, 0.90),
      ("fall", 765, 835, 1.00),             # hết Mega, chuông tuột khỏi tay
      ("catch", 835, 894, 0.95),            # Hawlucha chụp chuông + cứu Scrafty
      ("point", 894, 994, 1.12),            # bay về võ đài tự làm
      ("kids", 994, 1052, 0.92),            # ba bé Scraggy
      ("hug", 1052, 1094, 0.92),
      ("drawing", 1094, 1200, 1.05),        # ổ chuông trống + bức vẽ
      ("fence", 1200, 1378, 1.00)]          # hồi tưởng ngoài hàng rào, cửa sập xuống
SCENES = [(n, F(a), F(b), v) for n, a, b, v in _S]
CUTS, AT, t = [], {}, 0.0
for name, s0, s1, sp in SCENES:
    AT[name] = round(t, 4); CUTS.append((round(t, 4), (s0, s1), sp)); t += (s1 - s0) / sp
SHOTS = [(s0, s1) for _, s0, s1, _ in SCENES]
END = round(t, 3)
TAIL = 2.6


def at_src(s):
    """giây trên video gốc → giây trên video ra (đặt chữ đúng khoảnh khắc)."""
    for name, s0, s1, sp in SCENES:
        if s < s1 - 1e-3: return round(AT[name] + max(0.0, s - s0) / sp, 3)
    return END
