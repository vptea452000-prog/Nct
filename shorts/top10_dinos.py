"""Cấu hình: 'Top 10 most famous dinosaurs' — tiếng Anh, giọng thách thức + bình luận cá nhân, lật ngang, vá chữ bằng LaMa.
Video gốc 1080x1440 (26,8 khung/giây), không có logo kênh gốc; chữ gốc: tiêu đề (0–4,5 s), tên từng loài ở dưới, câu kết (51,4 s →)."""
CHANNEL = "FACTFOSSIL"
CHANNEL_Y = 1590
ZOOM_CY = 960
FLIP = True
WM_BOX = None
TEXT_BAND = (1130, 1240)
FILL = "lama"
MASK_GROW = 71
_cut = [4.51, 5.67, 6.82, 8.01, 9.17, 10.32, 11.55, 12.71, 13.87, 15.06, 16.21, 17.37, 18.53, 19.72, 20.91, 22.03, 23.26, 24.34,
        25.53, 26.76, 27.92, 29.11, 30.27, 31.42, 32.61, 33.77, 34.93, 36.12, 37.31, 38.47, 39.66, 40.81, 41.93, 43.13, 44.36,
        45.51, 46.63, 47.82, 48.98, 50.13, 51.36, 55.70]
SHOTS = [(0.0, 4.51)] + [(_cut[i], _cut[i + 1]) for i in range(len(_cut) - 1)]          # 0 mở đầu · 1–40 mười loài × 4 cảnh · 41 kết
_items = [_cut[4 * k] for k in range(11)]                                              # đầu mỗi loài (4,51 … 51,36)
TEXT_SEGMENTS = ([(0.0, 4.51, 600, 920)] + [(_items[k], _items[k + 1]) for k in range(10)] + [(51.36, 55.70, 580, 840)])
# nhạc ~96 BPM (1 phách ≈ 0,63 s), phách mạnh rơi vào phách 3, 7, 11, 15… (nhạc vào mạnh từ phách 15).
# Mở đầu 3 phách; mỗi loài 8 phách = 4 cảnh × 2 phách (vừa khít độ dài cảnh gốc ~1,16 s); kết 7 phách.
PLAN = [(0, 3, 0)]
for k in range(10):
    b = 3 + 8 * k
    PLAN += [(b + 2 * j, 2, 1 + 4 * k + j) for j in range(4)]
PLAN += [(83, 7, 41)]
END_BEAT = 90
TAIL = 0.8
RED = (255, 84, 72); YEL = (255, 214, 74); WHITE = (255, 255, 255)
TOP = 1110


def item(b, name, fact, comment, emo):
    return {"from": b, "to": b + 8, "top": TOP, "items": [
        {"text": name, "size": 64, "font": "xb", "stroke": 5, "gap": 22},
        {"text": fact, "size": 44, "font": "b", "color": YEL, "at": b + 2, "fade": 0.3, "gap": 20},
        {"text": comment, "size": 40, "font": "bi", "emoji": emo, "at": b + 4, "fade": 0.3}]}


TEXT = [
    {"from": 0, "to": 3, "top": 1000, "items": [
        {"text": "Top 10 MOST FAMOUS dinosaurs", "size": 62, "font": "xb", "stroke": 5, "gap": 24},
        {"text": "Name them before I do", "size": 46, "font": "bi", "color": YEL, "emoji": "👀", "at": 1, "fade": 0.3}]},
    item(3, "#10 Therizinosaurus", "Claws almost 1 meter long… and it ate PLANTS", "All that just for salad?", "😭"),
    item(11, "#9 Allosaurus", "Top predator 80 million years before T-Rex", "T-Rex wasn't even born yet", "💀"),
    item(19, "#8 Ankylosaurus", "Its tail club could shatter bone", "A walking tank with a hammer", "🔨"),
    item(27, "#7 Diplodocus", "Longer than a tennis court", "Parking this thing? Impossible", "😅"),
    item(35, "#6 Stegosaurus", "Its brain was the size of a walnut", "Big body, tiny brain… relatable", "🧠"),
    item(43, "#5 Spinosaurus", "Longer than T-Rex, and it hunted in rivers", "So no lake was ever safe", "😨"),
    item(51, "#4 Brachiosaurus", "Tall enough to look into a 4th-floor window", "Privacy? Never heard of her", "👀"),
    item(59, "#3 Triceratops", "Its skull alone was up to 2.5 meters long", "Imagine getting headbutted by that", "💀"),
    item(67, "#2 Velociraptor", "Real ones were turkey-sized and covered in feathers", "Jurassic Park lied to us", "😭"),
    item(75, "#1 T-Rex", "The strongest bite of any land animal ever", "The king. No debate.", "👑"),
    {"from": 83, "to": None, "top": 1000, "items": [
        {"text": "Do you agree with this list?", "size": 58, "font": "xb", "stroke": 5, "gap": 24},
        {"text": "Who deserved #1 instead?", "size": 48, "font": "bi", "color": YEL, "emoji": "👇", "at": 85, "fade": 0.3}]},
]
PREVIEW_BEATS = [2, 4, 7, 9, 13, 21, 30, 38, 46, 54, 62, 70, 78, 82, 84, 88]
