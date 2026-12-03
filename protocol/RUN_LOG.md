# RUN_LOG (append-only; satu entri per sesi eksekusi; tanpa kata sandi)
Konvensi (ditambahkan 2026-12-03): waktu pada judul entri = waktu mulai eksekusi dari kolom start pertama pada *_runs.jsonl (WIB, UTC+7); tanda "~" = tidak ada catatan mesin. Koreksi atas entri lama ditulis di tempat dengan penanda ⟦...⟧ yang memuat nilai semula; versi sebelum koreksi tersimpan di riwayat git. Entri "koreksi" di akhir berkas merinci sumber dan hal yang masih ⚠.

## 2026-12-01 ~23:10 ⟦tanpa catatan mesin⟧ | smoke3 (percobaan 1) | GAGAL, tanpa data
Perintah: python script\runner.py run-block --phase smoke --db tpch_sf01 --sf SF1 --level I0 --out logs\smoke3 --only K01 K04 --user postgres --hwinfo-csv logs\smoke3\hwinfo.csv --restart-cmd "net stop postgresql-x64-18 && net start postgresql-x64-18"
Hasil: System error 5 (Access is denied) saat restart layanan; PowerShell belum admin. Tidak ada kondisi dieksekusi.

## 2026-12-01 23:13:08 ⟦semula ~23:13⟧ | smoke3 (uji 1: restart + HWiNFO) | LULUS
Versi runner: salinan kerja runner.py yang belum di-commit ⟦semula: "commit 2050454"; commit 2050454 baru dibuat 2026-12-01 23:27:57, sesudah uji ini; kesamaan isi dengan 2050454 diasumsikan dan tidak dapat diverifikasi karena SHA-256 saat uji tidak dicatat⟧
Lingkungan: autovacuum off; aplikasi lain ditutup; HWiNFO mencatat ke logs\smoke3\hwinfo.csv (interval 1 detik)
Perintah: (sama dengan di atas, dijalankan dari PowerShell admin)
Hasil: restart berhasil (pg_postmaster_start_time 2026-11-24 23:18:14 -> 2026-12-01 23:13:06); K04 selesai (median 22,44 ms, rho 0,039); K01 selesai (median 24,43 ms, rho 0,041); tidak ada kegagalan teknis.
⟦Catatan 2026-12-03: perintah memakai --db tpch_sf01 dengan --sf SF1. Median 22-24 ms jauh di bawah SF1 (Q2 ±230-370 ms), sehingga uji ini berjalan pada basis data SF0.1 dan "SF1" hanya label. Terkonfirmasi 2026-12-03: SELECT count(*) FROM lineitem pada tpch_sf01 = 600572 baris (skala 0,1).⟧

## 2026-12-01 23:14:06 ⟦semula ~23:18; catatan jsonl pertama K13 run0 23:14:06.215, terakhir plan_noanalyze 23:15:06.309⟧ | smoke3 (uji 2: jalur sensor) | LULUS
Versi runner: salinan kerja yang belum di-commit (lihat uji 1)
Perintah: python script\runner.py run-block --phase smoke --db tpch_sf1 --sf SF1 --level I0 --out logs\smoke3 --only K13 --timeout-min 1 --user postgres --hwinfo-csv logs\smoke3\hwinfo.csv
Hasil: K13 tersensor (bound >= 60000 ms), plan tanpa ANALYZE tersimpan; pg_stat_activity bersih (tidak ada kueri tertinggal).

## 2026-12-01 23:27:57 ⟦semula ~23:28; = waktu commit⟧ | Versi runner untuk pilot
Commit runner.py: 2050454
SHA-256 runner.py: 3F5CDD90D62C294E1942F6B5532A52625A81B7E94C9BF66EEC41320368ACFCE2
Catatan: tidak ada perubahan runner.py sesudah commit ini; perubahan berikutnya dicatat sebagai penyimpangan.

