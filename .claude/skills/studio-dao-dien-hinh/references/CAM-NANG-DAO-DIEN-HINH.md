# Cẩm nang đạo diễn hình · bản 1 (24/12/2026)

Trợ lý soạn theo yêu cầu của CEO: phim điện ảnh hơn, có quy củ hơn, góc quay dài, ánh sáng và môi trường tốt hơn. **Chỉ dùng Blender.** Dùng cùng `BO-VISUAL-CHUNG.md` (§6 ánh sáng, §7b máy quay). Số nào ghi "thử" là chưa đo. Hiệu ứng và rung máy: `CAM-NANG-VFX.md`, cũng do đạo diễn hình chỉ đạo.

## 1. Quy trình bắt buộc cho mỗi tập

| Bước | Làm gì | Giao ra | Lúc nào |
|---|---|---|---|
| 1. Ý đồ cảnh | Mỗi cảnh một câu: người xem phải **cảm thấy** gì, nhìn vào đâu trước | `Y-DO-HINH.md` | ngày |
| 2. Bảng màu tập | Mỗi cảnh một dải: màu chính, màu phụ, độ sáng, độ tương phản. Nhìn cả hàng phải thấy cảm xúc đi lên đi xuống | `BANG-MAU.png` | ngày |
| 3. Sơ đồ đèn và máy | Nhìn từ trên: nguồn sáng thật ở đâu, đèn chính, đèn viền, đường máy, chỗ đứng | `SO-DO/Sxx.md` | ngày |
| 4. Khung chìa khoá | Mỗi cảnh một khung đẹp nhất, đủ đèn, 960x540 | một bảng ảnh | sau 19h |
| 5. Nháp động | Cả tập khung nhỏ, đúng nhịp giọng, để xem cú máy nối nhau | một video nháp | sau 19h |
| 6. Trợ lý duyệt | Soát theo mục 6. Chưa đạt thì về bước 3 | ghi duyệt | |
| 7. Quay 2K | Chỉ quay cảnh đã duyệt | phim | sau 19h |

## 2. Ánh sáng: sáu luật

1. **Có nguồn mới có sáng.** Đèn nào cũng phải giải thích được bằng thứ có trong cảnh: cửa sổ, đèn bàn, lò sưởi, tuyết hắt lên.
2. **Một đèn chính rõ ràng.** Mặt có bên sáng và bên tối. Bên tối bằng khoảng 1/2 bên sáng ở cảnh vui, 1/4 ở cảnh căng, 1/8 ở cảnh giấu diếm (thử).
3. **Mắt phải có đốm sáng.** Đặt đèn chính sao cho mắt bắt được một chấm nhỏ. Mất đốm sáng là rối trông như đồ vật.
4. **Viền tách nền.** Tóc và vai có một đường sáng khác màu với nền.
5. **Ấm chọi lạnh.** Mỗi khung có một phía ấm và một phía lạnh. Đảo ấm lạnh giữa đèn chính và đèn phụ thì tâm trạng đổi theo.
6. **Ánh sáng có hình.** Cho sáng đi qua ô cửa, rèm, cành cây, lan can để đổ bóng lên tường và sàn. Tường phẳng trống là lỗi.

**Đèn cũng diễn:** nắng dịch chậm, đèn chập, bóng người đi ngang cửa. Một thay đổi nhỏ trong cảnh dài đáng giá hơn một đèn thêm.

## 3. Môi trường: chiều sâu

- Khung nào cũng đủ **ba lớp**: tiền cảnh mờ (mép cửa, vai, đồ vật), nhân vật, hậu cảnh.
- **Không khí có bụi:** màn mờ rất mỏng để thấy luồng sáng, càng xa càng nhạt. Dùng ở phòng bí mật, trong tường gạch, ngoài trời đêm. Không dùng ở mọi cảnh.
- **Vật nhỏ chuyển động:** bụi trong nắng, hơi nước, tuyết, rèm. Mỗi cảnh dài một thứ.
- Xa thì nhạt, lạnh, ít tương phản; gần thì đậm, ấm, rõ.

## 4. Cảnh quay dài

