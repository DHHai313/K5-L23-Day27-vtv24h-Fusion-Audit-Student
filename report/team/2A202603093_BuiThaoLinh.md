# Báo cáo cá nhân — BuiThaoLinh-2A202603093

## 1. Thông tin thành viên

- Họ tên: Bùi Thảo Linh
- MSSV: 2A202603093
- Email: 26ai.linhbt@vinuni.edu.vn
- Bí danh & vai trò trong nhóm: P3 — Trưởng QC & Điều phối (phụ trách `TEAM.md`, CVAT `sequence_04`, `ket-qua/qc6.csv`, `ket-qua/decision.md`, giữ giờ qua `timer-lab-27.html`, 5 slide `ket-qua/present.pdf`, `report/team/group_report.md`)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ:
  - Rà soát cột `l_mean` trên cả 4 bảng `ket-qua/track_health_01..04.csv`: `40/41` track có chiều dài trung bình trong khoảng `4.21–4.90 m`, khớp chuẩn với `car_size_range.l = [3.0, 6.0]`, tách biệt hoàn toàn với ngoại lệ `sequence_04 track 5` (`l_mean = 9.50 m`).
  - Thống nhất ngưỡng `no_support_frames: 3` (tương ứng `0.3 s` ở `10 Hz`): `40/41` track thật luôn có `>= 336` điểm LiDAR trên mặt đất mỗi frame, chỉ riêng `sequence_04 track 90` có `0` điểm suốt `8` frame (`f4–11`); giữ `3` frame liên tiếp giúp tránh báo nhầm khi xe bị che khuất thoáng qua.
  - Kiểm soát chất lượng `ket-qua/thresholds.yaml` đảm bảo đủ `6` ngưỡng bắt buộc có `# lý do:` từ phân bố thực tế, giữ nguyên `calib_deg: 0.5`, và chốt chọn Nhánh B cho nhóm.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao):
  - `sequence_04 / frame 5 / track 5 / cam01`: **Đúng** (`size_plausible` và `iou_2d_3d_low`). Cuboid dài tới `l = 9.50 m` (chiều ngang chiếu `155.5 px` so với xe thật `107.7 px`, `IoU = 0.60 < 0.70`, `375` điểm LiDAR, ngoài khung `cam03`) → xác nhận 2 cờ chỉ trong `1` lượt, nguyên nhân `LBL`.
  - `sequence_04 / frame 5 / track 90 / cam01`: **Đúng** (`no_support` và `iou_2d_3d_low`). Cuboid tại `(22.00; -9.00)` nằm ở vùng trống không có xe trên ảnh và `0` điểm LiDAR (`IoU = 0.04 < 0.70`, cách xe gần nhất `158.9 px`) → xác nhận box ma (ghost box) chỉ trong `1` lượt, nguyên nhân `LBL`/`MDL`.
