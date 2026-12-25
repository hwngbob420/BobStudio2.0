# Bộ Visual chung BOB BRO MEDIA · bản 4 (24/12/2026)

> **Bản 4 (24/12/2026, CEO duyệt trong chat Trợ lý).** Bỏ luật "máy đứng yên trong một shot", thêm §7b "Máy chuyển động và đổi góc". CEO: "đưa các cú chuyển góc máy vào, không chỉ những cú xuyên tường... tận dụng để đưa nhiều cú chuyển góc máy cinematic vào nữa". Áp từ tập 3 của Santa. Các mục khác giữ như bản 3; bản trước ở `visual/_archive/BO-VISUAL-CHUNG-v3-truoc-may-dong.md`.

> **Nhật ký thay đổi bản 3 (20/12/2026, Khoa; CEO đã ủy quyền toàn quyền cho team, Vy v3 Đ3 + Đợt 0).** Bản 2 giữ nguyên ở `visual/_archive/BO-VISUAL-CHUNG-v2.md`.
>
> | Mục | Bản 2 | Bản 3 | Lý do |
> |---|---|---|---|
> | §7 bảng cỡ, dòng CU2 | "cận" | **"trung"** (φ = 84/122,9 = 68%) | §7 định nghĩa cận ≥ 100%, trung 35-100%; CU2 chỉ 68% nên nhãn "cận" tự mâu thuẫn (Vy v3 Đ3). Chỉ đổi nhãn, không đổi ngưỡng nên không góc nào khác đổi lớp |
> | §7 `clip_start`, `bokeh_max_size` | "việc còn lại cho Hoa/Dũng" | **đã đặt trong `claylib`** (`camera(clip_start=0.01)`, `setup_render(bokeh_max_size=2000)`), thêm `camera_for(góc, điểm)` đặt máy theo thước | Đợt 0: render lại khung pilot f40 so với khung vàng: sai lệch lớn nhất 3/255, 0 điểm ảnh lệch > 8 |
> | §7 chiều cao nhìn của macro | ngầm hiểu 15 mm | **điểm nhìn = chiều cao thật của chủ thể** (đầu trụ 34-38 mm, tai 63 mm); 15 mm chỉ cho đồ nằm sàn | Đợt 0 F-2: nhìn ở 15 mm với GAR-EAR-C thì tai (63 mm) ra ngoài khung (đo `ear_in_frame` = false) |
>
> **Sửa nhỏ trong bản 3 (20/12/2026, Khoa QA V1; COO lệnh, CEO ủy quyền toàn quyền).** Chỉ thêm §4 "Ngoại lệ có điều kiện macro_F4"; không đổi bất kỳ ngưỡng nào khác nên giữ số bản 3. Bản trước khi sửa: `visual/_archive/BO-VISUAL-CHUNG-v3-truoc-F4.md`.
> | Mục | Trước | Sau | Lý do |
> |---|---|---|---|
> | §4 | một hồ sơ đất sét bối cảnh (`scale 1,6 bump 0,55 bumpdist 1,8`) | thêm ngoại lệ **macro_F4** cho bối cảnh/đạo cụ khi trường W ≤ 170 mm | khung thử Bảo (`visual/khung-thu/bao-dot1/mat/ket_qua_vat_lieu.json`, độ lệch chuẩn vân sau khi trừ Gaussian σ=3,5 px, ảnh 960×540): hồ sơ §4 cho 1,999 / 0,881 / 1,703 ở GAR-HANDS-C / GAR-INSERT-C / GAR-EAR-C (mạng vết nứt to); macro_F4 cho 1,052 / 0,683 / 1,095 (tỉ lệ 0,526 / 0,775 / 0,643) mà vẫn đọc ra là đất sét (hồ sơ phẳng C/E/F ở W 100 trông như nhựa/sứ) |

> **Đã làm:** sửa dòng 106 của `visual/tools/build_thuoc_do.py` (`'CU2': ... 'trung'`) và chạy lại: `visual/CAM-DIST-CLONE.json` giống hệt bản 2 (diff rỗng, 69 góc); `THUOC-DO-CLONE.md/.json` sinh lại theo `shots.json` v5 mới của Quân (số góc nhãn sai giảm 27→9, thiếu d 27→0). Bản cũ: `visual/_archive/THUOC-DO-CLONE-v2.*`, `CAM-DIST-CLONE-v2.json`, `build_thuoc_do-v2.py`.


