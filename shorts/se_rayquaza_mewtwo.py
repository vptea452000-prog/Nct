"""RayquazaMG #20 — Mega Rayquaza đen (shiny) vs Mewtwo. Fan animation.
Nguồn 720x900 dọc (file gốc lưu xoay ngang) → src_raw.mp4 đã xoay thẳng, 30 khung/giây (nhịp vẽ thật ~23 hình/giây), 41,6 s. Giữ trọn phim, kết ở khung trắng đen lúc va chạm.
Đoạn bay lên cao, bão xoáy tua 1,06–1,15; cú đấm, ánh mắt, phản đòn thiên thạch, bung cánh, va chạm chậm 0,85–0,95."""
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
_S = [("punch", 0, 16, 0.85),               # Mewtwo đấm vỡ sóng tím
      ("rush", 16, 79, 1.02),               # Rayquaza văng qua núi, Mewtwo lao theo
      ("tail", 79, 114, 0.95),              # đuôi quét tới
      ("eye", 114, 161, 1.00),              # mắt Mewtwo sau luồng sáng xanh
      ("barrier", 161, 170, 0.80),          # dựng khiên, chớp trắng đen 5.5
      ("rockwall", 170, 206, 0.98),         # bị thổi bay xuyên vách đá
      ("redeyes", 206, 253, 1.00),          # mắt đỏ, nhấc cả núi
      ("throw", 253, 308, 1.03),            # ném núi vào Rayquaza
      ("crush", 308, 329, 0.95),            # đá ép chặt lại
      ("glow", 329, 350, 0.95),
      ("free", 350, 372, 0.97),             # phá đá bay lên
      ("storm", 372, 421, 1.15),            # bão xoáy, sét
      ("ghost", 421, 484, 0.92),            # hoá rồng lửa xanh 14.6, đánh trúng 15.7
      ("gone", 484, 518, 1.00),             # Mewtwo dịch chuyển mất
      ("combo", 518, 588, 0.93),            # đánh bên 17.3, trên 18.0, dưới 18.7
      ("launch", 588, 612, 0.90),           # hất xuyên mây
      ("sun", 612, 656, 1.00),              # bầu trời xanh trên mây
      ("beam", 656, 708, 0.98),             # tia lửa quét
      ("space", 708, 771, 1.08),            # bay lên vũ trụ, nạp cầu năng lượng
      ("quiet", 771, 860, 1.10),            # cầu bắn lên, im lặng, mưa thiên thạch hiện ra
      ("meteor", 860, 899, 0.97),
      ("mine", 899, 947, 1.00),             # mắt Mewtwo giữ hết thiên thạch
      ("back", 947, 989, 0.93),             # ném trả
      ("hits", 989, 1029, 0.93),            # Rayquaza trúng liên tiếp, nổ 34.1
      ("smoke", 1029, 1072, 1.03),          # khói, Rayquaza lại vọt lên
      ("ring", 1072, 1117, 0.90),           # vòng lửa, bung cánh 36.8
      ("hole", 1117, 1162, 0.95),           # hố đen giữa ngực Mewtwo
      ("ascent", 1162, 1196, 0.95),         # Dragon Ascent lao xuống
      ("stare", 1196, 1235, 1.00),          # đối mắt
      ("clash", 1235, 1249, 0.75)]          # va chạm, chớp trắng đen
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
