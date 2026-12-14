# Kế hoạch triển khai & Phân công công việc · Lab Day 27 (Nhóm 3 người)

> **Môn / Bài:** AI20K · K5 · Day 27 — Kiểm định hợp nhất Camera–LiDAR (`Fusion Audit`)  
> **Quy mô nhóm:** 3 thành viên (tối ưu gộp từ 5 vai gốc trong tài liệu)  
> **Thời lượng:** 180 phút (2 mốc cứng: **Phút 80** gắn tag `lock-d27`, **Phút 135** khóa bài)  
> **Thang điểm:** 100 điểm chính ([RUBRIC.md](K5-L23-Day27-vtv24h-Fusion-Audit-Student/RUBRIC.md)) + tối đa 10 điểm cộng Xưởng tính năng CVAT ([ngay-27/nang-cao-cvat.md](K5-L23-Day27-vtv24h-Fusion-Audit-Student/ngay-27/nang-cao-cvat.md))

---

## 1. Cảnh báo quan trọng cho nhóm 3 người & thiết lập repo

Trước khi bắt đầu, cả nhóm cần nắm **3 lưu ý kỹ thuật sống còn**:

1. **Cảnh báo từ `labkit/__main__.py` đối với nhóm 3 người:**
   - Trong `labkit/__main__.py` (dòng 98–99), công cụ tự kiểm tra đang đặt cứng điều kiện `len(mssvs) < 4`, nên khi chạy `python -m labkit --checkpoint <mốc>`, hệ thống sẽ báo:
     > `✗ TEAM.md: mới đọc được 3 MSSV hợp lệ trong bảng thành viên (cần nhóm 4–5 người)`
   - **Cách xử lý:** **Tuyệt đối không điền MSSV giả** (vì `labkit` sẽ bắt lỗi thiếu file báo cáo cá nhân của MSSV đó) và **không tự ý sửa `labkit/__main__.py`** khi chưa có đồng ý của Coach. Hãy **báo Coach xác nhận nhóm 3 người ngay ở phút 0–10**. Mỗi lần chạy `labkit --checkpoint`, đảm bảo chỉ còn duy nhất thông báo `< 4 MSSV` này và **0 lỗi nào khác**.
   - Trong `TEAM.md`, nhớ **xóa hẳn dòng STT 4** trong bảng thành viên (không để lại dấu `...`, nếu không sẽ bị báo thêm lỗi placeholder).
2. **Đổi tên repo fork đúng chuẩn nộp bài:**
   - Hiện tại repo local đang trỏ tới `https://github.com/DHHai313/K5-L23-Day27-vtv24h-Fusion-Audit-Student.git`.
   - Theo `SUBMISSION.md`, chủ repo (**Đinh Hồng Hải**) cần đổi tên repo trên GitHub thành chế độ **Public** đúng định dạng:
     ```text
     K5-<Level>-DAY27-<TenNhom>-FusionAudit
     ```
     *(Ví dụ: `K5-L2A-DAY27-N01-FusionAudit` — thay `<Level>` theo lớp Coach công bố và `<TenNhom>` viết liền, không dấu)*, sau đó mời 2 thành viên còn lại làm **Collaborator**.
3. **Quy định bảo mật & Git:**
   - Không bao giờ commit `data/`, file `.zip`, ảnh `.jpg`/`.png`, `.pcd`/`.bin`, ảnh chụp màn hình CVAT (kể cả trong `present.pdf`), hay mật khẩu CVAT.
   - Zip đóng gói cho CVAT luôn ghi ra ngoài repo (`../d27-cvat/`).
   - Nếu gói dữ liệu của Coach có thư mục `coach/`, dừng ngay và báo Coach.

---

## 2. Cơ cấu phân vai cho 3 thành viên

Nguyên tắc gộp 5 vai gốc (*Trưởng guideline, Người chạy lệnh, Trưởng nhật ký, Trưởng QC, Điều phối*) thành **3 vai rõ chủ sở hữu file** nhằm tránh conflict Git và cân bằng khối lượng qua cả 6 chặng:

