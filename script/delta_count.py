"""Hitung rho per kondisi pilot, kelayakan delta_s, delta_s, dan tabel median per level.

Pemakaian:
  python script\\hitung_delta.py logs\\g3_lingkungan2\\pilot_SF1_I0_conditions.jsonl logs\\g3_lingkungan2\\pilot_SF1_I1_conditions.jsonl logs\\g3_lingkungan2\\pilot_SF1_I2_conditions.jsonl

Aturan (Subbab 3.7.4): kondisi layak = status selesai dan n = 5; delta_s = rho tertinggi di antara kondisi layak,
dibulatkan ke atas ke kelipatan 0,05; delta_s dihitung hanya bila >= 3 kondisi layak, >= 2 query, bentuk O dan R
ada, dan >= 2 level. rho = (maks - min) / median, dihitung ulang dari times_ms dan dibandingkan dengan nilai
tersimpan. Hanya membaca berkas; tidak mengubah apa pun.
"""

import json
import math
import statistics
import sys


def baca(paths):
    out = []
    for p in paths:
        with open(p, encoding="utf-8") as f:
            for baris in f:
                if baris.strip():
                    out.append(json.loads(baris))
    return out


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    data = baca(sys.argv[1:])
    urut = sorted(data, key=lambda d: (d["level"], d["query"], d["form"]))

    print(
        "K | query | bentuk | level | status | n | median ms | rho (dihitung) | rho (tersimpan) | cocok"
    )
    layak = []
    median = {}
    for d in urut:
        t = d.get("times_ms") or []
        rho = ((max(t) - min(t)) / statistics.median(t)) if t else None
        sim = d.get("rho")
        cocok = (
            "-"
            if rho is None or sim is None
            else ("ya" if abs(rho - sim) < 1e-6 else "TIDAK")
        )
        med = statistics.median(t) if t else None
        print(
            f"{d['K']} | {d['query']} | {d['form']} | {d['level']} | {d['status']} | {d.get('n', len(t))} | "
            f"{med if med is None else f'{med:.3f}'} | {'-' if rho is None else f'{rho:.4f}'} | "
            f"{'-' if sim is None else f'{sim:.4f}'} | {cocok}"
        )
        if d["status"] == "selesai" and len(t) == 5:
            layak.append((d, rho))
            median[(d["query"], d["form"], d["level"])] = med

    print()
    n = len(layak)
    queries = {d["query"] for d, _ in layak}
    bentuk = {d["form"] for d, _ in layak}
    levels = {d["level"] for d, _ in layak}
    ok = n >= 3 and len(queries) >= 2 and {"O", "R"} <= bentuk and len(levels) >= 2
    print(
        f"kondisi layak: {n}; query: {sorted(queries)}; bentuk: {sorted(bentuk)}; level: {sorted(levels)}; "
        f"kelayakan delta: {'TERPENUHI' if ok else 'BELUM TERPENUHI'}"
    )
    if layak:
        d_max, r_max = max(layak, key=lambda x: x[1])
        delta = math.ceil(round(r_max / 0.05, 9)) * 0.05
        print(
            f"rho tertinggi: {r_max:.4f} ({d_max['K']}, {d_max['query']}-{d_max['form']}, {d_max['level']})"
        )
        print(
            f"delta_s = {delta:.2f}; theta = {1 + delta:.2f}"
            + ("; delta > 0,20 -> aturan 19b berlaku" if delta > 0.20 + 1e-9 else "")
        )
        print(
            "rho terurut:",
            ", ".join(
                f"{d['K']} {r:.3f}" for d, r in sorted(layak, key=lambda x: -x[1])
            ),
        )

    print()
    print(
        "median (ms) per query-bentuk dan level; rasio R/O dan antarlevel dihitung hanya bila kedua sisi selesai"
    )
    kunci = sorted({(q, f) for q, f, _ in median})
    lv = sorted(levels)
    for q, f in kunci:
        baris = [f"{q}-{f}"] + [
            f"{l}: {median[(q, f, l)]:.3f}" if (q, f, l) in median else f"{l}: -"
            for l in lv
        ]
        print(" | ".join(baris))
    print()
    for q in sorted(queries):
        for l in lv:
            if (q, "O", l) in median and (q, "R", l) in median:
                print(f"R/O {q} {l}: {median[(q, 'R', l)] / median[(q, 'O', l)]:.4f}")
    for q, f in kunci:
        for a, b in zip(lv, lv[1:]):
            if (q, f, a) in median and (q, f, b) in median:
                print(f"{q}-{f} {b}/{a}: {median[(q, f, b)] / median[(q, f, a)]:.4f}")


if __name__ == "__main__":
    main()
