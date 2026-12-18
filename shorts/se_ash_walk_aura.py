"""RayquazaMG #3: 'Walk aura so high even Mewtwo had him looking' — Mewtwo và đạo quân nhân bản đe doạ, Ash bước ra từ bụi
mù cùng các Pokémon của mình; cú lật cuối: Psyduck ôm đầu (Pokémon: The First Movie / Mewtwo Strikes Back, 1998).
Video gốc 720x1280, 30 khung/giây: chữ meme ở viền đen trên (y 169–293), hình thật y 329–951, watermark ANICUTEVIBE
y ~845–895 và phụ đề y ~905–932 (sát mép dưới hình) → CROP bỏ cả hai.
Nhạc mới: 90,0 BPM (phách 0,6668 s, phách 0 ở 0,366 s, đầu ô nhịp ở phách 3+4m), drop ở phách 27 (18,37 s).
MUSIC_OFFSET = phách 7 → drop rơi vào phách 20 của video (13,34 s) = lúc Ash bước ra khỏi bụi."""
CHANNEL = "RayquazaMG"
CHANNEL_Y = 1800
ZOOM_CY = 960
FLIP = False
SRC_FPS = 30
WM_BOX = None
CROP = (0, 329, 720, 842)
TEXT_SEGMENTS = []
TEXT_BAND = (0, 1)
SMART_FILL = False
P = 0.6668
M0 = 0.366
MUSIC_OFFSET = round(M0 + 7 * P, 3)
beat = lambda k: round(k * P, 3) if k else 0.0
SHOTS = [(0.0, 21.9)]
SEQ = [(0, (0.05, 1.75)),       # Blastoise → Charizard nhân bản (máy lia)
       (2, (1.80, 2.90)),       # Charizard, Mewtwo đứng phía sau
       (4, (2.97, 3.95)),       # Mewtwo đứng giữa đấu trường
       (6, (6.15, 7.75)),       # bão trên trời
       (7, (4.10, 5.95)),       # đấu trường trống
       (8, (7.85, 9.45)),       # cận mặt Mewtwo
       (10, (10.92, 11.95)),    # Mewtwo, lốc bụi
       (11, (12.03, 13.25)),    # bản sao lao vào đánh nhau
       (12, (13.28, 13.78)),    # Rapidash, Dewgong nhân bản
       (13, (9.52, 10.85)),     # Brock, Misty lo lắng
       (14, (14.60, 15.18)),    # cả nhóm nhìn ra
       (15, (15.27, 16.85)),    # bóng người trong bụi mù
       (18, (13.88, 14.55)),    # Mewtwo quay lại nhìn
       (20, (16.87, 17.57)),    # DROP: Ash bước ra khỏi bụi
       (22, (17.65, 18.40)),    # cận mặt Ash
       (24, (18.60, 20.45)),    # Ash dẫn cả đội Pokémon bước tới
       (28, (20.60, 21.90))]    # cú lật: Psyduck ôm đầu
CUTS = [(beat(k), sh) for k, sh in SEQ]
END = beat(30)
TAIL = 0.8
