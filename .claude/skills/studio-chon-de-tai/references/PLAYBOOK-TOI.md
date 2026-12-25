# PLAYBOOK-TOI: cách làm rút ra từ kênh TOI-Histoire

**Bàn tổng hợp:** Vy "Insight", Hà "Kể Chuyện", Nam "Khung Hình", Linh "CTR", Khoa "Beat". **Ngày:** 18/12/2026.
**Nguồn:** `analysis/insight_data_visual.md`, `analysis/insight_story_comments.md`. Số liệu khoa học cho ý tưởng mới: `analysis/ideas_science.py`.
**Dùng cho:** n0 sl33p (@alienn0sl33p): video what-if khoa học tiếng Anh, 15 phút, giọng marius, làn voxel (chính) và claymation (pilot).

> **Đọc trước khi áp dụng.**
> - Mẫu chỉ có **n = 28 video của 1 kênh trong 27 ngày**, và **không có CTR, retention hay nguồn traffic**.
> - Ba yếu tố bị **cộng tuyến**: lồng tiếng (ρ +0,84 với views/ngày), ngày đăng (ρ +0,78) và việc đổi chủ đề từ crush sang siêu năng lực. Không tách được tác động của từng yếu tố.
> - Phản ví dụ: cặp **J_uHAtkh_FI** (không lồng tiếng, 87,7K/ngày) và **UP6TDf3UgpE** (có 11 track, 65,8K/ngày).
> - Ký hiệu: **[DỮ KIỆN]** là số đọc thẳng từ dữ liệu, **[SUY LUẬN]** là diễn giải hoặc giả thuyết.
> - Mọi quy tắc dưới đây là **giả thuyết để thử trên kênh mình**. Chưa có quy tắc nào là luật.

---

## 0. Năm điều cốt lõi (cả đội)
1. **Tiền đề = năng lực + LUẬT CÓ SỐ** (núm vặn, thang đo, giới hạn, hạn chót).
   - [SUY LUẬN, mã hóa tay] Video top đều có tiền đề "năng lực + con số cụ thể".
   - [DỮ KIỆN] Chỉ tính video không lồng tiếng, median của nhóm siêu năng lực, kẻ yếu lật kèo và thử thách cơ thể vẫn hơn nhóm crush 1,6–5 lần.
     - Nhưng ba median này chỉ dựa trên n = 3, 3 và 1 video. Đây là tín hiệu, không phải kết luận.
2. **Cái giá quan hệ** là động cơ cảm xúc.
   - [DỮ KIỆN] Có mặt ở 5/5 video top, rơi vào 43–78% thời lượng (median 56%).
   - Mình **đưa nó lên 15 giây đầu**.
3. **Anh hùng bị hiểu lầm nhưng tốt bụng.**
   - [DỮ KIỆN] Père violent có like/1K cao nhất top 5 (6,3) và chiếm 4/9 bình luận xúc động thật.
4. **Người xem buộc phải chọn phe.**
   - [DỮ KIỆN] TOI để nhân vật tự chọn và khép truyện gọn. Chỉ ~3 bình luận trả lời kiểu "bạn sẽ làm gì".
   - Đây là khoảng trống lớn nhất để mình khác họ.
5. **Hình ảnh không cần chữ** (hai con số đối chiếu, người chứng kiến hoảng hốt), để sẵn sàng cho lồng tiếng.
   - [SUY LUẬN] Lồng tiếng có thể là đòn bẩy phân phối lớn nhất, nhưng chưa được chứng minh.

---

## 1. Phòng Nghiên cứu (Tuấn, Vy)
- **Bộ lọc tiền đề ở G1.** Tiền đề phải qua đủ 4 câu hỏi, trước khi chấm 9 tiêu chí:
  1. Có **một con số** người xem hiểu trong 1 giây không? (dB, giây, mm, kg, %)
  2. Có **min/max, khoá và hạn chót** không?
  3. Con số có **leo thang** được qua 4–5 nấc không?
  4. Có một **luật thứ hai** đủ để "cắn lại" ở ~70% không?
