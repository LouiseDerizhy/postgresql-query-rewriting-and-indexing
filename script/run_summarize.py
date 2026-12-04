"""Ringkas berkas eksekusi pengukuran (EXPLAIN (ANALYZE, BUFFERS, TIMING OFF, FORMAT JSON)) per kondisi.

Pemakaian:
  python script\\run_summarize.py logs\\g3_lingkungan2\\raw K06
  python script\\run_summarize.py logs\\g3_lingkungan2\\raw K06 K05 K14

Per berkas <K>_run<n>.json dicetak: Execution Time, Planning Time, blok buffer pada node teratas
(shared hit/read/dirtied/written, temp read/written), jumlah pekerja yang diluncurkan, dan bila ada,
penggunaan memori dan disk pada node agregasi. Hanya membaca; tidak mengubah apa pun.
"""

import glob
import json
import os
import re
import sys


def muat(path):
    with open(path, encoding="utf-8-sig", errors="replace") as f:
        teks = f.read()
    try:
        return json.loads(teks)
    except json.JSONDecodeError:
        i, j = teks.find("["), teks.rfind("]")
        return json.loads(teks[i : j + 1])


def telusur(node, acc):
    if "Workers Launched" in node:
        acc["lancar"] += node["Workers Launched"]
        acc["rencana"] += node.get("Workers Planned", 0)
    for k in ("Peak Memory Usage", "Disk Usage", "HashAgg Batches", "Sort Space Used"):
        if k in node:
            acc.setdefault(k, []).append(node[k])
    for anak in node.get("Plans", []):
        telusur(anak, acc)


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    folder, kunci = sys.argv[1], sys.argv[2:]
    print(
        "berkas | exec ms | plan ms | shared hit | shared read | dirtied | written | temp read | temp written | workers (luncur/rencana) | catatan"
    )
    for k in kunci:
        # urutan kronologis: run0 (warm-up pertama), wup1..wupN (warm-up lanjutan), run1..runM (terukur)
        def urut(p):
            m = re.search(r"_(run|wup)(\d+)\.json$", p)
            jenis, no = m.group(1), int(m.group(2))
            return (
                (0, 0)
                if (jenis == "run" and no == 0)
                else ((1, no) if jenis == "wup" else (2, no))
            )

        berkas = sorted(
            glob.glob(os.path.join(folder, f"{k}_run[0-9]*.json"))
            + glob.glob(os.path.join(folder, f"{k}_wup[0-9]*.json")),
            key=urut,
        )
        for p in berkas:
            e = muat(p)
            e = e[0] if isinstance(e, list) else e
            n = e["Plan"]
            acc = {"lancar": 0, "rencana": 0}
            telusur(n, acc)
            ekstra = []
            for kk in (
                "Peak Memory Usage",
                "Disk Usage",
                "HashAgg Batches",
                "Sort Space Used",
            ):
                if kk in acc:
                    ekstra.append(f"{kk} maks {max(acc[kk])}")
            print(
                " | ".join(
                    str(x)
                    for x in [
                        os.path.basename(p),
                        e.get("Execution Time"),
                        e.get("Planning Time"),
                        n.get("Shared Hit Blocks"),
                        n.get("Shared Read Blocks"),
                        n.get("Shared Dirtied Blocks"),
                        n.get("Shared Written Blocks"),
                        n.get("Temp Read Blocks"),
                        n.get("Temp Written Blocks"),
                        f"{acc['lancar']}/{acc['rencana']}",
                        "; ".join(ekstra),
                    ]
                )
            )
        print()


if __name__ == "__main__":
    main()
