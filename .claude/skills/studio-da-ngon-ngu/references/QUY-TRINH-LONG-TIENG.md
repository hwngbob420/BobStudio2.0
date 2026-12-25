# Quy trình lồng tiếng nhiều ngôn ngữ (thiết kế, chưa chạy)

Phòng Hậu kỳ, 24/12/2026. VoxCPM2 đã được Trợ lý cài sau khi CEO cho phép; giọng mẫu chưa duyệt.

**Tóm tắt**
- Mỗi tập có một **bảng câu** khoá theo giọng tiếng Anh. Content điền lời dịch, máy thu, đo, co giãn, ghép, xuất.
- Co giãn từ **0,92 đến 1,12 lần**. Ngoài khoảng đó thì không ép: câu quay về Content kèm số âm tiết cần bớt hoặc thêm.
- Nhạc và tiếng động lấy từ bản gốc. Phải **trộn lại**, không cộng thẳng bốn đường cũ, vì nhạc cũ đang nhỏ xuống theo nhịp lời tiếng Anh.
- Khâu nào cũng có số để biết đạt hay chưa. Người chỉ cần nghe phần máy báo ngờ và nghe lướt cả tập.

## 1. Đầu vào đã có

| Thứ | Tập 1 | Tập 2 |
|---|---|---|
| Bảng câu có mốc | `so-do/bang-cau-ep01.csv` (343 câu) | `so-do/bang-cau-ep02.csv` (304 câu) |
| Câu dưới 1 giây | 46 | 27 |
| Câu còn chỗ trống từ 15% trở lên | 117 | 116 |
| Câu không nới thêm được | 72 | 48 |

Mỗi dòng gồm: mã câu, shot, vai, giọng (Kể, Nam già, Nam trẻ, Nữ già, Nữ trẻ), giây bắt đầu, độ dài tiếng Anh, **độ dài tối đa** (tới sát câu sau, chừa 1 khung hình), số âm tiết tiếng Anh, lời Anh, cột trống cho lời dịch.
Tạo lại cho tập khác: `cong-cu/bang_cau.py ep03`, sau khi khoá giọng.

## 2. Các bước

| # | Việc | Ai | Đạt khi |
|---|---|---|---|
| 1 | Khoá giọng và hình tiếng Anh, xuất bảng câu | Hậu kỳ | Tổng giờ trong bảng bằng độ dài phim |
| 2 | Điền lời dịch, viết lại cho vừa số âm tiết, giữ câu đùa và tên riêng | Content | Không ô trống; máy đếm âm tiết không báo dài |
| 3 | Thu 5 giọng, mỗi câu 3 lần, bám một file mẫu cố định cho từng giọng | Hậu kỳ, ban đêm | Đủ câu |
| 4 | Máy nghe lại từng câu, so với lời, loại lần sai chữ hoặc thừa đuôi | Hậu kỳ | Xem mục 5 |
| 5 | Chọn lần đọc: đúng chữ, rồi độ dài gần nhất, rồi ngữ điệu lên xuống rõ nhất | Hậu kỳ | |
| 6 | Co giãn cho vừa chỗ | Hậu kỳ | Mục 3 |
| 7 | Câu không vừa: trả Content một danh sách gộp, không trả lẻ | Hậu kỳ sang Content | Tối đa 2 vòng |
| 8 | Trộn lại với nhạc và tiếng động gốc, chuẩn -14 LUFS, đỉnh dưới -1 dBTP | Hậu kỳ | Mục 4 |
| 9 | Kiểm cả tập, xuất file tiếng dài đúng bằng phim | Hậu kỳ | Mục 5 |
| 10 | Nghe duyệt tiếng Việt | CEO | Trước khi nhân ra 12 tiếng còn lại |

## 3. Vừa thời gian

Gọi *tỷ lệ* = độ dài thu được chia cho độ dài tối đa của câu.

| Tỷ lệ | Xử lý |
|---|---|
| Dưới 0,75 | Để nguyên nhịp, không kéo chậm quá 0,92 lần. Phần dư là khoảng lặng |
| 0,75 đến 1,00 | Dùng thẳng, không co giãn |
| 1,00 đến 1,12 | Tăng nhịp bằng `rubberband` (có sẵn trong ffmpeg của máy, giữ nguyên cao độ) |
| Trên 1,12 | Thu thêm 3 lần với lời dặn đọc nhanh hơn. Vẫn dài thì **trả Content**, ghi rõ cần bớt mấy âm tiết |