- **Mỗi con số trên màn hình phải có công thức và giả định**, và phải chạy lại được bằng script.
  - Ví dụ: `analysis/ideas_science.py`.
  - Số nào chỉ đúng trong giả định (âm học tuyến tính, Trái Đất có mật độ đều) thì nói giả định đó ngay trong video.
- **Ghi lại đề xuất ý tưởng từ bình luận.**
  - [DỮ KIỆN] 17 bình luận ở TOI đề xuất ý tưởng mới.
  - Khi kênh mình có bình luận, Vy gom đề xuất mỗi tuần vào slate.
- **Đo đúng thứ TOI không cho mình đo.** Với mỗi video, Trang chuyển cho Vy:
  - CTR, xem qua 30 giây, AVD;
  - retention tại beat cái giá (0:15) và tại cao trào;
  - tỉ lệ bình luận chọn phe A/B.
- **Không suy diễn "lồng tiếng = ×38".**
  - [DỮ KIỆN] Con số này lẫn thời kỳ, đà kênh sau cú hit và việc đổi chủ đề.
  - [DỮ KIỆN] Không biết track lồng tiếng được thêm vào lúc nào, nên có thể nhân quả ngược.

## 2. Biên kịch (Hà, Nam)

### 2.1 Beat sheet cho tập 15:00 tiếng Anh
Tổng ~2.175 từ ở **~145 wpm. Đây là ƯỚC LƯỢNG**: My đo lại trên bản thu marius đầu tiên rồi chỉnh bảng.
- [DỮ KIỆN] TOI đọc ~220 từ/phút. Mình có ít chữ hơn khoảng 1/3, nên làm **ít khoảnh khắc hơn nhưng mỗi khoảnh khắc lớn hơn**.
- **Không** bê nhịp "37 giây một sự kiện" của họ.

| Mốc | % | Từ (~145 wpm) | Beat của mình | Gốc TOI |
|---|---|---|---|---|
| 0:00–0:15 | 0–2 | ~36 | **Câu 1 = tiêu đề.** Câu 2: đang dùng sức mạnh, có con số. **Câu 3: cái giá**, nói thẳng | Top 5: câu 1 nhắc tiêu đề 5/5 [DỮ KIỆN]. Cái giá ở 15 giây đầu là **điểm khác của mình** |
| 0:15–1:00 | 2–7 | ~109 | **Luật**: số min/max, khoá, hạn chót. Gắn vào **đồ vật đọc ra số** (máy đo, cân, thước, nhiệt kế), không dùng đồng hồ đeo tay hay giày | Top 5 nêu luật ở median ~61 giây [DỮ KIỆN] |
| 1:00–2:40 | 7–18 | ~242 | Khoảnh khắc #1 (đáng timestamp). Leo thang ở quy mô nhà và trường. **Người biết bí mật** xuất hiện | Chuỗi tiểu cảnh khoe sức mạnh [DỮ KIỆN] |
| ~2:40 | 18 | — | **Neo quan hệ**: một lời hứa với người thân hoặc người nhỏ hơn | Vitesse 2:46, Langues 2:50, Père 2:47 [DỮ KIỆN] |
| 2:40–6:00 | 18–40 | ~483 | Khoảnh khắc #2. Quy mô lên tầm thành phố, con số leo 3–4 nấc. Chèn đồ họa số (An) | Leo thang quy mô [DỮ KIỆN] |
| 6:00–8:24 | 40–56 | ~348 | Khoảnh khắc #3: màn lớn giữa phim, hoặc lộ một sự thật | ~40% [DỮ KIỆN] |
| **~8:24** | **56** | ~305 | **Cái giá quan hệ nổ ra**. Đây là trả món nợ đã hứa ở 0:15, không phải lần đầu nhắc đến | Median 56% [DỮ KIỆN] |
| ~10:30 | 70 | ~266 | **Luật cắn lại** (khoá, giới hạn hoặc luật thứ hai). **Hai lịch trùng nhau** | Vitesse 11:03, Sauts 11:05 [DỮ KIỆN] |
| 12:20–13:50 | 82–92 | ~218 | Khoảnh khắc #4, cao trào: **thu hoạch 2–3 chi tiết đã cài** | [DỮ KIỆN] |
| 13:50–14:30 | 92–97 | ~97 | Khoảnh khắc #5 nhỏ trong gia đình. Câu mở đầu quay lại với nghĩa mới | "Cái lớn để giải trí, cái nhỏ để khóc" [SUY LUẬN] |
| 14:30–15:00 | 97–100 | ~73 | **Câu hỏi chọn phe**: hai lựa chọn đều có lý, freeze-frame A/B. **Không** khép truyện thay người xem | **Điểm khác của mình** |

