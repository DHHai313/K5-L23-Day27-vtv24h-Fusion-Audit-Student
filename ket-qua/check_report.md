# Bảng đúng/sai của bộ kiểm tra · Day 27 (Nhánh B)

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | sequence_01 | 1 | | | | | cam03 f8–19 (`1.10 deg`) |
| moving_only | sequence_03 | 1 | | | | | cam05 f0–9 (`moving-static 9.7 px`) |
| size_plausible | sequence_04 | 1 | | | | | track 5 f0–19 (`l=9.50 m`) |
| size_drift | sequence_01 | 1 | | | | | track 3 f10–19 (`+25% vs first frames`) |
| yaw_flip | sequence_03 | 1 | | | | | track 2 f6–9 (`heading jump 180°`) |
| implied_speed | sequence_03 | 2 | | | | | track 4 & track 6 f11–12 (`84 m/s`, nghi ID swap) |
| no_support | sequence_04 | 1 | | | | | track 90 f4–11 (`0 pts`, ghost box) |
| floating_box *(Nhánh B)* | 01–04 | 0 | 0 | 0 | 0 | 0/0 | 0 cờ giả; mọi đáy cuboid thật nằm trong `[-1.90, -1.70] m` |
| iou_2d_3d_low *(Nhánh B)* | sequence_04 | 2 | | | | | track 5 (`best_iou=0.64`) & track 90 (`best_iou=0.04`); 0 cờ giả trên seq 01–03 |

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