## 2026-12-02 20:04:59 ⟦semula ~20:04; HWiNFO baris pertama 20:04:41⟧ | pilot SF1 blok I0 (percobaan 1; lingkungan lama, Turbo aktif) | SELESAI; K16 gagal_teknis
Versi runner: commit 2050454 (tidak berubah sejak entri 2026-12-01 23:27:57)
Lingkungan: autovacuum off; aplikasi lain ditutup; tercolok AC; pembaruan Windows ditunda; Microsoft Defender aktif dengan pengecualian direktori data PostgreSQL ⟦ditambahkan 2026-12-03⟧; HWiNFO mencatat ke logs\g3\hwinfo_SF1_I0.csv (interval 1 detik)
Perintah:  python script\runner.py run-block --phase pilot --db tpch_sf1 --sf SF1 --level I0 --out logs\g3 --user postgres --hwinfo-csv logs\g3\hwinfo_SF1_I0.csv --restart-cmd "net stop $svc && net start $svc"
Berkas urutan: protocol\order\order_SF1_I0.csv; urutan eksekusi K04, K13, K01, K16, K25, K28
Hasil: K04 selesai (median 234,011 ms; rho 0,504; hanya run1 pencilan 349,354 ms, profil buffer run1-run5 identik, tanpa bendera HWiNFO, penyebab belum ditemukan); K13 tersensor (>= 600000 ms; plan tanpa ANALYZE); K01 selesai (median 227,473 ms; rho 0,013); K16 gagal_teknis; K25 tersensor (>= 600000 ms; plan tanpa ANALYZE); K28 selesai (median 1376,759 ms; rho 0,079; dua kelompok waktu, tanpa korelasi dengan buffer).
K16: tiga percobaan run1 ditandai thermal throttling HWiNFO (sampel 20:15:44, 20:15:50, 20:15:56); warm-up bersih. Plan identik, tanpa temp blocks, execution time 3882-4089 ms ⟦semula "3.882-4.089 ms", ambigu terhadap pemisah ribuan⟧, jadi bukan galat PostgreSQL. Bukti tersimpan: logs\g3\raw\K16_run1_fail1-3.txt. Tidak dihapus atau ditimpa.
Penyimpangan protokol: tidak ada.
Selesai pukul: 20:28 ⟦catatan mesin: catatan terakhir pada runs.jsonl berakhir 20:26:21; selisih ±2 menit belum dijelaskan, kemungkinan penyelesaian blok atau penutupan konsol⟧

## 2026-12-02 20:54:42 ⟦semula ~20:54⟧ | pilot SF1 blok I0, pengulangan K16 (percobaan 2; lingkungan lama) | GAGAL teknis (run2)
Versi runner: commit 2050454
Alasan: K16 gagal_teknis pada percobaan 1 (thermal throttling). Jeda diam ±5 menit sebelum mulai (catatan, bukan bagian protokol). Hasil percobaan 1 tidak dihapus.
Lingkungan: Turbo aktif; Defender aktif dengan pengecualian direktori data ⟦ditambahkan 2026-12-03⟧
Perintah: python script\runner.py run-block --phase pilot --db tpch_sf1 --sf SF1 --level I0 --out logs\g3_ulang1 --only K16 --user postgres --hwinfo-csv logs\g3_ulang1\hwinfo_SF1_I0_ulang1.csv --restart-cmd "net stop $svc && net start $svc"
Hasil: run0 dan run1 lolos; run2 gagal teknis pada tiga percobaan (bendera Core Thermal Throttling pada 20:54:59, 20:55:05, 20:55:11). Pada HWiNFO, bendera muncul pada sampel segera setelah puncak suhu inti 82-89 °C; puncak suhu naik antar-eksekusi (≈76, 78, 89, 82, 87 °C). Core Clocks ≈ 4190 MHz (turbo). Penyebab: akumulasi panas selama eksekusi beruntun; jeda diam sebelum blok tidak mengubahnya. ⟦DIGANTI 2026-12-03: dugaan "akumulasi panas" tidak tahan uji. Pada percobaan 3, warm-up run0 yang mulai dari ≈50 °C pun mencapai 97 °C. Penyebab yang dipegang: beban paralel K16 pada frekuensi turbo melampaui batas termal pada setiap eksekusi.⟧ Bukti: logs\g3_ulang1\ (raw\K16_run2_fail*.txt, hwinfo_SF1_I0_ulang1.csv).
⟦Ditambahkan 2026-12-03: beban CPU tak dikenal 20:55:31-20:56:19 (sesudah eksekusi berakhir 20:55:10; bukan dari runner; penyebab tidak diketahui).⟧
Penyimpangan protokol: tidak ada.

