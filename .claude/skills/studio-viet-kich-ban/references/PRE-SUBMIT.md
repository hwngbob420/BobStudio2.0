# PRE-SUBMIT: tự thẩm định kịch bản TRƯỚC khi giao Vy

> Lập 19/12/2026 theo chỉ thị CEO: "Lan sau nhiều lần được sửa cũng phải tự upgrade để sau tối ưu, không phải sửa nhiều nữa." Rút từ LESSONS.md và các review của Vy cho Clone (v2 6,5 · v3 7,6 · v4 8,3 · v5 8,6, CEO bác v5 vì hook không phải tình huống; v6 8,3: lọt đúng các lỗi TẦNG Ý NGHĨA mà bộ máy chưa bắt, nên 19/12 thêm mục 21 đến 27 và mục 12 đến 19 của máy). Đây là cổng BẮT BUỘC: không có `tu-qa-<vN>.md` ghi đủ các mục dưới đây thì không giao Vy. File này không phải điểm số; Vy chấm lạnh, tôi không tự ghi điểm headline.

## A. Lỗi lặp lại qua v2 đến v6 (mỗi lỗi: nó là gì, vì sao tôi không tự thấy, bộ lọc nào bắt)

| # | Lỗi lặp lại | Xuất hiện | Vì sao tự mình không thấy | Bộ lọc |
|---|---|---|---|---|
| 1 | **Hook không phải tình huống**: v2 là khoảnh khắc giữa phim; v3 đến v5 là một câu thoại/đề nghị ("You can be my cousin") thay vì một hình ảnh đang xảy ra. CEO: "phần mở đầu nó phải là 1 tình huống" | v2, v5 | Cú lật của phim (một lời đề nghị) nghe đã hay nên tưởng là hook | E1 (mẫu hook), `presubmit` mục 1 (`forbid_in_hook`, `must_have_regex`) |
| 2 | **Câu mở sáo của mọi kênh what-if** ("What if you had a clone?") tốn 5 giây đầu | v2 | Tưởng "nhắc tiêu đề" là việc bắt buộc | mục 1 (`forbid_openers`) |
| 3 | **Bài giảng sớm**: luật đọc liền, cừu, xương dẫn âm, Loftus, Fraga; hai bài "để bạn biết" liền nhau | v2, v3, v4 | Khoa học là phần mình tự hào | mục 2 (`max_science_words` 45; tối đa 3 đoạn) |
| 4 | **Aphorism / câu "người lớn tổng kết"** cuối cảnh; mẫu "not X, it's Y", "less A than B", "the X of someone who", "mutually assured...". Mình đếm 4, Vy đếm ≥8 | v2, v3, v4 | Cùng một mô hình thì cùng điểm mù: Vy và mình đều thích aphorism | mục 2 (cấm tuyệt đối + liệt kê ứng viên) |
| 5 | **Slang sai chỗ**: slang trong miệng người kể (người lớn nhái teen); "lowkey" (1/5.492 comment), "left on read" (0) | v2, v3 | Cảm giác, không phải đo | mục 3 (tách lời kể / lời nhân vật; số lần lóng) |
| 6 | **Lỗ luật khi sửa**: vá một lỗ làm thủng chỗ khác ("cousin" sau hạn; "two forever" cắn lời đề nghị; Mẹ thức 3:00 hay 5:00; lỗ Thứ Tư tối; v7: threat without consequence, lời doạ mà luật không cho hệ quả) | v2, v3, v5, v7 | Công cụ cũ chỉ kiểm cái mình đã nghĩ tới | mục 4 + 6 + 7 và các câu hỏi ở mục D |
| 7 | **Thứ không nằm trong VO thì người xem không có**: "Mom works nights" chỉ ở bảng; luật cousin chỉ ở bảng; T5 chỉ ở thẻ | v4 | Mình đọc bảng của chính mình | mục 5 (`in_vo`): mọi luật/lý do phải có regex trong VO |
| 8 | **Câu mẫu của reviewer sai lịch**: mẫu "asleep when you're awake" trái bảng Mẹ (Vy v4); dán nguyên vào là lỗi mới | v4 | Tin câu mẫu của người chấm | Luật F2 dưới đây: không dán câu mẫu nào chưa qua bảng liên tục |
| 9 | **Không đo lại sau mỗi lần sửa**: hook 45,9 s (v3) lên 49,7 s (v4) vì thêm câu mà không cắt chỗ khác; tổng từ tăng khi nói "đã cắt" | v3, v4, v5 | Cảm giác "đã cắt" thay cho đo | mục 1; luật F1 (mỗi lời thêm phải đi kèm lời cắt) |
| 10 | **Đếm từ lệch cách Vy**: mình 103 từ, Vy 107; mình 2.037, Vy 2.088 (regex của mình đếm ít ~2,5%) | v5 | Công cụ tự chế | mục 1 đếm CẢ HAI; hạn mức tính theo cách Vy (tách khoảng trắng) |
| 11 | **Câu ngắn của người kể kẹp cạnh thoại** ("Thirty-five hours left.") đọc thành lời nhân vật | v5 | Đọc bằng mắt thì thấy rõ, TTS thì không | mục 10 |
| 12 | **Callback hỏng khi sửa một phía**: "You told me he said it's cool" so với "We cleared the air"; "the drawings" so với "my comic" | v3 | Sửa cảnh A mà quên cảnh B | mục 8 (`callbacks`), và `You told me/you said` liệt kê |
| 13 | **Khoảng trống đồng hồ**: 7,5 phút (v4) không nhắc deadline | v4 | Nhắc ở mở đầu tưởng đủ | mục 4 (khoảng giữa hai lần nhắc) |
| 14 | **Ngôi hai bị phá**: cảnh "you" không thể thấy kể bằng người kể toàn tri | v2 | Tiện cho truyện | `Ai ở đó` trong bảng liên tục + câu hỏi D7 |
| 15 | **Tự chấm headline**: "~90%" khi đã bỏ nửa thang | v2 | Tự yêu bài mình | Luật F3: tu-qa không có điểm headline |
| 16 | **Động cơ sai trục** (v5): mất cái tên là một cuộc đua nửa giây mà clone thắng, người xem đọc thành "clone tham", không phải "bạn tự giao". CEO muốn PHỤ THUỘC | v5 | Cốt truyện mạnh theo ý mình | mục 9 (`ladder`): mỗi nấc phải có dòng VO nơi "you" TỰ CHỌN |
| 17 | **Hook nêu vật, không nêu động cơ; thiếu beat "ban đầu quá tiện"**: kiểm regex chỉ bắt chữ `dishes` nên qua, trong khi CEO muốn "không muốn rửa bát"; và chuỗi tiện -> phụ thuộc chỉ có "It's great." (tự bắt khi soát bằng cố vấn, v6) | v6 nháp | Kiểm máy đúng chữ, sai yêu cầu | mục 1 (`must_have_regex` phải chứa động từ động cơ), mục 5 + `order` (hưởng thụ trước nấc 3) |
| 18 | **Vá một lỗ mở lỗ mới ở giờ người gác cổng thức**: Thứ Tư "you" đi vòng ngoài, Kit trong tủ; Mẹ thức 17:00 đến 19:30 mà không ai về nhà: Kit đâu? | v6 nháp | Chỉ nhìn bảng "Mẹ thấy 0" = ổn | mục D6; mỗi khoảng người gác cổng thức phải có câu VO nói ai ở đâu (`in_vo`) |
| 19 | **Ghi "chưa áp dụng" cho một sửa đã biết trong tu-qa**: liệt kê dòng yếu mà không sửa là đúng mẫu lỗi CEO muốn dừng | v6 nháp | Tưởng ghi trung thực là đủ | mục E: dòng yếu nào sửa được rẻ thì SỬA; dòng nào giữ phải có một câu lý do |
| 20 | **Số liệu ở nhiều tệp lệch nhau** (factcheck, tu-qa, báo cáo) sau lần sửa cuối | v6 nháp | Sửa script xong quên chép lại số | luật F9 |
| 21 | **Bookend không khép**: bảng tự khai "quay lại ĐÚNG khung hình của S01" nhưng ở cùng mốc 7:35 hook "you" ở sàn ga ra, S07 "you" đang bước vào bếp | v6 | Mình đọc khai báo của chính mình (cột bối cảnh), không so hai khung | mục 12 (`bookend`): dòng bảng cùng giờ, "you" cùng chỗ; giờ hook nhắc lại ở cảnh quay lại; khung hook lặp ở N từ cuối |
| 22 | **Token lặp >= 3 lần mà không bao giờ được giải thích** ("The August thing" nhắc 4 lần, người xem không biết nó là gì) | v6 | Mình biết nó là gì nên không thấy thiếu | mục 13: chữ hoa giữa câu >= 3 lần phải có `definitions` (regex xuất hiện trước lần nhắc thứ 3), `known_tokens` hoặc `intentional_mystery` |
| 23 | **Lập luận của nhân vật mâu thuẫn luật khoá**: Kit từ chối Return vì "without August" trong khi T1 cho cả hai nhớ y hệt và Kit đã xin lỗi Dan xong | v6 | Lý do "nghe có lý" ở cảnh đó, nhưng chưa đối chiếu T1 đến T5 | mục 14: mọi lời từ chối/doạ phải được khai trong `arguments` kèm luật nó dựa vào; `rule_conflicts` cấm mệnh đề trái luật; câu chưa khai bị liệt kê |
| 24 | **Giả định chưa cắm**: nhân vật hành động theo thói quen chưa từng được nói ra ("Mẹ hỏi mỗi đứa một câu" xuất hiện lần đầu ở S07 như lời doạ) | v6 | Mình biết Mẹ là người như vậy | mục 15: `habits` (cảnh cắm trước cảnh dùng, câu cắm <= 12 từ) và liệt kê câu có tín hiệu thói quen chưa khai |
| 25 | **Cảnh dài như khối (S02 305, S04 297, S07 302 từ) và 11/11 cảnh mở bằng "thứ + giờ"** | v6 | Mỗi cảnh đều "có việc làm" nên không thấy dài; giờ là phản xạ an toàn | mục 16: trần từ mỗi cảnh (mặc định 250) và trần số cảnh mở bằng mốc thứ/giờ (mặc định 5); cảnh dài mà có điểm gãy tự nhiên (đổi ngày/chỗ) thì TÁCH cảnh (Clone v7 tách S04 và S07) |
| 26 | **Biến thể mẫu AI mới lọt vì danh sách cấm chỉ chứa mẫu đã gặp**: "It doesn't mean anything. It will.", "Nobody is visiting. Nobody is a cousin.", "hostage situation", "leverage" | v6 | Danh sách cấm là bản đồ của quá khứ | mục 17: mẫu GỐC (phủ định ngắn + "It will." ; hai câu liền cùng hai từ đầu với Nobody/Nothing/Never/Always; kicker 2-3 chữ cuối đoạn; từ vựng người lớn/kinh doanh trong lời kể) chứ không chỉ chuỗi cụ thể |
| 27 | **Ladder "có mặt" nhưng không "leo"**: nấc 5 là câu người kể nhắc lại ("you picked which one on Monday") nên khai khống một nấc; mỗi nấc không có hệ quả lớn dần; không giải thích vì sao bạn giao cả thứ bạn thích | v6 | Regex khớp chữ là xong | mục 18: mỗi nấc có `stake` tăng dần, `domain` (mảng đời) không trùng, `cost_regex` nằm SAU dòng giao và SAU hệ quả nấc trước; nấc "chọn" không được là lời kể lại quá khứ; hệ quả khai riêng `kind: consequence` + `caused_by` |

