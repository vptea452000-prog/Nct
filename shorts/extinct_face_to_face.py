"""Cấu hình: '10 extinct animals you would NOT want to come face to face with' — đếm ngược #10 → #1, tiếng Anh giọng thách thức,
lật ngang, vá chữ bằng LaMa, kiểu Pixel 16-bit. Video gốc 1080x1440, 30 khung/giây, mỗi con vật 4 cảnh (~1,17 s/cảnh), Megalania 6 cảnh."""
CHANNEL = "FACTFOSSIL"
CHANNEL_Y = 1590
ZOOM_CY = 960
FLIP = True
PIXEL = "16bit"
WM_BOX = None
TEXT_BAND = (1060, 1250)                             # tên đỏ + dòng phụ trắng của video gốc
FILL = "lama"
MASK_GROW = 71
_c = [0.0, 4.5, 5.7, 6.83, 8.0, 9.2, 10.33, 11.57, 12.73, 13.9, 15.0, 16.23, 17.4, 18.57, 19.73, 20.93, 22.07, 23.27, 24.43, 25.6,
      26.77, 27.93, 29.1, 30.27, 31.47, 32.63, 33.77, 34.93, 36.13, 37.3, 38.5, 39.63, 40.8, 42.0, 43.13, 44.37, 45.53, 46.63, 47.87,
      49.03, 50.2, 51.37, 52.53, 53.73, 57.6]
SHOTS = [(_c[i], _c[i + 1]) for i in range(len(_c) - 1)]
_a = [4.5, 9.2, 13.9, 18.57, 23.27, 27.93, 32.63, 37.3, 42.0, 46.63, 53.73]        # chữ gốc đổi theo từng con vật
TEXT_SEGMENTS = [(0.0, 4.5, 600, 800)] + [(_a[i], _a[i + 1]) for i in range(10)] + [(53.73, 57.6, 600, 820),
                 (5.7, 6.83, 1195, 1315, (915, 1065)),          # logo tròn xanh góc phải (cảnh Fasolasuchus)
                 (44.37, 45.53, 1215, 1295, (0, 590))]          # logo YouTube + tên tác giả (cảnh Dinocrocuta)
NOFLIP = [(11.57, 12.73)]                            # bảng so kích thước Dinopithecus có chữ in sẵn
# Cảnh gốc mờ (đo độ nét Laplacian < 12) → làm nét bằng Real-ESRGAN: tựa đề, 4 cảnh Livyatan dưới nước, hà mã 17.4
SHARPEN = [(0.0, 4.5), (17.4, 18.57), (32.63, 37.3)]
# Nhạc 87,29 BPM, ô nhịp 2,7496 s, phách mạnh đầu ô ở 0,31 + 2,7496k. 12 ô sôi động (0,31–33,3 s) rồi đoạn lặng.
# Mở đầu 2 ô · 10 con vật × 1 ô (2 cảnh × 2 phách) đúng 10 ô sôi động · kết 2 ô trong đoạn lặng.
BAR = 2.7496; P0 = 0.31
bar = lambda k, beat=0: round(P0 + BAR * k + BAR / 4 * beat, 3)
PICK = [((4.5, 5.7), (5.7, 6.83)),          # Fasolasuchus
        ((9.2, 10.33), (11.57, 12.73)),     # Dinopithecus (bảng so kích thước với người thay cảnh khỉ quá mờ)
        ((17.4, 18.57), (16.23, 17.4)),     # Hippopotamus gorgops (bỏ cảnh 13.9 quá mờ)
        ((18.57, 19.73), (20.93, 22.07)),   # Anteosaurus (tránh cảnh có chữ ký hoạ sĩ)
        ((23.27, 24.43), (25.6, 26.77)),    # Arctotherium
        ((27.93, 29.1), (30.27, 31.47)),    # Paraentelodon (hộp sọ)
        ((32.63, 33.77), (34.93, 36.13)),   # Livyatan
        ((38.5, 39.63), (39.63, 40.8)),     # Inostrancevia
        ((43.13, 44.37), (44.37, 45.53)),   # Dinocrocuta
        ((47.87, 49.03), (50.2, 51.37))]    # Megalania (cảnh người đứng cạnh mô hình)
CUTS = [(0.0, (0.0, 4.5)), (bar(1), (36.13, 37.3)), (bar(1, 2), (33.77, 34.93))]   # tựa đề · nhá trước Livyatan
for i, (s1, s2) in enumerate(PICK):
    CUTS += [(bar(2 + i), s1), (bar(2 + i, 2), s2)]
CUTS += [(bar(12), (53.73, 57.6))]
END = bar(14)
TAIL = 0.8
RED = (255, 84, 72); YEL = (255, 214, 74)
TOP = 860


def animal(i, name, fact, comment, emo):
    k = 2 + i
    return {"from": bar(k), "to": bar(k + 1), "top": TOP, "items": [
        {"text": f"#{10 - i} {name}", "size": 58, "font": "xb", "color": RED, "stroke": 5, "gap": 16},
        {"text": fact, "size": 44, "font": "b", "color": YEL, "fade": 0.2, "gap": 18},
        {"text": comment, "size": 40, "font": "bi", "emoji": emo, "at": bar(k, 1), "fade": 0.25}]}


TEXT = [
    {"from": 0.0, "to": bar(2), "top": TOP, "items": [
        {"text": "10 extinct animals you would NOT want to meet face to face", "size": 58, "font": "xb", "emoji": "😳", "stroke": 5, "gap": 24},
        {"text": "#4 is pure nightmare fuel", "size": 46, "font": "bi", "color": YEL, "emoji": "💀", "at": bar(1), "fade": 0.3}]},
    animal(0, "Fasolasuchus", "Up to 10 meters long", "A croc cousin that walked upright", "😨"),
    animal(1, "Dinopithecus", "A baboon as big as a grown man", "Regular baboons are scary enough", "😬"),
    animal(2, "Hippopotamus gorgops", "Even bigger than today's hippo", "And modern hippos are already killers", "💀"),
    animal(3, "Anteosaurus", "Top predator 265 million years ago", "Look at that face", "😳"),
    animal(4, "Arctotherium", "Maybe the biggest bear EVER", "Over 3 meters tall standing up. Run", "🏃"),
    animal(5, "Paraentelodon", "Nicknamed the \"hell pig\"", "It ate almost anything", "🐗"),
    animal(6, "Livyatan", "Teeth up to 36 cm long", "It hunted other whales", "🐋"),
    animal(7, "Inostrancevia", "Saber teeth up to 15 cm long", "Before dinosaurs even existed", "🦖"),
    animal(8, "Dinocrocuta", "A hyena-like beast bigger than a lion", "It crushed bones like crackers", "🦴"),
    animal(9, "Megalania", "Up to 7 meters long… and maybe venomous", "A Komodo dragon on steroids", "🐉"),
    {"from": bar(12), "to": None, "top": TOP, "items": [
        {"text": "Which one would YOU least want to meet?", "size": 58, "font": "xb", "stroke": 5, "gap": 24},
        {"text": "Comment below", "size": 48, "font": "bi", "color": YEL, "emoji": "👇", "at": bar(12, 2), "fade": 0.3}]},
]
PREVIEW_BEATS = [1.5, 4.0, 6.0, 9.0, 13.0, 17.5, 20.0, 23.0, 25.5, 28.0, 31.0, 32.5, 34.5, 37.0]
