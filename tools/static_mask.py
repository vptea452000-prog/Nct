"""Mặt nạ đúng HÌNH CHỮ cho dòng chữ đứng yên suốt một đoạn (caption, watermark dán cố định).
Điểm ảnh thuộc chữ gần như không đổi qua các khung, còn nền (anime chạy) thay đổi liên tục → độ lệch chuẩn theo thời gian
thấp = chữ. Mặt nạ này chỉ phủ nét chữ + viền (≈40% diện tích khối), phần nền giữa các chữ giữ nguyên hình thật,
nên LaMa / flow chỉ phải vá những nét mảnh thay vì đoán cả một khối chữ nhật (khối lớn → nhân vật đi qua bị nhoè)."""
import numpy as np, cv2


def static_text_mask(src, rect, t0, t1, shape, sd_th=40, grow=25, pad=14, step=6):
    """rect = (x0, y0, x1, y1) khối chứa chữ; trả về mask uint8 (0/255) cỡ `shape` (h, w)."""
    x0, y0, x1, y1 = rect
    h, w = shape
    X0, Y0, X1, Y1 = max(0, x0 - pad), max(0, y0 - pad), min(w, x1 + pad), min(h, y1 + pad)
    cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS)
    a, b = int(t0 * fps), int(t1 * fps)
    cap.set(cv2.CAP_PROP_POS_FRAMES, a)
    st = []
    for fi in range(a, b):                            # đọc tuần tự (seek từng khung với video 60 fps hay trả None)
        ok, f = cap.read()
        if not ok:
            break
        if (fi - a) % step == 3:
            st.append(f[Y0:Y1, X0:X1].astype(np.float32))
    full = np.zeros((h, w), np.uint8)
    if len(st) < 8:
        full[y0:y1, x0:x1] = 255; return full
    sd = np.array(st).std(0).max(-1)
    g = cv2.morphologyEx((sd < sd_th).astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    full[Y0:Y1, X0:X1] = g * 255
    return cv2.dilate(full, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (grow, grow)))
