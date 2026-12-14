# Bảng đúng/sai của bộ kiểm tra · Day 27 (Nhánh B)

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | sequence_01 | 1 | 1 | 1 | 0 | 1/1 | cam03 f8–19 (`1.10 deg`, đối chứng t4 đỗ `19.8 px` vs t7 chạy `20.5 px`) |
| moving_only | sequence_03 | 1 | 1 | 1 | 0 | 1/1 | cam05 f0–9 (`moving-static 9.7 px`, đối chứng t5 đỗ `1.7 px` vs t8 chạy `21.5 px`) |
| size_plausible | sequence_04 | 1 | 1 | 1 | 0 | 1/1 | track 5 f0–19 (`l=9.50 m`, `IoU=0.60` trên cam01) |
| size_drift | sequence_01 | 1 | 1 | 1 | 0 | 1/1 | track 3 f10–19 (`+25% vs first frames`, `l=5.44 m` vs `4.35 m` trên cam01) |
| yaw_flip | sequence_03 | 1 | 1 | 1 | 0 | 1/1 | track 2 f6–9 (`heading jump 180°`, `0.0°` vs `-180.0°` trên cam01) |
| implied_speed | sequence_03 | 2 | 2 | 2 | 0 | 2/2 | track 4 & track 6 f11–12 (`84 m/s`, xác nhận ID swap trên cam01) |
| no_support | sequence_04 | 1 | 1 | 1 | 0 | 1/1 | track 90 f4–11 (`0 pts`, ghost box trên cam01) |
| floating_box *(Nhánh B)* | 01–04 | 0 | 0 | 0 | 0 | 0/0 | 0 cờ giả; mọi đáy cuboid thật nằm trong `[-1.90, -1.70] m` |
| iou_2d_3d_low *(Nhánh B)* | sequence_04 | 2 | 2 | 2 | 0 | 2/2 | track 5 (`best_iou=0.64`) & track 90 (`best_iou=0.04`); 0 cờ giả trên seq 01–03 |
| **Tổng (`sequence_01..04`)** | **01–04** | **10** | **10** | **10** | **0** | **10/10** | Đã xem 100% cờ báo (nhiều hơn tối thiểu 3 cờ/luật nếu ≥ 3) |

## Xác nhận thêm cho sequence sạch & Hold-out (`audit_log.csv`)

- **Quỹ lượt mở ảnh đã dùng:** `16/30` lượt toàn nhóm (`sequence_01`: 3, `sequence_02`: 2, `sequence_03`: 5, `sequence_04`: 2, `sequence_05`: 4; mỗi `(seq, track_id)` chỉ mở `1` lượt `<= 3`).
- **Xác thực `sequence_02` sạch (2 lượt):** Mở tại `f1 cam03` (nơi có gai nhiễu đơn frame `4.48 px`) cho xe đỗ `track 4` (`1.1 px`, `IoU=0.96`, `l=4.21 m`, `369 pts`) và xe chạy `track 7` (`8.1 px` đơn frame, `IoU=0.91`, `l=4.48 m`, `580 pts`, chạy song song `track 9` cách `1.28 m` không chồng box) — xác nhận `sequence_02` sạch `100%`, không bỏ sót lỗi.
- **Hold-out `sequence_05` (`3/3` cờ đúng, 4 lượt):**
  - `calib_step` (`cam01` f12–19, `0.75 deg`): đối chứng ở `f15 cam01` thấy cả xe đỗ `track 4` (`13.6 px`, `IoU=0.76`) và xe chạy `track 7` (`12.8 px`, `IoU=0.70`) cùng lệch sang trái trong khi `cam03` (`1.7–2.3 px`) và `cam05` (`1.4–1.6 px`) khớp; toàn đoạn f12–19 trên `cam01` xe đỗ trung vị `13.40 px` ≈ xe chạy `12.41 px` → **`SNS`**.
  - `implied_speed` (`track 3` `95 m/s` & `track 8` `91 m/s` tại f14–15): mở `f15 cam05` xác nhận `track 3` nhảy từ xe đỗ `(18.91, -6.07)` sang xe chạy `(13.63, 1.77, IoU=0.96)` còn `track 8` nhảy ngược về xe đỗ `(18.88, -6.05, IoU=0.97)` → **ID swap (`LBL`)**.
- **Tổng hợp Precision toàn bộ (`sequence_01..05`):** `13/13` cờ báo đã xem đều đúng (`10/10` ở `seq 01–04` và `3/3` ở `seq 05`).

## Sequence sạch và điều chỉnh ngưỡng

