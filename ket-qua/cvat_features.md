# Xưởng tính năng CVAT · Nhóm vtv24

Tài liệu đối chiếu theo [ngay-27/nang-cao-cvat.md](../ngay-27/nang-cao-cvat.md). Chỉ ghi số tổng hợp và mã kịch bản; không dán ảnh dữ liệu, ảnh chụp CVAT hay dữ liệu `sequence_05` hold-out.

## Nhật ký chỗ đau khi dùng CVAT

| # | Đang làm gì | Tốn bao nhiêu (click / giây / frame phải lướt) | Mong CVAT làm gì | Bản trả phí có chưa? |
| --- | --- | --- | --- | --- |
| 1 | Tìm đoạn camera bắt đầu lệch calib ở `seq01 cam03` và lệch đồng bộ ở `seq03 cam05` | Phải lướt qua 20 frame × 3 cam (`60` khung/sequence; `240` cặp cho `seq 01–04`), mất ~3–4 phút/sequence | Hiển thị lưới đèn Xanh/Vàng/Đỏ theo `(frame, camera)` và tự tách xe đỗ vs xe chạy để báo đúng `cam03 f8–19` hay `cam05 f0–9` | không (CVAT Community & bản trả phí đều chưa tự tách xe đỗ/xe chạy) |
| 2 | Mở kiểm tra `track 3` (`seq01`), `track 10` (`seq03 f5`), `track 5 & 90` (`seq04`) trên CVAT 3D | ~3–5 click chuyển qua lại `cam01/03/05` và ~15–20 giây/lượt dễ bấm nhầm camera có track ngoài khung hình (vd. `seq01 t3` ngoài `cam03`) | Đánh dấu sẵn danh sách camera thấy được track trong FOV tại đúng frame đang xét và cảnh báo camera ngoài khung | không rõ (cộng đồng đang đề xuất ở `cvat#5227` / `cvat#11396`) |
| 3 | Kiểm tra box phình/ma (`seq04 t5 l=9.50 m`, `seq04 t90 0 pts`) | Phải mở kiểm riêng từng cờ hoặc tự đối chiếu thủ công giữa 3D point cloud và box 2D (~2–3 click/lượt, dễ tiêu trùng lượt) | Gắn sẵn điểm LiDAR trong box và IoU 2D–3D theo từng frame ngay cạnh danh sách cờ để gộp kiểm 1 lượt | không (CVAT chưa có bộ kiểm tra vật lý & 2D–3D IoU tích hợp) |

## Thẻ 1 · Đèn tín hiệu camera & Bác sĩ xe đỗ / xe chạy

| Mục | Nội dung |
| --- | --- |
| Nguồn | Lỗi nhãn thực tế & chỗ đau số 1 trong nhật ký |
| Lỗi thật hoặc chỗ đau hôm nay | `sequence_01 · cam03 · f8–19`: xe đỗ lệch `18.78 px` ≈ xe chạy `20.41 px` (`calib_step = 1.10 deg`); `sequence_03 · cam05 · f0–9`: xe đỗ khớp `2.06 px` vs xe chạy `12.62 px` (`moving_only = 9.7 px`); `sequence_02` sạch có 2 gai đơn frame `cam03 f1 (4.48 px)` & `f2 (3.66 px)` |
| Họ lỗi | calibration (`SNS`) / đồng bộ (`SNS`/`PRC`) |
| Người gán nhãn đang khổ ở đâu | Khi soi từng frame trong CVAT 3D không có chỉ báo tổng hợp theo camera nên rất khó nhận ra frame bắt đầu nhảy bậc calib hoặc tách ngay lỗi calib khỏi lỗi đồng bộ thời gian |
| Hành vi mong muốn trong CVAT | Khi mở một job 3D đa camera, CVAT hiển thị lưới đèn Xanh/Vàng/Đỏ theo `frame × camera` và tự đối chiếu độ lệch trung vị giữa xe đỗ với xe chạy, để người duyệt nhận diện ngay `CALIBRATION` vs `TIME_SYNC` chỉ trong 1 cái liếc mắt |
| CVAT hiện có | Từ v2.84.0 đã chiếu được khung cuboid 3D lên từng ảnh ngữ cảnh (`cam01`, `cam03`, `cam05`) |
| Còn thiếu | Chưa có chiếu đồng thời đa camera kèm kiểm tra calibration/time-sync tự động (`cvat#11396`, `cvat#5227`) |
| Tier | ⭐ + ⭐⭐ (ghép **Đèn tín hiệu camera** và **Bác sĩ xe đỗ / xe chạy**) |