| Bí danh | Thành viên | MSSV | Vai trò gộp | Máy CVAT phụ trách | File sở hữu chính (Single Owner) |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **P1** | **Đinh Hồng Hải** | `2A202603096` | **Chủ repo · Người chạy lệnh · Trưởng kỹ thuật & Ngưỡng** *(kiêm quản lý Git/tag `lock-d27`, chạy Hold-out)* | `sequence_01` + `sequence_05` (hold-out) | `ket-qua/track_health_01..04.csv`, `ket-qua/thresholds.yaml`, `ket-qua/flags_01..04.csv`, `ket-qua/flags_holdout.csv`, `scripts/fusion_checks_l2.py` *(nếu lên nhánh B/C)*, `report/team/2A202603096_DinhHongHai.md` |
| **P2** | *(Điền họ tên TV2)* | *(Điền MSSV)* | **Trưởng nhật ký · Phân tích bộ kiểm tra** *(người duy nhất ghi `audit_log.csv`, giữ quỹ 30 lượt, viết `check_report.md`)* | `sequence_02` + `sequence_03` | `ket-qua/audit_log.csv`, `ket-qua/check_report.md`, `ket-qua/cvat_features.md` *(nếu làm điểm cộng)*, `report/team/<MSSV_TV2>_<HoTenTV2>.md` |
| **P3** | *(Điền họ tên TV3)* | *(Điền MSSV)* | **Trưởng QC · Điều phối** *(giữ giờ, điền Phiếu QC 6, viết Quyết định, làm 5 slide & Báo cáo nhóm)* | `sequence_04` | `TEAM.md`, `ket-qua/qc6.csv`, `ket-qua/decision.md`, `ket-qua/present.pdf`, `report/team/group_report.md`, `report/team/<MSSV_TV3>_<HoTenTV3>.md` |

> **Quy tắc vận hành 3 máy CVAT:** Mỗi sequence chỉ tạo task CVAT trên **1 máy** đã phân công để tiết kiệm thời gian build/upload. Khi cần xem cờ của sequence nào thì xem trên máy giữ sequence đó (hoặc share màn hình). **Chỉ P2 được phép nhập dòng vào `ket-qua/audit_log.csv`** — P1 và P3 mở ảnh xong phải đọc ngay `seq, frame, track_id, cam, reviewer (P1/P3), reason, finding` để P2 ghi tập trung, đảm bảo không vượt quỹ.

---

## 3. Chiến lược chọn nhánh & phân bổ ngân sách 30 lượt mở ảnh

### 3.1. Chiến lược chọn nhánh (A → B → Điểm cộng)
- **Mục tiêu sàn (bắt buộc đúng giờ):** Hoàn thành trọn vẹn **Nhánh A** (chỉnh 6 ngưỡng có lý do từ phân bố + xác nhận cờ đúng chuẩn + tách calibration/đồng bộ bằng xe đỗ/xe chạy + QC 6 & Quyết định chặt chẽ) → chắc ~85–90/100 điểm.
- **Mục tiêu tối ưu cho nhóm 3 người (khuyến nghị):** Lên **Nhánh B** ở đầu T3 (sau khi chốt ngưỡng phút 40):
  - **P1** viết thêm **2 luật mới** trong `scripts/fusion_checks_l2.py` từ khuôn `rule_template()` (ví dụ: *cuboid lơ lửng trên mặt đất > 0.3 m* và *hai cuboid chồng nhau trên mặt phẳng XY* hoặc *số điểm LiDAR rơi đột ngột*). Kiểm tra không báo cờ sai trên sequence sạch.
  - **P2** bổ sung **bảng độ lệch trung vị (px) của xe đỗ và xe chạy theo từng camera** vào `ket-qua/check_report.md`.
- **Điểm cộng (+10 · Xưởng tính năng CVAT):** Chỉ kích hoạt ở phút 105–125 nếu toàn bộ hồ sơ chính 100 điểm đã chắc chắn hoàn tất trước phút 115. Gợi ý chọn thẻ nhẹ, hiệu quả cao: **⭐ Đèn tín hiệu camera** hoặc **⭐⭐ Bác sĩ xe đỗ / xe chạy** (P1 viết script vào `ket-qua/tinh-nang/`, P2 viết 3 thẻ & số đo trước/sau vào `ket-qua/cvat_features.md`).

