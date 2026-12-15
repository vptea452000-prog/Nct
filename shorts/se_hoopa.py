"""RayquazaMG #6 (bản 2: ÍT CẮT + QUAY CHẬM MƯỢT) — 'Hoopa Unbound vs every legendary' (Pokémon the Movie: Hoopa and
the Clash of Ages, 2015). Video gốc 960x1920, 30 khung/giây: hình thật y 558–1364 → CROP bỏ chữ InShOt / nút Subscribe.
Bản 1 cắt theo nhịp nhanh của phim gốc (cảnh 0,1–0,3 s) → người xem thấy rối, khó hiểu. Bản 2: MỖI Ô NHỊP (4 phách ≈ 2,6 s)
MỘT CẢNH, lấy một đoạn phim liền mạch và QUAY CHẬM 2–4 lần; smooth_fps --maxg 12 vẽ thêm khung cho chuyển động chậm mà mượt.
Đoạn meme đầu lâu đen trắng (29,0–29,9 và 31,1–32,5 s) là chỉnh sửa của kênh đăng gốc → không dùng.
Nhạc giống video #5: 93,3 BPM (phách 0,643 s, phách 0 ở 0,215 s), nghỉ ngắn phách 12–13, bass vào phách 14, lặng 43–45,
DROP phách 46, bass dứt phách 80. MUSIC_OFFSET = phách 6 → bass vào ở phách 8 của video (vòng tím của Hoopa), drop ở phách 40
(25,7 s) = vòng tím đập vào sóng thần, kết ở phách 74 (bass dứt) + 0,8 s mờ dần ≈ 48,4 s."""
CHANNEL = "RayquazaMG"
CHANNEL_Y = 1800
ZOOM_CY = 960
FLIP = False
SRC_FPS = 30
WM_BOX = None
CROP = (0, 558, 960, 1364)
TEXT_SEGMENTS = []
TEXT_BAND = (0, 1)
SMART_FILL = False
P = 0.643
M0 = 0.215
MUSIC_OFFSET = round(M0 + 6 * P, 3)
beat = lambda k: round(k * P, 3) if k else 0.0
SHOTS = [(0.0, 32.5)]


def _sl(k0, k1, s0, s1):             # một cảnh liền mạch nguồn s0–s1 kéo đủ ô k0 → k1 phách (quay chậm 2–4 lần)
    return (k0, (s0, s1))


SEQ = [_sl(0, 4, 0.13, 0.77),        # Dragonite trên vách đá há miệng phun lửa (chậm 4 lần)
       _sl(4, 8, 1.17, 2.23),        # quả cầu lửa đập vào vòng chắn của Hoopa (nghỉ nhạc phách 6–7)
       _sl(8, 12, 2.53, 3.13),       # BASS VÀO: Hoopa giơ tay tạo vòng tím
       _sl(12, 16, 3.13, 4.17),      # vòng tím cuộn tới, nổ sáng
       _sl(16, 20, 4.37, 5.10),      # Dragonite đổ gục giữa bụi cát
       _sl(20, 24, 5.13, 5.80),      # Hoopa cười lớn → khổng lồ xám hiện sau lưng
       _sl(24, 28, 6.40, 7.13),      # bàn tay khổng lồ vồ tới, Hoopa né
       _sl(28, 32, 8.20, 9.03),      # Lugia trúng vòng tím giữa thành phố đêm
       _sl(32, 36, 10.63, 11.33),    # Hoopa giữa trời chặn cầu lửa → Primal Kyogre toé điện
       _sl(36, 40, 13.00, 14.27),    # ĐOẠN LẶNG: Primal Kyogre gầm, dựng sóng thần
       _sl(40, 44, 14.27, 15.33),    # DROP: vòng tím đập vào sóng thần
       _sl(44, 48, 16.40, 17.63),    # luồng năng lượng tím khổng lồ
       _sl(48, 52, 19.10, 20.40),    # luồng tím mạnh nhất
       _sl(52, 56, 21.83, 22.67),    # vòng vàng dưới chân → ánh sáng xanh bừng lên
       _sl(56, 60, 22.67, 23.95),    # ánh sáng xanh phong ấn
       _sl(60, 64, 25.75, 27.03),    # Hoopa tí hon bên Meray, tay Meray phát sáng
       _sl(64, 68, 27.07, 28.35),    # cận mặt Hoopa tí hon mở mắt vênh váo
       _sl(68, 74, 29.93, 31.10)]    # Hoopa bay quanh Meray, kết (chậm 4 lần, cả đoạn mờ cuối)
CUTS = [(beat(k), sh) for k, sh in SEQ]
END = beat(74)
TAIL = 0.8
