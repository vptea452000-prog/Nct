"""PixelBeat #2: 'Altaria got cooked' — Altaria tưởng đang thắng, Greninja nghiêm túc → hoá Ash-Greninja → hạ gục Altaria.
Video gốc 720x1280, 60 khung/giây, hình thật ở y 360–918 (720x558), chữ "Greninja took it seriously" nằm ở viền đen phía trên
(CROP bỏ luôn, không phải vá). Trong hình chỉ có 2 lớp dán: "Suiii…💀" (22.28–24.13, không dùng cảnh này) và đầu lâu đội vương
miện ở cảnh kết (30.0–32.25) → vá LaMa đúng khối đó.
Nhạc 105,0 BPM (phách 0,5714 s, phách 0 ở 0,065 s), drop ở phách 16 (9,21 s), nhạc tắt dần từ phách 44–46 (25,2–26,3 s)."""
CHANNEL = "PIXELBEAT"
CHANNEL_Y = 1800
ZOOM_CY = 960
FLIP = True
PIXEL = "16bit"
PIXEL_OPTS = dict(block=3, colors=64, dither=0.0, outline=0.3, outline_mode="ink", ink_canny=False, ink_th=34, ink_frac=0.36, ink_density=1.0, sat=1.35, con=1.02, gamma=0.84)   # pixel nhẹ, màu tươi, viền tiết chế (chỉ nét mực thật, vùng nhiều chi tiết nâng ngưỡng)
SRC_FPS = 60
WM_BOX = None
CROP = (40, 364, 680, 914)                           # hình thật, cắt bớt 40 px mỗi bên cho hình to hơn
FILL = "lama"
MASK_GROW = 15
TEXT_BAND = (800, 918)
TEXT_SEGMENTS = [(30.0, 32.26, 800, 918, (298, 424))]   # đầu lâu đội vương miện dán ở cảnh kết
NOFLIP = []
SHARPEN = [(30.6, 32.26)]                          # cảnh kết tối: làm nét + CLAHE cho sáng chi tiết
# mọi điểm chuyển cảnh/chớp trong video gốc (dò tự động)
_c = [0.0, 0.617, 0.7, 0.783, 0.9, 1.65, 1.783, 1.95, 2.033, 2.717, 2.917, 3.333, 4.583, 6.45, 6.533, 6.617, 6.783, 7.983, 8.033, 8.133, 9.483,
      10.033, 10.117, 10.183, 10.233, 10.317, 10.45, 10.5, 10.583, 10.667, 10.75, 10.817, 11.0, 11.067, 11.183, 11.367, 11.483, 11.567, 11.733,
      11.9, 12.1, 12.483, 13.083, 13.667, 14.417, 14.617, 14.9, 16.15, 17.0, 17.05, 18.15, 18.533, 18.733, 20.383, 20.433, 20.7, 20.783, 20.85,
      20.95, 21.217, 21.283, 21.35, 21.7, 21.767, 22.283, 24.133, 24.517, 24.883, 25.75, 26.067, 26.167, 26.267, 26.417, 26.533, 26.583, 26.683,
      26.783, 26.95, 27.0, 27.05, 27.1, 27.35, 27.733, 27.983, 28.167, 28.25, 28.3, 28.35, 28.517, 28.717, 29.233, 29.5, 29.567, 30.05, 30.1,
      30.267, 30.533, 30.6, 31.75, 31.917, 32.25]
