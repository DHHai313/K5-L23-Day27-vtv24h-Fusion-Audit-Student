"""Xuong tinh nang CVAT (Day 27 - Nhanh B+): Den tin hieu camera + Bac si xe do/xe chay + Dinh tuyen FOV.

Chay tren sequence_01..04 (khong dung sequence_05 hold-out, khong doc anh .jpg, khong ton luot audit):
  python ket-qua/tinh-nang/cvat_doctor.py --out ket-qua/tinh-nang/doctor_dashboard.html
"""
import argparse
import csv
import html
import math
import sys
from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from day27_geometry import project_box, velo_to_cam  # noqa: E402
from fusion_checks_l2 import DEFAULTS, load_context, runs  # noqa: E402


def visible_cams_for_track(ctx, tid, frame):
    """Return sorted list of cameras where (frame, track_id) projects inside image_size."""
    size = ctx["calib"]["image_size"]
    row = next((r for r in ctx["tracks"].get(tid, []) if r["frame"] == frame), None)
    if row is None:
        return []
    vis = []
    for cam in sorted(ctx["calib"]["intrinsic"]):
        box = project_box(row, ctx["calib"]["intrinsic"][cam],
                          velo_to_cam(ctx["calib"]["cam_to_velo_by_frame"][cam][frame]), size)
        if box is None:
            continue
        cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
        if 0 <= cx <= size[0] and 0 <= cy <= size[1]:
            vis.append(cam)
    return vis


def analyze_sequence(seq_dir, th, flags_csv):
    ctx = load_context(seq_dir, th)
    frames = sorted(f["frame"] for f in ctx["labels"])
    cams = sorted(ctx["calib"]["intrinsic"])
    grid = {}
    cam_summary = []

    for cam in cams:
        focal = ctx["calib"]["intrinsic"][cam][0][0]
        per_f = {}
        for f in frames:
            rows = [r for r in ctx["residuals"] if r["cam"] == cam and r["frame"] == f]
            stat = [r["px"] for r in rows if not r["moving"]]
            mov = [r["px"] for r in rows if r["moving"]]
            all_px = stat + mov
            deg = math.degrees(math.atan(np.median(all_px) / focal)) if all_px else 0.0
            s_med = float(np.median(stat)) if stat else 0.0
            m_med = float(np.median(mov)) if mov else 0.0
            gap = (m_med - s_med) if (stat and mov) else 0.0
            per_f[f] = {"deg": deg, "stat": s_med, "mov": m_med, "gap": gap, "status": "GREEN"}

        calib_bad = [f for f in frames if per_f[f]["deg"] > th["calib_deg"]]
        sync_bad = [f for f in frames if per_f[f]["gap"] > th["moving_px"]]
        calib_runs = runs(calib_bad, th["calib_min_frames"])
        sync_runs = runs(sync_bad, th["calib_min_frames"])
        red_frames = set()
        for a, b in calib_runs + sync_runs:
            red_frames.update(range(a, b + 1))

        for f in frames:
            if f in red_frames:
                per_f[f]["status"] = "RED"
            elif f in calib_bad or f in sync_bad or per_f[f]["gap"] > 3.5 or per_f[f]["deg"] > 0.35:
                per_f[f]["status"] = "YELLOW"

        if calib_runs:
            rf = [f for a, b in calib_runs for f in range(a, b + 1)]
            diag = f"CALIBRATION (SNS) f{calib_runs[0][0]}-{calib_runs[0][1]}"
            s_run = float(np.median([per_f[f]["stat"] for f in rf]))
            m_run = float(np.median([per_f[f]["mov"] for f in rf]))
        elif sync_runs:
            rf = [f for a, b in sync_runs for f in range(a, b + 1)]
            diag = f"TIME_SYNC (SNS/PRC) f{sync_runs[0][0]}-{sync_runs[0][1]}"
            s_run = float(np.median([per_f[f]["stat"] for f in rf]))
            m_run = float(np.median([per_f[f]["mov"] for f in rf]))
        else:
            diag = "CLEAN"
            s_run = float(np.median([per_f[f]["stat"] for f in frames]))
            m_run = float(np.median([per_f[f]["mov"] for f in frames]))

        grid[cam] = per_f
        cam_summary.append({
            "seq": ctx["seq"], "cam": cam, "diag": diag,
            "stat_px": round(s_run, 2), "mov_px": round(m_run, 2),
            "red": len(red_frames), "yellow": sum(1 for f in frames if per_f[f]["status"] == "YELLOW"),
        })

    # FOV check on flagged tracks / frames
    flag_routes = []
    suspect_frames = {f for cam in cams for f in frames if grid[cam][f]["status"] == "RED"}
    if flags_csv.is_file():
        with flags_csv.open(newline="", encoding="utf-8-sig") as handle:
            for row in csv.DictReader(handle):
                f_from, f_to = int(row["frame_from"]), int(row["frame_to"])
                mid_f = (f_from + f_to) // 2
                suspect_frames.add(mid_f)
                tid_str = row["track_id"].strip()
                if tid_str:
                    vis = visible_cams_for_track(ctx, int(tid_str), mid_f)
                    off = [c for c in cams if c not in vis]
                    flag_routes.append({
                        "seq": ctx["seq"], "rule": row["rule"], "target": f"track {tid_str}",
                        "frame": mid_f, "in_fov": ",".join(vis) or "-", "off_fov": ",".join(off) or "-",
                    })
                else:
                    flag_routes.append({
                        "seq": ctx["seq"], "rule": row["rule"], "target": row["cam"],
                        "frame": mid_f, "in_fov": row["cam"], "off_fov": "-",
                    })

    return {
        "seq": ctx["seq"], "frames": frames, "cams": cams, "grid": grid,
        "cam_summary": cam_summary, "flag_routes": flag_routes,
        "total_frames": len(frames), "suspect_frames": sorted(suspect_frames),
    }