### 2.2 Luật viết
- **Leo thang:** phòng ngủ, rồi trường, thành phố, rồi kỷ lục. Sau đó quay về **một khoảnh khắc nhỏ trong gia đình**. [DỮ KIỆN]
- **Người biết bí mật phải là đòn bẩy, không chỉ là trợ thủ:** họ có thể lộ ra, bị đổ lỗi, hoặc chính họ là người chịu rủi ro.
  - [SUY LUẬN] Ở TOI, người biết chỉ là trợ thủ. Khoảng trống này dành cho mình.
- **Xung đột:** bố mẹ, anh chị em, bạn thân, thầy cô. **Không** dùng crush. [DỮ KIỆN] Bố mẹ có mặt ở 25/28 video, crush là nhóm yếu nhất.
- **Kho nhân vật riêng của n0 sl33p:** tên generic do Hà đặt (không dùng Léa, Lucas, Zoé… của TOI). Mascot hoodie cam là "you".
- **Tối đa 3 câu tiếng Anh mỗi 12 giây.** Câu ngắn, kiểu điện ảnh, hợp giọng marius trầm. Không có nhân vật trẻ con kiểu hoạt hình.
- **Khoa học trong lời kể:** mỗi con số nói lên phải đi kèm một câu giả định ("assuming…").
- **Phần 2 chỉ đến tự nhiên.**
  - [DỮ KIỆN] Bình luận đòi phần 2 đến từ một phản diện chưa được xử lý (7/11 bình luận nói về Père violent).
  - Mình không câu "part 2". Câu hỏi chọn phe chính là móc giữ chân người xem.

## 3. Xưởng hình (Khoa, Khôi, Mây; Nam làm storyboard)
- **Đa dạng bối cảnh:** mục tiêu **≥ 7 bối cảnh trong 4:30 đầu**.
  - [DỮ KIỆN] 3 video top có 7–13 bối cảnh; 3 video bottom chỉ có 2–4.
  - [SUY LUẬN] Mẫu chỉ có 3 so với 3, và lẫn với chủ đề, vì truyện crush vốn là "bị kẹt trong một phòng".
  - Khôi xây **thư viện set voxel tái sử dụng**: phố, trường, bếp, xe buýt, công viên, bệnh viện, cánh đồng. [DỮ KIỆN] TOI cũng tái dùng set.
- **Độ dài shot:**
  - [DỮ KIỆN] TOI ≤ 10 giây. Đây là cận trên, vì storyboard lấy mẫu 10 giây một khung.
  - **Chuẩn của mình:** mục tiêu shot ≤ 10 giây; **luật cứng G3** là không đoạn nào > 12 giây thiếu beat hình.
- **Đồ họa số chèn phẳng** (An làm trong Remotion): máy đo, cân, nhiệt kế, thước dB, đồng hồ đếm ngược. Con số trên hình phải khớp đúng câu đang đọc.
  - [DỮ KIỆN] TOI có 4–5 chèn đồ họa trong 4,5 phút đầu ở video top.
