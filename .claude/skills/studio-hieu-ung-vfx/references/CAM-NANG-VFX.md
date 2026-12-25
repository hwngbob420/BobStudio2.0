# Cẩm nang VFX · bản 1 (24/12/2026)

CEO: "không phải chỉ là việc quay hình đâu, cả phần VFX cũng cần ông đạo diễn hình chỉ đạo để team làm cho đẹp nhé. Có lúc cũng phải có những cú rung màn hình hay gì đó kiểu thế để tạo hiệu ứng cho người xem."

Đi cùng `CAM-NANG-DAO-DIEN-HINH.md`. Dựng trong Blender. Các con số là Trợ lý đặt để bắt đầu, chỉnh sau khi xem mẫu.

## 1. Những kỹ năng này gọi là gì

| Tên nghề | Là gì | Mình dùng để |
|---|---|---|
| **Giám sát VFX** (VFX supervision) | quyết định chỗ nào cần hiệu ứng, mạnh cỡ nào, khớp hình và tiếng | việc của đạo diễn hình |
| **Hoạt hình hiệu ứng** (FX animation) | cho khói, bụi, nước, lửa, tia sáng diễn có nhịp như nhân vật | bồ hóng, bụi phấn, tuyết, hơi nước |
| **Rung máy và lực va** (camera shake, impact; giới làm game gọi là "game feel" hay "juice") | cho người xem cảm được sức nặng | sập cửa, rơi, tường siết |
| **Khung nhoè dáng** (smear) | kéo dài hình một hai khung khi vật đi rất nhanh | tay vung, cửa sập, Moxie ngã |
| **Ghép lớp** (compositing) | chồng hiệu ứng, quầng sáng, hạt bụi trước ống kính | bước cuối của shot |
| **Hiệu ứng vật liệu thật** (practical FX) | khói bằng bông, nước bằng màng nhựa, thay từng miếng | giữ chất đất sét |

## 2. Một cú va gồm sáu nhịp

1. **Lấy đà:** 3 đến 5 pose, mọi thứ thu lại hoặc im đi.
2. **Chạm:** một pose, dáng mạnh nhất, có thể nhoè dáng.
3. **Khựng:** giữ yên 1 đến 3 pose. Đây là chỗ người xem thấy "nặng".
4. **Rung và bung:** máy rung, bụi phụt ra từ đúng chỗ chạm.
5. **Tan:** bụi nở to, thưa dần, rơi xuống; vật nhỏ còn lắc.
6. **Lắng:** một thứ nhỏ rơi muộn (một cục bồ hóng, một tờ giấy). Thường là chỗ buồn cười.

Tiếng chạm khớp đúng pose 2. Hậu Kỳ cần biết số khung của pose này.

## 3. Rung máy

**Cách làm:** đặt một mức chấn từ 0 đến 1. Va mạnh thì cộng nhiều, rồi mức này tự giảm về 0. Độ rung bằng **bình phương** mức chấn, nên cú nhẹ gần như không thấy còn cú mạnh thì rõ. Dịch và xoay máy theo nhiễu mượt (Perlin, simplex), không lấy số ngẫu nhiên từng khung vì sẽ giật loạn.

| Loại | Dịch tối đa (bề ngang khung) | Xoay tối đa | Tắt sau | Dùng khi |
|---|---|---|---|---|
| Nảy nhẹ | 0,4% | 0,2° | 0,25 giây | đụng mũi, đặt vật nặng |
| Va vừa | 1,2% | 0,6° | 0,5 giây | sập cửa |
| Va lớn | 2,5% | 1,2° | 0,9 giây | rơi, tường nhả ra |
| Rền | 0,3%, lên dần | 0,1° | theo cảnh | tường siết, sắp có chuyện |
| Cầm tay | 0,3%, chậm | 0,15° | cả shot | căng thẳng, lén lút |

- **Hướng rung theo hướng lực:** cửa sập ngang thì rung ngang trước, rơi thì rung dọc trước.
- **Tiết kiệm render:** rung nhẹ và vừa thì quay dư viền 4% rồi dịch, xoay khung ở bước ghép, không quay thêm khung nào. Rung lớn thì rung máy 3D thật để có chiều sâu.
- Không rung khi người xem đang đọc chữ hoặc nhìn miệng nói câu quan trọng.
- Mỗi hồi nhiều nhất một cú lớn, cả tập khoảng 6 đến 10 lần rung. Rung nhiều thì hết tác dụng.