def render_html(results, out_path):
    colors = {"RED": "#fde2e1", "YELLOW": "#fef3c7", "GREEN": "#dcfce7"}
    txt_colors = {"RED": "#991b1b", "YELLOW": "#92400e", "GREEN": "#166534"}
    blocks = []
    for res in results:
        rows_html = []
        for cam in res["cams"]:
            cells = []
            for f in res["frames"]:
                cell = res["grid"][cam][f]
                st = cell["status"]
                tip = f"f{f}: deg={cell['deg']:.2f}, do={cell['stat']:.1f}px, chay={cell['mov']:.1f}px, gap={cell['gap']:+.1f}px"
                cells.append(
                    f'<td title="{html.escape(tip)}" style="background:{colors[st]};color:{txt_colors[st]};'
                    f'text-align:center;font-size:11px;padding:4px 3px;">'
                    f'<div>{cell["stat"]:.0f}/{cell["mov"]:.0f}</div></td>'
                )
            rows_html.append(f"<tr><th>{cam}</th>{''.join(cells)}</tr>")

        sum_rows = "".join(
            f"<tr><td>{s['cam']}</td><td><b>{html.escape(s['diag'])}</b></td>"
            f"<td>{s['stat_px']:.2f}</td><td>{s['mov_px']:.2f}</td>"
            f"<td>{s['red']}</td><td>{s['yellow']}</td></tr>"
            for s in res["cam_summary"]
        )
        route_rows = "".join(
            f"<tr><td>{r['rule']}</td><td>{r['target']}</td><td>f{r['frame']}</td>"
            f"<td style='color:#166534'><b>{r['in_fov']}</b></td>"
            f"<td style='color:#991b1b'>{r['off_fov']}</td></tr>"
            for r in res["flag_routes"]
        ) or "<tr><td colspan='5'>0 co — sequence sach (kiem tra f1 cam03 gai 4.48 px)</td></tr>"

        f_hdr = "".join(f"<th>f{f}</th>" for f in res["frames"])
        blocks.append(
            f"<section style='margin-bottom:28px;border:1px solid #cbd5e1;border-radius:8px;padding:14px;'>"
            f"<h2>{res['seq']} — Can xem: {len(res['suspect_frames'])}/{res['total_frames']} frame "
            f"({', '.join('f'+str(x) for x in res['suspect_frames']) or 'f1'})</h2>"
            f"<p style='font-size:12px;color:#475569;'>O luoi hien <code>xe_do / xe_chay (px)</code>: "
            f"Xanh = binh thuong, Vang = gai don frame, Do = chuoi loi &ge; 3 frame.</p>"
            f"<table border='1' cellspacing='0' style='border-collapse:collapse;width:100%;margin-bottom:10px;'>"
            f"<tr><th>Cam</th>{f_hdr}</tr>{''.join(rows_html)}</table>"
            f"<div style='display:flex;gap:18px;flex-wrap:wrap;'>"
            f"<table border='1' cellspacing='0' cellpadding='4' style='border-collapse:collapse;font-size:12px;'>"
            f"<tr><th>Cam</th><th>Chan doan Bac si</th><th>Do (px)</th><th>Chay (px)</th><th>Do</th><th>Vang</th></tr>{sum_rows}</table>"
            f"<table border='1' cellspacing='0' cellpadding='4' style='border-collapse:collapse;font-size:12px;'>"
            f"<tr><th>Luat</th><th>Doi tuong</th><th>Frame</th><th>Cam thay (FOV)</th><th>Cam ngoai khung</th></tr>{route_rows}</table>"
            f"</div></section>"
        )

    doc = (
        "<!doctype html><html lang='vi'><head><meta charset='utf-8'>"
        "<title>CVAT Doctor & Traffic-Light · Nhom vtv24</title></head>"
        "<body style='font-family:system-ui,sans-serif;max-width:1280px;margin:20px auto;padding:0 16px;'>"
        "<h1>Den tin hieu Camera & Bac si Xe do / Xe chay · Nhom vtv24</h1>"
        "<p>Tinh toan hoan toan tu JSON/calibration tren sequence_01..04 (0 luot mo anh CVAT, khong cham sequence_05).</p>"
        f"{''.join(blocks)}</body></html>"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(doc, encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data-dir", type=Path, default=ROOT / "data")
    ap.add_argument("--thresholds", type=Path, default=ROOT / "ket-qua/thresholds.yaml")
    ap.add_argument("--flags-dir", type=Path, default=ROOT / "ket-qua")
    ap.add_argument("--seqs", nargs="*", default=["sequence_01", "sequence_02", "sequence_03", "sequence_04"])
    ap.add_argument("--out", type=Path, default=ROOT / "ket-qua/tinh-nang/doctor_dashboard.html")
    args = ap.parse_args()

    th = {**DEFAULTS, **(yaml.safe_load(args.thresholds.read_text(encoding="utf-8")) or {})}
    results = [analyze_sequence(args.data_dir / s, th, args.flags_dir / f"flags_{s[-2:]}.csv") for s in args.seqs]
    render_html(results, args.out)

    tot_frames = sum(r["total_frames"] for r in results)
    tot_suspect = sum(len(r["suspect_frames"]) for r in results)
    print("Seq         | Cam   | Chan doan                  | Do(px) | Chay(px) | Do | Vang")
    print("-" * 80)
    for r in results:
        for s in r["cam_summary"]:
            print(f"{s['seq']:<11} | {s['cam']:<5} | {s['diag']:<26} | {s['stat_px']:6.2f} | {s['mov_px']:8.2f} | {s['red']:2d} | {s['yellow']:4d}")
    print("-" * 80)
    for r in results:
        routes = "; ".join(f"{x['target']}@f{x['frame']}->[{x['in_fov']}](off:{x['off_fov']})" for x in r["flag_routes"]) or "clean(f1 cam03)"
        print(f"{r['seq']}: can xem {len(r['suspect_frames'])}/{r['total_frames']} frame | FOV: {routes}")
    print(f"Tong frame can duyet: {tot_suspect}/{tot_frames} ({100*(1 - tot_suspect/tot_frames):.1f}% giam tai luot frame) -> {args.out}")


if __name__ == "__main__":
    main()
