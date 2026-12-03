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
# nhạc ~86 BPM. Tiếng trống nhấn đi theo cặp "dum-dum" ở phách 10,11 · 14,15 · 18,19 … (phách 2 và 3 của mỗi nhóm 4,
# tính từ phách 10); phách 12, 16, 20… là phách lặng → cắt cảnh đúng tiếng nhấn thứ nhất, tiếng thứ hai "cắt zoom" (PUNCH).
# Mở đầu: phách 0–10 (nhạc dạo); 5 cặp chủ đề, mỗi cặp 12 phách từ phách 10; kết 70–82 (còn 2 cặp nhấn 74,75 · 78,79).
PLAN = [(0, 4, 0), (4, 6, 1)]
PUNCH = [8]
for k in range(5):
    b = 10 + 12 * k
    PLAN += [(b, 1, 2 + 4 * k), (b + 1, 3, 3 + 4 * k), (b + 4, 4, 4 + 4 * k), (b + 8, 4, 5 + 4 * k)]
    PUNCH += [b + 5, b + 9]
PLAN += [(70, 12, 22)]
PUNCH += [74, 78]
END_BEAT = 82
TAIL = 1.2
RED = (255, 84, 72); YEL = (255, 214, 74); WHITE = (255, 255, 255)


def pair(b, topic, fear, comment, emo):
    return {"from": b, "to": b + 12, "top": 850, "items": [
        {"text": topic, "size": 58, "font": "xb", "stroke": 5, "gap": 26},
        {"text": fear, "size": 50, "font": "bi", "color": RED, "at": b + 4, "fade": 0.35, "gap": 26},
        {"text": comment, "size": 42, "font": "bi", "color": YEL, "emoji": emo, "at": b + 8, "fade": 0.35}]}


TEXT = [
    {"from": 0, "to": 10, "top": 870, "items": [
        {"text": "POV: you wake up in the Ice Age", "size": 58, "font": "xb", "emoji": "🥶", "stroke": 5, "gap": 28},
        {"text": "Every single day = survival mode", "size": 46, "font": "b", "at": 4, "fade": 0.3}]},
    pair(10, "Predators twice your size", "\"Is something watching me?\"", "Not me checking behind me rn", "👀"),
    pair(22, "Nights colder than your freezer", "\"Will I make it to sunrise?\"", "And I complain when my room is cold", "🥲"),
    pair(34, "Your dinner weighed 6 tons", "\"What if my food fights back?\"", "Grocery shopping hits different", "😭"),
    pair(46, "No doctors. No medicine.", "\"What if I'm not strong enough?\"", "One bad cut could end you. Wild", "💀"),
    pair(58, "Other human species were out there", "\"Friend... or threat?\"", "Imagine bumping into a Neanderthal", "😳"),
    {"from": 70, "to": None, "top": 850, "items": [
        {"text": "Meanwhile us today:", "size": 54, "font": "xb", "stroke": 5, "gap": 18},
        {"text": "\"Mondays are SO hard\"", "size": 52, "font": "bi", "color": RED, "emoji": "😩", "at": 74, "fade": 0.3, "gap": 34},
        {"text": "Would YOU survive one day there?", "size": 46, "font": "b", "color": YEL, "emoji": "👇", "at": 78, "fade": 0.3}]},
]
PREVIEW_BEATS = [2, 6, 10, 12, 15, 19, 23, 32, 40, 52, 64, 68, 71, 76, 80]
