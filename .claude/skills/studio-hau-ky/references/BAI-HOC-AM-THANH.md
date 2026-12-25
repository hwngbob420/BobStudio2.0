# Phòng Hậu kỳ · Sổ bài học

Mỗi bài: thấy gì trong phim của mình, đo được gì, đã đổi gì. Bản này đã lược tình tiết phim.

## 24/12/2026 · Chỗ im của mình không im

**Đo được:** ở bốn chỗ kịch bản ghi "lặng", nhạc và tiếng động tắt đúng, nhưng nền phòng lại TO lên 1 đến 2 dB. Lý do: mã trộn hạ nền 2 dB khi có người nói; lời dứt thì nền tự về mức cũ. Đúng lúc cần lặng thì phòng ù lên.

**Quy tắc rút ra:** im là BỚT một lớp người xem đang nghe, không phải là không thêm gì. Mỗi cảnh nhiều nhất một chỗ im sâu, và phải có một tiếng đều chạy trước đó để khi nó dứt thì nghe thấy. Im bốn lần thì không lần nào nặng.

**Đã đổi:**
- `am/tron.py` có lệnh `IM từ đến dB`: nền và nhạc hạ hẳn trong nhịp nghỉ rồi mới về. Thử: hạ được 13 đến 14 dB; bỏ lệnh thì nền đứng nguyên.
- `am/soat.py` đo từng chỗ im và báo "CHƯA NGHE RA IM" nếu hạ chưa tới 9 dB.
- Bảng âm thanh chia ba độ im, độ sâu nhất chỉ dùng ở vài chỗ mỗi tập.

**Chưa biết:** mọi số trên là đo bằng máy, chưa ai nghe bằng tai.

## 25/12/2026 · Tiếng của thứ không có trong hình

**Đo được:** một khoảng trống 0,92 giây được lấp bằng ba tiếng động của vật không có trong khung, to ngang lời thoại. Người xem đang nhìn một thứ mà tai bị kéo về thứ khác, và tới lúc cần căng thật thì tiếng đó đã hết nặng.

**Đã đổi:** bỏ các tiếng đó, chỉ để một tiếng đồng hồ chạy một mình rồi tắt ngay sau câu thoại chính.

**Quy tắc rút ra:** mỗi khoảng trống hỏi một câu: hình đang cho xem cái gì? Tiếng phải là của thứ đó, hoặc để trống. Đặt tiếng theo lời thì hay sai: khi có hình thật, phần lớn mốc phải dời.

**Công cụ mới:** `dung/san_sang.py` nhớ từng shot đã soát tiếng với clip nào; shot quay lại sẽ hiện ở dòng "CLIP CHƯA SOÁT TIẾNG". `am/soat.py` có danh sách chỗ không nhạc nên tự báo khi nhạc ngân lấn sang.

**Nhạc cũng phải theo hình:** nhạc neo theo lời thì dứt trễ hơn nửa giây sau khi điều cần thấy đã hiện. Neo vào đúng pose của hình.

**Chưa biết:** chưa ai nghe bằng tai.
