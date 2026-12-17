#!/usr/bin/env python3
"""G5 langkah 2: plan, planning time, buffer statistics per kondisi; pasangan plan; biaya indeks.

Hanya membaca logs\\g4_*; menulis CSV ke --out. Hanya pustaka standar.
Pemakaian (dari akar repositori):
  python script\\g5_plan.py --logs logs --out analysis\\g5
Rujukan: Subbab 3.7.6 (plan dan buffer), 3.7.7 (biaya indeks), Tabel 3.22.
"""

import argparse
import csv
import glob
import hashlib
import json
import os
import re
import statistics
import sys
from collections import Counter

BLOCKS = [f"g4_{s}_{l}" for s in ("SF1", "SF10") for l in ("I0", "I1", "I2")]
LV = {"I0": 0, "I1": 1, "I2": 2}


def jl(path):
    with open(path, encoding="utf-8-sig") as f:
        return [json.loads(x) for x in f if x.strip()]


def muat_plan(path):
    t = open(path, encoding="utf-8-sig", errors="replace").read()
    return json.loads(t[t.find("[") : t.rfind("]") + 1])[0]


def baca_teks(path):
    b = open(path, "rb").read()
    enc = "utf-16" if b[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig"
    return b.decode(enc, errors="replace")


def walk(n, out, dep=0):
    out.append((dep, n))
    for c in n.get("Plans", []):
        walk(c, out, dep + 1)


def fitur_plan(p):
    nodes = []
    walk(p["Plan"], nodes)
    ns = [n for _, n in nodes]
    tipe = Counter(n["Node Type"] for n in ns)
    idx = sorted({n["Index Name"] for n in ns if n.get("Index Name")})
    sub = sum(
        1
        for n in ns
        if n.get("Parent Relationship") in ("SubPlan", "InitPlan")
        or n.get("Subplan Name")
    )
    join = {k: v for k, v in tipe.items() if k.endswith("Join") or k == "Nested Loop"}
    akses = {k: v for k, v in tipe.items() if "Scan" in k}
    par = max([n.get("Workers Planned", 0) or 0 for n in ns] + [0])
    sig = "|".join(
        f"{d}:{n['Node Type']}:{n.get('Relation Name', '')}:{n.get('Index Name', '')}:{n.get('Parent Relationship', '')}"
        for d, n in nodes
    )
    salah = None
    if "Actual Rows" in ns[0]:
        salah = 1.0
        for n in ns:
            if not n.get("Actual Loops"):
                continue
            e, a = max(n["Plan Rows"], 1), max(n["Actual Rows"], 1)
            salah = max(salah, e / a, a / e)
    return dict(
        simpul=len(ns),
        subplan=sub,
        join=join,
        akses=akses,
        indeks=idx,
        gather_workers=par,
        sig=hashlib.sha1(sig.encode()).hexdigest()[:8],
        salah_estimasi_maks=salah,
    )


def fmt_d(d):
    return ";".join(f"{k}:{v}" for k, v in sorted(d.items())) or "-"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--logs", default="logs")
    ap.add_argument("--out", default=os.path.join("analysis", "g5"))
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)

    cond, runs, plan_path = {}, {}, {}
    for b in BLOCKS:
        for r in jl(glob.glob(os.path.join(a.logs, b, "main_*_conditions.jsonl"))[0]):
            cond[r["K"]] = (b, r)
        for r in jl(glob.glob(os.path.join(a.logs, b, "main_*_runs.jsonl"))[0]):
            runs.setdefault(r["K"], []).append(r)
    assert len(cond) == 36

    rows, F = [], {}
    for K in sorted(cond, key=lambda z: int(z[1:])):
        b, c = cond[K]
        raw = os.path.join(a.logs, b, "raw")
        pp = os.path.join(raw, f"{K}_plan.json")
        analisis = os.path.exists(pp)
        if not analisis:
            pp = os.path.join(raw, f"{K}_plan_noanalyze.json")
        f = fitur_plan(muat_plan(pp))
        F[K] = f
        rec = dict(
            K=K,
            query=c["query"],
            bentuk=c["form"],
            skala=c["sf"],
            level=c["level"],
            status=c["status"],
            plan_dengan_ANALYZE=analisis,
            simpul=f["simpul"],
            subplan=f["subplan"],
            join=fmt_d(f["join"]),
            akses=fmt_d(f["akses"]),
            indeks=" ".join(f["indeks"]) or "-",
            gather_workers=f["gather_workers"],
            salah_estimasi_maks=(
                ""
                if f["salah_estimasi_maks"] is None
                else round(f["salah_estimasi_maks"], 2)
            ),
            plan_sig=f["sig"],
            plan_waktu_sama=c.get("plan_structure_match", ""),
        )
        if c["status"] != "tersensor":
            # eksekusi terukur = run1.. ; run0 adalah warm-up pertama. Cocokkan dengan times_ms.
            ms = [
                r
                for r in runs[K]
                if re.fullmatch(r"run\d+", r["run"])
                and r["run"] != "run0"
                and r["status"] == "ok"
            ]
            ms.sort(key=lambda r: int(r["run"][3:]))
            assert [round(r["execution_ms"], 3) for r in ms] == [
                round(x, 3) for x in c["times_ms"]
            ], f"{K}: run terukur tidak cocok dengan times_ms"
            med = lambda key: statistics.median(r["buffers"].get(key, 0) for r in ms)
            plans = [r["planning_ms"] for r in ms]
            rec.update(
                planning_ms_median=round(statistics.median(plans), 3),
                planning_ms_min=min(plans),
                planning_ms_max=max(plans),
                shared_hit_median=med("Shared Hit Blocks"),
                shared_read_median=med("Shared Read Blocks"),
                temp_read_median=med("Temp Read Blocks"),
                temp_written_median=med("Temp Written Blocks"),
            )
        rows.append(rec)
    cols = list(dict.fromkeys(k for r in rows for k in r))
    with open(
        os.path.join(a.out, "kondisi_plan.csv"), "w", newline="", encoding="utf-8"
    ) as fh:
        w = csv.DictWriter(fh, cols)
        w.writeheader()
        w.writerows(rows)
    R = {r["K"]: r for r in rows}
    key = {(r["query"], r["bentuk"], LV[r["level"]], r["skala"]): r["K"] for r in rows}

    # kelas dari langkah 1 bila ada
    kelas = {}
    ip = os.path.join(a.out, "indikator.csv")
    if os.path.exists(ip):
        for r in csv.DictReader(open(ip, encoding="utf-8")):
            kelas[r["indikator"]] = r["kelas"][:1]
    pairs = []
    for q in ("Q2", "Q17", "Q20"):
        for s in ("SF1", "SF10"):
            for l in (0, 1, 2):
                pairs.append(
                    (
                        "Rrw",
                        f"Rrw({q},I{l},{s})",
                        key[(q, "O", l, s)],
                        key[(q, "R", l, s)],
                    )
                )
            for f in ("O", "R"):
                for l in (1, 2):
                    pairs.append(
                        (
                            "Rix",
                            f"Rix({q},{f},I{l},{s})",
                            key[(q, f, 0, s)],
                            key[(q, f, l, s)],
                        )
                    )

    def rasio(x, y, k):
        try:
            return round(R[x][k] / R[y][k], 4) if R[y][k] else ""
        except (KeyError, TypeError):
            return ""

    out = []
    for kind, name, ka, kb in pairs:
        fa, fb = F[ka], F[kb]
        out.append(
            dict(
                indikator=name,
                jenis=kind,
                K_pembilang=ka,
                K_penyebut=kb,
                kelas_waktu=kelas.get(name, ""),
                struktur_plan_sama=fa["sig"] == fb["sig"],
                subplan_a=fa["subplan"],
                subplan_b=fb["subplan"],
                join_a=fmt_d(fa["join"]),
                join_b=fmt_d(fb["join"]),
                akses_a=fmt_d(fa["akses"]),
                akses_b=fmt_d(fb["akses"]),
                indeks_hanya_a=" ".join(sorted(set(fa["indeks"]) - set(fb["indeks"])))
                or "-",
                indeks_hanya_b=" ".join(sorted(set(fb["indeks"]) - set(fa["indeks"])))
                or "-",
                rasio_planning=rasio(ka, kb, "planning_ms_median"),
                rasio_shared_hit=rasio(ka, kb, "shared_hit_median"),
                rasio_shared_read=rasio(ka, kb, "shared_read_median"),
                rasio_temp_written=rasio(ka, kb, "temp_written_median"),
            )
        )
    with open(
        os.path.join(a.out, "pasangan_plan.csv"), "w", newline="", encoding="utf-8"
    ) as fh:
        w = csv.DictWriter(fh, list(out[0].keys()))
        w.writeheader()
        w.writerows(out)

    # biaya indeks (Subbab 3.7.7, Tabel 3.22)
    biaya = []
    for s in ("SF1", "SF10"):
        ukuran, waktu, jumlah = {}, {}, {}
        for l in (1, 2):
            txt = baca_teks(
                os.path.join(a.logs, f"g4_{s}_I{l}", f"index_cost_I{l}.txt")
            )
            baris = [
                x.split("|")
                for x in txt.splitlines()
                if "|" in x and not x.strip().startswith("table_name")
            ]
            baris = [
                [c.strip() for c in x]
                for x in baris
                if len(x) == 4 and x[3].strip().isdigit()
            ]
            by = {x[1]: int(x[3]) for x in baris}
            ukuran[l], jumlah[l] = by, len(by)
            ct = baca_teks(os.path.join(a.logs, f"g4_{s}_I{l}", f"create_I{l}.txt"))
            waktu[l] = [
                float(m.replace(",", "."))
                for m in re.findall(r"Time:\s*([\d.,]+) ms", ct)
            ]
        i0 = {k: v for k, v in ukuran[1].items() if k.startswith("pk_")}
        assert len(i0) == 8 and jumlah[1] == 13 and jumlah[2] == 17, (
            f"{s}: jumlah indeks tidak 8/13/17"
        )
        tot = {
            0: sum(i0.values()),
            1: sum(ukuran[1].values()),
            2: sum(ukuran[2].values()),
        }
        for l in (0, 1, 2):
            biaya.append(
                dict(
                    skala=s,
                    level=f"I{l}",
                    jumlah_indeks=(8, 13, 17)[l],
                    ukuran_total_MB=round(tot[l] / 1048576, 1),
                    selisih_thd_I0_MB=round((tot[l] - tot[0]) / 1048576, 1),
                    selisih_thd_level_sebelumnya_MB=(
                        "" if l == 0 else round((tot[l] - tot[l - 1]) / 1048576, 1)
                    ),
                    indeks_ditambah=("" if l == 0 else len(waktu[l])),
                    waktu_buat_detik=("" if l == 0 else round(sum(waktu[l]) / 1000, 2)),
                    waktu_buat_per_indeks_ms=(
                        "" if l == 0 else ";".join(f"{x:.1f}" for x in waktu[l])
                    ),
                )
            )
    with open(
        os.path.join(a.out, "biaya_indeks.csv"), "w", newline="", encoding="utf-8"
    ) as fh:
        w = csv.DictWriter(fh, list(biaya[0].keys()))
        w.writeheader()
        w.writerows(biaya)

    # ringkasan layar
    print(
        f"kondisi: {len(rows)}; plan dengan ANALYZE: {sum(r['plan_dengan_ANALYZE'] for r in rows)}; tanpa: {sum(not r['plan_dengan_ANALYZE'] for r in rows)}"
    )
    print(
        "plan eksekusi waktu != plan eksekusi plan:",
        [r["K"] for r in rows if r["plan_waktu_sama"] is False] or "tidak ada",
    )
    print(
        "\nBentuk O: ada SubPlan/InitPlan pada plan terpilih (per query, level, skala):"
    )
    for q in ("Q2", "Q17", "Q20"):
        for s in ("SF1", "SF10"):
            print(
                f"  {q} {s}: "
                + "  ".join(
                    f"I{l}={R[key[(q, 'O', l, s)]]['subplan']}" for l in (0, 1, 2)
                )
            )
    print(
        "\nBentuk R: SubPlan:",
        sorted({R[k]["subplan"] for (q, f, l, s), k in key.items() if f == "R"}),
    )
    print("\nPasangan Rrw: struktur plan sama? / kelas waktu")
    for r in out:
        if r["jenis"] == "Rrw":
            print(
                f"  {r['indikator']:20} sama={r['struktur_plan_sama']!s:5} kelas={r['kelas_waktu'] or '-'}  subplan O/R={r['subplan_a']}/{r['subplan_b']}"
            )
    print("\nBiaya indeks:")
    for b in biaya:
        print(
            "  ",
            b["skala"],
            b["level"],
            b["jumlah_indeks"],
            "indeks",
            b["ukuran_total_MB"],
            "MB",
            "selisih I0:",
            b["selisih_thd_I0_MB"],
            "MB",
            "waktu:",
            b["waktu_buat_detik"],
            "s",
        )


if __name__ == "__main__":
    sys.exit(main())