## B. Thứ tự làm (không đảo)

1. Viết khung (hook = tình huống, rồi cầu nối; trục động cơ; bảng thang nấc) TRƯỚC khi viết lời. Nếu CEO đã nêu trục (vd. phụ thuộc), mỗi nấc phải có dòng VO "you tự làm".
2. Lập `presubmit_config.json` cho video (copy từ `productions/clone-goes-to-school/presubmit_config.json`, đổi regex): hook, bảng giờ, mọi luật `in_vo`, `attack_questions`, `callbacks`, `ladder`. Viết config TRƯỚC, kịch bản sau: để kịch bản bị kiểm theo luật đã đặt.
3. Viết. Chạy `presubmit.py` sau MỖI lần sửa lớn (không đợi xong).
4. Chạy lệnh (từ thư mục gốc dự án):
   `python -I .claude/skills/studio-viet-kich-ban/scripts/presubmit.py productions/<slug>/script.md productions/<slug>/presubmit_config.json > productions/<slug>/script_tools/presubmit_<vN>_out.txt`
   Thoát 0 mới đi tiếp. CẢNH BÁO không chặn nhưng PHẢI được đọc từng dòng và xử lý hoặc biện hộ trong tu-qa.
5. Đọc to từng câu của hook và S02 (ít nhất trong đầu, từng chữ; TTS "marius" đọc không dấu nháy).
6. Chấm lạnh 5 trục (mục E) VÀ chạy câu hỏi D1 đến D14, điền `tu-qa-<vN>.md`.
7. Lượt CỐ VẤN ĐỌC LẠNH (mục E, cuối) trên bản cuối, sửa các dòng rẻ. Chỉ khi đó giao Vy.

