# Đăng video đa ngôn ngữ

Trợ lý nghiên cứu 24/12/2026 theo yêu cầu CEO. Cập nhật theo quyết định của CEO cùng ngày.

## 1. Video mẫu làm thế nào

Đọc danh sách bản âm thanh ngay trên trang video:

| Video | Bản âm thanh | Loại |
|---|---|---|
| TOI, "Et si ta grand-mère…" (Pzto4sN0fkM) | Gốc Pháp + 14 bản: Ả Rập, Đức, Anh, Tây Ban Nha, Philippines, Hindi, Indonesia, Ý, Hàn, Bồ Đào Nha, Romania, Thái, Thổ Nhĩ Kỳ, Việt | Nhãn `dubbed`: chủ kênh **tự tải lên** |
| Reality Glitch, "Swapped Bodies" (8yOYDvUPW60) | Gốc Anh + 20 bản | Nhãn `dubbed-auto`: **AI của YouTube** |
| Niko, "Villain" (msNhWl-KSaI) | Gốc Anh + Tây Ban Nha (2 bản), Trung giản thể | `dubbed`: tự tải lên |

Chưa biết TOI làm 14 bản đó bằng công cụ nào.
YouTube tự phát bản theo ngôn ngữ ưa thích của người xem. Tiêu đề video mẫu cũng đã dịch riêng.

## 2. Hai cách

| | AI lồng tiếng của YouTube | Tự tải bản lồng tiếng |
|---|---|---|
| Từ tiếng Anh sang | 20: Ả Rập, Bengali, Hà Lan, Pháp*, Đức*, Do Thái, Hindi*, Indonesia*, Ý*, Nhật, Hàn, Malayalam, Ba Lan, Bồ Đào Nha*, Punjab, Nga, Tây Ban Nha*, Tamil, Telugu, Ukraina | Ngôn ngữ nào mình làm được thì tải |
| **Tiếng Việt** | **Không có** (chỉ dịch từ Việt sang Anh) | Có |
| Sửa được không | Không sửa được lời; chỉ duyệt, gỡ, xoá | Toàn quyền |
| Điều kiện | Dưới 120 phút, có lời, lời không quá nhanh, không dính bản quyền | Có tính năng nâng cao (kênh mình **đã bật**); file chỉ có tiếng, dài gần bằng video |

Dấu * là ngôn ngữ có thể giữ ngữ điệu gốc, nhưng YouTube nói không phải lúc nào cũng dùng.
Một ngôn ngữ chỉ giữ một bản: muốn tải bản của mình thì xoá bản AI trước.

## 3. CEO chốt 24/12/2026

Nguyên văn: "ta sẽ tự tải bản lồng tiếng lên […] mỗi lần làm video hãy làm ra thành nhiều bộ ngôn ngữ khác nhau nhé, ưu tiên những ngôn ngữ như ở kênh TOI. Kèm theo đó ta cũng bật lồng tiếng tự động cho những ngôn ngữ khác nữa."

| Nhóm | Ngôn ngữ | Ai làm |
|---|---|---|
| Gốc | Anh | Mình |
| **Tự lồng tiếng (13)** | Việt, Tây Ban Nha, Bồ Đào Nha, Pháp, Đức, Ý, Hindi, Indonesia, Thái, Philippines, Hàn, Thổ Nhĩ Kỳ, Ả Rập | Content dịch, Hậu Kỳ thu và trộn |
| AI của YouTube (11) | Nhật, Nga, Hà Lan, Ba Lan, Ukraina, Do Thái, Bengali, Tamil, Telugu, Malayalam, Punjab | YouTube, Phát hành duyệt |
| Còn thiếu so với TOI | Romania | Chưa có công cụ miễn phí nào em xác nhận được |

Tổng 25 ngôn ngữ kể cả tiếng Anh.

**Cài đặt kênh n0 sl33p, đã lưu và kiểm lại 24/12:** cho phép lồng tiếng tự động = bật; kiểm tra trước khi xuất bản = bật; tính năng thử nghiệm = tắt.
YouTube sẽ tạo cả bản AI cho 9 thứ tiếng mình tự làm. **Không xuất bản 9 bản đó**; xoá bản AI rồi mới tải bản của mình lên.

## 4. Quy trình mỗi tập

1. Khoá lời và giọng tiếng Anh, khoá hình.
2. Content chuyển ngữ theo bảng từng câu có mốc giờ: viết lại cho vừa thời gian và giữ câu đùa, không dịch từng chữ. Tên nhân vật giữ nguyên.
3. Hậu Kỳ thu 5 giọng cho mỗi ngôn ngữ, ghép vào nhạc và tiếng động gốc. Bản tiếng dài đúng bằng phim.
4. Kiểm: máy nghe lại rồi so với lời; dịch ngược sang tiếng Anh để bắt câu sai nghĩa. Tiếng Việt do CEO nghe.
5. Phát hành tải bản tiếng, tiêu đề, mô tả, phụ đề của từng ngôn ngữ; thumbnail có chữ thì thay chữ.
6. Duyệt và xuất bản 11 bản AI của YouTube.

Thứ tự làm: tiếng Việt trước để CEO duyệt chất giọng, rồi mới nhân ra 12 thứ tiếng còn lại. Khẩu hình trong phim theo tiếng Anh nên bản lồng tiếng không khớp miệng hoàn toàn.

## 5. Công cụ (tra ngày 24/12)

Orpheus đang dùng là bản chỉ đọc tiếng Anh.

| Công cụ | Ngôn ngữ | Giấy phép | Kết |
|---|---|---|---|
| **[VoxCPM2](https://github.com/OpenBMB/VoxCPM)** | 30, có **đủ 13** thứ tiếng tự làm và tiếng Anh | Apache 2.0 cả mã lẫn trọng số | **Chọn thử đầu tiên.** Cần khoảng 8 GB bộ nhớ đồ hoạ (máy có 12), mô hình 4,96 GB. Tạo giọng mới bằng lời mô tả, chỉnh được cảm xúc và nhịp |
| [VieNeu-TTS v3 Turbo](https://github.com/pnnbao97/VieNeu-TTS) | Việt | Apache 2.0 (một số bản 0.3B nén cấm thương mại) | Dự phòng cho tiếng Việt |
| [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) | 10, không có Việt | Apache 2.0 | Dự phòng cho ngôn ngữ lớn |
| [Chatterbox Multilingual](https://github.com/resemble-ai/chatterbox) | 23, không có Việt, Thái, Indonesia, Philippines | MIT, đã ngừng hỗ trợ | Dự phòng |
| [OmniVoice](https://github.com/k2-fsa/OmniVoice) | Hơn 600 | Trọng số CC-BY-NC, cấm thương mại | **Loại** |

Chưa cài, chưa nghe thử cái nào. Chờ CEO cho tải.

## 6. Hậu kỳ cần chuẩn bị

- Giữ riêng ba đường tiếng cho mỗi tập: lời, nhạc, tiếng động. Bản lồng tiếng = nhạc và tiếng động gốc + lời mới.
- Bảng mốc từng câu để lời mới vừa khít. Tiếng Việt thường phải viết gọn lại, không dịch từng chữ.
- Giữ cơ cấu 1 người kể và 4 giọng nhân vật ở mọi ngôn ngữ.

## Nguồn

- [Use automatic dubbing](https://support.google.com/youtube/answer/15569972?hl=en)
- [Add Multi-language features to your videos](https://support.google.com/youtube/answer/13338784?hl=en)
- [YouTube tools to translate your content](https://support.google.com/youtube/answer/4792576?hl=en)
