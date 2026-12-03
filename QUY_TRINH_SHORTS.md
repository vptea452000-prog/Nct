# Quy trình video ngắn (Shorts) — kênh Fact Fossil (trước là Fact Hóa Thạch; logo chữ trong video: FACTHOATHACH1509)

Chốt từ video "Trước khi khủng long thống trị Trái Đất" (12/2026).

## Chủ kênh gửi
1. **Video gốc** (file gốc tải về, dọc 9:16), **đã được chủ kênh gốc đồng ý** cho làm bản tiếng Việt.
2. **File nhạc** muốn dùng (mp3).
3. (Nếu có) yêu cầu riêng về câu chữ, độ dài.

## Claude làm
1. **Xem và dò chữ:** dò từng dòng chữ trên màn hình (vị trí, thời điểm hiện/tắt, kiểu chữ), điểm cắt cảnh, logo kênh gốc. Kiểm tra có lời đọc không (Whisper).
2. **Dịch tiếng Việt:** câu ngắn, giật gân, đúng nghĩa. Giữ kiểu viết hoa/thường như bản gốc.
3. **Thay chữ:** xoá chữ tiếng Anh trên từng khung (vá nền), vẽ chữ tiếng Việt cùng vị trí, cùng kiểu (trắng thường, đỏ in hoa có viền…) — `tools/doi_chu_video.py`.
4. **Đổi logo:** thay logo kênh gốc bằng **FACTHOATHACH1509**, cùng vị trí, cùng kiểu chữ xám mờ.
5. **Dựng theo nhịp nhạc mới:** bỏ nhạc và nhịp cũ, dò nhịp (BPM, phách, ô nhịp, chỗ nhạc mạnh lên) — `tools/edit_theo_nhac.py`:
   - mỗi dòng chữ đổi đúng đầu một ô nhịp, chữ bật vào khớp phách;
   - đoạn cao trào chuyển cảnh theo từng phách, có nhịp phóng nhẹ;
   - kết ở cuối ô nhịp, nhạc và hình mờ dần;
   - thiếu hình so với nhạc thì quay chậm vừa phải (~0,75×) hoặc báo chủ kênh gửi thêm cảnh.
6. **Kiểm tra** từng đoạn chữ, mép xoá chữ, logo trên nhiều nền, điểm cắt so với phách → gửi video + bảng chữ gốc/tiếng Việt.

## Lưu ý
- Chỉ làm khi chủ kênh xác nhận đã được kênh gốc cho phép. Khi đăng, ghi nguồn kênh gốc trong mô tả để có bằng chứng nếu bị Content ID nhận nhầm.

## Cập nhật (12/2026)
- **Chỉ làm bản tiếng Anh**, làm thật kỹ. Không làm bản tiếng Việt nữa trừ khi chủ kênh yêu cầu.
- Giọng văn mặc định: **thách thức, kéo bình luận** (kiểu TikTok). Nội dung giữ như bản gốc nhưng câu chữ viết lại hoàn toàn.
- Mỗi mục (mỗi loài) gồm: tên → quốc gia/thông tin → **dòng sự thật sốc** (vàng) → **câu bình luận cá nhân** (chữ nghiêng + emoji, kiểu "Honestly? I wouldn't last 5 seconds 💀") để gần gũi với người xem.
- Mỗi mục đủ dài để đọc hết (khoảng 4 ô nhịp), kết video bằng **câu hỏi kéo bình luận**.
- Dữ kiện trong dòng sự thật sốc phải kiểm tra, chọn mức an toàn.
- Cờ/biểu tượng gốc: dò theo nét chữ cao (loại sọc trắng của cờ), xoá cả lúc chữ gốc đang hiện mờ.
- **Chữ trên video không sát hai mép:** lề mỗi bên tối thiểu 12% chiều ngang; câu dài tự xuống dòng cân đối (`tools/text_layout.py`, đã gắn vào các công cụ dựng).
- **Khổ video ra luôn là dọc 9:16 (1080×1920)** cho Shorts. Video gốc khổ khác (vd 1080×1440) được đặt giữa, trên/dưới là nền mờ phóng từ chính cảnh đó; chữ và logo đặt theo khung hình gốc.
- **Lật ngang hình so với video gốc** (mặc định trong `tools/shorts_en.py`): con vật nhìn sang phải ở bản gốc thì bản của kênh nhìn sang trái. Chữ gốc được xoá trước khi lật, chữ mới viết sau khi lật nên không bị ngược. Lưu ý kiểm tra cảnh có chữ/biển hiệu/logo vẽ sẵn trong hình (sẽ bị ngược) — xoá hoặc che nếu cần.
- **Xoá chữ gốc tự nhiên:** vá bằng `tools/smart_fill.py` (nền + chi tiết mượn từ vùng lân cận, khử bóng đổ, hoà liền mép). Nếu kênh gốc dùng chữ có bóng đổ đậm, bật **dải kính mờ** (`FROST_BAND`) sau phần chữ để che sạch hoàn toàn.
- **Vá chữ bằng LaMa** (AI vẽ lại nền, chạy CPU): đặt `FILL = "lama"` + `MASK_GROW` đủ rộng để bao trọn bóng đổ chữ gốc. `tools/lama_video.py` chỉ chạy LaMa ở khung chính (mỗi 5 khung + đầu/cuối mỗi đoạn), khung giữa dịch theo chuyển động máy quay và cân màu theo viền → nhanh ~5 lần. Mô hình: `/root/models/lama_fp32.onnx` (Carve/LaMa-ONNX trên Hugging Face, cần `pip install onnxruntime`).
- **Cắt cảnh đúng tiếng nhấn của nhạc, không cắt theo lưới 4 phách mặc định**: trước khi lên PLAN, đo độ nhấn từng phách (trống + âm trầm + onset) và xem tiếng nhấn rơi vào phách nào. Nhiều bản nhạc nhấn theo cặp "dum-dum" lệch khỏi phách 0 của ô nhịp (ví dụ phách 10,11 · 14,15…); cắt ở phách lặng sẽ nghe lệch nhịp. Cắt cảnh ở tiếng nhấn thứ nhất, tiếng thứ hai dùng "cắt zoom" (`PUNCH` trong cấu hình: cùng cảnh nhảy cận hơn). Chữ mới cũng hiện đúng các phách nhấn. Sau khi dựng, dò lại điểm cắt so với phách (lệch ≤0,05 s).
- **Lưu đệm bản đã xoá chữ**: chạy `python3 tools/shorts_en.py <cfg> <src> <nhạc> /dev/null clean` một lần → `<src>_clean.mp4`; các lần dựng sau tự dùng file này, chỉnh nhịp/chữ chỉ mất ~15–20 phút thay vì chạy lại LaMa.
