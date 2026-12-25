# Sổ bài học: Khoa "Trưởng Hình ảnh"

Mỗi dòng gồm: ngày · nguồn (CEO / QA / số liệu) · bài học · áp dụng từ video nào.
Lời CEO chép nguyên văn trong ngoặc kép.

| Ngày | Nguồn | Bài học | Áp dụng từ |
|---|---|---|---|

- 20/12 (V2 bookend): QA màu bằng độ lệch chuẩn hue và tỉ lệ rối/vùng quanh, không bằng bão hòa trung bình (khung vàng nhiều trời/nước nên số bão hòa gây hiểu nhầm). Vị trí đồ trong set v1 không phải ràng buộc storyboard khi set sắp dựng lại: tính độ sâu từng vật rồi dời đồ thay vì giữ máy rộng.
- 25/12 (QA, Santa tập 3): soát từng shot riêng thì không thấy người biến mất, vì một shot thiếu người vẫn đẹp. S15-14, S16-08, S16-09 đã quay 2K rồi mới bị trả vì thiếu You; S17-02, 04, 06, 07, 13 đã được duyệt mà vẫn thiếu Kevin đứng cạnh ô cửa. Cách làm mới: chạy `soat_vang.py` (toạ độ thuần, dưới 1 giây) trước khi xếp hàng quay, và luôn xem tờ khung theo cặp shot trước, shot sau. Áp dụng từ S18 tập 3.
- 25/12 (QA, Santa tập 3): nhân vật đi ngang qua mặt phẳng đèn chính thì bị cắt đôi sáng tối (S11-05, S15-14). Shot có người đi hết khung thì dùng đèn đứng yên phía máy, không dùng đèn bám nhân vật.
