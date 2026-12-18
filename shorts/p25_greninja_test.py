"""Thử nghiệm 2.5D (~10,9 s) từ video Greninja/Altaria — bản 3: máy quay LƯỢN QUANH nhân vật (lớp gần trôi một chiều,
nền trôi ngược chiều), nền tối + mờ theo độ sâu, nét nhân vật đậm + viền ngoài, hạt bụi 3 lớp độ sâu.
Nhạc từ phách 8 của bài (105 BPM) → drop rơi đúng phách 8 (cảnh Ash-Greninja)."""
import os
SP = "/tmp/claude-0/-home-user-Nct/fbf3ea3f-4cd4-55d3-8d4c-11d2bbe1cd7c/scratchpad"
SRC = f"{SP}/pb2/src_clean.mp4"
SRC_FPS = 60
CROP = (40, 364, 680, 914)
FLIP = True
MUSIC = f"{SP}/pb2/nhac.mp3"
BPM = 105.0
MUSIC_START = 0.065 + 0.5714 * 8
WORK = f"{SP}/mm1/work"
OUT = f"{SP}/mm1/p25_greninja_v3.mp4"
FPS = 30
B = 60.0 / BPM
END = 19 * B
TAIL = 0.7
FLASH = [8]

BLUE, GOLD, CYAN, RED = (120, 205, 255), (255, 205, 70), (90, 235, 255), (255, 70, 60)
G = dict(sat=1.12, gamma=0.95, con=1.06)
LOOK = dict(grade=G, ink=0.9, ink_w=5, stroke=4, rim=0.55, halo=0.22, shadow=0.55, bg_dark=0.42, bg_sat=0.7, dof=7,
            focus=0.8, pivot=0.85, fg_depth=1.0, breath=0.012)

PANELS = [
    dict(t=1.60, t0=0, t1=4 * B, cut="birefnet-general-lite", keep=0.25, win=(0.42, 0.5), z0=1.10, z1=1.14, orb=(-260, -30),
         halo_col=(255, 170, 120), dust_col=(190, 210, 255),
         text=[("ALTARIA", BLUE), ("RULED", None), ("/", None), ("THE", None), ("SKY", None)]),
    dict(t=6.40, t0=4 * B, t1=8 * B, cut="birefnet-general-lite", keep=0.005, win=(0.48, 0.5), z0=1.10, z1=1.14, orb=(280, 0),
         halo_col=(255, 210, 140),
         text=[("UNTIL", None), ("GRENINJA", GOLD), ("/", None), ("STEPPED", None), ("FORWARD", None)]),
    dict(t=22.00, t0=8 * B, t1=11 * B, cut="isnet-anime", win=(0.5, 0.5), z0=1.20, z1=1.10, orb=(-220, 60), hits=[8],
         halo_col=(255, 220, 120), halo=0.35,
         text=[("THEIR", None), ("BOND", CYAN), ("/", None), ("AWAKENED", None)]),
    dict(t=19.70, t0=11 * B, t1=14 * B, cut="birefnet-general-lite", a_lo=0.45, win=(0.5, 0.5), z0=1.10, z1=1.14, orb=(-260, 50),
         halo_col=(255, 210, 120),
         text=[("THE", None), ("BATTLE", None), ("WAS", None), ("/", None), ("ALREADY", None), ("DECIDED", RED)]),
    dict(t=29.60, t0=14 * B, t1=END, cut="isnet-anime", kill_hue=(35, 85), win=(0.70, 0.5), z0=1.10, z1=1.15, orb=(240, 0),
         halo_col=(140, 160, 255), dust_col=(255, 220, 200),
         text=[("ALTARIA", BLUE), ("NEVER", RED), ("/", None), ("STOOD", None), ("A", None), ("CHANCE", None)]),
]
for P in PANELS:
    for k, v in LOOK.items(): P.setdefault(k, v)
SIZE = (1080, 1080) if os.environ.get("SQUARE") else (1080, 1920)
if os.environ.get("SQUARE"):
    OUT = OUT.replace(".mp4", "_vuong.mp4")
    for P in PANELS:
        P["size"] = 60; P["z0"] = round(P["z0"] - 0.02, 2); P["z1"] = round(P["z1"] - 0.02, 2)
    PANELS[4]["win"] = (0.55, 0.5)
