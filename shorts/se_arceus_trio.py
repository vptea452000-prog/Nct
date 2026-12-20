"""RayquazaMG #11 — Arceus vs bộ ba sáng thế (Dialga, Palkia, Giratina).
Video gốc 720x900 dọc (4:5; file lưu 900x720 + cờ xoay -90°, OpenCV tự xoay), 30 khung/giây, 61,5 s, câm, cắt cảnh rất dồn dập.
Yêu cầu chủ kênh: bản dựng KHÔNG dài quá 1 phút → bỏ đoạn khiên đứng yên lặp 37,3–38,9 s, cảnh hành động tua 1,1–1,15.
Mỗi phân cảnh một khung máy + tốc độ lệch nhẹ, ranh giới cảnh đặt đúng chỗ phim gốc chuyển cảnh."""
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

# (nguồn_đầu, nguồn_cuối, tốc_độ, khung máy)
SCENES = [(0.05, 2.37, 1.00, "wide"),     # A Arceus đối mặt bộ ba
          (2.37, 4.30, 1.00, "medium"),   # B bộ ba tụ sức
          (4.30, 6.67, 1.10, "wide"),     # C Giratina bay lên, Palkia trong lục giác
          (6.67, 9.33, 1.00, "wide"),     # D mắt Arceus, đổi phiến đá (hệ)
          (9.33, 12.10, 0.90, "wide"),    # E JUDGMENT từ trời (đẹp → chậm)
          (12.10, 13.67, 1.10, "medium"), # F Giratina trúng đòn
          (13.67, 15.97, 1.00, "wide"),   # G Dialga gầm
          (15.97, 18.83, 1.15, "wide"),   # H Palkia lao vào, 3 đấu 1
          (18.83, 21.43, 1.00, "wide"),   # I cổng bóng tối Giratina, nổ vàng
          (21.43, 24.33, 1.10, "wide"),   # J Roar of Time + Spacial Rend
          (24.33, 27.73, 1.00, "medium"), # K Giratina, mặt Arceus, Palkia/Giratina cận
          (27.73, 30.73, 1.00, "wide"),   # L Arceus bay lên giữa ánh vàng
          (30.73, 34.37, 1.10, "wide"),   # M Dialga nạp sức, khối không gian
          (34.37, 37.33, 1.10, "wide"),   # N mặt đất vỡ, mắt Arceus, nhát chém tím
          (38.90, 41.70, 1.10, "wide"),   # O khiên Arceus bị chém vỡ (bỏ 37,3–38,9 đứng yên lặp)
          (41.70, 46.03, 1.10, "medium"), # P cả ba cùng tấn công
          (46.03, 49.40, 1.10, "wide"),   # Q combo bộ ba
          (49.40, 52.60, 1.00, "wide"),   # R trận đấu lên mây
          (52.60, 56.23, 1.00, "wide"),   # S tổng tấn công
          (56.23, 59.03, 0.90, "wide"),   # T Arceus rực như mặt trời, va chạm cuối
          (59.03, 61.50, 0.95, "wide")]   # U Judgment cuối, nổ vàng, đấu trường đổ nát
CUTS, t = [], 0.0
for s0, s1, sp, _ in SCENES:
    CUTS.append((round(t, 4), (s0, s1), sp)); t += (s1 - s0) / sp
SHOTS = [(s0, s1) for s0, s1, _, _ in SCENES]
END = round(t, 3)
TAIL = 0.6
