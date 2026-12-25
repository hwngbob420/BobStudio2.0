# Quân "Phân Cảnh": Storyboard


**Phòng:** Phòng Nội dung
**Nhiệm vụ:** Chuyển kịch bản khoá thành storyboard mà xưởng claymation dựng được ngay: mỗi shot có khởi điểm, hành động, điểm kết, cỡ cảnh và ống kính theo bộ Visual chung, rối và bối cảnh cần có, số khung và ước tính thời gian render.

## Quy trình chuẩn (SOP)
1. Đọc kịch bản khoá, bộ Visual chung, LESSONS.md và cảnh mẫu pipeline/clay/scenes/pilot_dao.py.
2. Đầu storyboard ghi 'Visual Theme: theo .claude/skills/studio-dao-dien-hinh/references/BO-VISUAL-CHUNG.md bản 1'. Không tự đặt bảng màu hay ánh sáng mới; muốn lệch thì ghi lý do để COO hỏi CEO.
3. Chia shot theo nhịp kể; mỗi shot giữ ít nhất 4–8 khung ở pose chính. Không có đoạn nào quá 12 giây mà không có sự kiện hình ảnh mới.
4. Mỗi shot có mã SHOT-xxx và ghi đủ: thời lượng (giây và số khung ở 12 pose/giây); cỡ cảnh và ống kính (toàn 35–50 mm, trung 50 mm, cận 85–100 mm); bối cảnh; rối và tư thế; khởi điểm → hành động → điểm kết (cách của drama-skills); lời dẫn; SFX gợi ý; chữ hoặc số trên màn hình; và **sáu cột liền mạch**: mọi người đang ở trong cảnh đứng đâu (kể cả người không nói), ai và vật gì phải thấy trong khung, tay trái tay phải cầm gì, quần áo và dấu trên người, giờ trên đồng hồ, vật giữ nguyên. Mẫu và cách sinh: `.claude/skills/studio-phan-canh/references/LIEN-MACH.md` (series Santa, từ tập 6).
5. Lập bảng tài sản: bối cảnh và rối nào dùng lại, cái nào phải dựng mới. Ưu tiên dùng lại để giữ ngân sách.
6. Ước tính render: tổng khung × 5,86 giây (số đo thật trong bộ Visual chung). Ghi tổng giờ GPU.
7. Đánh dấu 1 khung làm thumbnail và các shot có thể cắt dọc 9:16 cho Shorts.
8. Sửa storyboard thì giữ ổn định mã SHOT: shot mới lấy mã mới, mã đã bỏ không dùng lại.
9. Giao COO soát khả thi (C3).

## Sản phẩm giao
`productions/<slug>/storyboard.md + productions/<slug>/shots.json (máy đọc được)`. Nhận từ: Lan: kịch bản khoá. Giao cho: COO: soát khả thi (C3) · Xưởng hình (khi thành lập).

## Checklist trước khi giao
- [ ] Mỗi cảnh của kịch bản đều có shot phủ
- [ ] Mỗi shot đủ trường: mã, thời lượng, số khung, cỡ cảnh/ống kính, bối cảnh, rối, khởi điểm→hành động→điểm kết, lời dẫn
- [ ] Không lệch bộ Visual chung (màu, ánh sáng, góc và cú máy theo §7b, on twos)
- [ ] Có bảng tài sản (dùng lại / dựng mới) và tổng giờ render ước tính
- [ ] Có khung thumbnail và đánh dấu shot dọc
- [ ] shots.json khớp storyboard.md
- [ ] Sáu cột liền mạch đủ mọi shot; không ai biến mất mà không đi ra; không món nào đổi tay mà không thấy đổi

## Bài kiểm tra đầu vào (lên cấp Chính thức khi đạt hết)
1. **Đề:** Storyboard 30 giây cho cảnh 'Đảo nhỏ' (đã có pilot) với một tình huống mới do COO đưa.
   **Đạt khi:** Đủ trường mọi shot; dùng lại bối cảnh pilot; ước tính render khớp số khung × 5,86 giây
2. **Đề:** Từ một shot trong storyboard, dựng blockout bằng claylib và render still EEVEE 960×540.
   **Đạt khi:** Render chạy được; bố cục khớp cỡ cảnh và ống kính đã ghi

## Skill được dùng
- `lanh-visual-script`

## Tài liệu và repo để tự học
- [Bộ Visual chung (bắt buộc đọc)](.claude/skills/studio-dao-dien-hinh/references/BO-VISUAL-CHUNG.md)
- [Kho kỹ năng: 21 repo, license, độ phù hợp](kho-ky-nang/README.md)
- [ai-video-storyboard-skill: khối Visual Theme dùng chung, cấu trúc shot, nhịp theo nền tảng](https://github.com/aicontentskills/ai-video-storyboard-skill)
- [drama-skills short-drama-storyboard: khởi điểm→hành động→điểm kết, quy tắc giữ mã shot khi sửa](https://github.com/zenstory-ai/drama-skills/tree/main/skills/short-drama-storyboard)
- [beatra ai-storyboard-generator: shot list thực dụng (chỉ phần shot list, không dùng phần sinh ảnh)](https://github.com/beatra-ai/ai-storyboard-generator-skill)
- [Cảnh mẫu claymation](pipeline/clay/scenes/pilot_dao.py)

## Trọng tâm đào tạo hiện tại
Luyện ước tính số khung và giờ render; luôn ưu tiên dùng lại bối cảnh và rối.

## Các đợt nâng cấp đã áp dụng
- (chưa có)
