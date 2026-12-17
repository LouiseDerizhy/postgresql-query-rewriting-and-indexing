#!/usr/bin/env python3
"""G5 langkah 1: tabel 36 kondisi, indikator turunan, klasifikasi (Subbab 3.7.2 - 3.7.5), cek ulang I0.

Hanya membaca logs\\g4_*\\main_*_conditions.jsonl; tidak mengubah apa pun di logs. Hanya pustaka standar.
Pemakaian (dari akar repositori):
  python script\\g5_tables.py --logs logs --out analysis\\g5
Konstanta terkunci G3 (Tabel 3.18 dan 3.7.4): DELTA, TAU_MS.
"""

import argparse
import csv
import glob
import json
import math
import os
import statistics
import sys
from collections import Counter

INF = math.inf
DELTA = {"SF1": 0.35, "SF10": 0.25}  # dikunci G3
TAU_MS = 3_600_000  # tau G4 = 60 menit
BLOCKS = [f"g4_{s}_{l}" for s in ("SF1", "SF10") for l in ("I0", "I1", "I2")]
LEVELS = {"I0": 0, "I1": 1, "I2": 2}


def load(logs, folder):
    rows = []
    for p in glob.glob(os.path.join(logs, folder, "main_*_conditions.jsonl")):
        with open(p, encoding="utf-8-sig") as f:
            rows += [json.loads(x) for x in f if x.strip()]
    return rows


class Cond:
    """Satu kondisi sebagai dua selang: titik (median) dan konservatif ([min, max])."""

    def __init__(self, d):
        self.d = d
        self.K, self.q, self.f, self.s = d["K"], d["query"], d["form"], d["sf"]
        self.l = LEVELS[d["level"]]
        self.status = d["status"]
        self.n = d.get("n")
        self.rho = d.get("rho")
        if self.status == "tersensor":
            tau = d.get("bound_ms_geq", TAU_MS)
            self.pt = (tau, INF)
            self.cons = (tau, INF)
        else:
            # hitung ulang ringkasan dari times_ms agar tabel tidak bergantung pada nilai ringkas runner
            t = d["times_ms"]
            med, lo, hi = statistics.median(t), min(t), max(t)
            assert len(t) == d["n"], f"{self.K}: n tidak cocok"
            for nama, a, b in (
                ("median", med, d["median_ms"]),
                ("min", lo, d["min_ms"]),
                ("max", hi, d["max_ms"]),
            ):
                assert abs(a - b) < 1e-6, (
                    f"{self.K}: {nama} hitung ulang {a} != runner {b}"
                )
            self.rho = (hi - lo) / med
            assert abs(self.rho - d["rho"]) < 1e-9, f"{self.K}: rho tidak cocok"
            self.pt = (med, med)
            self.cons = (lo, hi)


def div(a, b):
    """Pembagian selang positif a/b; kedua selang punya batas bawah > 0."""
    lo = a[0] / b[1] if b[1] != INF else 0.0
    hi = a[1] / b[0] if (a[1] != INF and b[0] > 0) else INF
    return (lo, hi)


class Ind:
    def __init__(self, name, key, pt, cons, comps, theta, kind):
        self.name, self.key, self.pt, self.cons = name, key, pt, cons
        self.comps, self.theta, self.kind = comps, theta, kind


def classify(pt, theta):
    lo, hi = pt
    if lo > theta:
        return "1 melampaui, lebih cepat" + ("" if hi == lo else " (batas bawah)")
    if hi < 1 / theta:
        return "2 melampaui, lebih lambat" + ("" if hi == lo else " (batas atas)")
    if lo >= 1 / theta and hi <= theta:
        return "3 dalam ambang variasi pilot"
    return "4 tak dapat ditentukan"


