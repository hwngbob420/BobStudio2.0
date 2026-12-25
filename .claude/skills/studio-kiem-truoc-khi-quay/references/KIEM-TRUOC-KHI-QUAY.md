# Kiểm trước khi quay (dùng từ tập 3)

Soát bằng hình nháp trước khi quay 2K. Shot nào còn một ô chưa đạt thì chưa đưa vào hàng quay.

Nguồn: hai báo cáo `_dungphim/lam-lai/tap2/review-giam-duyet.md` (bản 1: 3 lỗi chặn, 36 lỗi nhỏ) và `review-giam-duyet-v2.md`, cộng những gì Phòng Hình ảnh gặp khi sửa. Mã shot trong ngoặc là ví dụ ở tập 2.

## 1. Cách soát

1. Đọc lời của shot, gạch chân mọi động từ và mọi đồ vật được nhắc. Đó là danh sách phải thấy trên hình.
2. Ra nháp ít nhất 4 thời điểm: đầu, giữa, cuối, và đúng khung của động tác chính. Shot có đi lại, rơi, chạm: thêm khung ngay trước và ngay sau.
3. Phóng to vùng bàn tay, bàn chân, chỗ hai vật gặp nhau. Ảnh thu nhỏ không lộ lỗi xuyên: lỗi chân tụt nền ở S11-06 lọt cả lượt xem dày, chỉ thấy khi phóng to.
4. Xem nháp liền với shot trước và shot sau.
5. Sau khi quay, soát lại 4 khung và khung chạm trên clip thật.

Lệnh nháp, chạy trong `pipeline/clay/santa_ep02` (tập 3 dùng thư mục của tập 3):

```
export BOB_KEY=C:/BobStudio2.0/_dungphim/lam-lai/tap2/khoa-gop.json
bash xem.sh <tên> <shot,shot> --lt 0.45        # trong nhà
bash xem_pho3.sh <tên> <shot,shot> --lt 0.45   # ngoài phố, chỉ khi không có máy ngoài phố nào đang quay
```

- Có `BOB_KEY` thì `--lt` tính trên số khung thật đã khoá theo giọng. Thiếu nó, nháp dùng số khung của storyboard và mốc sẽ lệch.
- Máy nháp tự báo: `TAY-THIẾU[tên số]` là tay không với tới, `CHE[...]` là bị vật khác che, `NGOÀI[...]` là đầu ra ngoài khung. Thấy `TAY-THIẾU` thì phải nhìn hình; sửa bằng cách đưa người lại gần, đừng chỉ kéo tay.

## 2. Lỗi chặn: có một là không quay

- [ ] **Vật xuyên nhau.** Đồ nằm trong hộp phải lọt trọn, tính cả ăng-ten, quai, nơ (S09-07). Đồ trượt, rơi, đi ngang: kiểm cả đường đi, không chỉ điểm đầu và cuối (hộp cơm qua chậu cây S11-04, gói đè vào thùng S08-09).
- [ ] **Bàn chân.** Đủ cổ chân và bàn chân, xỏ vào giày dép, đúng chiều gót và mũi (S16-01). Ống quần kết thúc bằng gấu, không tròn như mỏm cụt.
- [ ] **Chân và mặt đất.** Chân đặt phẳng, có bóng, không tụt, không lòi dưới mép nền, không nhón (S11-06, S19-07). Soát mọi khung khi đi qua cửa, lên xuống bậc, ra tuyết.
- [ ] **Bộ phận bị mất.** Nằm, cúi, quay lưng: vẫn đọc ra đầu và tay (Moxie như mất đầu S08-08).

## 3. Tay và đồ vật

- [ ] Có tay thì thấy ngón ôm hoặc chạm vào đồ. Đồ không được lơ lửng cạnh người hay dán trước áo (S01-02, S16-06, S19-08).
- [ ] Đồ chỉ dịch chuyển khi có lực thấy được: tay đẩy, tay kéo, tay thả (thẻ tự nhấc S09-02, bộ đàm tự tụt S10-05).
- [ ] Đồ không tự hiện trong tay. Nó nằm sẵn ở đâu đó trong khung, tay chạm rồi mới nhấc (chùm khoá S11-05).
- [ ] Nhấc, đặt, kéo diễn ra qua vài khung, không nhảy trong một khung (gói S15-06, cốc S11-09).
- [ ] Ngón tay không đâm xuyên thẻ, giấy. Cầm ở mép.
- [ ] Đưa đồ cho nhau: thấy cả tay đưa và tay nhận. Đồ qua cửa kính thì kính phải mở (S19-07).
- [ ] Khuỷu tay gập như khớp, không cong như ống (S09-15).

## 4. Hành động khớp lời

- [ ] Mỗi động từ trong lời có một động tác thấy được: "touches", "kisses", "turns out an empty pocket", "it does it again" (S20-01, S08-06, S07-04, S20-02). Lời nói hai lần thì hình làm hai lần.
- [ ] Động tác rơi đúng từ, lấy khung trong `giong/chu/<cảnh>.json`.
- [ ] Khung động tác = tỉ lệ × `khung_dong_tac` trong `giong/khoa-canh/<cảnh>.json`, không nhân với số khung storyboard. Với động tác chạm, ghi thẳng số khung.
- [ ] Mốc gửi Hậu Kỳ lấy từ clip đã quay, không lấy từ kịch bản phân cảnh.
- [ ] Đồ được nhắc phải đúng chỗ như lời ("trên kệ" mà gói nằm trên thùng: S21-02, S21-07).

## 5. Đọc được hình

