# Mẫu cột liền mạch trong storyboard (dùng từ tập 6)

Vì sao có: sáng 25/12 tập 3 phải quay lại hơn mười shot vì storyboard không ghi ai còn đứng trong cảnh (một người nhìn sang người kia mà người kia không có trong khung; một người biến mất giữa hai shot; vết lấm mất rồi lại hiện).

## Sáu cột, mỗi shot đều phải có

| Cột | Ghi gì | Ví dụ |
|---|---|---|
| Trong phòng, đứng đâu | **Mọi người đang ở đó**, kể cả người không nói và người ngoài khung. Ai đi ra thì ghi shot họ đi | một người nói, ba người kia vẫn đứng trong bóng |
| Phải thấy trong khung | Người và đồ mà hình bắt buộc có, gồm cả đồ đang treo khi đứng giờ | cốc sữa đổ còn treo giữa không |
| Tay | Tay trái, tay phải cầm gì. Đổi tay thì phải có shot thấy đổi | tờ giấy ở tay phải |
| Quần áo và dấu trên người | Bộ đồ, giày, mũ; lấm, ria bút dạ, tuyết. Dấu nào mất thì ghi mất ở đâu | áo khoác còn bám tuyết |
| Giờ | Đồng hồ trên hình chỉ mấy giờ; chưa thấy đồng hồ thì ghi buổi | đồng hồ tường 18:00 |
| Vật giữ nguyên | Đồ trên bàn, trên sàn, cửa mở hay đóng, đèn | cái bát ở mép bàn |

## Cách làm

1. Sau khi `build.py` ra `storyboard.md`, chép `ep06/source/lien-mach.py` sang tập đang viết và điền: `C(...)` cho đầu mỗi cảnh, `S(...)` chỉ ở shot có thay đổi.
2. Chạy `python -X utf8 epNN/source/lien-mach.py`. Nó ghi `epNN/lien-mach.md` và chèn dòng "Liền mạch" dưới từng shot trong `storyboard.md`. Chạy lại `build.py` thì chạy lại lệnh này.
3. Máy tự chặn: thiếu cảnh, mã shot sai, nhân vật có trong rối mà bảng ghi không có mặt. Máy tự nhắc: cỡ rộng mà người đang có mặt không có trong rối.
4. Người soát bằng mắt: mỗi chỗ đổi tay, đổi đồ, có người vào ra, đều có lý do nhìn thấy được.

## Năm câu hỏi trước khi khoá storyboard

- [ ] Cảnh nào mất một người so với cảnh trước, cùng phòng cùng giờ, mà không ai đi ra?
- [ ] Ai bị vẽ, bị lấm, bị tuyết bám: shot nào hết, vì sao hết?
- [ ] Món nào đổi tay giữa hai shot mà không thấy đổi?
- [ ] Đang đứng giờ: đồ treo giữa không còn đủ ở mọi shot không?
- [ ] Quần áo ở shot này có làm được việc của shot sau không (khoá để kéo, cổ áo để sửa, dây giày để buộc)?

## Soát máy khi sinh bảng

Chạy `epNN/source/lien-mach.py` sẽ in hai danh sách phải mở xem: cỡ trung, rộng có người trong phòng mà shot không khai, và ghi chú shot nhắc tên người mà rối không khai. Có tay, chân, vai trong khung thì ghi `T('Sxx-yy', 'thiếu rối: ...')` và báo Phòng Hình ảnh khai thêm.

**Dạng bảng từ 25/12:** theo bảng của Phòng Hình ảnh (`visual/santa-tap-4/LIEN-MACH.md`), sinh bằng `xuat_visual` trong `lien_mach.py`; mẫu đã điền là `ep05/source/lien-mach.py`. Khuôn tập 6 đã gọi hàm này.
