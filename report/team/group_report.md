# Báo cáo nhóm · Day 27

## 1. Thông tin nhóm

- Tên nhóm: `vtv24` (`K5-L2-DAY27-vtv24-FusionAudit`)
- Nhánh thực hiện: B
- Danh sách thành viên, MSSV và phân công vai: xem [TEAM.md](../../TEAM.md)

## 2. Tóm tắt ngưỡng và kết quả kiểm định

- Bảng ngưỡng đã khóa tại tag `lock-d27` (`3351f08`): xem [thresholds.yaml](../../ket-qua/thresholds.yaml) — giữ nguyên `calib_deg: 0.5`, thiết lập 6 ngưỡng chuẩn (`calib_min_frames: 3`, `moving_px: 5.5`, `moving_speed_ms: 2.0`, `size_cv: 0.05`, `yaw_jump_deg: 120`, `v_max_car_ms: 35`, `no_support_frames: 3`) dựa trên phân bố `41` track từ `track_health_01..04.csv`, và bổ sung 2 luật Nhánh B trong `scripts/fusion_checks_l2.py` là `floating_box` (`ground_tol_m: 0.3`) và `iou_2d_3d_low` (`iou_2d_3d_min: 0.70`).
- Bảng đúng/sai bộ kiểm tra và tách calibration vs đồng bộ: xem [check_report.md](../../ket-qua/check_report.md):
  - Kết quả xác nhận trên `sequence_01..04`: `10/10` cờ đúng (`0` cờ sai); `sequence_02` (sequence sạch) đạt `0` cờ ở cả `8` luật và được kiểm chứng trực tiếp trên CVAT tại `f1 cam03` (`1.1 px` ở xe đỗ `t4`, `IoU=0.91` ở xe chạy `t7`).
  - Phân biệt calibration vs đồng bộ bằng bảng trung vị px xe đỗ và xe chạy theo từng camera: `sequence_01 cam03` f8–19 có xe đỗ `18.7 px` ≈ xe chạy `20.5 px` (`calib_step 1.10 deg`, `SNS`); `sequence_03 cam05` f0–9 có xe đỗ khớp `1.9 px` (`f5: 1.7 px`) nhưng xe chạy lệch `12.5 px` (`f5 t8: 21.5 px`, `moving_only 9.7 px`, `SNS`/`PRC`).
- Quỹ lượt mở ảnh đã dùng: `16 / 30` lượt (chi tiết trong [audit_log.csv](../../ket-qua/audit_log.csv); `sequence_01`: 3, `sequence_02`: 2, `sequence_03`: 5, `sequence_04`: 2, `sequence_05`: 4; mỗi `(seq, track_id)` chỉ dùng `1` lượt `<= 3`).

## 3. Kết quả sequence kiểm tra (sequence 05)

Tóm tắt cờ phát hiện trong [flags_holdout.csv](../../ket-qua/flags_holdout.csv) (chạy đúng 1 lần trên `sequence_05` sau tag `lock-d27` ở commit `89a578f`, không sửa ngưỡng) và xác nhận bằng `4` lượt CVAT (`3/3` cờ đúng, tổng precision toàn buổi `13/13`):

- `calib_step` trên `cam01` (f12–19): `0.75 deg` (`> 0.5°`); đối chứng tại `f15 cam01` thấy xe đỗ `track 4` lệch `13.6 px` (`IoU=0.76`) ≈ xe chạy `track 7` lệch `12.8 px` (`IoU=0.70`) trong khi `cam03` (`1.7–2.3 px`) & `cam05` (`1.4–1.6 px`) khớp → lỗi calibration **`SNS`**.
- `implied_speed` trên `track 3` (`95 m/s`) & `track 8` (`91 m/s`) tại f14–15: kiểm tra `f15 cam05` xác nhận `track 3` nhảy từ xe đỗ `(18.91; -6.07)` sang xe chạy `(13.63; 1.77, IoU=0.96)` còn `track 8` nhảy ngược về xe đỗ `(18.88; -6.05, IoU=0.97)` → lỗi ID swap **`LBL`**.
- `cam03` và `cam05` (ngoài `track 3, 8`) sạch hoàn toàn (`0` cờ camera).

## 4. Quyết định bàn giao và điều kiện

Tổng hợp quyết định theo đơn vị nhỏ nhất (chi tiết trong [qc6.csv](../../ket-qua/qc6.csv) và [decision.md](../../ket-qua/decision.md)):

- **Các đơn vị `Rework` kèm điều kiện:**
  - `sequence_01 cam03` f8–19 (`SNS`): hiệu chuẩn lại ngoại tham số `<= 0.5°`.
  - `sequence_01 track 3` f10–19 (`LBL`): chỉnh lại kích thước cuboid về đúng thân xe (`~4.35 m`).
  - `sequence_03 cam05` f0–9 (`SNS`/`PRC`): đồng bộ lại timestamp `cam05`–LiDAR.
  - `sequence_03 track 2` f6–9 (`LBL`) & `track 4, 6` f11–12 (`LBL`): đảo lại yaw `180°` cho `t2` và gán lại đúng ID cho `t4/t6`.
  - `sequence_04 track 5` f0–19 (`LBL`) & `track 90` f4–11 (`LBL`/`MDL`): sửa chiều dài `t5` (`9.50 m`) và xóa box ma `t90`.
  - `sequence_05 cam01` f12–19 (`SNS`) & `track 3, 8` f14–15 (`LBL`): hiệu chuẩn lại `cam01` `<= 0.5°` và sửa ID swap `t3/t8`.
- **Các đơn vị `Release`:** toàn bộ `sequence_02` (`cam01, cam03, cam05`), `cam05` của `seq01`, `cam03` của `seq03`, `cam03/cam05` của `seq04`, `cam03` của `seq05` và phần còn lại của các camera khác sau khi tách sửa riêng các track lỗi nêu trên.

## 5. Tổng hợp đóng góp và phần nâng cao (nếu có)

- Chi tiết đóng góp cá nhân và Exit ticket nằm trong từng tệp:
  - [2A202603096_DinhHongHai.md](2A202603096_DinhHongHai.md) (P1)
  - [2A202603046_VuVanDang.md](2A202603046_VuVanDang.md) (P2)
  - [2A202603093_BuiThaoLinh.md](2A202603093_BuiThaoLinh.md) (P3)
- Trình bày 5 slide tại [present.pdf](../../ket-qua/present.pdf) (chỉ dùng bảng, biểu đồ và sơ đồ, không dán ảnh dữ liệu hay ảnh chụp CVAT).
- Phần cộng điểm **Xưởng tính năng CVAT** (tùy chọn, +10): 3 thẻ đề xuất và số đo trước/sau tại [cvat_features.md](../../ket-qua/cvat_features.md), công cụ chạy thật ghép Thẻ 1 + Thẻ 2 tại [cvat_doctor.py](../../ket-qua/tinh-nang/cvat_doctor.py) và bảng điều khiển tĩnh [doctor_dashboard.html](../../ket-qua/tinh-nang/doctor_dashboard.html) (rút `80` xuống `25` frame cần chú ý, giảm `68.8%`, chẩn đoán đúng `12/12` camera trên `sequence_01..04`, tốn `0` lượt mở ảnh).