### 3.2. Kế hoạch tiêu quỹ 30 lượt mở ảnh (Bắt buộc giữ dự phòng cho `sequence_05`)
- **Giới hạn cứng:** Tổng **≤ 30 lượt** cả nhóm (gồm cả `sequence_05`), tối đa **3 lượt/track**, tối đa **10 lượt/sequence**.
- **Định mức chia ngân sách khuyến nghị:**
  - `sequence_01` (P1): **5–6 lượt** *(lưu ý: frame 0 làm quen ở T1 không tính lượt)*
  - `sequence_02` (P2): **5–6 lượt**
  - `sequence_03` (P2): **5–6 lượt**
  - `sequence_04` (P3): **5–6 lượt**
  - **Tổng T3 (seq 01–04): Tối đa 22–24 lượt.**
  - **Dự phòng T4 (`sequence_05` Hold-out): Để dành tối thiểu 6–8 lượt!**
- **Nguyên tắc ăn điểm tối đa (20 điểm Rubric):**
  - Với **mỗi luật** có cờ báo, phải mở xác nhận **≥ 3 cờ** (hoặc tất cả nếu luật báo < 3 cờ).
  - Ưu tiên mở ảnh để **so 1 xe đỗ + 1 xe chạy cùng camera, cùng đoạn frame** nhằm tách chắc chắn lỗi **Calibration (`SNS`)** khỏi lỗi **Đồng bộ (`SNS`/`PRC`)**.
  - Mở lại ảnh đã từng mở không tốn thêm lượt.

---

## 4. Lộ trình triển khai chi tiết theo 180 phút

### Giai đoạn 0 · Chuẩn bị trước buổi học
- **P1 (Hải):**
  - Đổi tên repo fork trên GitHub thành `K5-<Level>-DAY27-<TenNhom>-FusionAudit` (chế độ `public`), cập nhật remote local (`git remote set-url origin ...`), mời P2 & P3 làm Collaborator.
  - Cài thư viện: `python -m pip install -r requirements.txt`.
  - Kiểm máy & CVAT local (`≥ v2.84.0`, nếu cũ hơn chạy `bash scripts/upgrade_cvat.sh <thư-mục-cvat>`): `python check_setup.py`.
- **P2 & P3:**
  - Clone repo fork nhóm bằng HTTPS, cài `requirements.txt`, kiểm tra CVAT local `http://localhost:8080` đạt `≥ v2.84.0`.
  - Chốt tên nhóm (`<TenNhom>`), Level, email & MSSV để điền ngay khi vào giờ.

---

### Chặng T1 · Ba nhân chứng & Khởi động (Phút 0–15)
*Mục tiêu: Hoàn tất `TEAM.md`, xác nhận nhóm 3 người với Coach, dựng sẵn CVAT cho cả 4 sequence, nhận diện 3 nhân chứng ở frame 0 `sequence_01`.*

| Thành viên | Công việc cụ thể | Đầu ra |
| :--- | :--- | :--- |
| **P1 (Hải)** | 1. Giải nén `day27_practice.zip` vào `data/`.<br>2. Chạy `python check_setup.py --data data --cvat-url http://localhost:8080`.<br>3. Đóng gói & đẩy CVAT cho `sequence_01` (`D27-<NHOM>-seq01`).<br>4. Mở frame 0 `seq01` (bật `cam01/03/05`) để cả 3 quan sát 1 xe đỗ + 1 xe chạy.<br>5. Phút 13: Chạy `python -m labkit --checkpoint team` & báo Coach xác nhận nhóm 3 người. | CVAT `seq01` chạy có chiếu cuboid; xác nhận mốc `team` |
| **P2** | 1. Giải nén `day27_practice.zip` vào `data/`.<br>2. Đóng gói & đẩy sẵn task CVAT cho `sequence_02` và `sequence_03` trên máy P2.<br>3. Cùng P1/P3 xem frame 0 `seq01` và chốt nhận xét "nhân chứng nào bất đồng". | CVAT `seq02`, `seq03` sẵn sàng cho T3 |
| **P3** | 1. Mở `docs/lab/timer-lab-27.html` để canh giờ.<br>2. Điền đầy đủ `TEAM.md` (thông tin nhóm, bảng 3 thành viên — xóa dòng 4, mục T1 frame 0 `seq01`), commit & push.<br>3. Giải nén `data/` và đóng gói/đẩy sẵn task CVAT cho `sequence_04` trên máy P3. | `TEAM.md` hoàn chỉnh; CVAT `seq04` sẵn sàng cho T3 |

---

### Chặng T2 · Sức khỏe track & Chọn ngưỡng (Phút 15–40)
*Mục tiêu: Xuất 4 file `track_health_01..04.csv`, đọc phân bố cả 4 sequence, chốt 6 ngưỡng có `# lý do:` vào `ket-qua/thresholds.yaml`.*

