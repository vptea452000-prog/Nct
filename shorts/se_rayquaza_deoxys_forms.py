"""RayquazaMG #19 — Rayquaza vs Deoxys (đổi dạng Tấn công → Tốc độ → Phòng thủ). Fan animation, không phải nguồn của #4.
Nguồn 1080x1350 dọc, 60 khung/giây nhân đôi → src_raw.mp4 đã đưa về 30 khung/giây (nhịp vẽ thật ~22 hình/giây), 46,8 s. Giữ trọn phim.
Đoạn bay lượn, sóng lan, bụi tan tua 1,08–1,2; cú nuốt, đạp thoát, tia sáng, thiên thạch, vỡ khiên chậm 0,88–0,95."""
CHANNEL = "RayquazaMG"
CHANNEL_Y = 1800
ZOOM_CY = 960
FLIP = False
SRC_FPS = 30
WM_BOX = None
CROP = (0, 0, 1080, 1350)
TEXT_SEGMENTS = []
TEXT_BAND = (0, 1)
SMART_FILL = False
MUSIC_OFFSET = 0.0
NO_STRETCH = True

F = lambda n: n / 30.0                      # ranh cảnh đặt đúng khung cắt
# (tên, khung_đầu, khung_cuối, tốc_độ)
_S = [("wake", 0, 45, 1.08),                # Rayquaza cuộn mình ngóc dậy
      ("mouth", 45, 94, 0.95),              # Deoxys lao thẳng vào miệng
      ("gulp", 94, 110, 0.90),              # khép miệng
      ("run", 110, 177, 1.00),              # chạy dọc thân, bắn nổ 4.83 / 5.53
      ("coil", 177, 227, 1.05),             # cả thân rồng quét tới
      ("kick", 227, 257, 0.90),             # đạp vào thân bật ra (trắng đen 8.4)
      ("phew", 257, 277, 1.00),
      ("charge", 277, 323, 1.00),           # Rayquaza lao lên nạp tia
      ("beam", 323, 344, 0.88),             # tia sáng 10.77
      ("speed", 344, 394, 1.00),            # đổi sang dạng Tốc độ 11.9
      ("hole", 394, 445, 1.00),             # tia xuyên thủng mây, Deoxys chui qua
      ("fall", 445, 512, 1.12),             # rơi xuyên mây, Rayquaza đuổi theo
      ("belly", 512, 612, 1.00),            # lách quanh thân, bắn vào bụng 19.2, bị vồ 20.07
      ("draco", 612, 662, 0.95),            # mưa thiên thạch
      ("rock", 662, 712, 1.00),             # thiên thạch lao vào núi
      ("cliff", 712, 745, 1.05),
      ("blast", 745, 778, 0.90),            # trúng 25.23
      ("land", 778, 828, 1.08),             # đáp đất chạy tiếp
      ("plow", 828, 895, 1.10),             # Rayquaza cày nát mặt đất
      ("tail", 895, 945, 0.97),             # quật đuôi, sóng năng lượng
      ("wave", 945, 1012, 1.15),            # sóng lan khắp thung lũng
      ("change", 1012, 1063, 0.97),         # đổi sang dạng Phòng thủ 34.5
      ("defense", 1063, 1113, 0.95),        # dựng khiên lục giác 36.4
      ("hold", 1113, 1164, 1.00),           # sóng đập vào khiên
      ("crack", 1164, 1198, 0.90),          # nứt rồi vỡ 39.37
      ("dig", 1198, 1248, 1.00),            # chân cày xuống đất
      ("dust", 1248, 1314, 1.20),           # bụi tan
      ("king", 1314, 1364, 1.00),           # Rayquaza hiện ra
      ("last", 1364, 1403, 0.92)]           # Deoxys còn đứng, lõi sáng lên
SCENES = [(n, F(a), F(b), v) for n, a, b, v in _S]
CUTS, AT, t = [], {}, 0.0
for name, s0, s1, sp in SCENES:
    AT[name] = round(t, 4); CUTS.append((round(t, 4), (s0, s1), sp)); t += (s1 - s0) / sp
SHOTS = [(s0, s1) for _, s0, s1, _ in SCENES]
END = round(t, 3)
TAIL = 0.9


def at_src(s):
    """giây trên video gốc → giây trên video ra (đặt chữ đúng khoảnh khắc)."""
    for name, s0, s1, sp in SCENES:
        if s < s1 - 1e-3: return round(AT[name] + max(0.0, s - s0) / sp, 3)
    return END