## 2026-12-02 21:01:37 ⟦semula ~21:01⟧ | pilot SF1 blok I0, pengulangan K16 (percobaan 3; lingkungan lama) | GAGAL teknis (run0)
Versi runner: commit 2050454
Alasan: pengulangan K16 setelah percobaan 2 gagal; perubahan lingkungan yang dicoba (dilakukan antara 20:55 dan 21:01:37): powercfg PROCTHROTTLEMAX 99 (tidak berefek: Core Clocks tidak pernah di bawah 4190 MHz, termasuk saat idle).
Lingkungan: Turbo aktif; Defender aktif dengan pengecualian direktori data ⟦ditambahkan 2026-12-03⟧
Perintah: python script\runner.py run-block --phase pilot --db tpch_sf1 --sf SF1 --level I0 --out logs\g3_ulang2 --only K16 --user postgres --hwinfo-csv logs\g3_ulang2\hwinfo_SF1_I0_ulang2.csv --restart-cmd "net stop $svc && net start $svc"
Hasil: warm-up run0 gagal teknis pada tiga percobaan (Core Thermal Throttling pada 21:01:42, 21:01:49, 21:01:55). Suhu inti naik dari ≈50 ke ≈80 °C dalam 1 detik, lalu puncak 97 dan 92 °C pada detik terakhir; execution time 4,03-4,21 s. Beban tak dikenal 21:04:16-21:05:30 (bukan dari runner; sesudah eksekusi berakhir 21:01:54).
Penyimpangan protokol: tidak ada.

## 2026-12-02 ~21:50 ⚠ ⟦tanpa catatan mesin; terjadi antara 21:05:30 dan 21:53:28⟧ | perubahan lingkungan pilot (usulan, belum final sampai G3) | DITERAPKAN
Perubahan 1, Windows power plan (AC), PowerShell administrator: powercfg /setacvalueindex SCHEME_CURRENT SUB_PROCESSOR PROCTHROTTLEMAX 100 (dikembalikan dari 99); powercfg /setacvalueindex SCHEME_CURRENT SUB_PROCESSOR PERFBOOSTMODE 0 (Turbo Boost mati); powercfg /setacvalueindex SCHEME_CURRENT SUB_PROCESSOR SYSCOOLPOL 1 (active cooling); lalu powercfg /setactive SCHEME_CURRENT. ⟦perintah lengkap menggantikan "(dan seterusnya)"⟧
Perubahan 2, Microsoft Defender: semua sakelar perlindungan Windows Security dimatikan selama sesi pengukuran, termasuk perlindungan waktu nyata; pengecualian pemindaian yang pernah ditambahkan tidak berfungsi selama pemindaian mati. ⟦semula: "Dinonaktifkan (pengecualian yang ditambahkan; status perlindungan waktu nyata saat sesi: dinonaktifkan)", ambigu⟧
Alasan: K16 gagal teknis tiga kali (thermal throttling, puncak 82-97 °C) pada Core Clocks ≈ 4190 MHz; PROCTHROTTLEMAX 99 tidak berefek.
Verifikasi (HWiNFO, K16 percobaan 4, ~21:53): Core Clocks saat beban 2491-2496 MHz (sebelumnya ≈ 4190); suhu inti puncak 54 °C; sampel throttling Yes: 0.
Dampak: hasil blok I0 percobaan 1 (lingkungan lama, Turbo aktif) diarsipkan dan tidak dicampur dengan hasil lingkungan baru; blok I0 diulang penuh.

