# Luồng làm việc một tập phim

Mười bước, từ ý tưởng tới số liệu. Bước nào cũng có **sản phẩm giao ra** và **cổng** phải qua mới đi tiếp.

| # | Bước | Phòng | Nhận vào | Giao ra | Cổng và người ký |
|---|---|---|---|---|---|
| 1 | Đề tài | Nội dung | định hướng của CEO, số liệu tập trước | `topic.md` | **C1** có bằng chứng, từ 36/45 · điều phối soát, CEO duyệt |
| 2 | Kịch bản, kèm 3 tiêu đề và ý thumbnail | Nội dung, Phát hành | topic đã duyệt | `script.md`, `dong-goi.md` | **C2** fact có nguồn, thẩm định đạt, khoá lời |
| 3 | Thu và khoá giọng | Hậu kỳ | lời đã khoá | giọng từng câu, bảng độ dài thật | Trợ lý chốt giọng |
| 4 | Storyboard theo giọng | Nội dung | giọng đã khoá | `storyboard.md`, `shots.json`, `lien-mach.md` | **C3** đủ shot, liền mạch, dựng được |
| 5 | Dựng nhân vật, bối cảnh; nháp hình | Hình ảnh | storyboard | asset, khung mẫu, video nháp | **V1** asset đạt · **V2** nháp đạt |
| 6 | Quay 2K | Hình ảnh | nháp đã duyệt | clip từng shot | **V3** đủ clip, đúng độ dài, soát lại trên clip thật |
| 7 | Tiếng động, nhạc, phụ đề, ghép | Hậu kỳ | clip và giọng | phim bản `-v1` | bảng kiểm bản cuối |
| 8 | Phòng Chiếu | Giám duyệt, CEO | phim đã ghép | DUYỆT, hoặc phiếu sửa | giám duyệt chốt, CEO xem |
| 9 | Phát hành | Phát hành | phim đã duyệt | video nháp hoặc không công khai, 3 cặp A/B | **CEO nói rõ mới công khai** |
| 10 | Đọc số | Phát hành | YouTube Studio | số 24 giờ, 48 giờ, 7 ngày | chưa đủ 48 giờ thì chưa kết luận |

## Vì sao xếp thứ tự như vậy

- **Khoá giọng trước khi quay.** Tập 1 quay theo nhịp ước 145 từ/phút trong khi giọng thật khoảng 205, phim dư gần 6 phút khoảng lặng. Từ đó độ dài shot đi theo giọng.
- **Soát ở bản nháp, không soát ở bản 2K.** Tập 2 phải quay lại hơn 40 shot vì những lỗi đã thấy được ở bản nháp.
- **Ghi liền mạch ngay trong storyboard.** Tập 3 phải quay lại hơn mười shot vì không ghi ai còn đứng trong cảnh.
- **Nghĩ tiêu đề khi khoá kịch bản.** Thumbnail là một cảnh dàn riêng, cần thời gian như một shot.

## Khi một khâu không đạt

```mermaid
flowchart LR
    X[Sản phẩm] --> S{Soát}
    S -->|đạt| T[Bước kế tiếp]
    S -->|lỗi hình| H[Hình ảnh sửa ở nháp rồi quay lại]
    S -->|lỗi lời| N[Nội dung sửa, báo Hậu kỳ thu lại câu đó]
    S -->|lỗi tiếng| K[Hậu kỳ trộn lại, bản -v2]
    H & N & K --> S
    S -->|cùng một lỗi lặp lại| L[Ghi LESSONS và thêm vào bảng kiểm]
```

Phiếu sửa đi theo trạng thái: `moi` → `dang-sua` → `cho-duyet` → `dat`. Người sửa không tự đặt `dat`.

## Làm gối đầu

Lúc tập này đang quay thì phòng Nội dung chuẩn bị tập sau.

| | Nội dung | Hình ảnh | Hậu kỳ | Phát hành |
|---|---|---|---|---|
| Tập đang lên sóng | | | | đọc số |
| Tập đang làm | trả lời câu hỏi | quay | trộn, ghép | thumbnail |
| Tập kế tiếp | khoá lời, storyboard | ý đồ, sơ đồ đèn | thu giọng | tiêu đề |
| Tập sau nữa | dàn ý | | | |

## Ngày để nghĩ, đêm để máy chạy

| Giờ | Việc |
|---|---|
| 9h đến 9h30 | xem kết quả đêm qua: xong gì, hỏng gì, vì sao |
| 9h30 đến 18h | viết, lên kế hoạch, sửa mã, nâng tay nghề. Không mở Blender, không nạp mô hình giọng |
| 18h đến 18h45 | chốt hàng việc đêm: thứ tự và điều kiện dừng |
| 19h đến 9h | quay, thu giọng dài, ghép phim. Tự dừng trước 9h |

## Việc nào cần CEO

| Trợ lý tự chốt | Phải có CEO đồng ý trong chat |
|---|---|
| giọng, nhạc, hình, thứ tự làm, lịch máy | đề tài mới, xem phim xong |
| duyệt nháp, trả về sửa | công khai video |
| chọn cách sửa lỗi | chi tiền, đổi cài đặt kênh, chấp nhận điều khoản |
| | tải công cụ mới, xoá tư liệu |
