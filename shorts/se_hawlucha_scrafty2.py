"""RayquazaMG #27 — Hawlucha vs Scrafty, PHẦN 2/3 (trận hài). Fan animation.
Cốt truyện: Scrafty bật khiên chặn Blaze Kick → khoe chuông → Hawlucha quay lại → Mega Hawlucha → đấm trúng chuông trong quần → Mega Scrafty → quăng nhau từ nóc tàu tới công trường, bật ra hai phía (hết phần 2).
Nguồn 1280x720 ngang 16:9 (cờ xoay -90), 30 khung/giây SẴN (phần 1 là 60) → src_raw.mp4 bỏ cờ xoay, KHÔNG bỏ bớt khung, 45,1 s. Giữ đủ cảnh."""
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
_S = [("smirk", 0, 11, 1.06),
      ("shield", 11, 17, 1.06),             # bật khiên Protect
      ("kickoff", 17, 68, 1.06),            # hất Hawlucha vào biển quảng cáo
      ("skip", 68, 125, 1.10),              # nhảy chân sáo, trượt trên nóc tàu
      ("bell", 125, 172, 1.06),             # móc chuông ra khoe, thấy bóng phản chiếu
      ("panic", 172, 182, 1.06),
      ("cross", 182, 208, 1.06),            # Hawlucha xé biển quảng cáo
      ("rush", 208, 240, 1.06),
      ("hide", 240, 297, 1.06),             # nhét chuông lại vào quần, đánh tay đôi
      ("blast", 297, 344, 1.06),            # Blaze Kick phá khiên
      ("flash1", 344, 347, 1.00),
      ("floor", 347, 354, 1.06),
      ("roof", 354, 363, 1.06),
      ("trade", 363, 411, 1.06),
      ("spit", 411, 443, 1.06),             # phun độc
      ("glow", 443, 497, 1.06),             # Mega Hawlucha biến hình
      ("flash2", 497, 501, 1.00),
      ("mega1", 501, 515, 1.06),
      ("fists", 515, 548, 1.06),
      ("pants", 548, 580, 1.06),            # đấm trúng cái chuông trong quần
      ("spin", 580, 633, 1.06),
      ("mega2", 633, 651, 1.06),            # Mega Scrafty
      ("eyes", 651, 660, 1.07),
      ("duel", 660, 695, 1.06),
      ("flips", 695, 750, 1.06),
      ("flash3", 750, 754, 1.00),
      ("dizzy", 754, 781, 1.06),
      ("grab", 781, 847, 1.06),             # ôm bay lên trời
      ("meteor", 847, 862, 1.06),
      ("flash4", 862, 865, 1.00),
      ("crater", 865, 888, 1.06),
      ("crater2", 888, 931, 1.06),
      ("run", 931, 1002, 1.06),
      ("gut", 1002, 1045, 1.16),            # đấm bụng, kẹp tay
      ("whirl", 1045, 1059, 1.06),
      ("flash5", 1059, 1063, 1.00),
      ("away", 1063, 1102, 1.06),
      ("claws", 1102, 1160, 1.06),
      ("site", 1160, 1245, 1.06),           # công trường
      ("land", 1245, 1302, 1.06),
      ("xclash", 1302, 1328, 1.06),
      ("flash6", 1328, 1332, 1.00),
      ("apart", 1332, 1352, 1.06)]          # bật ra hai phía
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