> **Nhật ký thay đổi bản 2 (20/12/2026).** CEO ủy quyền toàn quyền và chọn phương án A cho 11 điểm của `visual/THUOC-DO-CLONE.md` mục 11. Bản 1 giữ nguyên ở `visual/_archive/BO-VISUAL-CHUNG-v1.md`. Mọi số dưới đây sinh từ code hoặc đo bằng Blender 5.2 (khung thử `visual/khung-thu/`), có nguồn trong THUOC-DO-CLONE.md.
>
> | Mục | Bản 1 | Bản 2 | Lý do |
> |---|---|---|---|
> | §5 chiều cao | "5-7 cm" | **84 mm (7-9 cm)** | rig pilot đã duyệt cao 83,6 mm (đo từ code); khung vàng khớp phép tính trong 1,6% |
> | §5 "đầu ~40%" | "40% chiều cao thân" | đầu+tóc = **40,9% chiều cao cả người** | code đo 40,9%; hiểu "thân riêng" thì lệch (82%) |
> | §5 rộng set | "0,5-0,7 m" | **theo bảng set** (640-1680 mm) | cỡ cảnh mới cần trường rộng hơn |
> | §7 cỡ cảnh | "máy cách 0,9-1,1 m; trung 50 mm = khung vàng" | **cỡ định nghĩa theo phần khung nhân vật chiếm**; d theo bảng; khung vàng = "toàn" | khung vàng thật: máy cách người 0,81 m, người chiếm 25% khung, đầu trụ chỉ 6,9 px ở 1/4 |
> | §7 khẩu | "cận f/2,8" | **khẩu đủ giữ nét ±δ** (f/7-f/64 cho cận/macro) | f/2,8 ở cận thật làm mép mắt-mũi mờ hàng chục px, trái "chủ thể nét" |
> | §7 chiều cao máy | "khoảng 0,2 m" | **h = cao điểm nhìn + d·sin 9,4°** | cận d = 0,28 m mà máy 0,2 m sẽ chúc ~25° |
> | §7 `clip_start` | không nói | **≥ 105 mm từ máy tới điểm gần nhất; đặt 0,01 m** | KHUNG THỬ: mặc định 0,1 m cắt ở d ≤ 0,095 m |
> | §8 | "đọc được ở thumbnail" | **ngưỡng px** (mắt, đầu trụ, chữ, sticker) | bản 1 không có số |
> | §10 | "mắt đọc được ở 320 px", "DOF nét/mờ" | **có số px**; hậu cảnh ≥ 12 px, riêng cỡ toàn ≥ 2,5 px | khung thử: quét tường sau 4-12H không đạt 12 px cho cỡ toàn |
> | §9 | không nói | thêm ghi chú EEVEE đo thật | vòng mờ EEVEE = 0,85 × mô hình |
>
> **Việc còn lại cho người dựng (bản 2):** đặt `clip_start` 0,01 m và (tuỳ chọn) `bokeh_max_size` trong `claylib.camera`. **Đã xong ở bản 3** (xem nhật ký bản 3).

> **Nguồn duyệt:** anh chốt "Đạt" cho pilot claymation 01 "Đảo nhỏ" vòng 2, và yêu cầu sửa nốt 3 lỗi. Bản v3 đã sửa 3 lỗi đó và được dùng làm **khung chuẩn** (golden frame) của văn phòng.
> **Phạm vi:** mọi video, Short, thumbnail và ảnh minh hoạ của BOB BRO MEDIA.
> **Sửa file này:** chỉ khi anh duyệt. Mỗi lần sửa thì tăng số bản, lưu bản cũ vào `visual/_archive/`, ghi lý do ở đầu và cuối file.

Khung chuẩn:
- `visual/golden/pilot_dao_v3_still_f40.png`
- `visual/golden/pilot_dao_v3_1080.mp4`

Bộ máy dựng:
- `pipeline/clay/claylib.py`
- cảnh mẫu `pipeline/clay/scenes/pilot_dao.py`

Ảnh ref của anh: `kho-ky-nang/ref/claymation-ref-01.webp`.

---

## 1. Tinh thần hình ảnh
Mô hình đất sét thu nhỏ đặt trên bàn, quay như phim stop-motion thật. Ấm, dễ thương, hơi hoài niệm; khán giả có cảm giác có thể đưa tay chạm vào. Câu chuyện what-if khoa học được kể bằng những con rối đất sét trong các bối cảnh tí hon.

