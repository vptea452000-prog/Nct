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
# Nhạc ~89 BPM, ô nhịp ≈ 2,67 s; trống nhấn theo cặp "dum-dum" ở đầu mỗi ô nhịp (8,02/8,68 · 10,68/11,35 …).
# 26,7–38,7 s là đoạn lặng (bass tắt), 38,68/39,02 là cú "drop", nhấn cặp trở lại từ 48,04/48,69.
# Cắt theo thời điểm tiếng nhấn đo trực tiếp (không theo lưới phách của librosa vì lưới bị trôi ở đoạn lặng):
#   mỗi loài = cảnh tên ở tiếng nhấn 1, cảnh quốc gia ở tiếng nhấn 2.
_A = [(8.02, 8.68), (10.68, 11.35), (13.35, 14.02), (16.03, 16.72), (18.69, 19.35), (21.35, 22.05), (24.02, 24.72), (26.69, 27.38),
      (29.36, 31.63), (33.38, 35.69), (38.68, 41.70), (44.03, 45.69)]          # 8 loài đầu mỗi ô nhịp một loài; 4 loài sau theo đoạn lặng/drop
CUTS = [(0.0, 0), (2.69, 1), (5.69, 2)]
for k, (t1, t2) in enumerate(_A):
    CUTS += [(t1, 3 + 2 * k), (t2, 4 + 2 * k)]
CUTS += [(48.04, 1), (50.71, 0)]
END = 51.35
TAIL = 0.9
YEL = (255, 214, 74)
TOP = 860


def animal(k, name, country, flag, fact, emo):
    t1, t2 = _A[k]; t3 = _A[k + 1][0] if k + 1 < len(_A) else 48.04
    return {"from": t1, "to": t3, "top": TOP, "items": [
        {"text": name, "size": 62, "font": "xb", "stroke": 5, "gap": 18},
        {"text": country, "size": 46, "font": "b", "emoji": flag, "at": t2, "fade": 0.2, "gap": 22},
        {"text": fact, "size": 44, "font": "bi", "color": YEL, "emoji": emo, "at": t2, "fade": 0.3}]}


TEXT = [
    {"from": 0.0, "to": 8.02, "top": 820, "items": [
        {"text": "Bet you didn't know THIS lived in your country", "size": 58, "font": "xb", "emoji": "👀", "stroke": 5, "gap": 26},
        {"text": "Your backyard was a monster's nest", "size": 46, "font": "bi", "color": YEL, "at": 2.69, "fade": 0.3, "gap": 22},
        {"text": "Find yours & drop it in the comments", "size": 42, "font": "b", "emoji": "👇", "at": 5.69, "fade": 0.3}]},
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
    {"from": 48.04, "to": None, "top": 860, "items": [
        {"text": "Which one lived near YOU?", "size": 60, "font": "xb", "stroke": 5, "gap": 24},
        {"text": "Drop your country below", "size": 48, "font": "bi", "color": YEL, "emoji": "👇", "at": 48.69, "fade": 0.3}]},
]
PREVIEW_BEATS = [1.0, 6.5, 8.3, 9.5, 12.0, 20.0, 28.5, 30.5, 34.5, 37.0, 40.0, 43.0, 46.0, 49.5, 51.5]
