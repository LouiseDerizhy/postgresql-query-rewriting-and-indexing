"""Pelaksana eksperimen G3/G4 (Subbab 3.6, Tabel 3.18).

Dua subperintah:
  make-orders  membangkitkan berkas urutan untuk semua (skala, level) dari SEED
  run-block    menjalankan satu blok (satu skala, satu level, enam kondisi)

Pelaksana TIDAK membuat atau menghapus indeks dan TIDAK mengubah SQL. Level indeks
diubah manual dengan skrip B.2 sampai B.4 (Lampiran B), lalu diverifikasi di sini.

Pemeriksaan teknis (technical_flags, Subbab 3.6.4 butir 2): sampel Thermal Throttling = Yes pada log
HWiNFO di jendela eksekusi menandai percobaan gagal teknis (maks. 3 percobaan); baris log dengan jumlah
kolom lebih sedikit dari header dibuang. Warm-up diulang sampai stabil (Subbab 3.6.4; nilai awal, divalidasi pilot).
"""

import argparse
import csv
import datetime
import hashlib
import json
import os
import pathlib
import random
import re
import statistics
import subprocess
import sys
import time

QUERIES = ["Q2", "Q17", "Q20"]
FORMS = ["O", "R"]
LEVELS = ["I0", "I1", "I2"]
SCALES = ["SF1", "SF10"]
EXPECTED_INDEXES = {"I0": 8, "I1": 13, "I2": 17}
TIMED_OPTS = "ANALYZE, BUFFERS, TIMING OFF, FORMAT JSON"
PLAN_OPTS = "ANALYZE, BUFFERS, SETTINGS, FORMAT JSON"
PLAN_NOANALYZE_OPTS = "SETTINGS, FORMAT JSON"
SETTINGS_LOGGED = (
    "statement_timeout",
    "track_io_timing",
    "jit",
    "work_mem",
    "shared_buffers",
    "max_parallel_workers_per_gather",
    "random_page_cost",
    "autovacuum",
    "server_version",
)
WARMUP_LONG_S = 600  # warm-up > 10 menit: n = 3 (Subbab 3.6.4)
MAX_ATTEMPTS = 3
# Warm-up diulang sampai stabil (nilai awal, divalidasi pilot):
RHO_STABLE = 0.20  # rho tiga eksekusi terakhir <= ambang ini berarti stabil
WARMUP_MAX = 10  # batas jumlah eksekusi warm-up (termasuk run0)
WARMUP_BUDGET_S = 1800  # batas total waktu dinding warm-up (detik)


# ---------- kode kondisi dan urutan ----------


def k_code(q, sf, form, level):
    """K = 12(q-1) + 6(s-1) + 3(f-1) + j (Subbab 3.2)."""
    qi = QUERIES.index(q) + 1
    si = SCALES.index(sf) + 1
    fi = FORMS.index(form) + 1
    j = LEVELS.index(level) + 1
    return 12 * (qi - 1) + 6 * (si - 1) + 3 * (fi - 1) + j


def block_conditions(sf, level):
    out = []
    for q in QUERIES:
        for form in FORMS:
            out.append({"K": k_code(q, sf, form, level), "query": q, "form": form})
    return sorted(out, key=lambda c: c["K"])


def read_seed(path):
    raw = pathlib.Path(path).read_bytes()
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        text = raw.decode("utf-16")
    else:
        text = raw.decode("utf-8-sig")
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("SEED="):
            return line.split("=", 1)[1].strip()
    sys.exit("SEED tidak ditemukan di " + str(path))


def block_order(seed, sf, level):
    # seed str -> deterministik lintas versi Python (random.seed versi 2)
    rng = random.Random(seed + "|" + sf + "|" + level)
    conds = block_conditions(sf, level)
    rng.shuffle(conds)
    return conds


