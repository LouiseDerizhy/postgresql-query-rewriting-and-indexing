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

## 2026-12-02 ~20:04 | pilot SF1 blok I0 (percobaan 1) | SELESAI; K16 gagal_teknis
Versi runner: commit 2050454 (tidak berubah sejak entri 2026-12-01 ~23:28)
Lingkungan: autovacuum off; aplikasi lain ditutup; tercolok AC; pembaruan Windows ditunda; HWiNFO mencatat ke logs\g3\hwinfo_SF1_I0.csv (interval 1 detik; baris pertama 20:04:41)
Perintah:  python script\runner.py run-block --phase pilot --db tpch_sf1 --sf SF1 --level I0 --out logs\g3 --user postgres --hwinfo-csv logs\g3\hwinfo_SF1_I0.csv --restart-cmd "net stop $svc && net start $svc"
Berkas urutan: protocol\order\order_SF1_I0.csv; urutan eksekusi K04, K13, K01, K16, K25, K28
Hasil: K04 selesai (median 234,011 ms; rho 0,504; hanya run1 pencilan 349,354 ms, profil buffer run1-run5 identik, tanpa bendera HWiNFO, penyebab belum ditemukan); K13 tersensor (>= 600000 ms; plan tanpa ANALYZE); K01 selesai (median 227,473 ms; rho 0,013); K16 gagal_teknis; K25 tersensor (>= 600000 ms; plan tanpa ANALYZE); K28 selesai (median 1376,759 ms; rho 0,079; dua kelompok waktu, tanpa korelasi dengan buffer).
K16: tiga percobaan run1 ditandai thermal throttling HWiNFO (sampel 20:15:44, 20:15:50, 20:15:56); warm-up bersih. Plan identik, tanpa temp blocks, execution time 3.882-4.089 ms, jadi bukan galat PostgreSQL. Bukti tersimpan: logs\g3\raw\K16_run1_fail1-3.txt. Tidak dihapus atau ditimpa.
Penyimpangan protokol: tidak ada.
Selesai pukul: 20.28

## 2026-12-02 ~20:54 | pilot SF1 blok I0, pengulangan K16 (percobaan 2) | GAGAL teknis (run2)
Versi runner: commit 2050454
Alasan: K16 gagal_teknis pada percobaan 1 (thermal throttling). Jeda diam ±5 menit sebelum mulai (catatan, bukan bagian protokol). Hasil percobaan 1 tidak dihapus.
Perintah: python script\runner.py run-block --phase pilot --db tpch_sf1 --sf SF1 --level I0 --out logs\g3_ulang1 --only K16 --user postgres --hwinfo-csv logs\g3_ulang1\hwinfo_SF1_I0_ulang1.csv --restart-cmd "net stop $svc && net start $svc"
Hasil: run0 dan run1 lolos; run2 gagal teknis pada tiga percobaan (bendera Core Thermal Throttling pada 20:54:59, 20:55:05, 20:55:11). Pada HWiNFO, bendera muncul pada sampel segera setelah puncak suhu inti 82-89 °C; puncak suhu naik antar-eksekusi (≈76, 78, 89, 82, 87 °C). Core Clocks ≈ 4190 MHz (turbo). Penyebab: akumulasi panas selama eksekusi beruntun; jeda diam sebelum blok tidak mengubahnya. Bukti: logs\g3_ulang1\ (raw\K16_run2_fail*.txt, hwinfo_SF1_I0_ulang1.csv).
Penyimpangan protokol: tidak ada.

## 2026-12-02 ~21:01 | pilot SF1 blok I0, pengulangan K16 (percobaan 3) | GAGAL teknis (run0)
Versi runner: commit 2050454
Alasan: pengulangan K16 setelah percobaan 2 gagal; perubahan lingkungan yang dicoba: powercfg PROCTHROTTLEMAX 99 (tidak berefek: Core Clocks tidak pernah di bawah 4190 MHz, termasuk saat idle).
Perintah: python script\runner.py run-block --phase pilot --db tpch_sf1 --sf SF1 --level I0 --out logs\g3_ulang2 --only K16 --user postgres --hwinfo-csv logs\g3_ulang2\hwinfo_SF1_I0_ulang2.csv --restart-cmd "net stop $svc && net start $svc"
Hasil: warm-up run0 gagal teknis pada tiga percobaan (Core Thermal Throttling pada 21:01:42, 21:01:49, 21:01:55). Suhu inti naik dari ≈50 ke ≈80 °C dalam 1 detik, lalu puncak 97 dan 92 °C pada detik terakhir; execution time 4,03-4,21 s. Beban tak dikenal 21:04:16-21:05:30 (bukan dari runner).
Penyimpangan protokol: tidak ada.

## 2026-12-02 ~21:50 | perubahan lingkungan pilot (usulan, belum final sampai G3) | DITERAPKAN
Perubahan: Windows power plan (AC): PERFBOOSTMODE 0 (Turbo Boost dimatikan), PROCTHROTTLEMAX 100 (dikembalikan dari 99), SYSCOOLPOL 1 (active cooling). Perintah: powercfg /setacvalueindex SCHEME_CURRENT SUB_PROCESSOR PERFBOOSTMODE 0 (dan seterusnya), lalu powercfg /setactive SCHEME_CURRENT.
Defender: Dinonaktifkan (pengecualian yang ditambahkan; status perlindungan waktu nyata saat sesi: dinonaktifkan)
Alasan: K16 gagal teknis tiga kali (thermal throttling, puncak 82-97 °C) pada Core Clocks ≈ 4190 MHz; PROCTHROTTLEMAX 99 tidak berefek.
Verifikasi (HWiNFO, K16): Core Clocks saat beban 2491-2496 MHz (sebelumnya ≈ 4190); suhu inti puncak 54 °C; sampel throttling Yes: 0.
Dampak: hasil blok I0 percobaan 1 (lingkungan lama, Turbo aktif) diarsipkan dan tidak dicampur dengan hasil lingkungan baru; blok I0 diulang penuh.

## 2026-12-02 ~21:53 | pilot SF1 blok I0, pengulangan K16 (percobaan 4) | LULUS
Versi runner: commit 2050454
Alasan: pengulangan K16 setelah perubahan lingkungan di atas.
Perintah: python script\runner.py run-block --phase pilot --db tpch_sf1 --sf SF1 --level I0 --out logs\g3_ulang3 --only K16 --user postgres --hwinfo-csv logs\g3_ulang3\hwinfo_SF1_I0_ulang3.csv --restart-cmd "net stop $svc && net start $svc"
Hasil: K16 selesai (n 5; median 5283,034 ms; min 5206,266; max 5586,893; rho 0,072); tanpa bendera throttling. Core Clocks saat beban 2491-2496 MHz; suhu inti puncak 54 °C. Hasil ini tidak masuk perhitungan δ; K16 diukur ulang pada blok I0 penuh di lingkungan baru.
Penyimpangan protokol: tidak ada.