| Thành viên | Công việc cụ thể | Đầu ra |
| :--- | :--- | :--- |
| **P1 (Hải)** | 1. Chạy `python -m labkit --health sequence_01..04` tạo 4 file CSV.<br>2. Copy `templates/thresholds.yaml` sang `ket-qua/thresholds.yaml`.<br>3. Đọc phân bố cột `size_cv`, `max_yaw_jump_deg`, `speed_ms` (để xét `v_max_car_ms`) trên cả 4 sequence.<br>4. Phút 32–38: Tổng hợp thống nhất cả nhóm, điền số + `# lý do:` vào `ket-qua/thresholds.yaml` (giữ nguyên `calib_deg: 0.5`), chạy `python -m labkit --checkpoint thresholds`. | `ket-qua/track_health_01..04.csv`, `ket-qua/thresholds.yaml` qua checkpoint |
| **P2** | 1. Mở 4 file `track_health_01..04.csv` bằng Excel/Sheets.<br>2. Sắp xếp giảm dần `median_residual_px` và đối chiếu `speed_ms` để tìm chỗ gãy cho `moving_px`, `moving_speed_ms`, `calib_min_frames`.<br>3. Lập nhanh danh sách camera/track nghi ngờ calib hoặc đồng bộ để ưu tiên soi ở T3. | Đề xuất ngưỡng `calib_min_frames`, `moving_px`, `moving_speed_ms` kèm số liệu phân bố |
| **P3** | 1. Đọc cột `l_mean` trên 4 sequence để kiểm tra `car_size_range`, thống nhất `no_support_frames`.<br>2. Rà soát đảm bảo 100% 6 ngưỡng đều có lý do dựa trên phân bố (không đặt sát trung vị, không đổi `calib_deg: 0.5`).<br>3. Chốt nhánh thực hiện của nhóm (A hay B) lúc phút 38–40. | Kiểm soát chất lượng `thresholds.yaml` & đồng hồ phút 40 |

---

### Chặng T3 · Chạy bộ kiểm tra, Xác nhận cờ & Khóa ngưỡng `lock-d27` (Phút 40–80)
*Mục tiêu: Xuất `flags_01..04.csv`, xác nhận cờ trong quỹ ≤ 24 lượt (để dành 6–8 lượt cho seq05), hoàn thiện `audit_log.csv` & `check_report.md`, gắn tag **`lock-d27`** đúng phút 80.*

| Thành viên | Công việc cụ thể | Đầu ra |
| :--- | :--- | :--- |
| **P1 (Hải)** | 1. Phút 40–44: Chạy `scripts/fusion_checks_l2.py` trên `sequence_01..04` → `ket-qua/flags_01..04.csv`. Kiểm tra có sequence nào "sạch" nhưng bị nhiều cờ sai không → nếu có, cùng nhóm tinh chỉnh ngưỡng và báo P2 ghi vào `check_report.md`.<br>2. *(Nếu lên Nhánh B — phút 45–58)*: Viết 2 luật mới trong `scripts/fusion_checks_l2.py` từ `rule_template()`, chạy lại kiểm không báo sai trên sequence sạch.<br>3. Phút 45–68: Mở CVAT kiểm cờ của `sequence_01` (~5–6 lượt), đọc thông tin cho P2 ghi `audit_log.csv`.<br>4. Phút 68–76: Điền cột `checked=yes`, `correct=yes|no` vào cả 4 file `ket-qua/flags_01..04.csv` khớp với `audit_log.csv`.<br>5. **Phút 77–80 (MỐC CỨNG 1):** Gộp file từ P2 & P3, chạy `python -m labkit --checkpoint flags`, commit `TEAM.md` & `ket-qua/`, tạo & push **`git tag lock-d27`**. | `ket-qua/flags_01..04.csv` đã điền `checked`/`correct`; tag `lock-d27` trên GitHub đúng phút 80 |
| **P2** | 1. Copy `templates/audit_log.csv` & `templates/check_report.md` vào `ket-qua/`.<br>2. Phân bổ mẫu kiểm: đảm bảo **mỗi luật ≥ 3 cờ** được mở (hoặc tất cả nếu ít hơn).<br>3. Mở CVAT kiểm cờ của `sequence_02` & `sequence_03` (~10–12 lượt), đặc biệt so **xe đỗ vs xe chạy** lấy số px trung vị.<br>4. **Ghi tập trung mọi lượt mở ảnh của cả 3 người** vào `ket-qua/audit_log.csv` (đủ `track_id`, `reason`, `finding`; kiểm quỹ ≤ 24 lượt sau T3).<br>5. Phút 68–76: Hoàn thiện `ket-qua/check_report.md` (bảng precision dạng `"đúng/đã xem"`, ghi sequence sạch & chỉnh ngưỡng, số px xe đỗ vs xe chạy, thêm bảng trung vị theo camera nếu Nhánh B), push cho P1 trước phút 77. | `ket-qua/audit_log.csv`, `ket-qua/check_report.md` |
| **P3** | 1. Mở CVAT kiểm cờ của `sequence_04` (~5–6 lượt), báo thông tin cho P2 ghi `audit_log.csv`.<br>2. Ghi nhận sẵn phân loại họ lỗi (`calib`, `sync`, `size_drift`, `yaw_flip`, `ID swap`, `ghost`) và mã gốc (`LBL`/`MDL`/`SNS`/`PRC`) cho `sequence_01..04` để sẵn sàng vào T5.<br>3. Phút 72–77: Soát chéo `audit_log.csv` ↔ `flags_01..04.csv` ↔ `check_report.md` trước khi P1 gắn tag `lock-d27`. Nhắc đồng hồ đúng phút 75 & 78. | Dữ liệu xác nhận `seq04`; bản nháp phân loại nguyên nhân gốc seq 01–04 |

