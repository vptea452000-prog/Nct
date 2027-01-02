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
_S = [("charge", 0, 19, 1.09),
      ("beam", 19, 40, 1.06),               # Hyper Beam
      ("dodge", 40, 83, 1.06),              # Hawlucha xoay thành mũi khoan
      ("beam2", 83, 90, 1.22),
      ("flash1", 90, 94, 1.00),
      ("push", 94, 169, 1.06),
      ("tower", 169, 189, 1.06),            # tòa nhà nổ
      ("flash2", 189, 192, 1.00),
      ("cloud", 192, 228, 1.10),
      ("after", 228, 271, 1.06),
      ("rest", 271, 343, 1.00),             # Scrafty ngồi ngắm chuông
      ("again", 343, 392, 1.06),
      ("wings", 392, 400, 1.06),
      ("ceiling", 400, 457, 1.06),          # xuyên trần nhà, nắm tay nhau trên trời
      ("eye", 457, 482, 1.22),              # võ đài phản chiếu trong mắt
      ("brawl", 482, 530, 1.06),
      ("knee", 530, 540, 1.06),
      ("dark", 540, 551, 1.06),
      ("leap", 551, 565, 1.06),
      ("high", 565, 585, 1.06),
      ("kick", 585, 608, 1.06),
      ("scale", 608, 618, 1.06),
      ("bird", 618, 665, 1.06),             # Brave Bird
      ("rock", 665, 722, 1.06),             # Head Smash
      ("meet", 722, 728, 1.06),
      ("flash3", 728, 732, 1.00),
      ("boom", 732, 765, 1.06),
      ("fall", 765, 835, 1.00),             # hết Mega, chuông tuột khỏi tay
      ("catch", 835, 894, 1.06),            # Hawlucha chụp chuông + cứu Scrafty
      ("point", 894, 994, 1.12),            # bay về võ đài tự làm
      ("kids", 994, 1052, 1.00),            # ba bé Scraggy
      ("hug", 1052, 1094, 1.00),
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
