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
CROP = (100, 498, 980, 1421)                         # vùng hình thật, cắt bớt 2 bên → hình to hơn trong khung 9:16
FILL = "lama"
MASK_GROW = 41
TEXT_BAND = (932, 992)
TEXT_SEGMENTS = [(0.0, 29.68, 932, 992, (255, 830)),    # dòng meme "Who was bro feeling like 😭🙏" (có emoji màu → che cả khối)
                 (0.0, 29.68, 1370, 1410, (455, 625))]  # watermark tác giả edit gốc
NOFLIP = []
SHOTS = [(0.0, 1.85), (29.0, 29.58)]
BAR = 2.7496; P0 = 0.31
slot = lambda k: 0.0 if k == 0 else round(P0 + BAR / 2 * k, 3)   # mỗi cảnh 2 phách
SEQ = [((0.0, 1.85), "Mew"), ((1.85, 2.57), "Mew"), ((3.17, 4.07), "Lugia"), ((4.08, 5.08), "Zapdos"),
       ((5.37, 6.6), "Entei"), ((6.6, 7.95), "Entei"), ((8.7, 9.45), "Celebi"), ((9.45, 10.8), "Suicune"),
       ((10.8, 12.15), "Suicune"), ((12.42, 13.8), "Kyogre"), ((15.37, 16.75), "Kyogre"), ((16.75, 17.78), "Kyogre"),
       ((19.47, 20.85), "Groudon"), ((20.85, 22.2), "Jirachi"), ((23.32, 24.7), "Deoxys"), ((24.7, 25.83), "Rayquaza"),
       ((26.8, 27.48), None), ((27.48, 28.52), None), ((28.58, 28.8), None), ((28.8, 29.58), None)]   # Lucario
CUTS = [(slot(k), sh) for k, (sh, _) in enumerate(SEQ)]
LUC = 17                                             # Lucario hiện rõ trên mỏm đá
END = slot(len(SEQ))
TAIL = 0.8
YEL = (255, 214, 74); CYAN = (120, 235, 255)

TEXT = [{"from": 0.0, "to": slot(LUC), "top": 250, "items": [
    {"text": "The legendary squad", "size": 56, "font": "xb", "emoji": "🔥", "stroke": 5}]}]
k = 0
while k < len(SEQ):                                  # bảng tên dưới khung hình, gộp các cảnh liền nhau cùng tên
    name = SEQ[k][1]; j = k
    while j + 1 < len(SEQ) and SEQ[j + 1][1] == name:
        j += 1
    if name:
        TEXT.append({"from": slot(k), "to": slot(j + 1), "top": 1580, "items": [
            {"text": name.upper(), "size": 48, "font": "xb", "color": CYAN, "fade": 0.15}]})
    k = j + 1
TEXT.append({"from": slot(LUC), "to": None, "top": 140, "items": [
    {"text": "…and then there's Lucario", "size": 52, "font": "xb", "emoji": "😭", "stroke": 5, "gap": 22},
    {"text": "Bro thinks he's part of the team", "size": 44, "font": "b", "color": YEL, "emoji": "🙏", "at": slot(LUC + 1), "fade": 0.3}]})
PREVIEW_BEATS = [0.8, 2.4, 3.8, 6.5, 9.0, 11.0, 13.5, 17.5, 19.0, 21.0, 23.0, 24.3, 25.8, 27.5]
