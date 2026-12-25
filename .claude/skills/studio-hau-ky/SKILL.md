---
name: studio-hau-ky
description: Âm thanh và dựng bản cuối - thu và khoá giọng, tiếng động, nhạc, chỗ im, phụ đề, ghép và soát phim. Dùng khi thu giọng, trộn tiếng, soát tiếng khớp hình, hoặc xuất bản cuối.
---

# Hậu kỳ

## Hai lượt trong mỗi tập
**Lượt 1, trước khi quay:** thu giọng, máy nghe lại từng câu, chọn lần đọc, khoá giọng. Bảng độ dài thật giao cho Nội dung và Hình ảnh. Khoá rồi thì không ghi đè.

**Lượt 2, khi hình về:** đặt tiếng theo khung hình thật → nhạc → trộn → phụ đề → ghép → soát → Phòng Chiếu.

## Mức trộn chuẩn
| Thứ | Mức |
|---|---|
| Cả bản | -14 LUFS, đỉnh dưới -1 dBTP |
| Nhạc dưới lời | thấp hơn giọng 16 đến 18 dB |
| Nhạc chỗ trống | khoảng -26 dB |
| Tiếng nền | khoảng -41 dB |

## Luật
- Mỗi khoảng trống hỏi: hình đang cho xem cái gì? Tiếng phải là của thứ đó, hoặc để trống.
- Im là **bớt** một lớp đang nghe. Mỗi cảnh nhiều nhất một chỗ im sâu.
- Xem hết shot từng một hai khung trước khi kết luận hình thiếu hành động.
- Bản mới đặt tên `-v2`, không đè bản cũ. Không sửa clip gốc của phòng Hình ảnh.
- Máy đo được, tai thì chưa: ghi rõ những gì chưa ai nghe.

Tài liệu: `references/KIEM-BAN-CUOI.md` (bảng kiểm thật của tập 3, dùng làm mẫu), `references/BAI-HOC-AM-THANH.md`. Lệnh trong hai file này chạy ở `pipeline/hau-ky/` của project gốc.
