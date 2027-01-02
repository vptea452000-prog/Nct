"""RayquazaMG #2: 'Lugia was holding back' — 3 chim huyền thoại dồn đòn, Lugia bình thản; drop: Lugia nổi giận, Aeroblast quét sạch (phim Pokémon 2000).
Video gốc 720x1280, 30 khung/giây: chữ meme ở viền đen trên (y 100–247), hình thật y 308–957, watermark ở y ~863–918 (sát mép dưới hình)
→ CROP bỏ cả hai. Nhạc cùng bài với #1: 155,0 BPM (phách 0,38715 s, đầu ô nhịp 1,395 s), drop ở phách 44 (18,43 s).
MUSIC_OFFSET = phách 20 → drop rơi vào phách 24 của video (9,29 s) = lúc Lugia nạp đòn."""
CHANNEL = "RayquazaMG"
CHANNEL_Y = 1800
ZOOM_CY = 960
FLIP = False
SRC_FPS = 30
WM_BOX = None
CROP = (0, 312, 720, 858)
TEXT_SEGMENTS = []
TEXT_BAND = (0, 1)
SMART_FILL = False
P = 0.38715
M0 = 1.395
MUSIC_OFFSET = round(M0 + 20 * P, 3)
beat = lambda k: round(k * P, 3) if k else 0.0
SHOTS = [(0.0, 20.5)]
SEQ = [(0, (0.28, 0.82)),       # Zapdos tích điện
       (2, (1.22, 1.85)),       # Lugia lướt giữa tia sét
       (4, (3.02, 3.40)),       # Moltres phun lửa (chỉ phần sau chỗ chuyển cảnh gốc 2,93–3,00)
       (6, (3.60, 4.05)),       # Zapdos giáng sét
       (8, (4.10, 4.55)),       # Articuno: sóng băng
       (10, (4.78, 5.55)),      # băng nổ tung
       (12, (7.84, 8.48)),      # Lugia vẫn bay thong thả (dừng trước chỗ cắt 8,50)
       (14, (2.24, 2.68)),      # Lugia lướt qua mây
       (16, (6.80, 7.48)),      # 3 chim lao tới (bỏ đoạn trời trống đầu cảnh)
       (18, (9.65, 10.30)),     # 3 chim cùng bắn
       (20, (10.35, 10.98)),    # chùm tia dồn dập
       (22, (8.85, 9.25)),      # 3 tia hội tụ (dừng trước chỗ loá trắng 9,3)
       (24, (11.03, 12.20)),    # DROP: cận mặt Lugia, miệng nạp Aeroblast
       (28, (12.25, 12.92)),    # Lugia trong khiên
       (30, (13.40, 14.20)),    # đòn đánh dội khỏi khiên
       (32, (14.25, 14.95)),    # Aeroblast quét ngang biển
       (34, (15.02, 16.60)),    # nổ tung cả hòn đảo
       (38, (17.70, 18.60)),    # Lugia bắn từ trên cao
       (40, (19.47, 19.88)),    # nổ trên vách đá (từ sau chỗ cắt 19,45 → không có cú cắt lệch phách)
       (42, (19.95, 20.45))]    # băng vỡ, biển dậy sóng
CUTS = [(beat(k), sh) for k, sh in SEQ]
END = beat(46)
TAIL = 0.8
