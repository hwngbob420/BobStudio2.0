---
name: studio-phan-canh
description: Chuyển kịch bản khoá thành storyboard và shots.json, kèm sáu cột liền mạch để không ai biến mất hay đổi tay giữa hai shot. Dùng khi chia shot, sửa storyboard, hoặc soát lỗi liền mạch. Người làm chính là subagent quan-phan-canh.
---

# Phân cảnh

1. Đọc kịch bản khoá, bảng độ dài giọng thật và bộ hình ảnh chung. **Độ dài shot đi theo giọng**, không đoán theo số từ.
2. Mỗi shot ghi đủ: mã, độ dài, cỡ cảnh và ống kính, bối cảnh, rối, khởi điểm → hành động → điểm kết, lời, tiếng gợi ý, chữ trên hình.
3. Thêm **sáu cột liền mạch**: ai ở trong phòng và đứng đâu, phải thấy ai và vật gì, tay trái tay phải cầm gì, quần áo và dấu trên người, giờ, vật giữ nguyên.
4. Không quá 12 giây mà không có điều mới để nhìn. Hai shot liền nhau khác góc hoặc khác cỡ.
5. Ưu tiên dùng lại bối cảnh và rối có sẵn. Dựng mới thì ghi lý do.
6. Mã shot giữ nguyên khi sửa. Mã đã bỏ không dùng lại.
7. Ghi cột góc máy và hiệu ứng để đạo diễn hình duyệt.

## Năm câu hỏi trước khi khoá
- Cảnh nào mất một người mà không ai đi ra?
- Ai bị lấm, bị vẽ: hết ở shot nào, vì sao?
- Món nào đổi tay mà không thấy đổi?
- Đồ đang treo giữa không còn đủ ở mọi shot không?
- Quần áo shot này có làm được việc của shot sau không?

**Cổng C3:** mọi cảnh có shot phủ, đủ trường, `shots.json` khớp `storyboard.md`, dựng được.

Tài liệu: `references/LIEN-MACH.md`. Mã: `scripts/lien_mach.py` sinh bảng liền mạch và tự báo thiếu người; `scripts/vi-du-tap-5.py` là bảng đã điền thật. Hai file này chạy trong thư mục tập của project gốc. Kỹ năng đi kèm: `lanh-visual-script`.
