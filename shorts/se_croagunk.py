"""RayquazaMG #8 — 'Brock's Croagunk literally became One Punch Man' (Pokémon: Diamond & Pearl, anime).
Video gốc 1080x1920, 60 khung/giây, 21 s: chữ tiêu đề + avatar kênh đăng gốc nằm NGOÀI vùng hình (CROP chỉ lấy dải hình
y 588–1332). Từ 17,1 s trở đi là meme đầu lâu của kênh đăng gốc → bỏ. Chủ kênh tự ghép nhạc → xuất video câm.
Từ video #8: mỗi phân cảnh một khung máy (wide/close/medium) + tốc độ lệch nhẹ (0.85–1.2), cắt đúng chỗ phim gốc chuyển cảnh."""
CHANNEL = "RayquazaMG"
CHANNEL_Y = 1800
ZOOM_CY = 960
FLIP = False
SRC_FPS = 60
WM_BOX = None
CROP = (0, 588, 1080, 1332)
TEXT_SEGMENTS = []
TEXT_BAND = (0, 1)
SMART_FILL = False
MUSIC_OFFSET = 0.0
NO_STRETCH = True

# (nguồn_đầu, nguồn_cuối, tốc_độ, khung máy) — mỗi dòng một phân cảnh của phim gốc
SCENES = [(0.00, 1.13, 1.00, "wide"),      # Croagunk lao vào Torterra
          (1.13, 3.55, 1.00, "close"),     # bật nhảy trên nền vệt xanh
          (3.55, 4.97, 0.85, "wide"),      # cú đấm → Torterra gục (chậm lại để ngắm)
          (4.97, 6.40, 1.10, "wide"),      # đối thủ kế tiếp, các cú đấm cận
          (6.40, 7.83, 1.00, "medium"),    # đấu Toxicroak
          (7.83, 9.33, 1.00, "wide"),      # Toxicroak gục, Saturn & Mars sững sờ
          (9.33, 11.17, 1.15, "wide"),     # Dialga, lửa
          (11.17, 12.08, 1.00, "wide"),    # cả đội sững sờ (quay gần bị cắt lộn xộn → giữ rộng)
          (12.08, 14.20, 1.10, "wide"),    # né đòn trên sân đất
          (14.20, 17.05, 0.90, "medium")]  # đứng giữa biển lửa, cười khẩy
CUTS, t = [], 0.0
for s0, s1, sp, _ in SCENES:
    CUTS.append((round(t, 4), (s0, s1), sp)); t += (s1 - s0) / sp
SHOTS = [(s0, s1) for s0, s1, _, _ in SCENES]
END = round(t, 3)
TAIL = 0.6
