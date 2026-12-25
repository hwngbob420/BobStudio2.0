# Quy trình Phòng Nội dung · v3 (19/12/2026)

```
Minh quét trend (đợt có ngày) → topic sheet ─C1 (COO soát bằng chứng)─→ CEO duyệt trên trang
  → Lan kịch bản + factcheck ─C2 (COO soát fact, khoá kịch bản)─→
  → Quân storyboard + shots.json + ngân sách render ─C3 (COO soát khả thi)─→ Xưởng hình (chưa lập)
```

| Cổng | Ai ký | Điều kiện qua |
|---|---|---|
| C1 · topic | COO, sau đó **CEO duyệt** | Báo cáo quét có ngày mẫu và độ tin cậy; fact có nguồn T1–T3; ≥36/45 với bằng chứng cho từng điểm; không trùng video cũ; dựng được bằng bộ Visual chung |
| C2 · kịch bản | COO | Mọi fact trong factcheck.md ≥0,7; câu đầu nhắc lại tiêu đề, cái giá trong 15 giây; kết buộc chọn phe; đã khử giọng AI |
| C3 · storyboard | COO | Mọi cảnh có shot phủ; đủ trường; đúng bộ Visual chung; tổng giờ render ước tính (khung × 5,86 giây) nằm trong ngân sách anh đặt |

## Nguyên tắc
- **Topic phải được anh duyệt trên trang** mới được viết kịch bản. Bấm trên trang là duyệt topic; còn upload hay public video thì vẫn cần câu đồng ý của anh trong chat.
- **Mỗi đợt quét trend nằm trong thư mục riêng có ngày** và không ghi chồng lên đợt cũ. Đợt sau so với đợt trước để thấy xu hướng tăng hay giảm.
- **Dùng lại bối cảnh và rối là mặc định.** Dựng mới phải ghi lý do trong bảng tài sản của storyboard.
- **Phương pháp học từ repo:** chỉ học cách làm. Không chép nội dung, ví dụ hay media của repo vào video.

## Phương pháp lấy từ đâu
Chi tiết license nằm ở kho-ky-nang/README.md.
- **Quét trend có ngày mẫu, xếp hạng cảm xúc, ngày quét lại:** oh-story-claudecode / story-short-scan.
- **Cấp nguồn T1–T5, chấm khớp nguồn 0–1:** claude-blog / blog-factcheck.
- **Khung "what-if concept short":** shanyin-screenwriting-master (MIT, giữ ghi công @山音).
- **Khử giọng AI 3 lớp:** oh-story-claudecode / story-deslop.
- **Thư viện hook 3 giây và đảo chiều:** short-drama-factory (chỉ học cấu trúc).
- **Khối Visual Theme dùng chung, cấu trúc shot:** ai-video-storyboard-skill.
- **Khởi điểm → hành động → điểm kết, giữ mã SHOT khi sửa:** drama-skills / short-drama-storyboard.
- **Hook, beat, thumbnail của kênh thắng:** .claude/skills/studio-chon-de-tai/references/PLAYBOOK-TOI.md (nghiên cứu của đội v2).

## Yêu cầu sửa từ phòng chiếu (CEO)
CEO ghi lỗi trong phòng chiếu (`phong-chieu/`), lưu ở `productions/<phim>/yeu-cau-sua.json`. Đọc các mục `trang_thai: "moi"` có `team: "content"`. Nhận việc đổi thành `dang-sua`; sửa xong ghi `phan_hoi` và đổi thành `cho-duyet`. Chỉ CEO đổi thành `dat`. Không xoá mục nào.

CEO gửi theo đợt: phiếu việc ở `phong-chieu/hang-doi/DOT-xxx.json`. Nhận và sửa mọi mục `team: "content"` của đợt trong một lượt. Mục `nhap` là comment chưa gửi: không đụng vào.

- 23/12: CEO uỷ quyền cho Khanh "Giám duyệt" (`khanh-giam-duyet`, ngồi Phòng Chiếu) góp ý, đặt `dat` và chốt phim lên sóng hay chưa. Team nhận comment của Khanh như comment của CEO.