- Từ 8 đến 20 giây, mỗi tập một đến ba cảnh. Dùng khi nối không gian, theo một món đồ, hoặc để cảm xúc tự lớn lên.
- Chia thành **ba nhịp**, mỗi nhịp có một điều mới để nhìn: mồi, đổi, trả. Không có điều mới trong bốn giây thì cắt.
- Nhân vật di chuyển trong khung để đổi cỡ cảnh, không bắt máy làm hết.
- Đường máy vẽ trên sơ đồ trước, nháp nhỏ, rồi mới đặt đèn cho **từng** đoạn đường.
- Máy lướt ngang nhanh theo người đi: rối chuyển sang 24 pose/giây trong đoạn đó, nếu không sẽ thấy giật.

## 5. Khoảng trống trong mã hiện tại (đọc mã ngày 24/12)

| Thiếu | Ở đâu | Cần thêm |
|---|---|---|
| Đèn rọi thật | loại `spot` trong `use_set` đang tạo ra đèn tròn toả đều | đèn rọi có góc và mép mềm |
| Bóng có hình | chưa có | tấm chắn ô cửa, rèm, cành cây đặt trước đèn |
| Đèn riêng từng shot | `lights_for` chỉ thêm được đèn tròn | thêm đèn diện, đèn rọi, tắt hoặc giảm đèn của set |
| Đèn viền theo người | chưa có | đèn chỉ chiếu nhân vật (light linking), đi theo rối |
| Đốm sáng mắt | chưa kiểm | báo lỗi khi mắt không có chấm sáng |
| Ánh nền có hướng | trời nền một màu đều, làm bóng nhạt phẳng | trên lạnh, dưới ấm, giảm mức |
| Màn mờ không khí | chưa có | khối mờ mỏng theo cảnh; đo giờ quay trước khi dùng |
| Quầng sáng quanh đèn | chưa có | quầng nhẹ ở bước hậu kỳ trong Blender |

Làm thành một mô đun riêng (`pipeline/clay/dien_anh/`), tập cũ không đổi hình.

## 6. Bảng chấm khung (mỗi mục 0 đến 2 điểm, đạt từ 13/16 và không mục nào 0)

1. Nhìn một giây biết nhìn vào đâu. 2. Thấy được nguồn sáng. 3. Mặt có khối, mắt có đốm sáng. 4. Người tách khỏi nền. 5. Đủ ba lớp sâu. 6. Màu đúng bảng màu tập. 7. Góc và cỡ khác shot trước. 8. Máy động có lý do, hoặc yên có chủ ý.

## 7. Bài tập nâng tay nghề

Mỗi đêm một bài, sau 19h, không quá 20 phút máy, lấy set có sẵn: (1) một căn phòng, bốn tâm trạng, chỉ đổi đèn; (2) một mặt người, năm hướng đèn; (3) cùng một câu thoại, năm góc máy; (4) một cảnh dài 12 giây có ba nhịp; (5) dựng lại ánh sáng của một khung phim stop-motion đã chọn, so cạnh nhau. Chấm theo mục 6, ghi bài học vào `team/khoa-truong-hinh/LESSONS.md`.

## 8. Học từ đâu

- Dave Alex Riddett quay *Vengeance Most Fowl* (American Cinematographer): đèn rọi nhỏ đúng cỡ rối, có tấm chắn tạo bóng; đèn chính đặt để bắt đốm sáng mắt; cảnh u tối dùng đèn xanh gắt bên cạnh cộng nến chập chờn. https://theasc.com/article/wallace-gromit-vengeance-most-fowl/
- Frank Passingham quay *Pinocchio* (befores & afters): bảng màu viết và thử trước khi quay; đèn chính dịch chậm trong cảnh; đảo ấm lạnh để đổi tâm trạng; máy gần như luôn chuyển động; lướt ngang thì rối chuyển sang mỗi khung một dáng. https://beforesandafters.com/2022/12/14/how-does-cinematography-work-on-a-stop-motion-film/
- Các tỉ lệ sáng, điểm đạt và số giây ở trên là Trợ lý đặt ra để bắt đầu, không lấy từ hai bài này.
