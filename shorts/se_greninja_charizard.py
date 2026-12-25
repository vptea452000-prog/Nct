"""RayquazaMG #21 — Ash-Greninja vs Mega Charizard X (tái đấu Kalos). Fan animation.
Nguồn 720x900 dọc (file gốc lưu xoay ngang) → src_raw.mp4 đã xoay thẳng, 30 khung/giây (nhịp vẽ thật ~23 hình/giây), 46,8 s. Giữ trọn phim.
Đoạn chạy vòng, rơi, sóng tan tua 1,05–1,12; đối đòn, Thunder Punch, phi tiêu cam khổng lồ, va chạm cuối chậm 0,8–0,95."""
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
_S = [("water", 0, 50, 1.00),               # lướt trên nước, lửa xanh dội xuống
      ("run", 50, 89, 1.00),                # chạy trước lửa
      ("shuriken", 89, 125, 0.95),          # Water Shuriken, cột đá bị chém đổ 3.8
      ("pillars", 125, 208, 1.03),          # bám cột đá, Charizard chém nát phi tiêu 5.9–6.9
      ("blades", 208, 253, 0.92),           # kiếm nước đấu Dragon Claw 7.3 / 7.7
      ("circle", 253, 298, 1.05),           # chạy vòng quanh, phân thân 9.65
      ("torch", 298, 343, 1.00),            # xoay lửa đốt hết
      ("chin", 343, 381, 0.92),             # lao từ dưới lên đánh vào cằm
      ("breath", 381, 425, 1.00),           # hít sâu, phun lửa 13.35
      ("through", 425, 466, 0.98),          # chạy xuyên lửa
      ("clash", 466, 511, 0.93),            # kiếm chạm vuốt (trắng đen), mặt nước bật tung
      ("step", 511, 549, 0.97),             # giẫm lên Charizard, đạp vào thác
      ("falls", 549, 594, 1.03),            # nhảy trên đá trước thác
      ("bridges", 594, 639, 1.08),          # gãy cả dãy cầu đá
      ("fist", 639, 677, 0.95),             # nạp sét, khiên nước xoay
      ("punch", 677, 722, 0.92),            # Thunder Punch (trắng đen), biển dội lên
      ("trade", 722, 760, 0.95),            # đổi đòn
      ("sky", 760, 804, 1.05),              # đuổi nhau trên mây, lửa 26.45
      ("dodge", 804, 836, 0.97),
      ("light", 836, 868, 1.08),            # nắng rọi, rơi xuống đảo
      ("dive", 868, 897, 1.00),
      ("burn", 897, 918, 0.85),             # Blast Burn (trắng đen) → dung nham
      ("lava", 918, 1029, 1.03),            # né cột lửa, dựng sóng lớn 33.1
      ("team", 1029, 1074, 0.98),           # sương mù → Double Team
      ("gotcha", 1074, 1150, 0.95),         # chém trúng, xuyên cột đá, Charizard vọt lên khỏi nước
      ("ash", 1150, 1201, 0.95),            # phi tiêu khổng lồ hoá cam 39.3
      ("throw", 1201, 1232, 0.97),
      ("answer", 1232, 1262, 0.97),         # Charizard đáp trả
      ("meet", 1262, 1277, 0.80),
      ("now", 1277, 1323, 0.88),            # va chạm (trắng đen đỏ), cầu lửa nổ
      ("land", 1323, 1362, 0.92),           # Greninja đáp xuống rồi khuỵu
      ("roar", 1362, 1405, 0.93)]           # Charizard bước ra, gầm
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