## 2. Luật cứng (không có ngoại lệ nếu anh chưa duyệt)
1. **Chỉ Claude Code + Blender** (hoặc Godot khi cần real-time). Mọi khối, vật liệu và chuyển động đều sinh bằng code Python.
2. **Không asset ngoài:**
   - không tải model, texture, HDRI, ảnh hay font trang trí;
   - không dùng AI sinh ảnh hay video;
   - không dùng media mẫu của repo bên ngoài.
3. **Code học từ repo** phải đúng license và ghi credit (ví dụ `pipeline/clay/LICENSE-claylib.txt`).
4. **Không bắt chước nhân vật, thương hiệu hay phong cách riêng của studio khác.** Ref chỉ để học không khí, không chép thiết kế.

## 3. Bảng màu
Màu sRGB, khai báo trong `C = {...}` của từng cảnh. Màu cảnh mới phải nằm trong các họ màu này.

| Họ màu | Mã | Dùng cho |
|---|---|---|
| Nước | `#3f8d94` | mặt nước xanh ngọc, có gợn và phản chiếu |
| Cát | `#e0b583` | bờ cát, đường đất |
| Cỏ | `#86a83f` · tối `#5f7f2c` | mặt cỏ, cụm cỏ |
| Tán cây | `#73a03a` · `#8fb54a` · bụi `#5f8f34` | tán cây dạng cụm khối cầu |
| Gỗ | `#8a4f2a` · `#a0663a` · `#c08450` | thân cây, cầu tàu, đồ gỗ |
| Mái rơm | `#d9a750` · `#c08a3c` | mái rơm, áo len |
| Tường kem | `#ebdcc6` | nhà, đồ sứ |
| Đá | `#9a948a` | đá, đường lát |
| Nhấn đỏ cam | `#e8682a` · `#c4502a` · `#c8442f` | tóc, thuyền, khăn quàng |
| Nhấn vàng | `#e0a63a` | áo len |
| Trắng kem | `#efe7d8` · `#f7f3ec` | dây thừng, viền, mây, khói |
| Da | `#f0c3a0` · tay `#e3a982` | nhân vật |
| Trời | `#fbe2bf` → `#e6eef0` | gradient trời (không dùng HDRI) |
| Ánh đèn thực tế | `#ffb86a` · lửa `#ffa040` | cửa sổ, lửa trại |

## 4. Vật liệu (gọi qua `clay()` trong claylib)

| Loại | Tham số | Lý do |
|---|---|---|
| Đất sét bối cảnh | `scale=1.6, bump=0.55, bumpdist=1.8` | vết ngón tay, vết dao nặn thấy được trên khối lớn |
| **Đất sét nhân vật** | `scale=0.18, bump=0.3, bumpdist=0.8, thumb=0.35` | chỉ vài vết miết mềm. Bump to sẽ trông như mạng vết nứt (lỗi đã gặp ở vòng 2) |
| Len đan | `knit=1.2, knit_scale=430, scale=0.2` | vân sọc dọc × hàng mũi |
| Rơm | `stretch=(9, 0.3, 1), thumb=0.8, bump=1.0` | sợi rơm chạy theo dốc mái |
| Nước | `rough=0.16, bump=0.45, scale=0.12, bumpdist=6` | gợn nhẹ, phản chiếu mềm, không bóng như gương |
| Mắt, mũi chó | `glossy_black()` | điểm bóng duy nhất trên rối |
| Đèn thực tế | `emissive()` + point light nhỏ | cửa sổ 6, lửa 18 |

Không dùng vật liệu nhựa bóng, kim loại bóng hay kính trong. Mọi thứ đều phải đọc ra là đất sét.