def build(conds):
    C = {(c.q, c.f, c.l, c.s): c for c in conds}
    th1 = lambda s: 1 + DELTA[s]
    out = []

    def ratio(a, b):
        return div(a.pt, b.pt), div(a.cons, b.cons)

    rw = {}
    for q in ("Q2", "Q17", "Q20"):
        for s in ("SF1", "SF10"):
            for l in (0, 1, 2):
                a, b = C[(q, "O", l, s)], C[(q, "R", l, s)]
                pt, cs = ratio(a, b)
                rw[(q, l, s)] = (pt, cs, [a, b])
                out.append(
                    Ind(
                        f"Rrw({q},I{l},{s})",
                        ("rw", q, None, l, s),
                        pt,
                        cs,
                        [a, b],
                        th1(s),
                        "Rrw",
                    )
                )
    ix = {}
    for q in ("Q2", "Q17", "Q20"):
        for s in ("SF1", "SF10"):
            for f in ("O", "R"):
                for l in (1, 2):
                    a, b = C[(q, f, 0, s)], C[(q, f, l, s)]
                    pt, cs = ratio(a, b)
                    ix[(q, f, l, s)] = (pt, cs, [a, b])
                    out.append(
                        Ind(
                            f"Rix({q},{f},I{l},{s})",
                            ("ix", q, f, l, s),
                            pt,
                            cs,
                            [a, b],
                            th1(s),
                            "Rix",
                        )
                    )
                    # Rbase untuk (f,l) != (O,0) dipakai di bawah
    for q in ("Q2", "Q17", "Q20"):
        for s in ("SF1", "SF10"):
            for f in ("O", "R"):
                for l in (0, 1, 2):
                    if (f, l) == ("O", 0):
                        continue
                    a, b = C[(q, "O", 0, s)], C[(q, f, l, s)]
                    pt, cs = ratio(a, b)
                    out.append(
                        Ind(
                            f"Rbase({q},{f},I{l},{s})",
                            ("base", q, f, l, s),
                            pt,
                            cs,
                            [a, b],
                            th1(s),
                            "Rbase",
                        )
                    )
    ci = {}
    for q in ("Q2", "Q17", "Q20"):
        for s in ("SF1", "SF10"):
            for l in (1, 2):
                x, y = rw[(q, l, s)], rw[(q, 0, s)]
                pt, cs = div(x[0], y[0]), div(x[1], y[1])
                comps = x[2] + y[2]
                ci[(q, l, s)] = (pt, cs, comps)
                out.append(
                    Ind(
                        f"Cint({q},I{l},{s})",
                        ("int", q, None, l, s),
                        pt,
                        cs,
                        comps,
                        th1(s) ** 2,
                        "Cint",
                    )
                )
    t = th1("SF1") * th1("SF10")
    for q in ("Q2", "Q17", "Q20"):
        for l in (0, 1, 2):
            x, y = rw[(q, l, "SF10")], rw[(q, l, "SF1")]
            out.append(
                Ind(
                    f"Csf-rw({q},I{l})",
                    ("sfrw", q, None, l, None),
                    div(x[0], y[0]),
                    div(x[1], y[1]),
                    x[2] + y[2],
                    t,
                    "Csf",
                )
            )
        for f in ("O", "R"):
            for l in (1, 2):
                x, y = ix[(q, f, l, "SF10")], ix[(q, f, l, "SF1")]
                out.append(
                    Ind(
                        f"Csf-ix({q},{f},I{l})",
                        ("sfix", q, f, l, None),
                        div(x[0], y[0]),
                        div(x[1], y[1]),
                        x[2] + y[2],
                        t,
                        "Csf",
                    )
                )
        for l in (1, 2):
            x, y = ci[(q, l, "SF10")], ci[(q, l, "SF1")]
            out.append(
                Ind(
                    f"Csf-int({q},I{l})",
                    ("sfint", q, None, l, None),
                    div(x[0], y[0]),
                    div(x[1], y[1]),
                    x[2] + y[2],
                    t**2,
                    "Csf",
                )
            )
    return out


def markers(ind, shift_scales):
    m = []
    cls = classify(ind.pt, ind.theta)
    if cls[0] in "12" and ind.cons[0] <= 1.0 <= ind.cons[1]:
        m.append("kurang tegas")
    if any(
        c.status != "tersensor" and c.rho is not None and c.rho > DELTA[c.s]
        for c in ind.comps
    ):
        m.append("variasi melebihi pita pilot")
    if any(c.s in shift_scales for c in ind.comps):
        m.append("pergeseran kondisi")
    if any(c.n == 3 for c in ind.comps):
        m.append("variasi kurang terjamin")
    if any(c.status == "tidak_stasioner" for c in ind.comps):
        m.append("warm-up tidak stabil")
    if any(c.status == "tersensor" for c in ind.comps):
        m.append("melibatkan data tersensor")
    return cls, m


def fmt(x, nd=4):
    if x == INF:
        return "inf"
    return f"{x:.{nd}f}" if abs(x) < 1000 else f"{x:.1f}"


