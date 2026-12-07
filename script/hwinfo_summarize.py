"""Ringkasan log HWiNFO untuk RUN_LOG (tidak mengubah berkas masukan).

Pemakaian:
  python script\\hwinfo_summarize.py logs\\g3_lingkungan2\\hwinfo_SF1_I1.csv --runs logs\\g3_lingkungan2\\pilot_SF1_I1_runs.jsonl
  python script\\hwinfo_summarize.py <csv> --dari 22:06:08 --sampai 22:28:08     (jendela manual)
  python script\\hwinfo_summarize.py <csv>                                      (seluruh berkas)

Catatan: header HWiNFO dapat ganda ("CPU Package [°C]"), sehingga kolom dibaca dengan csv.reader
berdasarkan indeks. Kolom Time tidak diberi nol di depan ("20:4:41.665").
"""

import argparse
import csv
import json
import re
import sys


def detik(teks):
    j, m, s = teks.strip().split(":")
    return int(j) * 3600 + int(m) * 60 + float(s.replace(",", "."))


def angka(teks):
    try:
        return float(teks.strip().replace(",", "."))
    except ValueError:
        return None


def baca_csv(path):
    for enc in ("utf-8-sig", "cp1252"):
        try:
            with open(path, newline="", encoding=enc) as f:
                return list(csv.reader(f))
        except UnicodeDecodeError:
            continue
    sys.exit("Berkas tidak dapat dibaca (encoding).")


def jendela_dari_jsonl(path):
    awal, akhir = [], []
    with open(path, encoding="utf-8") as f:
        for baris in f:
            if not baris.strip():
                continue
            d = json.loads(baris)
            if d.get("start"):
                awal.append(d["start"])
            if d.get("end"):
                akhir.append(d["end"])
    if not awal or not akhir:
        sys.exit("runs.jsonl tidak memuat kolom start/end.")
    ambil = lambda iso: detik(iso.split("T")[1])
    return min(map(ambil, awal)) - 1.0, max(map(ambil, akhir)) + 1.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--runs")
    ap.add_argument("--dari")
    ap.add_argument("--sampai")
    ap.add_argument(
        "--beban",
        type=float,
        default=20.0,
        help="ambang Total CPU Usage [%%] (bawaan 20)",
    )
    ap.add_argument(
        "--baris",
        action="store_true",
        help="cetak tiap sampel dalam jendela: waktu, beban, clock maks, suhu maks, flag throttling",
    )
    a = ap.parse_args()

    baris = baca_csv(a.csv)
    head, data = baris[0], baris[1:]
    idx = lambda f: [i for i, h in enumerate(head) if f(h)]

    i_time = idx(lambda h: h.strip() == "Time")
    if not i_time:
        sys.exit("Kolom Time tidak ditemukan.")
    i_time = i_time[0]
    i_clock = idx(
        lambda h: (
            re.match(r"^Core \d+ Clock", h) and "Effective" not in h and "[MHz]" in h
        )
    )
    if not i_clock:
        i_clock = idx(
            lambda h: (
                "Clock" in h and "Core" in h and "[MHz]" in h and "Effective" not in h
            )
        )
    i_load = idx(lambda h: h.strip().startswith("Total CPU Usage"))
    i_temp = idx(
        lambda h: (
            re.search(r"\[[^\]]{0,3}C\]", h)
            and (h.startswith("Core") or h.startswith("CPU Package"))
            and "Distance" not in h
            and "TjMAX" not in h
        )
    )
    i_thr = idx(lambda h: "Thermal Throttling" in h)
    i_pwr = idx(lambda h: "Power Limit Exceeded" in h)

    if a.runs:
        lo, hi = jendela_dari_jsonl(a.runs)
    elif a.dari and a.sampai:
        lo, hi = detik(a.dari), detik(a.sampai)
    else:
        lo, hi = -1.0, 1e9

    n_semua = len(data)
    sel = []
    for r in data:
        if len(r) <= i_time:
            continue
        try:
            t = detik(r[i_time])
        except ValueError:
            continue
        if lo <= t <= hi:
            sel.append((t, r))

    beban = []
    for t, r in sel:
        v = angka(r[i_load[0]]) if i_load and len(r) > i_load[0] else None
        if v is not None and v > a.beban:
            beban.append((t, r))

    def nilai(rows, kolom):
        out = []
        for _, r in rows:
            for i in kolom:
                if i < len(r):
                    v = angka(r[i])
                    if v is not None and v > 0:
                        out.append(v)
        return out

    clk = nilai(beban, i_clock)
    tmp = nilai(sel, i_temp)

    def jam(t):
        return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:06.3f}"

    thr = [
        t
        for t, r in sel
        if any(i < len(r) and r[i].strip().lower() == "yes" for i in i_thr)
    ]
    pwr = [
        t
        for t, r in sel
        if any(i < len(r) and r[i].strip().lower() == "yes" for i in i_pwr)
    ]

    if a.baris:
        print("waktu | beban% | clock maks MHz | suhu maks C | throttling")
        for t, r in sel:
            b = angka(r[i_load[0]]) if i_load and len(r) > i_load[0] else None
            c = nilai([(t, r)], i_clock)
            k = nilai([(t, r)], i_temp)
            f = (
                "Yes"
                if any(i < len(r) and r[i].strip().lower() == "yes" for i in i_thr)
                else "No"
            )
            print(
                f"{jam(t)} | {b if b is not None else '-'} | {max(c) if c else '-'} | {max(k) if k else '-'} | {f}"
            )
        print()
    print(
        f"baris total: {n_semua} | baris dalam jendela: {len(sel)} | baris beban>{a.beban:g}%: {len(beban)}"
    )
    if lo > 0:
        print(f"jendela: {jam(lo)} - {jam(hi)}")
    print(
        f"kolom terbaca: clock={len(i_clock)} beban={len(i_load)} suhu={len(i_temp)} throttling={len(i_thr)} power-limit={len(i_pwr)}"
    )
    if clk:
        print(f"Core Clocks saat beban: min {min(clk):.1f} maks {max(clk):.1f} MHz")
    else:
        print(
            "Core Clocks saat beban: tidak ada baris beban atau kolom clock tidak ditemukan"
        )
    if tmp:
        print(f"suhu inti puncak (jendela): {max(tmp):.1f} °C")
    print(
        f"sampel throttling Yes: {len(thr)}"
        + (f" pada {', '.join(jam(t) for t in thr[:10])}" if thr else "")
    )
    print(f"sampel power-limit exceeded Yes (hanya dicatat): {len(pwr)}")
    if not i_thr:
        print(
            "PERINGATAN: kolom 'Thermal Throttling' tidak ditemukan; hasil throttling tidak sah."
        )


if __name__ == "__main__":
    main()