- **Sequence sạch:** `sequence_02` (0 cờ ở cả 8 luật: 6 luật mặc định + 2 luật Nhánh B).
- **Ngưỡng đã điều chỉnh theo dữ liệu sạch:**
  - `sequence_02` có gai nhiễu đơn frame ở `cam03` f1 (`moving - static = 4.48 px`) và `cam05` f1 (`4.32 px`), đồng thời không có lỗi lệch kéo dài (`max_deg <= 0.24°`, 3 frame liên tiếp `moving - static < 2.5 px`). Do đó đặt `moving_px: 5.5` kèm `calib_min_frames: 3` để loại hoàn toàn cờ giả trên `sequence_02` nhưng vẫn bắt rõ lỗi đồng bộ `sequence_03 cam05` (`6.3–13.8 px`).
  - `sequence_02` có 2 xe chạy đi sát nhau ở khoảng cách `1.28 m` (track 7 & 9, f0–6), nên nhóm **không** dùng luật chồng lấn 2D đơn giản mà chọn cặp luật Nhánh B `floating_box` (`ground_tol_m: 0.3`) và `iou_2d_3d_low` (`iou_2d_3d_min: 0.70`, vì min IoU của `sequence_02` là `0.87`), đạt 0 cờ giả trên `sequence_02`.
  - Mọi bước di chuyển thường trên 41 track `<= 14.07 m/s`, còn ID swap đạt `84.4–84.5 m/s`; chỉnh `v_max_car_ms: 35` và `moving_speed_ms: 2.0` (nằm giữa xe đỗ `<= 0.75 m/s` và xe chạy `>= 6.77 m/s`).

## Phân biệt đồng bộ và calibration (số liệu xe đỗ vs xe chạy · Nhánh B)

- **Calibration (`SNS`) — `sequence_01`, `cam03`, frame 8–19:** xe đỗ lệch trung vị **18.7 px** (vd. track 4 f10: `19.8 px`), xe chạy lệch trung vị **20.5 px** (vd. track 7 f10: `20.5 px`). Cả hai nhóm cùng nhảy bậc ~19–20 px (`1.10° > 0.5°`) từ frame 8 rồi giữ nguyên, trong khi `cam01` và `cam05` bình thường (`~2.0–2.4 px`).
- **Đồng bộ thời gian (`SNS`/`PRC`) — `sequence_03`, `cam05`, frame 0–9:** xe đỗ khớp ảnh với trung vị **1.9 px** (toàn chuỗi `2.08 px`), trong khi xe chạy lệch trung vị **12.5 px** (f0–9; vd. track 10 `58.3–108.4 px`, track 8 `9.6–118.5 px`). Chỉ xe chạy bị lệch, trong khi `cam01` và `cam03` bình thường (`~1.7–2.2 px`).

### Bảng độ lệch hình chiếu trung vị (px) xe đỗ và xe chạy theo từng camera

| Sequence | Camera | Xe đỗ trung vị (px) | Xe chạy trung vị (px) | Chênh (Chạy − Đỗ, px) | Đoạn bất thường | Kết luận sơ bộ |
| :--- | :--- | ---: | ---: | ---: | :--- | :--- |
| `sequence_01` | `cam01` | 2.41 | 2.01 | −0.40 | — | Bình thường |
| `sequence_01` | `cam03` | 15.84 | 13.28 | −2.57 | f8–19: đỗ 18.7 px, chạy 20.5 px | Calibration (`SNS`) |
| `sequence_01` | `cam05` | 2.44 | 2.15 | −0.29 | — | Bình thường |
| `sequence_02` | `cam01` | 1.70 | 2.31 | +0.61 | — | Bình thường |
| `sequence_02` | `cam03` | 1.60 | 3.06 | +1.46 | — | Bình thường |
| `sequence_02` | `cam05` | 2.07 | 2.50 | +0.43 | — | Bình thường |
| `sequence_03` | `cam01` | 2.19 | 1.71 | −0.48 | — | Bình thường |
| `sequence_03` | `cam03` | 2.05 | 2.23 | +0.17 | — | Bình thường |
| `sequence_03` | `cam05` | 2.08 | 9.59 | +7.51 | f0–9: đỗ 1.9 px, chạy 12.5 px | Đồng bộ (`SNS`/`PRC`) |
| `sequence_04` | `cam01` | 2.58 | 2.09 | −0.50 | — | Bình thường |
| `sequence_04` | `cam03` | 1.79 | 2.92 | +1.12 | — | Bình thường |
| `sequence_04` | `cam05` | 3.08 | 2.31 | −0.78 | — | Bình thường |
