"""Turn a still image into clean channel-style pixel art (16-bit look).

edge-preserving smooth -> area downscale to a coarse grid -> k-means palette (Lab)
-> ink lines taken from the source's own dark line-art, cleaned of specks
-> nearest-neighbour upscale.

  python3 tools/pixel_still.py IN OUT [grid_h=180] [colors=28] [ink_th=34] [sil=0]
"""
import sys
import numpy as np, cv2

INK = np.array([22, 8, 5], np.uint8)        # BGR of brand ink #050816


def pixel_still(img, grid_h=180, colors=28, ink_th=34, ink_frac=0.3, min_ink=4,
                sat=1.3, con=1.05, out_h=1080, seed=1, sil=0):
    h, w = img.shape[:2]
    gh = grid_h
    gw = round(w * gh / h)
    # work image at 4x grid so line detection sees real line widths
    work = cv2.resize(img, (gw * 4, gh * 4), interpolation=cv2.INTER_CUBIC if gh * 4 > h else cv2.INTER_AREA)
    sm = work
    for _ in range(2):
        sm = cv2.bilateralFilter(sm, 9, 40, 7)
    small = cv2.resize(sm, (gw, gh), interpolation=cv2.INTER_AREA).astype(np.float32)
    hsv = cv2.cvtColor(small.astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[..., 1] = np.clip(hsv[..., 1] * sat, 0, 255)
    small = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32)
    small = np.clip((small - 128) * con + 128, 0, 255).astype(np.uint8)
    # palette
    lab = cv2.cvtColor(small, cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float32)
    cv2.setRNGSeed(seed)
    _, lbl, cen = cv2.kmeans(lab, colors, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 50, 0.3), 4, cv2.KMEANS_PP_CENTERS)
    pal = cv2.cvtColor(cen.reshape(-1, 1, 3).astype(np.uint8), cv2.COLOR_LAB2BGR).reshape(-1, 3)
    q = pal[lbl.ravel()].reshape(gh, gw, 3)
    # clean single stray pixels: replace a pixel whose label differs from all 4 neighbours by the majority
    L = lbl.reshape(gh, gw)
    pad = np.pad(L, 1, mode="edge")
    nb = np.stack([pad[:-2, 1:-1], pad[2:, 1:-1], pad[1:-1, :-2], pad[1:-1, 2:]])
    lone = (nb != L).all(0)
    maj = np.where(nb[0] == nb[1], nb[0], np.where(nb[2] == nb[3], nb[2], nb[0]))
    L2 = np.where(lone, maj, L)
    q = pal[L2]
    # ink from source line-art
    g = cv2.cvtColor(work, cv2.COLOR_BGR2GRAY)
    bh = cv2.morphologyEx(g, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    line = ((bh > ink_th) & (g < 120)).astype(np.float32)
    frac = cv2.resize(line, (gw, gh), interpolation=cv2.INTER_AREA)
    ink = (frac > ink_frac).astype(np.uint8)
    n, cc, st, _ = cv2.connectedComponentsWithStats(ink, connectivity=8)
    keep = np.zeros(n, bool)
    keep[1:] = st[1:, cv2.CC_STAT_AREA] >= min_ink
    ink = keep[cc]
    if sil:   # silhouette: dark pixels bordering much brighter ones get ink (outline outside bright shapes)
        Lq = cv2.cvtColor(q, cv2.COLOR_BGR2LAB)[..., 0].astype(np.int16)
        p2 = np.pad(Lq, 1, mode="edge")
        mx = np.max(np.stack([p2[:-2, 1:-1], p2[2:, 1:-1], p2[1:-1, :-2], p2[1:-1, 2:]]), 0)
        ink |= (mx - Lq > sil) & (Lq < 110)
    q[ink] = INK
    s = out_h // gh
    return cv2.resize(q, (gw * s, gh * s), interpolation=cv2.INTER_NEAREST)


if __name__ == "__main__":
    a = sys.argv
    kw = {}
    if len(a) > 3: kw["grid_h"] = int(a[3])
    if len(a) > 4: kw["colors"] = int(a[4])
    if len(a) > 5: kw["ink_th"] = int(a[5])
    if len(a) > 6: kw["sil"] = int(a[6])
    out = pixel_still(cv2.imread(a[1]), **kw)
    cv2.imwrite(a[2], out)
    print(a[2], out.shape)
