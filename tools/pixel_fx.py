"""Hiệu ứng Pixel art cho video Shorts (khung BGR 1080x1920).
Hạ độ phân giải về lưới khối (BLOCK px) → tăng màu/tương phản → (viền tối) → giảm bảng màu (+ dither Bayer) → phóng lại kiểu nearest.
Bảng màu cố định cho cả video (không nhấp nháy màu giữa các khung):
  auto  : k-means từ chính video (giữ màu gốc, kiểu game 16-bit)
  pico8 : 16 màu cổ điển (kiểu game 8-bit)
  gb    : 4 sắc xanh lá (kiểu máy Game Boy)"""
import numpy as np, cv2

PALETTES = {
    "pico8": ["000000", "1D2B53", "7E2553", "008751", "AB5236", "5F574F", "C2C3C7", "FFF1E8",
              "FF004D", "FFA300", "FFEC27", "00E436", "29ADFF", "83769C", "FF77A8", "FFCCAA"],
    "gb": ["0F380F", "306230", "8BAC0F", "9BBC0F"],
}
STYLES = {                       # block: cỡ 1 "điểm ảnh" (px trên khung 1080x1920); dither: độ mạnh Bayer (0 = tắt)
    "16bit": dict(block=6, palette="auto", colors=40, dither=0.35, outline=0.45, sat=1.25, con=1.08),
    "8bit": dict(block=9, palette="pico8", dither=0.9, outline=0.0, sat=1.35, con=1.12),
    "gb": dict(block=8, palette="gb", dither=1.0, outline=0.0, sat=1.0, con=1.15),
}
_B4 = (np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]], np.float32) + 0.5) / 16 - 0.5


def _hex(p):
    return np.array([[int(h[i:i + 2], 16) for i in (4, 2, 0)] for h in p], np.float32)      # BGR


