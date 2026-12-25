# Phòng Hậu kỳ · Sổ bài học

Mỗi bài: thấy gì trong phim của mình, đo được gì, đã đổi gì.

## 24/12/2026 · Chỗ im của mình không im

**Cảnh mổ:** tập 2, S09 (Theo đọc tem "tám năm trước", 113 giây). Kịch bản ghi "lặng hẳn" ở S09-03, "lặng" ở S09-05, 09, 11.

**Đo được:** ở cả bốn chỗ, nhạc và tiếng động tắt đúng, nhưng nền phòng (hầm, bóng đèn) lại TO lên 1 đến 2 dB. Lý do: mã trộn hạ nền 2 dB khi có người nói; lời dứt thì nền tự về mức cũ. Người xem nghe đúng lúc cần lặng thì phòng ù lên. Đo 40 chỗ "GIỮ" của cả tập 2: nền chỉ hạ rõ (từ 6 dB) ở 2 chỗ, và không chỗ nào tổng tiếng xuống dưới -50 dB.

**Trong S09:**
- Thừa: `the_roi` ở S09-02 (Theo cầm thẻ lên, thẻ đâu có rơi); `ghe_ken_nhe` ở S09-16; ba tiếng rè nối đuôi từ S09-13 tới S09-15, chỉ cần tiếng mở đầu và một tiếng ngắt.
- Nên im hẳn: S09-09 ("wasn't anything") và S09-11 ("until about February"). Chọn một, không phải cả bốn; im bốn lần thì không lần nào nặng.
- Đang tốt: bốn shot liền không có tiếng động nào dưới lời Theo; nốt trầm chỉ vào ở nắp súp S09-19.

**Quy tắc rút ra:** im là BỚT một lớp người xem đang nghe, không phải là không thêm gì. Mỗi cảnh nhiều nhất một chỗ im sâu, và phải có một tiếng đều chạy trước đó để khi nó dứt thì nghe thấy.

**Đã đổi:**
- `am/tron.py` có lệnh `IM từ đến dB`: nền và nhạc hạ hẳn trong nhịp nghỉ rồi mới về. Thử: hạ được 13 đến 14 dB; bỏ lệnh thì nền đứng nguyên.
- `am/soat.py` đo từng chỗ im và báo "CHƯA NGHE RA IM" nếu hạ chưa tới 9 dB.
- Bảng tập 3 (`ep03/am-thanh.md`) chia ba độ im, độ sâu chỉ bảy chỗ. Ví dụ S11-11: giẻ lau chạy đều từ S11-08, tới "Yours is still there." thì giẻ dừng.

**Chưa biết:** mọi số trên là đo bằng máy, chưa ai nghe bằng tai. Tập 1 và 2 không sửa lại.

## 25/12/2026 · Tiếng của thứ không có trong hình

**Cảnh mổ:** tập 3, S17-04 đến S17-07 (30,4 giây): You mắc trong tường, nhìn ba cái giẻ, rồi thú nhận "...used it for a step."

**Đo được:** sau câu kể ở S17-05 có 0,92 giây trống, em lấp bằng ba tiếng gạch siết, đỉnh -17 dB, trong khi hình là chiếc ghế và ba cái giẻ. Sau câu của You ở S17-06 lại thêm một tiếng, đỉnh -20 dB. Lời ở đây khoảng -20 dB, nên tiếng gạch nổi ngang lời.

**Thừa:** lớp gạch siết ở S17-05 và S17-06 (bốn tiếng). Người xem đang nhìn cái giẻ mà tai bị kéo về bức tường, và gạch siết mãi thì tới S17-12, lúc cần căng thật, nó hết nặng.

**Đã đổi:** bỏ bốn tiếng đó. Đồng hồ nâng 4 dB từ S17-05, chạy một mình, tắt ngay sau lời thú nhận. Gạch siết còn ở S17-01, 02, 04, 08, 09, 12, 13. Trộn thử: chỗ trống S17-05 và S17-06 chỉ còn đồng hồ, chỗ im S17-07 vẫn hạ 15 dB.

**Quy tắc rút ra:** mỗi khoảng trống hỏi một câu: hình đang cho xem cái gì? Tiếng phải là của thứ đó, hoặc để trống. Đặt tiếng theo lời thì hay sai: khi có hình thật, phần lớn mốc của S01 đến S17 phải dời.

**Lỗi khác tìm thấy nhờ soát:** nhạc S16-10 ngân lấn sang S17, cảnh phải không có nhạc. Đã cho dứt sớm 0,35 giây. `am/soat.py` nay có danh sách chỗ không nhạc của tập 3 nên tự báo.

**Công cụ mới:** `dung/san_sang.py` nhớ từng shot đã soát tiếng với clip nào; shot quay lại sẽ hiện ở dòng "CLIP CHƯA SOÁT TIẾNG".

**Nhạc cũng phải theo hình:** nhạc ở S04-05 neo theo lời nên dứt trễ hơn nửa giây sau khi gạch đã hiện. Đã neo vào pose 52, đúng lúc thấy gạch.

**Chưa biết:** chưa ai nghe bằng tai.
