"""G5 langkah 3: biaya planner, estimasi kardinalitas per node, dan kesesuaian
arah biaya vs execution time. Hanya membaca logs\\g4_<SF>_<level>\\raw\\K##_plan*.json
(enam blok utama; folder *_ulang tidak dipakai) dan analysis\\g5\\kondisi_36.csv,
analysis\\g5\\indikator.csv. Tidak menulis ke logs.

Pemakaian: python script\\g5_cost.py --logs logs --g5 analysis\\g5 --out analysis\\g5
Keluaran: plan_biaya.csv (per kondisi), plan_node.csv (per node), biaya_vs_waktu.csv (Rrw, Rix).
Kolom shared_io_read_ms berasal dari eksekusi plan (track_io_timing on); kosong pada plan tanpa ANALYZE.
Catatan: Plan Rows dan Actual Rows PostgreSQL adalah nilai per loop; q-error dihitung per loop
sebagai max(a/e, e/a) dan dikosongkan bila Actual Rows = 0 atau plan tanpa ANALYZE.
"""

import argparse
import csv
import glob
import json
import os
import re
import sys

BLOK = ["g4_SF1_I0", "g4_SF1_I1", "g4_SF1_I2", "g4_SF10_I0", "g4_SF10_I1", "g4_SF10_I2"]
NODE_KEYS = [
    "K",
    "node_id",
    "depth",
    "node",
    "relasi",
    "indeks",
    "parent",
    "subplan",
    "startup_cost",
    "total_cost",
    "plan_rows",
    "actual_rows",
    "loops",
    "rows_total",
    "qerr",
    "shared_hit",
    "shared_read",
    "temp_read",
    "temp_written",
    "shared_io_read_ms",
    "rows_removed_filter",
    "workers_launched",
]


def walk(n, depth, out):
    out.append((depth, n))
    for c in n.get("Plans", []):
        walk(c, depth + 1, out)


def qerr(e, a):
    if a is None or a <= 0:
        return ""
    e = max(e, 1e-9)
    return round(max(a / e, e / a), 2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--logs", required=True)
    ap.add_argument("--g5", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    per, nodes, cost = [], [], {}
    for b in BLOK:
        files = sorted(
            glob.glob(os.path.join(a.logs, b, "raw", "K*_plan.json"))
            + glob.glob(os.path.join(a.logs, b, "raw", "K*_plan_noanalyze.json"))
        )
        for f in files:
            K = re.match(r"(K\d\d)_", os.path.basename(f)).group(1)
            with open(f, encoding="utf-8") as fh:
                j = json.load(fh)[0]
            p = j["Plan"]
            out = []
            walk(p, 0, out)
            an = "Actual Rows" in p
            qmax, qnode = None, ""
            for i, (d, n) in enumerate(out):
                act = n.get("Actual Rows")
                lp = n.get("Actual Loops")
                q = qerr(n["Plan Rows"], act) if an and lp else ""
                if q != "" and (qmax is None or q > qmax):
                    qmax = q
                    qnode = (
                        n["Node Type"]
                        + " "
                        + n.get("Relation Name", n.get("Index Name", ""))
                    ).strip()
                nodes.append(
                    dict(
                        K=K,
                        node_id=i,
                        depth=d,
                        node=n["Node Type"],
                        relasi=n.get("Relation Name", ""),
                        indeks=n.get("Index Name", ""),
                        parent=n.get("Parent Relationship", ""),
                        subplan=n.get("Subplan Name", ""),
                        startup_cost=n["Startup Cost"],
                        total_cost=n["Total Cost"],
                        plan_rows=n["Plan Rows"],
                        actual_rows=act if act is not None else "",
                        loops=lp if lp is not None else "",
                        rows_total=round(act * lp, 2) if an and lp else "",
                        qerr=q,
                        shared_hit=n.get("Shared Hit Blocks", ""),
                        shared_read=n.get("Shared Read Blocks", ""),
                        temp_read=n.get("Temp Read Blocks", ""),
                        temp_written=n.get("Temp Written Blocks", ""),
                        shared_io_read_ms=n.get("Shared I/O Read Time", ""),
                        rows_removed_filter=n.get("Rows Removed by Filter", ""),
                        workers_launched=n.get("Workers Launched", ""),
                    )
                )
            cost[K] = p["Total Cost"]
            sp = [n for _, n in out if n.get("Subplan Name")]
            per.append(
                dict(
                    K=K,
                    blok=b,
                    plan_dengan_ANALYZE=an,
                    total_cost=p["Total Cost"],
                    plan_rows_akar=p["Plan Rows"],
                    execution_ms_plan=j.get("Execution Time", ""),
                    planning_ms_plan=j.get("Planning Time", ""),
                    shared_hit=p.get("Shared Hit Blocks", ""),
                    shared_read=p.get("Shared Read Blocks", ""),
                    shared_io_read_ms=p.get("Shared I/O Read Time", ""),
                    temp_written=p.get("Temp Written Blocks", ""),
                    subplan_loops=";".join(str(n.get("Actual Loops", "")) for n in sp)
                    or "-",
                    qerr_maks=qmax if qmax is not None else "",
                    node_qerr_maks=qnode,
                    settings=json.dumps(j.get("Settings", {}), sort_keys=True),
                )
            )
    if len(per) != 36:
        sys.exit("Jumlah plan %d, bukan 36" % len(per))
    t, cens = {}, set()
    with open(os.path.join(a.g5, "kondisi_36.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            t[r["K"]] = float(r["median_ms"].replace(">=", ""))
            if r["status"] == "tersensor":
                cens.add(r["K"])
    pairs = []
    with open(os.path.join(a.g5, "indikator.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["jenis"] not in ("Rrw", "Rix"):
                continue
            ka, kb = r["kondisi_penyusun"].split()
            cr = cost[ka] / cost[kb]
            tr = t[ka] / t[kb]
            pairs.append(
                dict(
                    indikator=r["indikator"],
                    K_pembilang=ka,
                    K_penyebut=kb,
                    rasio_biaya=round(cr, 4),
                    rasio_waktu=round(tr, 4),
                    waktu_batas_bawah=ka in cens or kb in cens,
                    kelas=r["kelas"],
                    arah="sesuai" if (cr > 1) == (tr > 1) else "berlawanan",
                )
            )
    os.makedirs(a.out, exist_ok=True)
    for name, rows, keys in [
        ("plan_biaya.csv", per, list(per[0].keys())),
        ("plan_node.csv", nodes, NODE_KEYS),
        ("biaya_vs_waktu.csv", pairs, list(pairs[0].keys())),
    ]:
        with open(os.path.join(a.out, name), "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=keys)
            w.writeheader()
            w.writerows(rows)
    dec = [p for p in pairs if p["kelas"][:1] in "12"]
    print(
        "plan:",
        len(per),
        "node:",
        len(nodes),
        "pasangan:",
        len(pairs),
        "arah sesuai:",
        sum(p["arah"] == "sesuai" for p in pairs),
        "| kelas 1-2:",
        sum(p["arah"] == "sesuai" for p in dec),
        "/",
        len(dec),
    )
    print(
        "berlawanan pada kelas 1-2:",
        [p["indikator"] for p in dec if p["arah"] != "sesuai"],
    )


if __name__ == "__main__":
    main()