---

### Chặng T4 · Sequence kiểm tra Hold-out `sequence_05` (Phút 80–95)
*Mục tiêu: Chạy **đúng 1 lần** trên `sequence_05` với ngưỡng đã khóa ở `lock-d27` (KHÔNG chỉnh ngưỡng), dùng phần quỹ ảnh còn lại để xác nhận cờ quan trọng.*

| Thành viên | Công việc cụ thể | Đầu ra |
| :--- | :--- | :--- |
| **P1 (Hải)** | 1. Giải nén `day27_holdout_seq05.zip` vào `data/sequence_05`.<br>2. Chạy **đúng 1 lần**: `python scripts/fusion_checks_l2.py --seq data/sequence_05 --thresholds ket-qua/thresholds.yaml --out ket-qua/flags_holdout.csv`.<br>3. Chạy `python -m labkit --checkpoint holdout`.<br>4. Nếu có cờ cần kiểm mắt & còn quỹ (6–8 lượt): build + push task CVAT `sequence_05`, mở xem cùng P2, cập nhật `checked`/`correct` vào `flags_holdout.csv`. | `ket-qua/flags_holdout.csv` qua checkpoint |
| **P2** | 1. Phối hợp với P1 chọn các cờ ưu tiên nhất trong `flags_holdout.csv` để soi bằng quỹ dự phòng.<br>2. Cập nhật lượt mở của `sequence_05` vào `ket-qua/audit_log.csv` (đảm bảo tổng toàn buổi ≤ 30 lượt, seq05 ≤ 10 lượt, mỗi track ≤ 3 lượt). | `ket-qua/audit_log.csv` bản hoàn chỉnh cuối cùng |
| **P3** | 1. Copy `templates/qc6.csv` & `templates/decision.md` vào `ket-qua/`.<br>2. Tranh thủ 15 phút T4 điền trước 12 dòng `qc6.csv` (4 seq × 3 cam) và bảng `decision.md` cho `sequence_01..04`. | Bản nháp 80% của `qc6.csv` & `decision.md` |

---

### Chặng T5 · Nguyên nhân gốc, Phiếu QC 6, Quyết định, Slide & Báo cáo (Phút 95–135)
*Mục tiêu: Hoàn thiện toàn bộ hồ sơ nộp (`qc6.csv`, `decision.md`, `present.pdf`, `group_report.md`, 3 báo cáo cá nhân kèm Exit ticket), qua `labkit --checkpoint submit` trước phút 135.*

