"""RayquazaMG #16 — Emboar vs Serperior (rừng thác mùa thu), fan animation.
Video gốc 720x900 dọc (4:5; file lưu 900x720 + cờ xoay -90°, OpenCV tự xoay), 30 khung/giây (nhịp vẽ thật ~22 hình/giây), 49,2 s.
Giữ trọn phim. Đoạn tụ lực/bị trói tua 1,1–1,2; cú đánh lớn và cảnh kết chậm 0,9–0,95."""
CHANNEL = "RayquazaMG"
CHANNEL_Y = 1800
ZOOM_CY = 960
FLIP = False
SRC_FPS = 30
WM_BOX = None
CROP = (0, 0, 720, 900)
TEXT_SEGMENTS = []
TEXT_BAND = (0, 1)
SMART_FILL = False
MUSIC_OFFSET = 0.0
NO_STRETCH = True

# (tên, nguồn_đầu, nguồn_cuối, tốc_độ)
SCENES = [("stomp", 0.00, 2.0667, 1.15),        # Emboar giậm chân, bùng lửa 1.0
          ("charge", 2.0667, 3.4333, 1.00),     # lao tới
          ("wrap", 3.4333, 6.80, 1.05),         # đấm trúng mặt 3.55; Serperior quấn tay 4.8, níu gốc cây 5.6, bật gốc 6.55
          ("flame", 6.80, 10.1333, 1.00),       # vung cả cây; phun lửa 8.2; Serperior trườn né
          ("dive", 10.1333, 11.8667, 1.10),     # lặn xuống nước, tạo Energy Ball
          ("volley", 11.8667, 14.0333, 1.05),   # đấu cầu lá với lửa, trúng 13.3
          ("solar", 14.0333, 16.60, 1.20),      # tụ Solar Beam
          ("swirl", 16.60, 19.1333, 1.10),      # Emboar giậm, lửa cuộn vây kín
          ("beam", 19.1333, 20.70, 0.95),       # Solar Beam bắn trúng
          ("slam", 20.70, 24.5667, 1.00),       # đội tia sáng đi tới, quật xuống đất 22.87, văng qua thác
          ("roots", 24.5667, 28.4667, 1.05),    # đứng dậy, cắm đuôi gọi rễ cây 25.6; rễ quất tới 27.3
          ("bind", 28.4667, 32.90, 1.15),       # bị trói; bùng lửa 31.2; tắt lửa 32.3
          ("stare", 32.90, 36.0667, 1.15),      # mắt vẫn sáng; rễ nứt 35.6
          ("burst", 36.0667, 37.3667, 0.95),    # đốt đứt rễ
          ("again", 37.3667, 38.7333, 1.10),    # gọi thêm rễ
          ("ignite", 38.7333, 40.1333, 0.92),   # bùng cháy toàn thân, cận mắt 39.6
          ("blitz", 40.1333, 41.90, 1.05),      # Flare Blitz xuyên rễ
          ("wall", 41.90, 42.90, 1.00),         # tường rễ vỡ 42.3
          ("clash", 42.90, 45.20, 0.95),        # giáp mặt, nổ 44.1
          ("crater", 45.20, 46.8667, 1.05),     # hố cháy
          ("end", 46.8667, 49.17, 0.85)]        # cả hai cùng gục
CUTS, AT, t = [], {}, 0.0
for name, s0, s1, sp in SCENES:
    AT[name] = round(t, 4); CUTS.append((round(t, 4), (s0, s1), sp)); t += (s1 - s0) / sp
SHOTS = [(s0, s1) for _, s0, s1, _ in SCENES]
END = round(t, 3)
TAIL = 0.6


def at_src(s):
    """giây trên video gốc → giây trên video ra (đặt chữ đúng khoảnh khắc)."""
    for name, s0, s1, sp in SCENES:
        if s < s1 - 1e-3: return round(AT[name] + max(0.0, s - s0) / sp, 3)      # rơi vào đoạn đã cắt → đầu cảnh kế
    return END
