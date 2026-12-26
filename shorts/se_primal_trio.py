"""RayquazaMG #22 — Groudon vs Kyogre vs Rayquaza (kết: hóa Primal + Mega). Fan animation.
Nguồn 720x900 dọc (file gốc lưu xoay ngang) → src_raw.mp4 đã xoay thẳng, 30 khung/giây (nhịp vẽ thật ~18 hình/giây), 49,1 s.
Bỏ 0,8 s đầu (phố đứng yên). Mây trống và cảnh ba con xuất phát từ xa tua 1,2; các cú va chạm và Mega chậm 0,8–0,95.
Khung cuối (mắt Rayquaza) nguồn chỉ có 1 khung → ffmpeg -vf tpad=stop_mode=clone:stop=12 khi tạo src_raw.mp4 để giữ làm khung kết."""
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
_S = [("stomp", 24, 95, 1.00),              # phố yên, bàn chân Groudon giẫm xuống 1.4
      ("groudon", 95, 159, 1.00),           # Groudon đứng giữa thành phố
      ("face", 159, 205, 1.05),             # mặt Groudon → vịnh có bóng đen
      ("shadow", 205, 243, 1.00),           # Kyogre lặn rồi lao lên
      ("breach", 243, 275, 0.95),           # phá nước
      ("crack", 275, 304, 0.95),            # Groudon giẫm nứt đất 9.8
      ("surf", 304, 331, 1.00),             # Kyogre gọi sóng
      ("stare", 331, 363, 1.00),
      ("swing", 363, 378, 0.90),
      ("boom", 378, 393, 0.80),             # va chạm 12.6 (trắng đen)
      ("ring", 393, 435, 1.05),             # sóng nổ nhìn từ trên cao
      ("clouds", 435, 466, 1.20),           # mây trống
      ("descend", 466, 503, 1.00),          # hai mắt sáng, Rayquaza cuộn mây
      ("roar", 503, 525, 0.90),
      ("meteor", 525, 559, 0.95),
      ("ascent", 559, 593, 0.88),           # Dragon Ascent 18.63 (trắng đen)
      ("wrap", 593, 647, 1.00),             # đập, quấn Groudon
      ("peel", 647, 694, 1.03),
      ("rope", 694, 743, 0.97),             # túm Rayquaza; Kyogre Origin Pulse 24.2
      ("pulse", 743, 774, 0.95),
      ("blades", 774, 836, 1.00),           # cột đá nham thạch, Rayquaza luồn qua
      ("hydro", 836, 883, 0.93),            # Hydro Pump 28.2, kéo Kyogre xuống
      ("under", 883, 940, 1.10),            # dưới biển
      ("lava", 940, 983, 0.97),             # Groudon trồi lên trong nham thạch
      ("smack", 983, 1064, 0.97),           # Dragon Ascent 33.5 / 33.9, Origin Pulse 34.4
      ("volcano", 1064, 1101, 0.97),
      ("three", 1101, 1179, 1.20),          # ba con lao vào nhau từ xa
      ("meet", 1179, 1190, 0.80),
      ("bang", 1190, 1221, 0.82),           # va chạm ba bên 39.7
      ("orbs", 1221, 1257, 1.00),           # ba quả cầu năng lượng
      ("primalg", 1257, 1334, 1.00),        # Primal Groudon
      ("primalk", 1334, 1413, 1.00),        # Primal Kyogre
      ("mega", 1413, 1453, 0.85),           # Mega Rayquaza trên Trái Đất
      ("eyes", 1453, 1472, 0.85),
      ("last", 1472, 1484, 0.90)]           # mắt Rayquaza, khung kết (nhân 12 khung bằng tpad khi tạo src_raw)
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
