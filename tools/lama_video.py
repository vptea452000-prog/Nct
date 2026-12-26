"""Vá chữ cho cả video bằng LaMa nhưng nhanh hơn ~5 lần: chỉ chạy LaMa ở khung chính
(mỗi K khung + đầu/cuối mỗi đoạn cảnh-chữ), khung ở giữa lấy phần đã vá của 2 khung chính kề bên,
dịch theo chuyển động máy quay (ước lượng affine trên phần ảnh ngoài vùng chữ) rồi trộn dần."""
import numpy as np, cv2
from collections import OrderedDict
from lama_fill import lama_fill

K = 5


class LamaVideo:
    def __init__(self, src, sfps, nframes, mask_fn, cut_times):
        self.cap = cv2.VideoCapture(src); self.sfps = sfps; self.N = nframes
        self.mask_fn = mask_fn                       # fi -> mask (uint8) hoặc None
        bounds = sorted(set([0, nframes] + [int(round(t * sfps)) for t in cut_times if 0 < t * sfps < nframes]))
        self.intervals = list(zip(bounds[:-1], bounds[1:]))
        self.cache = OrderedDict()
        self.K = max(K, int(round(K * sfps / 30)))   # khoảng khung chính theo thời gian (~1/6 s), video 60 khung/giây không tốn gấp đôi

    def _interval(self, fi):
        for a, b in self.intervals:
            if a <= fi < b:
                return a, b
        return self.intervals[-1]

    def _frame(self, fi):
        self.cap.set(cv2.CAP_PROP_POS_FRAMES, fi); ok, f = self.cap.read(); return f

    def _key(self, fi):
        if fi in self.cache:
            self.cache.move_to_end(fi); return self.cache[fi]
        f = self._frame(fi); m = self.mask_fn(fi)
        filled = lama_fill(f, m, shadow=False) if m is not None and m.any() else f
        g = cv2.cvtColor(cv2.resize(f, None, fx=0.25, fy=0.25, interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
        self.cache[fi] = (filled, g, m)
        while len(self.cache) > 8:
            self.cache.popitem(last=False)
        return self.cache[fi]

    @staticmethod
    def _affine(g_from, g_to, m):
        """Ma trận affine (toạ độ ảnh gốc) đưa khung g_from → g_to, bỏ qua vùng chữ và viền đen."""
        valid = ((g_from > 12) & (g_to > 12)).astype(np.uint8) * 255
        if m is not None:
            valid[cv2.resize(cv2.dilate(m, np.ones((31, 31), np.uint8)), (g_from.shape[1], g_from.shape[0])) > 0] = 0
        W = np.eye(2, 3, dtype=np.float32)
        try:
            _, W = cv2.findTransformECC(g_to.astype(np.float32), g_from.astype(np.float32), W, cv2.MOTION_AFFINE,
                                        (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 60, 1e-4), valid, 3)
        except cv2.error:
            W = np.eye(2, 3, dtype=np.float32)
        W = W.copy(); W[:, 2] *= 4.0                     # đổi từ ảnh 1/4 về ảnh gốc
        return W

    def fill(self, fi, cur):
        m = self.mask_fn(fi)
        if m is None or not m.any():
            return cur
        a, b = self._interval(fi)
        k0 = a + ((fi - a) // self.K) * self.K
        k1 = min(k0 + self.K, b - 1)
        if fi == k0 or k1 <= k0:
            return self._key(k0)[0] if fi == k0 else cur
        F0, g0, m0 = self._key(k0); F1, g1, m1 = self._key(k1)
        gc = cv2.cvtColor(cv2.resize(cur, None, fx=0.25, fy=0.25, interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
        H, Wd = cur.shape[:2]
        # warpAffine với WARP_INVERSE_MAP: ma trận ECC ánh xạ toạ độ khung hiện tại → khung khoá
        A0 = self._affine(g0, gc, m); A1 = self._affine(g1, gc, m)
        w0 = cv2.warpAffine(F0, A0, (Wd, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)
        w1 = cv2.warpAffine(F1, A1, (Wd, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)
        t = (fi - k0) / (k1 - k0)
        fillp = w0.astype(np.float32) * (1 - t) + w1.astype(np.float32) * t
        # cân màu/độ sáng theo viền quanh vùng vá ở chính khung hiện tại (sương, ánh sáng thay đổi giữa các khung)
        mb = (m > 0).astype(np.uint8)
        ring = (cv2.dilate(mb, np.ones((21, 21), np.uint8)) - cv2.dilate(mb, np.ones((7, 7), np.uint8))).astype(np.float32)
        d = (cur.astype(np.float32) - fillp) * ring[..., None]
        corr = cv2.GaussianBlur(d, (0, 0), 30) / np.maximum(cv2.GaussianBlur(ring, (0, 0), 30), 1e-3)[..., None]
        fillp = fillp + np.clip(corr, -40, 40)
        mm = (cv2.dilate(m, np.ones((5, 5), np.uint8)) > 0).astype(np.float32)
        al = cv2.GaussianBlur(mm, (0, 0), 2)[..., None]
        return np.clip(cur * (1 - al) + fillp * al, 0, 255).astype(np.uint8)