- **Claymation** hợp truyện nhỏ, thân mật, quy mô mặt bàn.
  - Chỉ mở làn khi pilot đạt ngày 24/12. Ý tưởng nào gán claymation cũng phải có phương án voxel dự phòng.
  - Mục tiêu 5–7 set mini, bù bằng chèn đồ họa.
- **Thumbnail không được hứa nhiều hơn video:** still lấy từ chính cảnh render (Khôi), không vẽ lại kiểu khác.
  - [DỮ KIỆN] Thumbnail của TOI bóng bẩy hơn hẳn video.
- **Không** dùng lại thiết kế nhân vật đầu tròn và hoodie xanh, đạo cụ (đồng hồ núm vặn, giày có màn hình, vòng đếm) hay template đồ họa của TOI.

## 4. Hậu kỳ & Âm thanh (My, Đức, An, Ngọc)
- **Giọng:** chỉ dùng Pocket TTS "marius" của mình. **Không** nhân bản hoặc nhại giọng creator có thật.
  - [DỮ KIỆN] 234 bình luận ở TOI nói giọng "giống Shado".
- **Đo wpm thật** trên bản thu đầu tiên (My) rồi cập nhật bảng ở mục 2.1. Từ đó trở đi, onset đo thật là nguồn duy nhất cho storyboard.
- **Nhạc:** đặt 1–8 điểm nhấn nhạc vào beat cảm xúc (0:15 cái giá, 8:24, cao trào). [DỮ KIỆN] TOI có 1–8 tag [musique].
- **Bản sẵn sàng cho lồng tiếng.**
  - Chữ trên hình **ưu tiên số và ký hiệu** (dB, s, mm, kg). Hạn chế câu tiếng Anh nằm trong hình.
  - Caption cứng là biến số cần thử: một bản có caption tiếng Anh cứng, một bản chỉ có SRT. Lý do là caption cứng tiếng Anh có thể làm khó người xem bản lồng tiếng. [SUY LUẬN]
- **Ngọc ở G4:** mọi con số trên hình khớp với `ideas_science.py`; câu giả định có mặt; mô tả có credit Kyutai và khai báo AI.

## 5. Phát hành & Số liệu (Linh, Phong, Trang)

### 5.1 Template thumbnail (Linh, still từ Khôi)
- **Hai con số đối chiếu** đặt cạnh nhau, ví dụ "60 s | 6 s", "0 mm | 50 mm".
  - [DỮ KIỆN] Top 1 và top 2 dùng chung template này. #10 cũng vậy.
  - [DỮ KIỆN] Nhưng #16 dùng cùng kiểu mà vẫn yếu, nên đây là giả thuyết.
- **Mascot hoodie cam bình thản; người chứng kiến hoảng hốt.** Cảm xúc nằm ở người chứng kiến.
  - [DỮ KIỆN] 6/7 ở top so với 1/7 ở bottom, vẫn lẫn yếu tố thời kỳ.
  - [DỮ KIỆN] Khi chỉ xét video không lồng tiếng, chênh lệch co lại còn 20,5K so với 15,4K/ngày.
- **Bối cảnh công cộng, rộng, dễ nhận ra:** phố, sân trường, cánh đồng, bệnh viện. [DỮ KIỆN] 5/7 ở top so với 1/7 ở bottom.
- **Chữ ≤ 4 từ**, phần lớn là số. Mỗi ảnh chỉ một cảm xúc.
  - [DỮ KIỆN] Số chữ gần như không liên quan đến views/ngày (ρ −0,04).
- **Không gợi dục, không chuyện vệ sinh, không logo hay nhân vật của bên thứ ba.** [DỮ KIỆN] Nhóm ảnh như vậy đứng cuối bảng và bị chê "douteuse".
- Mascot có mặt ở mọi thumbnail để tạo nhận diện. [DỮ KIỆN] TOI có mặt ở 27/28 ảnh.