**Ngoại lệ có điều kiện: hồ sơ `macro_F4` (bản 3, sửa nhỏ 20/12/2026).** Đất sét bối cảnh §4 nổi mạng vết nứt to khi trường hẹp (lỗi F-4). Cho phép hồ sơ thay thế `clay(scale=8, bump=0.35, bumpdist=1.0, thumb=0.1)` với ĐỦ ba điều kiện:
1. **Trường W ≤ 170 mm** (W = d × 36 / f, §7). W > 170 mm bắt buộc dùng §4 (hồ sơ "standard").
2. **Chỉ đất sét bối cảnh và đạo cụ** (sàn, tường, đồ gỗ, giấy, bản chèn INS-*). **Không áp cho đất sét nhân vật**, vốn đã có hồ sơ riêng ở bảng trên (`scale=0.18 …`). Góc CU1 có nhân vật (KIT-YOU-C, KIT-KIT-C, W 119,5 mm) thì nền và đạo cụ phía sau dùng macro_F4, nhân vật giữ hồ sơ nhân vật.
3. Vẫn đọc ra là đất sét: không bóng, không phẳng (độ lệch chuẩn vân ≥ 0,64 trên thang khung thử; hồ sơ phẳng bị loại).

Ghi chú: (a) hồ sơ "standard" trong set của Bảo có thêm `thumb 0,25`, §4 gốc không có tham số này; coi là phần của hồ sơ chuẩn. (b) Bảo chuyển bằng `setlib.set_mat_profile('standard'|'macro_F4')`, và `mat_profile_by_angle` trong `set.json` quyết định theo góc. Nguồn số: `visual/khung-thu/bao-dot1/mat/ket_qua_vat_lieu.json` (phương án chọn D_fine).

## 5. Tỉ lệ bối cảnh và nhân vật
- **Dựng theo mét thật của một mô hình bàn:**
  - nhân vật cao **84 mm** (đáy giày → đỉnh tóc; 7–9 cm). Bốn nhân vật còn lại theo hệ số: Dan 1,05, Leo 0,78, Reyes 1,12 (you và Kit 1,00);
  - nhà khoảng 11 cm (nhà pilot, giữ nguyên);
  - bối cảnh **rộng theo bảng set bên dưới** (không còn "0,5–0,7 m");
  - nội thất/kiến trúc tỉ lệ **1:20** (người thật 1,68 m ↔ 84 mm); đồ cầm tay **1:10** (đầu trụ Ø 8,4 mm); ngoại lệ có lý do ghi ở THUOC-DO-CLONE.md mục 9 (máy photocopy 90×70×30 mm, móc áo 60 mm, đồng xu Ø 6 mm…).
- **Bảng set (rộng × sâu × cao tường, mm):** ga ra 1310×820×700 · bếp 930×580×500 · phòng ngủ 890×570×480 · lớp học 1400×900×750 · ngoại cảnh 1680×1150×900 · bàn thí nghiệm tai nạn 640×570×350. Nguồn: THUOC-DO-CLONE.md mục 8 (tính theo trường tại tường sau của góc rộng nhất × 1,05).
- **Nhân vật:**
  - Đầu to: đầu + tóc = 40,9% chiều cao cả người (đầu da / thân riêng = 82%); thân là khối cầu kéo dài; tay chân là trụ có vai và đầu bo tròn.
  - Số đo bộ phận (mm, H = 84): đầu da cao 30,4 · thân cao 37,0 · chân dài 16,1 · vai (pivot) cao 38,7 · tay: pivot vai → đỉnh đầu trụ 27,3 · tay trụ Ø 7,6 · **đầu trụ Ø 8,4** · mắt Ø 3,8 · mũi Ø 7,0.
  - Mắt là hạt đen bóng; mỗi mắt có một lông mày khối nhỏ; mũi tròn; tóc là một mảng đất sét đội lên đầu.
  - Mỗi nhân vật có một màu nhấn riêng, lấy trong bảng màu.
- **Khung xương rối:** root ở chân → pivot thân → pivot đầu; mỗi tay có pivot ở vai. Mọi tư thế chỉ là xoay pivot.
- **Biểu cảm:** thay bộ phận, kiểu stop-motion thật (ví dụ mắt nhắm = scale z về 0,15).
- **Bối cảnh:**
  - Khối nào cũng bo tròn, hơi lồi lõm (`lumpy`); không có cạnh sắc hay đường thẳng tuyệt đối.
  - Luôn có chi tiết sống: cỏ, hoa, dây cờ, khói, đèn ấm.

## 6. Ánh sáng
- **Nắng chính:** `#ffc785`, energy 5, góc 7°, chiếu xiên từ trái và hơi trước, tạo nắng giờ vàng.
- **Fill:** area light lạnh `#cfe0ff`, khoảng 6 W, đặt bên phải trước.
- **Trời:** gradient ấm ở chân trời, ngả lạnh trên cao, strength khoảng 1,1.
- **Ánh đèn thực tế:** mỗi cảnh ít nhất một nguồn (cửa sổ, lửa, đèn bàn…).
- **Chập chờn:** nắng ±1,2% mỗi khung; lửa dao động nhiều hơn.