## 2026-12-02 21:53:28 ⟦semula ~21:53⟧ | pilot SF1 blok I0, pengulangan K16 (percobaan 4; lingkungan baru) | LULUS
Versi runner: commit 2050454
Alasan: pengulangan K16 setelah perubahan lingkungan di atas.
Perintah: python script\runner.py run-block --phase pilot --db tpch_sf1 --sf SF1 --level I0 --out logs\g3_ulang3 --only K16 --user postgres --hwinfo-csv logs\g3_ulang3\hwinfo_SF1_I0_ulang3.csv --restart-cmd "net stop $svc && net start $svc"
Hasil: K16 selesai (n 5; median 5283,034 ms; min 5206,266; max 5586,893; rho 0,072); tanpa bendera throttling. Core Clocks saat beban 2491-2496 MHz; suhu inti puncak 54 °C. Hasil ini tidak masuk perhitungan δ; K16 diukur ulang pada blok I0 penuh di lingkungan baru.
Penyimpangan protokol: tidak ada.

## 2026-12-02 22:06:08 ⟦semula ~22:02⟧ | pilot SF1 blok I0 (percobaan 2, lingkungan baru) | SELESAI; tanpa kegagalan teknis
Versi runner: commit 2050454
Lingkungan: Turbo Boost mati (PERFBOOSTMODE 0), tercolok AC, aplikasi lain ditutup; Defender: perlindungan waktu nyata mati (lihat entri ~21:50); HWiNFO mencatat ke logs\g3_lingkungan2\hwinfo_SF1_I0.csv (interval 1 detik)
Perintah: python script\runner.py run-block --phase pilot --db tpch_sf1 --sf SF1 --level I0 --out logs\g3_lingkungan2 --user postgres --hwinfo-csv logs\g3_lingkungan2\hwinfo_SF1_I0.csv --restart-cmd "net stop $svc && net start $svc"
Berkas urutan: protocol\order\order_SF1_I0.csv; urutan K04, K13, K01, K16, K25, K28
Hasil: K04 selesai (median 367,036 ms; rho 0,262; hanya run1 pencilan 462,171 ms, berulang dari percobaan 1); K13 tersensor (>= 600000 ms); K01 selesai (median 362,804 ms; rho 0,019); K16 selesai (median 5885,379 ms; rho 0,109); K25 tersensor (>= 600000 ms); K28 selesai (median 2197,664 ms; rho 0,013).
HWiNFO: 1446 baris; Core Clocks saat beban 2491,4-2496,3 MHz; suhu inti puncak 56 °C; sampel throttling Yes: 0.
Catatan: δ_SF1 sementara = 0,30 (dari K04) > 0,20, sehingga aturan 19b berlaku; penelusuran sumber variasi dilakukan sebelum blok I1. Selesai pukul: 22:29 ⟦runs.jsonl berakhir 22:28:08⟧
Penyimpangan protokol: tidak ada.

## 2026-12-02 23:02:05 ⟦semula ~23:03⟧ | diagnostik 19b: K01 sendirian setelah restart (tidak masuk δ) | SELESAI
Versi runner: commit 2050454 ⟦ditambahkan 2026-12-03; sebelumnya tidak tertulis⟧
Alasan: menguji apakah pencilan eksekusi terukur pertama pada K04 adalah efek posisi (kondisi pertama setelah restart).
Lingkungan: Turbo Boost mati; Defender: perlindungan waktu nyata mati ⟦ditambahkan 2026-12-03⟧
Perintah: python script\runner.py run-block --phase pilot --db tpch_sf1 --sf SF1 --level I0 --out logs\g3_diag_K01 --only K01 --user postgres --hwinfo-csv logs\g3_diag_K01\hwinfo_diag_K01.csv --restart-cmd "net stop $svc && net start $svc"
Hasil: K01 selesai (n 5; median 359,807 ms; min 358,322; max 361,943; rho 0,010). Eksekusi terukur pertama tidak lambat; efek posisi pasca-restart tidak terbukti untuk Q2-O. Selisih median terhadap K01 dalam blok (362,804 ms) 0,8%.
Penyimpangan protokol: tidak ada.

## 2026-12-02 ~23:05 ⚠ ⟦semula ~23:05; waktu penulisan tidak tercatat, setelah 23:02:21⟧ | analisis K04 (tanpa eksekusi baru) | SELESAI
Hasil: Workers Launched 2 dari 2 pada semua eksekusi K04 di kedua lingkungan; planning time run1 sama dengan run2-run5. Pola execution time run0 > run1 > run2-run5 berulang pada dua sesi (lingkungan lama 486,6/349,4/231,5 ms; baru 553,5/462,2/366,0 ms). K01 dan K28 tidak menunjukkan pola ini. Mekanisme belum diketahui. Keputusan jumlah warm-up ditunda sampai data blok I1 dan I2 tersedia (sebelum G3).
Penyimpangan protokol: tidak ada.

