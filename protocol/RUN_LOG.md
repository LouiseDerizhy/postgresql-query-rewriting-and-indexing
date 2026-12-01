# RUN_LOG (append-only; satu entri per sesi eksekusi; tanpa kata sandi)

## 2026-12-01 ~23:10 | smoke3 (percobaan 1) | GAGAL, tanpa data
Perintah: python script\runner.py run-block --phase smoke --db tpch_sf01 --sf SF1 --level I0 --out logs\smoke3 --only K01 K04 --user postgres --hwinfo-csv logs\smoke3\hwinfo.csv --restart-cmd "net stop postgresql-x64-18 && net start postgresql-x64-18"
Hasil: System error 5 (Access is denied) saat restart layanan; PowerShell belum admin. Tidak ada kondisi dieksekusi.

## 2026-12-01 ~23:13 | smoke3 (uji 1: restart + HWiNFO) | LULUS
Versi runner: commit <7 karakter>
Lingkungan: autovacuum off; aplikasi lain ditutup; HWiNFO mencatat ke logs\smoke3\hwinfo.csv (interval 1 detik)
Perintah: (sama dengan di atas, dijalankan dari PowerShell admin)
Hasil: restart berhasil (pg_postmaster_start_time 2026-11-24 23:18:14 -> 2026-12-01 23:13:06); K04 selesai (median 22,44 ms, rho 0,039); K01 selesai (median 24,43 ms, rho 0,041); tidak ada kegagalan teknis.

## 2026-12-01 ~23:18 | smoke3 (uji 2: jalur sensor) | LULUS
Perintah: python script\runner.py run-block --phase smoke --db tpch_sf1 --sf SF1 --level I0 --out logs\smoke3 --only K13 --timeout-min 1 --user postgres --hwinfo-csv logs\smoke3\hwinfo.csv
Hasil: K13 tersensor (bound >= 60000 ms), plan tanpa ANALYZE tersimpan; pg_stat_activity bersih (tidak ada kueri tertinggal).

## 2026-12-01 ~23:28 | Versi runner untuk pilot
Commit runner.py: 2050454
SHA-256 runner.py: 3F5CDD90D62C294E1942F6B5532A52625A81B7E94C9BF66EEC41320368ACFCE2
Catatan: tidak ada perubahan runner.py sesudah commit ini; perubahan berikutnya dicatat sebagai penyimpangan.