SHOTS = [(_c[i], _c[i + 1]) for i in range(len(_c) - 1)]
P = 0.5714; P0 = 0.065
beat = lambda k: 0.0 if k == 0 else round(P0 + P * k, 3)
# (phách bắt đầu, đoạn gốc, tên Pokémon cho bảng tên)
SEQ = [(0, (0.90, 1.65), "Altaria"),                 # Altaria giữa mây, bắn
       (2, (2.03, 3.33), None),                      # luồng tím đánh trúng, bóng Greninja bật lên
       (4, (3.33, 4.58), None),                      # khói phủ sân
       (6, (6.78, 7.98), "Altaria"),                 # Altaria trên khiên lục giác
       (8, (8.13, 9.48), "Altaria"),                 # toàn sân, Altaria phun lửa
       (10, (13.67, 14.42), None),                   # mưa lửa
       (12, (5.20, 6.45), "Greninja"),               # khói tan: Greninja vẫn đứng
       (14, (9.48, 10.03), "Greninja"),              # mưa lửa trút xuống Greninja (phách lặng trước drop)
       (16, (12.10, 13.08), None),                   # DROP: Ash & Greninja đồng điệu → luồng nước xanh bao quanh cả hai
       (18, (13.08, 13.67), None),                   # lốc nước bốc lên
       (19, (18.15, 18.53), None),                   # nước bắn tung quanh Greninja (16.15–17.0 chuyển sang nền be trơn → bỏ)
       (20, (14.90, 16.15), None),                   # lốc nước quét sân
       (22, (17.05, 18.15), None),                   # bong bóng nước + nổ
       (24, (19.20, 20.38), "Ash-Greninja"),         # lốc nước tách ra: Ash-Greninja
       (26, (20.43, 20.70), "Ash-Greninja"),         # shuriken nước chéo X
       (27, (20.96, 21.22), None),                   # mắt Ash
       (28, (21.35, 21.70), "Ash-Greninja"),         # mắt Ash-Greninja
       (29, (21.77, 22.28), "Ash-Greninja"),         # lia từ dưới lên toàn thân
       (30, (24.13, 24.88), None),                   # bạn bè trên khán đài reo hò
       (32, (24.88, 26.07), None),                   # Ash ra lệnh
       (34, (26.27, 27.10), "Ash-Greninja"),         # mắt Ash hoà vào mắt Greninja (bỏ 26.10–26.27: zoom bậc chồng hình, nhìn như giật)
       (36, (27.10, 27.98), "Ash-Greninja"),         # lao tới, bật nhảy, tốc độ
       (38, (28.00, 28.50), None),                   # chém trúng Altaria (giãn 2 phách: các khung va chạm không thành chớp)
       (40, (28.72, 29.23), None),                   # đối thủ sững sờ
       (42, (29.23, 30.05), "Altaria"),              # mây tan: Altaria nằm gục
       (44, (30.62, 31.72), None)]                   # kết: Ash-Greninja + Ash (dừng trước chỗ bản gốc nháy tối ở 31.75)
# dồn cắt Ash ↔ Greninja 10.03–12.10 bỏ: mỗi mảnh chỉ 1–3 khung ra → nhìn như chớp
CUTS = [(beat(k), sh) for k, sh, _ in SEQ]
END = beat(48)
TAIL = 0.8
YEL = (255, 214, 74); CYAN = (120, 235, 255); RED = (255, 92, 92)

TEXT = [{"from": 0.0, "to": beat(16), "top": 190, "items": [
            {"text": "Altaria thought it had this", "size": 52, "font": "xb", "emoji": "😏", "stroke": 5}]},
        {"from": beat(16), "to": beat(44), "top": 190, "items": [
            {"text": "…until Greninja got serious", "size": 52, "font": "xb", "emoji": "🥶", "stroke": 5}]},
        {"from": beat(44), "to": None, "top": 190, "items": [
            {"text": "Altaria got", "size": 56, "font": "xb", "stroke": 5, "gap": 4},
            {"text": "COOKED", "size": 84, "font": "xb", "color": RED, "emoji": "💀", "stroke": 6, "at": beat(46), "fade": 0.1}]}]
# thanh máu pixel (thay bảng tên): kể diễn biến trận — Greninja tụt máu dưới mưa đòn, BOND hồi đầy, Altaria về 0 → FAINTED
HUD = dict(y=372, to=None, bars=[
    dict(side="left", names=[(0.0, "GRENINJA"), (beat(24), "ASH-GRENINJA")], glow=[(beat(16), beat(26))],
         keys=[(0.0, 100), (beat(2) + 0.15, 100), (beat(2) + 0.45, 72), (beat(10) + 0.1, 72), (beat(10) + 0.5, 48),
               (beat(14) + 0.1, 48), (beat(14) + 0.6, 18), (beat(16), 18), (beat(24), 100)]),
    dict(side="right", name="ALTARIA", ko=beat(42),
         keys=[(0.0, 100), (beat(38) + 0.2, 100), (beat(38) + 1.0, 0)])])
PREVIEW_BEATS = [0.8, 2.0, 3.0, 4.3, 5.4, 6.6, 7.7, 8.9, 10.0, 12.2, 13.4, 14.8, 16.0, 16.9, 17.8, 18.5, 19.3, 20.5, 21.7, 23.2, 24.2, 25.0, 26.0, 27.0]
