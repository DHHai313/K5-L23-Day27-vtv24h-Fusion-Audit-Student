# Báo cáo cá nhân — DinhHongHai-2A202603096

## 1. Thông tin thành viên

- Họ tên: Đinh Hồng Hải
- MSSV: 2A202603096
- Email: 26ai.haidh3@vinuni.edu.vn
- Bí danh & vai trò trong nhóm: P1 — Chủ repo, Người chạy lệnh, Trưởng kỹ thuật & Ngưỡng (`labkit`, `fusion_checks_l2.py`, `thresholds.yaml`, `lock-d27`, chạy hold-out `sequence_05`)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ:
  - Giữ nguyên `calib_deg: 0.5` theo tiêu chí lô.
  - `calib_min_frames: 3` và `moving_px: 5.5`: dựa trên phân bố `sequence_02` (sạch) có gai nhiễu đơn frame ở `cam03` f1 (`4.48 px`) và `cam05` f1 (`4.32 px`), còn `sequence_03` `cam05` lỗi đồng bộ có chênh lệch `moving - static` từ `6.3–13.8 px` (trung vị `9.7 px`) suốt 10 frame liên tiếp (`f0–9`).
  - `moving_speed_ms: 2.0`: trên 41 track của 4 sequence, 25 track đỗ có `speed_ms <= 0.75 m/s` và 16 track chạy có `speed_ms >= 6.77 m/s`; đặt `2.0 m/s` nằm giữa khe trống.
  - `size_cv: 0.05`: 38/41 track có `size_cv = 0.0`, 2 track đổi ID (`seq03` t4, t6) có `0.0208–0.0210`, duy nhất `seq01` track 3 bị size drift đạt `0.1111` (dài tăng 25% từ f10).
  - `v_max_car_ms: 35`: mọi bước di chuyển bình thường trên 41 track có vận tốc `<= 14.07 m/s`, còn ID swap ở `seq03` (t4, t6, f11→12) đạt `84.4–84.5 m/s`; đặt `35 m/s` gấp ~2.5× tốc độ thực để nhạy hơn với ID swap ở hold-out.
  - Bổ sung 2 luật Nhánh B trong `scripts/fusion_checks_l2.py`: `floating_box` (`ground_tol_m: 0.3`, vì mọi đáy box thật đều nằm trong `[-1.90, -1.70] m`, lệch tối đa `0.10 m` quanh `-1.8 m`) và `iou_2d_3d_low` (`iou_2d_3d_min: 0.70`, vì mọi track bình thường đều có best IoU 2D–3D `>= 0.85`, còn `seq04` t5 là `0.64` và ghost t90 là `0.04`).
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao):
  - `sequence_01` / frame `10` / `cam03` / `track 4` (xe đỗ) & `track 7` (xe chạy): cờ **`calib_step` ĐÚNG** (`SNS`, `~1.10 deg`) vì trên `cam03` cả xe đỗ (`19.8 px` sang trái, `IoU=0.70`) và xe chạy (`20.5 px` sang trái, `IoU=0.56`) đều lệch tương đương nhau, trong khi `cam01` khớp (`1.3–1.7 px`).
  - `sequence_01` / frame `15` / `cam01` / `track 3` *(ngoài khung `cam03`)*: cờ **`size_drift` ĐÚNG** (`LBL`) vì chiều dài cuboid tăng lên `l = 5.44 m` so với `4.35 m` lúc đầu (`+25.1%`), hộp chiếu rộng hơn thân xe `20.7 px` dù `380` điểm LiDAR vẫn gọn.
  - Hold-out `sequence_05` / frame `15` / `cam01` / `track 4` (xe đỗ lệch `13.6 px`, `IoU=0.76`) & `track 7` (xe chạy lệch `12.8 px`, `IoU=0.70`): cờ **`calib_step` ĐÚNG** (`SNS`, `~0.75 deg`) trong khi `cam03` (`1.7–2.3 px`) & `cam05` (`1.4–1.6 px`) khớp.
