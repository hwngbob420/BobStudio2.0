# Tập 3 · Lệnh ghép và bảng kiểm bản cuối

Dài phải đúng **1449,50 giây = 24:09,50**, 220 shot: 219 shot theo khoá giọng (hết ở 23:59,50) cộng nền kết S21-08 dài 10 giây. S21-08 không có trong khoá giọng và shots.json; mốc của nó ở `tap3/giong/shot-them.json`, lệnh ghép tự nối vào sau S21-07 và dừng nếu thiếu clip. Clip S01 đến S17 đủ 181, đúng độ dài. Còn thiếu 39: S18 (15), S19 (8), S20 (8), S21 (8, kể cả S21-08).

## 1. Ban ngày: đủ clip chưa (vài giây, nhẹ)

```bash
cd C:/BobStudio2.0/pipeline/hau-ky
TAP=ep03 python -X utf8 dung/san_sang.py
```

Báo clip thiếu, sai độ dài, và **clip chưa soát tiếng** (quay lại sau lần soát cuối). Soát xong shot nào thì ghi shot đó:

```bash
TAP=ep03 python -X utf8 dung/san_sang.py --da-soat S17-02,S17-04
```

rồi xoá shot đó khỏi dòng "Đặt tạm" ở đầu `am/cue-ep03.txt`.

## 2. Sau 19h: ghép

```bash
bash dung/chot.sh ep03 -v1
```

Tự làm: kiểm đủ clip (thiếu thì dừng ngay), trộn cả tập, soát tiếng, phụ đề, bảng mốc, ghép, soát phim. Ra `_dungphim/lam-lai/tap3/tron/tap3-ghep-v1.mp4`. Bản sau đặt `-v2`, không đè bản cũ. Lần đầu chậm hơn vì clip 12 khung/giây được nhân đôi khung sang 24.

## 3. Bảng kiểm

| Mục | Đạt khi | Xem ở |
|---|---|---|
| Thứ tự shot | "đúng cả", 220 shot, 34.788 khung | soat_phim dòng 1 |
| Độ dài | hình và tiếng cùng 1449,50 giây | dòng cuối ghep_canh |
| **Nền kết** | phim kết thúc bằng S21-08, đủ 10 giây, từ 23:59,50 đến 24:09,50 | mắt, và soat_phim dòng 1 |
| Chuyển sang nền kết | S21-07 giữ hết nhịp im rồi nốt cuối ngân dứt, nhạc mới vào (1 giây sau khi sang S21-08), nhạc tắt hẳn đúng lúc hết phim; không tiếng động | tai |
| Khung đen | "không"; chỉ S01-01 và S01-02 được đen (máy chui qua gạch), mỗi shot dưới 0,9 giây | soat_phim dòng 2 |
| Đứng hình trên 1,5 giây | xem tay từng chỗ báo; giữ yên có chủ ý thì được (S21-08 gần như đứng, có thể bị báo) | soat_phim dòng 2 |
| Độ to | -14 LUFS, lệch tối đa 0,5; đỉnh không quá -1 dBTP | soat_phim dòng 3 |
| Tiếng lệch hình | dưới 5 ms ở cả 5 chỗ; không có khoảng câm | soat_phim dòng 3 |
| Khớp miệng | khung to thì miệng mở, khung lặng thì khép; nhìn hết các bảng `mieng-tap3-*.png` | mắt |
| Bốn cú va | S07-08, S15-10, S17-17 (hai cú): đều "không đè lời" | soat dòng VA |
| Bảy chỗ im | hạ từ 9 dB trở lên | soat dòng IM |
| Nhạc | S17-01 đến S19-03 không nhạc; riêng S17-01 còn đuôi ngân -52 dB, coi như tắt | soat dòng LỌT |
| Lời bị che | câu nào trên 25% thì nghe lại chỗ đó | soat |
| Phụ đề | 0 mục chồng, 0 mục trên 24 ký tự/giây, dài nhất 44 | phu_de |
| Tiếng khớp hình | tám shot quay lại đêm 25/12 đã soát lại; S18 đến S21 đã đặt theo hình | cue-ep03.txt |

Phụ đề đã chạy thử 25/12: 723 mục, đạt cả ba. Lệnh ghép chưa chạy với hình thật của tập 3.
