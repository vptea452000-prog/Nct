"""Cấu hình: 'Modern animals and their GIANT extinct relatives (part 4)' — 8 cặp, tiếng Anh giọng thách thức, lật ngang, vá chữ bằng LaMa.
Video gốc 1080x1440, 30 khung/giây, không có logo kênh gốc. Mỗi cặp 4 cảnh: con vật hiện đại (2 cảnh) → họ hàng khổng lồ (2 cảnh)."""
CHANNEL = "FACTFOSSIL"
CHANNEL_Y = 1590
ZOOM_CY = 960
FLIP = True
PIXEL = "16bit"
WM_BOX = None
TEXT_BAND = (650, 790)
FILL = "lama"
MASK_GROW = 71
_c = [0.0, 5.13, 6.8, 8.47, 10.13, 11.8, 13.47, 15.13, 16.8, 18.47, 20.13, 21.8, 23.43, 25.13, 26.8, 28.5, 30.13, 31.83, 33.5,
      35.17, 36.83, 38.5, 40.2, 41.87, 43.53, 45.2, 46.87, 48.57, 50.2, 51.9, 53.57, 55.23, 56.9, 58.6, 60.7]
SHOTS = [(_c[i], _c[i + 1]) for i in range(len(_c) - 1)]          # 0 mở đầu · 1–32 tám cặp × 4 cảnh · 33 kết
_t = [0.0, 5.13] + [_c[1 + 2 * k] for k in range(1, 17)] + [60.7]   # mỗi đoạn chữ gốc = 2 cảnh
TEXT_SEGMENTS = [(_t[i], _t[i + 1]) for i in range(len(_t) - 1)]
# bảng so sánh kích thước có chữ in sẵn: Titanotylopus, Gigantopithecus, Leedsichthys, Glyptodon, Josephoartigasia → không lật
NOFLIP = [SHOTS[3], SHOTS[11], SHOTS[23], SHOTS[28], SHOTS[32]]
# Nhạc 86,5 BPM, ô nhịp 2,774 s, đầu ô nhịp ở 0,21 + 2,774k; trống chính chạy từ ô nhịp 3 (8,53 s) và lại mạnh từ ô 19 (52,92 s).
# Bỏ 2,98 s đầu nhạc (ô nhịp 0) → mở đầu 2 ô nhịp; 8 cặp × 2 ô nhịp (mỗi cảnh 2 phách) → cặp cuối kết đúng chỗ trống mạnh trở lại;
# kết 2 ô nhịp: 4 cảnh dựng lại nhanh × 2 phách.
MUSIC_OFFSET = 2.98
BAR = 2.7741; T0 = 8.53 - MUSIC_OFFSET
u = lambda k: round(T0 + BAR / 2 * k, 3)            # đầu nửa ô nhịp thứ k (2 phách); k = 0: trống chính vào
CUTS = [(0.0, 0)] + [(u(k), 1 + k) for k in range(32)]
CUTS += [(u(32), SHOTS[8]), (u(33), SHOTS[12]), (u(34), SHOTS[24]), (u(35), SHOTS[31])]
END = u(36)
TAIL = 0.5
RED = (255, 84, 72); YEL = (255, 214, 74)
TOP = 860


def pair(k, modern, giant, fact, comment, emo):
    a = 4 * k
    return [
        {"from": u(a), "to": u(a + 2), "top": TOP, "items": [
            {"text": modern, "size": 62, "font": "xb", "stroke": 5, "gap": 16},
            {"text": "and its GIANT extinct relative…", "size": 42, "font": "bi", "at": u(a + 1), "fade": 0.25}]},
        {"from": u(a + 2), "to": u(a + 4), "top": TOP, "items": [
            {"text": giant, "size": 64, "font": "xb", "color": RED, "stroke": 5, "gap": 16},
            {"text": fact, "size": 44, "font": "b", "color": YEL, "fade": 0.2, "gap": 18},
            {"text": comment, "size": 40, "font": "bi", "emoji": emo, "at": round(u(a + 2) + BAR / 4, 3), "fade": 0.25}]}]


TEXT = [
    {"from": 0.0, "to": u(0), "top": 860, "items": [
        {"text": "These animals had GIANT extinct relatives", "size": 58, "font": "xb", "emoji": "😳", "stroke": 5, "gap": 24},
        {"text": "The last one is pure nightmare fuel", "size": 46, "font": "bi", "color": YEL, "emoji": "💀", "at": u(-2), "fade": 0.3}]},
    *pair(0, "The Camel", "Titanotylopus", "Over 3 meters tall at the shoulder", "Imagine riding THAT through the desert", "🐪"),
    *pair(1, "The Vulture", "Argentavis", "A wingspan of about 6 meters", "That's not a bird, that's a plane", "✈️"),
    *pair(2, "The Orangutan", "Gigantopithecus", "Up to 3 meters tall", "Real-life King Kong. No thanks", "🦍"),
    *pair(3, "The Platypus", "Obdurodon", "Twice the size… and it had TEETH", "A platypus with teeth? Nightmare", "😨"),
    *pair(4, "The Giraffe", "Sivatherium", "Looked more like a moose than a giraffe", "The giraffe's buff cousin", "💪"),
    *pair(5, "The Bowfin", "Leedsichthys", "Possibly up to 16 meters long", "And it only ate tiny plankton", "🦐"),
    *pair(6, "The Armadillo", "Glyptodon", "As big as a small car", "Basically a living tank", "🛡️"),
    *pair(7, "The Pacarana", "Josephoartigasia", "The biggest rodent ever found", "A rat the size of a bull. Sleep well", "💀"),
    {"from": u(32), "to": None, "top": 860, "items": [
        {"text": "Which giant would you NOT want to meet?", "size": 58, "font": "xb", "stroke": 5, "gap": 24},
        {"text": "Comment below", "size": 48, "font": "bi", "color": YEL, "emoji": "👇", "at": u(33), "fade": 0.3}]},
]
PREVIEW_BEATS = [1.0, 4.0, 6.0, 7.2, 8.6, 9.8, 12.0, 15.0, 18.0, 25.0, 32.0, 40.0, 45.0, 48.5, 51.0, 54.0]
