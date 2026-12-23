"""RayquazaMG #18 (#17 phần 2) — Gyarados vs Lapras: nối tiếp cảnh Magikarp tiến hoá. Fan animation.
Nguồn 720x900 dọc, 30 khung/giây (nhịp vẽ thật ~24 hình/giây), 53,9 s. Giữ trọn phim.
Đoạn dạo/lượn/tảng băng đứng yên tua 1,08–1,2; cú trồi lên, đập, đóng băng, phá băng và cú bắn cuối chậm 0,88–0,95."""
CHANNEL = "RayquazaMG"
CHANNEL_Y = 1800
ZOOM_CY = 960
FLIP = False
SRC_FPS = 30
WM_BOX = None
CROP = (0, 0, 720, 900)
TEXT_SEGMENTS = []
TEXT_BAND = (0, 1)
SMART_FILL = False
MUSIC_OFFSET = 0.0
NO_STRETCH = True

F = lambda n: n / 30.0                      # ranh cảnh đặt đúng khung cắt
# (tên, khung_đầu, khung_cuối, tốc_độ)
_S = [("dome", 0, 48, 1.10),                # mặt hồ phồng lên
      ("rise", 48, 95, 0.90),               # Gyarados trồi lên (trắng đen 1.6)
      ("roar", 95, 170, 1.05),              # gầm; Lapras ngước nhìn
      ("wave", 170, 236, 1.00),             # quật đuôi, sóng hất Lapras 6.7
      ("toss", 236, 279, 1.00),             # Lapras bay, Gyarados lao xuống nước
      ("circle", 279, 319, 1.08),           # lượn quanh Lapras dưới nước
      ("pump", 319, 399, 1.00),             # Lapras phun nước sát mặt; Gyarados bơi xuyên qua
      ("tail", 399, 438, 0.92),             # quật đuôi xuống đáy 13.6
      ("spin", 438, 478, 1.00),             # cuộn thành xoáy nước
      ("launch", 478, 556, 1.00),           # trắng đen 15.93; cột nước phóng Lapras lên; Lapras đóng băng cột nước 17.5
      ("shatter", 556, 597, 0.95),          # phá băng
      ("slide", 597, 678, 1.00),            # Lapras trượt băng, bị quấn và dìm 21.2
      ("whirl", 678, 718, 1.12),            # bóng Gyarados lượn vòng
      ("dance", 718, 799, 0.97),            # Dragon Dance, quấn lấy Lapras
      ("bergs", 799, 839, 0.95),            # tông Lapras xuyên các tảng băng
      ("turn", 839, 877, 1.08),             # vòng lại
      ("wall", 877, 928, 1.10),             # tia băng dựng tường băng 30.2
      ("smash", 928, 1025, 1.00),           # phá tường băng, áp sát mặt
      ("cold", 1025, 1069, 0.88),           # trắng đen 34.17; Gyarados hoá băng
      ("freeze", 1069, 1130, 1.05),         # đông cứng
      ("berg", 1130, 1218, 1.20),           # tảng băng đứng yên; Lapras tưởng thắng
      ("eye", 1218, 1291, 1.05),            # mở mắt 41.2
      ("burst", 1291, 1368, 0.95),          # phá tảng băng, gầm
      ("blast", 1368, 1397, 1.00),          # Lapras phun nước trúng mặt
      ("dive", 1397, 1478, 1.00),           # ngã, lặn vòng dưới băng, húc từ dưới lên 48.6
      ("tired", 1478, 1541, 1.05),          # cả hai lảo đảo; nạp đòn cuối 50.5
      ("clash", 1541, 1592, 0.88),          # băng đấu lửa, nổ
      ("end", 1592, 1617, 0.88)]            # Lapras gục; Gyarados gầm rồi gục theo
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