## C. Bộ lọc máy: `.claude/skills/studio-viet-kich-ban/scripts/presubmit.py` (thư viện chuẩn, tổng quát, cấu hình bằng JSON)

| Mục | Kiểm | Loại |
|---|---|---|
| 1 | Tổng từ/phút (đếm kiểu Vy và kiểu regex), hook giây (đếm kiểu Vy; mỗi câu thêm vào hook ≈ +2 s), mốc mất tên/premise, câu đầu ≤16 từ, hook không mở bằng câu sáo, hook không có bài giảng, hook có "đang xảy ra", có cầu nối, có đủ thứ đã mất | LỖI |
| 2 | Cụm cấm (famously, lowkey, the face of someone, mutually assured, gạch dài, ...); mẫu not-X-it's-Y; khái quát trong lời người kể; câu kết cảnh dài; so sánh; đoạn khoa học ≤45 từ | LỖI + CẢNH BÁO |
| 3 | Slang: người kể = 0; lời nhân vật có ≥3 và ≤12 chỗ | LỖI |
| 4 | Bảng liên tục: mỗi dòng khớp lịch người gác cổng (Mẹ), thấy ≤1, "you" có mặt; thời gian tăng dần; MỌI mốc giờ trong VO (kể cả "Midnight", "tomorrow at") có dòng trong bảng, ngày được suy ra từ chữ thứ trong tuần liền trước, nên sau một cảnh nhảy sang tương lai phải nhắc lại thứ; đếm ngược tính bằng `datetime`; không khoảng nào quá lâu không nhắc đồng hồ | LỖI |
| 5 | "VO nói ra chưa?": mỗi luật/lý do trong config phải có regex trong VO (cảnh chỉ định) | LỖI |
| 6 | Câu hỏi tấn công luật: mỗi câu có đáp án regex nằm trong VO | LỖI |
| 7 | Lời đề nghị và lời doạ của cùng nhân vật: in ra mọi câu thoại chứa từ khoá để đọc cạnh nhau; kiểm chéo bằng `cross_checks` | LỖI + đọc tay |
| 8 | Callback: nguồn có trước, trả có sau; liệt kê "You told me/you said"; thoại lặp nguyên văn | LỖI + CẢNH BÁO |
| 9 | Thang động cơ (ladder): mỗi nấc có đúng một dòng VO nơi "you" tự chọn, nằm ở ≥4 cảnh khác nhau; motif lặp trong khoảng | LỖI |
| 10 | Câu ngắn của người kể kẹp cạnh thoại không có động từ nói | CẢNH BÁO |
| 11 | Bản đồ chấm lạnh theo 5 trục (ứng viên dòng yếu, cảnh dài nhất, các vòng cần trả ở kết) | thông tin |
| 12 | **BOOKEND**: dòng bảng liên tục cùng ngày/giờ với hook, "you" ở CÙNG chỗ (đọc cột `(you)`); cảnh quay lại nhắc lại mốc giờ của hook; >= 50% gốc từ của câu "Right now ..." lặp ở N từ cuối cảnh quay lại; `bookend.frame_regex` | LỖI |
| 13 | **Token chưa định nghĩa**: chữ hoa giữa câu >= 3 lần cần `definitions` trước lần nhắc thứ 3 (không miễn tháng/tên riêng ngoài `known_tokens`) | LỖI |
| 14 | **Lập luận vs luật**: `arguments` (id, cảnh, regex, luật dựa vào, `forbid_regex`), `rule_conflicts`; in các lời từ chối/doạ chưa khai | LỖI + CẢNH BÁO |
| 15 | **Giả định chưa cắm**: `habits` (plant trước claim, plant <= 12 từ); câu có tín hiệu thói quen chưa khai | LỖI + CẢNH BÁO |
| 16 | **Trần từ mỗi cảnh** (`max_scene_words`, mặc định 250) và **đơn điệu khuôn mở cảnh** (`max_time_openers`, mặc định 5; cùng hai từ đầu >= 3 cảnh) | LỖI + CẢNH BÁO |
| 17 | **Biến thể mẫu AI**: phủ định ngắn + "It will."; hai câu liền cùng hai từ đầu (Nobody/Nothing/Everyone/Never/Always là LỖI); kicker 2-3 chữ; từ người lớn/kinh doanh trong lời kể (LỖI) và lời nhân vật (CẢNH BÁO); `extra_ai_patterns` | LỖI + CẢNH BÁO |
| 18 | **Ladder leo thật**: `stake` tăng dần, `domain` không trùng, `cost_regex` sau dòng giao và sau hệ quả trước, nấc chọn không phải lời kể lại; `kind: consequence` | LỖI |
| 20 | **D15**: mỗi lời doạ/đề nghị khai trong `consequences` phải có câu HỆ QUẢ trong VO cùng cảnh; cảnh báo lời trong ngoặc có từ doạ chưa khai | LỖI / cảnh báo |
| 21 | Mỗi `arguments[]` phải có `rule_quotes` (trích NGUYÊN VĂN luật) và trích đó phải có trong script.md | LỖI |
| 22 | Khoảng cắm -> dùng thói quen > 180 giây phải có `reminder_regex` nhắc lại ở giữa (hoặc `restated_in_claim` khi câu dùng tự nhắc lại đủ nội dung, ghi lý do) | LỖI |
| 23 | Cấm >= 3 cảnh LIÊN TIẾP cùng khuôn mở cảnh (thứ+giờ, hoặc cùng hai từ đầu) | LỖI |
| 24 | Đồng bộ hạ nguồn: storyboard.md/shots.json lệch mã cảnh, cũ hơn script.md, hoặc thiếu tên nhân vật của script | cảnh báo |
| 19 | In GIỚI HẠN của bộ máy (điểm mù chung) và nhắc bước cố vấn đọc lạnh | thông tin |

