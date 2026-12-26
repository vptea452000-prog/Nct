"""RayquazaMG #10 — Greninja vs Blastoise giữa cơn bão (hoạt hình Pokémon, chủ kênh gửi file gốc).
Video gốc 720x900 dọc (4:5; file lưu 900x720 + cờ xoay -90°, OpenCV tự xoay), 60 khung/giây, 31,7 s, câm, không có chữ/logo trong hình → CROP lấy cả khung.
Giữ gần như trọn trận (chỉ bỏ 0,3 s cuối đứng yên). Chủ kênh tự ghép nhạc → xuất video câm.
Mỗi phân cảnh một khung máy (wide/close/medium) + tốc độ lệch nhẹ (0.85–1.2), cắt đúng chỗ phim gốc chuyển cảnh."""
CHANNEL = "RayquazaMG"
CHANNEL_Y = 1800
ZOOM_CY = 960
FLIP = False
SRC_FPS = 60
WM_BOX = None
CROP = (0, 0, 720, 900)
TEXT_SEGMENTS = []
TEXT_BAND = (0, 1)
SMART_FILL = False
MUSIC_OFFSET = 0.0
NO_STRETCH = True

# (nguồn_đầu, nguồn_cuối, tốc_độ, khung máy)
SCENES = [(0.00, 2.10, 1.00, "wide"),     # A huấn luyện viên ra lệnh, Greninja lặn xuống nước
          (2.10, 4.40, 1.00, "medium"),   # B Blastoise trồi lên, Hydro Pump
          (4.40, 6.70, 1.10, "wide"),     # C Greninja né, Water Shuriken, áp sát
          (6.70, 8.30, 1.00, "wide"),     # D va chạm (chớp trắng), Blastoise phun nước đáp trả
          (8.30, 10.20, 0.90, "wide"),    # E Double Team trên cầu đá, mưa phi tiêu
          (10.20, 12.70, 0.90, "medium"), # F Blastoise cận mặt, thụt vào mai xoay tròn
          (12.70, 15.00, 1.15, "wide"),   # G sóng lớn, Greninja bật lên
          (15.00, 17.20, 1.00, "medium"), # H đối đầu tay đôi
          (17.20, 20.00, 1.00, "wide"),   # I Blastoise phóng lên trời, bị ném vào cột đá
          (20.00, 22.60, 1.00, "wide"),   # J chớp trắng, Blastoise đứng dậy, nạp pháo
          (22.60, 24.70, 0.90, "medium"), # K mắt Greninja, đòn băng trúng nhau
          (24.70, 27.50, 1.00, "wide"),   # L Greninja tụ phi tiêu, pháo nạp năng lượng
          (27.50, 31.40, 1.00, "wide")]   # M đòn quyết định, Blastoise gục giữa phi tiêu khổng lồ
CUTS, t = [], 0.0
for s0, s1, sp, _ in SCENES:
    CUTS.append((round(t, 4), (s0, s1), sp)); t += (s1 - s0) / sp
SHOTS = [(s0, s1) for s0, s1, _, _ in SCENES]
END = round(t, 3)
TAIL = 0.6
