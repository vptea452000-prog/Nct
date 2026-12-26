"""RayquazaMG #14 — Greninja vs Lucario (thác nước mùa thu), chưa rõ tác giả.
Video gốc 720x900 dọc (4:5; file lưu 900x720 + cờ xoay -90°, OpenCV tự xoay), 30 khung/giây (nhịp vẽ thật ~21 hình/giây), 44 s.
Giữ gần như trọn phim, chỉ bỏ ~0,5 s sương trắng. Cảnh chờ/bay lên tua 1,1–1,2; khoảnh khắc cảm xúc (mở mắt, lá dừng lại, kết) chậm 0,9–0,95."""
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
SCENES = [("open", 0.00, 1.7333, 0.95),     # lao vào nhau, chạm đòn 1.2
          ("brawl", 1.7333, 4.50, 1.00),    # cận chiến
          ("top", 4.50, 5.7667, 1.05),      # đấm nhau nhìn từ trên
          ("sweep", 5.7667, 7.00, 0.95),    # quét chân rồi đá 6.55
          ("rock", 7.00, 8.1333, 1.05),     # Lucario đập vào vách đá
          ("rise", 8.1333, 9.9333, 1.15),   # Greninja tạo phi tiêu nước
          ("skim", 9.9333, 11.1667, 1.05),  # phi tiêu lướt mặt nước
          ("punch", 11.1667, 12.70, 1.00),  # né 11.6, đấm vỡ 12.13
          ("ring", 12.70, 14.0333, 1.00),   # bị phân thân bao vây
          ("shut", 14.0333, 16.0667, 1.15), # Lucario nhắm mắt
          ("dark", 16.0667, 17.9333, 1.00), # bóng tối, cảm nhận hào quang (bản thật sáng lên 17.0)
          ("eyes", 17.9333, 19.5667, 0.92), # mở mắt 18.6
          ("catch", 19.5667, 22.1333, 1.00),# bắt được cú đá, quăng
          ("fall", 22.1333, 24.1333, 1.15), # Greninja rơi vào thác
          ("aura", 24.1333, 27.00, 1.15),   # Lucario tụ Aura Sphere khổng lồ
          ("leap", 27.00, 29.2667, 1.10),   # Greninja vọt lên, tạo phi tiêu khổng lồ
          ("launch", 29.2667, 31.6667, 1.20),
          ("clash", 31.6667, 33.1333, 1.00),
          ("leaf", 33.1333, 33.90, 0.88),   # lá đỏ lơ lửng, thời gian như dừng lại
          ("boom", 33.90, 36.4667, 1.05),
          ("mist", 36.95, 41.40, 1.05),     # sương tan, cả hai còn đứng; lao vào 39.6; đòn dừng trước mặt 40.3
          ("end", 41.40, 43.93, 0.90)]      # hạ tay, nhìn nhau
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