| Thành viên | Công việc cụ thể | Đầu ra |
| :--- | :--- | :--- |
| **P1 (Hải)** | 1. Phút 95–108: Chốt bảng tóm tắt số liệu cho Slide 1 (ngưỡng + lý do) & Slide 4 (kết quả `sequence_05`), chuyển cho P3.<br>2. *(Tùy chọn, chỉ làm nếu cả nhóm kịp tiến độ)*: Phút 105–120 code 1 tính năng nhỏ vào `ket-qua/tinh-nang/` (chạy ≤ 5 dòng lệnh trên seq 01–04).<br>3. Phút 115–125: Viết báo cáo cá nhân `report/team/2A202603096_DinhHongHai.md` (đủ 4 mục & 3 câu Exit ticket, xóa sạch dấu `...`).<br>4. **Phút 128–135 (MỐC CỨNG 2):** Pull/gộp toàn bộ bài của P2 & P3, chạy `python -m labkit --checkpoint submit`, kiểm `git status --short` không rò dữ liệu, commit & push bản cuối lên `origin/main`, kiểm tra link fork ở cửa sổ ẩn danh. | `report/team/2A202603096_DinhHongHai.md`; toàn bộ repo đạt mốc `submit` lúc phút 135 |
| **P2** | 1. Phút 95–108: Chốt số liệu Slide 2 (1 cờ đúng + 1 cờ sai + precision) & Slide 3 (tách calibration vs đồng bộ bằng số px xe đỗ/xe chạy), chuyển cho P3.<br>2. Phút 108–118: Đối chiếu chéo `qc6.csv` & `decision.md` của P3 với `flags` + `audit_log` (đảm bảo mọi nhận định có con số, mã gốc hợp lệ `LBL`/`MDL`/`SNS`/`PRC`, không mâu thuẫn). *(Nếu làm điểm cộng: hoàn thiện 3 thẻ + số đo trước/sau trong `ket-qua/cvat_features.md`)*<br>3. Phút 118–128: Viết báo cáo cá nhân `report/team/<MSSV_TV2>_<HoTenTV2>.md` (kèm 3 câu Exit ticket), push lên repo trước phút 128. | `report/team/<MSSV_TV2>_<HoTenTV2>.md`; kiểm chéo số liệu QC 6 |
| **P3** | 1. Phút 95–110: Hoàn thiện 15 dòng `ket-qua/qc6.csv` (`sequence_01..05 × cam01/03/05`; đoạn chưa kiểm ghi `sync_signature=chua_kiem`, `verdict=Hold`, ghi rõ `condition`) và `ket-qua/decision.md` theo **đơn vị nhỏ nhất** (vd: *cam03 từ frame 8*, *track 5*).<br>2. Phút 110–122: Làm 5 slide (xuất `ket-qua/present.pdf`, chỉ bảng/biểu đồ/sơ đồ, **không dán ảnh dữ liệu/CVAT**) + viết `report/team/group_report.md`.<br>3. Phút 122–128: Viết báo cáo cá nhân `report/team/<MSSV_TV3>_<HoTenTV3>.md` (kèm 3 câu Exit ticket), push lên repo trước phút 128. | `ket-qua/qc6.csv`, `ket-qua/decision.md`, `ket-qua/present.pdf`, `report/team/group_report.md`, `report/team/<MSSV_TV3>_<HoTenTV3>.md` |

---

### Chặng T6 · Trình bày, Chất vấn & Nộp LMS (Phút 135–180)
- **Trình bày 6 phút** (chia đều 3 người, mỗi kết luận nêu đúng con số & trỏ được về dòng trong file):
  - **P1 (Hải) — 2 phút:** Slide 1 *(Ngưỡng & lý do từ phân bố)* + Slide 4 *(Kết quả Hold-out `sequence_05`)*. *(Nếu có điểm cộng CVAT: chạy demo trực tiếp tối đa 2 phút trong tổng 6 phút).*
  - **P2 — 2 phút:** Slide 2 *(1 cờ đúng, 1 cờ sai, Precision dạng đúng/đã xem)* + Slide 3 *(Phân biệt Calibration vs Đồng bộ bằng so sánh xe đỗ/xe chạy có số px)*.
  - **P3 — 2 phút:** Slide 5 *(Quyết định Release/Hold/Rework theo đơn vị nhỏ nhất & điều kiện mở lại)*.
- **Chất vấn 3 phút:** Khi nhóm đối ứng hỏi, trả lời thẳng bằng con số trong `check_report.md` / `audit_log.csv` / `qc6.csv`. Đoạn nào nhóm chưa kiểm thì trả lời trung thực **"chưa kiểm"** (đúng với Rubric).
- **Nộp LMS (Cả 3 thành viên bắt buộc tự nộp):**
  - Mỗi người tự đăng nhập tài khoản LMS cá nhân và nộp **URL fork công khai chung** của nhóm (`https://github.com/DHHai313/K5-<Level>-DAY27-<TenNhom>-FusionAudit`) trước hạn `GMT+7` (*ca sáng: trước 23h59 cùng ngày; ca chiều/tối: trước 11h59 hôm sau*, hoặc theo thông báo của Coach).

