"""RayquazaMG #6: 'Hoopa Unbound vs every legendary' — Hoopa Unbound chặn cầu lửa, quật ngã từng huyền thoại (con thép xám,
Lugia, Primal Kyogre), tung vòng năng lượng tím; drop: luồng tím mạnh nhất → bị phong ấn bằng ánh sáng xanh → còn lại
Hoopa tí hon bên Meray (Pokémon the Movie: Hoopa and the Clash of Ages, 2015).
Video gốc 960x1920, 30 khung/giây: hình thật y 558–1364; chữ "InShOt" và nút Subscribe nằm ngoài dải hình → CROP bỏ hết.
Phim cắt rất nhanh (nhiều cảnh 0,1–0,3 s): mỗi ô nhịp dùng một đoạn nguồn liền mạch chạy đúng tốc độ thật, điểm nối của mình
rơi đúng phách/nhấn nghịch; các cú cắt nhanh bên trong đoạn là của phim gốc. Đoạn meme đầu lâu đen trắng (29,0–29,9 và
31,1–32,5 s) là chỉnh sửa của kênh đăng gốc, không phải cảnh phim → không dùng.
Nhạc giống video #5: 93,3 BPM (phách 0,643 s, phách 0 ở 0,215 s), bass vào phách 14, lặng 43–45, DROP phách 46.
MUSIC_OFFSET = phách 18 (đầu ô nhịp, cú nhấn mạnh) → drop rơi vào phách 28 của video (18,0 s) = luồng tím mạnh nhất;
dùng hết các cảnh đánh nhau (nguồn 0–24,3 s) + Hoopa tí hon (24,3–29 s) + bay cùng Meray (29,9–31,1 s)."""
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
MUSIC_OFFSET = round(M0 + 18 * P, 3)
beat = lambda k: round(k * P, 3) if k else 0.0
SHOTS = [(0.0, 32.5)]


def _rt(k0, k1, s0):                 # cảnh chạy tốc độ thật: nguồn dài đúng bằng ô (k0 → k1 phách)
    return (k0, (s0, round(s0 + (k1 - k0) * P, 3)))


def _x2(k0, k1, s0):                 # quay chậm đúng 2 lần: nguồn dài nửa ô
    return (k0, (s0, round(s0 + (k1 - k0) * P / 2, 4)))


SEQ = [_rt(0, 1, 0.00),              # huyền thoại thứ nhất phun lửa giữa vách đá
       _rt(1, 3, 0.80),              # quả cầu lửa lao tới → Hoopa mở vòng chặn đứng
       (3, (2.23, 2.53)),            # cận mặt Hoopa Unbound (kéo 1,07 lần)
       (3.5, (2.53, 3.13)),          # (nhấn nghịch) Hoopa tạo vòng tím (kéo 1,07 lần)
       _rt(4.5, 6, 3.13),            # (nhấn) vòng tím cuộn tới
       (6, (4.17, 5.13)),            # trúng đòn → huyền thoại thứ nhất đổ gục
       _rt(7.5, 8, 5.13),            # (nhấn nghịch) Hoopa cười lớn
       _rt(8, 10, 5.53),             # con thép xám vồ tới, Hoopa né
       _rt(10, 11.5, 7.16),          # lia nhanh → Hoopa gầm → con thép xám chới với
       _rt(11.5, 12.5, 8.15),        # (nhấn nghịch) Lugia trúng vòng tím giữa thành phố đêm
       _rt(12.5, 15, 8.86),          # Lugia rơi xuống trong khói
       _rt(15, 15.5, 10.82),         # Hoopa giữa trời, vòng chặn lửa
       _rt(15.5, 16, 11.17),         # (nhấn nghịch) Primal Kyogre toé điện
       _rt(16, 20, 11.57),           # Primal Kyogre trúng nổ → dựng sóng thần
       (20, (14.27, 15.37)),         # vòng tím đánh trả (tới nhấn 1.75; kéo 1,02 lần)
       (21.75, (16.33, 18.33)),      # luồng năng lượng tím khổng lồ (kéo 1,05 lần)
       _x2(25, 25.75, 15.38),        # ĐOẠN LẶNG (chậm 2 lần): quả cầu xanh giữa các vòng
       _x2(25.75, 26.5, 15.65),      # Hoopa trong bóng tối, ấn tròn phát sáng
       _x2(26.5, 27, 18.36),         # quả cầu xanh
       _x2(27, 27.5, 18.59),         # ấn tròn
       _x2(27.5, 28, 7.33),          # Hoopa gầm
       (28, (19.03, 20.93)),         # DROP: luồng tím mạnh nhất (kéo 1,02 lần)
       _rt(31, 33, 20.96),           # bóng tối, vòng vàng dưới chân
       _rt(33, 33.5, 22.33),         # (nhấn nghịch) ánh sáng xanh bừng lên
       (33.5, (22.67, 24.27)),       # ánh sáng xanh phong ấn
       _rt(36, 40, 24.30),           # Hoopa tí hon bên Meray
       (40, (27.07, 28.99)),         # cận mặt Hoopa tí hon vênh váo
       (43, (30.10, 30.8215))]       # Hoopa bay quanh Meray, kết (chậm đúng 2 lần, cả đoạn mờ cuối)
CUTS = [(beat(k), sh) for k, sh in SEQ]
END = beat(44)
TAIL = 0.8