## 7. Máy quay
- Cảm biến 36 mm ngang (16:9, cao 20,25 mm); công thức: **trường rộng W = d × 36 / f**, **trường cao V = W × 9/16**, **d = W × f / 36** (d = khoảng cách dọc trục máy → chủ thể, mét; f mm). Máy được chuyển động và đổi góc theo §7b (bản 4); rung máy chỉ khi có lực hoặc căng thẳng, theo `visual/CAM-NANG-VFX.md`.
- **Cỡ cảnh định nghĩa bằng phần khung chiều cao nhân vật chiếm φ = H / V:** cận ≥ 100%, trung 35–100%, toàn < 35%. Khung vàng (d = 0,81 m, 50 mm, f/4, W = 582 mm) chiếm 25% khung nên **là cỡ toàn**, không còn gọi "trung".
- **Bảng cỡ chuẩn (H = 84 mm):**

| Mã | Cỡ | W (mm) | V (mm) | φ | d @35 | d @50 | d @85 | d @100 (m) | Giữ nét ±δ (mm) | Dùng cho |
|---|---|---|---|---|---|---|---|---|---|---|
| CU1 | cận | 120 | 67 | 125% | 0,116 | 0,166 | **0,282** | 0,332 | ±8 | ngực lên, 1 nhân vật, ống 85 mm |
| CU2 | trung | 218 | 123 | 68% | 0,212 | 0,303 | **0,516** | 0,607 | ±10 | hai mặt cạnh nhau, 85 mm |
| MS1 | trung | 299 | 168 | 50% | 0,290 | **0,415** | 0,705 | 0,830 | ±14 | toàn thân 1 nhân vật, 50 mm |
| MS2 | trung | 328 | 184 | 46% | 0,318 | **0,455** | 0,773 | 0,910 | ±20 | hai nhân vật + 1-2 đạo cụ, 50 mm |
| WS | toàn | 582 | 327 | 26% | **0,566** | 0,808 | 1,373 | 1,616 | ±40 | = khung vàng; trần cho cử chỉ tư thế |
| WSW | toàn rộng | 896 | 504 | 17% | **0,871** | 1,244 | 2,116 | 2,489 | ±100 | phòng/ngoại cảnh, KHÔNG cử chỉ |
| MAC / MACT | macro | theo vật | | | | | | | ±4 (vật) / ±8 (đầu trụ, tai) | ống 100 mm; trường = rộng vật × 1,1-1,15; không nhân vật hoặc chỉ đầu trụ/tai |

- **Ống kính:** toàn 35–50 mm · trung 50 mm · cận 85 mm · macro 100 mm. **Chọn d theo bảng; khoảng cách từng góc nằm ở `visual/CAM-DIST-CLONE.json` (69 góc Clone).**
- **Khẩu: đủ giữ nét ±δ** (vòng mờ ≤ 2 px tại điểm lệch δ): N ≥ f² · δ / (u · (u − δ) · 0,0375 mm), làm tròn lên 1/3 stop. Ví dụ: cận 85 mm ±8 mm → f/20; trung 50 mm ±14 → f/6,3; toàn 35 mm ±40 → f/4,5; macro 100 mm ±4 mm → f/6,3 (trường 150 mm) đến f/64 (trường 48 mm). Khẩu mặc định của cỡ: toàn f/5,6, trung f/4, cận f/2,8 chỉ khi không cần mắt-mũi nét. **Trần f/64** (Blender không nhiễu xạ; KHUNG THỬ render đúng f/64); cần hơn thì MỞ TRƯỜNG (macro ±4 mm không xuống dưới W = 48 mm).
- **Đo thật EEVEE (Blender 5.2, khung thử):** vòng mờ đo được = **0,85 × công thức** (b = (f²/N) × |s − u| / (u · s) / 36 × 1920 px), 130 điểm, 0,844–0,871. Chủ thể giữ nét ±δ ở khẩu đề xuất đo ≤ 1,13 px trên cả 69 góc.
- **Chiều cao máy:** máy nghiêng xuống đúng 9,4° như khung vàng: **h_cam = cao điểm nhìn + d · sin 9,4°**; điểm nhìn = mắt (cận, 67 mm), 0,5H = 42 mm (trung/toàn), 15 mm (macro đồ nằm sàn) **hoặc chiều cao thật của chủ thể macro (đầu trụ 34-38 mm, tai 63 mm; bản 3)**. `claylib.camera_for(góc, (x, y[, z]))` nhận z để ghi đè. Ví dụ cận d = 0,282 m → h = 113 mm; trung d = 0,415 m → h = 109 mm. Không còn "cao khoảng 0,2 m" cố định.
- **`clip_start`:** Blender mặc định 0,1 m; KHUNG THỬ: mặt phẳng ở d = 0,095 m bị cắt, d = 0,105 m thấy. Quy tắc: **(d − δ) ≥ 105 mm**; `claylib.camera` đã đặt `clip_start` = 0,01 m (bản 3).
- **`bokeh_max_size` EEVEE:** mặc định 100 px chặn vòng mờ ở ~171 px (đo); chỉ ảnh hưởng khẩu f/2,8 ở cận, đặt cao hơn nếu muốn mờ hơn.
- Chuyển động máy: xem §7b. Góc chúc 9,4° là góc mặc định, không còn là góc duy nhất.
- Thumbnail: render still từ chính cảnh ở 2560×1440, sau đó ghép chữ.