- Một lần đổi ý khi thấy số liệu mới: Ban đầu dự định thêm luật phát hiện hai cuboid chồng lấn 2D cho Nhánh B và đặt `moving_px` thấp hơn (`~3–4 px`). Khi kiểm tra số liệu của `sequence_02` (sequence sạch), thấy có hai xe chạy đi sát nhau ở khoảng cách `1.28 m` (f0–6) và gai `moving - static = 4.48 px` tại 1 frame đơn lẻ (`cam03` f1). Do đó đã đổi sang giữ `moving_px: 5.5` kèm `calib_min_frames: 3`, và chọn cặp luật `floating_box` + `iou_2d_3d_low` để đạt 0 cờ giả trên `sequence_02`.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: So sánh độ lệch hình chiếu (px) của **xe đỗ** và **xe chạy** trên cùng camera, cùng đoạn frame. Nếu cả xe đỗ lẫn xe chạy đều lệch cùng một khoảng và nhảy bậc từ một frame (như `sequence_01` `cam03` f8–19: xe đỗ trung vị `18.7 px`, xe chạy `20.5 px`, ~`1.10°`) → lỗi **calibration (`SNS`)**. Nếu xe đỗ vẫn khớp (`~1.9 px`) nhưng chỉ xe chạy lệch mạnh theo hướng di chuyển (`~12.5 px` trung vị ở `sequence_03` `cam05` f0–9, xe nhanh lệch tới `58–118 px`) → lỗi **đồng bộ thời gian (`SNS`/`PRC`)**.

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` và `scripts/`:
  - `ket-qua/track_health_01.csv` … `ket-qua/track_health_04.csv` (chạy `labkit --health` và phân tích phân bố 41 track).
  - `ket-qua/thresholds.yaml` (chốt đầy đủ ngưỡng Nhánh B kèm `# lý do:` từ phân bố 4 sequence).
  - `scripts/fusion_checks_l2.py` (bổ sung 2 luật Nhánh B `floating_box` và `iou_2d_3d_low`).
  - `ket-qua/audit_log.csv` (5 lượt xác nhận của `P1` ở dòng 2–4 cho `sequence_01` và dòng 14–15 cho hold-out `sequence_05`).
  - `ket-qua/flags_01.csv` … `ket-qua/flags_04.csv` (chạy bộ kiểm tra; đã hoàn tất cột `checked`/`correct` khớp `10/10` với `audit_log.csv`).
  - `ket-qua/flags_holdout.csv` (chạy đúng 1 lần trên `sequence_05` sau khi gắn tag `lock-d27`, không sửa ngưỡng: bắt 3 cờ — `calib_step` trên `cam01` f12–19 `0.75 deg` [xe đỗ 13.40 px ≈ xe chạy 12.41 px → `SNS`], và `implied_speed` trên `track 3` `95 m/s` + `track 8` `91 m/s` tại f14→15 [ID swap → `LBL`], 0 cờ giả).
- Sử dụng công cụ AI hỗ trợ kỹ thuật: Chỉ sử dụng trên mã nguồn và số liệu bảng/JSON (không đưa ảnh vào); đã tự kiểm tra lại bằng `tests/test_labkit.py`, `labkit --checkpoint` và đối chiếu trực tiếp trên CVAT local.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi nhiều khả năng là **lệch đồng bộ thời gian (time-sync)** giữa ảnh camera và dữ liệu LiDAR/nhãn 3D, vì xe đỗ không đổi vị trí trong khoảng trễ `Δt` nên vẫn khớp, còn xe đang chạy đã đi thêm một đoạn `v · Δt` khiến hộp chiếu lệch khỏi thân xe. Mã nguyên nhân gốc là **`SNS`** (lệch đồng bộ từ cảm biến) hoặc **`PRC`** (lệch đồng bộ trong quy trình xử lý/ghép timestamp).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để giữ tính khách quan của tập kiểm tra độc lập (hold-out) và tránh hiện tượng **overfitting / rò rỉ dữ liệu đánh giá (data leakage)**. Nếu chỉnh ngưỡng sau khi đã xem kết quả `sequence_05`, độ chính xác đo được sẽ bị thổi phồng giả tạo và không phản ánh đúng khả năng tổng quát hóa của bộ auto-QC trên dữ liệu mới chưa từng thấy.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân có thể là: (1) **Đổi ID (ID swap)** giữa hai xe gần nhau giữa hai frame liền kề khiến một `track_id` nhảy tức thời sang vị trí xe khác (mã `LBL`), hoặc (2) **Cuboid bị đặt sai vị trí đột biến / nối nhầm track qua khoảng mất dữ liệu** (mã `LBL` hoặc `PRC`). Chỉ cần mở **1 lượt CVAT tại frame chuyển tiếp** (ví dụ frame `t` so với `t-1` của đúng `track_id` đó trên camera thấy rõ khu vực): nếu tại frame mới cuboid đang ôm khít một chiếc xe khác (và xe cũ đang mang ID khác) thì là **ID swap**; nếu cuboid nhảy vào chỗ trống/ôm sai vật hoặc nhảy qua khoảng thiếu frame thì là lỗi đặt box sai / nối track lỗi.
