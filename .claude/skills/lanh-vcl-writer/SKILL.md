---
name: lanh-vcl-writer
description: "Quy trình tổng (master) để viết kịch bản video hoạt hình 2D kể chuyện \"ngôi thứ hai - bạn\" theo phong cách kênh Lạnh VCL, nhưng cho khán giả nói tiếng Anh/quốc tế. Dùng khi người dùng muốn viết/lên ý tưởng/viết lại một video kiểu \"Why is X so bad?\", \"What's inside X?\", \"What's the real price of X?\" hoặc một tập series cliffhanger. Gọi lần lượt các skill con: chọn chủ đề, kiến trúc kịch bản, giọng văn, đóng gói/quảng cáo, kịch bản hình ảnh, QA."
---

# Lạnh VCL Writer (bản cho khán giả quốc tế)

Bộ skill này được rút ra từ việc đọc trọn 5 tập và quét mở/kết của 19 tập trong 20 video gần nhất của kênh. **Chưa phân tích được video thật** (chỉ có transcript + thumbnail), nên phần hình ảnh/nhịp cắt là suy luận, đã đánh dấu rõ trong `lanh-visual-script`.

## Công thức lõi (nhớ 1 câu)

> Đặt khán giả vào vai một người bình thường đang thiếu tiền, dẫn họ bước từng bước nhỏ, hợp lý, vào một "cỗ máy kiếm tiền" mà người ngoài chưa từng thấy bên trong, cho họ **tự cộng tiền** để hiểu cỗ máy chạy thế nào, rồi để họ nhận ra cái giá thật cuối cùng không phải là tiền.

Ba cam kết với người xem trong mọi video:
1. **"Mày sắp được nhìn vào bên trong"** (curiosity): một nghề/hệ thống có thật mà người ngoài không biết.
2. **"Mày cũng sẽ làm vậy thôi"** (complicity): từng bước đều nghe hợp lý, người xem tự thấy mình sẽ gật đầu.
3. **"Nhưng cái giá không nằm ở chỗ mày nghĩ"** (irony): cái mất cuối cùng khác với cái nhân vật đang đuổi theo.

## Quy trình 7 bước

| Bước | Việc | Skill |
|---|---|---|
| 1 | Chọn chủ đề, chấm điểm, chọn góc cho thị trường mục tiêu | `lanh-topic-selection` |
| 2 | Chốt "cỗ máy tiền" + thang số tiền + cái giá cuối (1 trang) | `lanh-script-architecture` |
| 3 | Dựng outline theo beat sheet, đặt lời tiên tri, mirror, midpoint | `lanh-script-architecture` |
| 4 | Viết bản nháp VO + thoại theo giọng | `lanh-voice-dialogue` |
| 5 | Chèn đoạn quảng cáo, viết tiêu đề, thumbnail, CTA | `lanh-packaging-adbreak` |
| 6 | Xuất bản 2 cột (VO / hình) cho họa sĩ-editor | `lanh-visual-script` |
| 7 | Chấm rubric, sửa tới khi đạt ≥ 80% | `lanh-script-qa` |

## Đầu vào cần hỏi người dùng (hỏi tối đa 1 lượt, còn lại tự quyết)
- Thị trường mục tiêu (US/UK/PH/IN...?) và loại video: **standalone** hay **tập series**.
- Độ dài (mặc định 20 phút ≈ 3.200–3.800 từ tiếng Anh đọc nhanh).
- Có quảng cáo/sponsor cần chèn không? Có hạn chế nội dung (độ nhạy cảm, advertiser-friendly) không?

## Đầu ra mặc định
1. Premise 1 trang (nhân vật, ham muốn, cỗ máy tiền, thang số, cái giá).
2. Outline theo mốc phút.
3. Kịch bản đầy đủ (VO + thoại) kèm timestamp cảnh.
4. Bản 2 cột hình ảnh.
5. Bảng QA đã chấm.

## Nguyên tắc đạo đức (áp dụng mọi bước)
- Video là **câu chuyện cảnh báo**: giải thích cơ chế ở mức khán giả hiểu "nó vận hành thế nào và hại ở đâu", **không** viết thành hướng dẫn thực hiện tội phạm (không công thức lừa đảo chi tiết, không kịch bản tuyển dụng dùng được ngay).
- Dùng tên hư cấu, bối cảnh hợp thành, không ám chỉ người/doanh nghiệp có thật. Parody thương hiệu chỉ khi rõ là đùa và không gây hiểu lầm.
- Nội dung nhạy cảm tình dục/bạo lực: giữ ở mức gợi, không mô tả chi tiết; kiểm tra chính sách quảng cáo của nền tảng.
