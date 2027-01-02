# Quy trình video ngắn (Shorts) — kênh Fact Fossil (logo chữ trong video: FACTFOSSIL)

## ⭐ QUY TRÌNH CHUẨN — làm theo video "One day in the Ice Age" bản v1 (chủ kênh duyệt 12/2026)
Mẫu cấu hình: `shorts/ice_age_day.py` · công cụ: `tools/shorts_en.py` · bản chốt: `ice_age_day_en_lama.mp4`.

1. **Nhận** video gốc (đã được kênh gốc cho phép) + file nhạc.
2. **Dò video gốc:** điểm cắt cảnh (`SHOTS`), từng đoạn chữ gốc (`TEXT_SEGMENTS`, `TEXT_BAND`), vùng logo kênh gốc (`WM_BOX`).
3. **Viết chữ tiếng Anh mới** giọng thách thức + bình luận cá nhân: mở bằng "POV…" → mỗi mục: dòng chủ đề (trắng đậm) → câu nỗi sợ trong ngoặc kép (đỏ nghiêng) → câu bình luận + emoji (vàng nghiêng) → kết bằng câu so sánh hài + **câu hỏi kéo bình luận** 👇. Lề ≥12%, tự xuống dòng.
4. **Xoá chữ + logo gốc bằng LaMa:** `FILL = "lama"`, `MASK_GROW = 71` (bao trọn bóng đổ chữ). Chạy một lần chế độ `clean` để lưu bản đã xoá chữ, các lần dựng lại chỉ mất vài phút.
5. **Lật ngang** hình (`FLIP = True`), khổ **1080×1920**, logo **FACTFOSSIL** chữ xám mờ ở chỗ logo cũ.
6. **Dựng theo nhịp nhạc mới** (librosa, `PLAN` theo phách): mở đầu 2 ô nhịp; mỗi mục 12 phách = 4 cảnh (2 + 2 + 4 + 4 phách), câu đỏ hiện ở phách +4, câu vàng ở phách +7; đoạn kết 8 phách; nhịp phóng nhẹ khi cắt + đẩy chậm; nhạc và hình mờ dần ở cuối. Độ dài < 60 giây.
6b. **Nhịp đều, chuẩn theo lưới BPM thật**: khớp lưới ô nhịp với onset để có BPM + thời điểm đầu ô nhịp chính xác (nhạc thường giữ nhịp tuyệt đối, cả ở đoạn lặng; lưới phách của librosa hay trôi ở đoạn lặng nên không dùng chỉ số phách ở đó). Cắt ĐỀU suốt video (vd mỗi 2 phách, ở phách 1 và 3), mỗi mục 1 hoặc 2 ô nhịp — không cắt lẻ 3/6 phách, không đổi kiểu cắt giữa chừng. Nhiều mục (12 loài): mỗi loài 1 ô nhịp, tên + quốc gia hiện ở phách 1, dòng vàng ở phách 2. Dùng `CUTS` với hàm `bar(k, phách)` (mẫu: `shorts/extinct_where_you_live.py`).
7. **Kiểm tra bằng máy trước khi gửi:** dò điểm cắt so với phách (lệch ≤0,05 s), **dò khung lóe** (hai lần nhảy hình cách nhau ≤3 khung = cảnh lóe "0,0001 giây" — phải bằng 0; `src_time` đã giữ khung cách mép cảnh gốc 1,5 khung), xem khung mẫu nhiều cảnh (vùng chữ cũ, logo), thời lượng, kích thước.
7b. **Kiểu Pixel 16-bit (BẮT BUỘC từ 12/2026, chủ kênh chốt):** mọi video Shorts mới dựng ở kiểu `16bit` (mặc định của `shorts_en.py`, ghi rõ `PIXEL = "16bit"` trong cấu hình). Kiểm tra thêm: chữ pixel rõ, không tràn lề, emoji hiện đúng.
7c. **Xử lý cảnh gốc bị mờ:** đo độ nét từng cảnh (phương sai Laplacian trên bản đã xoá chữ, vùng hình chính). Cảnh < ~12 là mờ:
   - Ưu tiên **thay** bằng cảnh khác rõ hơn của cùng con vật (bảng so kích thước cũng được, nhớ thêm vào `NOFLIP`).
   - Không có cảnh thay → **làm nét** bằng `SHARPEN = [(giây_đầu, giây_cuối), …]` (thời gian video gốc): Real-ESRGAN (`tools/esrgan_fx.py`, model `/root/models/esrgan/model.onnx` tải từ HuggingFace TheGuy444/Real-ESRGAN-ONNX) + tăng nét nhẹ + CLAHE (tương phản cục bộ, giúp cảnh tối/dưới nước). Tốn ~1,3 s/khung nên chỉ bật cho cảnh mờ.
8. **Gửi video** + gợi ý **3 tiêu đề, mô tả ngắn, hashtag**.

### Kiểu Pixel (khác hẳn video gốc) — mặc định 16bit
- Mặc định `16bit`; đổi bằng `PIXEL = "8bit" | "gb" | None` trong cấu hình, hoặc đối số `pixel=<kiểu>` khi dựng (`pixel=off` để tắt). Mã: `tools/pixel_fx.py`.
  - `16bit`: điểm ảnh 6 px, bảng 40 màu lấy từ chính video (k-means, cố định cả video → không nhấp nháy màu), viền tối theo cạnh, dither nhẹ.
  - `8bit`: điểm ảnh 9 px, 16 màu kiểu máy game cổ điển, dither Bayer rõ.
  - `gb`: điểm ảnh 8 px, 4 sắc xanh lá kiểu Game Boy.
