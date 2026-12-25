---
name: pixel-art-studio
description: Vẽ pixel art cho game bằng hai bộ máy có sẵn (claude-pxl và Pixelbolt). Dùng khi người dùng yêu cầu vẽ pixel, sprite, nhân vật, NPC, quái vật, vật phẩm, icon, tilemap, gạch lát nền tự khớp nối (autotile), animation (đi, chạy, đánh), hiệu ứng game (lửa, khói, nổ, phép thuật, nước), cảnh môi trường, hoặc sprite sheet. Use for any pixel art, sprite, tileset, animation or game-effect request.
---

# Pixel Art Studio

Hai bộ máy vẽ pixel đã cài sẵn, chạy bằng Node (máy này: Node 24, đạt yêu cầu):

| Máy | Thư mục (tuyệt đối) | Chạy bằng |
|---|---|---|
| **claude-pxl** | `C:/Users/ADMIN/.claude/pixel-engines/claude-pxl` | `node C:/Users/ADMIN/.claude/pixel-engines/claude-pxl/bin/pxl.js <lệnh>` |
| **Pixelbolt** | `C:/Users/ADMIN/.claude/pixel-engines/Pixelbolt` | `node C:/Users/ADMIN/.claude/pixel-engines/Pixelbolt/bin/pixelbolt.js <lệnh>` |

Ở dưới, `PXL` = lệnh claude-pxl, `PB` = lệnh Pixelbolt. Luôn dùng đường dẫn tuyệt đối vì skill chạy được từ bất kỳ dự án nào. Cập nhật máy: `git pull` trong từng thư mục (claude-pxl chạy thêm `npm install`).

Tài liệu cú pháp nằm trong `references/` cạnh file này (đọc khi cần, đừng đọc hết):
- `references/claude-pxl/` : `SKILL.md` (quy trình + mẫu), `reference.md` (toàn bộ cú pháp), `lighting.md` (ánh sáng/bóng), `README.md`.
- `references/pixelbolt/` : `SKILL.md` (quy trình + bảng "bắt đầu từ đâu"), `agent-quick-start.md`, `agent-craft.md`, `agent-guide.md`, `art-workflow.md`, `game-integration.md`, `wave-effects.md`, `modules.md`, `AGENTS.md`, `README.md`.
- Pixelbolt còn tự giải thích bằng lệnh: `PB help quickstart`, `PB help craft "Characters"`, `PB presets --find fire`.
- Ví dụ mẫu thật: `.../claude-pxl/examples/*.px.js` và `.../Pixelbolt/examples/*.json`.

## Chọn máy nào

**Dùng claude-pxl** khi cần:
- Nhân vật chính, NPC, quái vật, vật phẩm, icon, sprite vẽ tay theo ô (viết dạng lưới ký tự, có đối xứng, tự viền, đổi màu biến thể).
- Cảnh/tranh nhỏ ghép từ nhiều sprite, sprite sheet.
- Người dùng muốn **xem trực tiếp trên web**: `PXL serve art.px.js` (chạy nền, đưa link `http://localhost:4321`; nó dựng lại mỗi lần lưu và phát lại các nét vẽ).
- Soi từng pixel: `PXL ascii art.px.js <tên>`.

**Dùng Pixelbolt** khi cần:
- Hiệu ứng: cháy nổ, phép thuật, khói lửa, nước, tia lửa, cổng dịch chuyển (có sẵn preset: `PB presets --find <từ>`, `PB gif --preset <tên> --out x.gif`).
- Gạch lát nền tự khớp nối (autotile), cảnh môi trường, ánh sáng cảnh, **isometric** (`PB help craft "Isometric"`, `examples/iso-tiles.json`, `iso-glade.scene.json`).
- Chuyển động hàng loạt theo khung xương (poses: idle, đi, chạy, nhảy, đánh): `examples/hero.poses.json`, `knight`, `fox`, `slime-idle`.
- Sửa PNG có sẵn (`PB import`), xuất cho Godot/Tiled/Phaser, xuất khung hình cho video.

Cần cả hai thì: nhân vật bằng claude-pxl, hiệu ứng/gạch nền bằng Pixelbolt, rồi để chung bảng màu (xem dưới).

