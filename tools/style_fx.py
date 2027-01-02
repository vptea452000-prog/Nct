"""Các kiểu vẽ lại khung hình hoạt hình (dùng cho cả ảnh và video, ổn định giữa các khung vì mẫu chấm cố định theo màn hình).
  comic  : truyện tranh màu kiểu Spider-Verse — màu phẳng tươi, nét mực đậm, chấm bi ở vùng tối, lệch màu in.
  retro  : anime 90s — màu ấm, quầng sáng mềm, hạt phim, lệch màu nhẹ, vạch quét mờ.
  duotone: áp phích 2 màu (xanh đêm → cam → kem) + chấm bi + nét mực.
  neon   : nền tối, nét vẽ phát sáng theo màu gốc.
  cel    : tô màu đều kiểu cel — mỗi mảng một màu phẳng theo bảng màu riêng của từng cảnh (giữ ổn định giữa các khung),
           không chấm bi/nhiễu giấy, nét mực đậm. Có trạng thái → dùng lớp Cel (đặt .ema = None để đổi cảnh).
Mỗi hàm nhận ảnh BGR uint8 (đã phóng to/nét) và kích thước ra (w, h)."""
import numpy as np, cv2

_SCR = {}


def screen(h, w, period, angle=45):
    k = (h, w, period, angle)
    if k not in _SCR:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        a = np.deg2rad(angle); u = xx * np.cos(a) + yy * np.sin(a); v = -xx * np.sin(a) + yy * np.cos(a)
        s = np.cos(2 * np.pi * u / period) + np.cos(2 * np.pi * v / period)
        _SCR[k] = np.argsort(np.argsort(-s.ravel())).reshape(h, w).astype(np.float32) / (h * w)
    return _SCR[k]


_SEG, _SEG_CACHE = {}, {}


def subject_mask(img, models=("isnet-anime", "u2netp")):
    """vùng nhân vật (0..1, cỡ img): lấy max mặt nạ tách nền của vài mô hình (isnet-anime bắt người/nhân vật anime rõ,
    u2netp bắt cả Pokémon nhỏ ở xa); nhớ đệm theo ảnh thu nhỏ → khung giữ (anime vẽ 2–3 khung/ảnh) không tính lại."""
    from rembg import new_session, remove
    from PIL import Image
    h, w = img.shape[:2]
    key = cv2.resize(img, (40, 30), interpolation=cv2.INTER_AREA).tobytes()
    if key in _SEG_CACHE: return _SEG_CACHE[key]
    sm = cv2.resize(img, (640, max(2, int(round(640 * h / w)))), interpolation=cv2.INTER_AREA)
    m = np.zeros(sm.shape[:2], np.float32)
    for name in models:
        if name not in _SEG: _SEG[name] = new_session(name)
        al = np.array(remove(Image.fromarray(sm[..., ::-1]), session=_SEG[name], only_mask=True)).astype(np.float32) / 255
        m = np.maximum(m, np.clip((al - 0.25) / 0.35, 0, 1))
    m = cv2.dilate(m, np.ones((7, 7), np.uint8))                       # phủ cả viền nhân vật
    m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 3), (w, h), interpolation=cv2.INTER_LINEAR)
    if len(_SEG_CACHE) > 6: _SEG_CACHE.pop(next(iter(_SEG_CACHE)))
    _SEG_CACHE[key] = m
    return m


