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
# nhạc ~89 BPM (1 phách ≈ 0,67 s). Mở đầu 7 phách (3 cảnh); mỗi loài 6 phách = 2 cảnh × 3 phách; kết 7 phách.
PLAN = [(0, 3, 0), (3, 2, 1), (5, 2, 2)]
for k in range(12):
    b = 7 + 6 * k
    PLAN += [(b, 3, 3 + 2 * k), (b + 3, 3, 4 + 2 * k)]
PLAN += [(79, 4, 1), (83, 3, 0)]
END_BEAT = 86
TAIL = 0.75
YEL = (255, 214, 74)
TOP = 860


def animal(b, name, country, flag, fact, emo):
    return {"from": b, "to": b + 6, "top": TOP, "items": [
        {"text": name, "size": 62, "font": "xb", "stroke": 5, "gap": 18},
        {"text": country, "size": 46, "font": "b", "emoji": flag, "at": b + 1, "fade": 0.25, "gap": 22},
        {"text": fact, "size": 44, "font": "bi", "color": YEL, "emoji": emo, "at": b + 3, "fade": 0.3}]}


TEXT = [
    {"from": 0, "to": 7, "top": 820, "items": [
        {"text": "Bet you didn't know THIS lived in your country", "size": 58, "font": "xb", "emoji": "👀", "stroke": 5, "gap": 26},
        {"text": "Your backyard was a monster's nest", "size": 46, "font": "bi", "color": YEL, "at": 3, "fade": 0.3, "gap": 22},
        {"text": "Find yours & drop it in the comments", "size": 42, "font": "b", "emoji": "👇", "at": 5, "fade": 0.3}]},
    animal(7, "Hatzegopteryx", "Romania", "🇷🇴", "Wings as wide as a small plane", "😳"),
    animal(13, "Hexaprotodon", "Bangladesh", "🇧🇩", "Yes, Asia had its own hippos", "🦛"),
    animal(19, "Mosasaurus", "Netherlands", "🇳🇱", "A sea monster longer than a bus", "🌊"),
    animal(25, "Titanosaur", "Brazil", "🇧🇷", "One of the biggest animals to ever walk", "🦕"),
    animal(31, "Spinosaurus", "Malaysia", "🇲🇾", "Even longer than a T-Rex", "😨"),
    animal(37, "Rajasaurus", "India", "🇮🇳", "Its name literally means 'King Lizard'", "👑"),
    animal(43, "Hyaenodon", "Italy", "🇮🇹", "Not even related to hyenas. Plot twist", "🤯"),
    animal(49, "Gigantopithecus", "Nepal", "🇳🇵", "A 3-meter ape. Real-life King Kong", "🦍"),
    animal(55, "Plesiosaurus", "Sweden", "🇸🇪", "The 'Loch Ness monster' look", "👀"),
    animal(61, "Giant Hyena", "Turkey", "🇹🇷", "A hyena the size of a lion", "💀"),
    animal(67, "Scrotum humanum", "UK", "🇬🇧", "Yes, that was a real scientific name", "💀"),
    animal(73, "Dracorex hogwartsia", "USA", "🇺🇸", "Literally named after Hogwarts", "🧙"),
    {"from": 79, "to": None, "top": 860, "items": [
        {"text": "Which one lived near YOU?", "size": 60, "font": "xb", "stroke": 5, "gap": 24},
        {"text": "Drop your country below", "size": 48, "font": "bi", "color": YEL, "emoji": "👇", "at": 81, "fade": 0.3}]},
]
PREVIEW_BEATS = [1, 4, 6, 8, 11, 17, 23, 29, 35, 41, 47, 53, 59, 65, 71, 77, 80, 84]
