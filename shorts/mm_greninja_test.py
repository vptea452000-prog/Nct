"""Thử nghiệm motion manga 2.5D (~10 s) từ video Greninja/Altaria của PixelBeat #2.
Nhạc: đoạn từ phách 8 của bài (4,636 s), 105 BPM → drop rơi đúng phách 8 của video ra (cảnh Ash-Greninja)."""
SP = "/tmp/claude-0/-home-user-Nct/fbf3ea3f-4cd4-55d3-8d4c-11d2bbe1cd7c/scratchpad"
SRC = f"{SP}/pb2/src_clean.mp4"
SRC_FPS = 60
CROP = (40, 364, 680, 914)
FLIP = True
MUSIC = f"{SP}/pb2/nhac.mp3"
BPM = 105.0
MUSIC_START = 0.065 + 0.5714 * 8
WORK = f"{SP}/mm1/work"
OUT = f"{SP}/mm1/motion_manga_greninja_test.mp4"
FPS = 30
B = 60.0 / BPM
END = 19 * B
TAIL = 0.7
FLASH = [8]

BLUE, GOLD, CYAN, RED = (120, 205, 255), (255, 205, 70), (90, 235, 255), (255, 70, 60)
NAVY, CYANG, ORANGE = (150, 95, 55), (255, 215, 90), (60, 150, 255)       # BGR

PANELS = [
    dict(t=1.60, t0=0, t1=4 * B, tint=NAVY, dark=0.8, glow_col=ORANGE, panel_rot=2.0, cy=820,
         cam=dict(fg_zoom=0.14, img_pan=(0, 0), bg_pan=(40, 0)),
         text=[("ALTARIA", BLUE), ("RULED", None), ("/", None), ("THE", None), ("SKY", None)], pv=[0.2, 0.8]),
    dict(t=6.40, t0=4 * B, t1=8 * B, cut="birefnet-general-lite", keep=0.005, height=1150, cy=860, tint=NAVY, dark=0.8,
         glow_col=CYANG, rim=(255, 225, 140), cam=dict(fg_zoom=0.07, fg_pan=(50, 0), bg_pan=(-40, 0)),
         text=[("UNTIL", None), ("GRENINJA", GOLD), ("/", None), ("STEPPED", None), ("FORWARD", None)], pv=[0.6]),
    dict(t=22.00, t0=8 * B, t1=11 * B, hard=True, cut="isnet-anime", height=1300, cy=960, tint=(170, 110, 50), dark=0.85,
         glow_col=CYANG, rim=(255, 240, 160), lines=0.25, hits=[8], pulse=0.02,
         cam=dict(fg_zoom=0.10, fg_pan=(0, -40), bg_pan=(0, 30), rise=0),
         text=[("THEIR", None), ("BOND", CYAN), ("/", None), ("AWAKENED", None)], pv=[0.15, 0.7]),
    dict(t=21.50, t0=11 * B, t1=14 * B, tint=(140, 90, 70), dark=0.75, glow_col=(80, 80, 255), lines=0.2, panel_rot=-2.5,
         cy=820, cam=dict(fg_zoom=0.18), pulse=0.0,
         text=[("THE", None), ("BATTLE", None), ("WAS", None), ("/", None), ("ALREADY", None), ("DECIDED", RED)], pv=[0.6]),
    dict(t=29.60, t0=14 * B, t1=END, cut="isnet-anime", kill_hue=(35, 85), fade=150, height=760, cy=880, tint=(110, 80, 70), dark=0.8,
         glow_col=(70, 110, 255), rim=(150, 190, 255), cam=dict(fg_zoom=0.06, fg_pan=(30, 10), bg_pan=(-30, 0)),
         text=[("ALTARIA", BLUE), ("NEVER", RED), ("/", None), ("STOOD", None), ("A", None), ("CHANCE", None)], pv=[0.5]),
]
for P in PANELS:
    P.setdefault("ty", 1500)