## 7b. Máy chuyển động và đổi góc (bản 4, CEO duyệt 24/12/2026)
**Ai lo:** Phòng Hình ảnh giữ vai đạo diễn hình. Storyboard là điểm bắt đầu; Phòng Hình ảnh chủ động đổi góc và thêm cú máy, miễn giữ lời, hành động và liền mạch.

**Lý do trước, cú máy sau.** Mỗi cú phải làm được một trong bốn việc: đi theo hành động, mở ra điều người xem chưa biết, dồn vào cảm xúc, hoặc nối hai không gian. Không nêu được lý do thì để máy đứng yên.

| Cú máy | Dùng khi |
|---|---|
| Đẩy vào chậm | nhân vật hiểu ra, quyết định, câu nói nặng |
| Lùi ra để lộ | trò đùa hoặc cái giá nằm ngoài khung |
| Trượt ngang, đi theo | nhân vật đi, đồ vật chuyển tay |
| Vòng quanh | hai người đối mặt, vật lạ mới xuất hiện |
| Nâng, hạ | từ đồ vật lên mặt người, từ mái xuống sân |
| Đi xuyên (cửa, tường, khe) | nối hai không gian trong một hơi |
| Chuyển nét | đổi người được chú ý mà không cắt |
| Lia nhanh | đổi nhịp hài, chuyển cảnh |

**Đổi góc khi cắt:** thấp ngang mắt đồ chơi, qua vai, trên xuống, góc nhìn nhân vật, phản diện. Hai shot liền nhau cùng nhân vật thì đổi góc ít nhất 30° hoặc đổi cỡ, trừ khung trùng có chủ ý.

**Hai cách quay**
- **Cú lớn:** máy 24 hình/giây, rối vẫn 12 pose/giây, có nhoè chuyển động do máy (màn trập 0,5). Dùng cho xuyên, vòng, trượt nhanh, nâng hạ. Trượt ngang nhanh theo người đi thì rối cũng lên 24 pose/giây trong đoạn đó, tránh giật.
- **Trôi nhẹ:** máy và rối cùng 12 hình/giây. Chỉ dùng khi máy đi chậm (hậu cảnh dịch dưới khoảng 0,5% bề ngang khung mỗi pose); nhanh hơn thì giật, phải chuyển sang cú lớn.

**Luật dựng**
- Khung đầu và khung cuối đều phải đẹp như shot tĩnh. Vào và ra êm, đứng lại ít nhất 0,5 giây trước khi cắt.
- Nét bám đúng chủ thể suốt cú máy. Miệng đang nói phải đọc được.
- Soát mép set, vách thiếu, đồ xuyên máy và `clip_start` ở mọi khung chứ không chỉ khung đầu, giữa, cuối.
- **Giữ yên có chủ ý:** các đoạn im nặng cảm xúc để máy đứng yên. Yên chỉ mạnh khi chung quanh có động.

**Liều lượng mỗi tập (tập khoảng 20 phút):** khoảng 40% thời lượng có máy động, trong đó 10 đến 15 cú lớn, tổng khoảng 100 giây. Cú lớn tốn khoảng bốn lần, trôi nhẹ khoảng hai lần một giây máy tĩnh.

