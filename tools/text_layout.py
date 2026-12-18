"""Ngắt dòng chữ trên video: không để chữ sát hai mép (lề mỗi bên >= 12% chiều ngang), câu dài tự xuống dòng cân đối."""
MARGIN = 0.12


def max_width(W):
    return W * (1 - 2 * MARGIN)


def _best_split(words, fnt, k, extra):
    """Chia words thành k dòng sao cho dòng dài nhất ngắn nhất (quy hoạch động nhỏ)."""
    n = len(words)
    w = lambda i, j, last: fnt.getlength(" ".join(words[i:j])) + (extra if last else 0)
    best = {}
    def go(i, k_left):
        if k_left == 1:
            return w(i, n, True), [words[i:]]
        key = (i, k_left)
        if key in best:
            return best[key]
        res = (float("inf"), None)
        for j in range(i + 1, n - k_left + 2):
            rest, parts = go(j, k_left - 1)
            m = max(w(i, j, False), rest)
            if m < res[0]:
                res = (m, [words[i:j]] + parts)
        best[key] = res
        return res
    return go(0, k)


def wrap(lines, fnt, W, extra_last=0):
    """lines: các dòng mong muốn; dòng nào quá rộng thì tách cân đối. extra_last: bề rộng thêm ở dòng cuối (emoji/cờ)."""
    mw = max_width(W); out = []
    for idx, l in enumerate(lines):
        extra = extra_last if idx == len(lines) - 1 else 0
        words = l.split()
        if fnt.getlength(l) + extra <= mw or len(words) < 2:
            out.append(l); continue
        for k in range(2, len(words) + 1):
            m, parts = _best_split(words, fnt, k, extra)
            if m <= mw:
                break
        out += [" ".join(p) for p in parts]
    return out
