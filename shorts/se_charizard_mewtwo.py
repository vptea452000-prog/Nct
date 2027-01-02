"""RayquazaMG #23 — Charizard vs Mewtwo. Fan animation.
Nguồn 1280x720 ngang 16:9 (file gốc gắn cờ xoay -90) → src_raw.mp4 bỏ cờ xoay, 30 khung/giây (nhịp vẽ thật 24 hình/giây), 42,4 s:
  ffmpeg -noautorotate -i src_60.mp4 -an -vf "select=not(mod(n\\,2)),setpts=N/30/TB" -r 30 -c:v libx264 -crf 7 -preset fast t.mp4; ffmpeg -display_rotation 0 -i t.mp4 -c copy src_raw.mp4
Không bỏ cảnh nào; cảnh đứng yên / toàn cảnh núi tua nhẹ, các cú va chạm và cảnh gầm chậm lại."""
CHANNEL = "RayquazaMG"
FLIP = False
SRC_FPS = 30
WM_BOX = None
CROP = (0, 0, 1280, 720)
TEXT_SEGMENTS = []
TEXT_BAND = (0, 1)
SMART_FILL = False
MUSIC_OFFSET = 0.0
NO_STRETCH = True

F = lambda n: n / 30.0
# (tên, khung_đầu, khung_cuối, tốc_độ)
_S = [("eye", 0, 17, 0.88),                 # mắt Charizard mở
      ("hand", 17, 39, 1.00),               # ngón tay Mewtwo nhấc đá
      ("claw", 39, 66, 1.00),               # vuốt bấu nứt đất
      ("launch", 66, 124, 1.08),            # phóng lên, lượn vào thung lũng
      ("flyby", 124, 174, 1.00),            # lướt qua máy quay, lao vào Mewtwo
      ("inch", 174, 197, 1.00),             # vuốt cách mắt Mewtwo một gang
      ("jabs", 197, 245, 0.95),             # đấm dồn, quật đuôi, bị đỡ
      ("up", 245, 271, 1.00),
      ("dive", 271, 278, 0.90),
      ("slam", 278, 285, 0.72),             # va chạm 1 (trắng đen)
      ("crack", 285, 324, 1.12),            # núi nứt đôi
      ("throat", 324, 342, 0.95),           # lửa dâng trong họng
      ("rear", 342, 358, 1.00),
      ("fire", 358, 386, 0.95),             # phun lửa
      ("shield", 386, 450, 1.00),           # Mewtwo đứng trong lửa
      ("rocks", 450, 495, 1.00),            # bẻ lửa, nhấc cả thung lũng
      ("throw", 495, 529, 1.00),
      ("dodge", 529, 579, 0.97),
      ("grin", 579, 590, 0.80),             # Charizard nhe răng
      ("rocket", 590, 616, 0.97),
      ("above", 616, 645, 1.00),            # Mewtwo hiện ra ngay trên đầu
      ("spin", 645, 674, 0.92),
      ("clash", 674, 691, 0.75),            # va chạm 2 (trắng đen → nổ hồng)
      ("fall", 691, 722, 1.05),             # Charizard rơi, Mewtwo còn lơ lửng
      ("stare", 722, 827, 1.06),            # Mewtwo nhìn thẳng, tụ cầu tím
      ("release", 827, 839, 0.85),
      ("barrage", 839, 880, 0.95),
      ("quiet", 880, 911, 1.05),            # dãy núi nổ từ xa, lặng
      ("rise", 911, 947, 1.00),             # vuốt cào xuống đất, đứng dậy
      ("roar", 947, 971, 0.85),
      ("ground", 971, 994, 0.95),
      ("burn", 994, 1033, 0.92),            # cột lửa, Charizard cháy rực
      ("face", 1033, 1058, 1.00),           # cầu lửa đối cầu tím
      ("eye2", 1058, 1073, 0.90),
      ("finger", 1073, 1086, 0.95),
      ("debris", 1086, 1112, 1.10),
      ("rock", 1112, 1126, 1.00),
      ("shoot", 1126, 1147, 0.92),
      ("push", 1147, 1174, 0.85),
      ("flash", 1174, 1186, 0.70),          # va chạm cuối (trắng đen)
      ("mount", 1186, 1203, 0.90),          # núi vỡ tung
      ("hole", 1203, 1248, 1.10),           # lỗ thủng trên trời
      ("last", 1248, 1273, 0.80)]           # Charizard đứng trên đồi
SCENES = [(n, F(a), F(b), v) for n, a, b, v in _S]
CUTS, AT, t = [], {}, 0.0
for name, s0, s1, sp in SCENES:
    AT[name] = round(t, 4); CUTS.append((round(t, 4), (s0, s1), sp)); t += (s1 - s0) / sp
SHOTS = [(s0, s1) for _, s0, s1, _ in SCENES]
END = round(t, 3)
TAIL = 1.4


def at_src(s):
    """giây trên video gốc → giây trên video ra (đặt chữ đúng khoảnh khắc)."""
    for name, s0, s1, sp in SCENES:
        if s < s1 - 1e-3: return round(AT[name] + max(0.0, s - s0) / sp, 3)
    return END