### 5.2 Tiêu đề
- Tiếng Anh, dạng "What If…? + cái giá", hoặc Why/How. Tiêu đề chứa **cả năng lực lẫn cái giá**, ưu tiên có một con số.
- Câu đầu tiên của video đọc lại đúng tiêu đề. [DỮ KIỆN] Top 5 làm 5/5.

### 5.3 Bình luận ghim (Phong đăng, Linh viết)
- **Thay câu "các bạn thích không?" bằng câu hỏi chọn phe**, theo dạng: "Team A: …  /  Team B: … Which side are you on?"
  - [DỮ KIỆN] Ghim kiểu "đề xuất ý tưởng" của TOI được 176 like.
- Dòng 2 của ghim: "Next what-if? Suggest one below", để gom ý tưởng cho Vy.
- Thả tim có chọn lọc cho bình luận chọn phe từ cả hai phía. [DỮ KIỆN] TOI thả tim 98 bình luận trên 25 video.
- Khi bật lồng tiếng, thêm một dòng cảm ơn ngắn bằng 2–3 ngôn ngữ. [DỮ KIỆN] TOI ghim lời cảm ơn song ngữ, được 178 và 156 like.

### 5.4 Mô tả
- 2 dòng đầu: câu hỏi tiêu đề và câu hỏi chọn phe.
- Chapters có timestamp cho 3–5 khoảnh khắc.
- Mục **"The science (and our assumptions)"**: mỗi con số kèm công thức rút gọn và nguồn.
- 3 video liên quan.
- Câu gợi ý tập tiếp lấy từ bình luận. [DỮ KIỆN] TOI luôn có danh sách "video khác" và câu gợi ý tập tiếp.
- **Bắt buộc:**
  - credit "Voice: Pocket TTS by Kyutai (CC-BY-4.0)";
  - khai báo nội dung AI trong Studio (Phong);
  - **không** nhồi tag tên kênh khác (TOI có tag "MrCoolBoy": vi phạm chính sách metadata).

### 5.5 Thí nghiệm lồng tiếng đa ngữ (Trang chủ trì)
- **Bước 0 (chưa kiểm chứng):** Trang mở YouTube Studio, kiểm tra kênh mình **có tính năng auto-dubbing không**:
  - xem mục Languages của từng video;
  - ghi lại các ngôn ngữ được hỗ trợ và giới hạn.
  - Chưa có dữ kiện này thì chưa lên kế hoạch.
- **Thiết kế A/B:**
  - Hai video cùng làn, cùng tuần, độ dài tương đương. Một video bật dubbing ngay khi public, một video không bật.
  - Đổi vai ở cặp kế tiếp để tránh lệch do chủ đề.
- **Thước đo:**
  - views/ngày ở 48 giờ và 7 ngày;
  - tỉ lệ views theo quốc gia/ngôn ngữ âm thanh (nếu Analytics có);
  - CTR và AVD theo ngôn ngữ.
- **Diễn giải:** với n = 2–4 video thì chỉ là tín hiệu, không phải kết luận. Ghi rõ nếu có cú hit hoặc thay đổi khác cùng tuần.
- **Hoặc**, nếu chỉ bật được sau khi đăng: so views/ngày 72 giờ trước và 72 giờ sau khi bật. Đây là thiết kế chuỗi thời gian ngắt quãng, yếu hơn A/B.
- **Lưu ý:**
  - Pocket TTS marius chỉ dùng cho bản tiếng Anh. Lồng tiếng đa ngữ phụ thuộc hoàn toàn vào tính năng của YouTube.
  - Mọi thay đổi trong Studio đều hỏi anh trước.

### 5.6 Nhịp đăng
- [DỮ KIỆN] TOI đăng 1,04 video/ngày, chủ yếu 16h giờ Paris. Chưa có bằng chứng khung giờ tạo khác biệt.
- Mình giữ **một khung giờ cố định** theo lịch tháng 12. Trang thử khung giờ sau khi có ≥ 4 video.