def sha_file(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def cmd_make_orders(a):
    seed = read_seed(a.seed_file)
    odir = pathlib.Path(a.order_dir)
    odir.mkdir(parents=True, exist_ok=True)
    lines = []
    for sf in SCALES:
        for level in LEVELS:
            p = odir / ("order_" + sf + "_" + level + ".csv")
            rows = ["pos,K,query,form"]
            for i, c in enumerate(block_order(seed, sf, level), 1):
                rows.append("%d,K%02d,%s,%s" % (i, c["K"], c["query"], c["form"]))
            p.write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
            lines.append(p.name + "," + sha_file(p))
    (odir / "ORDER_SHA256.csv").write_text(
        "file,sha256\n" + "\n".join(lines) + "\n", encoding="utf-8", newline="\n"
    )
    print("Berkas urutan ditulis ke", odir)


def read_order(order_dir, sf, level):
    p = pathlib.Path(order_dir) / ("order_" + sf + "_" + level + ".csv")
    if not p.exists():
        sys.exit("Berkas urutan tidak ada: " + str(p) + " (jalankan make-orders dulu)")
    rows = p.read_text(encoding="utf-8").strip().splitlines()[1:]
    out = []
    for r in rows:
        _, k, q, f = r.split(",")
        out.append({"K": int(k[1:]), "query": q, "form": f})
    return out


# ---------- psql ----------


def now_iso():
    return datetime.datetime.now().isoformat(timespec="milliseconds")


def find_file(directory, q, kind):
    want = (q + "_" + kind + ".sql").lower()
    for f in pathlib.Path(directory).iterdir():
        if f.name.lower() == want:
            return f
    sys.exit("Berkas " + q + "_" + kind + ".sql tidak ada di " + str(directory))


def strip_sql(sql):
    return sql.strip().rstrip(";").strip()


def psql_cmd(a, script_path):
    cmd = [
        a.psql,
        "-X",
        "-w",
        "-q",
        "-A",
        "-t",
        "-d",
        a.db,
        "-v",
        "ON_ERROR_STOP=1",
        "-f",
        str(script_path),
    ]
    for flag, val in (("-h", a.host), ("-p", a.port), ("-U", a.user)):
        if val:
            cmd += [flag, val]
    return cmd


def psql_run(a, script_text, tmpdir, name):
    p = pathlib.Path(tmpdir) / (name + ".psql")
    p.write_text(script_text, encoding="utf-8", newline="\n")
    t0 = time.time()
    r = subprocess.run(psql_cmd(a, p), capture_output=True, text=True, encoding="utf-8")
    return r, round(time.time() - t0, 3)


def build_explain_script(sql, opts, timeout_ms, io_timing):
    names = ",".join("'" + s + "'" for s in SETTINGS_LOGGED)
    L = [
        "\\set ON_ERROR_STOP on",
        "\\set VERBOSITY verbose",  # menyertakan SQLSTATE: tidak tergantung bahasa
        "SET statement_timeout = %d;" % timeout_ms,
        "SET track_io_timing = %s;" % ("on" if io_timing else "off"),
        "\\echo @@SETTINGS",
        "SELECT name || '=' || setting FROM pg_settings WHERE name IN (%s) "
        "ORDER BY name;" % names,
        "\\echo @@JSON",
        "EXPLAIN (%s) %s;" % (opts, sql),
        "\\echo @@END",
    ]
    return "\n".join(L) + "\n"


def parse_output(stdout):
    settings, js, cur = {}, [], None
    for line in stdout.splitlines():
        if line.startswith("@@"):
            cur = line[2:].strip()
            continue
        if cur == "SETTINGS" and "=" in line:
            k, v = line.split("=", 1)
            settings[k] = v
        elif cur == "JSON":
            js.append(line)
    plan = json.loads("\n".join(js)) if js else None
    return settings, plan


def execute(a, sql, opts, timeout_ms, io_timing, tmpdir, name):
    """Satu eksekusi EXPLAIN. status: ok | timeout | error."""
    script = build_explain_script(sql, opts, timeout_ms, io_timing)
    start = now_iso()
    r, wall = psql_run(a, script, tmpdir, name)
    end = now_iso()
    res = {
        "start": start,
        "end": end,
        "wall_s": wall,
        "stderr": r.stderr,
        "stdout": r.stdout,
    }
    if r.returncode == 0:
        try:
            settings, plan = parse_output(r.stdout)
        except ValueError as e:
            res.update(status="error", error="JSON tidak terbaca: " + str(e))
            return res
        res.update(status="ok", settings=settings, plan=plan)
    elif "57014" in r.stderr:
        res.update(status="timeout")
    else:
        res.update(status="error", error=r.stderr.strip()[:500])
    return res


# ---------- ekstraksi dan perbandingan plan ----------


def extract(plan):
    top = plan[0]
    node = top["Plan"]
    keys = (
        "Shared Hit Blocks",
        "Shared Read Blocks",
        "Shared Dirtied Blocks",
        "Shared Written Blocks",
        "Temp Read Blocks",
        "Temp Written Blocks",
    )
    return {
        "execution_ms": top.get("Execution Time"),
        "planning_ms": top.get("Planning Time"),
        "buffers": {k: node.get(k) for k in keys},
    }


def signature(node):
    own = (
        node.get("Node Type"),
        node.get("Relation Name"),
        node.get("Index Name"),
        node.get("Join Type"),
        node.get("Parent Relationship"),
    )
    return [own, [signature(c) for c in node.get("Plans", [])]]


def same_structure(plan_a, plan_b):
    return signature(plan_a[0]["Plan"]) == signature(plan_b[0]["Plan"])


# ---------- pemeriksaan teknis: log HWiNFO (20b) ----------

HW_THERMAL_RE = re.compile(
    r"^(Core( \d+)? Thermal Throttling|Package/Ring Thermal Throttling)"
)
HW_PAD_S = 1.0  # jendela diperluas satu periode sampling di kedua sisi
HW_FLUSH_WAIT_S = 2.0  # tunggu HWiNFO menulis sampel terakhir ke berkas


def hw_parse_time(d, t):
    # format Windows lokal: 1.12.2026 dan 22:47:40.604
    return datetime.datetime.strptime(d + " " + t, "%d.%m.%Y %H:%M:%S.%f")


def hw_rows_between(path, t0, t1):
    """Baca sampel log HWiNFO dengan cap waktu di [t0, t1], dari ekor berkas."""
    with open(path, "r", encoding="cp1252", errors="replace", newline="") as f:
        header = next(csv.reader(f))
    size = os.path.getsize(path)
    chunk = 256 * 1024
    while True:
        start = max(0, size - chunk)
        with open(path, "rb") as f:
            f.seek(start)
            data = f.read().decode("cp1252", errors="replace")
        lines = data.splitlines()
        if start > 0:
            lines = lines[1:]  # baris pertama mungkin terpotong
        rows = []
        for r in csv.reader(lines):
            # HWiNFO menambah sensor baru di ujung baris data tanpa memperbarui header;
            # baris lebih pendek dari header dibuang, kolom tambahan di ujung diabaikan
            # (indeks kolom thermal tidak bergeser).
            if len(r) < len(header):
                continue
            try:
                ts = hw_parse_time(r[0], r[1])
            except ValueError:
                continue
            rows.append((ts, r))
        if start == 0 or (rows and rows[0][0] <= t0):
            break
        chunk *= 2
    return header, [(ts, r) for ts, r in rows if t0 <= ts <= t1]


def hw_preflight(a):
    """Pastikan HWiNFO sedang mencatat dan kolom thermal tersedia."""
    if not a.hwinfo_csv:
        sys.exit("--hwinfo-csv wajib untuk pilot dan main")
    now = datetime.datetime.now()
    header, rows = hw_rows_between(
        a.hwinfo_csv,
        now - datetime.timedelta(seconds=15),
        now + datetime.timedelta(seconds=5),
    )
    if not rows:
        sys.exit(
            "Log HWiNFO tidak aktif (tidak ada sampel 15 detik terakhir) "
            "atau format tanggal/waktu tidak terbaca."
        )
    if not any(HW_THERMAL_RE.match(h) for h in header):
        sys.exit("Kolom Thermal Throttling tidak ada di log HWiNFO.")


def technical_flags(start_iso, end_iso, a):
    """Alasan gagal teknis dari log HWiNFO (Subbab 3.6.4 butir 2). Kosong = valid."""
    if not a.hwinfo_csv:
        return []
    pad = datetime.timedelta(seconds=HW_PAD_S)
    t0 = datetime.datetime.fromisoformat(start_iso) - pad
    t1 = datetime.datetime.fromisoformat(end_iso) + pad
    time.sleep(HW_FLUSH_WAIT_S)
    header, rows = hw_rows_between(a.hwinfo_csv, t0, t1)
    if not rows:
        return ["hwinfo_tanpa_sampel"]
    cols = [i for i, h in enumerate(header) if HW_THERMAL_RE.match(h)]
    if not cols:
        return ["hwinfo_kolom_thermal_tidak_ada"]
    for ts, r in rows:
        for i in cols:
            if r[i].strip().lower() == "yes":
                return ["thermal_throttling:%s@%s" % (header[i], ts.time())]
    return []


# ---------- blok ----------


def wait_ready(a, tries=60):
    for _ in range(tries):
        r = subprocess.run(
            psql_cmd_simple(a, "SELECT 1"),
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        if r.returncode == 0:
            return
        time.sleep(2)
    sys.exit("Server tidak siap setelah restart")


def psql_cmd_simple(a, sql):
    cmd = [a.psql, "-X", "-w", "-q", "-A", "-t", "-d", a.db, "-c", sql]
    for flag, val in (("-h", a.host), ("-p", a.port), ("-U", a.user)):
        if val:
            cmd += [flag, val]
    return cmd


def scalar(a, sql):
    r = subprocess.run(
        psql_cmd_simple(a, sql), capture_output=True, text=True, encoding="utf-8"
    )
    if r.returncode != 0:
        sys.exit("psql gagal: " + r.stderr)
    return r.stdout.strip()


EXPECTED_SETTINGS = {
    "autovacuum": "off",
    "jit": "off",
    "shared_buffers": "131072",
    "work_mem": "65536",
    "max_parallel_workers_per_gather": "2",
    "random_page_cost": "4",
    "server_version": "18.6",
}


def check_settings(a):
    names = ",".join("'%s'" % k for k in EXPECTED_SETTINGS)
    out = scalar(
        a, "SELECT name || '=' || setting FROM pg_settings WHERE name IN (%s)" % names
    )
    got = dict(l.split("=", 1) for l in out.splitlines())
    bad = {k: (got.get(k), v) for k, v in EXPECTED_SETTINGS.items() if got.get(k) != v}
    if bad:
        sys.exit("Konfigurasi menyimpang (didapat, diharapkan): %s" % bad)


def prepare_block(a):
    if a.phase in ("pilot", "main"):
        check_settings(a)
        hw_preflight(a)
    n = int(scalar(a, "SELECT count(*) FROM pg_indexes WHERE schemaname='public'"))
    want = EXPECTED_INDEXES[a.level]
    if n != want:
        sys.exit(
            "Level %s butuh %d indeks, ditemukan %d. Jalankan skrip B.2/B.3/B.4 "
            "dan verifikasi B.5." % (a.level, want, n)
        )
    # VACUUM tidak boleh dalam transaksi dan memakai server statement_timeout (0)
    r = subprocess.run(
        psql_cmd_simple(a, "VACUUM (ANALYZE)"),
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if r.returncode != 0:
        sys.exit("VACUUM (ANALYZE) gagal: " + r.stderr)
    if a.restart_cmd and a.restart_cmd.lower() != "none":
        subprocess.run(a.restart_cmd, shell=True, check=True)
        wait_ready(a)


def window_rho(ms, w=3):
    """rho = (maks - min) / median pada w eksekusi terakhir; None bila belum cukup."""
    if len(ms) < w:
        return None
    t = ms[-w:]
    med = statistics.median(t)
    return (max(t) - min(t)) / med if med else None


def warmup_stable(ms):
    r = window_rho(ms)
    return r is not None and r <= RHO_STABLE


def run_condition(a, cond, tau_ms, out, log):
    k = "K%02d" % cond["K"]
    kind = "original" if cond["form"] == "O" else "rewritten"
    directory = a.odir if cond["form"] == "O" else a.rdir
    sql_file = find_file(directory, cond["query"], kind)
    sql = strip_sql(sql_file.read_text(encoding="utf-8"))
    sql_sha = sha_file(sql_file)
    tmp = out / "tmp"
    tmp.mkdir(exist_ok=True)
    if (out / "raw" / (k + "_run0.json")).exists() or list(
        (out / "raw").glob(k + "_run0_fail*")
    ):
        sys.exit(
            "Berkas mentah "
            + k
            + " sudah ada di "
            + str(out)
            + ". Berkas mentah tidak boleh ditimpa; pakai --out baru "
            "(mis. cek ulang I0 ke direktori terpisah)."
        )

    def record(run_label, res, attempt, extra=None):
        rec = {
            "K": k,
            "phase": a.phase,
            "db": a.db,
            "sf": a.sf,
            "level": a.level,
            "query": cond["query"],
            "form": cond["form"],
            "run": run_label,
            "attempt": attempt,
            "status": res["status"],
            "start": res["start"],
            "end": res["end"],
            "wall_s": res["wall_s"],
            "sql_sha256": sql_sha,
            "tau_ms": tau_ms,
            "settings": res.get("settings"),
        }
        if res["status"] == "ok":
            rec.update(extract(res["plan"]))
        if res["status"] == "error":
            rec["error"] = res.get("error")
        if extra:
            rec.update(extra)
        log.write(json.dumps(rec, ensure_ascii=False) + "\n")
        log.flush()
        return rec

    def save_raw(res, name):
        p = out / "raw" / name
        if res["status"] == "ok":
            p.write_text(
                json.dumps(res["plan"], indent=1), encoding="utf-8", newline="\n"
            )
        else:
            p.write_text(res["stderr"] or "", encoding="utf-8", newline="\n")
        return p

    def attempt_run(label, opts, io_timing, name_ok):
        """Eksekusi dengan ulangan teknis maksimal MAX_ATTEMPTS."""
        for att in range(1, MAX_ATTEMPTS + 1):
            res = execute(a, sql, opts, tau_ms, io_timing, tmp, k + "_" + label)
            flags = (
                technical_flags(res["start"], res["end"], a)
                if res["status"] == "ok"
                else []
            )
            if res["status"] == "error" or flags:
                save_raw(res, "%s_%s_fail%d.txt" % (k, label, att))
                record(label, res, att, {"technical_flags": flags, "failed": True})
                continue
            save_raw(res, name_ok)
            record(label, res, att)
            return res
        return None

    summary = {
        "K": k,
        "query": cond["query"],
        "form": cond["form"],
        "sf": a.sf,
        "level": a.level,
        "times_ms": [],
        "status": None,
    }

    # langkah 2: warm-up, diulang sampai stabil (Subbab 3.6.4)
    warm = attempt_run("run0", TIMED_OPTS, False, k + "_run0.json")
    if warm is None:
        summary["status"] = "gagal_teknis"
        return summary
    stationary = None  # None = tidak dinilai (warm-up pertama > WARMUP_LONG_S)
    if warm["status"] == "timeout":
        summary["status"] = "tersensor"
        summary["bound_ms_geq"] = tau_ms
        n = 0
    else:
        # n = 3 hanya di eksperimen utama; pilot dan uji asap selalu 5 (Subbab 3.6.6)
        n = 3 if (a.phase == "main" and warm["wall_s"] > WARMUP_LONG_S) else 5
        summary["n_planned"] = n
        warm_ms = [extract(warm["plan"])["execution_ms"]]
        warm_wall = warm["wall_s"]
        if warm["wall_s"] <= WARMUP_LONG_S:
            stationary = True
            while not warmup_stable(warm_ms):
                if len(warm_ms) >= WARMUP_MAX or warm_wall >= WARMUP_BUDGET_S:
                    stationary = False
                    break
                j = len(warm_ms)
                wres = attempt_run(
                    "wup%d" % j, TIMED_OPTS, False, "%s_wup%d.json" % (k, j)
                )
                if wres is None:
                    summary["status"] = "gagal_teknis"
                    summary["warmup_ms"] = warm_ms
                    return summary
                if wres["status"] == "timeout":
                    summary["status"] = "tersensor"
                    summary["bound_ms_geq"] = tau_ms
                    n = 0
                    break
                warm_ms.append(extract(wres["plan"])["execution_ms"])
                warm_wall += wres["wall_s"]
        summary["warmup_ms"] = warm_ms
        summary["warmup_n"] = len(warm_ms)
        summary["stationary"] = stationary

    # langkah 3: eksekusi terukur
    last_ok = None
    for i in range(1, n + 1):
        res = attempt_run("run%d" % i, TIMED_OPTS, False, "%s_run%d.json" % (k, i))
        if res is None:
            summary["status"] = "gagal_teknis"
            return summary
        if res["status"] == "timeout":
            summary["status"] = "tersensor"
            summary["bound_ms_geq"] = tau_ms
            break
        summary["times_ms"].append(extract(res["plan"])["execution_ms"])
        last_ok = res
    else:
        if n:
            summary["status"] = "tidak_stasioner" if stationary is False else "selesai"

    # langkah 4: eksekusi plan (setelah semua eksekusi terukur)
    if summary["status"] in ("selesai", "tidak_stasioner"):
        pres = attempt_run("plan", PLAN_OPTS, True, k + "_plan.json")
        if pres is not None and pres["status"] == "ok":
            summary["plan_structure_match"] = same_structure(
                last_ok["plan"], pres["plan"]
            )
        else:
            nres = execute(
                a, sql, PLAN_NOANALYZE_OPTS, tau_ms, False, tmp, k + "_planx"
            )
            save_raw(nres, k + "_plan_noanalyze.json")
            record("plan_noanalyze", nres, 1)
            summary["plan_note"] = "plan tanpa ANALYZE"
    else:
        nres = execute(a, sql, PLAN_NOANALYZE_OPTS, tau_ms, False, tmp, k + "_planx")
        save_raw(nres, k + "_plan_noanalyze.json")
        record("plan_noanalyze", nres, 1)
        summary["plan_note"] = "plan tanpa ANALYZE"

    # ringkasan (Subbab 3.7.2): hanya untuk kondisi selesai
    t = summary["times_ms"]
    if summary["status"] in ("selesai", "tidak_stasioner") and t:
        med = statistics.median(t)
        summary.update(
            n=len(t),
            median_ms=med,
            min_ms=min(t),
            max_ms=max(t),
            rho=(max(t) - min(t)) / med if med else None,
        )
    return summary


def cmd_run_block(a):
    tau_default = {"smoke": 2, "pilot": 10, "main": 60}[a.phase]
    tau_min = a.timeout_min if a.timeout_min else tau_default
    tau_ms = tau_min * 60 * 1000
    out = pathlib.Path(a.out)
    (out / "raw").mkdir(parents=True, exist_ok=True)
    if a.phase == "smoke":
        order = block_order(read_seed(a.seed_file), a.sf, a.level)
    else:
        order = read_order(a.order_dir, a.sf, a.level)
    if a.only:
        want = set(int(x.lstrip("K")) for x in a.only)
        order = [c for c in order if c["K"] in want]
    tag = "%s_%s_%s" % (a.phase, a.sf, a.level)
    print(
        "Blok",
        tag,
        "| tau =",
        tau_min,
        "menit | urutan:",
        ", ".join("K%02d" % c["K"] for c in order),
    )
    prepare_block(a)
    with (
        open(out / (tag + "_runs.jsonl"), "a", encoding="utf-8") as log,
        open(out / (tag + "_conditions.jsonl"), "a", encoding="utf-8") as clog,
    ):
        for cond in order:
            s = run_condition(a, cond, tau_ms, out, log)
            clog.write(json.dumps(s, ensure_ascii=False) + "\n")
            clog.flush()
            print(
                "K%02d %s-%s -> %s %s (warm-up %s)"
                % (
                    cond["K"],
                    cond["query"],
                    cond["form"],
                    s["status"],
                    s.get("median_ms", ""),
                    s.get("warmup_n", "-"),
                )
            )
    # manifest SHA-256 seluruh berkas keluaran blok ini
    man = out / (tag + "_MANIFEST_SHA256.csv")
    rows = ["file,sha256"]
    for p in sorted(list((out / "raw").glob("*")) + list(out.glob(tag + "_*.jsonl"))):
        rows.append(p.relative_to(out).as_posix() + "," + sha_file(p))
    man.write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
    print("Manifest:", man)


def main():
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    sub = ap.add_subparsers(dest="cmd", required=True)
    mo = sub.add_parser("make-orders")
    mo.add_argument("--seed-file", default="protocol/SEED.txt")
    mo.add_argument("--order-dir", default="protocol/order")
    rb = sub.add_parser("run-block")
    rb.add_argument("--phase", choices=["smoke", "pilot", "main"], required=True)
    rb.add_argument("--db", required=True)
    rb.add_argument("--sf", choices=SCALES, required=True)
    rb.add_argument("--level", choices=LEVELS, required=True)
    rb.add_argument("--seed-file", default="protocol/SEED.txt")
    rb.add_argument("--order-dir", default="protocol/order")
    rb.add_argument("--odir", default="./sql/queries/original")
    rb.add_argument("--rdir", default="./sql/queries/rewritten")
    rb.add_argument("--out", required=True)
    rb.add_argument(
        "--timeout-min", type=int, default=0, help="default: smoke 2, pilot 10, main 60"
    )
    rb.add_argument("--only", nargs="+", help="subset kondisi, mis. K01 K04 (uji asap)")
    rb.add_argument(
        "--restart-cmd",
        default="none",
        help="perintah restart layanan, mis. 'net stop ... && ...'",
    )
    rb.add_argument("--host")
    rb.add_argument("--port")
    rb.add_argument("--user")
    rb.add_argument("--psql", default="psql")
    rb.add_argument(
        "--hwinfo-csv",
        help="log CSV HWiNFO yang sedang aktif "
        "(wajib untuk pilot/main, opsional untuk smoke)",
    )
    a = ap.parse_args()
    if a.cmd == "make-orders":
        cmd_make_orders(a)
    else:
        cmd_run_block(a)


if __name__ == "__main__":
    main()
