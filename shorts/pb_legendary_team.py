"""PixelBeat #1: 'Bro thinks he's part of the team' — dàn Pokémon huyền thoại rồi Lucario 'tưởng mình cùng team'.
Video gốc 1080x1920, 60 khung/giây, hình thật ở y 498–1421 (trên dưới là viền đen), chữ meme giữa hình + watermark nhỏ.
Kiểu Pixel 16-bit, chữ font pixel, logo PIXELBEAT. Nhạc 87,29 BPM (cùng bản với video FactFossil 10 extinct animals)."""
CHANNEL = "PIXELBEAT"
CHANNEL_Y = 1800
ZOOM_CY = 960
FLIP = True
PIXEL = "16bit"
SRC_FPS = 60
WM_BOX = None
CROP = (100, 498, 980, 1360)                         # vùng hình thật, cắt bớt 2 bên → hình to hơn; bỏ dải mép dưới chứa watermark (LaMa vá sát viền đen bị tối)
FILL = "lama"
MASK_MODE = "static"                                 # chữ đứng yên cả đoạn → mặt nạ đúng hình nét chữ (tools/static_mask.py), nền giữa các chữ giữ hình thật
STATIC_SD = 40
MASK_GROW = 25
TEXT_BAND = (932, 992)
TEXT_SEGMENTS = [(0.0, 29.68, 932, 992, (255, 830))]   # dòng meme "Who was bro feeling like 😭🙏" (watermark y 1370–1410 nằm ngoài CROP → không cần vá)
NOFLIP = []
SHARPEN = [(26.8, 29.6)]                             # cảnh Lucario ban đêm: làm nét + tăng tương phản cục bộ cho khỏi tối
# mọi điểm chuyển cảnh/chớp trong video gốc (60 khung/giây) — LaMa cần để không trộn mảng vá giữa hai cảnh khác nhau
_c = [0.0, 1.85, 2.417, 2.433, 2.567, 2.633, 2.65, 3.167, 4.067, 4.083, 4.817, 4.833, 5.083, 5.25, 5.267, 5.367, 5.467, 6.367, 6.383, 6.6, 8.7, 9.45, 11.367, 11.4, 11.417, 11.433, 11.45, 12.15, 12.417, 12.45, 12.533, 12.783, 12.867, 12.933, 13.017, 13.117, 13.2, 13.283, 13.317, 13.367, 13.45, 13.483, 13.533, 13.617, 13.65, 13.7, 13.733, 13.783, 13.817, 13.867, 13.95, 14.017, 14.15, 14.25, 14.283, 14.35, 14.617, 14.7, 14.733, 14.783, 15.367, 15.45, 15.533, 15.617, 15.7, 15.783, 15.867, 15.95, 16.033, 16.117, 17.45, 17.533, 17.617, 17.65, 17.7, 17.75, 17.783, 17.867, 17.95, 18.033, 18.067, 18.117, 18.2, 18.283, 18.367, 18.4, 18.6, 19.467, 19.933, 19.983, 20.017, 20.15, 20.183, 23.317, 23.35, 23.367, 23.4, 23.517, 23.533, 23.567, 23.583, 23.6, 25.767, 25.833, 26.8, 26.833, 26.883, 26.917, 27.483, 28.517, 28.55, 28.583, 28.717, 28.8, 29.58]
SHOTS = [(_c[i], _c[i + 1]) for i in range(len(_c) - 1)]
BAR = 2.7496; P0 = 0.31
slot = lambda k: 0.0 if k == 0 else round(P0 + BAR / 2 * k, 3)   # mỗi cảnh 2 phách
SEQ = [((0.0, 1.85), "Mew"), ((1.85, 2.57), "Mew"), ((3.17, 4.07), "Lugia"), ((4.08, 5.08), "Zapdos"),
       ((5.37, 6.6), "Entei"), ((6.6, 7.95), "Entei"), ((8.7, 9.45), "Celebi"), ((9.45, 10.8), "Celebi"),
       ((10.8, 12.15), "Suicune"), ((12.42, 13.8), "Kyogre"), ((15.37, 16.75), "Kyogre"), ((16.75, 17.78), "Kyogre"),
       ((19.47, 20.85), "Groudon"), ((20.85, 22.2), "Jirachi"), ((23.32, 24.7), "Deoxys"), ((24.7, 25.83), "Rayquaza"),
       ((26.8, 27.48), None), ((27.48, 28.52), None), ((28.58, 28.8), None), ((28.8, 29.58), None)]   # Lucario
CUTS = [(slot(k), sh) for k, (sh, _) in enumerate(SEQ)]
LUC = 17                                             # Lucario hiện rõ trên mỏm đá
END = slot(len(SEQ))
TAIL = 0.8
YEL = (255, 214, 74); CYAN = (120, 235, 255)

# tiêu đề nằm trong khung hội thoại pixel đặt ĐÚNG chỗ dòng chữ gốc đã xoá (che hết vết vá còn sót), suốt cả video
TEXT = [{"from": 0.0, "to": None, "top": 935, "panel": (160, 935, 920, 1065), "items": [
    {"text": "The legendary", "size": 58, "font": "xb", "stroke": 5, "gap": -14},
    {"text": "squad", "size": 58, "font": "xb", "emoji": "🔥", "color": YEL, "stroke": 5}]}]
k = 0
while k < len(SEQ):                                  # bảng tên dưới khung hình, gộp các cảnh liền nhau cùng tên
    name = SEQ[k][1]; j = k
    while j + 1 < len(SEQ) and SEQ[j + 1][1] == name:
        j += 1
    if name:
        TEXT.append({"from": slot(k), "to": slot(j + 1), "top": 1580, "items": [
            {"text": name.upper(), "size": 48, "font": "xb", "color": CYAN, "fade": 0.15}]})
    k = j + 1
TEXT.append({"from": slot(LUC), "to": None, "top": 160, "items": [
    {"text": "Which one is your favorite?", "size": 52, "font": "xb", "emoji": "👇", "stroke": 5}]})
PREVIEW_BEATS = [0.8, 2.4, 3.8, 6.5, 9.0, 11.0, 13.5, 17.5, 19.0, 21.0, 23.0, 24.3, 25.8, 27.5]