## 4. Giữ chất đất sét

- Bụi, khói, nước là **khối đặc, thấy dấu tay**: cục bông, viên đất, màng trong. Không dùng khói mờ kiểu phim thật.
- Hiệu ứng chạy 12 pose/giây như rối. Máy rung thì được 24.
- Hình dáng đổi từng pose như thay miếng, không trôi mượt.
- Bụi phải có đèn viền thì mới đẹp; bụi không có sáng nhìn như vết bẩn.

## 5. Kho hiệu ứng cần có

**Đã có:** `bui_bay` (bồ hóng tung), `puff` (cụm bông), lớp đồ hoạ A và B, tuyết ở set sân.
**Cần thêm, theo thứ tự:** (1) rung máy năm loại; (2) khựng và nhoè dáng; (3) mây bụi ba giai đoạn nở, cuộn, tan; (4) bụi phấn sáng chạy theo nét vẽ; (5) mảnh vụn nảy và nằm lại; (6) hạt bụi trong luồng nắng; (7) quầng sáng và loé khi mở cửa; (8) hạt bẩn dính trước ống kính; (9) hơi nước; (10) vệt sáng "click" rất nhẹ.
Để trong `pipeline/clay/dien_anh/`, mỗi hiệu ứng gọi bằng một dòng trong bảng shot.

## 6. Chỗ dùng ở tập 3 (đề xuất, đạo diễn hình được đổi)

| Shot | Chuyện | Hiệu ứng |
|---|---|---|
| S01-01 | Moxie kéo | nảy nhẹ theo từng cú giật, bồ hóng rơi |
| S04-05 | tường mở lần đầu | nét phấn sáng chạy vòng, bụi phấn, máy đẩy vào |
| S05-04 | mở ra phòng nha sĩ | loé trắng tràn vào phòng tối rồi mắt quen dần |
| **S07-08** | sập cửa | **va vừa**, khựng, bồ hóng phụt bốn cạnh, một cục rơi muộn |
| S08-08 | Moxie đụng gạch | nảy nhẹ, khựng, bụi nhỏ quanh mũi |
| S13-01 | Moxie rũ như chó | vòng bồ hóng văng, nhoè dáng |
| **S15-10** | bồ hóng đổ ập | rền rồi **va lớn**, hạt bẩn dính ống kính |
| S17-13 | tường siết | rền nhẹ, vụn gạch rơi |
| **S17-17** | tường nhả You | **va lớn nhất phim**: khựng, mây bụi phủ kín khung, cửa sập là cú thứ hai, bụi tan mới thấy You |
| S21-04 | thẻ rơi ra | bụi thổi trong luồng đèn |

**Cấm hiệu ứng mạnh:** S11, S14, S18, S19. Chỉ tuyết, hơi thở, bụi nắng.

## 7. An toàn cho người xem

Không quá ba lần chớp sáng trong một giây (chuẩn W3C cho người nhạy cảm ánh sáng). Tránh chớp đỏ. Đèn chập chờn thì để dao động nhẹ, không bật tắt hẳn.

## 8. Quy trình

Đạo diễn hình ghi cột **VFX** trong `KE-HOACH-MAY.md`: loại, mức, pose chạm, lý do. Nháp nhỏ kèm tiếng trước, đạt rồi mới quay. Chấm: có cảm thấy lực không, có che mất chuyện không, tắt hiệu ứng đi cảnh có kém hẳn không. Nếu không kém thì bỏ.

## 9. Nguồn

- Mức chấn, bình phương, giảm dần, nhiễu mượt: Squirrel Eiserloh, GDC "Juicing Your Cameras With Math", qua ví dụ của [Bevy](https://bevy.org/examples/camera/2d-screen-shake/) và [Godot Recipes](https://kidscancode.org/godot_recipes/3.x/2d/screen_shake/).
- Nhoè dáng: [CGWire](https://blog.cg-wire.com/smear-frames/). Các bước của cú nổ: [Tuts+](https://design.tutsplus.com/tutorials/how-to-animate-explosion-effects--cms-30960).
- Khói bằng bông trong stop-motion: [AWN](https://www.awn.com/print/animationworld/howd-they-do-stop-motion-secrets-revealed).
- Ngưỡng chớp sáng: [W3C, WCAG 2.3.1](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html).
