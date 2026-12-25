# Viết kịch bản cho giọng đọc Orpheus

Team Content, 22/12/2026. Áp dụng cho **kịch bản viết từ nay** (tập 2 trở đi). **CEO góp ý 23/12:** giọng đọc bị cấn ở "said Theo". Tập 1 có bản đọc riêng `ep01/voiceover.md` (lời và shot của bản dựng giữ nguyên); tập 2 không có câu dẫn kiểu này (kiểm lại 23/12), bản đọc ở `ep02/voiceover.md`.

Bản đo là bản đang cài ở `_cong-cu/orpheus` (orpheus-3b-0.1-ft, Q8, chạy qua Ollama trên RTX 3060). Nhãn nguồn: **[đo]** đo trên máy này · **[tác giả]** tài liệu Orpheus · **[người dùng]** báo lỗi trên GitHub · **[đề xuất]** suy ra, chưa kiểm.

## Sáu luật

1. Mỗi lượt nói là **câu trọn**, tốt nhất 6–40 từ, tối đa 50.
2. **Không viết câu dẫn thoại** ("says Moxie", "you say") và không cắt ngang một câu bằng ranh giới shot. Giọng nhân vật tự nói; cần chỉ người nói thì thêm một câu người dẫn trọn vẹn trước lời.
3. Câu 1–2 từ chỉ dành cho **cú chốt**.
4. **Số viết bằng chữ.**
5. Nhịp muốn giữ thì đặt ở **cuối shot** với `+pause` **từ 1,5 trở lên**.
6. **Chưa đưa tag cảm xúc** vào file nguồn.

## Soát lời dẫn bằng Humanizer (từ tập 2)

Đọc file `C:\BobStudio2.0\kho-ky-nang\repo\humanizer\skills\humanizer\SKILL.md`, không cài, không chạy lệnh. Chỉ soát **câu người dẫn (N)**.

- **Không áp** lên lời nhân vật (câu cụt, biệt ngữ là cố ý) và không sửa lời tập 1 đang thu.
- Cần tìm: "không phải X mà là Y" khi chẳng ai nói X (mục 1); câu chốt chỉ lặp lại ý vừa kể (2); câu nghe sâu sắc mà rỗng (3); cãi với người không có mặt (5); bộ ba cho đủ (6); từ sáo kiểu AI (12).
- Giữ: nhịp ngắn, cú chốt deadpan và câu lặp có chủ ý. Đó là giọng của series; chính Humanizer cũng dặn giữ nhịp của người viết.

## Orpheus làm được gì

| Việc | Có không |
|---|---|
| 8 giọng tiếng Anh: tara, leah, jess, leo, dan, mia, zac, zoe | Có [tác giả] |
| 8 tag: `<laugh> <chuckle> <sigh> <cough> <sniffle> <groan> <yawn> <gasp>` | Có [tác giả], chưa kiểm bằng tai |
| Chỉnh ngắt nghỉ, tốc độ, nhấn mạnh, cách phát âm | Không thấy tài liệu nào [tác giả] |
| Giọng trẻ con | Không thấy tài liệu nào; hiện phải nâng cao độ giọng người lớn |

## Cách viết

Các phép đo độ dài, ngắt nghỉ và tag làm trên giọng **leo và tara**, không phải giọng người kể đang dùng (zac).

### 1. Độ dài một lượt nói
- **[đo]** Đoạn càng dài càng dễ đọc dồn: tara từ 160–165 từ/phút (43–70 từ) lên 195–224 (109–164 từ). leo đã nhanh sẵn, 192–230.
- **[đề xuất]** Mức tối đa 50 từ là khoảng an toàn, bằng đoạn dài nhất của tập 1.
- **[đo]** Đoạn 164 từ bằng giọng tara bị cụt: công cụ hiện tại dừng ở khoảng 44 giây.
- **[đo, độ tin thấp]** Theo bộ nghe lại của Visual, đoạn 1–5 từ bị nghi thiếu 13% số chữ, đoạn từ 6 từ trở lên 2,4%. Chưa rõ lỗi do giọng đọc hay do bộ nghe lại.
- **[đo]** Tập 1 bị chia thành 459 đoạn đọc, trong đó 269 đoạn chỉ 1–5 từ.

### 2. Không cắt câu
Mỗi lần đổi người nói là một lần đọc riêng. "says Moxie" thành một đoạn tí hon của người kể, dù đặt giữa hay cuối câu thoại.

```
Tránh:  "Two extra rolls, please," says Moxie, "and you look great."
Nên:    Moxie leans over the counter. "Two extra rolls, please, and you look great."
```

- Bỏ câu dẫn thì phải ghi rõ ai nói trong file nguồn (`Vai: câu đọc`, như `ep01/source/voiceover.txt`), vì không còn chữ nào trong lời đọc cho biết người nói.
- Một câu nằm gọn trong một shot.

### 3. Câu rất ngắn
Vẫn đọc ra tiếng **[đo]**, nhưng ít ngữ cảnh. Giữ cho cú chốt của giọng deadpan, đừng dùng để chuyển ý.

```
Tránh (làm câu đệm):  "Green," you say. "Borrow."
Nên:                  You point at her number. "Green means you can borrow."
```

### 4. Số, giờ, mã
```
Nên:    plus two thousand one hundred and six · two thirty-one · Seven-B
Tránh:  +2,106 · 2:31 · 7B
```
**[đo, độ tin thấp]** Với số bốn tỉ, bộ nhận dạng nghe ra "four billion… six million" ở 2/3 lần đọc bản viết chữ và 0/3 lần đọc bản chữ số. Nghe file 3 để so.

