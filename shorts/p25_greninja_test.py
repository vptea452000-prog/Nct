"""Thử nghiệm 2.5D parallax (~10,9 s) từ video Greninja/Altaria: cảnh gốc giữ màu + làm nét, nhân vật tách sạch đặt đúng chỗ,
nền có độ sâu, máy quay đẩy/lia vừa phải. Nhạc từ phách 8 của bài (105 BPM) → drop rơi đúng phách 8 (cảnh Ash-Greninja)."""
SP = "/tmp/claude-0/-home-user-Nct/fbf3ea3f-4cd4-55d3-8d4c-11d2bbe1cd7c/scratchpad"
SRC = f"{SP}/pb2/src_clean.mp4"
SRC_FPS = 60
CROP = (40, 364, 680, 914)
FLIP = True
MUSIC = f"{SP}/pb2/nhac.mp3"
BPM = 105.0
MUSIC_START = 0.065 + 0.5714 * 8
WORK = f"{SP}/mm1/work"
OUT = f"{SP}/mm1/p25_greninja_test.mp4"
FPS = 30
B = 60.0 / BPM
END = 19 * B
TAIL = 0.7
FLASH = [8]

BLUE, GOLD, CYAN, RED = (120, 205, 255), (255, 205, 70), (90, 235, 255), (255, 70, 60)
G = dict(sat=1.08, gamma=1.0, con=1.04)

PANELS = [
    dict(t=1.60, t0=0, t1=4 * B, cut=None, win=(0.42, 0.5), z0=1.0, z1=1.14, pan=(0, -80), par=0.35, grade=G,
         text=[("ALTARIA", BLUE), ("RULED", None), ("/", None), ("THE", None), ("SKY", None)]),
    dict(t=6.40, t0=4 * B, t1=8 * B, cut="birefnet-general-lite", keep=0.005, win=(0.48, 0.5), z0=1.03, z1=1.10, pan=(-90, 0),
         par=0.3, fgk=0.22, grade=G,
         text=[("UNTIL", None), ("GRENINJA", GOLD), ("/", None), ("STEPPED", None), ("FORWARD", None)]),
    dict(t=22.00, t0=8 * B, t1=11 * B, cut="isnet-anime", win=(0.5, 0.5), z0=1.16, z1=1.02, pan=(0, 60), par=0.3, fgk=0.25,
         hits=[8], grade=G,
         text=[("THEIR", None), ("BOND", CYAN), ("/", None), ("AWAKENED", None)]),
    dict(t=19.70, t0=11 * B, t1=14 * B, cut=None, win=(0.5, 0.5), z0=1.02, z1=1.10, pan=(60, -40), par=0.3, grade=G,
         text=[("THE", None), ("BATTLE", None), ("WAS", None), ("/", None), ("ALREADY", None), ("DECIDED", RED)]),
    dict(t=29.60, t0=14 * B, t1=END, cut="isnet-anime", kill_hue=(35, 85), win=(0.70, 0.5), z0=1.0, z1=1.12, pan=(110, 0),
         par=0.3, fgk=0.2, grade=G,
         text=[("ALTARIA", BLUE), ("NEVER", RED), ("/", None), ("STOOD", None), ("A", None), ("CHANCE", None)]),
]
import os
SIZE = (1080, 1080) if os.environ.get("SQUARE") else (1080, 1920)
if os.environ.get("SQUARE"):
    OUT = OUT.replace(".mp4", "_vuong.mp4")
    for P in PANELS: P["size"] = 60
