"""RayquazaMG #6 (bản 3: TỐC ĐỘ THẬT + ÍT CẮT) — 'Hoopa Unbound vs every legendary' (Pokémon the Movie: Hoopa and the
Clash of Ages, 2015). Video gốc 960x1920, 30 khung/giây: hình thật y 558–1364 → CROP bỏ chữ InShOt / nút Subscribe.
Bản 1: cắt mỗi ½–2 phách → rối. Bản 2: quay chậm + vẽ thêm khung → chủ kênh chê "siêu tệ". Bản 3: mọi cảnh ĐÚNG TỐC ĐỘ THẬT
(NO_STRETCH), KHÔNG vẽ thêm khung; phim chạy liền từng mạch dài, mình chỉ cắt 6 lần (bỏ đoạn quét/gầm 7,07–8,2 s,
đoạn chớp tối 15,3–16,3 s, đoạn chớp nhanh 17,6–19,1 s; meme đầu lâu 29,0–29,9 và 31,1–32,5 s của kênh đăng gốc).
Nhạc giống video #5: 93,3 BPM (phách 0,643 s, phách 0 ở 0,215 s), lặng 43–45, DROP phách 46.
MUSIC_OFFSET = phách 22 (đầu ô nhịp) → drop ở phách 24 của video (15,43 s) = luồng tím mạnh nhất; kết phách 40 + 0,8 s."""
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
MUSIC_OFFSET = round(M0 + 22 * P, 3)
NO_STRETCH = True                    # không bao giờ kéo chậm: nguồn ngắn hơn ô thì giữ khung cuối (chỉ dùng ở đoạn mờ kết)
beat = lambda k: round(k * P, 3) if k else 0.0
SHOTS = [(0.0, 32.5)]


def _go(k0, s0):                     # phim chạy liền đúng tốc độ thật từ giây s0 cho tới điểm cắt kế tiếp
    return (k0, (s0, s0 + 30))


SEQ = [_go(0, 0.00),                 # Dragonite phun lửa → cầu lửa → Hoopa mở vòng chặn → tạo vòng tím → nổ → Dragonite
                                     #   gục → Hoopa cười → khổng lồ xám vồ, Hoopa né (nguồn 0–7,07)
       _go(11, 8.20),                # Lugia trúng vòng tím, rơi trong khói → Hoopa giữa trời chặn lửa → Primal Kyogre trúng nổ
                                     #   → dựng sóng thần → vòng tím đập vào sóng (nguồn 8,20–15,27)
       _go(22, 16.33),               # ĐOẠN LẶNG: luồng năng lượng tím khổng lồ
       _go(24, 19.10),               # DROP: luồng tím mạnh nhất → bóng tối, vòng vàng dưới chân → ánh sáng xanh phong ấn
       _go(32, 24.30),               # Hoopa tí hon bên Meray, tay Meray phát sáng
       _go(36, 29.95),               # Hoopa bay quanh Meray
       (37.75, (27.07, 29.00))]      # (nhấn 1.75) cận mặt Hoopa tí hon mở mắt vênh váo, giữ khung cuối trong đoạn mờ kết
CUTS = [(beat(k), sh) for k, sh in SEQ]
END = beat(40)
TAIL = 0.8
