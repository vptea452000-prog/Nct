"""RayquazaMG #13 — Mega Gardevoir vs Mega Gengar (bản shiny trắng), fan animation.
Video gốc 696x872 dọc (4:5; file lưu 872x696 + cờ xoay -90°, OpenCV tự xoay), 30 khung/giây, 93,8 s.
Rút còn dưới 1 phút: bỏ cánh hoa mở màn, đoạn cầu bóng tối đứng yên, mưa rơi chờ, vòng tròn trong mưa, hố núi đứng yên,
phần giữa giấc mơ (cây nghiêng, bay xuyên cảnh). Cảnh nối tua 1,1–1,2; đòn chính giữ 1,0. Ranh giới đặt đúng chỗ phim gốc chuyển cảnh.
Sau khi dựng: nội suy 60 khung/giây (chuẩn từ #11)."""
CHANNEL = "RayquazaMG"
CHANNEL_Y = 1800
ZOOM_CY = 960
FLIP = False
SRC_FPS = 30
WM_BOX = None
CROP = (0, 0, 696, 872)
TEXT_SEGMENTS = []
TEXT_BAND = (0, 1)
SMART_FILL = False
MUSIC_OFFSET = 0.0
NO_STRETCH = True

# (tên, nguồn_đầu, nguồn_cuối, tốc_độ)
SCENES = [("lake", 0.60, 2.47, 1.00),      # Gardevoir trên hồ hoa anh đào
          ("gengar", 3.07, 5.30, 1.10),    # Gengar hiện ra, tụ Shadow Ball
          ("throw", 6.40, 7.00, 1.10),
          ("deflect", 7.00, 8.17, 1.00),   # Gardevoir gạt đòn
          ("mount", 8.17, 10.50, 1.20),    # tia bóng tối khoét thủng ba ngọn núi
          ("wave", 11.30, 14.63, 1.15),    # Gengar lao ra từ sóng, đánh dồn
          ("wave2", 14.63, 15.60, 1.10),
          ("grab", 15.60, 17.33, 1.10),    # khoá Gengar bằng Psychic
          ("sea", 18.60, 20.53, 1.20),     # rẽ biển
          ("rocks", 20.90, 22.47, 1.20),   # nhấc cả đảo đá
          ("crush", 22.47, 24.10, 1.00),   # ép nát
          ("boom", 25.30, 26.17, 1.00),    # cột nước hình nấm
          ("grin", 28.57, 31.20, 1.15),    # nụ cười dưới hồ, trời tối
          ("giant", 32.00, 33.70, 1.20),   # Gengar khổng lồ sau núi
          ("hold", 33.70, 36.07, 1.15),    # Gardevoir đỡ
          ("close", 41.40, 44.27, 1.20),   # cận chiến, phản đòn
          ("hurl", 44.27, 45.75, 1.20),    # văng xuyên núi
          ("cave", 48.53, 50.87, 1.20),    # phục kích trong hang
          ("hypno", 50.87, 52.50, 1.10),   # HYPNOSIS
          ("dream", 53.20, 54.30, 1.20),   # giấc mơ
          ("mirror", 54.60, 55.60, 1.15),  # bóng phản chiếu hoá Gengar
          ("eater", 58.30, 59.20, 1.10),   # DREAM EATER
          ("awake", 61.43, 62.87, 1.10),   # nhận ra, mắt sáng
          ("sky", 65.10, 66.73, 1.15),     # tụ sức trên mây
          ("beam", 66.73, 68.60, 1.10),    # cột sáng giáng xuống
          ("shatter", 68.80, 69.87, 1.00), # giấc mơ vỡ tan
          ("rise", 70.30, 71.40, 1.15),    # Gengar chui lên
          ("brawl", 71.40, 74.70, 1.15),   # đánh nhanh trong hẻm núi
          ("moon", 75.60, 77.30, 1.10),    # gọi trăng
          ("charge", 77.40, 79.50, 1.20),  # tụ MOONBLAST
          ("dark", 79.87, 82.30, 1.20),    # Gengar tụ cầu bóng tối
          ("clash", 82.50, 85.30, 1.10),   # hai quả cầu gặp nhau
          ("clash2", 85.30, 87.13, 1.00),
          ("blast", 87.13, 87.93, 1.00),   # nổ
          ("last", 87.93, 90.57, 1.15),    # Gengar áp sát, bị nhốt trong tinh thể
          ("final", 90.57, 91.57, 1.00),   # đòn kết
          ("down", 91.90, 92.83, 1.00),    # Gengar gục
          ("win", 92.83, 93.73, 1.00)]     # Gardevoir đáp xuống, cánh hoa
CUTS, AT, t = [], {}, 0.0
for name, s0, s1, sp in SCENES:
    AT[name] = round(t, 4); CUTS.append((round(t, 4), (s0, s1), sp)); t += (s1 - s0) / sp
SHOTS = [(s0, s1) for _, s0, s1, _ in SCENES]
END = round(t, 3)
TAIL = 0.6
