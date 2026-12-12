"""RayquazaMG #4: 'Deoxys thought he could enter Rayquaza's world' — Deoxys rơi xuống Nam Cực, phô sức mạnh, bay vào tầng
trời; drop: Rayquaza lao tới nạp Hyper Beam (Pokémon: Destiny Deoxys, 2004).
Video gốc 1080x1920, 60 khung/giây (hoạt hình vẽ 2–3 khung lặp): chữ meme ở viền đen trên (y 328–420), hình thật y 450–1471,
không watermark → CROP lấy đúng phần hình.
Nhạc mới: 98,4 BPM (phách 0,6096 s, phách 0 ở 0,092 s, đầu ô nhịp ở phách 2+4m), đoạn lặng phách 39–45, drop ở phách 46 (28,13 s).
MUSIC_OFFSET = phách 22 → drop rơi vào phách 24 của video (14,63 s) = lúc Rayquaza xuất hiện."""
CHANNEL = "RayquazaMG"
CHANNEL_Y = 1800
ZOOM_CY = 960
FLIP = False
SRC_FPS = 60
WM_BOX = None
CROP = (0, 452, 1080, 1470)
TEXT_SEGMENTS = []
TEXT_BAND = (0, 1)
SMART_FILL = False
P = 0.6096
M0 = 0.092
MUSIC_OFFSET = round(M0 + 22 * P, 3)
beat = lambda k: round(k * P, 3) if k else 0.0
SHOTS = [(0.0, 25.1)]
SEQ = [(0, (4.95, 6.15)),       # hố băng phát sáng
       (2, (6.25, 7.10)),       # Deoxys trồi lên trong ánh trắng
       (4, (7.15, 7.55)),       # hai người sững sờ
       (5, (7.80, 9.05)),       # bóng Deoxys, mắt loé sáng (bỏ đoạn chuyển cảnh 7,57–7,75)
       (8, (9.05, 9.35)),       # Deoxys tung đòn
       (9, (9.40, 10.80)),      # quả cầu tâm linh
       (11, (12.00, 13.85)),    # bóng đen dang tua → hiện màu đỏ (một cảnh liền)
       (14, (13.92, 14.95)),    # Deoxys giữa vòng xoáy
       (16, (15.02, 16.00)),    # thiên thạch xanh
       (18, (16.05, 17.35)),    # Deoxys đứng trên băng
       (20, (17.40, 19.70)),    # tan vào cổng sáng tím (chuyển cảnh mờ có sẵn trong phim)
       (24, (20.95, 21.85)),    # DROP: Rayquaza lao tới
       (26, (21.80, 22.30)),    # cận mặt + loé sáng
       (27, (22.32, 23.50)),    # Rayquaza nạp Hyper Beam
       (29, (19.78, 20.60)),    # lõi Deoxys (phản ứng)
       (30, (23.55, 25.05))]    # Rayquaza nạp đòn, kết
CUTS = [(beat(k), sh) for k, sh in SEQ]
END = beat(32)
TAIL = 0.8