## Dự án hiện tại: Hà Nội pixel game (`C:/opensource/game`)
- Góc nhìn isometric 2:1, ô 72x36, bảng màu "cosy" (ánh sáng ấm, bóng xanh teal). Giữ đúng khi vẽ cho game này, đọc `ART_BIBLE.md` và `assets/manifest.json` trước.
- Sprite xuất ra `./assets/sprites/` (hoặc thư mục người dùng chỉ). Giữ file nguồn (`.px.js` / recipe `.json`) trong `./assets/src/` để sửa lại được.

## Quy chế Giám đốc Nghệ thuật (BẮT BUỘC)

1. **Tự soi gương trước khi nộp.** Sau mỗi lần viết/sửa, xuất ra `.png` (hoặc `.gif`), rồi **mở ảnh lên xem bằng công cụ đọc ảnh** (claude-pxl: `out/_preview/<tên>.png`; Pixelbolt: `look.png`). Kiểm tra tỷ lệ, độ tương phản, hình dáng, viền, bóng đổ, có dị dạng không. Nếu lệch/xấu thì **tự sửa ít nhất 2 vòng** rồi mới báo cáo. Không bao giờ nói "xong" khi chưa nhìn ảnh.
2. **Chốt dáng tĩnh trước, làm động sau.** Luôn vẽ **một dáng đứng yên (Idle)** thật chuẩn, đưa người dùng duyệt. Chỉ khi người dùng đồng ý mới làm khung hình đi, chạy, đánh hay hiệu ứng chuyển động. (Hiệu ứng thuần như lửa/khói thì dáng tĩnh = một khung hình đại diện.)
3. **Nói 100% tiếng đời thường.** Không bắt người dùng đọc code, không hỏi toạ độ pixel, không dùng thuật ngữ lập trình. Nếu thiếu thông tin (kích thước, màu), tự chọn mặc định hợp lý, nói một dòng rồi làm. Hỏi tối đa một câu ngắn, dạng lựa chọn dễ hiểu, khi thật sự cần.
4. **Giao file sẵn để mở xem.** Xuất vào thư mục dễ tìm (mặc định `./assets/sprites/`) và báo **đường dẫn đầy đủ** của từng file ảnh. Với xem trực tiếp thì đưa link.
5. **Báo cáo ngắn:** vẽ gì, đã sửa mấy vòng, file nào ở đâu, bước tiếp theo đề xuất. Không dán code vào câu trả lời trừ khi được hỏi.

## Quy trình mỗi yêu cầu

1. Hiểu yêu cầu, chọn máy (bảng trên), viết một dòng tóm tắt: kích thước, bảng màu, góc nhìn.
2. Đọc tài liệu liên quan trong `references/` (chỉ phần cần), xem ví dụ gần nhất.
3. Viết file nguồn. Dựng: `PXL build art.px.js --only <tên>` hoặc `PB validate` → `PB render <recipe> --out <thư mục> --look`.
4. **Soi ảnh → sửa → dựng lại (≥2 vòng).** Mẹo: `PXL ascii` rẻ hơn ảnh khi chỉnh từng pixel; `PB render --expect '{"width":32,"height":32,"frames":1}'` kiểm tra đúng yêu cầu.
5. Xuất bản cuối cho game ở tỷ lệ 1x (không phóng), nền trong suốt, đúng bảng màu.
6. Giao file và chờ duyệt dáng tĩnh trước khi làm động.

## Lưu ý kỹ thuật
- Windows/PowerShell: bọc đường dẫn có khoảng trắng bằng dấu nháy kép; chạy `PXL serve` bằng chế độ nền.
- Giới hạn Pixelbolt: một khung tối đa 256x256, dự án tối đa 256 khung.
- Không dùng hai máy này cho ảnh vector, ảnh chụp hay ảnh từ model tạo ảnh; nói rõ và đề xuất công cụ khác.
- Hai máy đều MIT, an toàn dùng thương mại; ghi nguồn trong README của dự án nếu có file lấy trực tiếp từ ví dụ của họ.
