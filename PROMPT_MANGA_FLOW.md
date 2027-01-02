# Câu lệnh (prompt) "manga chuyển động" cho Google Flow (Veo)

Viết bằng tiếng Anh vì Veo hiểu tiếng Anh tốt nhất. Dùng chế độ **Frames to Video** (tải khung manga lên làm khung đầu), mỗi đoạn 8 giây.

## 1. Mẫu chung — làm sống một khung manga có sẵn

```
Animate this manga panel as a high-quality anime motion comic. Keep the exact original black-and-white ink art style, screentone shading, line weight and composition — do not redraw, recolor or change any character design.
Motion: [MÔ TẢ CHUYỂN ĐỘNG CỦA NHÂN VẬT — chậm, rõ, 1–2 hành động].
Secondary motion: hair and clothes flowing in the wind, subtle breathing, drifting dust and ink particles, speed lines pulsing softly in the background.
Camera: slow cinematic push-in with gentle parallax between foreground, character and background layers. No shaking, no cuts.
Style: limited animation like a premium anime opening, 2D hand-drawn look, crisp black ink lines, paper texture, dramatic lighting.
Audio: [ÂM THANH], no dialogue, no music with lyrics.
Avoid: 3D render look, photorealism, color, morphing faces, extra limbs, text changes, flickering, warping lines.
```

## 2. Thử ngay với khung Luffy đánh trống

```
Animate this manga panel as a high-quality anime motion comic. Keep the exact original black-and-white ink art style, screentone shading and composition — do not redraw or recolor.
Motion: the white-haired character bounces joyfully in mid-air to a drum rhythm, laughing with mouth wide open, his raised arm swinging the drumstick down on each beat, his cloud-like white hair and flame-shaped clothes rippling. The two giants on the ship below look up and sway slightly.
Secondary motion: the large Japanese sound-effect letters pulse gently with each drum beat, white lightning bolts flicker softly, small music notes float upward.
Camera: slow push-in toward the laughing character with gentle parallax, no shaking.
Style: 2D hand-drawn anime, crisp black ink lines, screentone texture, paper grain.
Audio: rhythmic festival taiko drums "don don, ka ka", joyful energy, no dialogue.
Avoid: color, 3D look, morphing face, changing the text, flicker.
```

## 3. Cho video lịch sử — tạo cảnh mới từ chữ (Text to Video)

```
Black-and-white Japanese manga style animation, bold expressive ink lines, screentone shading, dramatic shonen action composition.
Scene: [CẢNH — ví dụ: Napoleon in his grey coat and bicorne hat sits on a drum on a hill at Borodino, 1812, watching the battle through smoke; behind him generals in Napoleonic uniforms argue and point at the battlefield].
Motion: [CHUYỂN ĐỘNG — ví dụ: smoke rolls across the valley, flags snap in the wind, Napoleon slowly lowers his telescope with a grim expression].
Camera: [slow push-in / low angle tilt up / slow pan left to right], gentle parallax, no shaking.
Historically accurate uniforms and weapons of [năm, quân đội].
Style: premium anime motion comic, limited animation, crisp ink lines, occasional red-orange accent color only for fire and explosions, paper texture.
Audio: [tiếng gió, đại bác xa, ngựa hí…], no dialogue, no music with lyrics.
Avoid: photorealism, 3D render, modern objects, text, watermark, morphing faces, extra fingers.
```

## Mẹo
- Mỗi đoạn chỉ 1–2 hành động chính, viết chậm và rõ ("slowly", "gently") thì Veo ít làm méo hình.
- Muốn nhân vật giống nhau giữa các cảnh: dùng **Ingredients** trong Flow (tải ảnh nhân vật làm thành phần), hoặc lấy khung cuối của đoạn trước làm khung đầu đoạn sau (**Extend / Jump to**).
- Video kênh dùng giọng đọc của chủ kênh: nên để **Audio** chỉ là tiếng động, không nhạc, không lời. Claude sẽ tự trộn âm và chèn hiệu ứng khi dựng.
- Xuất 16:9, 1080p. Gửi Claude file gốc tải từ Flow (không quay màn hình).
