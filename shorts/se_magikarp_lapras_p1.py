"""RayquazaMG #17 (phần 1) — Magikarp vs Lapras (hồ nước ngày nắng), kết: Magikarp tiến hoá thành Gyarados. Fan animation.
Nguồn 1080x1350 dọc, 60 khung/giây nhân đôi → src_raw.mp4 đã đưa về 30 khung/giây (nhịp vẽ thật ~20 hình/giây), 38,9 s.
Giữ trọn phim. Mở đầu/hồi phục tua 1,1–1,15; cú va chạm và cảnh tiến hoá chậm 0,88–0,95."""
CHANNEL = "RayquazaMG"
CHANNEL_Y = 1800
ZOOM_CY = 960
FLIP = False
SRC_FPS = 30
WM_BOX = None
CROP = (0, 0, 1080, 1350)
TEXT_SEGMENTS = []
TEXT_BAND = (0, 1)
SMART_FILL = False
MUSIC_OFFSET = 0.0
NO_STRETCH = True

# (tên, nguồn_đầu, nguồn_cuối, tốc_độ)
SCENES = [("calm", 0.00, 1.5667, 1.15),              # Lapras lim dim trên hồ
          ("swim", 1.5667, 2.90, 1.00),              # Magikarp vọt lên từ đám rong
          ("leap", 2.90, 3.7333, 0.95),          # nhảy khỏi mặt nước
          ("splash", 3.7333, 5.5667, 1.10),      # rơi tõm trước mặt Lapras
          ("tackle", 5.5667, 9.5333, 1.00),      # húc mai 6.0, bật ra; cầu vồng 9.0
          ("under", 9.5333, 13.5667, 1.00),      # húc bụng 10.13; bị vây quạt 12.0, chìm
          ("floor", 13.5667, 17.2333, 1.12),     # chạm đáy 14.0, lại bơi lên
          ("jump", 17.2333, 19.30, 1.00),        # Lapras bật lên không 18.0
          ("slam", 19.30, 20.7667, 0.95),        # Body Slam (trắng đen), sóng hất Magikarp lên trời
          ("dive", 20.7667, 22.9667, 0.95),      # lao xuống đầu Lapras
          ("bonk", 22.9667, 24.30, 0.90),        # húc trúng đầu (trắng đen 22.97–23.13)
          ("glare", 24.30, 27.6333, 1.05),       # Lapras giận; Hydro Pump 26.1, bắn 26.95
          ("pump", 27.6333, 31.6667, 1.00),      # né được, tia nước uốn theo 28.2, rơi xuống nước 30.6
          ("sink", 31.6667, 36.3667, 1.12),      # kiệt sức; mở mắt 34.8; lao xuống 36.1
          ("evolve", 36.3667, 38.8667, 0.88)]    # đuôi chạm đáy, phát sáng 36.85, Gyarados 37.4
CUTS, AT, t = [], {}, 0.0
for name, s0, s1, sp in SCENES:
    AT[name] = round(t, 4); CUTS.append((round(t, 4), (s0, s1), sp)); t += (s1 - s0) / sp
SHOTS = [(s0, s1) for _, s0, s1, _ in SCENES]
END = round(t, 3)
TAIL = 0.9


def at_src(s):
    """giây trên video gốc → giây trên video ra (đặt chữ đúng khoảnh khắc)."""
    for name, s0, s1, sp in SCENES:
        if s < s1 - 1e-3: return round(AT[name] + max(0.0, s - s0) / sp, 3)      # rơi vào đoạn đã cắt → đầu cảnh kế
    return END