- Bản tiếng Anh từng cho tăng tới 1,22 lần. Lồng tiếng em đặt thấp hơn vì 13 thứ tiếng không ai trong đội nghe kiểm được hết. Dự án mã mở VoxaDub (cũng lồng tiếng bằng VoxCPM2) nhắm khoảng 0,90 đến 1,10 và chặn cứng ở 0,85 đến 1,25.
- Hai câu liền nhau của cùng một người trong cùng shot được gộp chỗ, dư câu này bù câu kia.
- Mốc bắt đầu câu không dời quá 0,1 giây so với tiếng Anh, để còn khớp hình và tiếng động.
- Các khoảng lặng cố ý trong `nghi.json` và `am-thanh.md` không được lấn vào.

**Số âm tiết đích** không chép tỷ lệ chung từ sách. Thu thử 30 câu mỗi ngôn ngữ, đo âm tiết mỗi giây của đúng giọng đó, rồi mới phát bảng cho Content.

## 4. Trộn

- Bốn đường cũ có đủ và dài bằng phim (xem `BAO-CAO.md` mục 7). Chỉ dùng thẳng được đường **tiếng động**.
- Nhạc và nền trong hai đường kia đã được hạ xuống đúng lúc có lời tiếng Anh. Lời dịch lệch nhịp sẽ nghe nhạc phập phồng sai chỗ. `am/tron.py` tự tính chỗ hạ theo giọng đưa vào, nên cách đúng là cho nó đọc file giọng của ngôn ngữ mới.
- Việc phải sửa trong `tron.py`: thêm tham số ngôn ngữ, chọn file giọng, ghi ra thư mục riêng. **Không ghi đè bản tiếng Anh.**
- Kết quả: `_dungphim/lam-lai/tap2/long-tieng/<mã tiếng>/tap2.<mã tiếng>.wav`, 48 kHz, kèm phụ đề và bảng câu đã điền.

## 5. Kiểm

| Kiểm | Ngưỡng báo động |
|---|---|
| Whisper nghe lại, so với lời dịch | Sai hoặc thiếu quá 1 từ ở câu dưới 12 từ, quá 2 từ ở câu dài |
| Thừa đuôi (mô hình nói thêm chữ lạ) | Có tiếng sau chữ cuối quá 0,4 giây |
| Lạc giọng | Âm sắc lệch file mẫu quá mức nhiễu giữa hai lần thu cùng giọng |
| Độ dài tệp | Khác phim dù 1 khung hình |
| Lặng bất thường, to nhỏ | Lặng quá 1,5 giây ngoài chỗ cố ý; câu lệch quá 4 dB so với câu cùng vai |
| Dịch ngược sang tiếng Anh | Content đọc, chỉ soát nghĩa |

Whisper đang có trên máy là bản `small`; bản `medium` cũng có sẵn; `nghe.py` hiện chỉ đặt cho tiếng Anh, phải thêm tham số ngôn ngữ. Độ tin của nó với tiếng Thái, Hindi, Philippines **chưa đo**: trước khi dùng phải thử trên câu biết chắc đúng.

## 6. Giữ một giọng suốt tập và qua nhiều tiếng

1. Mỗi giọng có **một file mẫu 10 đến 20 giây**, khoá lại, dùng cho mọi câu và mọi tập. Không lấy câu vừa sinh ra làm mẫu cho câu sau, vì giọng sẽ trôi dần.
2. Thu **từng câu**, không thu cả đoạn dài.
3. File mẫu do máy tạo: giọng Orpheus đang dùng, hoặc giọng tạo mới bằng lời mô tả. Không dùng giọng có sẵn không rõ nguồn, không nhái người thật.
4. Tiếng Việt và các tiếng xa tiếng Anh nên thử **hai cách**: (a) mẫu tiếng Anh cho nói thẳng tiếng Việt, giữ cùng một chất giọng nhưng dễ lơ lớ; (b) tạo giọng mới bằng mô tả ngay trong tiếng Việt, tự nhiên hơn nhưng khác giọng gốc. Người nghe quyết định.

## 7. Thời gian máy

Đo từ nhật ký thu thử của Trợ lý trên máy này (24/12, 162 lần thu, 9 phút tiếng): **1,84 giây máy cho 1 giây tiếng**, bộ nhớ đồ hoạ cao nhất 6,4 GB, nạp mô hình khoảng 1 phút.
Tập 2 có khoảng 15 phút lời, thu 3 lần là gần 85 phút cho mỗi ngôn ngữ. Cộng thu lại, nghe lại và trộn, em ước **2 đến 2,5 giờ mỗi ngôn ngữ**. 13 tiếng cho một tập cần khoảng 2 đến 3 đêm (máy chạy hết công suất từ 19h tới 9h, trừ lúc quay hình). Phần thu là số đo; phần nghe lại, trộn là ước tính.
