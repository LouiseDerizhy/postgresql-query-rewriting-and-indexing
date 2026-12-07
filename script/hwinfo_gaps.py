"""Periksa kontinuitas log HWiNFO (hanya membaca).

Pemakaian:
  python script\\hwinfo_gaps.py <hwinfo.csv> [--celah 3]

Mencetak: jumlah kolom header, jumlah baris, baris dengan jumlah kolom berbeda dari header
("tidak sama panjang"; runner dan hwinfo_per_run membuang baris ini), celah waktu antar sampel
yang lebih besar dari --celah detik (bawaan 3), dan tiga baris terakhir berkas.
"""

import argparse
import csv
import sys


def detik(t):
    j, m, s = t.strip().split(":")
    return int(j) * 3600 + int(m) * 60 + float(s.replace(",", "."))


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
    ap.add_argument("--celah", type=float, default=3.0)
    a = ap.parse_args()
    r = baca(a.csv)
    head, data = r[0], r[1:]
    n = len(head)
    print("kolom header:", n, "| baris data:", len(data))
    ragged = [
        (i, x[1] if len(x) > 1 else "?", len(x))
        for i, x in enumerate(data, 2)
        if len(x) != n
    ]
    print("baris tidak sama panjang:", len(ragged))
    if ragged:
        print("  pertama :", ragged[:3])
        print("  terakhir:", ragged[-3:])
    prev = None
    celah = []
    for i, x in enumerate(data, 2):
        try:
            t = detik(x[1])
        except (ValueError, IndexError):
            continue
        if prev is not None and t - prev[0] > a.celah:
            celah.append(
                (prev[1], x[1], round(t - prev[0], 1), "baris %d-%d" % (prev[2], i))
            )
        prev = (t, x[1], i)
    print("celah waktu >", a.celah, "detik:", len(celah))
    for c in celah[:15]:
        print("  ", c)
    # HWiNFO menulis ulang header lengkap di akhir berkas bila himpunan sensor berubah saat pencatatan
    akhir = [x for x in data if len(x) > 1 and x[0] == "Date" and x[1] == "Time"]
    if akhir and len(akhir[-1]) != n:
        h2 = akhir[-1]
        print("header akhir berkas berbeda: %d kolom (header awal %d)" % (len(h2), n))
        i = 0
        while i < min(n, len(h2)) and head[i] == h2[i]:
            i += 1
        print("  kolom pertama yang berbeda: indeks", i)
        awal_set, akhir_set = set(head), set(h2)
        print(
            "  hanya di header akhir:",
            [(j, h2[j]) for j in range(len(h2)) if h2[j] not in awal_set][:10],
        )
        print(
            "  hanya di header awal :",
            [(j, head[j]) for j in range(n) if head[j] not in akhir_set][:10],
        )
    print("tiga baris terakhir (kolom 0-2, panjang):")
    for x in data[-3:]:
        print("  ", x[:3], len(x))


if __name__ == "__main__":
    main()
