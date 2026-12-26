"""RayquazaMG #5: 'Can anyone stop Giratina?' — Dialga và Palkia bị Xích Đỏ của Team Galactic trói ở Spear Pillar,
bóng đen trồi lên từ sàn đá; drop: Giratina hiện hình, cắt xích giải thoát hai huyền thoại rồi chìm xuống đất
(Pokémon the Series: Diamond and Pearl – Galactic Battles, hồi Spear Pillar).
Video gốc 720x1280, 60 khung/giây: chữ meme của kênh gốc ở dải đen trên (y 164–273), hình thật y 300–979
(mép trên/dưới có 1 hàng sáng) → CROP y 302–978.
Nhạc: 93,3 BPM (phách 0,643 s, phách 0 ở 0,215 s). Intro nhẹ phách 0–13, bass (808) vào ở phách 14 (9,22 s),
đoạn lặng phách 43–45, DROP ở phách 46 (29,79 s), chạy tới phách 78. Ô nhịp bắt đầu ở phách 14 + 4m.
Kick trên mọi phách; nhấn nghịch mạnh nhất ở 2.5 và 3.5 của ô nhịp, phụ ở 0.5, (1.75 trong drop).
MUSIC_OFFSET = phách 14 (bass vào, đầu câu) → drop rơi vào phách 32 của video (20,58 s) = lúc Giratina hiện hình.
Mỗi cảnh chạy đúng tốc độ thật; đoạn lặng trước drop (phách video 28–32) quay chậm đúng 2 lần (mắt đỏ, người sững sờ)."""
CHANNEL = "RayquazaMG"
CHANNEL_Y = 1800
ZOOM_CY = 960
FLIP = False
SRC_FPS = 60
WM_BOX = None
CROP = (0, 302, 720, 978)
TEXT_SEGMENTS = []
TEXT_BAND = (0, 1)
SMART_FILL = False
P = 0.643
M0 = 0.215
MUSIC_OFFSET = round(M0 + 14 * P, 3)
beat = lambda k: round(k * P, 3) if k else 0.0
SHOTS = [(0.0, 37.0)]


def _rt(k0, k1, s0):                 # cảnh chạy tốc độ thật: nguồn dài đúng bằng ô (k0 → k1 phách)
    return (k0, (s0, round(s0 + (k1 - k0) * P, 3)))


def _x2(k0, k1, s0):                 # quay chậm đúng 2 lần: nguồn dài nửa ô
    return (k0, (s0, round(s0 + (k1 - k0) * P / 2, 4)))


SEQ = [_rt(0, 1, 2.25),              # Dialga bị Xích Đỏ trói
       _rt(1, 2.5, 0.68),            # Palkia giãy giụa
       _rt(2.5, 3.5, 4.19),          # (nhấn nghịch) hai huyền thoại phát sáng trên đầu Cyrus
       _rt(3.5, 4, 0.31),            # (nhấn nghịch) Dialga gầm
       _rt(4, 5, 3.25),              # Palkia bị trói, ánh hồng
       _rt(5, 6, 5.00),              # hai huyền thoại bị ép tung đòn
       _rt(6, 6.5, 6.42),            # Glameow, sàn đá nứt
       _rt(6.5, 8, 6.90),            # (nhấn nghịch) Garchomp và Cynthia
       (8, (8.04, 9.29)),            # Cyrus quay lại (kéo 1,03 lần)
       _rt(10, 12, 9.31),            # Cynthia
       _rt(12, 14, 10.69),           # sàn đá hiện vệt bóng đen
       _rt(14, 15.5, 12.19),         # toàn cảnh Spear Pillar, vũng bóng đen
       _rt(15.5, 16, 14.33),         # (nhấn nghịch) Cynthia
       _rt(16, 17, 13.172),          # Saturn và lính Galactic
       _rt(17, 18, 14.99),           # bóng đen lan rộng
       _rt(18, 18.5, 15.66),         # Cyrus
       (18.5, (16.155, 16.78)),      # Saturn sững sờ (kéo 1,03 lần)
       _rt(19.5, 20, 13.83),         # (nhấn nghịch) Mars
       _rt(20, 21, 16.80),           # khối bóng đen trồi lên, mắt đỏ
       (21, (17.80, 19.97)),         # khối bóng đen dâng cao (kéo 1,04 lần)
       _rt(24.5, 25, 21.17),         # (nhấn nghịch) mắt đỏ phóng tia
       (25, (19.985, 20.467)),       # cận mặt khối bóng đen (tới nhấn 1.75)
       (25.75, (21.60, 22.082)),     # bóng đen vươn lên
       _x2(26.5, 28, 22.94),         # (nhấn nghịch) Dialga nạp quả cầu (chậm 2 lần)
       _x2(28, 29, 20.75),           # ĐOẠN LẶNG: cặp mắt đỏ (chậm 2 lần)
       (29, (31.385, 31.70)),        # Mars hoảng hốt (chậm ~2 lần)
       _x2(30, 31, 32.06),           # Cynthia (chậm 2 lần)
       _x2(31, 32, 32.86),           # Cyrus (chậm 2 lần)
       _rt(32, 33.5, 25.37),         # DROP: Giratina dang cánh, mắt phát vòng sáng
       _rt(33.5, 34, 23.67),         # (nhấn nghịch) Giratina bung cánh
       _rt(34, 34.5, 24.57),         # Palkia trúng đòn
       _rt(34.5, 35, 25.00),         # Giratina lao qua
       _rt(35, 36, 27.32),           # Dialga và Palkia được giải thoát
       (36, (29.33, 29.973)),        # hai luồng sáng xoắn lên trời
       _rt(37, 38, 29.995),          # cận mặt Giratina
       (38, (30.738, 31.37)),        # Giratina sừng sững trên Spear Pillar (kéo 1,02 lần)
       _rt(39, 39.5, 31.71),         # Mars
       _rt(39.5, 40, 32.44),         # Giratina
       _x2(40, 41, 33.31),           # Giratina chìm xuống đất (chậm 2 lần)
       (41, (34.10, 36.83))]         # bụi bay trên Spear Pillar, kết
CUTS = [(beat(k), sh) for k, sh in SEQ]
END = beat(44)
TAIL = 0.8