## 2026-12-03 ~20:30 | koreksi timestamp dan isi entri lama (entri lama diubah di tempat dengan penanda ⟦⟧) | CATATAN
Menggantikan entri "klarifikasi 2026-12-02 ~23:15" pada versi berkas sebelumnya: entri itu sebenarnya ditulis 2026-12-03, bukan 2026-12-02 ~23:15, dan urutannya mendahului entri analisis K04.
Sumber waktu eksak: kolom start dan end pada logs\*\*_runs.jsonl dan git log --date=iso (+0700), konsisten satu sama lain. Rentang eksekusi:
- smoke (tanpa entri; commit c563801): 2026-12-01 22:23:21-22:23:53 (14 catatan)
- smoke2 (tanpa entri; commit c563801): 2026-12-01 22:47:59-22:50:52 (21)
- smoke3 (uji 1 dan 2): 2026-12-01 23:13:08-23:15:06 (16); commit runner 2050454 pukul 23:27:57
- g3 (blok I0 percobaan 1): 2026-12-02 20:04:59-20:26:21 (29)
- g3_ulang1: 20:54:42-20:55:10 (5); g3_ulang2: 21:01:37-21:01:54 (3); g3_ulang3: 21:53:28-21:54:19 (7)
- g3_lingkungan2 (blok I0 percobaan 2): 22:06:08-22:28:08 (32)
- g3_diag_K01: 23:02:05-23:02:21 (7)
Perubahan isi: (1) versi runner smoke3 bukan 2050454 tetapi salinan kerja belum di-commit, kesamaan isi tidak dapat diverifikasi; (2) perintah powercfg dilengkapi; (3) status Defender per sesi dinyatakan eksplisit: aktif dengan pengecualian direktori data pada sesi lingkungan lama, perlindungan waktu nyata mati pada sesi sejak ~21:50; (4) dugaan penyebab "akumulasi panas" pada K16 percobaan 2 diganti; (5) "20.28" dibaca 20:28; (6) rentang "3.882-4.089 ms" diperjelas menjadi 3882-4089 ms; (7) versi runner diagnostik K01 ditambahkan; (8) beban tak dikenal 20:55:31-20:56:19 ditambahkan.
Pemeriksaan Defender 2026-12-03 20:29 (Get-MpComputerStatus): RealTimeProtectionEnabled False; AntivirusEnabled True. Ini keadaan saat pemeriksaan, bukan bukti keadaan pada sesi 2026-12-02. Dari sesi pilot berikutnya, keadaan ini diperiksa dan dicatat di awal setiap sesi.
Observasi yang belum tercatat: median K16 pada lingkungan baru berbeda 11,4% antar-sesi (5283,034 ms pada percobaan 4 vs 5885,379 ms pada blok I0 percobaan 2) dengan konfigurasi yang dinyatakan sama; penyebab belum diketahui.
Terverifikasi 2026-12-03 dari smoke_SF1_I0_runs.jsonl: uji 2 smoke3 (K13, timeout 1 menit) berjalan 23:14:06-23:15:06 (run0 timeout 60,1 s), bukan ~23:18; uji 1 berakhir ±23:13:38. Basis data tpch_sf01, tpch_sf1, tpch_sf10, tpch_mini ada pada daftar psql -l.
Skala tpch_sf01 terkonfirmasi: lineitem = 600572 baris (SF0.1); uji 1 smoke3 berjalan pada SF0.1.
⚠ Belum dapat diverifikasi: (a) waktu perubahan lingkungan ~21:50 (antara 21:05:30 dan 21:53:28); (b) selisih ±2 menit antara "Selesai pukul" dan akhir jsonl pada blok I0 percobaan 1; (c) waktu penulisan entri analisis K04; (d) penyebab beban CPU tak dikenal 20:55:31-20:56:19 dan 21:04:16-21:05:30 (Defender dicurigai, belum dikonfirmasi).
Penyimpangan protokol: tidak ada.