# Kho Asset chung · BOB BRO MEDIA (v1.1, 20/12/2026: thêm thước chuẩn theo Visual chung bản 2)

Mọi asset Phòng Hình ảnh tạo ra (nhân vật, quần áo, tóc, biểu cảm, props, bối cảnh, hiệu ứng) PHẢI nằm ở đây, dùng lại cho mọi video. Không asset nào chỉ sống trong file .blend của một video.

## Cấu trúc
```
kho-asset/
  INDEX.json              # danh mục máy đọc được, mọi asset một dòng (do tool sinh, không sửa tay)
  characters/<char_id>/
    base/                 # thân + da + khung xương (rig) + khớp nối, KHÔNG có tóc, quần áo
    hair/                 # mỗi kiểu tóc một file .blend (hair_<tên>)
    outfits/              # mỗi bộ quần áo một file (top_, bottom_, shoes_, outer_), khớp rig base
    accessories/          # kính, balo, mũ, đồng hồ…
    faces/                # bộ mặt: mắt, miệng, lông mày theo biểu cảm (đổi được, không dựng lại thân)
    sheet.png             # ảnh tổng hợp (turnaround + biểu cảm) để soát mắt
    character.json        # khai báo: rig, kích thước (BẮT BUỘC có H_mm, hand_d_mm), màu, ghép lớp mặc định
  expressions/            # sticker/icon biểu cảm tái dùng (dấu hỏi, mồ hôi, tim, ZZZ, giọt nước mắt, "!"…), dựng bằng đất sét
  props/<prop_id>/        # .blend + preview.png + prop.json
  sets/<set_id>/          # bối cảnh: .blend + preview theo góc chuẩn + set.json (điểm đặt máy, đèn)
  kits/<kit_id>/          # bộ module ghép phim trường (nhà, cây, xe…): 1 .blend nhiều module + <id>.json có danh sách modules + preview.png
  fx/                     # hiệu ứng đất sét: khói bông, bụi, tia sáng, nước, lửa…
```
Mỗi asset có `<id>.json` đi kèm: `id, type, name, version, tags, used_in[], depends_on[], license/source ("self-made"), created, author, notes`.

## Quy tắc
1. **Tách lớp bắt buộc cho nhân vật:** thân/da, tóc, quần áo (từng món), phụ kiện, mặt/biểu cảm là các file riêng, ghép bằng parent/collection theo rig chung. Đổi áo, tóc, mặt không phải dựng lại thân.
2. **Khung xương chung:** mọi nhân vật cùng loại dùng một rig chuẩn (cùng tên xương), để đồ và tóc đổi qua lại, và để hai nhân vật cùng khung xương (như "you" và Kit) khác nhau bằng tóc/áo/mặt.
3. **Biểu cảm hai tầng:** (a) bộ mặt thay được (mắt/miệng/mày), (b) sticker/icon biểu cảm nổi trên đầu, dựng bằng đất sét, tái dùng cho mọi nhân vật.
4. **Không asset ngoài:** chỉ Claude Code + Blender/Godot, đất sét theo BO-VISUAL-CHUNG.md. Ghi `source: self-made`.
5. **Đặt tên:** `char_<tên>_<lớp>_<biến thể>_v<n>` (vd `char_you_hair_messy_v1`, `prop_photocopier_v1`, `set_garage_night_v1`). Không ghi đè bản cũ: tăng version, cũ vào `_old/`.
6. **Dựng một lần dùng nhiều lần:** trước khi dựng mới, tra INDEX.json. Dựng mới phải ghi lý do trong asset-list của video.
7. **Đăng ký ngay khi xong:** asset chưa có trong INDEX.json coi như chưa tồn tại. Tool: `python kho-asset/tools/index_assets.py` (quét json, kiểm thiếu file, thiếu preview, đặt tên sai).
8. **Soát mắt:** mỗi asset có preview render đúng góc chuẩn trong palette/ánh sáng của Visual chung; đối chiếu visual/golden/.

## Thước chuẩn (từ Visual chung bản 2, nguồn `visual/THUOC-DO-CLONE.md` / `.json`)
- **`character.json` bắt buộc có `H_mm` và `hand_d_mm`** (đáy giày → đỉnh tóc; Ø đầu trụ). Chuẩn: you/Kit `H_mm` 84,0 · `hand_d_mm` 8,4; Dan 88,2 · 8,9; Leo 65,5 · 6,6; Reyes 94,1 · 9,5 (hệ số 1,00/1,05/0,78/1,12 so với H = 84). Nhân vật mới khai hệ số so với 84 mm. Rig pilot đo 83,6 mm, giữ nguyên.
- **Tỉ lệ đạo cụ/set:** nội thất và kiến trúc **1:20** (người thật 1,68 m ↔ 84 mm); đồ cầm tay **1:10** (đầu trụ Ø 8,4 mm gấp 2 lần bàn tay thật ở 1:20); đồ chơi nhỏ gấp ×4-×5 theo mục 9 của THUOC-DO-CLONE.md; ngoại lệ có lý do (máy photocopy 90×70×30 mm, móc áo 60 mm cao ≤ tầm giơ 66 mm, mặt bàn ≤ vai 38,7 mm). Kích thước từng đạo cụ Clone: THUOC-DO-CLONE.md mục 9 (`props.rows` trong `.json`). `prop.json` ghi `size_mm` (rộng, sâu, cao) và `scale_rule` (`1:20` / `1:10` / `exception: <lý do>`).
- **Set:** `set.json` ghi `size_mm` (rộng × sâu × cao tường) theo bảng mục 8 (ga ra 1310×820×700, bếp 930×580×500, phòng 890×570×480, lớp 1400×900×750, ngoại cảnh 1680×1150×900, bàn thí nghiệm 640×570×350) và `cam_dist_m` theo `visual/CAM-DIST-CLONE.json`.
- **Preview asset (QA mắt):** render ở d và ống theo cỡ trong bảng §7 Visual chung (nhân vật: CU1 85 mm d = 0,282 m, khẩu f/20; toàn thân: MS1 50 mm d = 0,415 m, f/6,3), `clip_start` 0,01 m.
- **Chữ trên đạo cụ:** bản chèn (insert) dùng cho macro không nhân vật; bản in-set chỉ là nếp chữ. Chữ hoa chèn cao ≥ 3 × bump bối cảnh (1,08 mm).