Công cụ KHÔNG chấm hấp dẫn. Nó chỉ chặn các lỗi đã từng làm mất điểm và dọn ứng viên cho con mắt người đọc. Mỗi khi Vy bắt một kiểu lỗi mới mà máy không bắt, thêm bộ lọc vào đây ngay trong lượt sửa (và ghi vào bảng A).

## D. Câu hỏi "tấn công luật" bắt buộc (15 câu; 11 đến 14 thêm 19/12 sau Vy v6; 15 thêm sau Vy v7) (mỗi câu: đáp án nằm TRONG VO, không chỉ trong bảng; ghi trích dòng vào tu-qa)

1. Sao không nói thẳng với người có thẩm quyền (Mẹ/thầy cô) TRƯỚC hạn? Lý do là luật trong thế giới truyện, không phải một câu đùa.
2. Sao không nói SAU hạn (khi tấm Return/máy đã mất)? Lời doạ phải còn lực sau hạn, hoặc cái giá phải không phụ thuộc cái máy.
3. Sao nhân vật kia không tự làm điều dễ nhất (Return/bấm một mình/nói thật)? Cái giá cụ thể mà họ mất khi làm.
4. Sao không bản thứ ba / lặp lại phép? Có một câu trong VO.
5. Ai trông/ở đâu vào những giờ người lớn vắng? Không cần cảnh, nhưng không cảnh nào được hỏi tới.
6. Người gác cổng (Mẹ) có BAO GIỜ thấy hai người cùng lúc không? Kiểm theo thân xác chứ không theo tên (lỗ Thứ Tư của v5).
7. Mỗi cảnh: "you" có thể thấy/nghe việc này không? Nếu không, ai kể (lời người, sổ, tường)?
8. Lời đề nghị và lời doạ của CÙNG một nhân vật có cùng một luật không? (v3 "two forever" cắn "cousin".) Đọc chúng cạnh nhau, rồi đọc kết cục của từng cái.
9. Mỗi lần vá một lỗ: lỗ đó có làm thủng chỗ khác không (chạy lại toàn bộ mục D)? Vá tốn 40 đến 60 từ nên cắt chỗ khác để bù ngay.
10. Nếu động cơ do CEO nêu là một trục (vd. phụ thuộc): có bằng chứng trong VO là NHÂN VẬT CHÍNH tự chọn từng bước, không phải bị ép hay bị lừa?
11. **Bookend:** hook tả "ai ở đâu, làm gì, lúc mấy giờ"; cảnh quay lại có đúng cùng giờ, cùng chỗ, cùng đồ vật không? Đặt hai khung cạnh nhau, đọc từng danh từ.
12. **Mỗi lập luận từ chối/doạ/giải thích của nhân vật:** liệt kê T1 đến T5 rồi hỏi "câu này có đúng theo luật không, hay chỉ nghe có lý?" (v6: "without August" trái T1). Ghi cặp (câu, luật) vào tu-qa.
13. **Mỗi từ lạ nhắc >= 3 lần:** người xem nghe xong có biết nó là gì không? Nếu không, một mệnh đề <= 10 từ ở lần nhắc đầu.M. **Mỗi lời doạ/đề nghị nói MẤT GÌ ngay trong VO?** (v7: lời doạ "Mẹ hỏi mỗi đứa" bỏ mất "Mom has to pick", người nghe hỏi "sao Mẹ không giữ cả hai?"). Khi vá một câu, đọc lại câu bị thay: nó có đang gánh một luật khác không? Mỗi lập luận phải TRÍCH nguyên văn luật nó dựa vào (không chỉ ghi T#); luật cắm xa chỗ dùng > 3 phút phải nhắc lại.
14. **Mỗi giả định về tính cách/thói quen** (Mẹ hay hỏi, Kit hay xin lỗi...): nó đã được cắm trước ở một cảnh người xem thấy chưa? Nếu chưa, cắm <= 12 từ trước chỗ dùng (mục 15 của máy; câu gốc bị cắt cụt khi tôi sửa, đã dựng lại theo ý cũ).
15. **Mỗi lời doạ/đề nghị nói MẤT GÌ ngay trong VO?** (v7: lời doạ "Mẹ hỏi mỗi đứa" bỏ mất "Mom has to pick", người nghe hỏi "sao Mẹ không giữ cả hai?"). Khi vá một câu, đọc lại câu bị thay: nó có đang gánh luật khác không? Mỗi lập luận TRÍCH nguyên văn luật nó dựa vào (không chỉ ghi T#); luật cắm xa chỗ dùng > 3 phút phải nhắc lại.

## E. Chấm lạnh theo ĐÚNG 5 trục của Vy (làm TRƯỚC khi giao; không ghi điểm headline)

Cách làm: đọc kịch bản như người xem 13+ khó tính (không đọc ghi chú của chính mình trước). Mỗi trục ghi ĐÚNG MỘT dòng yếu nhất, trích nguyên văn, cùng câu sửa mẫu đã chạy qua bảng liên tục. Không có dòng yếu thì chưa tìm đủ kỹ.

| Trục | Mốc Vy đã dùng | Tự hỏi |
|---|---|---|
| 1. HOOK | 8+ = cú lật hoặc tình huống thật trong 20 giây + một cái giá + không dùng câu mở của mọi kênh | (E1) Đây có phải HÌNH ẢNH đang xảy ra không (có giờ, có chỗ, có "right now"), hay là lời nói/lời đề nghị? Cái giá nằm ở những thứ MẤT cụ thể (tên, điện thoại, Mẹ, bạn thân)? Mỗi thứ mất đã xảy ra trên màn hình trước giờ của hook chưa? Có nguyên nhân nhỏ ngớ ngẩn và cầu nối "It all started..." không? Đọc to có vấp ở đâu (vocative, "that word")? |
| 2. GIỌNG | Slang trong thoại, người kể phẳng, deadpan từ chi tiết | Câu nào "một đứa 14 tuổi không kể vậy"? Chạy ứng viên của mục 2. Câu hài có là chi tiết CỤ THỂ không, hay là so sánh "hay"? |
| 3. CẤU TRÚC | mất tên ≤ ~2:30 sau cầu nối; sự kiện mới mỗi 30 đến 40 s; không khoảng dài không đồng hồ | Cảnh dài nhất là cảnh nào, có hành động không? Hai bài "để bạn biết" có liền nhau không? Cảnh thấp nhất nhịp có sự kiện đảo chiều chưa? |
| 4. NHÂN QUẢ & LUẬT | cái giá đẻ ra cái giá; mọi thế bí có lý do bên trong luật | Chạy mục D 1 đến 10 và ghi trích dòng đáp án. Có nấc nào mà người xem đọc thành "nhân vật kia tham" thay vì "mình tự làm"? |
| 5. DƯ VỊ | kết bằng hành động, trả vòng hở, không giảng | Kết trả những vòng hở nào (liệt kê)? Có câu "giải thích chủ đề" không (cắt)? |

**Lượt CỐ VẤN ĐỌC LẠNH (bắt buộc, sau khi máy sạch, TRƯỚC khi giao Vy):** máy chia sẻ điểm mù với người viết (nó chỉ kiểm cái người viết đã khai hoặc đã nghĩ tới). Một người đọc khác (cố vấn hoặc Vy lượt trước) đọc `script.md` KHÔNG kèm ghi chú của mình, ghi: (1) hook có đáng sợ/lạ không, câu nào tóm tắt; (2) token nào chưa hiểu; (3) lập luận nào nghe lọt mà không chắc đúng luật; (4) cảnh nào muốn lướt. Lượt này bắt được "ban đầu quá tiện" (v6 nháp) và chỉ ra lỗi bookend/August ở v6; máy mục 12 đến 19 chỉ chặn lại SAU khi lỗi kiểu đó đã được rút ra. Không có lượt này, tu-qa không hợp lệ.

## F. Luật khi sửa (rút từ các lần tự lừa mình)

- **F1. Mỗi lời thêm phải đi kèm lời cắt, đo lại bằng lệnh sau mỗi lần sửa**: hook giây, tổng từ, mốc mất tên, các khoảng đồng hồ. "Đã cắt" chỉ tính khi có số đo.
- **F2. Không dán câu mẫu của reviewer khi chưa chạy qua bảng liên tục** (lịch Mẹ, đếm ngược, ai biết gì). Câu mẫu của Vy là gợi ý ý, không phải đoạn code đã kiểm.
- **F3. Tự QA ở tệp riêng (`tu-qa-<vN>.md`), không có điểm headline**, không gộp vào script.md. Tôi không biết thang điểm của Vy hơn Vy.
- **F4. Hook mới thì kiểm lại toàn phim**: mọi thứ hook đã hứa (tên, điện thoại, Mẹ tự hào, bạn thân không nhận ra, cảnh cuối của hook) phải xảy ra trên màn hình ĐÚNG trước giờ của hook, và phim phải quay lại đúng khoảnh khắc của hook (cùng chỗ, cùng đồ vật).
- **F5. Khi CEO đổi trục truyện, viết lại bảng thang trước, không vá lời**. Giữ phần tốt (luật khoá, đồng hồ, lịch Mẹ, slang trong thoại, Leo, callback), nhưng chạy lại toàn bộ lịch liên tục.
- **F6. Câu của người kể đứng sát thoại phải có "you say" hoặc đứng riêng thành đoạn**.
- **F7. Nhảy sang tương lai/quá khứ trong lời kể thì nhắc lại thứ trong tuần ở cảnh kế** (công cụ suy ngày từ chữ thứ trước đó; người nghe cũng vậy).
- **F9. Số liệu chỉ sinh ra từ MỘT lần chạy cuối**: sau lần sửa cuối chạy lại presubmit, rồi chép tổng từ, hook, mốc, khoảng đồng hồ vào factcheck.md, tu-qa-<vN>.md và báo cáo từ cùng một tệp output; đoạn VO trích trong báo cáo cũng lấy từ script.md cuối, không từ bản nháp.
- **F10. Bookend là bài kiểm HAI KHUNG, không phải một khai báo.** Sửa mốc giờ hook thì sửa cả dòng bảng liên tục của cảnh quay lại VÀ câu cuối của cảnh đó (đồ vật, chỗ ngồi, ai làm gì ở phòng bên); chạy mục 12. Không được tự khai "quay lại đúng khung" trong cột bối cảnh mà chưa chạy.
- **F11. Lập luận của nhân vật được kiểm với luật, từng câu**, trước khi chạm vào độ hay của câu. Nếu lý do chỉ đúng với một luật cũ (v6: "without August" đúng với luật "một bản nhớ", sai với T1), sửa lý do, không sửa luật.
- **F12. Cảnh quá 250 từ: cắt TRƯỚC, tách SAU, và chỉ tách ở điểm gãy tự nhiên** (đổi ngày, đổi chỗ, đổi người nghe). Tách để lách trần mà không có điểm gãy là gian lận; ghi lý do tách vào tu-qa.
- **F13. Thêm câu định nghĩa/cắm thì trả bằng cắt**, đo tổng lại (F1). Mỗi vòng thêm 50 đến 65 từ phải cắt 130 đến 145 từ để ròng giảm ~80.
- **F8. Một câu thoại mà mình thích nhưng đã dùng ở hook/đề nghị rồi thì dời đi chỗ khác làm cú đau sau** (vd. "cousin" chuyển từ hook sang giữa phim), đừng để nó ở hai nơi.

## G. Cách dùng cho video mới

1. Copy `productions/clone-goes-to-school/presubmit_config.json` sang `productions/<slug>/presubmit_config.json`; xoá/sửa mọi regex riêng của Clone.
2. Các khoá bắt buộc: `schedule`, `table_days`, `weekdays_en`, `hook`, và **`known_tokens`** (tên nhân vật; thiếu thì mục 13 báo LỖI cho mọi tên và nhiễu làm người ta quen bỏ qua mục đó). Các khoá còn lại tuỳ chọn (`in_vo`, `attack_questions`, `callbacks`, `ladder`, `countdowns`, `cross_checks`, `forbidden`, `time_words`, `milestones`, `recurring_motifs`, `extra_banned`); thiếu thì mục đó bỏ qua, nhưng bỏ nhiều thì phải ghi lý do trong tu-qa.
3. Bảng liên tục trong script.md phải có tiêu đề `| Cảnh | Ngày | Giờ | Nơi | Mẹ | Mẹ thấy | Ai ở đó |` (đổi tên "Mẹ" trong `schedule.name` nếu gác cổng là người khác).
4. Mỗi cảnh bắt đầu bằng `### S01 · ...`; lời dẫn là các dòng `>`.
5. **Hook kiểu tình huống (nhảy tới hiện tại rồi tua về) là cấu trúc mặc định của nhà**, nên bảng liên tục LUÔN có dòng S01 ở thời điểm hook, đứng trước chuỗi chính: BẮT BUỘC đặt `chronology_exclude_ids: ["S01", ...]` (kèm các dòng ghi sổ/kể lại), nếu không công cụ báo lỗi thứ tự thời gian. Sau cảnh có câu nhắc tương lai ("Saturday, 6:55") phải nhắc lại thứ ở cảnh kế (luật F7), vì công cụ (và người nghe) suy ngày từ chữ thứ gần nhất.
6. Khoá tầng ý nghĩa (mục 12 đến 18), tuỳ chọn nhưng nên khai: `bookend` (`hook_row`, `tail_words`, `min_overlap`, `frame_regex`), `known_tokens`, `definitions` ({token: regex}), `intentional_mystery`, `rules_text`, `arguments`, `rule_conflicts`, `habits`, `habit_cue_ignore`, `max_scene_words`, `max_time_openers`, `extra_ai_patterns`, và `ladder` có `stake`/`domain`/`cost_scene`/`cost_regex` cho nấc "chọn" và `kind: consequence` + `caused_by` cho hệ quả. Bảng liên tục: cột Nơi của dòng hook phải ghi `Chỗ (you) / Chỗ khác (người)` để mục 12 biết "you" ở đâu.
7. Hook phải nêu ĐỘNG CƠ nhỏ ngớ ngẩn bằng lời của nhân vật chính ("because you didn't want to..."), không chỉ nêu vật ("a stack of dishes"): đặt trong `hook.must_have_regex` regex của cả động từ động cơ, không chỉ danh từ. Thêm một beat "ban đầu quá tiện" cụ thể trước khi mất mát (kiểm bằng `in_vo` + `order`).

## H. GIỚI HẠN CỦA BỘ MÁY (điểm mù chung; đọc trước khi tin dòng "LỖI = KHÔNG CÓ")

- Máy kiểm cái người viết KHAI (config) hoặc suy ra được từ chữ. Một lập luận mâu thuẫn luật mà không ai khai, một token người xem không hiểu nhưng viết hoa sai kiểu, một thói quen viết bằng từ khác tín hiệu `habit_cue_regex`: máy không thấy.
- Máy không đo "nghe có lọt không", "có hấp dẫn không", "lý do có đủ nặng không". `stake` và `domain` do người viết tự gán; máy chỉ kiểm chúng nhất quán và có hệ quả đứng sau.
- Bookend chỉ so cái nằm trong bảng liên tục và gốc từ của câu neo "Right now"; hai khung "cùng chữ" nhưng khác hình thì máy không phân biệt (đó là việc của Quân và của lượt cố vấn).
- Danh sách mẫu AI là danh sách đã gặp (kể cả mẫu GỐC của mục 17); biến thể kế tiếp có thể lọt.
- Do đó giữ nguyên: (1) lượt cố vấn đọc lạnh ở mục E; (2) Vy chấm lạnh; (3) mỗi vòng Vy rút KIỂU lỗi rồi thêm bộ lọc, đúng như LESSONS 29. Sau v6, mỗi vòng đổi trục là sinh một lớp lỗi mới ở tầng ý nghĩa; máy sạch chỉ nói rằng lớp lỗi ĐÃ BIẾT không còn.
- Bằng chứng máy chạy: chạy lên `script_v6_archived.md` bắt 14 dòng LỖI mới (8 kiểu lỗi Vy chỉ + 6 token chưa khai trong cấu hình cũ: tên nhân vật, Terms, Wi-Fi) đúng các lỗi Vy chỉ (`productions/clone-goes-to-school/script_tools/presubmit_v6_retro_nang_cap_out.txt`); đột biến v7 11 bản bắt đủ (`presubmit_v7_mutations_out.txt`).