- Áp dụng sau khi xoá chữ/lật/zoom, trước khi viết chữ → lưới điểm ảnh đứng yên khi zoom.
- Chữ: font **Press Start 2P** (`fonts/`, lưới 8 px gốc, phóng nguyên lần → nét vuông đều), viền đen cứng + bóng đổ, hiện dần kiểu đánh máy. Emoji cũng được hạ thành pixel. Logo FACTFOSSIL bằng font pixel.
- Tinh chỉnh: `PIXEL_OPTS = dict(block=…, colors=…, dither=…, outline=…)`, `PIXEL_TEXT_SCALE`, `PIXEL_FONT = "ps" | "silk"`.
- **Kiểu PixelBeat chốt (12/2026): "pixel đậm + thanh máu".** `PIXEL_OPTS = dict(block=7, colors=32, dither=0.0, outline=0.0, sat=1.4, con=1.02, gamma=0.84)` — khối 7 px, 32 màu phẳng, **không viền đen, không dither**, màu tươi + sáng (gamma < 1). Lịch sử chủ kênh chê: khối 6 + dither (nhiễu, khó nhìn) · tăng tương phản/gamma > 1 (tối) · viền đen nét mực (pixel đen dày đặc) · khối 3 px (không còn giống pixel).
  Thanh máu pixel (`HUD`, thiết kế riêng của kênh, không chép giao diện game) thay bảng tên, kể diễn biến trận: `HUD = dict(y=372, bars=[dict(side="left", names=[(t, tên)], keys=[(t, hp)], glow=[(t0, t1)]), dict(side="right", name=…, keys=…, ko=t)])` — máu tụt nhanh đúng lúc trúng đòn (2 mốc cách ~0,3 s), `glow` = nhấp nháy xanh "BOND!", `ko` = hiện "FAINTED". Chữ meme đưa lên `top = 190` để chừa chỗ thanh máu.

---
## Lịch sử các lần chốt trước (tham khảo)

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
- **Kiểm tra nhịp trên file tải về**: xem thử trên trình phát trong app có thể bị trễ tiếng, dễ tưởng lệch nhịp — dò điểm cắt so với phách bằng máy (lệch ≤0,05 s là đúng). Nếu cần cắt theo tiếng nhấn riêng, cấu hình hỗ trợ `CUTS = [(giây, cảnh), …]` và `PUNCH` (cắt zoom).
- **Lưu đệm bản đã xoá chữ**: chạy `python3 tools/shorts_en.py <cfg> <src> <nhạc> /dev/null clean` một lần → `<src>_clean.mp4`; các lần dựng sau tự dùng file này, chỉnh nhịp/chữ chỉ mất ~15–20 phút thay vì chạy lại LaMa.
- **Cảnh có chữ in sẵn trong hình** (bảng so sánh kích thước, chú thích…): liệt kê vào `NOFLIP` để giữ nguyên chiều, chữ không bị ngược; các cảnh khác vẫn lật.
- **Vá lại một đoạn**: `... /dev/null clean=<giây_đầu>-<giây_cuối>` chỉ chạy LaMa cho đoạn đó, phần còn lại giữ từ bản đã xoá chữ. Mỗi câu chữ gốc phải là một đoạn riêng trong `TEXT_SEGMENTS` (hai câu nối tiếp ở cùng chỗ mà gộp chung thì mặt nạ sẽ hụt). Chữ quốc gia có cờ emoji: thêm phần tử thứ 5 = độ rộng phủ thêm bên phải; chữ in sẵn trên tranh: phần tử thứ 5 = (x0, x1) phủ cả khối.

---
## Kênh PixelBeat (edit phim hoạt hình Pokémon kiểu Pixel 16-bit, theo nhịp nhạc) — 12/2026
Mẫu cấu hình: `shorts/pb_legendary_team.py` · bộ nhận diện: `brand/pixelbeat/` (`tools/pixelbeat_brand.py`).
- `CHANNEL = "PIXELBEAT"`, logo chữ pixel ở dải dưới (`CHANNEL_Y ≈ 1800`), `PIXEL = "16bit"`.
- Video gốc thường đã 9:16 với hình nằm giữa viền đen → `CROP = (x0, y0, x1, y1)` lấy vùng hình thật (cắt bớt 2 bên cho hình to hơn).
  Watermark nằm sát viền đen thì **cắt bỏ luôn dải đó** bằng CROP (LaMa vá sát viền đen sẽ ra vệt tối).
- Video 60 khung/giây: `SRC_FPS = 60`. **`SHOTS` phải liệt kê MỌI điểm chuyển cảnh/chớp** (dò tự động) — LaMa dựa vào đó để không trộn mảng vá giữa hai cảnh; thiếu thì chậm gấp nhiều lần và có thể lem.
- **Caption đứng yên cả video (meme "Who was bro feeling like…") → KHÔNG che cả khối chữ nhật.** Khối lớn làm nhân vật đi qua bị LaMa vẽ nhoè (Celebi, Jirachi mất mặt). Làm 2 bước:
  1. `MASK_MODE = "static"`, `STATIC_SD = 40`, `MASK_GROW = 25` (phần tử thứ 5 vẫn là (x0, x1) của khối): `tools/static_mask.py` tìm điểm ảnh gần như không đổi theo thời gian = nét chữ → mặt nạ chỉ phủ nét chữ + viền (~40% khối), nền giữa các chữ giữ hình thật. Chạy `clean` như thường (~55 phút cho 30 s video 60 fps).
  2. `python3 tools/flow_fill.py <src> <src_clean.mp4> <ra.mp4> <cfg>` (~5 phút): lấy hình THẬT từ khung lân cận cùng cảnh theo optical flow cho phần dưới nét chữ (mắt Jirachi lộ ra ở khung khác…), có 2 lớp chặn flow sai: độ khớp quanh chữ (`ERR_TH`) và không đưa vào màu tối/sáng hơn mọi thứ xung quanh (`FF_KWIN`=71). Chép kết quả đè `src_clean.mp4` rồi dựng.
  Giới hạn: chỗ chưa từng lộ ra ở bất kỳ khung nào thì vẫn là LaMa đoán. Tốt nhất là xin/tìm clip gốc không chèn chữ.
