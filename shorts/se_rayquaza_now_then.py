"""Super Effective #1: 'Legendaries NOW vs BACK THEN' — Rayquaza bị trẻ con vuốt đầu, ném Poké Ball (Horizons) → ngày xưa
Mega Rayquaza phá thiên thạch trên quỹ đạo, Deoxys chui ra (Pokémon Generations).
Video gốc 1080x1920, 30 khung/giây: chữ "LEGENDARY POKEMON NOW/THEN" ở viền đen trên (y 498–534), hình thật y 560–1360,
watermark nằm sát mép dưới hình (y ~1295–1345) → CROP bỏ cả hai, không cần vá.
Nhạc 155,0 BPM (phách 0,38715 s, đầu ô nhịp ở 1,395 s), nhạc bùng lên ở phách 44 = 18,43 s.
MUSIC_OFFSET = phách 20 → video bắt đầu đúng đầu ô nhịp, drop rơi vào phách 24 của video (9,29 s) = lúc chuyển sang 'THEN'.
Không lật hình (FLIP = False)."""
CHANNEL = "SUPER EFFECTIVE!"
CHANNEL_Y = 1800
ZOOM_CY = 960
FLIP = False
PIXEL = "16bit"
PIXEL_OPTS = dict(block=7, colors=32, dither=0.0, outline=0.0, sat=1.4, con=1.02, gamma=0.84)   # kiểu pixel đậm đã chốt của kênh
SRC_FPS = 30
WM_BOX = None
CROP = (16, 562, 1044, 1288)                         # hình thật, bỏ dải watermark sát mép dưới; giữ gần hết bề ngang để máy quay dọc có chỗ lia
TEXT_SEGMENTS = []
TEXT_BAND = (0, 1)
SMART_FILL = False
NOFLIP = []
SHARPEN = [(15.63, 18.6), (20.6, 21.8), (24.47, 25.5)]   # cảnh vũ trụ tối: làm nét + CLAHE

P = 0.38715
M0 = 1.395                                           # đầu ô nhịp đầu tiên trong bản nhạc
MUSIC_OFFSET = round(M0 + 20 * P, 3)                 # 9.138
beat = lambda k: round(k * P, 3) if k else 0.0       # phách k của video (k = 0 ở đầu video, đầu ô nhịp)
B = beat

SHOTS = [(0.0, 32.7)]
SEQ = [(0, (0.03, 0.87)),       # NOW: Rayquaza đen quấn quanh vách đá
       (2, (0.93, 3.50)),       # cậu bé vuốt Rayquaza → lia lên mặt
       (8, (3.90, 4.40)),       # ném Poké Ball
       (10, (4.46, 5.60)),      # bóng dội khỏi mặt Rayquaza
       (12, (6.75, 9.22)),      # Fuecoco nhìn quả bóng rơi dưới đất
       (16, (10.25, 11.60)),    # THEN: thiên thạch lao về Trái Đất
       (20, (11.96, 13.84)),    # cận thiên thạch
       (24, (13.90, 14.60)),    # DROP: Rayquaza vàng rực lao lên
       (26, (14.72, 15.40)),    # đòn đánh xuyên thiên thạch (bỏ 2 khung chuyển cảnh đầu 14.63–14.70 và cú nhảy hình 15.40)
       (28, (15.67, 17.17)),    # màn hình theo dõi vệ tinh
       (30, (17.24, 18.56)),    # thiên thạch trong ống ngắm
       (32, (18.70, 19.17)),    # nổ tung (bỏ khung chuyển cảnh đầu)
       (34, (21.86, 23.10)),    # luồng sáng lao thẳng vào máy quay (bỏ cảnh mảnh vụn trôi 20.64–21.77: gần như đen, khung dọc trống)
       (38, (23.16, 24.28)),    # nhà khoa học sững sờ
       (40, (24.50, 25.47)),    # bóng Rayquaza giữa vòng sáng
       (42, (26.10, 27.17)),    # cận đầu Mega Rayquaza
       (44, (27.23, 28.27)),    # Mega Rayquaza cuộn dải vàng
       (46, (28.90, 30.47)),    # Deoxys thành hình (bỏ đoạn tối đầu cảnh)
       (50, (30.62, 31.00)),    # cận mắt Deoxys
       (52, (31.10, 32.10))]    # Deoxys toàn thân
CUTS = [(beat(k), sh) for k, sh in SEQ]
NOBLEND = [(30.5, 32.2)]                            # Deoxys: nhiều cú zoom bậc, vẽ 2 khung/lần → không trộn khung khi quay chậm
END = beat(56)
TAIL = 0.8

WHITE = (255, 255, 255); YEL = (255, 214, 74); CYAN = (120, 235, 255); RED = (255, 92, 92)
HDR = lambda txt, col=WHITE: {"text": txt, "size": 50, "font": "xb", "color": col, "stroke": 5}
LINE = lambda txt, emo, col=WHITE, at=None: {"text": txt, "size": 46, "color": col, "emoji": emo, "at": at}
TOP, TOP2 = 150, 226                                  # tiêu đề 1 dòng, dòng bình luận ngay dưới; thanh máu ở y 372
TEXT = [{"from": 0.0, "to": beat(16), "top": TOP, "items": [HDR("LEGENDS NOW:", CYAN)]},
        {"from": beat(16), "to": beat(52), "top": TOP, "items": [HDR("LEGENDS BACK THEN:", YEL)]},
        {"from": beat(2), "to": beat(8), "top": TOP2, "items": [LINE("letting kids pet them", "🥹")]},
        {"from": beat(10), "to": beat(16), "top": TOP2, "items": [LINE("getting bonked by a Poké Ball", "😭")]},
        {"from": beat(17), "to": beat(24), "top": TOP2, "items": [LINE("a meteor is about to hit Earth", "☄️")]},
        {"from": beat(24), "to": beat(46), "top": TOP2, "items": [LINE("Rayquaza blasted it to dust", "🔥", CYAN)]},
        {"from": beat(46), "to": beat(52), "top": TOP2, "items": [LINE("and an ALIEN came out of it", "👽", RED)]},
        {"from": beat(52), "to": None, "top": TOP, "items": [
            HDR("Which era wins?"), LINE("NOW or THEN", "👇", YEL, beat(53))]}]
# thanh máu pixel chỉ ở phần THEN: Mega Rayquaza vs thiên thạch (về 0 khi nổ) → Deoxys xuất hiện đầy máu
HUD = dict(y=372, w=104, **{"from": beat(24)}, to=None, bars=[
    dict(side="left", name="MEGA RAYQUAZA", keys=[(0.0, 100)]),
    dict(side="right", names=[(0.0, "METEOR"), (beat(46), "DEOXYS")], ko=(beat(32) + 0.4, beat(46)), ko_text="DESTROYED",
         keys=[(0.0, 100), (beat(26) + 0.15, 100), (beat(26) + 0.45, 55), (beat(32), 55), (beat(32) + 0.35, 0),
               (beat(46) - 0.01, 0), (beat(46), 100)])])
PREVIEW_BEATS = [round(k * P, 3) for k in [0.5, 3.0, 8.5, 10.3, 13.0, 17.0, 21.0, 24.1, 26.5, 29.0, 31.0, 32.6, 35.0, 37.0, 39.0, 41.0, 43.0, 45.0, 47.0, 51.0, 52.5, 54.0, 55.0, 55.8]]
