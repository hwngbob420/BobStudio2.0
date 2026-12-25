---
name: studio-viet-kich-ban
description: Viết và tự soát kịch bản tiếng Anh cho phim đất sét, viết hợp với giọng đọc máy. Dùng khi viết mới, viết lại, sửa hook, khử giọng AI, hoặc chuẩn bị nộp kịch bản cho người thẩm định. Người làm chính là subagent lan-kich-ban.
---

# Viết kịch bản

## Thứ tự làm
1. **Hook là một tình huống đang xảy ra**, có cái giá và một nguyên nhân nhỏ ngớ ngẩn. Không mở bằng câu "What if", không mở bằng lời giảng.
2. Luật của thế giới rõ trước khoảng phút 1. Cái giá quan hệ ở khoảng giữa. Kết bằng hành động.
3. Viết theo cảnh: bối cảnh, ai ở đó, hành động nhìn thấy được, lời. Chưa chia shot.
4. Mọi điều người xem cần biết phải nằm trong lời hoặc trên hình, không chỉ trong bảng ghi chú.
5. Khử giọng AI: bỏ câu lặp ý, câu tổng kết sâu sắc mà rỗng, bộ ba cho đủ.
6. Chạy bộ lọc máy và xử lý hết lỗi:
   ```
   python -X utf8 .claude/skills/studio-viet-kich-ban/scripts/presubmit.py <script.md> <presubmit_config.json>
   ```
   Thoát 0 mới được nộp. Cảnh báo thì đọc từng cái, không bỏ qua.
7. Nộp cho `vy-tham-dinh`. Người viết không tự chấm điểm tổng.

## Viết cho giọng đọc máy
- Mỗi lượt nói là câu trọn, tốt nhất 6 đến 40 từ, tối đa 50.
- Không viết câu dẫn thoại kiểu "says Moxie".
- Câu một hai từ chỉ dành cho cú chốt. Số viết bằng chữ.
- Khoảng 3.200 từ cho phim 20 phút.

**Cổng C2:** mọi fact có nguồn và điểm khớp từ 0,7; thẩm định đạt; lời được khoá. Khoá rồi mà cần sửa thì báo người làm storyboard và Hậu kỳ.

Tài liệu: `references/PRE-SUBMIT.md` (các lỗi lặp lại, câu hỏi tấn công luật), `references/VIET-CHO-GIONG-DOC.md` (số đo thật của từng giọng). Kỹ năng đi kèm: `lanh-vcl-writer`, `lanh-script-architecture`, `lanh-voice-dialogue`, `lanh-script-qa`.