## Thẻ 2 · Bộ định tuyến FOV & Gom frame nghi ngờ

| Mục | Nội dung |
| --- | --- |
| Nguồn | Chỗ đau số 2 trong nhật ký |
| Lỗi thật hoặc chỗ đau hôm nay | `sequence_01 track 3` ở `f15` nằm ngoài `cam03` (`x=2060`), `sequence_03 track 10` từ `f5` ra ngoài `cam05` (`x=-45`), `sequence_04 track 5 & 90` nằm ngoài `cam03`; lướt thủ công mất `80` frame trên `seq 01–04` |
| Họ lỗi | thao tác CVAT / tối ưu quỹ lượt mở ảnh |
| Người gán nhãn đang khổ ở đâu | Không biết trước track nào đang bị cắt/ngoài khung hình ở từng camera tại frame cần soi nên dễ chọn nhầm camera hoặc tiêu phí lượt mở ảnh |
| Hành vi mong muốn trong CVAT | Khi chọn một cờ hoặc `track_id`, CVAT tự đánh dấu các camera có cuboid nằm gọn trong khung ảnh (`in-FOV`) và nhảy thẳng tới frame đại diện có thể xác nhận nhiều cờ cùng lúc, để giảm thao tác lướt frame và giữ chặt ngân sách audit |
| CVAT hiện có | Người dùng tự chuyển thủ công giữa các ảnh ngữ cảnh trên thanh bên của workspace Standard 3D |
| Còn thiếu | Chưa có định tuyến camera theo khả năng nhìn thấy đối tượng và danh sách frame nghi ngờ ưu tiên (`cvat#5227`, `cvat#6417`) |
| Tier | ⭐⭐ (**Bộ định tuyến lượt mở ảnh** + **Task chỉ chứa frame nghi ngờ**) |

## Thẻ 3 · Máy dò đồng thuận 2D–3D & Bóng ma LiDAR

| Mục | Nội dung |
| --- | --- |
| Nguồn | Lỗi nhãn thực tế & chỗ đau số 3 trong nhật ký |
| Lỗi thật hoặc chỗ đau hôm nay | `sequence_04 · track 5 · f0–19` (`l = 9.50 m`, `best_iou = 0.64`, tại `f5 cam01` `IoU = 0.60`); `sequence_04 · track 90 · f4–11` (`0` điểm LiDAR trong hộp, `best_iou = 0.04`) |
| Họ lỗi | size_plausible / ghost (`no_support`) / 2D–3D mismatch |
| Người gán nhãn đang khổ ở đâu | Trong không gian 3D thuần túy, box ma không có điểm LiDAR hoặc box bị kéo dài quá thân xe rất dễ bị bỏ sót nếu không đối chiếu song song với bounding box 2D trên ảnh |
| Hành vi mong muốn trong CVAT | Khi vẽ hoặc kiểm cuboid 3D, CVAT tính ngay số điểm LiDAR trên mặt đất bên trong box và IoU với detector 2D để tô đỏ box ma (`0 pts`) hoặc box lệch kích thước (`IoU < 0.70`) |
| CVAT hiện có | Cho xem điểm LiDAR trong khung 3D và hình chiếu dây 3D lên từng ảnh ngữ cảnh |
| Còn thiếu | Chưa có liên kết kiểm tra chéo 2D–3D và cảnh báo thiếu điểm LiDAR ngay trên giao diện (`cvat#6417`) |
| Tier | ⭐⭐ (**Thước đo đồng thuận 2D–3D** + **Máy dò bóng ma**) |

---

## Tính năng đã làm thật: ghép Thẻ 1 + Thẻ 2 ([cvat_doctor.py](tinh-nang/cvat_doctor.py))

**Chạy lại (1 dòng lệnh từ gốc repo, chỉ dùng `sequence_01..04`, không đụng `sequence_05`):**

```bash
python ket-qua/tinh-nang/cvat_doctor.py --out ket-qua/tinh-nang/doctor_dashboard.html
```

**Đầu ra:**