- Dựng: mỗi cảnh 2 phách; dàn cảnh hay nhất → "twist"/punchline ở cuối. Chữ meme ở dải trên (TOP ~150–250), **bảng tên Pokémon** chữ pixel dưới khung hình (đổi tên đúng lúc nhân vật thật sự xuất hiện).
- Cảnh tối (ban đêm): `SHARPEN` để có CLAHE làm sáng chi tiết.
- **Kiểm tra lóe hình cho phim hành động:** dò theo chênh lệch điểm ảnh sẽ báo nhầm (sét, cháy nổ, máy quay lia). Dùng histogram màu (HSV): khung lạc (khác cả khung trước lẫn sau trong khi 2 khung ngoài giống nhau) = 0, và 2 khung trước/sau mỗi điểm cắt phải giống cảnh của mình.
- Rủi ro bản quyền đã báo chủ kênh (Content ID, claim, gậy) — không làm theo hướng cố tình né nhận diện.

---
## 🆕 RayquazaMG — KIỂU HIỆN HÀNH TỪ #10 (chủ kênh chốt 20/12/2026, thay mọi kiểu trước) — ÁP DỤNG CHO MỌI VIDEO SAU
Chủ kênh xem bản #10 "vivid" và dặn: "Những video sau làm thêm style này nhé". Video mới: chép `shorts/se_greninja_blastoise.py` (SCENES)
+ `shorts/vivid_se_greninja_blastoise.py` (kiểu hình + chữ bình luận) thành file độc lập rồi sửa; nhớ kiểm tra cờ xoay của video gốc.
**Không vẽ lại nữa (bỏ truyện tranh / chấm bi / pixel).** Chỉ làm so với video gốc:
1. **Đậm màu + nét:** `STYLE = "vivid"` trong `tools/manga_video.py` — CLAHE nhẹ (chi tiết/nét), tương phản 1.06, bão hoà 1.3,
   nhân vật đậm thêm (`subject = dict(sat=1.35, val=0.92)`, tách nền isnet-anime + u2netp); ESRGAN nửa độ phân giải + `SHARPEN = 0.6`.