**Quy trình, ánh sáng, môi trường, bảng chấm khung:** `visual/CAM-NANG-DAO-DIEN-HINH.md`.

**Mẫu tham khảo:** `pipeline/clay/demo_may_lien/quay.py` (đường máy qua mốc, nét bám, nhoè chuyển động); phim thử `_dungphim/demo-may-lien/thu-may-lien-v1.mp4`.

## 8. Chuyển động
- **12 pose/giây ("on twos"):** key mọi khung, nội suy hằng (`constant_interp()`), không bao giờ nội suy mượt.
- **Boil** khoảng 0,25 mm / 0,004 rad trên root của rối, kể cả lúc đứng yên. Bối cảnh đứng yên.
- **Giữ pose chính 4–8 khung** để người xem kịp đọc.
- **Có lấy đà và có hãm** trước và sau mỗi động tác.
- **Squash & stretch:** nén 12–18% trước khi nhảy, giãn 8–15% khi trên không.
- **Chớp mắt** 2 khung. **Chu kỳ lặp** (vẫy đuôi, vẫy tay) đổi pose mỗi 2–3 khung.
- **Cử chỉ phải đọc được khi khung nhỏ cỡ thumbnail.** Bài học vòng 1: động tác nâng cốc bị tay che, phải đổi sang vẫy tay. Tay vẫy về phía người được chào.
- **Ngưỡng đọc được (px @1080p; số "floor" là mức CEO đã duyệt ở khung vàng, còn lại CEO chốt 20/12):**
  - cử chỉ TƯ THẾ (vẫy, chỉ cả tay, giơ, cầm): ≥ 3,30 px/mm ⇒ trường **≤ 582 mm** (floor khung vàng);
  - cử chỉ HÌNH ĐẦU TRỤ (nắm, dẹt, chạm, áp tai): đầu trụ Ø ≥ 48 px (12 px ở 1/4 khung) ⇒ trường **≤ 338 mm**;
  - khác biệt dài CURL ↔ FLAT: ≥ 32 px ⇒ trường ≤ 492 mm;
  - mắt Ø ≥ 13 px (3,1 px ở 1/4; floor khung vàng 12,5 px);
  - **chữ cần đọc chỉ ở macro không nhân vật** (hoặc đồ hoạ pop): chữ then chốt (READ_ALWAYS) cao chữ hoa ≥ 45 px ⇒ trường ≤ cao_mm × 1920 / 45; chữ khác ≥ 30 px. **Chữ in-set (có nhân vật trong khung) chỉ là nếp chữ**, không tính là đọc được;
  - sticker/icon pop-in cao ≥ 65 px (6% chiều cao khung);
  - chữ trên vật dọc lớn (thẻ TERMS, giấy nhắn): **chụp từng đoạn**, không dồn cả vật vào một khung.

## 9. Render và xuất
- **Engine EEVEE** (anh chốt 19/12): 1920×1080, 64 mẫu, AgX look "Punchy", exposure +0,15, bật ray tracing màn hình.
- **Xuất:** PNG 12 fps → mp4 24 fps (mỗi pose giữ 2 khung; shot "cú lớn" §7b xuất đủ 24 khung mỗi giây), grain `noise=alls=5`, `vignette=PI/5`, H.264 CRF 20.
- **Ngân sách đo thật** (cảnh cỡ pilot, 1080p, RTX 3060):

| Lần chạy | Giây/khung | Ghi chú |
|---|---|---|
| Đầu tiên | 5,86 | v2: 60 khung trong 352 giây, gồm cả lần biên dịch shader đầu |
| Bộ nhớ shader đã có | 2,20 | v3: 60 khung trong 132 giây |

  - Lập kế hoạch thì dùng số an toàn: số khung × 5,86 giây. Một phút phim ở 12 pose/giây là 720 khung, tối đa khoảng 70 phút; thường gặp khoảng 26 phút.
- **Lệnh:**
  ```
  blender -b -P pipeline/clay/scenes/<cảnh>.py -- --res 1920 1080 --out productions/<video>/shots/<shot>
  ```