- [ ] Đồ là manh mối phải nổi khỏi nền: khác màu với thứ nằm dưới, đủ to, thấy bộ phận đặc trưng (tua vít đỏ trên lót đỏ S19-03).
- [ ] Đồ nhìn ra ngay là gì khi chỉ hiện nửa giây: áo len có cổ và tay áo, cặp tất thấy đủ hai chiếc (S13-02, S13-06).
- [ ] Chữ, nhãn, dấu ngày mà lời nhắc tới phải đọc được khi xem trên điện thoại, mặt chữ quay về máy (S09-04, S03-06).
- [ ] Số đếm bằng ngón tay đọc ra đúng số (S06-07).
- [ ] Không vật nào che mặt người đang diễn, không che thứ mà lời đang nói tới (S08-02, S07-04, S20-01).
- [ ] Đầu và đồ chính không bị cắt ở mép khung (S07-02, S13-01).

## 6. Mặt và ánh sáng

- [ ] Cảnh đêm vẫn thấy mắt và miệng. Thêm đèn mặt lạnh hoặc ánh cửa sổ nếu cần (S15-04 đến S15-08, S10-07).
- [ ] Đèn mặt khai bằng `light=[...]` ngang hàng trong `S(...)`. Đặt trong phần máy quay thì không có tác dụng.
- [ ] "Nheo mắt" không thành nhắm tịt; nhắm mắt chỉ khi diễn cần (S02-04, S02-06, S04-08, S11-03).
- [ ] Màu da, tóc, áo của một người không đổi giữa hai shot liền nhau (S19-07 sang S19-08).
- [ ] Đèn màu ra đúng màu, không cháy thành trắng (đèn hậu S19-11).

## 7. Chất liệu

- [ ] Dây, nơ, chỉ mềm: rủ xuống, có độ chùng, không thẳng như que, không rơi như vòng cứng (S02-04, S10-05, S06-02, S07-05, S09-06).
- [ ] Tuyết, đất phản ứng với động tác: xúc thì tuyết theo xẻng; vũng nước loang, không là đốm tròn dẹt (S16-06, S16-07).

## 8. Đúng với các shot khác

- [ ] Đạo cụ cùng mẫu với lần xuất hiện trước: cỡ, màu giấy, màu nơ, chữ. Dùng lại đúng hàm đạo cụ, không khai màu lại bằng tay.
- [ ] Tên và màu gói quà: lập một bảng cho cả tập. Gói "mới" không trùng tên cũ, một gói giữ một màu (S13-02, S13-03, S10-10).
- [ ] Đồ trên bàn, trên sàn cùng vị trí giữa các shot của một cảnh. Dời một món thì sửa hết các shot thấy món đó.
- [ ] Quần áo, giày đúng `trang-phuc.md` và hợp nơi chốn: ra tuyết phải có giày, trừ khi truyện cần khác.
- [ ] Đạo cụ dùng chung với tập đã duyệt thì làm biến thể trong thư mục của tập mới, không sửa file chung.
- [ ] Không ai biến mất giữa hai shot: chạy `python -X utf8 soat_vang.py` trong thư mục mã của tập (tập 3: `pipeline/clay/santa_ep03`). Mở xem mọi dòng VẮNG và LẤM; sửa hoặc ghi rõ lý do bỏ qua.
- [ ] Shot có cánh cửa phấn mở hoặc đóng khi có người đứng gần: chạy `soat_canh.py` (từng pose, cánh có cắt hoặc che người không). Nháp phải có đúng các pose cánh đang quay, không chỉ đầu và cuối.

## 9. Nhịp hình

- [ ] 30 giây đầu: có chuyển động trong 3 giây đầu, mỗi shot một động tác hoặc máy đẩy (S01-01 đến S01-04).
- [ ] Không đứng hình quá khoảng 3 giây, trừ khi sự im lặng là ý của truyện. Thêm chớp mắt, đổi trọng tâm, liếc mắt.
- [ ] Người ngoài lời vẫn sống: nhìn theo người nói, thở, đổi chân.

## 10. Trước khi bấm quay

- [ ] Mọi shot trong đợt đã qua mục 2 đến 9 bằng hình nháp.
- [ ] Quay lại một shot: đổi tên cả `done` lẫn `seq.json`, giữ bản cũ.
- [ ] Mỗi lúc chỉ một máy ngoài phố. RAM trống dưới 3 GB thì hàng quay tự nghỉ; đừng chạy thêm shot có lớp đồ hoạ cùng lúc.
- [ ] Quay xong chạy `kiem_clip.py`: đủ clip, đúng cỡ, đúng số khung.

## Còn nợ từ tập 2, đừng lặp lại ở tập 3

Tay ôm gói ở cửa (S01-02, S01-04, S16-02, S16-04) · gói lơ lửng (S16-06) · thẻ tự nhấc (S09-02) · khuỷu tay (S09-15) · nơ rơi cứng (S06-02, S07-05, S09-06) · mắt nhắm tịt (S02-04, S02-06, S04-08, S04-10, S11-03) · tay Mẹ nhận bộ đàm và chân Theo nhón (S19-07) · bộ đàm tự tụt (S10-05) · xe nền giống hệt xe Mẹ (S19-11).

## Bồ hóng, vết bẩn trên mặt (trợ lý chốt 24/12, mọi tập)

- Mặt chỉ lấm vệt, không bao giờ phủ kín; mắt, miệng và cằm luôn sạch. Lý do: mặt đen kín dễ bị hiểu là blackface.
- Màu xám than lạnh, không ngả nâu (nhìn như vết bỏng). Đốm quanh miệng nhìn như râu.
- Dùng `pipeline/clay/santa_ep03/bohong.py` (mức 1, 2, 3).
