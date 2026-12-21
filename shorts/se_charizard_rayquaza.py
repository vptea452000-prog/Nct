"""RayquazaMG #12 — Mega Charizard X vs Rayquaza (fan animation).
Video gốc 720x900 dọc (4:5; file lưu 900x720 + cờ xoay -90°, OpenCV tự xoay), 30 khung/giây, 39,7 s.
Bỏ vách đá tối trống 4,90–5,33 s và màn đen cuối 39,2 s; cảnh còn lại giữ đủ, tốc độ lệch nhẹ.
Sau khi dựng: nội suy 60 khung/giây bằng tools/smooth_fps.py (chuẩn từ #11)."""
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

# (nguồn_đầu, nguồn_cuối, tốc_độ, khung máy)
SCENES = [(0.00, 2.97, 1.00, "wide"),     # A Charizard X lướt biển, Rayquaza cuộn vòng
          (2.97, 4.90, 1.00, "wide"),     # B Rayquaza lao tới, va chạm (chớp trắng 4,3)
          (5.33, 6.90, 1.00, "wide"),     # C trốn sau vách đá, tụ lửa xanh (bỏ 4,90–5,33 tối trống)
          (6.90, 8.33, 1.00, "wide"),     # D cầu lửa xanh trúng Rayquaza
          (8.33, 10.53, 1.00, "medium"),  # E tia xanh, Rayquaza tụ cầu năng lượng
          (10.53, 11.83, 0.90, "wide"),   # F mưa thiên thạch (Draco Meteor) — đẹp → chậm
          (11.83, 13.83, 1.00, "wide"),   # G Charizard né thiên thạch, mắt đỏ, nổ
          (13.83, 20.57, 1.10, "wide"),   # H trúng nổ, Rayquaza quấn quanh, sét, lốc xoáy
          (20.57, 22.03, 1.00, "wide"),   # I vòng lửa xanh bùng ra, bay khỏi màn mây
          (22.03, 23.13, 1.00, "wide"),   # J hai con đua sát nhau dọc núi, sóng xung kích
          (23.13, 24.63, 1.00, "wide"),   # K núi đá, chớp vàng, Hyper Beam
          (24.63, 27.63, 1.00, "wide"),   # L tia vàng vs lửa xanh
          (27.63, 28.70, 1.00, "medium"), # M Charizard lao ra từ vách tối
          (28.70, 30.27, 1.00, "wide"),   # N Rayquaza cuộn vòng tụ cầu → bắn tia xuống
          (30.27, 32.63, 1.00, "wide"),   # O tia sượt qua, Charizard xuyên mây
          (32.63, 34.17, 1.00, "wide"),   # P cánh xanh, Charizard gầm, đòn cuối
          (34.17, 36.00, 1.00, "wide"),   # Q VA CHẠM (nét phác trắng, chớp)
          (36.00, 37.50, 1.10, "wide"),   # R toàn cảnh yên lặng
          (37.50, 39.20, 1.00, "wide")]   # S nổ trắng, quả cầu giữa hố (bỏ màn đen cuối)
CUTS, t = [], 0.0
for s0, s1, sp, _ in SCENES:
    CUTS.append((round(t, 4), (s0, s1), sp)); t += (s1 - s0) / sp
SHOTS = [(s0, s1) for s0, s1, _, _ in SCENES]
END = round(t, 3)
TAIL = 0.6
