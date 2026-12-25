# Cách chia subagent

## Hai tầng

| Tầng | Là gì | Nhớ được gì |
|---|---|---|
| **Phòng** | một cuộc chat Claude riêng, sống lâu: Trợ lý, Nội dung, Hình ảnh, Hậu kỳ, Phát hành | nhớ cả quá trình, giữ mạch của tập phim |
| **Subagent** | một người được phòng gọi vào cho **một việc**, xong thì báo cáo và nghỉ | không nhớ gì giữa hai lần gọi, chỉ biết hồ sơ của mình và bản giao việc |

Vì subagent bắt đầu với đầu óc trống nên mọi thứ cần nhớ nằm trong file: `PLAYBOOK.md` là cách làm, `LESSONS.md` là lỗi đã mắc và lời góp ý của CEO.

## Chín người

| Subagent | Phòng | Một sản phẩm | Không được làm | Kỹ năng |
|---|---|---|---|---|
| [minh-trend](../.claude/agents/minh-trend.md) | Nội dung | `topic.md` | viết kịch bản khi CEO chưa duyệt đề tài | studio-chon-de-tai |
| [lan-kich-ban](../.claude/agents/lan-kich-ban.md) | Nội dung | `script.md`, `factcheck.md` | chia shot, tự chấm điểm tổng | studio-viet-kich-ban |
| [quan-phan-canh](../.claude/agents/quan-phan-canh.md) | Nội dung | `storyboard.md`, `shots.json` | tự đổi lời, tự đặt bảng màu mới | studio-phan-canh |
| [vy-tham-dinh](../.claude/agents/vy-tham-dinh.md) | Nội dung | `review-*.md` | sửa bài của người khác | studio-tham-dinh |
| [khoa-truong-hinh](../.claude/agents/khoa-truong-hinh.md) | Hình ảnh | `visual-plan.md`, `qa-hinh-*.md` | dựng thay người khác | studio-dao-dien-hinh, studio-kiem-truoc-khi-quay |
| [hoa-dung-roi](../.claude/agents/hoa-dung-roi.md) | Hình ảnh | nhân vật tách lớp | dựng bối cảnh | studio-dao-dien-hinh |
| [bao-boi-canh](../.claude/agents/bao-boi-canh.md) | Hình ảnh | bối cảnh, đạo cụ, hiệu ứng | dựng nhân vật | studio-dao-dien-hinh, studio-hieu-ung-vfx |
| [dung-hoat-canh](../.claude/agents/dung-hoat-canh.md) | Hình ảnh | shot và khung hình | quay khi nháp chưa duyệt | studio-kiem-truoc-khi-quay, studio-hieu-ung-vfx |
| [khanh-giam-duyet](../.claude/agents/khanh-giam-duyet.md) | Phòng Chiếu | DUYỆT hoặc CHƯA DUYỆT | sửa phim, đăng video | tiêu chí nằm trong hồ sơ |

**Trợ lý, Hậu kỳ và Phát hành chưa có subagent riêng.** Ba phòng này tự làm trong chat của mình bằng kỹ năng `studio-dieu-phoi`, `studio-hau-ky`, `studio-dong-goi`.

## Ai chạy song song, ai phải chờ

```mermaid
flowchart LR
    minh[minh-trend] --> vy1{vy: đề tài} --> lan[lan-kich-ban] --> vy2{vy: kịch bản}
    vy2 --> giong[Hậu kỳ: khoá giọng] --> quan[quan-phan-canh] --> vy3{vy: storyboard}
    vy3 --> khoa[khoa: chia việc]
    khoa --> hoa[hoa-dung-roi] & bao[bao-boi-canh]
    hoa & bao --> v1{khoa: V1} --> dung[dung-hoat-canh] --> v2{khoa: V2, V3}
    v2 --> hk[Hậu kỳ: ghép] --> khanh{khanh: chốt}
```

- **Song song được:** `hoa-dung-roi` và `bao-boi-canh`, vì hai người ghi vào hai thư mục khác nhau.
- **Phải nối tiếp:** kịch bản → giọng → storyboard → dựng shot. Khâu sau cần số thật của khâu trước.
- **Luôn là người khác:** `vy-tham-dinh` và `khanh-giam-duyet`. Người vừa làm xong hay bỏ qua lỗi của chính mình.

## Khi nào gọi subagent, khi nào tự làm

| Tình huống | Chọn |
|---|---|
| Cần người đọc lạnh, chưa biết ý đồ | subagent |
| Việc trọn gói, đầu vào và đầu ra rõ, đọc nhiều file | subagent |
| Hai phần độc lập, ghi vào hai chỗ khác nhau | hai subagent song song |
| Sửa một chỗ nhỏ, hoặc đang trao đổi qua lại | phòng tự làm |
| Việc dựa nhiều vào mạch chuyện đang nói | phòng tự làm |
| Hai người cùng phải sửa một file | không chia, một người làm |

## Giao việc cho subagent

```
Việc: Chấm kịch bản tập 6, bản v2.
Đọc trước: productions/<phim>/ep06/script.md
Dùng kỹ năng: studio-tham-dinh
Giao ra: productions/<phim>/review-ep06-<ngày>.md
Đạt khi: đủ năm trục có trích dòng; kết luận PASS, SỬA hoặc BỎ; sửa xếp theo tác động
Không được: sửa script.md; đọc bảng tự chấm của người viết trước khi chấm xong
```

Subagent báo cáo lại theo mẫu: **Kết quả · Số đo · Bàn giao · Vướng · Bài học mới.** Phòng mở sản phẩm ra kiểm rồi mới nhận, sau đó chép bài học vào `team/<tên>/LESSONS.md`.

## Đã chạy thật tới đâu

Số lần gọi trong các chat của project, từ 18/12 tới trưa 25/12/2026:

| Subagent | Số lần | | Subagent | Số lần |
|---|---:|---|---|---:|
| vy-tham-dinh | 15 | | bao-boi-canh | 5 |
| lan-kich-ban | 12 | | hoa-dung-roi | 3 |
| quan-phan-canh | 11 | | minh-trend | 3 |
| khoa-truong-hinh | 6 | | dung-hoat-canh | 2 |
| | | | khanh-giam-duyet | 2 |

Bốn người phòng Hình ảnh được gọi ở phim thử trước đó. Từ khi làm series *My Dad Was Santa* (22/12), chat Hình ảnh tự dựng và tự quay, chưa gọi lại nhóm này. Vòng Nội dung (viết → chấm → sửa) là chỗ subagent được dùng nhiều nhất.

## Thêm một người mới

1. Tạo `.claude/agents/<tên>.md`: mô tả khi nào gọi, danh sách công cụ, nhiệm vụ, nhận từ ai, giao cho ai, luật cứng.
2. Tạo `team/<tên>/PLAYBOOK.md` và `LESSONS.md`.
3. Chỉ thêm khi có một **sản phẩm riêng** chưa ai chịu trách nhiệm.
4. Mở phiên Claude Code mới để nạp.
