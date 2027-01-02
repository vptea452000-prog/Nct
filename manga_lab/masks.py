"""Tách lớp khung manga (Luffy Gear 5 đánh trống): đa giác vẽ tay + tinh chỉnh tự động theo nét mực."""
import cv2, numpy as np, sys
SRC = sys.argv[1]
im = cv2.imread(SRC); H, W = im.shape[:2]
g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
gb = cv2.GaussianBlur(g, (0, 0), 2.2)                     # xoá chấm tông → mức xám vùng

def poly(pts):
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.array(pts, np.int32)], 255); return m

LUFFY = [(470,0),(548,0),(600,0),(700,0),(798,0),(804,60),(800,118),(806,160),(782,198),(812,180),(828,198),
         (805,218),(772,218),(770,255),(760,302),(738,332),(705,332),(694,380),(672,430),(642,458),(600,465),(562,448),(552,412),
         (560,418),(530,420),(492,408),(484,365),(505,338),(494,292),(478,240),(472,182),(490,140),(478,100),(466,50)]
GIANT = [(238,248),(272,250),(332,420),(352,372),(382,382),(420,432),(470,420),(532,450),(562,500),(612,540),(612,608),(193,608),
         (193,520),(212,350)]
SFX_L = [(0,40),(30,10),(400,0),(400,120),(330,210),(250,230),(170,300),(120,380),(0,370)]
SFX_R = [(838,0),(1080,0),(1080,560),(900,570),(880,470),(895,330),(840,240),(830,130)]

def refine_dark(m, thr=0.32, grow=3):                       # chữ hiệu ứng: mảng đen đặc + viền trắng quanh
    k = ((gb < thr) & (m > 0)).astype(np.uint8) * 255
    k = cv2.morphologyEx(k, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(k)
    keep = np.zeros_like(k)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] > 120: keep[lab == i] = 255
    return cv2.dilate(keep, np.ones((2 * grow + 1, 2 * grow + 1), np.uint8))

def refine_figure(m):                                       # nhân vật: trong đa giác, bỏ phần nền tông xám phẳng ở rìa
    m = m.copy()
    tone = ((gb > 0.62) & (gb < 0.9)).astype(np.uint8)     # vùng nền chấm tông
    std = cv2.GaussianBlur((g - gb) ** 2, (0, 0), 3) ** 0.5
    flat_tone = (tone > 0) & (std < 0.16)
    edge = cv2.subtract(m, cv2.erode(m, np.ones((25, 25), np.uint8)))   # chỉ xén ở dải rìa 12px
    m[(edge > 0) & flat_tone] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    if n > 1: m = np.where(lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]), 255, 0).astype(np.uint8)
    return m

masks = {
    "luffy": refine_figure(poly(LUFFY)),
    "giant": refine_figure(poly(GIANT)),
    "sfx_l": refine_dark(poly(SFX_L)),
    "sfx_r": refine_dark(poly(SFX_R)),
}
# chữ nhỏ "TÙNG CẮC CẮC" đi cùng chữ phải
masks["sfx_r"] = cv2.bitwise_or(masks["sfx_r"], refine_dark(poly([(842,140),(950,140),(950,232),(842,232)]), 0.45, 2))
masks["sfx_l"] = cv2.bitwise_or(masks["sfx_l"], refine_dark(poly([(10,20),(160,0),(165,60),(20,95)]), 0.45, 2))
for k in ("sfx_l", "sfx_r"):
    masks[k] = cv2.bitwise_and(masks[k], cv2.bitwise_not(masks["luffy"]))
np.savez_compressed("masks.npz", **masks)
# xem thử: tô màu từng lớp
viz = im.copy().astype(np.float32)
for k, c in zip(masks, [(0, 0, 255), (0, 200, 0), (255, 0, 0), (255, 0, 200)]):
    a = masks[k][..., None] / 255 * 0.45
    viz = viz * (1 - a) + np.array(c, np.float32) * a
cv2.imwrite("viz.jpg", cv2.resize(viz.astype(np.uint8), None, fx=1.4, fy=1.4))
