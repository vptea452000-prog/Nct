"""RayquazaMG #15 — Ceruledge vs Gengar (hoang mạc đêm), fan animation.
Video gốc 720x900 dọc (4:5; file lưu 900x720 + cờ xoay -90°, OpenCV tự xoay), 30 khung/giây (nhịp vẽ thật ~21 hình/giây), 48,7 s.
Chỉ bỏ 1,4 s đầu (toàn cảnh tối, nhân vật bé xíu); còn lại giữ trọn. Đoạn đi/chờ tua 1,1–1,15; khoảnh khắc nghẹt thở chậm 0,9–0,95."""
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
SCENES = [("walk", 1.40, 3.6333, 1.10),       # Ceruledge bước tới, bùng lửa hai kiếm 3.1
          ("charge", 3.6333, 5.30, 1.00),     # Gengar cười, tụ Shadow Ball
          ("slice", 5.30, 8.1667, 1.00),      # chém bay quả cầu 6.27, nổ trên trời 7.1
          ("smoke", 8.1667, 10.40, 1.10),     # bước ra khỏi khói, múa kiếm
          ("fade", 10.40, 11.90, 1.05),       # Gengar tan vào bóng tối
          ("behind", 11.90, 13.9667, 1.05),   # cổng mở 12.5, Gengar hiện sau lưng 12.95
          ("point", 13.9667, 15.30, 1.00),    # Shadow Ball sát lưng, nổ 15.1
          ("escape", 15.30, 17.5667, 1.05),   # lao ra khỏi vụ nổ, đáp đất
          ("angry", 17.5667, 19.2333, 1.00),  # Gengar cười sau lưng; bùng lửa xanh 18.4
          ("dash", 19.2333, 21.2333, 1.05),   # lao tới, chém 20.95
          ("ghost", 21.2333, 22.9667, 0.95),  # chém trúng... nhưng Gengar hiện lại
          ("glare", 22.9667, 27.4333, 1.00),  # mắt rực sáng, kiếm cháy đỏ 24.3, chém liên hoàn 25.6
          ("dodge", 27.4333, 30.3333, 1.00),  # Gengar chui cổng né 3 nhát
          ("laugh", 30.3333, 32.00, 1.05),    # Gengar cười, tích lực
          ("cannon", 32.00, 34.70, 1.00),     # quả cầu khổng lồ 32.4, chặn bằng hai kiếm 33.87
          ("hold", 34.70, 37.5667, 1.05),     # gồng chống, đất vỡ
          ("sky", 37.5667, 39.80, 1.00),      # hất lên trời, nổ 38.6
          ("return", 39.80, 41.8333, 1.05),   # bắt chéo kiếm, lao tới
          ("miss", 41.8333, 44.70, 1.00),     # chém 42.67, 43.37 đều trượt; Gengar tụ cầu lần cuối 44.2
          ("final", 44.70, 46.90, 0.95),      # kiếm đụng cầu 45.17
          ("end", 46.90, 48.63, 0.85)]        # khói tan, hai bên về lại chỗ cũ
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
