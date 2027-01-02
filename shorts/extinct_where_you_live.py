"""Cấu hình: 'Extinct animals that once lived where you are' — 12 loài, tiếng Anh giọng thách thức, lật ngang, vá chữ + cờ bằng LaMa.
Video gốc 1080x1920, 30 khung/giây, không có logo kênh gốc. Mỗi loài 2 cảnh: tên → tên + quốc gia kèm cờ."""
CHANNEL = "FACTFOSSIL"
CHANNEL_Y = 1590
ZOOM_CY = 960
FLIP = True
WM_BOX = None
TEXT_BAND = (900, 1020)
FILL = "lama"
MASK_GROW = 71
_c = [0.0, 1.77, 3.4, 5.1, 6.7, 8.43, 10.07, 11.8, 13.4, 15.13, 16.77, 18.47, 20.07, 21.8, 23.4, 25.13, 26.73, 28.47, 30.07,
      31.8, 33.5, 35.13, 36.73, 38.47, 40.2, 41.93, 43.53, 45.33]
SHOTS = [(_c[i], _c[i + 1]) for i in range(len(_c) - 1)]          # 0–2 mở đầu · 3–26 mười hai loài × 2 cảnh
FLAG = 160                                                        # phủ thêm bên phải chữ quốc gia (cờ emoji)
TEXT_SEGMENTS = [(0.0, 5.1, 880, 1030), (1.77, 3.4, 1080, 1240), (3.4, 5.1, 1080, 1240)]
for k in range(12):
    a, m, e = _c[3 + 2 * k], _c[4 + 2 * k], _c[5 + 2 * k]
    TEXT_SEGMENTS += [(a, e, 900, 1020), (m, e, 1040, 1170, FLAG)]
TEXT_SEGMENTS += [(40.2, 41.93, 1860, 1920, (0, 330))]                      # chữ "NATURAL HISTORY" in sẵn trên tranh (lật ngang sẽ bị ngược)
# Nhạc đúng 90 BPM, nhịp đều suốt bài (kể cả đoạn lặng 29–38 s): ô nhịp 2,667 s, đầu ô nhịp đầu tiên có trống ở 8,015 s
# (dò bằng cách khớp lưới với onset; không dùng chỉ số phách librosa vì bị trôi ở đoạn lặng).
# Trong mỗi ô nhịp: phách 1 nhấn mạnh nhất, phách 2 nhấn, phách 3 vừa. Cắt ĐỀU mỗi 2 phách (phách 1 và phách 3), cả video một nhịp.
BAR = 2.667; P0 = 8.015
bar = lambda k, beat=0: round(P0 + BAR * k + BAR / 4 * beat, 3)
# mở đầu: 3 ô nhịp (k = -3, -2, -1), mỗi ô một cảnh · 12 loài: mỗi loài 1 ô nhịp (cảnh tên ở phách 1, cảnh quốc gia ở phách 3)
# · kết: 2 ô nhịp (k = 12, 13), 4 cảnh × 2 phách. Cú "drop" 38,68 s rơi đúng phách 3 của ô nhịp 11.
CUTS = [(0.0, 0), (bar(-2), 1), (bar(-1), 2)]
for k in range(12):
    CUTS += [(bar(k), 3 + 2 * k), (bar(k, 2), 4 + 2 * k)]
CUTS += [(bar(12), 1), (bar(12, 2), 2), (bar(13), (0.0, 0.9)), (bar(13, 2), (0.9, 1.77))]
END = bar(14)
TAIL = 0.8
YEL = (255, 214, 74)
TOP = 860


def animal(k, name, country, flag, fact, emo):
    """Tên + quốc gia hiện ở phách 1, dòng vàng ở phách 2 (tiếng nhấn thứ hai), giữ đến hết ô nhịp."""
    return {"from": bar(k), "to": bar(k + 1), "top": TOP, "items": [
        {"text": name, "size": 62, "font": "xb", "stroke": 5, "gap": 18},
        {"text": country, "size": 46, "font": "b", "emoji": flag, "fade": 0.15, "gap": 22},
        {"text": fact, "size": 44, "font": "bi", "color": YEL, "emoji": emo, "at": bar(k, 1), "fade": 0.25}]}


TEXT = [
    {"from": 0.0, "to": bar(0), "top": 820, "items": [
        {"text": "Bet you didn't know THIS lived in your country", "size": 58, "font": "xb", "emoji": "👀", "stroke": 5, "gap": 26},
        {"text": "Your backyard was a monster's nest", "size": 46, "font": "bi", "color": YEL, "at": bar(-2), "fade": 0.3, "gap": 22},
        {"text": "Find yours & drop it in the comments", "size": 42, "font": "b", "emoji": "👇", "at": bar(-1), "fade": 0.3}]},
    animal(0, "Hatzegopteryx", "Romania", "🇷🇴", "Wings as wide as a small plane", "😳"),
    animal(1, "Hexaprotodon", "Bangladesh", "🇧🇩", "Yes, Asia had its own hippos", "🦛"),
    animal(2, "Mosasaurus", "Netherlands", "🇳🇱", "A sea monster longer than a bus", "🌊"),
    animal(3, "Titanosaur", "Brazil", "🇧🇷", "One of the biggest animals to ever walk", "🦕"),
    animal(4, "Spinosaurus", "Malaysia", "🇲🇾", "Even longer than a T-Rex", "😨"),
    animal(5, "Rajasaurus", "India", "🇮🇳", "Its name literally means 'King Lizard'", "👑"),
    animal(6, "Hyaenodon", "Italy", "🇮🇹", "Not even related to hyenas. Plot twist", "🤯"),
    animal(7, "Gigantopithecus", "Nepal", "🇳🇵", "A 3-meter ape. Real-life King Kong", "🦍"),
    animal(8, "Plesiosaurus", "Sweden", "🇸🇪", "The 'Loch Ness monster' look", "👀"),
    animal(9, "Giant Hyena", "Turkey", "🇹🇷", "A hyena the size of a lion", "💀"),
    animal(10, "Scrotum humanum", "UK", "🇬🇧", "Yes, that was a real scientific name", "💀"),
    animal(11, "Dracorex hogwartsia", "USA", "🇺🇸", "Literally named after Hogwarts", "🧙"),
    {"from": bar(12), "to": None, "top": 860, "items": [
        {"text": "Which one lived near YOU?", "size": 60, "font": "xb", "stroke": 5, "gap": 24},
        {"text": "Drop your country below", "size": 48, "font": "bi", "color": YEL, "emoji": "👇", "at": bar(12, 1), "fade": 0.3}]},
]
PREVIEW_BEATS = [1.0, 6.5, 8.4, 9.8, 12.0, 30.0, 31.5, 38.0, 39.5, 41.0, 44.0]
