---
name: storybook-illustrator
description: Kỹ năng vẽ tranh minh họa sách thiếu nhi phong cách Khan Academy Kids (Duck Duck Moose) bằng SVG hữu cơ mảng lớn, đường nét tối giản, tối ưu cho trẻ nhỏ tô màu.
---

# QUY CHUẨN MỸ THUẬT SÁCH TRANH THIẾU NHI (STORYBOOK VECTOR GRAMMAR)

Khi tạo bất kỳ bức tranh tô màu hoặc nhân vật nào, **TUYỆT ĐỐI KHÔNG** sử dụng lại các file emoji có sẵn (vốn nhiều chi tiết vụn như cửa sổ nhỏ, vảy cá, bánh răng). Thay vào đó, hãy lập trình một **Procedural Storybook SVG Engine** sử dụng thuật toán đường cong mượt (`Catmull-Rom spline` / `Cubic Bezier`) để tự vẽ nhân vật nguyên bản theo các nguyên tắc sau:

## 1. Ngôn Ngữ Tạo Hình Nhân Vật (Character Anatomy)
- **Tỷ lệ bầu bĩnh, thân thiện:** Xây dựng cơ thể nhân vật từ các khối hữu cơ lớn (hình quả lê, hạt đậu, giọt nước bo tròn) bằng đường cong `C` và `S` trong SVG `<path>`. Cấm dùng `<rect>` hoặc `<polygon>` góc nhọn cho sinh vật sống.
- **Mảng tô cực lớn (Chunky Coloring Regions):** Mỗi bộ phận (thân, đầu, đôi tai lớn lượn sóng, chiếc ba lô, cuốn sách, chiếc đuôi vằn) phải là một `<path>` khép kín có diện tích lớn, không bị chia cắt bởi các nét trang trí thừa bên trong.
- **Biểu cảm tối giản giàu sức sống:**
  - Mắt: Cặp mắt tròn xoe đặt gần nhau (`<ellipse>` trắng viền đen + con ngươi đen lệch nhẹ tạo hướng nhìn tinh nghịch, hoặc nét cong cười tít `^ ^`).
  - Miệng & Mũi: Nét cười mảnh duyên dáng, mõm tròn mềm mại.
- **Dàn nhân vật chuẩn phong cách (Cast of Characters):**
  - *Bạn Voi dễ thương:* Thân hình trụ tròn mũm mĩm, chiếc vòi cong dài vươn lên vui vẻ, đôi tai lớn viền lượn sóng mềm mại.
  - *Bạn Gấu hiền lành:* Thân thuôn dài như hạt đậu lớn, hai tai tròn nhỏ xíu trên đỉnh đầu, dáng đứng ôm sách hoặc đeo ba lô.
  - *Bạn Cáo tinh nghịch:* Cổ dài thanh thoát, đôi tai nhọn bo tròn đầu, chiếc đuôi xù mềm mại.
  - *Bạn Gấu Trúc Đỏ / Chim nhỏ:* Đuôi vằn sọc to bản, cánh xòe đơn giản chỉ 2–3 đường cong.

## 2. Quy Luật Dàn Cảnh Sách Tranh (Storybook Composition)
- **Phân 3 lớp không gian rõ ràng:**
  1. *Hậu cảnh (Background):* Bầu trời thoáng đãng với 1–2 đám mây đáy phẳng đỉnh bồng bềnh, một ngôi trường nhỏ hoặc ngọn đồi thoai thoải ở xa.
  2. *Trung cảnh (Midground):* Một con đường dạo hoặc thảm cỏ uốn lượn mềm mại bằng đúng **1–2 đường cong lớn** chạy ngang 1/3 dưới bức tranh, điểm xuyết vài bông hoa 4–5 cánh to bản.
  3. *Tiền cảnh (Foreground):* Các nhân vật chính tương tác cùng nhau (đọc sách trên gốc cây, vẽ tranh trên giá vẽ, đeo ba lô đi học) chiếm **50%–65% chiều cao khung tranh**, có lớp nền trắng đặc (`fill="#FFFFFF"`) che khuất hoàn toàn các đường nét nền phía sau.

## 3. Tiêu Chuẩn Nét Vẽ Tô Màu (Coloring Line-Art Specs)
- Toàn bộ mảng bên trong có `fill="#FFFFFF"` (trừ con ngươi mắt và lỗ mũi tô đặc `#1E1E1E`).
- Đường viền bên ngoài nhân vật dày dặn (`stroke="#1E1E1E"`, `stroke-width="3.5"`, `stroke-linecap="round"`, `stroke-linejoin="round"`), các nét chia mảng bên trong mảnh hơn một chút (`stroke-width="2.5"`).
- Không có bất kỳ ô kín nào nhỏ hơn `24px x 24px` để đảm bảo ngón tay trẻ 2–5 tuổi chạm đâu tô trúng đó.