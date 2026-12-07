"""Ringkas plan EXPLAIN (FORMAT JSON) menjadi pohon teks: node, relasi, indeks, baris, loop, pekerja.

Pemakaian:
  python script\\plan_summarize.py <berkas_plan.json> [<berkas_lain.json> ...]

Hanya membaca; tidak mengubah berkas. Berkas boleh memuat teks di luar JSON (header psql);
skrip mengambil dari "[" pertama sampai "]" terakhir.
"""

import json
import sys


def muat(path):
    with open(path, encoding="utf-8-sig", errors="replace") as f:
        teks = f.read()
    try:
        return json.loads(teks)
    except json.JSONDecodeError:
        i, j = teks.find("["), teks.rfind("]")
        if i < 0 or j < 0:
            raise
        return json.loads(teks[i : j + 1])


def jalan(node, dalam=0):
    pad = "  " * dalam
    bagian = [node.get("Node Type", "?")]
    if node.get("Parent Relationship") in ("InitPlan", "SubPlan"):
        bagian.insert(
            0, f"[{node['Parent Relationship']}: {node.get('Subplan Name', '')}]"
        )
    if "Relation Name" in node:
        bagian.append(f"on {node['Relation Name']}")
    if "Index Name" in node:
        bagian.append(f"USING {node['Index Name']}")
    if "Join Type" in node:
        bagian.append(f"({node['Join Type']})")
    info = []
    if "Plan Rows" in node:
        info.append(f"rows est {node['Plan Rows']}")
    if "Actual Rows" in node:
        info.append(f"aktual {node['Actual Rows']}")
    if "Actual Loops" in node:
        info.append(f"loops {node['Actual Loops']}")
    if "Workers Planned" in node:
        info.append(
            f"workers {node.get('Workers Launched', '-')}/{node['Workers Planned']}"
        )
    if "Heap Fetches" in node:
        info.append(f"heap fetches {node['Heap Fetches']}")
    print(pad + " ".join(bagian) + (f"  [{'; '.join(info)}]" if info else ""))
    for anak in node.get("Plans", []):
        jalan(anak, dalam + 1)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for path in sys.argv[1:]:
        print(f"== {path}")
        data = muat(path)
        if isinstance(data, dict):
            data = [data]
        for entri in data:
            if "Plan" not in entri:
                print("(tidak ada kunci Plan)")
                continue
            jalan(entri["Plan"])
            for k in ("Planning Time", "Execution Time"):
                if k in entri:
                    print(f"{k}: {entri[k]} ms")
        print()


if __name__ == "__main__":
    main()
