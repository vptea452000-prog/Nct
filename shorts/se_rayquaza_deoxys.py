"""RayquazaMG #4: 'Deoxys thought he could enter Rayquaza's world' — Deoxys rơi xuống Nam Cực, phô sức mạnh, bay vào tầng
trời; drop: Rayquaza lao tới nạp Hyper Beam (Pokémon: Destiny Deoxys, 2004).
Video gốc 1080x1920, 60 khung/giây (hoạt hình vẽ 2–3 khung lặp): chữ meme ở viền đen trên (y 328–420), hình thật y 450–1471,
không watermark → CROP lấy đúng phần hình.
Nhạc mới: 98,4 BPM (phách 0,6096 s, phách 0 ở 0,092 s, đầu ô nhịp ở phách 2+4m), đoạn lặng phách 39–45, drop ở phách 46 (28,13 s).
MUSIC_OFFSET = phách 18 (phách mạnh, đầu câu nhạc) → drop rơi vào phách 28 của video (17,07 s) = lúc Rayquaza xuất hiện.
Bản 3 (dùng gần hết 25 s nguồn): thêm cả đoạn mở đầu (cực quang, thiên thạch rơi, cậu bé, hố băng) = 1 câu nhạc 8 phách,
phần sau giữ nguyên nhịp bản 2 (dời +8 phách).
Nhấn của bài (phách video): mạnh 0/8/12/16/20, phụ 1, 3, 9, 17, nghịch 10.25, 18.25; lặng 21–27, vồ 27.75, drop 28, 32, 36.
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
MUSIC_OFFSET = round(M0 + 18 * P, 3)
beat = lambda k: round(k * P, 3) if k else 0.0
SHOTS = [(0.0, 25.1)]
def _rt(k0, k1, s0):                 # cảnh chạy tốc độ thật: nguồn dài đúng bằng ô (k0 → k1 phách)
    return (k0, (s0, round(s0 + (k1 - k0) * P, 3)))
SEQ = [_rt(0, 1, 0.03),             # cực quang, hai người đi trên băng
       _rt(1, 3, 1.33),             # NHẤN: thiên thạch vạch trời → băng nổ tung
       (3, (0.67, 1.24)),           # cậu bé hoảng hốt
       (4, (2.58, 3.48)),           # cậu bé chạy, ngã
       _rt(5.5, 6.25, 3.74),        # cậu bé trượt xuống vách băng
       _rt(6.25, 7, 4.27),          # hai người bế cậu bé
       _rt(7, 8, 4.93),             # hố băng phát sáng
       _rt(8, 9, 5.56),             # NHẤN: hố băng (khung mới, máy quay đổi hướng)
       _rt(9, 10.25, 6.25),         # Deoxys trồi lên trong ánh trắng
       (10.25, (7.135, 7.56)),      # hai người sững sờ (nhấn nghịch)
       _rt(11, 12, 8.44),           # bóng Deoxys, mắt loé sáng
       _rt(12, 12.5, 9.05),         # NHẤN: Deoxys tung đòn
       _rt(12.5, 14, 9.40),         # quả cầu tâm linh
       _rt(14, 16, 10.85),          # bóng Deoxys toé điện
       _rt(16, 18.25, 12.45),       # NHẤN: bóng đen dang tua → hiện màu đỏ
       (18.25, (13.92, 14.97)),     # vòng xoáy (nhấn nghịch)
       _rt(20, 21, 15.02),          # NHẤN: thiên thạch xanh
       _rt(21, 23, 16.05),          # Deoxys đứng trên băng
       _rt(23, 25, 17.30),          # tan vào cổng sáng (chuyển cảnh mờ có sẵn trong phim)
       _rt(25, 27, 18.50),          # cổng tím (đoạn lặng của nhạc)
       _rt(27, 28, 19.80),          # lõi Deoxys
       _rt(28, 29.5, 20.95),        # DROP: Rayquaza lao tới
       (29.5, (21.87, 22.17)),      # cận mặt + loé sáng
       _rt(30, 32, 22.30),          # Rayquaza nạp Hyper Beam
       _rt(32, 33, 7.80),           # NHẤN: Deoxys trừng mắt đáp lại
       (33, (23.52, 25.05))]        # Rayquaza nạp đòn, kết
CUTS = [(beat(k), sh) for k, sh in SEQ]
END = beat(36)
TAIL = 0.8