---

## 5. Cẩm nang hành động riêng cho Đinh Hồng Hải (`2A202603096` · Vai P1)

### 5.1. Checklist việc Hải phải tự tay làm
- [ ] **Trước buổi:** Đổi tên repo GitHub sang `K5-<Level>-DAY27-<TenNhom>-FusionAudit` (`public`), cập nhật `git remote set-url`, mời P2 & P3 làm Collaborator; chạy `python -m pip install -r requirements.txt` và `python check_setup.py`; kiểm CVAT local `≥ v2.84.0`.
- [ ] **T1 (0–15′):** Giải nén `day27_practice.zip` vào `data/`, chạy kiểm setup, đóng gói & đẩy CVAT cho `sequence_01`, mở frame 0 cùng nhóm xem 3 nhân chứng, chạy `python -m labkit --checkpoint team` & báo Coach xác nhận nhóm 3 người.
- [ ] **T2 (15–40′):** Xuất 4 file `track_health_01..04.csv`, đọc phân bố `size_cv` / `max_yaw_jump_deg` / `speed_ms`, chốt & ghi `ket-qua/thresholds.yaml` (giữ `calib_deg: 0.5`, đủ 6 dòng `# lý do:`), chạy `python -m labkit --checkpoint thresholds`.
- [ ] **T3 (40–80′):** Chạy `fusion_checks_l2.py` ra `flags_01..04.csv`; *(nếu Nhánh B: viết thêm 2 luật từ `rule_template()`)*; mở CVAT soi cờ `sequence_01` (~5–6 lượt) báo P2 ghi `audit_log.csv`; điền `checked`/`correct` vào `flags_01..04.csv`; **đúng phút 80** chạy `--checkpoint flags`, commit và push tag **`lock-d27`**.
- [ ] **T4 (80–95′):** Giải nén `day27_holdout_seq05.zip` vào `data/`, chạy **1 lần duy nhất** `fusion_checks_l2.py` → `ket-qua/flags_holdout.csv`, chạy `--checkpoint holdout`; nếu còn quỹ lượt thì dựng task CVAT `sequence_05` soi cờ và điền `checked`/`correct`.
- [ ] **T5 (95–135′):** Cung cấp số liệu Slide 1 & Slide 4 cho P3; *(nếu kịp giờ: làm 1 tính năng nhỏ vào `ket-qua/tinh-nang/`)*; tự viết báo cáo cá nhân **`report/team/2A202603096_DinhHongHai.md`** (đủ 4 mục + 3 câu Exit ticket, xóa sạch dấu `...` và `HoVaTen-MSSV`); **phút 130** gộp bài cả nhóm, chạy `python -m labkit --checkpoint submit`, kiểm `git status`, push bản cuối & kiểm tra mở URL repo bằng cửa sổ ẩn danh.
- [ ] **T6 (135–180′):** Trình bày Slide 1 & Slide 4 (2 phút), tham gia trả lời chất vấn, và **tự nộp URL repo fork công khai lên LMS bằng tài khoản cá nhân**.

### 5.2. Bộ lệnh PowerShell sẵn dùng cho máy của Hải (chạy từ thư mục gốc repo)

