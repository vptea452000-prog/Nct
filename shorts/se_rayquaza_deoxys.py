"""RayquazaMG #4: 'Deoxys thought he could enter Rayquaza's world' — Deoxys rơi xuống Nam Cực, phô sức mạnh, bay vào tầng
trời; drop: Rayquaza lao tới nạp Hyper Beam (Pokémon: Destiny Deoxys, 2004).
Video gốc 1080x1920, 60 khung/giây (hoạt hình vẽ 2–3 khung lặp): chữ meme ở viền đen trên (y 328–420), hình thật y 450–1471,
không watermark → CROP lấy đúng phần hình.
Nhạc mới: 98,4 BPM (phách 0,6096 s, phách 0 ở 0,092 s, đầu ô nhịp ở phách 2+4m), đoạn lặng phách 39–45, drop ở phách 46 (28,13 s).
MUSIC_OFFSET = phách 26 (phách mạnh, đầu câu nhạc) → drop rơi vào phách 20 của video (12,19 s) = lúc Rayquaza xuất hiện.
Nhấn của bài (tính theo phách video): mạnh ở 0/4/8/12, phụ ở 1, 2.25 (nghịch), 4.5, 9, 10.25; lặng 13–19, vồ ở 19.75, drop 20, 24.
Cắt đúng các nhấn đó; mỗi cảnh chạy đúng tốc độ thật (độ dài nguồn = độ dài ô) → nhịp khung đều, không giật."""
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
MUSIC_OFFSET = round(M0 + 26 * P, 3)
beat = lambda k: round(k * P, 3) if k else 0.0
SHOTS = [(0.0, 25.1)]
def _rt(k0, k1, s0):                 # cảnh chạy tốc độ thật: nguồn dài đúng bằng ô (k0 → k1 phách)
    return (k0, (s0, round(s0 + (k1 - k0) * P, 3)))
SEQ = [_rt(0, 1, 4.98),             # hố băng phát sáng
       _rt(1, 2.25, 6.25),          # Deoxys trồi lên trong ánh trắng
       (2.25, (7.135, 7.56)),       # hai người sững sờ (nhấn nghịch)
       _rt(3, 4, 8.44),             # bóng Deoxys, mắt loé sáng
       _rt(4, 4.5, 9.05),           # NHẤN: Deoxys tung đòn
       _rt(4.5, 6, 9.40),           # quả cầu tâm linh
       _rt(6, 8, 10.85),            # bóng Deoxys toé điện
       _rt(8, 10.25, 12.45),        # NHẤN: bóng đen dang tua → hiện màu đỏ
       (10.25, (13.92, 14.97)),     # vòng xoáy (nhấn nghịch)
       _rt(12, 13, 15.02),          # NHẤN: thiên thạch xanh
       _rt(13, 15, 16.05),          # Deoxys đứng trên băng
       _rt(15, 17, 17.30),          # tan vào cổng sáng (chuyển cảnh mờ có sẵn trong phim)
       _rt(17, 19, 18.50),          # cổng tím (đoạn lặng của nhạc)
       _rt(19, 20, 19.80),          # lõi Deoxys
       _rt(20, 21.5, 20.95),        # DROP: Rayquaza lao tới
       (21.5, (21.87, 22.17)),      # cận mặt + loé sáng
       _rt(22, 24, 22.30),          # Rayquaza nạp Hyper Beam
       _rt(24, 25, 0.66),           # NHẤN: cậu bé sững sờ
       (25, (23.00, 25.05))]        # Rayquaza nạp đòn, kết
CUTS = [(beat(k), sh) for k, sh in SEQ]
END = beat(28)
TAIL = 0.8