## 10. Checklist duyệt hình (G-Hình)
Tick đủ trước khi một shot được tính là xong:
- [ ] Đúng bảng màu; không có màu chói ngoài các họ màu.
- [ ] Không quá sáng (đất sét không bạc thành màu pastel), không bết tối.
- [ ] Chân và đáy vật chạm đất: không lơ lửng, không lún.
- [ ] Mắt nhân vật đọc được khi thu nhỏ còn 320 px (mắt Ø ≥ 13 px ở 1080p ⇒ 2,2 px ở 320 px rộng, mức khung vàng đã duyệt 2,1 px).
- [ ] Cử chỉ chính đọc được trên contact sheet thu nhỏ: trường ≤ 582 mm (tư thế) / ≤ 338 mm (hình đầu trụ).
- [ ] Chữ cần đọc nằm ở macro không nhân vật, chữ hoa ≥ 45 px (then chốt) hoặc ≥ 30 px.
- [ ] Vân đất sét trên nhân vật mềm, không thành mạng vết nứt.
- [ ] Không có tay chân hay bộ phận thò ra kỳ lạ (đã gặp lỗi "ba lô").
- [ ] Có ít nhất một chi tiết sống (khói, cờ, đèn, cỏ) và một nguồn đèn thực tế.
- [ ] Chuyển động on twos: không có đoạn mượt kiểu CG; có boil.
- [ ] Độ sâu trường ảnh: chủ thể nét (vòng mờ tại ±δ ≤ 2 px); hậu cảnh nhoè mềm: **≥ 12 px (cận, trung, macro); ≥ 2,5 px ở cỡ toàn** (WS, WSW; khung thử quét tường sau 4-12H không đạt 12 px). Số đo EEVEE = 0,85 × công thức.
- [ ] Khoảng cách máy khớp `CAM-DIST-CLONE.json` hoặc có lý do; (d − δ) ≥ 105 mm; chiều cao máy theo quy tắc §7.
- [ ] `timing.json` có số đo thật, nằm trong ngân sách của storyboard.
- [ ] Không có asset ngoài; mọi file nguồn đều nằm trong repo.

## 11. Thư mục
- `pipeline/clay/`: claylib dùng chung và cảnh mẫu.
- `productions/<video>/shots/<shot>/`: khung PNG và `timing.json` của từng shot.
- `visual/golden/`: khung chuẩn để so.
- `visual/THUOC-DO-CLONE.md/.json`, `visual/CAM-DIST-CLONE.json`: thước đo chi tiết và khoảng cách máy 69 góc Clone; `visual/khung-thu/`: kết quả khung thử Blender; `visual/_archive/`: bản cũ.

## Lịch sử
- **Bản 4 (24/12/2026):** CEO duyệt máy chuyển động và đổi góc, thêm §7b. Bản trước: `visual/_archive/BO-VISUAL-CHUNG-v3-truoc-may-dong.md`.
- **Bản 3, sửa nhỏ (20/12/2026, Khoa QA V1):** thêm ngoại lệ có điều kiện `macro_F4` ở §4 (W ≤ 170 mm, chỉ bối cảnh/đạo cụ, không nhân vật). Bản trước: `visual/_archive/BO-VISUAL-CHUNG-v3-truoc-F4.md`.
- **Bản 3 (20/12/2026):** nhãn CU2 → trung (Vy v3 Đ3); `claylib` có `clip_start` 0,01 m, `bokeh_max_size` 2000, `camera_for`; điểm nhìn macro theo chủ thể thật (Đợt 0, F-2). Bản 2 ở `visual/_archive/BO-VISUAL-CHUNG-v2.md`.
- **Bản 1 (19/12/2026):** chốt từ pilot "Đảo nhỏ" v3.
  - Ba lỗi của v2 đã sửa: vân nhân vật quá đậm; tay áo phía xa thò ra như ba lô; khói nhỏ.
  - Engine chuyển sang EEVEE theo chỉ đạo của anh.
- **Bản 2 (20/12/2026):** CEO ủy quyền toàn quyền, chọn phương án A cho 11 điểm mâu thuẫn giữa Visual chung bản 1 và rig/khung vàng (chiều cao 84 mm, cỡ theo phần khung, set theo bảng, khẩu đủ nét, ngưỡng px, chữ chỉ ở macro không nhân vật, thẻ chụp từng đoạn, chiều cao máy theo d, hậu cảnh cỡ toàn ≥ 2,5 px sau khi quét khung thử). Bảng thay đổi ở đầu file; bản 1 ở `visual/_archive/BO-VISUAL-CHUNG-v1.md`.
