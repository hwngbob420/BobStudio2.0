# BobStudio2.0 · Bộ kỹ năng của xưởng phim đất sét

Cách BOB BRO MEDIA làm một tập phim hoạt hình đất sét cho YouTube bằng Claude Code và Blender: **luồng làm việc, cách chia subagent, và kỹ năng của từng khâu**. Rút từ series *My Dad Was Santa*.

## Luồng làm việc

```mermaid
flowchart TD
    B1["1 · Đề tài<br/>Nội dung"]:::nd -->|"C1: CEO duyệt"| B2["2 · Kịch bản, 3 tiêu đề<br/>Nội dung"]:::nd
    B2 -->|"C2: khoá lời"| B3["3 · Thu và khoá giọng<br/>Hậu kỳ"]:::hk
    B3 -->|"độ dài thật"| B4["4 · Storyboard theo giọng<br/>Nội dung"]:::nd
    B4 -->|"C3: dựng được"| B5["5 · Dựng asset, nháp hình<br/>Hình ảnh"]:::ha
    B5 -->|"V1, V2: nháp đạt"| B6["6 · Quay 2K ban đêm<br/>Hình ảnh"]:::ha
    B6 -->|"V3: đủ clip"| B7["7 · Tiếng, nhạc, phụ đề, ghép<br/>Hậu kỳ"]:::hk
    B7 --> B8["8 · Phòng Chiếu<br/>Giám duyệt, CEO"]:::pc
    B8 -->|"duyệt"| B9["9 · Phát hành, thử A/B<br/>Phát hành"]:::ph
    B9 --> B10["10 · Đọc số 24h, 48h, 7 ngày<br/>Phát hành"]:::ph
    B8 -.->|"chưa đạt: phiếu sửa về đúng phòng"| B5
    classDef nd fill:#2f6f4f,color:#fff,stroke:#1d4a34
    classDef hk fill:#7a4b9a,color:#fff,stroke:#523068
    classDef ha fill:#b5562b,color:#fff,stroke:#7d3a1c
    classDef pc fill:#8a6d1b,color:#fff,stroke:#5f4a10
    classDef ph fill:#2b6a9e,color:#fff,stroke:#1c4769
```

Xanh lá là Nội dung, tím là Hậu kỳ, cam là Hình ảnh, vàng là Phòng Chiếu, xanh dương là Phát hành. Trợ lý điều phối cả mười bước. Số liệu ở bước 10 quay về bước 1 của tập sau.

Từng bước giao gì, ai duyệt: **[docs/1-LUONG-LAM-VIEC.md](docs/1-LUONG-LAM-VIEC.md)**

## Chia subagent

```mermaid
flowchart LR
    TL{{Trợ lý}} --> ND[Phòng Nội dung] & HA[Phòng Hình ảnh] & HK[Phòng Hậu kỳ] & PH[Phòng Phát hành] & PC[Phòng Chiếu]
    ND --> minh[minh-trend<br/>đề tài] & lan[lan-kich-ban<br/>kịch bản] & quan[quan-phan-canh<br/>storyboard] & vy[vy-tham-dinh<br/>chấm độc lập]
    HA --> khoa[khoa-truong-hinh<br/>chia việc, soát hình] & hoa[hoa-dung-roi<br/>nhân vật] & bao[bao-boi-canh<br/>bối cảnh, đạo cụ] & dung[dung-hoat-canh<br/>dựng shot, quay]
    PC --> khanh[khanh-giam-duyet<br/>chốt lên sóng]
```

Ba nguyên tắc: **mỗi người một sản phẩm · người làm không tự chấm · mỗi file chỉ một người ghi.** Khi nào gọi ai, giao việc thế nào: **[docs/2-CHIA-SUBAGENT.md](docs/2-CHIA-SUBAGENT.md)**

## Bộ kỹ năng

### Kỹ năng của xưởng · `.claude/skills/studio-*`