def ink_lines(up, w, h, th=30, thick=5, solid=False, min_area=0):
    """nét vẽ tối sẵn có của anime → nét mực gọn, dày (0..1 ở cỡ ra).
    min_area: bỏ các mẩu mực ngắn hơn (chiều dài lớn nhất, px ở ảnh làm nét) — vân đá, tia năng lượng li ti
    thành hạt đen lấm tấm; nét vẽ thật (viền nhân vật) dài nên được giữ."""
    g = cv2.cvtColor(up, cv2.COLOR_BGR2GRAY)
    k = max(7, int(round(up.shape[1] / w * 7)) | 1)
    bh = cv2.morphologyEx(g, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
    ink = ((bh > th) | ((g < 34) if solid else False)).astype(np.uint8) * 255
    ink = cv2.morphologyEx(ink, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    if min_area:
        n, lab, st, _ = cv2.connectedComponentsWithStats(ink, connectivity=8)
        keep = np.zeros(n, np.uint8); keep[1:] = (np.maximum(st[1:, cv2.CC_STAT_WIDTH], st[1:, cv2.CC_STAT_HEIGHT]) >= min_area) * 255
        ink = keep[lab]
    if thick > 1: ink = cv2.dilate(ink, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (thick, thick)))
    ink = cv2.resize(ink, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    return np.clip((ink - 0.15) / 0.3, 0, 1)


def _sat(img, s):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[..., 1] = np.clip(hsv[..., 1] * s, 0, 255)
    return cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)


def comic(up, size, levels=5, dot=7, offset=3, ink_thick=5, ink_th=30, ink=True, dot_k=0.55, gamma=1.0,
          poster=0.55, smooth=2, sigma=60, sat=1.35, paper=3.0, dot_lo=0.0, dot_hi=0.55, dot_keep=False, dot_soft=0.5, dot_L=0.62, dot_ramp=0.5, nodot=None):
    """poster: mức gom độ sáng thành bậc (0 = giữ chuyển màu mịn của phim); smooth/sigma: làm mịn giữ biên (ít → giữ chi tiết);
    sat: độ tươi; paper: nhiễu giấy. Bản "nhẹ tay" dễ nhìn: poster=0, smooth=1, sigma=25, sat=1.12, paper=0.
    Chấm bi: dot = khoảng cách chấm (px ở cỡ ra; ≥10 mới còn thấy sau khi YouTube nén), dot_lo/dot_hi = độ phủ chấm ở vùng
    sáng/tối, dot_keep = bù sáng phần nền giữa các chấm để chấm rõ mà hình không tối đi, dot_soft = độ nhòe mép chấm,
    dot_L = độ sáng mà trên đó không có chấm (chấm chỉ ở mảng tối), dot_ramp = độ rộng vùng chuyển từ không chấm → phủ tối đa."""
    w, h = size
    img = cv2.resize(up, (w, h), interpolation=cv2.INTER_AREA)
    sm = img
    for _ in range(smooth): sm = cv2.bilateralFilter(sm, 9, sigma, 9)
    lab = cv2.cvtColor(sm, cv2.COLOR_BGR2LAB).astype(np.float32)
    L = (lab[..., 0] / 255) ** gamma                                     # gamma < 1: nâng sáng vùng tối (cảnh đêm khỏi u ám)
    q = np.round(L * (levels - 1)) / (levels - 1)                       # bóng đổ phẳng từng bậc như tô cel
    lab[..., 0] = np.clip((poster * q + (1 - poster) * L) * 255 * 1.04 + 6, 0, 255)
    col = _sat(cv2.cvtColor(lab.astype(np.uint8), cv2.COLOR_LAB2BGR), sat).astype(np.float32)
    # chấm bi (Ben-Day) ở vùng tối/trung bình: nhân tối
    cov = np.clip(dot_lo + (dot_L - L) / dot_ramp, dot_lo, dot_hi) * (L < 0.94) * (L > 0.06)
    if nodot is not None: cov = cov * (1 - nodot)                       # nodot: vùng nhân vật / nhiều nét → không chấm bi
    dots = (screen(h, w, dot) < cov).astype(np.float32)
    if dot_soft: dots = cv2.GaussianBlur(dots, (0, 0), dot_soft)
    if dot_keep:                                                         # nền giữa chấm sáng lên đúng bằng phần chấm làm tối
        lift = cv2.GaussianBlur(cov * dot_k / np.maximum(1 - cov, 0.3), (0, 0), 2)[..., None]
        col = col * (1 + lift * (1 - dots[..., None])) * (1 - dots[..., None] * dot_k)
    else:
        col = col * (1 - dots[..., None] * dot_k)                        # dot_k: độ đậm chấm bi
    # lệch màu in: kênh đỏ/xanh lệch vài px
    if offset:
        b, g, r = cv2.split(col)
        r = np.roll(r, offset, axis=1); b = np.roll(b, -offset, axis=1)
        col = cv2.merge([b, g, r])
    if ink:
        ink_ = ink_lines(up, w, h, th=ink_th, thick=ink_thick)[..., None]     # nét viền: ink_thick (px ở ảnh x2) càng lớn càng đậm
        col = col * (1 - ink_) + 12 * ink_
    if paper:
        col = col + cv2.GaussianBlur(np.random.default_rng(5).normal(0, 1, (h, w)).astype(np.float32), (0, 0), 0.7)[..., None] * paper
    return np.clip(col, 0, 255).astype(np.uint8)


def retro(up, size, t=0.0):
    w, h = size
    img = cv2.resize(up, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    img = img ** 0.95
    # màu ấm, đen hơi tím, sáng hơi kem (kiểu phim/cel 90s)
    img = img * np.array([0.92, 0.98, 1.06]) + np.array([0.04, 0.01, 0.02]) * (1 - img)
    img = np.clip((img - 0.5) * 1.06 + 0.5, 0, 1)
    img = _sat((img * 255).astype(np.uint8), 1.12).astype(np.float32) / 255
    # quầng sáng (bloom) ở vùng sáng
    br = np.clip(img - 0.62, 0, 1)
    img = 1 - (1 - img) * (1 - cv2.GaussianBlur(br, (0, 0), 14) * 0.9)
    # lệch màu nhẹ ở mép
    b, g, r = cv2.split(img)
    r = np.roll(r, 2, axis=1); b = np.roll(b, -2, axis=1)
    img = cv2.merge([b, g, r])
    # vạch quét + hạt phim + viền tối
    yy = np.arange(h, dtype=np.float32)[:, None, None]
    img = img * (0.94 + 0.06 * (np.sin(yy * np.pi / 2.0) ** 2))
    rng = np.random.default_rng(int(t * 30) % 997)
    img = img + cv2.GaussianBlur(rng.normal(0, 0.035, (h, w)).astype(np.float32), (0, 0), 0.8)[..., None]
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    v = np.clip(1 - 0.35 * (((x - w / 2) / (w * 0.62)) ** 2 + ((y - h / 2) / (h * 0.62)) ** 2), 0.5, 1)[..., None]
    return np.clip(img * v * 255, 0, 255).astype(np.uint8)


def duotone(up, size, dark=(58, 28, 26), mid=(70, 120, 255), light=(220, 244, 252), dot=6):
    """dark/mid/light: màu BGR (mặc định xanh đêm → cam → kem)."""
    w, h = size
    img = cv2.resize(up, (w, h), interpolation=cv2.INTER_AREA)
    sm = cv2.bilateralFilter(img, 9, 50, 9)
    L = cv2.cvtColor(sm, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32) / 255
    L = np.clip((L - 0.08) / 0.84, 0, 1)
    d, m, l = (np.array(c, np.float32) for c in (dark, mid, light))
    a = L[..., None]
    col = np.where(a < 0.5, d + (m - d) * (a / 0.5), m + (l - m) * ((a - 0.5) / 0.5))
    # chấm bi chuyển giữa các mảng → chất in lụa
    cov = np.clip(1 - np.abs(L - 0.5) / 0.22, 0, 1) * 0.45
    dots = (screen(h, w, dot) < cov).astype(np.float32)[..., None]
    col = col * (1 - dots * 0.35) + d * dots * 0.35
    ink = ink_lines(up, w, h)[..., None]
    col = col * (1 - ink) + d * 0.5 * ink
    return np.clip(col, 0, 255).astype(np.uint8)


def neon(up, size):
    w, h = size
    img = cv2.resize(up, (w, h), interpolation=cv2.INTER_AREA)
    sm = cv2.bilateralFilter(img, 9, 60, 9)
    col = _sat(sm, 1.8).astype(np.float32)
    hsv = cv2.cvtColor(sm, cv2.COLOR_BGR2HSV)
    edges = np.maximum(ink_lines(up, w, h, thick=3), cv2.Canny(cv2.GaussianBlur(sm, (3, 3), 0), 40, 100).astype(np.float32) / 255)
    # màu nét = màu vùng xung quanh, sáng tối đa
    glowcol = cv2.GaussianBlur(col, (0, 0), 3)
    hv = cv2.cvtColor(np.clip(glowcol, 0, 255).astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
    hv[..., 2] = 255; hv[..., 1] = np.maximum(hv[..., 1], 150)
    lc = cv2.cvtColor(hv.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32)
    e = edges[..., None]
    base = col * 0.16                                                     # cảnh chìm trong tối
    glow = cv2.GaussianBlur(e * lc, (0, 0), 6) * 1.6 + cv2.GaussianBlur(e * lc, (0, 0), 2) * 0.8
    out = base + glow + e * lc * 0.9
    return np.clip(out, 0, 255).astype(np.uint8)


class Cel:
    """tô màu đều: làm mịn giữ biên → gom màu Lab về bảng k màu của cảnh (k-means, khởi động từ bảng khung trước nên
    màu không nhảy giữa các khung) → mảng màu phẳng; giữ một chút sáng tối gốc (shade) cho khỏi bẹt; nét mực đậm."""
    def __init__(self, size, k=18, shade=0.2, sat=1.35, ink_thick=9, ink_th=24, smooth=3,
                 outline=True, edge_de=48, edge_w=5, edge_min=80, simplify=1, flat="clean", comic_opts=None,
                 auto_exp=None, exp_max=2.4, black_lift=0.0, chroma_up=0.3, ink_min=0, dot_subject=None, dot_detail=0.0, ink_min_subj=30):
        self.ink_min = ink_min    # bỏ mẩu mực ngắn hơn ink_min px (ảnh làm nét) — trừ trong vùng nhân vật (giữ đủ viền)
        self.dot_subject = dot_subject   # mô hình tách nhân vật → nhân vật không bị chấm bi, giữ mọi nét viền
        self.dot_detail = dot_detail     # >0: vùng dày nét vẽ (nhân vật nhỏ ở xa, mặt) cũng không chấm bi
        self.ink_min_subj = ink_min_subj # trong vùng nhân vật vẫn bỏ hạt mực rất nhỏ (tia năng lượng bị nhận nhầm là nhân vật)
        self.size, self.k, self.shade, self.sat = size, k, shade, sat
        self.ink_thick, self.ink_th, self.smooth = ink_thick, ink_th, smooth
        self.outline, self.edge_de, self.edge_w, self.edge_min, self.simplify = outline, edge_de, edge_w, edge_min, simplify
        self.comic_opts = comic_opts or {}
        self.auto_exp, self.exp_max, self.expo = auto_exp, exp_max, None   # cân sáng theo cảnh: độ sáng TB mục tiêu (0..1)
        self.black_lift, self.chroma_up = black_lift, chroma_up   # nâng điểm đen (bóng đen thành xanh đêm đậm), bù độ tươi khi nâng sáng
        self.flat = flat          # "palette": gom về bảng k màu | "clean": giữ màu gốc, khử nhiễu | "comic": màu truyện tranh chấm bi
        self.ema = None; self.pal = None; self.rng = np.random.default_rng(7)

    def _fit(self, X):
        sub = X[self.rng.choice(len(X), min(len(X), 24000), replace=False)]
        if self.pal is None:
            _, _, c = cv2.kmeans(sub, self.k, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5), 3, cv2.KMEANS_PP_CENTERS)
            self.pal = c
        for _ in range(3):                                   # vài bước Lloyd từ bảng cũ → bảng trôi chậm theo cảnh
            lab_ = self._assign(sub)
            for j in range(self.k):
                m = lab_ == j
                if m.any(): self.pal[j] = 0.6 * self.pal[j] + 0.4 * sub[m].mean(0)

    def _assign(self, X):
        d = (X[:, None, :] - self.pal[None, :, :]) ** 2
        return (d[..., 0] * 0.6 + d[..., 1] + d[..., 2]).argmin(1)     # độ sáng nhẹ ký hơn sắc màu → ít vệt sọc ở dải chuyển

    def __call__(self, up):
        w, h = self.size
        if self.ema is None: self.pal = None; self.ema = 0.0; self.expo = None   # cảnh mới → bảng màu, mức sáng mới
        if self.auto_exp: up = self._expose(up)
        img = cv2.resize(up, (w, h), interpolation=cv2.INTER_AREA)
        hw, hh = w // 2, h // 2
        sm = cv2.resize(img, (hw, hh), interpolation=cv2.INTER_AREA)
        for _ in range(self.smooth): sm = cv2.bilateralFilter(sm, 9, 40, 7)
        lab = cv2.cvtColor(sm, cv2.COLOR_BGR2LAB).astype(np.float32)
        X = lab.reshape(-1, 3)
        self._fit(X)
        q = self.pal[self._assign(X)].reshape(hh, hw, 3)
        q = np.clip(q, 0, 255).astype(np.uint8)
        for _ in range(self.simplify): q = cv2.medianBlur(q, 7)       # gộp mảng vụn → mảng lớn, liền
        qe = q.copy(); q = q.astype(np.float32)
        q[..., 0] = ((1 - self.shade) * q[..., 0] + self.shade * lab[..., 0]) * 1.04 + 6     # sáng tươi như kiểu comic
        subj = subject_mask(img, self.dot_subject) if self.dot_subject else None
        ink_all = ink_lines(up, w, h, th=self.ink_th, thick=self.ink_thick)
        if self.flat == "comic":                             # tô màu kiểu truyện chấm bi (comic) + nét/viền đen dày của Cel
            nodot = subj
            if self.dot_detail:                              # mật độ nét vẽ: nhân vật nhiều nét, mảng tối của nền phẳng
                dens = cv2.GaussianBlur(ink_all, (0, 0), 9)
                det = np.clip((dens - 0.05) / 0.10, 0, 1) * self.dot_detail
                nodot = det if nodot is None else np.maximum(nodot, det)
            col = comic(up, (w, h), ink=False, nodot=nodot, **self.comic_opts).astype(np.float32)
        elif self.flat == "clean":                             # màu gốc của phim (vốn đã tô phẳng), khử nhiễu nén giữ biên
            full = cv2.bilateralFilter(cv2.bilateralFilter(img, 7, 28, 5), 7, 28, 5)
            fl = cv2.cvtColor(full, cv2.COLOR_BGR2LAB).astype(np.float32)
            fl[..., 0] = fl[..., 0] * 1.04 + 4
            col = cv2.cvtColor(np.clip(fl, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
        else:
            col = cv2.cvtColor(np.clip(q, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
            col = cv2.resize(col, (w, h), interpolation=cv2.INTER_LINEAR)
        if self.flat != "comic": col = _sat(col, self.sat).astype(np.float32)
        ink = ink_lines(up, w, h, th=self.ink_th, thick=self.ink_thick, min_area=self.ink_min) if self.ink_min else ink_all
        if subj is not None and self.ink_min:                # nhân vật: giữ cả nét ngắn (viền nhân vật nhỏ ở xa)
            ink_s = ink_lines(up, w, h, th=self.ink_th, thick=self.ink_thick, min_area=self.ink_min_subj) if self.ink_min_subj else ink_all
            ink = ink * (1 - subj) + ink_s * subj
        if self.outline:
            e = self._edges(qe, w, h)
            if subj is not None: e = e * (1 - subj) + self._edges(qe, w, h, min_area=25) * subj   # nhân vật nhỏ: giữ viền ngắn
            ink = np.maximum(ink, e)
        ink = ink[..., None]
        return np.clip(col * (1 - ink) + 8 * ink, 0, 255).astype(np.uint8)

    def _expose(self, up):
        """cảnh tối (đêm, bóng đen) → nâng sáng theo đường cong 1-(1-L)^g: vùng tối/giữa sáng lên nhiều, vùng sáng gần như giữ;
        g tính từ độ sáng TB của cảnh, trượt chậm (EMA) trong cảnh → không nhấp nháy; khử nhiễu nén ở vùng tối trước khi nâng."""
        small = cv2.resize(up, (160, 150), interpolation=cv2.INTER_AREA)
        mu = float(cv2.cvtColor(small, cv2.COLOR_BGR2LAB)[..., 0].mean()) / 255 + 1e-3
        g = float(np.clip(np.log(1 - self.auto_exp) / np.log(1 - min(mu, 0.95)), 1.0, self.exp_max))
        self.expo = g if self.expo is None else self.expo * 0.85 + g * 0.15
        if self.expo <= 1.02: return up
        lab = cv2.cvtColor(up, cv2.COLOR_BGR2LAB)
        L = lab[..., 0]
        dark = L < 70
        if dark.any():
            Ls = cv2.bilateralFilter(L, 9, 20, 9); L = np.where(dark, Ls, L)
        Lf = L.astype(np.float32) / 255
        k = (self.expo - 1) / max(1e-3, self.exp_max - 1)                    # 0..1: cảnh càng tối càng nâng điểm đen
        Lo = 1 - (1 - Lf) ** self.expo
        Lo = self.black_lift * k + (1 - self.black_lift * k) * Lo
        lab[..., 0] = np.clip(Lo * 255, 0, 255).astype(np.uint8)
        cu = 1 + self.chroma_up * (self.expo - 1)                           # nâng sáng làm màu nhạt → bù sắc độ
        for c in (1, 2):
            lab[..., c] = np.clip((lab[..., c].astype(np.float32) - 128) * cu + 128, 0, 255).astype(np.uint8)
        return cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)

    def _edges(self, q, w, h, min_area=None):
        """nét viền đen ở ranh giới giữa các MẢNG MÀU PHẲNG có màu khác hẳn nhau (ΔE > edge_de): dải chuyển màu nhẹ (trời,
        cực quang) không bị viền; mảng vụn đã được gộp trước nên vùng nhiều chi tiết không rối; bỏ mẩu nét ngắn;
        nét dày đều edge_w px, đen đặc, mép khử răng cưa."""
        qf = q.astype(np.float32)
        d = np.zeros(q.shape[:2], np.float32)
        dx = np.sqrt(((qf[:, 1:] - qf[:, :-1]) ** 2).sum(-1)); dy = np.sqrt(((qf[1:] - qf[:-1]) ** 2).sum(-1))
        d[:, 1:] = np.maximum(d[:, 1:], dx); d[1:] = np.maximum(d[1:], dy)
        e = (d > self.edge_de).astype(np.uint8) * 255
        n, lab_, st, _ = cv2.connectedComponentsWithStats(e, connectivity=8)
        keep = np.zeros(n, np.uint8); keep[1:] = (st[1:, cv2.CC_STAT_AREA] >= (self.edge_min if min_area is None else min_area)) * 255
        e = keep[lab_]
        e = cv2.resize(e, (w, h), interpolation=cv2.INTER_LINEAR)
        e = cv2.dilate((e > 60).astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (self.edge_w, self.edge_w)))
        e = cv2.GaussianBlur(e, (0, 0), 0.8).astype(np.float32) / 255
        return np.clip((e - 0.15) / 0.45, 0, 1)


STYLES = dict(comic=comic, retro=retro, duotone=duotone, neon=neon)


def crisp(p, line=0.8, usm=0.8, clarity=0.25):
    """Đậm nét viền + rõ khối (từ #20): line = làm tối nét mảnh, usm = sắc cạnh (bỏ nhiễu li ti), clarity = tương phản vùng rộng.
    Có chặn sáng quanh cạnh → không viền trắng. Chỉ đụng độ sáng, giữ nguyên màu."""
    import cv2, numpy as np
    K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
    y = cv2.cvtColor(p, cv2.COLOR_BGR2YCrCb).astype(np.float32); L = y[..., 0].copy(); b = cv2.GaussianBlur(L, (0, 0), 0.8)
    ink = np.clip(cv2.morphologyEx(b, cv2.MORPH_CLOSE, K) - b - 6, 0, 60)
    d = L - cv2.GaussianBlur(L, (0, 0), 1.3); d = np.sign(d) * np.maximum(np.abs(d) - 1.0, 0)
    N = L + usm * np.clip(d, -28, 22) - line * ink + clarity * np.clip(L - cv2.GaussianBlur(L, (0, 0), 14), -40, 40)
    y[..., 0] = np.clip(np.minimum(N, cv2.dilate(L, K) + 10), 0, 255)
    return cv2.cvtColor(np.clip(y + 0.5, 0, 255).astype(np.uint8), cv2.COLOR_YCrCb2BGR)
