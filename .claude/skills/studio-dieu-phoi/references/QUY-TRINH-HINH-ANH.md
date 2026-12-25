# Quy trình Phòng Hình ảnh · v1 (20/12/2026)

```
Vy (trưởng phòng Nội dung) giao gói: script khoá + storyboard + shots.json + asset-list
  → Khoa lập visual-plan (tra kho-asset/INDEX.json: có sẵn / cần dựng)
  → Hoa dựng nhân vật tách lớp ‖ Bảo dựng bối cảnh, props, fx ─V1 (Khoa QA asset)─→
  → Dũng dựng shot, render khung mẫu mỗi cảnh ─V2 (Khoa)─→ render toàn bộ
  → Khoa QA cả video ─V3─→ CEO xem trước → Hậu kỳ (chưa lập)
```
Quy chuẩn kho asset: .claude/skills/studio-dao-dien-hinh/references/KHO-ASSET.md. Giờ GPU render: không giới hạn (CEO 20/12), vẫn ghi thời gian thật.
Upload, public, chi tiền, tải về: cần câu đồng ý của anh trong chat.

## Yêu cầu sửa từ phòng chiếu (CEO)
CEO ghi lỗi trong phòng chiếu (`phong-chieu/`). Phim: `productions/<phim>/yeu-cau-sua.json`; hình trong kho: `visual/yeu-cau-sua.json`. Đọc các mục `trang_thai: "moi"` có `team: "visual"`. Nhận việc đổi thành `dang-sua`; sửa xong ghi `phan_hoi` (đã sửa gì) và đổi thành `cho-duyet`. Chỉ CEO đổi thành `dat`. Không xoá mục nào.

CEO gửi theo đợt: phiếu việc ở `phong-chieu/hang-doi/DOT-xxx.json`. Nhận và sửa mọi mục `team: "visual"` của đợt trong một lượt. Mục `nhap` là comment chưa gửi: không đụng vào.

- 23/12: CEO uỷ quyền cho Khanh "Giám duyệt" (`khanh-giam-duyet`, ngồi Phòng Chiếu) góp ý, đặt `dat` và chốt phim lên sóng hay chưa. Team nhận comment của Khanh như comment của CEO.