def recheck(logs):
    res, shift = [], set()
    for s in ("SF1", "SF10"):
        a = {r["K"]: Cond(r) for r in load(logs, f"g4_{s}_I0")}
        b = {r["K"]: Cond(r) for r in load(logs, f"g4_{s}_I0_ulang")}
        d = DELTA[s]
        for k in sorted(b, key=lambda z: int(z[1:])):
            ta, tb = a[k], b[k]
            if tb.status == "tersensor":
                lo = tb.pt[0] / ta.pt[0]
                flag = (
                    "pergeseran kondisi"
                    if lo > 1 + d
                    else "tak dapat ditentukan (batas bawah di dalam pita)"
                )
                res.append(
                    [
                        s,
                        k,
                        ta.pt[0],
                        ">=" + fmt(tb.pt[0]),
                        ">=" + fmt(lo),
                        f"[{1 / (1 + d):.4f}; {1 + d:.4f}]",
                        flag,
                    ]
                )
                if lo > 1 + d:
                    shift.add(s)
            else:
                r = tb.pt[0] / ta.pt[0]
                out = not (1 / (1 + d) <= r <= 1 + d)
                res.append(
                    [
                        s,
                        k,
                        ta.pt[0],
                        tb.pt[0],
                        r,
                        f"[{1 / (1 + d):.4f}; {1 + d:.4f}]",
                        "pergeseran kondisi" if out else "dalam pita",
                    ]
                )
                if out:
                    shift.add(s)
    return res, shift


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--logs", default="logs")
    ap.add_argument("--out", default=os.path.join("analysis", "g5"))
    a = ap.parse_args()
    rows = []
    for b in BLOCKS:
        rows += load(a.logs, b)
    conds = [Cond(r) for r in rows]
    assert len(conds) == 36 and len({c.K for c in conds}) == 36, (
        f"harus 36 kondisi unik, dapat {len(conds)}"
    )
    os.makedirs(a.out, exist_ok=True)

    # Tabel 36 kondisi
    with open(
        os.path.join(a.out, "kondisi_36.csv"), "w", newline="", encoding="utf-8"
    ) as f:
        w = csv.writer(f)
        w.writerow(
            [
                "K",
                "query",
                "bentuk",
                "skala",
                "level",
                "status",
                "n",
                "median_ms",
                "min_ms",
                "max_ms",
                "rho",
                "delta_skala",
                "rho_gt_delta",
                "warmup_n",
                "plan_sama",
            ]
        )
        for c in sorted(conds, key=lambda z: int(z.K[1:])):
            d = c.d
            if c.status == "tersensor":
                w.writerow(
                    [
                        c.K,
                        c.q,
                        c.f,
                        c.s,
                        d["level"],
                        c.status,
                        "",
                        f">={c.pt[0]}",
                        "",
                        "",
                        "",
                        DELTA[c.s],
                        "",
                        "",
                        "",
                    ]
                )
            else:
                w.writerow(
                    [
                        c.K,
                        c.q,
                        c.f,
                        c.s,
                        d["level"],
                        c.status,
                        c.n,
                        d["median_ms"],
                        d["min_ms"],
                        d["max_ms"],
                        f"{c.rho:.4f}",
                        DELTA[c.s],
                        c.rho > DELTA[c.s],
                        d.get("warmup_n"),
                        d.get("plan_structure_match"),
                    ]
                )

    rc, shift = recheck(a.logs)
    with open(
        os.path.join(a.out, "cek_ulang_I0.csv"), "w", newline="", encoding="utf-8"
    ) as f:
        w = csv.writer(f)
        w.writerow(["skala", "K", "T_awal_ms", "T_ulang_ms", "rasio", "pita", "hasil"])
        for r in rc:
            w.writerow(
                [*r[:4], r[4] if isinstance(r[4], str) else f"{r[4]:.4f}", r[5], r[6]]
            )

    inds = build(conds)
    with open(
        os.path.join(a.out, "indikator.csv"), "w", newline="", encoding="utf-8"
    ) as f:
        w = csv.writer(f)
        w.writerow(
            [
                "indikator",
                "jenis",
                "r_titik_bawah",
                "r_titik_atas",
                "log2_bawah",
                "log2_atas",
                "rentang_konservatif_bawah",
                "rentang_konservatif_atas",
                "theta",
                "kelas",
                "penanda",
                "kondisi_penyusun",
            ]
        )
        cnt = Counter()
        for i in inds:
            cls, m = markers(i, shift)
            cnt[(i.kind, cls.split(" (")[0])] += 1
            l2 = lambda x: (
                "-inf" if x == 0 else ("inf" if x == INF else f"{math.log2(x):.4f}")
            )
            w.writerow(
                [
                    i.name,
                    i.kind,
                    fmt(i.pt[0], 6),
                    fmt(i.pt[1], 6),
                    l2(i.pt[0]),
                    l2(i.pt[1]),
                    fmt(i.cons[0], 6),
                    fmt(i.cons[1], 6),
                    f"{i.theta:.4f}",
                    cls,
                    "; ".join(m),
                    " ".join(sorted({c.K for c in i.comps}, key=lambda z: int(z[1:]))),
                ]
            )
    print(
        f"kondisi: {len(conds)}  status: {dict(Counter(c.status for c in conds))}  indikator: {len(inds)} {dict(Counter(i.kind for i in inds))}"
    )
    print("pergeseran kondisi pada skala:", sorted(shift) or "tidak ada")
    print("\nRingkasan kelas per jenis indikator:")
    kinds = ["Rrw", "Rix", "Rbase", "Cint", "Csf"]
    classes = [
        "1 melampaui, lebih cepat",
        "2 melampaui, lebih lambat",
        "3 dalam ambang variasi pilot",
        "4 tak dapat ditentukan",
    ]
    print(f"{'':7}" + "".join(f"{c[:1]:>6}" for c in classes) + "  total")
    for k in kinds:
        print(
            f"{k:7}"
            + "".join(f"{cnt[(k, c)]:>6}" for c in classes)
            + f"  {sum(cnt[(k, c)] for c in classes)}"
        )
    print(
        "(kelas 1=lebih cepat, 2=lebih lambat, 3=dalam ambang, 4=tak dapat ditentukan)"
    )


if __name__ == "__main__":
    sys.exit(main())
