"""Cấu hình: 'Imagine living one day in the Ice Age' — tiếng Anh, giọng thách thức + bình luận cá nhân, lật ngang."""
CHANNEL = "FACTFOSSIL"
CHANNEL_Y = 1590
ZOOM_CY = 960
FLIP = True
WM_BOX = (330, 1560, 750, 1660)                 # logo THEFOSSILFACTS của kênh gốc
TEXT_BAND = (840, 1140)
FILL = "lama"                                  # vá chữ gốc bằng LaMa (tự vẽ lại nền)
MASK_GROW = 71                                # vùng xoá rộng để bao trọn bóng đổ đậm của chữ gốc
TEXT_SEGMENTS = [(0, 5.2), (5.2, 8.5), (8.5, 11.83), (11.83, 15.13), (15.13, 18.4), (18.4, 21.67), (21.67, 24.97),
                 (24.97, 28.27), (28.27, 31.57), (31.57, 34.87), (34.87, 38.27), (38.27, 42.7)]
SHOTS = [(0, 2.67), (2.67, 5.2), (5.2, 6.83), (6.83, 8.5), (8.5, 10.13), (10.13, 11.83), (11.83, 13.47), (13.47, 15.13),
         (15.13, 16.83), (16.83, 18.4), (18.4, 20.07), (20.07, 21.67), (21.67, 23.33), (23.33, 24.97), (24.97, 26.57),
         (26.57, 28.27), (28.27, 29.87), (29.87, 31.57), (31.57, 33.23), (33.23, 34.8), (34.8, 36.5), (36.5, 38.27),
         (38.27, 42.55)]
# nhạc ~86 BPM, 1 ô nhịp = 4 phách ≈ 2,77 s. Mở đầu 2 ô; mỗi cặp (chủ đề + nỗi sợ) 3 ô; kết 2 ô.
PLAN = [(0, 4, 0), (4, 4, 1)]
for k in range(5):
    b = 8 + 12 * k
    PLAN += [(b, 2, 2 + 4 * k), (b + 2, 2, 3 + 4 * k), (b + 4, 4, 4 + 4 * k), (b + 8, 4, 5 + 4 * k)]
PLAN += [(68, 8, 22)]
END_BEAT = 76
TAIL = 1.2
RED = (255, 84, 72); YEL = (255, 214, 74); WHITE = (255, 255, 255)


def pair(b, topic, fear, comment, emo):
    return {"from": b, "to": b + 12, "top": 850, "items": [
        {"text": topic, "size": 58, "font": "xb", "stroke": 5, "gap": 26},
        {"text": fear, "size": 50, "font": "bi", "color": RED, "at": b + 4, "fade": 0.35, "gap": 26},
        {"text": comment, "size": 42, "font": "bi", "color": YEL, "emoji": emo, "at": b + 7, "fade": 0.35}]}


TEXT = [
    {"from": 0, "to": 8, "top": 870, "items": [
        {"text": "POV: you wake up in the Ice Age", "size": 58, "font": "xb", "emoji": "🥶", "stroke": 5, "gap": 28},
        {"text": "Every single day = survival mode", "size": 46, "font": "b", "at": 4, "fade": 0.3}]},
    pair(8, "Predators twice your size", "\"Is something watching me?\"", "Not me checking behind me rn", "👀"),
    pair(20, "Nights colder than your freezer", "\"Will I make it to sunrise?\"", "And I complain when my room is cold", "🥲"),
    pair(32, "Your dinner weighed 6 tons", "\"What if my food fights back?\"", "Grocery shopping hits different", "😭"),
    pair(44, "No doctors. No medicine.", "\"What if I'm not strong enough?\"", "One bad cut could end you. Wild", "💀"),
    pair(56, "Other human species were out there", "\"Friend... or threat?\"", "Imagine bumping into a Neanderthal", "😳"),
    {"from": 68, "to": None, "top": 850, "items": [
        {"text": "Meanwhile us today:", "size": 54, "font": "xb", "stroke": 5, "gap": 18},
        {"text": "\"Mondays are SO hard\"", "size": 52, "font": "bi", "color": RED, "emoji": "😩", "at": 69, "fade": 0.3, "gap": 34},
        {"text": "Would YOU survive one day there?", "size": 46, "font": "b", "color": YEL, "emoji": "👇", "at": 72, "fade": 0.3}]},
]
PREVIEW_BEATS = [2, 6, 9, 13, 17, 26, 30, 38, 42, 50, 54, 62, 66, 71, 74]
