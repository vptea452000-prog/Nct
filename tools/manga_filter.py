"""Bộ lọc 'manga': nét mực XDoG + mảng tông chấm (screentone) + đen đặc, giữ màu nhấn đỏ/cam cho lửa, máu."""
import cv2, numpy as np, sys

def xdog(g, s=0.9, k=1.6, p=22, eps=-0.02, phi=12):
    g1 = cv2.GaussianBlur(g, (0, 0), s); g2 = cv2.GaussianBlur(g, (0, 0), s * k)
    d = (1 + p) * g1 - p * g2
    e = np.where(d >= eps, 1.0, 1 + np.tanh(phi * (d - eps)))
    return np.clip(e, 0, 1)

def screentone(h, w, period=6, angle=45):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    a = np.deg2rad(angle); u = xx * np.cos(a) + yy * np.sin(a); v = -xx * np.sin(a) + yy * np.cos(a)
    return (np.cos(2 * np.pi * u / period) + np.cos(2 * np.pi * v / period)) / 4 + 0.5   # 0..1

def manga(img, width=1920, accent=True):
    h, w = img.shape[:2]; s = width / w
    img = cv2.resize(img, (width, int(h * s)), interpolation=cv2.INTER_CUBIC)
    sm = cv2.bilateralFilter(img, 9, 60, 9)
    g = cv2.cvtColor(sm, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    g = cv2.createCLAHE(2.0, (8, 8)).apply((g * 255).astype(np.uint8)).astype(np.float32) / 255
    lines = xdog(g)
    H, W = g.shape
    tone = screentone(H, W, 5.0)
    # 4 mức: trắng / chấm thưa / chấm dày / đen
    out = np.ones_like(g)
    out = np.where(g < 0.62, (tone > 0.35).astype(np.float32), out)
    out = np.where(g < 0.42, (tone > 0.62).astype(np.float32), out)
    out = np.where(g < 0.22, 0.0, out)
    out = out * lines
    out = cv2.GaussianBlur(out, (0, 0), 0.6)
    rgb = np.dstack([out] * 3) * np.array([0.93, 0.95, 0.97])[None, None] + 0.03   # giấy hơi ấm
    if accent:
        hsv = cv2.cvtColor(sm, cv2.COLOR_BGR2HSV).astype(np.float32)
        hue, sat, val = hsv[..., 0], hsv[..., 1] / 255, hsv[..., 2] / 255
        m = (((hue < 22) | (hue > 170)) & (sat > 0.45) & (val > 0.35)).astype(np.float32)
        m = cv2.GaussianBlur(m, (0, 0), 3)
        col = sm.astype(np.float32) / 255
        col = np.clip(col * np.array([0.55, 0.75, 1.25]), 0, 1)                 # BGR: đẩy đỏ cam
        rgb = rgb * (1 - m[..., None] * 0.85) + col * m[..., None] * 0.85 * np.maximum(out, 0.35)[..., None]
    return (np.clip(rgb, 0, 1) * 255).astype(np.uint8)

if __name__ == "__main__":
    for src, dst in zip(sys.argv[1::2], sys.argv[2::2]):
        cv2.imwrite(dst, manga(cv2.imread(src)))