---

## 6. Điều mình CỐ Ý làm khác TOI
| TOI | n0 sl33p |
|---|---|
| Cái giá lộ ra ở 43–78% (median 56%) [DỮ KIỆN] | **Nói cái giá trong 15 giây đầu**, rồi trả nợ ở ~56% |
| Nhân vật tự chọn đúng, truyện khép gọn [DỮ KIỆN] | **Kết bằng câu hỏi chọn phe**: hai lựa chọn đều có lý, freeze-frame A/B, ghim câu hỏi đó |
| Người biết bí mật chỉ là trợ thủ [SUY LUẬN] | Người biết là đòn bẩy, hoặc là người chịu rủi ro |
| Luật có số nhưng (theo những gì mình đọc được) không giải thích khoa học [SUY LUẬN] | Mỗi con số có công thức, giả định nói to trong video, nguồn trong mô tả |
| Giọng đọc tiếng Pháp nhanh ~220 wpm, có người nói giống creator khác [DỮ KIỆN] | Giọng marius tiếng Anh ~145 wpm (ước lượng); ít khoảnh khắc hơn, mỗi khoảnh khắc lớn hơn |
| Thumbnail bóng bẩy khác video [DỮ KIỆN] | Thumbnail là still render từ chính cảnh |

## 7. KHÔNG làm
- **Không** dựng tình huống tình cảm hay gần gũi với nhân vật vị thành niên: crush học sinh, ngủ chung lều, còng tay, áo ngực, tè dầm, "1 nam giữa 1.200 nữ". Không thumbnail gợi dục, không chuyện vệ sinh.
- **Không** dùng IP của bên thứ ba: nhân vật anime, logo (Apple, Bitcoin, Minecraft), cầu thủ hay người thật, nhân vật Disney. Chỉ dùng IP generic.
- **Không** dùng giọng bắt chước một creator có thật, cũng không nhân bản giọng.
- **Không** sao chép truyện, câu chữ, đạo cụ (đồng hồ núm vặn, giày màn hình, vòng tay đếm, hai cây dù, sổ 32 điều luật), thiết kế nhân vật (đầu tròn trắng, hoodie xanh), kho tên nhân vật, template thumbnail hay đồ họa của TOI. Chỉ học **cơ chế**.
- **Không** nhồi tag tên kênh khác. Không lời khuyên đầu tư.
- **Không** làm lại bất kỳ tiền đề nào trong 28 video của TOI (16 tiền đề nêu trong brief chỉ là ví dụ), và không trùng 5 tiền đề trong slate cùng 4 video what-if đã có của kênh (Zombie, Moon 1% Closer, Dad Never Slept, Stopped Time).
- Bạo lực gia đình hay thảm hoạ: chỉ cho thấy hậu quả, không diễn cảnh tàn bạo; ghi số đường dây hỗ trợ nếu liên quan. Ngọc soát ở G2.

## 8. Việc ngay (gắn tên)
| Ai | Việc | Hạn |
|---|---|---|
| Trang | Kiểm auto-dubbing trong Studio (chỉ đọc), báo kết quả | trước V1 public |
| My | Đo wpm marius trên 60 giây thử, cập nhật mục 2.1 | khi cài xong Pocket TTS |
| Hà | Áp beat sheet 2.1 vào script V1: cái giá ở 0:15, câu hỏi chọn phe ở 14:30 | script V1 |
| Khôi | Danh sách set voxel tái sử dụng (≥ 7) cho V1–V2 | 21/12 |
| Linh | Template thumbnail hai con số cho V1 (3 bản A/B/C) | cùng storyboard V1 |
| Vy | Chấm G1 cho IDEAS-10 sau khi Tuấn kiểm nguồn số | sau họp 31/12 |
