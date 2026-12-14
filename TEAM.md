# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): vtv24
- Lớp / Level: L2
- Nhánh thực hiện: B
- Repo nhóm: `K5-L2-DAY27-vtv24-FusionAudit`

## Thành viên

Nhóm gồm 3 thành viên (đã gộp từ 5 vai gốc, xác nhận với Coach). Dùng cột `Bí danh` (`P1` … `P3`) khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------- | ------- |
|   1 | Đinh Hồng Hải | 2A202603096 | 26ai.haidh3@vinuni.edu.vn | P1 | Chủ repo, Người chạy lệnh & Trưởng kỹ thuật/Ngưỡng (`labkit`, `fusion_checks_l2.py`, `thresholds.yaml`, `lock-d27`) |
|   2 | Vũ Văn Đằng | 2A202603046 | 26ai.dangvv@vinuni.edu.vn | P2 | Trưởng nhật ký & Phân tích kiểm định (`audit_log.csv`, giữ quỹ 30 lượt, `check_report.md`) |
|   3 | Bùi Thảo Linh | 2A202603093 | 26ai.linhbt@vinuni.edu.vn | P3 | Trưởng QC & Điều phối (`qc6.csv`, `decision.md`, giữ giờ, 5 slide `present.pdf`, `group_report.md`) |

Chia sequence 01–04 cho các máy: một sequence chỉ nằm trên một máy CVAT; ai mở ảnh của sequence nào thì sang máy đó. Trưởng nhật ký là người duy nhất ghi `audit_log.csv` để quỹ 30 lượt không bị đếm trùng.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ track: track 4 (cùng các xe đỗ track 1–6; độ lệch hình chiếu frame 0 từ 0.62–3.43 px trên `cam01`/`cam03`/`cam05`, khớp thân xe và điểm LiDAR)
- Xe chạy track: track 7 (cùng các xe chạy track 7–10; độ lệch hình chiếu frame 0 từ 0.34–2.95 px trên `cam01`/`cam03`/`cam05`, khớp thân xe và điểm LiDAR)
- Nhân chứng đang bất đồng (nếu có): Không — ở frame 0 `sequence_01`, cả ba nhân chứng (điểm LiDAR, cuboid 3D và hình chiếu lên ảnh `cam01`/`cam03`/`cam05`) đều đồng thuận (lệch calib `cam03` chỉ xuất hiện từ frame 8 trở đi).

## Cá nhân

Mỗi thành viên tạo một báo cáo riêng trong `report/team/` theo dạng:

```text
report/team/MSSV_HoTen.md
```

Ví dụ: `report/team/2A20260001_NguyenVanAn.md`.
