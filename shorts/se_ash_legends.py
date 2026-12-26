"""RayquazaMG #7 — 'Ash had to face every Legendary Pokémon' (Pokémon the Movie: Hoopa and the Clash of Ages, 2015).
Chủ kênh gửi video gốc ĐÃ có nhạc + lyrics (chữ phát sáng giữa hình) + thoại; yêu cầu: xóa nhạc, giữ thoại, viết lại lyrics
theo kiểu kênh. Video gốc 1080x1200, 60 khung/giây, 46 s; dải tiêu đề trắng trên cùng (0–3 s) → CROP bỏ 90 px trên;
chữ + logo MEOWTORS đã được xóa trước bằng OCR + LaMa (clean.mp4, 30 khung/giây; xem QUY_TRINH_SHORTS.md).
Thoại chạy liền suốt video nên GIỮ NGUYÊN mạch phim gốc (không cắt lại: cắt sẽ đứt câu thoại), tốc độ thật."""
CHANNEL = "RayquazaMG"
CHANNEL_Y = 1800
ZOOM_CY = 960
FLIP = False
SRC_FPS = 30
WM_BOX = None
CROP = (0, 90, 1080, 1200)
TEXT_SEGMENTS = []
TEXT_BAND = (0, 1)
SMART_FILL = False
MUSIC_OFFSET = 0.0                   # "nhạc" = giọng thoại đã tách, khớp đúng thời gian video
NO_STRETCH = True
SHOTS = [(0.0, 46.0)]
CUTS = [(0.0, (0.0, 46.0))]
END = 45.9
TAIL = 0.6