```powershell
# --- CHUẨN BỊ (đổi lại URL sau khi rename repo trên GitHub) ---
git remote set-url origin https://github.com/DHHai313/K5-<Level>-DAY27-<TenNhom>-FusionAudit.git
python -m pip install -r requirements.txt
python check_setup.py

# --- T1 (0-15'): Kiểm dữ liệu + Đẩy CVAT sequence_01 ---
python check_setup.py --data data --cvat-url http://localhost:8080
python scripts/build_cvat_task.py --seq data/sequence_01 --out ../d27-cvat/seq01.zip
python scripts/push_cvat_labels.py create --seq data/sequence_01 --zip ../d27-cvat/seq01.zip --group <TenNhom> --host http://localhost:8080 --user <tai-khoan-cvat>
python -m labkit --checkpoint team

# --- T2 (15-40'): Bảng sức khỏe track + Ngưỡng ---
foreach ($s in "01","02","03","04") { python -m labkit --health "sequence_$s" }
Copy-Item templates\thresholds.yaml ket-qua\thresholds.yaml
# (Chỉnh sửa ket-qua\thresholds.yaml, giữ calib_deg: 0.5, điền đủ 6 '# lý do:')
python -m labkit --checkpoint thresholds

# --- T3 (40-80'): Chạy bộ kiểm tra + Khóa tag lock-d27 lúc phút 80 ---
foreach ($s in "01","02","03","04") {
  python scripts/fusion_checks_l2.py --seq "data/sequence_$s" --thresholds ket-qua/thresholds.yaml --out "ket-qua/flags_$s.csv"
}
# (Sau khi cả nhóm soi CVAT, P2 đẩy audit_log.csv & check_report.md, Hải điền checked/correct vào flags_01..04.csv)
python -m labkit --checkpoint flags
git add TEAM.md ket-qua
git commit -m "khoa nguong day 27"
git tag lock-d27
git push origin HEAD
git push origin lock-d27

# --- T4 (80-95'): Chạy Hold-out sequence_05 ĐÚNG 1 LẦN ---
python scripts/fusion_checks_l2.py --seq data/sequence_05 --thresholds ket-qua/thresholds.yaml --out ket-qua/flags_holdout.csv
python -m labkit --checkpoint holdout
# (Tùy chọn nếu dùng quỹ lượt dự phòng mở xem seq05 trên CVAT)
python scripts/build_cvat_task.py --seq data/sequence_05 --out ../d27-cvat/seq05.zip
python scripts/push_cvat_labels.py create --seq data/sequence_05 --zip ../d27-cvat/seq05.zip --group <TenNhom> --host http://localhost:8080 --user <tai-khoan-cvat>

# --- T5 (95-135'): Tạo báo cáo cá nhân & kiểm mốc cuối ---
Copy-Item report\team\MSSV_HoTen.md report\team\2A202603096_DinhHongHai.md
# (Điền xong báo cáo cá nhân + pull/gộp bài P2, P3)
python -m labkit --checkpoint submit
git status --short
git add TEAM.md ket-qua report scripts
git commit -m "hoan tat ho so day 27"
git push origin HEAD
```

---

## 6. Bảng tra cứu nhanh mã nguyên nhân & quyết định (dùng chung cho cả nhóm)

| Tình huống quan sát được | Chữ ký nhận diện | Mã nguyên nhân chấp nhận | Quyết định gợi ý |
| :--- | :--- | :---: | :--- |
| **Lệch Calibration** | Cả xe đỗ & xe chạy đều lệch cùng mức (px) trên 1 camera, nhảy bậc từ frame `F` rồi giữ nguyên (`0.5° ≈ 9 px` ở tâm ảnh với `fx = 1000 px`) | `SNS` | `Rework` đúng *"camXX từ frame F"*, điều kiện hiệu chuẩn lại ngoại tham số ≤ 0.5° |
| **Lệch Đồng bộ thời gian** | Xe đỗ khớp, chỉ xe chạy lệch theo chiều chuyển động, chạy càng nhanh lệch càng lớn (`moving_only`) | `SNS` hoặc `PRC` | `Rework` đúng camera/đoạn bị trễ, điều kiện đồng bộ lại timestamp camera–LiDAR |
| **Box ma / không có điểm (Ghost)** | Cuboid có `< min_points` điểm LiDAR trong nhiều frame liền (`no_support`) | `LBL` hoặc `MDL` | `Rework` xóa/kiểm lại track ma |
| **Size drift / Yaw flip / ID swap / Sai kích thước** | `size_cv` vọt, yaw nhảy ~180°, `implied_speed > v_max_car_ms`, kích thước ngoài `car_size_range` | `LBL` *(nối track qua khoảng trống mất dữ liệu có thể dùng `PRC`)* | `Rework` đúng `track_id` & khoảng frame |
| **Chưa đủ bằng chứng / Hết lượt mở ảnh / Chưa kịp kiểm** | Có cờ nghi ngờ chưa xác minh hoặc chưa kiểm tới mốc 135 (`sync_signature=chua_kiem`) | Ghi mã nghi ngờ (hoặc để trống / `chua_kiem` nếu chưa kiểm) | `Hold` kèm rõ `condition` cần kiểm thêm gì để mở khóa |
| **Sạch & đã kiểm đủ mẫu** | Số đo trong ngưỡng, lượt mở ảnh không thấy lỗi | *(để trống)* | `Release` |
