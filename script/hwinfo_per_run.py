"""Ringkasan log HWiNFO per eksekusi (hanya membaca).

Pemakaian:
  python script\\hwinfo_per_run.py <hwinfo.csv> --kolom [--pola REGEX]          daftar kolom yang cocok
  python script\\hwinfo_per_run.py <hwinfo.csv> --runs <runs.jsonl> [--pola REGEX]  tabel per eksekusi

Per catatan di runs.jsonl (termasuk percobaan gagal) dicetak: K, run, percobaan, status, wall_s, lalu
untuk tiap kolom yang cocok dengan pola: rata-rata (num) dan maks dalam jendela [start, end].
Kolom Time HWiNFO tidak diberi nol di depan ("20:4:41.665"); header dapat ganda.
"""

import argparse
import csv
import json
import re
import sys

POLA_BAWAAN = r"Drive Temperature|Physical Memory (Used|Available)|Page File Usage|Total CPU Usage|Read Rate|Write Rate|Disk Read|Disk Write"


def detik(t):
    j, m, s = t.strip().split(":")
    return int(j) * 3600 + int(m) * 60 + float(s.replace(",", "."))


def angka(t):
    try:
        return float(t.strip().replace(",", "."))
    except ValueError:
        return None


def baca(path):
    for enc in ("utf-8-sig", "cp1252"):
        try:
            with open(path, newline="", encoding=enc) as f:
                return list(csv.reader(f))
        except UnicodeDecodeError:
            continue
    sys.exit("Berkas tidak dapat dibaca (encoding).")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--runs")
    ap.add_argument("--pola", default=POLA_BAWAAN)
    ap.add_argument("--kolom", action="store_true")
    a = ap.parse_args()
    rows = baca(a.csv)
    head, data = rows[0], rows[1:]
    pola = re.compile(a.pola, re.IGNORECASE)
    cols = [i for i, h in enumerate(head) if pola.search(h)]
    if a.kolom or not a.runs:
        for i in cols:
            print(i, head[i])
        if not cols:
            print("tidak ada kolom cocok")
        return
    tcol = next(i for i, h in enumerate(head) if h.strip() == "Time")
    samp = []
    for r in data:
        if len(r) != len(head):
            continue
        try:
            samp.append((detik(r[tcol]), r))
        except ValueError:
            continue
    names = [re.sub(r"\[.*?\]", "", head[i]).strip()[:22] for i in cols]
    print(
        "K | run | try | status | wall_s | n | "
        + " | ".join(n + "(rata/maks)" for n in names)
    )
    with open(a.runs, encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            d = json.loads(line)
            if not d.get("start") or not d.get("end"):
                continue
            lo = detik(d["start"].split("T")[1]) - 1.0
            hi = detik(d["end"].split("T")[1]) + 1.0
            win = [r for t, r in samp if lo <= t <= hi]
            out = []
            for i in cols:
                v = [x for x in (angka(r[i]) for r in win) if x is not None]
                out.append("%.1f/%.1f" % (sum(v) / len(v), max(v)) if v else "-")
            print(
                " | ".join(
                    str(x)
                    for x in [
                        d["K"],
                        d["run"],
                        d.get("attempt"),
                        d["status"] + ("*" if d.get("failed") else ""),
                        d.get("wall_s"),
                        len(win),
                    ]
                    + out
                )
            )


if __name__ == "__main__":
    main()