2. **Nhanh/chậm từng cảnh** (0.85–1.2; từ #11 làm mượt bằng bước 4) + **cắt đoạn thừa** — `SCENES` như #8–#10.
3. **Chữ = lời bình luận viên trận đấu** (play-by-play, tiếng Anh, Bangers): mỗi cảnh 1–2 dòng kể đúng diễn biến
   ("AND WE'RE UNDERWAY!", "WHAT A DODGE!", "UNBELIEVABLE!", "IT CONNECTS!!!", "… WINS IT!"), ≤ ~24 ký tự/dòng.
Bố cục giữ nguyên (hình đủ ngang ở giữa, nền mờ, @RayquazaMG), video câm, chủ kênh tự ghép nhạc.
Mẫu: `shorts/vivid_se_greninja_blastoise.py`. Lưu ý: hình càng giống gốc thì càng dễ bị Content ID nhận ra — vẫn ghi nguồn đầy đủ.
- **Nguồn (chủ kênh dặn 22/12/2026):** mọi video trận chiến đều là **fan animation** → mô tả luôn ghi "Original animation: fan-made", không hỏi lại nguồn; thấy tên tác giả trên hình thì ghi thêm tên.
4. **🆕 TỪ #14: DỰNG THẲNG 60 KHUNG/GIÂY TỪ NHỊP VẼ THẬT, FILE NHẸ (chủ kênh duyệt 22/12/2026 sau đoạn thử 10 giây: "Áp dụng từ #14").**
   Lý do: phim anime vẽ 24 hình/giây nhưng file gửi tới là 30 khung/giây (cứ 4 khung lặp 1 khung, dấu XXXX.) → khựng ~6 lần/giây; nội suy đè lên nhịp đó
   (cách của #11–#13) vẫn còn khựng. Cách mới bỏ khung lặp, trải đều thời điểm hình vẽ (`tools/cadence.py`), rồi RIFE tính từng khung đúng thời điểm
   trên phim gốc, đã nhân tốc độ cảnh. Đo trên cùng 10 giây của #13: khung lặp 13,4 % → 5,7 %, chỗ nhảy bước 15,4 % → 5,9 %; giữ đủ mọi hình vẽ khi tua nhanh.
   **Một lệnh:** `setsid nohup python3 tools/render_fast.py shorts/vivid_<tên>.py [preview]` → panels (làm nét + tô màu từng hình vẽ) → smooth (60 khung/giây +
   nền + chữ, CRF 22, trần 8M, nén một lần) → ghép → tự kiểm tra số khung, khung lặp, khung lạc → gửi `<OUT>_60fps.mp4` (~1 MB/giây).
   Bị ngắt thì chạy lại đúng lệnh. Sửa màu/cảnh → xoá `<OUT>_panels` và `<OUT>_d60`; chỉ sửa chữ → chỉ xoá `_d60`. Thời gian: ~3 giờ cho video 1 phút (CPU 4 lõi).
   **Chống giật (từ #16 bản sửa, tự động):** bỏ cả khung *gần giống* của file gốc, chia nhịp theo quãng đường di chuyển thật (`cadence.py`: `near_dup`, `flow_even`),
   máy quay lướt nhanh không còn bị nhầm là cắt cảnh (`soften`),
   nội suy ở nửa cỡ rồi áp lên hình đủ nét (`tools/rife_half.py`, nhanh hơn ~3 lần). Dựng xong luôn chạy `python3 tools/do_giat.py <OUT>_60fps.mp4` (~25 giây) → khung khựng/vọt phải chỉ còn vài %
   (bản cũ của #16: 10,7% / 5,5%); xem lại những giây nó báo xấu nhất.
   **🆕 TỪ #24: NHÒE CHUYỂN ĐỘNG (chủ kênh chọn 28/12/2026: "Chọn B đi, tôi thấy mượt hơn").** Mặc định `MOTION_BLUR = 0.5`, không cần ghi trong cấu hình (đặt 0 để tắt, vd. dựng lại video cũ đúng như trước) → pha nhanh có vệt nhòe theo hướng đi như máy quay, cảnh chậm vẫn nét.
- **Trước khi tách khung: xem `avg_frame_rate` của nguồn.** 60 thì lấy 1/2 khung (`select=not(mod(n\,2))`), 30 thì giữ nguyên (nguồn #27 là 30). Cảnh trong `_S` dài ít nhất 3 khung (cadence bỏ 1 khung ở hai đầu mỗi cảnh; cảnh 2 khung làm hỏng `plan`).
- **🆕 KHÔNG LÀM CHẬM CẢNH (chủ kênh 30/12/2026, về #26: "animation chậm tôi thấy hơi khựng, tăng tốc lên 1 tí cho mượt").** Nguồn chỉ có 14–23 hình vẽ/giây, cho chạy 0,88–0,95 là lộ khựng. Tốc độ mỗi cảnh = 23 / số hình vẽ mỗi giây của cảnh đó, kẹp trong 1,06–1,22; cảnh chớp (≤ 5 khung) để 1,0, đừng giữ đứng; cảnh cảm xúc tối thiểu 1,0.
   Đo trên #23 giây 15–22,5: độ nét còn khoảng 40–55 % (trung vị), chỉ số nhịp không đổi → chỉ là cảm giác mắt; mức 0,9 quá mờ. Đã thử và BỎ: đổi cỡ tính chuyển động (chênh < 1 %), làm dịu tốc độ qua từng hình vẽ (đo thật không mượt hơn).
   Mẫu cấu hình: `shorts/se_gardevoir_gengar.py` + `shorts/vivid_se_gardevoir_gengar.py` (cảnh có tên). Video dài hơn 1 phút: rút còn dưới 1 phút.
   KHÔNG xuất 90 khung/giây: YouTube chỉ phát tối đa 60, bị hạ xuống sẽ nhảy khung. KHÔNG quay chậm 2–4 lần (từng bị chê "siêu tệ").
   (`tools/smooth_fps.py` chỉ còn để làm mượt một file video có sẵn.)

5. **🆕 TỪ #14: LỜI BÌNH THEO MẠCH CẢM XÚC (chủ kênh dặn 22/12/2026: "bình luận trận chiến kiểu luồng cảm xúc vào, đừng kiểu máy móc").**
   Không dán nhãn từng cảnh ("SWATTED AWAY!", "GENGAR GOES GIANT!"). Viết như MỘT người đang xem mà không kìm được: háo hức → hét → lo → van xin ("PLEASE, GET UP!!")
   → vỡ oà ("YESSSS!!!") → thì thầm ("SHHH...") → im lặng (có cảnh KHÔNG chữ) → "FOUND YOU." → "COME OOOOON!!!" → lặng đi ở kết ("THEY STOPPED." / "THAT'S RESPECT.").
   Câu sau trả lời/nối câu trước, qua cả ranh giới cảnh ("...IS IT OVER?" → "NO. LUCARIO KNOWS."). Cỡ chữ = âm lượng giọng: thì thầm 84–92, thường 96–108, hét 116–150.
   Tìm cốt truyện của trận trước khi viết (ai bị dồn, lúc nào đảo chiều, kết có gì cảm động). Đặt chữ theo giây phim gốc bằng `at_src` / hàm `V(...)`.
   Mẫu: `shorts/se_greninja_lucario.py` + `shorts/vivid_se_greninja_lucario.py`.

## ⭐ Kênh RayquazaMG (trước: Super Effective!, PixelBeat) — QUY TRÌNH CHUẨN (chủ kênh chốt 12/2026)
**MẪU HIỆN HÀNH = video #6 Hoopa bản 3 (chủ kênh dặn "video sau làm theo workflow này"):**
`shorts/se_hoopa.py` (cắt cảnh: `_go(k, giây_đầu)` + `NO_STRETCH = True`, 6 lần cắt / 26 s) +
`shorts/comic_se_hoopa.py` (kiểu hình: `CAM = "frame"`, `ESRGAN_FULL = True`, `SHARPEN = 0.6`, `dot` 8,
`dot_subject` nhân vật không chấm bi, `ink_min` 70 / `ink_min_subj` 45) — video mới: **chép 2 file này rồi sửa**.
Tóm tắt bắt buộc: 30 khung/giây, tốc độ thật (không quay chậm, không RIFE); ít cắt, cắt trên phách mạnh; không bỏ cảnh hay;
khung máy đứng yên đặt sẵn (không zoom từ từ); chấm bi nhỏ chỉ ở mảng tối của NỀN; nhân vật sạch, giữ viền; nét như gốc.
Công cụ: `tools/manga_video.py` · chữ ký "@RayquazaMG" mờ ở đáy.

### Kiểu Pixel cho kênh RayquazaMG (bản thử #10, 12/2026)
`tools/manga_video.py` có `STYLE = "pixel"` (dùng `tools/pixel_fx.py`, bảng màu lấy mẫu 48 khung cả video, cố định). Mẫu:
`shorts/pixel_se_greninja_blastoise.py` — nạp cấu hình truyện tranh rồi chỉ đổi kiểu hình: `PIXEL_OPTS` pixel đậm đã chốt
(khối 7, 32 màu, không viền, không dither, sat 1.4, gamma 0.84), `ESRGAN = False`, `SHARPEN = 0`, chữ `FONT_FILE` Press Start 2P
cỡ 64/56 (bội số 8) ở top 250/340, `CHANNEL_SIZE = 32`. Dựng nhanh (~5 phút / 32 s) vì không làm nét.

### ⚠️ Kiểm tra cờ xoay của video gốc (bài học #10)
Video quay/tải từ điện thoại có thể lưu ngang 900x720 kèm cờ `rotation=-90` → thực ra là video DỌC 720x900 (4:5). OpenCV tự xoay,
nên CROP phải theo khung đã xoay. Luôn xem `ffprobe -show_entries stream_side_data` (rotation) và lấy mẫu khung bằng `cv2`
(không dùng contact sheet ffmpeg có `scale` cố định — sẽ bóp méo, che mất lỗi). `tools/manga_video.py` dừng nếu CROP vượt khung.

### 🔔 TỪ VIDEO #7: CHỈ CÓ VIDEO GỐC, KHÔNG CÓ NHẠC (chủ kênh tự ghép nhạc)
Chủ kênh chỉ gửi video gốc. Mình edit theo phong cách kênh (kiểu hình như mẫu Hoopa), **diễn biến dễ hiểu, không chuyển cảnh liên tục**,
rồi gửi **video câm** để chủ kênh tự ghép nhạc. Bỏ hết bước dò nhạc / lưới phách / MUSIC_OFFSET / kiểm tra lệch nhạc.
- Cấu hình cắt: `MUSIC = None` trong file kiểu hình (→ `tools/manga_video.py` xuất video không có rãnh âm thanh); thời gian tính bằng
  **giây**, không theo phách: `CUTS = [(giây_video, (giây_gốc_đầu, giây_gốc_cuối))]`, `NO_STRETCH = True`, `END`, `TAIL` (mờ dần cuối).
- **Kể chuyện:** giữ đúng thứ tự diễn biến của phim gốc (nguyên nhân → hành động → kết quả), mỗi đoạn giữ đủ dài để người xem hiểu
  chuyện gì xảy ra (thường ≥ 3–4 s, để phim chạy liền cả mạch). Chỉ cắt để bỏ đoạn thừa/rối (chớp nhanh, khung chuyển 1–2 khung,
  meme/logo/chữ của kênh đăng gốc, đoạn lặp) và cắt đúng **ranh giới cảnh tự nhiên** (chênh lệch khung), không cắt giữa động tác.
  Không bỏ cảnh hay. Không quay chậm, không vẽ thêm khung, 30 khung/giây.
- Chữ (TEXT) đặt theo giây, khớp từng mạch truyện: tiêu đề mở đầu → bình luận theo diễn biến → câu hỏi kéo bình luận ở cuối.
- Kiểm tra: số khung, khung lạc = 0, điểm cắt rơi đúng ranh giới cảnh, không có rãnh âm thanh.
- Gửi: video câm + **danh sách mốc giây các điểm cắt và cao trào** (để chủ kênh đặt nhịp/drop của nhạc vào đúng chỗ) + 3 tiêu đề,
  mô tả (ghi nguồn phim), hashtag.

### 🔔 Video gốc ĐÃ có nhạc + lyrics + thoại (từ video #7): xóa nhạc, giữ thoại, viết lại lyrics kiểu kênh
- **Tách giọng:** `pip install audio-separator audioread` → `audio-separator src.wav -m UVR-MDX-NET-Voc_FT.onnx --output_dir sep
  --model_file_dir /root/models/uvr` (~40 s cho 46 s; tải model từ GitHub) → dùng file `(Vocals)` làm `MUSIC` (`MUSIC_OFFSET = 0`).
  Kiểm tra lời bằng `faster-whisper` (model small, tiếng Anh, word_timestamps) → mốc giây từng câu thoại.
- **Xóa chữ cũ:** `pip install rapidocr-onnxruntime` → `tools/remove_lyrics.py ocr` rồi `clean` (đọc chữ từng khung, lấy hình thật
  từ khung lân cận, còn sót mới vá LaMa) → `SRC = clean.mp4`, `SRC_FPS = 30`. Thử vài khung trước (`clean 0.5,20.3`) xem quầng sáng
  của chữ đã hết chưa (PAD 60). Chữ đè mặt nhân vật suốt cả cảnh → chỉ vá gần đúng, báo chủ kênh.
- **Giữ nguyên mạch phim gốc** khi thoại chạy liền (cắt lại sẽ đứt câu). Lyrics viết lại = lời thoại bằng Bangers ở dải trên
  (hàm `L()` trong `shorts/comic_se_ash_legends.py`: dòng 1 hiện khi bắt đầu nói, dòng 2 hiện theo lời), lời dẫn màu vàng,
  câu kết là câu hỏi kéo bình luận. Mẫu: `shorts/se_ash_legends.py` + `shorts/comic_se_ash_legends.py`.
Nhận diện kênh: `assets/brand/supereffective/` (`tools/brand_pixel.py`). Ảnh tĩnh kiểu pixel: `tools/pixel_still.py`.

**Kiểu hình:** truyện tranh màu (comic, `STYLE = "comic"`), **hình đủ bề ngang nằm giữa khung dọc**, trên dưới là **cảnh mờ**
(`FULL = False`, `MARGIN = 0`, `BG = "blur"`; `BG = "black"` nếu chủ kênh muốn nền đen). KHÔNG dùng kiểu pixel cho video kênh này,
KHÔNG tràn khung dọc (chủ kênh chê mất chi tiết 2 bên). Chữ font Bangers ở dải nền phía trên (tiêu đề ~120, dòng bình luận ~96, top 200/328), không emoji, không thanh máu.

1. **Nhận** video gốc + mp3. Chép vào thư mục làm việc (`SE1_DIR`, mặc định trong scratchpad).
2. **Dò video gốc:** dải hình thật + chữ/logo kênh gốc (thường nằm ở viền đen hoặc sát mép → bỏ bằng `CROP`, giữ gần hết bề ngang);
   bảng cảnh có mốc giây (contact sheet), mọi điểm cắt/chuyển cảnh (chênh lệch khung). Tránh các khung chuyển cảnh/chớp 1–2 khung ở mép mỗi cảnh.
3. **Dò nhạc:** khớp lưới BPM thật với onset (chu kỳ phách + pha), tìm đầu ô nhịp và chỗ nhạc bùng lên (drop). Chọn `MUSIC_OFFSET` = đầu một ô nhịp sao cho drop rơi đúng lúc twist của video.
4. **Viết cấu hình cắt cảnh** (`shorts/se_<tên>.py`): `CUTS = [(beat(k), (giây_đầu, giây_cuối))]`, phim chạy liền đúng tốc độ thật, ít cắt (xem "TỐC ĐỘ THẬT + ÍT CẮT"), `END`, `TAIL`, `CROP`, `FLIP = False`.
   Cảnh vẽ 2 khung/lần chuyển động nhanh khi bị kéo chậm → `NOBLEND` (bản pixel) — bản comic không trộn khung nên không cần.
5. **Viết cấu hình kiểu hình** (`shorts/comic_<tên>.py`): `BASE` trỏ tới cấu hình bước 4, `TEXT` (giọng thách thức kiểu meme, kết bằng câu hỏi kéo bình luận), `PREVIEW`.
6. **Xem thử:** `python3 tools/manga_video.py shorts/comic_<tên>.py preview` (~2 phút) → xem `<OUT>_preview.jpg`; cảnh nào gần như đen/trống thì thay.
7. **Dựng:** `python3 tools/manga_video.py shorts/comic_<tên>.py` (ESRGAN_FULL + tách nhân vật: ~1–1,5 giờ cho 26 s — chạy nền `setsid nohup … > render.log &`, chờ bằng vòng `until grep -q "^ra:" render.log`).
8. **Kiểm tra bằng máy:** điểm cắt so với phách (≤0,05 s), khung lạc / hai lần nhảy hình cách ≤3 khung = 0 (trừ hiệu ứng có sẵn trong phim, ghi rõ khi gửi), nhạc lệch 0 ms (tương quan âm thanh).
9. ~~Làm mượt 60 khung/giây~~ — ghi chú cũ của #6; **từ #14 dùng cách dựng thẳng 60 khung/giây ở mục kiểu hiện hành phía trên.**
   (Công cụ cũ để tham khảo: `python3 tools/smooth_fps.py <OUT> <OUT_60fps>` (RIFE 4.9,
   ~45–60 phút): bỏ khung lặp của anime, chèn khung trung gian giữa hai hình vẽ; không chèn qua điểm cắt, chớp sáng, chuyển động
   quá nhanh.)
10. **Gửi** bản dựng (30 khung/giây, tốc độ thật) + 3 tiêu đề, mô tả (ghi nguồn phim), hashtag.

**Môi trường mới (container bị làm mới):** `pip install opencv-python-headless librosa soundfile "rembg[cpu]"`;
LaMa `/root/models/lama_fp32.onnx` (huggingface Carve/LaMa-ONNX), RIFE `/root/models/rife/rife49.onnx`
(huggingface yuvraj108c/rife-onnx, `rife49_ensemble_True_scale_1_sim.onnx`), ESRGAN `/root/models/esrgan/model.onnx` + `model.data` (huggingface TheGuy444/Real-ESRGAN-ONNX, thư mục `onnx/`).
**Bản quyền:** đã báo chủ kênh rủi ro claim; không lật hình / không làm theo hướng né nhận diện.

### Bổ sung sau góp ý video #4 (áp dụng cho các video sau)
- **Nhịp:** vào nhạc ở **phách mạnh đầu câu** (không vào giữa câu). Lập bản đồ nhấn theo nốt 1/16 trong đoạn nhạc dùng
  (onset + bass + cao tần), cắt đúng các nhấn mạnh và nhấn nghịch (vd 2.25, 4.5, 10.25 phách), không cắt trên phách yếu.
- **TỐC ĐỘ THẬT + ÍT CẮT (chốt sau video #6):** mọi cảnh chạy **đúng tốc độ thật**, **KHÔNG quay chậm, KHÔNG vẽ thêm khung**
  (bản quay chậm 2–4 lần + nội suy RIFE bị chủ kênh chê "siêu tệ"). **Đừng cắt liên tục** ("khó hiểu"): để phim chạy liền
  từng mạch dài (`_go(k, giây_đầu)` + `NO_STRETCH = True`), mình chỉ cắt khi cần bỏ đoạn thừa/rối (cú chớp nhanh, meme của
  kênh đăng gốc) hoặc nhảy tới cảnh chính — mỗi lần cắt rơi đúng phách mạnh / nhấn, cách nhau vài giây (video #6: 6 lần cắt / 26 s).
  Mạch phim dài nhiều cảnh → khung máy `"wide"` (như gốc). Hết nguồn ở cảnh kết thì giữ khung cuối trong đoạn mờ.
- **Nét viền đậm:** `STYLE_OPTS = {"ink_thick": 9, "ink_th": 26}`.
- **Máy quay (từ sau video #4): `CAM = "frame"`** — KHÔNG zoom/lia từ từ trong cảnh. Mỗi cảnh một khung đứng yên đặt sẵn từ đầu cảnh:
  cảnh "wide" giữ như bản gốc, cảnh "close" (×1.5–1.9) / "medium" (×1.25–1.4) quay gần hơn vào nhân vật (tách nền dò nhân vật;
  nhân vật cao hơn khung thì giữ phần đầu), xen kẽ theo `FRAME_PATTERN = ["wide", "close", "wide", "medium"]`.
  Chỉnh tay cảnh nào chưa đẹp: `FRAMING = [(beat(k), "wide"|"close"|"medium"|(z, tâm_x, tâm_y))]`. Xem lại kết quả dò ở `<OUT>_frame.json`
  (xóa file này nếu đổi cảnh cắt). `REUSE_TH = 0.3`. (`CAM = "smooth"` cũ: chủ kênh không muốn nữa.)
- **Từ video #8: mỗi phân cảnh một khung máy khác nhau** (chủ kênh muốn video khác bản gốc hơn): KHÔNG để cả video "wide".
  Liệt kê mốc giây đầu mỗi phân cảnh (chỗ phim gốc chuyển cảnh) vào `FRAMING`, xen kẽ "wide" / "close" / "medium"
  (cảnh hành động rộng, nhiều nhân vật → "wide"; cảnh 1–2 nhân vật nói thoại → "close"/"medium"), khung vẫn đứng yên trong cảnh.
  Không lật ngang hình (né nhận diện bản quyền — kênh không làm).
- **Từ video #8: tốc độ từng cảnh hơi khác nhau** — ghi thêm tốc độ vào cảnh trong `CUTS`: `(giây, (nguồn_đầu, nguồn_cuối), 1.15)`
  (nhanh hơn) hoặc `0.9` (chậm hơn). Chỉ lệch nhẹ 0.85–1.2: KHÔNG thêm khung/RIFE (chủ kênh chê), chậm hơn 0.85 sẽ thấy giật.
  Cảnh hành động/lướt nhanh → 1.1–1.2; cảnh đẹp/cao trào cần ngắm → 0.85–0.9; cảnh thoại → 1.0.
  Video giữ tiếng thoại gốc (MUSIC = voc.flac theo dòng thời gian gốc) thì KHÔNG đổi tốc độ, không cắt — tiếng sẽ lệch hình.
- Cảnh gốc tự nhấp nháy sáng → `DEFLICKER = [(giây_đầu, giây_cuối)]`.

### Kiểu chuẩn hiện tại: truyện màu rõ như phim gốc + CHẤM BI RÕ (đặc trưng kênh) + nét viền đen (từ video #4 bản 10)
- `STYLE = "cel"`, `STYLE_OPTS = {"flat": "comic", "ink_thick": 7, "edge_w": 4, "edge_min": 200, "ink_min": 70, "dot_subject": ("isnet-anime", "u2netp"), "ink_min_subj": 45, "auto_exp": 0.40,
  "exp_max": 2.0, "chroma_up": 0.15, "comic_opts": {"gamma": 0.9, "poster": 0.0, "smooth": 1, "sigma": 25, "sat": 1.12,
  "paper": 0, "offset": 0, "dot": 8, "dot_k": 0.5, "dot_lo": 0.0, "dot_hi": 0.42, "dot_keep": True, "dot_soft": 0.6,
  "dot_L": 0.45, "dot_ramp": 0.3}}`
- **Nét hơn + chấm bi nhỏ (góp ý video #6):** `ESRGAN_FULL = True` (làm nét từ ảnh gốc đủ độ phân giải rồi thu về,
  thay vì thu nửa trước; chậm ~4 lần), `SHARPEN = 0.6` (làm sắc nhẹ sau khi tô), chấm bi `dot` 8 (trước 12: chủ kênh thấy to quá).
- **Nhân vật KHÔNG chấm bi** (góp ý video #6: "nhân vật ở xa không đường viền mà còn chấm bi thì hết nhìn"): `dot_subject`
  tách nhân vật từng khung (isnet-anime bắt người/nhân vật anime, u2netp bắt Pokémon nhỏ ở xa; ~1 s/khung, nhớ đệm khung giữ) →
  trong vùng nhân vật không chấm bi và giữ cả nét viền ngắn (chỉ bỏ hạt < `ink_min_subj` 45 px); chấm bi chỉ ở mảng tối của NỀN.
- `ink_min` 70 (từ video #6): bỏ mẩu mực ngắn < 70 px → vân đá, tia năng lượng không còn lấm tấm hạt đen; viền nhân vật giữ nguyên.
- **Chấm bi là đặc trưng kênh, phải nhìn thấy rõ trên điện thoại:** khoảng cách chấm **8 px** (từ video #6; 12 px chủ kênh thấy to quá, 7 px bị YouTube nén mất),
  **chấm chỉ ở mảng tối** (độ sáng < `dot_L` 0.45; vùng có ánh sáng để sạch, `dot_lo = 0`), độ phủ tối đa 0.42 (cao hơn → dính thành ô bàn cờ), `dot_keep` bù sáng nền giữa chấm
  nên độ sáng trung bình giữ nguyên. Kiểm tra: thu ảnh về rộng ~360 px vẫn thấy rõ chấm.
- Nguyên tắc: **giữ chuyển màu và chi tiết của phim gốc** (không gom sáng thành bậc: `poster = 0`; khử nhiễu nhẹ 1 lần),
  chỉ thêm nét đen + viền dáng + chấm bi (rõ nhưng không làm tối); độ tươi tăng nhẹ (1.12), không lệch màu RGB.
- Cân sáng theo cảnh (`auto_exp` 0.40, g ≤ 2.0): cảnh đêm/vũ trụ được nâng vừa phải, cảnh sáng giữ nguyên.
- Kiểm tra: đặt cạnh phim gốc cùng thời điểm — phải **rõ ít nhất bằng bản gốc** (mặt nhân vật, vầng sáng, bầu trời không loang).
- Người xem đã chê: tối/khó nhìn (chấm bi đậm 0.55 + nét 11 + viền 6), gom màu loang lổ (flat="palette"), màu sạch không chấm bi
  (flat="clean"), nâng điểm đen (bạc màu), chấm bi quá nhạt/nhỏ (bản 8: dot 7, dot_k 0.2 → gần như không thấy),
  chấm cả ở vùng sáng (bản 9: chủ kênh chỉ muốn chấm ở mảng tối), và bản 7 (gom sáng 7 bậc + gamma 0.7 + tươi 1.35 + cân sáng mạnh 3.2):
  sáng nhưng **kém rõ hơn bản gốc** — chuyển màu thành mảng loang, mặt bị bết, màu hồng gắt.

## Chữ phong phú (chủ kênh yêu cầu 31/12, từ #30)
- Chữ to, nhiều vị trí, nhiều kiểu chữ, KHÔNG che nhân vật. Khai `CHU` + `CHU_JSON` trong cấu hình (mẫu: `shorts/vivid_se_cubone_mom2.py`), không dùng `TEXT`.
- Mỗi giọng một font (bảng `GIONG` trong `tools/xep_chu.py`): diu = Caveat Brush, noi = Luckiest Guy, het = Bangers, don = Knewave, ma = Creepster, gian = Permanent Marker, cung = Anton.
- `python3 tools/xep_chu.py mask <cấu hình>` (dò nhân vật, ~2 phút) → `xep` (tự chọn chỗ, ~20 giây) → xem `<SP>/chu0.jpg, chu1.jpg` và `chu_ky.jpg` (đầu/giữa/cuối của câu chạm nhân vật) → câu nào nhỏ hoặc che mặt thì đặt tay `dict(at=(x, y), size=…)`.
- Chừa góc trên phải và mép phải (nút + tiêu đề YouTube Shorts che). Chạy `xep` TRƯỚC khâu smooth; sửa chữ xong chỉ xoá `_d60`.
- Đang dựng hình (panels) thì chỉ chạy `mask` HOẶC `xep`, không chạy cùng lúc: máy 16 GB sẽ hết bộ nhớ và mất tiến trình dựng.

### Nguồn 720p bị vỡ ô vuông (từ #32)
- Trước khi dựng, xem kỹ cảnh nhiều lá, nước, lửa: nguồn nén mạnh hay vỡ thành ô vuông, làm nét sẽ phóng to luôn cả ô.
- Chạy `python3 tools/khu_khoi.py src_goc.mp4 src_raw.mp4 a-b[:dốc] ...`: cả video khử nhẹ, các đoạn khung a-b khử mạnh mà vẫn giữ viền nhân vật.
- Cảnh nền rừng rậm: bộ dò nhân vật hay nhận nhầm nền → chữ tự xếp bị nhỏ; đặt tay bằng `dict(at=…, size=…)` rồi xem `chu_ky.jpg`.

## Xin bản gốc nét trước khi dựng (rút từ #32)
Nguồn 720p bị nén: làm nét xong vẫn mềm (điểm 286). Cùng trận đó, bản 1080p 24 khung/giây (`…_1080p.mp4`, tải thẳng từ Reels) nét hơn hẳn mà không cần khử ô vuông. File 720p, hoặc có logo bị cắt mép / lật gương = bản người khác đăng lại → báo chủ kênh xin bản 1080p TRƯỚC khi dựng.
Nguồn 24 khung/giây: khai `SRC_FPS = 24`, số khung trong `_S` và `CHU` đều theo khung của nguồn (`xep_chu.py` tự đổi ra giây).