- Một lần đổi ý khi thấy số liệu mới: Ban đầu dự định mở kiểm tra `track 5` và `track 90` của `sequence_04` trên cả ba camera (`cam01`, `cam03`, `cam05`). Khi đối chiếu tọa độ chiếu 2D–3D trước khi tiêu lượt mở ảnh, nhận thấy `track 90` không nằm trong khung hình của `cam03` và `track 5` bị cắt mép phải ảnh `cam03` (`x = 1818..2108 > 1920`). Vì vậy đã chuyển sang mở trực tiếp tại `frame 5 cam01` cho mỗi track (chỉ tốn `2` lượt tổng cho cả `4` cờ trên `sequence_04`), giúp tiết kiệm quỹ xuống còn `16/30` lượt toàn nhóm.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: So sánh độ lệch hình chiếu trung vị (px) giữa **xe đỗ** và **xe chạy** trên cùng một camera và cùng khoảng frame. Lỗi calibration ảnh hưởng như nhau lên cả xe đứng yên lẫn xe chuyển động (như `sequence_01 cam03` f8–19: xe đỗ lệch trung vị `18.7 px`, xe chạy lệch `20.5 px`, cùng nhảy bậc `1.10° > 0.5°` từ frame 8 → `SNS`). Ngược lại, lỗi đồng bộ thời gian hầu như không làm lệch xe đứng yên nhưng khiến xe chạy lệch mạnh theo tốc độ (như `sequence_03 cam05` f0–9: xe đỗ vẫn khớp `1.9 px` — `f5 t5: 1.7 px` — trong khi xe chạy lệch trung vị `12.5 px`, `f5 t8: 21.5 px` → `SNS`/`PRC`).

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` và gốc repo:
  - `TEAM.md`: cập nhật đầy đủ thông tin nhóm `vtv24` (`L2`, Nhánh B), bảng `3` thành viên (xóa dòng STT 4) và mục Ghi nhận T1 frame 0 `sequence_01`.
  - `ket-qua/audit_log.csv` (dòng 12–13): `2` lượt kiểm chứng trực tiếp của `P3` trên `sequence_04` (`f5 cam01 track 5` và `f5 cam01 track 90`), gửi tập trung cho P2 ghi vào nhật ký chung `16/30` lượt.
  - `ket-qua/qc6.csv`: lập đủ `15` dòng (`sequence_01..05 × cam01/cam03/cam05`) khớp `13/13` cờ đã xác nhận và `0` cờ sai với mã nguyên nhân gốc `SNS`/`LBL` và điều kiện rõ ràng.
  - `ket-qua/decision.md`: tổng hợp quyết định bàn giao theo đơn vị nhỏ nhất (`cam03 từ frame 8`, `cam05 f0–9`, `cam01 f12–19`, từng `track_id` lỗi và các camera `Release`) kèm con số bằng chứng và điều kiện mở lại.
  - `ket-qua/present.pdf`: thiết kế 5 slide trình bày (bảng, biểu đồ, sơ đồ; không chứa ảnh dữ liệu/CVAT), trực tiếp phụ trách thuyết trình Slide 5.
  - `report/team/group_report.md` và `report/team/2A202603093_BuiThaoLinh.md`: hoàn thiện báo cáo nhóm và báo cáo cá nhân kèm 3 câu Exit ticket.
- Sử dụng công cụ AI hỗ trợ kỹ thuật: Chỉ dùng hỗ trợ phân tích số liệu CSV/YAML, kiểm tra ràng buộc `labkit` và dàn trang slide/báo cáo (không đưa ảnh dữ liệu vào AI); mọi con số đều được kiểm chứng lại bằng `track_health_01..04.csv`, `audit_log.csv`, `check_report.md` và `python -m labkit --checkpoint submit`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi nhiều khả năng là **lệch đồng bộ thời gian (time-sync)** giữa thời điểm chụp ảnh camera và mốc thời gian của điểm LiDAR/nhãn 3D. Vì xe đỗ không thay đổi vị trí trong khoảng chênh lệch `Δt`, hình chiếu cuboid vẫn ôm sát thân xe trên ảnh; ngược lại, xe đang chạy đã dịch chuyển một quãng tỷ lệ với vận tốc `v · Δt` nên hộp chiếu bị lệch khỏi xe. Mã nguyên nhân gốc phù hợp là **`SNS`** (lệch đồng bộ ở phần cứng/cảm biến) hoặc **`PRC`** (lệch ghép timestamp trong quy trình xử lý dữ liệu).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: `sequence_05` là tập kiểm tra độc lập (hold-out) dùng để đo khả năng tổng quát hóa của bộ quy tắc QC trên dữ liệu mới. Nếu chỉnh sửa ngưỡng sau khi đã xem kết quả hoặc lỗi của `sequence_05`, bộ ngưỡng sẽ bị khớp ép theo dữ liệu kiểm tra (overfitting / data leakage), khiến kết quả đánh giá bị sai lệch và không phản ánh đúng hiệu quả thực tế khi áp dụng cho các đợt thu thập sau.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân phổ biến là: (1) **Nhầm / tráo ID (ID swap)** giữa hai phương tiện ở gần nhau qua hai frame liên tiếp khiến `track_id` bị gán nhảy sang chiếc xe khác (`LBL`), hoặc (2) **Gán nhầm vị trí cuboid đột biến / nối sai track qua khoảng mất dấu** (`LBL` hoặc `PRC`). Chỉ cần mở **1 lượt ảnh CVAT tại frame xảy ra bước nhảy** trên camera thấy rõ track đó: nếu cuboid mang `track_id` này đang ôm gọn một chiếc xe khác gần kề (trong khi chiếc xe cũ đã đổi sang ID khác) thì đó là **ID swap**; nếu cuboid nhảy vào khoảng trống hoặc bám sai đối tượng thì là lỗi đặt/nối cuboid.