| Bước | Kỹ năng | Dùng để | Người dùng chính |
|---|---|---|---|
| mọi bước | [studio-dieu-phoi](.claude/skills/studio-dieu-phoi/SKILL.md) | giao việc, giữ cổng, xếp lịch ngày đêm | Trợ lý |
| 1 | [studio-chon-de-tai](.claude/skills/studio-chon-de-tai/SKILL.md) | quét xu hướng, chấm đề tài /45 | minh-trend |
| 2 | [studio-viet-kich-ban](.claude/skills/studio-viet-kich-ban/SKILL.md) | hook, lời, bộ lọc máy trước khi nộp | lan-kich-ban |
| 1, 2, 4 | [studio-tham-dinh](.claude/skills/studio-tham-dinh/SKILL.md) | chấm lạnh, có bằng chứng | vy-tham-dinh |
| 4 | [studio-phan-canh](.claude/skills/studio-phan-canh/SKILL.md) | chia shot, sáu cột liền mạch | quan-phan-canh |
| 5 | [studio-dao-dien-hinh](.claude/skills/studio-dao-dien-hinh/SKILL.md) | ánh sáng, màu, cú máy, chấm khung | khoa-truong-hinh |
| 5 | [studio-hieu-ung-vfx](.claude/skills/studio-hieu-ung-vfx/SKILL.md) | cú va, rung máy, bụi khói đất sét | bao-boi-canh, dung-hoat-canh |
| 5, 6 | [studio-kiem-truoc-khi-quay](.claude/skills/studio-kiem-truoc-khi-quay/SKILL.md) | bắt lỗi ở bản nháp | dung-hoat-canh, khoa-truong-hinh |
| 3, 7 | [studio-hau-ky](.claude/skills/studio-hau-ky/SKILL.md) | giọng, tiếng động, nhạc, bản cuối | Phòng Hậu kỳ |
| 9, 10 | [studio-dong-goi](.claude/skills/studio-dong-goi/SKILL.md) | tiêu đề, thumbnail A/B, đọc số | Phòng Phát hành |
| 9 | [studio-da-ngon-ngu](.claude/skills/studio-da-ngon-ngu/SKILL.md) | lồng tiếng nhiều ngôn ngữ | Nội dung, Hậu kỳ, Phát hành |

### Kỹ năng viết truyện · `.claude/skills/lanh-*`

Bảy kỹ năng kể chuyện ngôi thứ hai mà phòng Nội dung gọi kèm: `lanh-topic-selection`, `lanh-script-architecture`, `lanh-vcl-writer`, `lanh-voice-dialogue`, `lanh-visual-script`, `lanh-packaging-adbreak`, `lanh-script-qa`.

### Kỹ năng khác · `ky-nang-khac/`

Tám bộ không nằm trong dây chuyền phim đất sét, để riêng cho khỏi lẫn: `rubberhose-deadpan-studio`, `cartoon-3d-longform`, `claude-animated-shorts-main`, `pixel-art-studio`, `storybook-illustrator`, `game-brainstorm`, `scope-check`, `estimate`. Muốn dùng bộ nào thì chép thư mục đó vào `.claude/skills/`.

## Bắt đầu dùng

1. Tải repo về và mở Claude Code ngay trong thư mục đó. Subagent và kỹ năng trong `.claude/` tự nạp.
2. Gõ `/studio-dieu-phoi` rồi nói đang muốn làm gì, ví dụ "bắt đầu tập mới từ ý tưởng này".
3. Muốn gọi thẳng một người: "dùng lan-kich-ban viết lại 30 giây đầu".

## Cấu trúc

```
.claude/agents/    9 subagent: vai trò, công cụ được dùng, luật cứng
.claude/skills/    11 kỹ năng của xưởng và 7 kỹ năng viết truyện
docs/              luồng làm việc và cách chia subagent
team/              sổ tay (PLAYBOOK) và bài học (LESSONS) của từng subagent
ky-nang-khac/      kỹ năng ngoài dây chuyền này
```

Repo chỉ chứa cách làm. Phim, nhân vật, mã Blender và chat nằm ở máy của xưởng, nên đường dẫn bắt đầu bằng `productions/`, `pipeline/`, `kho-asset/`, `kho-ky-nang/`, `research/`, `visual/`, `phat-hanh/`, `_dungphim/` trong tài liệu là của project gốc.
