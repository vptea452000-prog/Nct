"""RayquazaMG #9 — Brock's Mega Steelix vs Kiawe's Turtonator (Pokémon the Series: Sun & Moon).
Video gốc 864x1080 (4:5), 60 khung/giây, 65,6 s, không có chữ/logo trong hình → CROP lấy cả khung.
Bỏ đoạn bão cát 17,6–20,8 s (chỉ toàn cát vàng). Chủ kênh tự ghép nhạc → xuất video câm.
Mỗi phân cảnh một khung máy (wide/close/medium) + tốc độ lệch nhẹ (0.85–1.2), cắt đúng chỗ phim gốc chuyển cảnh."""
CHANNEL = "RayquazaMG"
CHANNEL_Y = 1800
ZOOM_CY = 960
FLIP = False
SRC_FPS = 60
WM_BOX = None
CROP = (0, 0, 864, 1080)
TEXT_SEGMENTS = []
TEXT_BAND = (0, 1)
SMART_FILL = False
MUSIC_OFFSET = 0.0
NO_STRETCH = True

# (nguồn_đầu, nguồn_cuối, tốc_độ, khung máy)
SCENES = [(0.05, 2.17, 1.00, "wide"),     # A Turtonator tỏa sáng
          (2.17, 4.35, 1.00, "medium"),   # B Steelix gầm
          (4.35, 6.22, 1.00, "wide"),     # C Steelix + Kiawe
          (6.22, 9.58, 1.10, "wide"),     # D phun lửa xoáy
          (9.58, 11.67, 1.00, "medium"),  # E Steelix cười giữa lửa
          (11.67, 14.35, 1.00, "wide"),   # F Steelix lao vào Turtonator
          (14.35, 17.58, 0.90, "wide"),   # G nổ tung, khói
          (20.80, 23.42, 1.00, "wide"),   # H (bỏ bão cát) Turtonator giữa đá, Steelix trỗi dậy
          (23.42, 26.12, 1.15, "wide"),   # I mắt Steelix, đào cát
          (26.12, 28.70, 0.90, "medium"), # J Steelix mắt đỏ, Turtonator rơi
          (28.70, 31.87, 1.00, "wide"),   # K đối mặt
          (31.87, 34.33, 1.00, "wide"),   # L Brock cười
          (34.33, 37.27, 0.90, "medium"), # M Key Stone sáng
          (37.27, 41.32, 0.85, "wide"),   # N TIẾN HÓA MEGA (cao trào 1)
          (41.32, 43.72, 1.00, "wide"),   # O Kiawe vs Brock khoanh tay
          (43.72, 47.67, 1.10, "wide"),   # P Kiawe tụ Z
          (47.67, 50.48, 1.00, "wide"),   # Q Inferno Overdrive trúng
          (50.48, 53.93, 0.90, "medium"), # R Mega Steelix bước ra khỏi khói (cao trào 2)
          (53.93, 55.50, 1.00, "wide"),   # S phản đòn
          (55.50, 58.13, 1.10, "wide"),   # T Kiawe sững sờ
          (58.13, 60.25, 1.00, "wide"),   # U trúng đòn, nổ
          (60.25, 62.22, 1.00, "wide"),   # V Kiawe, Ash & Pikachu sững sờ
          (62.22, 65.60, 0.90, "medium")] # W Turtonator gục (mắt xoáy)
CUTS, t = [], 0.0
for s0, s1, sp, _ in SCENES:
    CUTS.append((round(t, 4), (s0, s1), sp)); t += (s1 - s0) / sp
SHOTS = [(s0, s1) for s0, s1, _, _ in SCENES]
END = round(t, 3)
TAIL = 0.6