class Pixel:
    def __init__(self, style="16bit", **kw):
        self.cfg = dict(STYLES[style], **kw); c = self.cfg
        self.blk = c["block"]
        self.pal = _hex(PALETTES[c["palette"]]) if c["palette"] in PALETTES else None
        self.samples = []

    def feed(self, fr):
        """Gom mẫu khung (trước khi dựng) để tính bảng màu 'auto'."""
        if self.cfg["palette"] == "none":
            return
        if self.pal is None:
            self.samples.append(self._pre(self._small(fr)).reshape(-1, 3)[::7])

    def fit(self):
        if self.cfg["palette"] == "none":              # không giảm màu: chỉ hạ lưới khối + viền (kiểu pixel nhẹ, dễ nhìn)
            return
        if self.pal is None:
            X = np.concatenate(self.samples).astype(np.float32)
            lab = cv2.cvtColor(X.reshape(-1, 1, 3).astype(np.uint8), cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float32)
            _, lbl, cen = cv2.kmeans(lab, self.cfg["colors"], None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 40, 0.5), 3, cv2.KMEANS_PP_CENTERS)
            self.pal = cv2.cvtColor(cen.reshape(-1, 1, 3).astype(np.uint8), cv2.COLOR_LAB2BGR).reshape(-1, 3).astype(np.float32)
        p = self.pal; self._lab = cv2.cvtColor(p.reshape(-1, 1, 3).astype(np.uint8), cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float32)
        if len(p) > 1:              # bước dither ~ khoảng cách trung bình giữa các màu gần nhau
            d = np.linalg.norm(p[:, None] - p[None], axis=2); d[d == 0] = 1e9; self.step = float(np.median(d.min(1)))
        if self.cfg["palette"] == "gb":   # Game Boy: ánh xạ theo độ sáng
            self.lum = np.array([0.114, 0.587, 0.299], np.float32) @ p.T

    def _small(self, fr):
        H, W = fr.shape[:2]
        return cv2.resize(fr, (W // self.blk, H // self.blk), interpolation=cv2.INTER_AREA)

    def _pre(self, s):
        c = self.cfg; f = s.astype(np.float32)
        hsv = cv2.cvtColor(np.clip(f, 0, 255).astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
        hsv[..., 1] = np.clip(hsv[..., 1] * c["sat"], 0, 255)
        f = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32)
        f = np.clip((f - 128) * c["con"] + 128, 0, 255)
        if c.get("gamma", 1.0) != 1.0:                # >1: tông trung gian đậm hơn (màu "dày" hơn)
            f = 255.0 * (f / 255.0) ** c["gamma"]
        return f

    def apply(self, fr):
        c = self.cfg; H, W = fr.shape[:2]
        s = self._pre(self._small(fr)); h, w = s.shape[:2]
        if c["outline"] > 0 and c.get("outline_mode") == "ink":
            # nét mực của anime dò ở độ phân giải gốc (đường tối mảnh = black-hat + cạnh Canny), rồi dồn về lưới khối:
            # khối nào có đủ phần nét → tô đậm cả khối → viền nhân vật liền, rõ như pixel art vẽ tay
            g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
            g2 = cv2.resize(g, (W // 2, H // 2), interpolation=cv2.INTER_AREA)
            ink = cv2.morphologyEx(g2, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))) > c.get("ink_th", 22)
            if c.get("ink_canny", True):
                ink |= cv2.Canny(cv2.GaussianBlur(g2, (3, 3), 0), 70, 150) > 0
            sc = cv2.resize(ink.astype(np.float32), (w, h), interpolation=cv2.INTER_AREA)
            e = sc > c.get("ink_frac", 0.16)
            if c.get("ink_density", 0) > 0:             # vùng nhiều chi tiết (đám đông, khán đài): nâng ngưỡng → chỉ giữ nét đậm nhất, không đen kịt
                dens = cv2.blur(e.astype(np.float32), (7, 7))
                e = sc > c.get("ink_frac", 0.16) + c["ink_density"] * dens
            s[e] = s[e] * (1 - c["outline"]) + np.array(c.get("ink_color", (40, 18, 12)), np.float32) * c["outline"] * 0.35
        elif c["outline"] > 0:      # viền tối theo cạnh (cảm giác vẽ tay của pixel art)
            g = cv2.cvtColor(s.astype(np.uint8), cv2.COLOR_BGR2GRAY)
            e = cv2.Canny(cv2.GaussianBlur(g, (3, 3), 0), 60, 140) > 0
            s[e] *= 1 - c["outline"]
        if c["palette"] == "none":
            out = cv2.resize(np.clip(s, 0, 255).astype(np.uint8), (w * self.blk, h * self.blk), interpolation=cv2.INTER_NEAREST)
            if out.shape[:2] != (H, W):
                out = cv2.copyMakeBorder(out, 0, H - out.shape[0], 0, W - out.shape[1], cv2.BORDER_REPLICATE)
            return out
        if c["dither"] > 0:
            bay = np.tile(_B4, (h // 4 + 1, w // 4 + 1))[:h, :w, None]
            s = s + bay * c["dither"] * (self.step if c["palette"] != "gb" else 255 / 3)
        if c["palette"] == "gb":
            L = s @ np.array([0.114, 0.587, 0.299], np.float32)
            idx = np.abs(L[..., None] - self.lum).argmin(2)
        else:
            lab = cv2.cvtColor(np.clip(s, 0, 255).astype(np.uint8), cv2.COLOR_BGR2LAB).astype(np.float32).reshape(-1, 3)
            d = (lab ** 2).sum(1)[:, None] - 2 * lab @ self._lab.T + (self._lab ** 2).sum(1)[None]
            idx = d.argmin(1).reshape(h, w)
        q = self.pal[idx].astype(np.uint8)
        out = cv2.resize(q, (w * self.blk, h * self.blk), interpolation=cv2.INTER_NEAREST)
        if out.shape[:2] != (H, W):
            out = cv2.copyMakeBorder(out, 0, H - out.shape[0], 0, W - out.shape[1], cv2.BORDER_REPLICATE)
        return out