### 5. Ngắt nhịp và nhấn mạnh
- **[đo]** Giọng đọc tự ngắt: phẩy 0–0,4 giây; chấm, ba chấm, gạch ngang, xuống đoạn khoảng 0,3–0,55 giây.
- Bản trộn hiện tại của Visual **rút mọi khoảng lặng trong một đoạn còn 0,13 giây** (`chon.py`), và giữa hai đoạn trong cùng shot tối đa 0,4 giây (`tron.py`). Dấu câu vì thế không giữ được nhịp.
- `+pause` chỉ cộng lặng vào **cuối shot**. Lần cắt tập 1 giữ các nhịp từ 1,5 giây, còn nhịp 1 giây bị rút còn khoảng 0,8.
- Muốn lặng trước câu chốt thì để câu chốt sang shot sau.
- Không viết HOA để nhấn **[đề xuất]**: câu có chữ HOA đọc dài hơn, chưa rõ là nhấn hay đọc sai.

### 6. Tag cảm xúc
- **[đo]** Chèn tag thì đoạn thường dài thêm (`<yawn>` thêm tới 4,7 giây). Chưa biết có đúng tiếng cần hay không.
- **[đo]** Script đọc hiện tại của Visual xoá ký tự `>` (`doc_tap.py`, `doc_loi.py`), nên tag trong kịch bản sẽ bị hỏng.
- **[người dùng]** Có báo cáo tag không ổn định ở bản huấn luyện thêm.
- Trước mắt viết cảm xúc bằng lời: `Theo sighs.`

## Giọng theo vai
Theo `_cong-cu/orpheus/vai.json` của Visual, bản 18:37 ngày 22/12:

| Giọng | Vai | Nhịp đích (từ/phút) | Hệ quả khi viết |
|---|---|---|---|
| zac | Người kể | 205 | |
| leo | You, Theo, Kevin (chỉ khác cao độ) | 205–215 | You và Theo đối đáp phải có tên hoặc lượt thật rõ |
| dan | Dad, Bogdan | 180–185 | Tránh để hai vai nói liền nhau |
| jess | Mom, Pennywhistle, Oduya | 195–200 | Như trên |
| mia | Moxie, Carol | 205–215 | Như trên |

tara, leah, zoe chưa dùng. **[đo]** tara đọc nhỏ và hay chừa 0,5–1 giây lặng ở đầu đoạn.

## Tốc độ và thời lượng

| Giọng | leo | mia | zac | jess | dan | zoe | tara | leah |
|---|---|---|---|---|---|---|---|---|
| Từ/phút, đoạn 38 từ, 2 lần đọc, đã trừ lặng đầu cuối **[đo]** | 168–178 | 161–164 | 154–162 | 152–161 | 142–146 | 117–141 | 126–144 | 125–139 |

- **[đo]** Ở nhịp tự nhiên, lời thoại thật của tập 1 khoảng **170 từ/phút** (160/459 đoạn đầu, đã cắt lặng).
- Bản trộn của Visual **đẩy nhịp lên 180–215** theo vai, mỗi đoạn tối đa ×1,22, và thêm nếu tràn shot.
- **Tập 1:** 2.836 từ, sau khi cắt lặng còn **17:49** (trước đó ước 21:21). Công thức `build.py` vẫn tính 145; độ dài thật lấy từ bảng cắt.
- Với tập chưa có bảng cắt, `build.py` sẽ báo dài hơn thực tế: kịch bản 3.200 từ hiện khoảng **24 phút**. Đừng cắt bớt từ theo con số đó. Riêng `ep02/source/build.py` tính ở 177 từ/phút (nhịp đọc thật của tập 1) nên con số sát hơn.
- **[đề xuất]** Muốn tập sau dài khoảng 20 phút như bible thì cần khoảng **3.200 từ** (suy từ tỉ lệ tập 1). Giữ 2.850 từ thì được khoảng 18 phút. **CEO chốt 23/12: giữ 20 phút như bible, tập 2 viết khoảng 3.200 từ.**

## Chưa kiểm được
- Em không nghe được. Chất giọng, tag, cách đọc tên riêng và số cần người nghe.
- Bộ nhận dạng giọng nói có sẵn của Windows quá yếu để xác nhận từng chữ.
- Mỗi phép đo chỉ 1–3 lần đọc; đổi seed thì kết quả đổi.

## File nghe thử (`nghe-thu-orpheus/`)
| File | Nội dung, theo thứ tự |
|---|---|
| `1-tam-giong.wav` | cùng một đoạn: leo 0:00 · dan 0:15 · zac 0:32 · tara 0:48 · leah 1:06 · jess 1:26 · mia 1:43 · zoe 1:58 |
| `2-tag-cam-xuc.wav` | leo từ 0:00, tara từ 0:47; mỗi giọng: không tag, laugh, chuckle, sigh, cough, sniffle, groan, yawn, gasp |
| `3-so.wav` | từng cặp chữ số rồi chữ: +2,106 · −4,146 · 2:31 · 4,206,000,000 · 7B |
| `4-ngan-va-dai.wav` | câu ngắn leo rồi tara; đoạn 43 từ (0:15), đoạn 164 từ (0:28) |
| `5-ten-rieng-va-you-theo.wav` | đoạn Visual đọc theo cách chọn giọng cũ (dan cho You và Theo, nay đã đổi): tên riêng và số (0:00–0:43), rồi You và Theo đối đáp (từ 0:43) |

## Giấy phép
Trọng số ghi Apache-2.0 nhưng xây trên Llama 3.2, nên điều khoản thương mại chưa hẳn rõ. **[đề xuất]** Mô tả video ghi giọng AI và "Built with Llama".

Nguồn: https://github.com/canopyai/Orpheus-TTS
