"""RayquazaMG #25 — Charizard vs Tyranitar, PHẦN 2/2. Fan animation.
Cốt truyện: lửa đuôi bố hóa xanh → Mega Charizard X → chặn Hyper Beam che cho con → đánh trả → Flare Blitz xanh hạ Tyranitar → hai bố con cùng gầm, áp mũi nhau.
Nguồn 1280x720 ngang 16:9 (cờ xoay -90) → src_raw.mp4 bỏ cờ xoay, 30 khung/giây, 33,3 s (cách làm: xem #23). Giữ đủ cảnh, chỉ bớt 7 khung trắng trơn sau cú nổ kén."""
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
_S = [("dim", 0, 12, 0.60),                 # lửa đuôi tắt dần
      ("blue", 12, 26, 0.70),               # bùng lửa xanh
      ("rise", 26, 69, 0.95),               # bố đứng dậy, gầm
      ("glow", 69, 88, 0.90),
      ("cocoon", 88, 113, 0.95),            # kén ánh sáng
      ("shape", 113, 156, 1.05),            # bóng đổi hình
      ("tear", 156, 184, 0.88),             # con cười trong nước mắt
      ("crack", 184, 201, 0.90),
      ("burst", 201, 220, 1.00),            # kén vỡ (bỏ 220–227: trắng trơn)
      ("smoke", 227, 257, 0.85),            # mắt đỏ trong khói
      ("beam", 257, 300, 1.05),             # Hyper Beam lao vào con
      ("hand", 300, 343, 0.92),             # một tay chặn lại
      ("megax", 343, 400, 0.97),            # Mega Charizard X hiện ra
      ("swing", 400, 428, 0.95),
      ("claw", 428, 443, 0.88),
      ("flash1", 443, 447, 0.50),           # chém (xanh → trắng đen)
      ("skid", 447, 465, 0.90),
      ("duck", 465, 485, 0.88),             # né cú quật đuôi
      ("claw2", 485, 514, 0.95),            # đâm vào vách đá
      ("out", 514, 542, 0.98),              # Tyranitar phá đá, dựng cột đá
      ("weave", 543, 571, 0.92),            # lách cột đá, há miệng
      ("blast", 571, 614, 0.97),            # Blast Burn xanh
      ("cloud", 614, 643, 1.10),
      ("sun", 643, 671, 0.88),              # trước mặt trời
      ("dive", 671, 697, 0.85),
      ("cone", 697, 714, 0.90),
      ("fear", 714, 743, 1.00),             # Tyranitar hết cười
      ("impact", 743, 768, 0.92),
      ("flash2", 768, 772, 0.50),           # nổ (trắng đen)
      ("boom", 772, 782, 0.85),
      ("gone", 782, 825, 1.00),             # Tyranitar văng vào núi
      ("down", 825, 866, 1.12),             # đáp xuống mỏm đá
      ("roar", 866, 929, 0.97),             # hai bố con cùng gầm
      ("kid", 929, 949, 0.80),
      ("nose", 949, 1000, 0.85)]            # áp mũi nhau
SCENES = [(n, F(a), F(b), v) for n, a, b, v in _S]
CUTS, AT, t = [], {}, 0.0
for name, s0, s1, sp in SCENES:
    AT[name] = round(t, 4); CUTS.append((round(t, 4), (s0, s1), sp)); t += (s1 - s0) / sp
SHOTS = [(s0, s1) for _, s0, s1, _ in SCENES]
END = round(t, 3)
TAIL = 1.6


def at_src(s):
    """giây trên video gốc → giây trên video ra (đặt chữ đúng khoảnh khắc)."""
    for name, s0, s1, sp in SCENES:
        if s < s1 - 1e-3: return round(AT[name] + max(0.0, s - s0) / sp, 3)
    return END