- In thẳng bảng chẩn đoán **12 camera** (`sequence_01..04 × cam01/03/05`), số frame Đỏ/Vàng, tuyến camera `in-FOV` / `off-FOV` cho từng cờ ra terminal.
- Sinh tệp tĩnh [doctor_dashboard.html](tinh-nang/doctor_dashboard.html) hiển thị lưới **Đèn tín hiệu camera** (`20` frame × `3` camera/sequence), bảng **Bác sĩ xe đỗ / xe chạy**, và bảng định tuyến FOV.

**Số đo trước / sau (trên `sequence_01..04`):**

| Sequence | Trước (cách cũ lướt thủ công CVAT) | Sau (có `cvat_doctor.py`) | Ghi chú |
| --- | --- | --- | --- |
| 01 | Lướt `20/20` frame × `3` cam (`60` khung); dễ mở nhầm `cam03` cho `track 3` | Chỉ định hướng `12/20` frame (`f8–19`); chẩn đoán đúng `cam03 CALIBRATION (SNS)` (`18.78` vs `20.41 px`) & định tuyến `track 3 -> [cam01,cam05]` | Giảm `8/20` frame; chỉ tốn `3` lượt mở ảnh thật |
| 02 | Lướt `20/20` frame × `3` cam để tìm lỗi ẩn quanh gai `4.48 px` | `0/20` frame Đỏ (`2` Vàng đơn frame ở `cam03 f1–2`, `1` Vàng ở `cam05 f1`); chẩn đoán `3/3` cam `CLEAN` | Khẳng định `0` lỗi kéo dài trước khi mở kiểm `f1 cam03` (`2` lượt) |
| 03 | Lướt `20/20` frame × `3` cam; kế hoạch cũ suýt mở `track 10` đã out-of-FOV `cam05` tại `f5` | Chỉ định hướng `11/20` frame; chẩn đoán đúng `cam05 TIME_SYNC (SNS/PRC)` (`2.06` vs `12.62 px`) & `track 2 -> [cam01,cam03]` | Loại bỏ `100%` lượt mở nhầm ngoài khung hình (`5` lượt chuẩn) |
| 04 | Lướt `20/20` frame × `3` cam; dễ mở `cam03` cho `track 5` / `track 90` | Chỉ định hướng `2/20` frame đại diện (`f7, f9`); cảnh báo `cam03` ngoài khung cho cả `track 5` và `track 90` | Gom `4` cờ vào đúng `2` lượt mở ảnh trên `cam01` |
| **Tổng (`01–04`)** | Phải rà `80/80` frame (`240` cặp cam-frame), chưa có gợi ý camera FOV | Rút xuống `25/80` frame cần chú ý (**giảm `68.8%`** số frame phải lướt); chẩn đoán đúng `12/12` camera (`2/2` lỗi, `0` báo giả); `0` lượt mở sai FOV | Chạy trong `< 1 s`, `0` ảnh camera đưa vào script |

**Giới hạn đã biết:**

1. Dựa trên `detections_2d.json` và `calib_log.json` nên không phát hiện được lỗi lệch bên trong chính detector 2D nếu detector 2D cũng sai đồng thời với cuboid 3D; người duyệt vẫn cần mở ảnh CVAT thật để xác nhận cuối.
2. Mới gộp chẩn đoán định tuyến cho `calib_step`, `moving_only` và FOV từ `flags_01..04.csv`; chưa tự hiển thị trong giao diện web của CVAT (cần mở file HTML riêng cạnh tab CVAT) và chưa tự tạo issue qua `POST /api/issues` trên task 2D.

**Dùng AI?** Có: dùng hỗ trợ viết mã Python (`cvat_doctor.py`) chỉ đọc JSON/CSV/YAML; nhóm tự chạy kiểm chứng trực tiếp trên `data/sequence_01..04`, đối chiếu toàn bộ con số với `check_report.md` và `audit_log.csv` (không đưa ảnh dữ liệu vào AI).

**Tốn lượt mở ảnh?** Không: `0` lượt (script chỉ chiếu số liệu JSON/calibration và xuất bảng HTML tĩnh, không hiển thị ảnh camera; `16/30` lượt mở ảnh thật của nhóm đã ghi đầy đủ trong [audit_log.csv](audit_log.csv)).
