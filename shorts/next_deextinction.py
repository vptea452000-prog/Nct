"""Cấu hình: 'The next animals to be brought back from extinction' — 4 loài, tiếng Anh giọng thách thức, lật ngang, vá chữ bằng LaMa.
Video gốc 1080x1920, 24 khung/giây; logo mờ 'Theveryextraordinary' ở giữa dưới → thay FACTFOSSIL."""
CHANNEL = "FACTFOSSIL"
CHANNEL_Y = 1372
ZOOM_CY = 960
FLIP = True
WM_BOX = (150, 1330, 930, 1460)
TEXT_BAND = (880, 1040)
FILL = "lama"
MASK_GROW = 71
_c = [0.0, 4.83, 6.21, 7.54, 8.88, 10.25, 11.58, 12.92, 14.25, 15.58, 16.96, 18.29, 19.62, 21.0, 22.33, 23.67, 25.0, 26.38, 31.08]
SHOTS = [(_c[i], _c[i + 1]) for i in range(len(_c) - 1)]          # 0 mở đầu · 1–16 bốn loài × 4 cảnh · 17 kết
TEXT_SEGMENTS = [(0.0, 4.83, 800, 1120)] + [(_c[1 + 4 * k], _c[5 + 4 * k]) for k in range(4)] + [(26.38, 31.08, 850, 1080)]
# Nhạc 174,9 BPM (cảm giác 87 BPM): 1 "nhịp đôi" = 1,3723 s (trống ở cả 4 phách, kick mạnh phách 1 và 3).
# Bản nhạc: dạo 0–8,9 s · dồn 8,9–11,6 s · nhạc bùng lên ở 11,62 s, câu nhạc 8 nhịp đôi (≈ 11 s).
# Bỏ 6,13 s đầu nhạc → mở đầu 4 nhịp đôi (5,49 s), nhạc bùng lên đúng lúc vào loài đầu tiên.
MUSIC_OFFSET = 6.13
U = 1.3723; T0 = 11.62 - MUSIC_OFFSET
u = lambda k: round(T0 + U * k, 3)                 # đầu nhịp đôi thứ k (k = 0: nhạc bùng lên)
# mỗi cảnh = 1 nhịp đôi (vừa khít cảnh gốc ~1,34 s); mỗi loài 4 cảnh; 2 loài = 1 câu nhạc
CUTS = [(0.0, 0)]
for k in range(16):
    CUTS += [(u(k), 1 + k)]
CUTS += [(u(16), 17)]
END = u(20)
TAIL = 0.8
YEL = (255, 214, 74)
TOP = 840


def animal(k, name, seen, fact, comment, emo):
    a = 4 * k
    return {"from": u(a), "to": u(a + 4), "top": TOP, "items": [
        {"text": name, "size": 62, "font": "xb", "stroke": 5, "gap": 14},
        {"text": seen, "size": 42, "font": "b", "fade": 0.15, "gap": 22},
        {"text": fact, "size": 44, "font": "b", "color": YEL, "at": u(a + 1), "fade": 0.25, "gap": 18},
        {"text": comment, "size": 40, "font": "bi", "emoji": emo, "at": u(a + 2), "fade": 0.25}]}


TEXT = [
    {"from": 0.0, "to": u(0), "top": 860, "items": [
        {"text": "First the dire wolves…", "size": 58, "font": "xb", "stroke": 5, "gap": 24},
        {"text": "Now scientists want THESE back", "size": 50, "font": "bi", "color": YEL, "emoji": "👀", "at": u(-2), "fade": 0.3}]},
    animal(0, "The Dodo", "Last seen: 1662", "Scientists are already working on bringing it back",
           "Imagine a dodo at your local zoo", "😭"),
    animal(1, "Tasmanian Tiger", "Last seen: 1936", "A mouse-sized marsupial could help bring it back",
           "Not a tiger. Not a wolf. Something wilder", "🐾"),
    animal(2, "Quagga", "Last seen: 1883", "Scientists already bred look-alikes from zebras",
           "A zebra that forgot to finish its stripes", "😂"),
    animal(3, "Woolly Mammoth", "Last seen: ~4,000 years ago", "Still alive when the pyramids were built",
           "I need one as a pet. ASAP", "🦣"),
    {"from": u(16), "to": None, "top": 860, "items": [
        {"text": "Should we bring them back?", "size": 60, "font": "xb", "stroke": 5, "gap": 24},
        {"text": "YES or NO? Comment below", "size": 48, "font": "bi", "color": YEL, "emoji": "👇", "at": u(17), "fade": 0.3}]},
]
PREVIEW_BEATS = [1.0, 4.5, 6.0, 8.5, 10.5, 12.0, 15.5, 18.0, 21.0, 23.0, 26.0, 29.0, 32.0]
