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

## 2026-12-02 ~21:50 ⟦tanpa catatan mesin; terjadi antara 21:05:30 dan 21:53:28⟧ | perubahan lingkungan pilot (usulan, belum final sampai G3) | DITERAPKAN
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

## 2026-12-02 ~23:05 ⟦semula ~23:05; waktu penulisan tidak tercatat, setelah 23:02:21⟧ | analisis K04 (tanpa eksekusi baru) | SELESAI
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

## 2026-12-03 ~21:05 | pemeriksaan lingkungan sebelum blok I1 | LULUS
Versi repositori: commit 4826977 (2026-12-03 20:53:12 +0700), "log: pilot SF1 I0 lingkungan baru (Turbo mati), diagnostik K01, koreksi timestamp RUN_LOG"
Versi runner: SHA-256 script\runner.py = 3F5CDD90D62C294E1942F6B5532A52625A81B7E94C9BF66EEC41320368ACFCE2 (sama dengan commit 2050454)
Skema daya: High performance (6fecc5ae-f350-48a5-b669-b472cb895ccf); PERFBOOSTMODE AC = 0x00000000 (Disabled), DC = 0x00000002; diperiksa dengan powercfg /qh SCHEME_CURRENT 54533251-82be-4824-96c1-47b60b740d00 be337238-0d82-4146-a960-4f3749d470c7. Catatan: powercfg /query dengan alias tidak menampilkan pengaturan ini karena tersembunyi; gunakan /qh.
Defender (Get-MpComputerStatus, 2026-12-03 20:29): RealTimeProtectionEnabled False; AntivirusEnabled True.
Penyimpangan protokol: tidak ada.

## 2026-12-03 ~21:25 | pembuatan indeks I1 pada tpch_sf1 (pilot SF1) | SELESAI
Berkas: sql\indexes\create_indexes_I1.sql (Lampiran B.2); skema daya dan Defender sama dengan entri ~21:05
Perintah: psql -U postgres -d tpch_sf1 -c "\timing on" -f sql\indexes\create_indexes_I1.sql
Hasil (psql \timing, satu pengukuran; urutan sesuai berkas): ix1_nation_regionkey 43,396 ms; ix1_supplier_nationkey 19,011 ms; ix1_partsupp_suppkey 736,547 ms; ix1_lineitem_partkey 4460,854 ms; ix1_lineitem_suppkey 4318,119 ms; total 9577,927 ms. Jumlah indeks skema public = 13 (I0 8 + I1 5).
Ukuran indeks: 93315072 byte (≈ 89,0 MiB); lineitem_partkey 45080576; lineitem_suppkey 42622976; partsupp_suppkey 5505024; supplier_nationkey 90112; nation_regionkey 16384 byte
Penyimpangan protokol: tidak ada.

## 2026-12-03 21:39:16 | pilot SF1 blok I1 (lingkungan baru) | SELESAI; tanpa kegagalan teknis
Versi runner: commit 2050454 (SHA-256 3F5CDD90...FCE2, diperiksa ~21:05); skrip ringkasan: script\hwinfo_summarize.py (SHA-256 8CA679EA62A64F725398A8876A0B5E15FB45F4F834087BEE63879983224DABD8)
Lingkungan: skema daya High performance (6fecc5ae-f350-48a5-b669-b472cb895ccf); PERFBOOSTMODE AC = 0x00000000 (diperiksa ~21:05 dengan powercfg /qh); tercolok AC; Defender: RealTimeProtectionEnabled False (terakhir diperiksa 20:29; tidak diperiksa ulang sebelum blok); HWiNFO ke logs\g3_lingkungan2\hwinfo_SF1_I1.csv
Indeks: I1 (13 indeks) dibuat pada entri ~21:25; ukuran total 93315072 byte (≈ 89,0 MiB)
Perintah: python script\runner.py run-block --phase pilot --db tpch_sf1 --sf SF1 --level I1 --out logs\g3_lingkungan2 --user postgres --hwinfo-csv logs\g3_lingkungan2\hwinfo_SF1_I1.csv --restart-cmd "net stop $svc && net start $svc"
Hasil (median ms; rho): K29 Q20-R 1956,249; 0,056. K05 Q2-R 322,904; 0,238 (satu lonjakan run4 394,811). K26 Q20-O 847,410; 0,008. K02 Q2-O 302,678; 0,044. K14 Q17-O 1767,748; 0,168 (satu lonjakan run3 2058,131). K17 Q17-R 4432,686; 0,014. Urutan sesuai berkas conditions.jsonl; seluruh kondisi selesai, tidak ada yang tersensor.
HWiNFO (jendela runs.jsonl ±1 s; 164 baris; 6 baris beban>20%): Core Clocks saat beban 2491,4-2495,7 MHz; suhu inti puncak 52 °C; throttling Yes 0; power-limit exceeded 0. Ulang dengan ambang beban 5%: 122 dari 164 baris; Core Clocks saat beban 2491,4-2495,7 MHz; suhu puncak 52,0 °C; throttling Yes 0.
Catatan: K13 dan K25 tersensor pada I0 (τ = 10 menit) tetapi selesai pada I1 (K14, K26). Pola run0 > run1 > run2 pada Q2-R (K04, I0) tidak berulang pada K05 (I1). δ_SF1 sementara tetap 0,30 (K04); kelayakan δ_SF1 terpenuhi (I0 dan I1); aturan 19b berlaku; I2 belum diukur.
Penyimpangan protokol: tidak ada.

## 2026-12-03 ~22:10 | analisis lonjakan blok I1 (tanpa eksekusi baru) | SELESAI
Sumber: runs.jsonl dan hwinfo_SF1_I1.csv (script\hwinfo_summarize.py --baris; interval sampel 1 detik).
K05 run4 (21:40:00,876-01,379; wall 503 ms vs 401-409 ms pada eksekusi lain; execution time 394,811 ms vs median 322,904 ms, +22%): sampel beban 10,4% dan 13,3% setara tetangga (10,1-11,2%); Core Clocks 2492-2494 MHz; suhu 44-49 °C; throttling Yes 0.
K14 run3 (21:40:59,243-21:41:01,383; wall 2140 ms vs 1840-1850 ms; execution time 2058,131 ms vs median 1767,748 ms, +16%): satu sampel beban 24,2% pada 21:41:01,432; sampel 18,1% pada 21:40:57,410 tidak disertai lonjakan pada run2; Core Clocks 2492-2495 MHz; suhu ≤ 49 °C; throttling Yes 0.
Kesimpulan: penyebab kedua lonjakan tidak teridentifikasi pada log HWiNFO; resolusi 1 detik tidak memadai untuk eksekusi 0,4 detik. Tidak ada kegagalan teknis menurut kriteria 19e; tidak ada pengulangan. Lonjakan tetap masuk perhitungan ρ dan δ.
Penyimpangan protokol: tidak ada.

## 2026-12-03 ~22:40 | analisis plan K14 dan K26 (blok I1; tanpa eksekusi baru) | SELESAI
Sumber: logs\g3_lingkungan2\raw\K14_plan.json dan K26_plan.json; ringkasan dengan script\plan_summarize.py (SHA-256 51ED74B05F044DCAD64BAC25F6AC5D0F9285BB01D9E0DE8CCC8D65EFEA525D69 ⟦diisi 2026-12-07 dari berkas yang ada; sama dengan nilai pada entri ~22:50; semula ⚠⟧).
K14 (Q17-O, I1): Hash Join antara Seq Scan lineitem (6001215 baris) dan Hash part (204 baris); SubPlan 1 dievaluasi 6088 kali lewat Bitmap Index Scan USING ix1_lineitem_partkey (±30,7 baris per panggilan). Execution Time pada berkas plan (timing menyala) 2010,261 ms; median pengukuran (TIMING OFF) 1767,748 ms.
K26 (Q20-O, I1): SubPlan 1 dievaluasi 8508 kali lewat Bitmap Heap Scan pada lineitem dengan BitmapAnd ix1_lineitem_partkey dan ix1_lineitem_suppkey (±1,14 baris per panggilan); join lain memakai pk_partsupp dan ix1_supplier_nationkey. Execution Time pada berkas plan 845,112 ms; median pengukuran 847,410 ms.
Belum diperiksa: plan I0 (K13, K25) dan plan R (K17, K29, K16, K28). Tidak ada klaim mekanisme sebelum plan itu dibaca.
Penyimpangan protokol: tidak ada.

## 2026-12-03 ⟦waktu tulis tidak tercatat; menurut urutan berkas antara entri ~22:40 dan entri 22:49:20; semula ~22:50 ⚠⟧ | analisis plan blok I0 dan I1 (tanpa eksekusi baru) | SELESAI
Sumber: logs\g3_lingkungan2\raw\K13_plan_noanalyze.json, K25_plan_noanalyze.json, K14_plan.json, K16_plan.json, K17_plan.json, K26_plan.json, K28_plan.json, K29_plan.json; ringkasan dengan script\plan_summarize.py (SHA-256 51ED74B05F044DCAD64BAC25F6AC5D0F9285BB01D9E0DE8CCC8D65EFEA525D69). Plan I0 untuk K13 dan K25 tanpa ANALYZE: hanya perkiraan.
O: pada I0 (K13, K25) SubPlan 1 = Seq Scan lineitem per evaluasi. Pada I1 (K14, K26) SubPlan 1 dievaluasi 6088 dan 8508 kali lewat Bitmap Index Scan (ix1_lineitem_partkey; K26 juga BitmapAnd dengan ix1_lineitem_suppkey).
R: pada kedua level (K16, K17, K28, K29) lineitem dipindai penuh dan di-agregasi untuk semua grup (Q17: 200000 grup untuk 204 part; Q20: 909455 baris menjadi 543210 grup). K16 (I0) menghitung agregat itu pada tiga proses (loops 3). K17 (I1) memakai Index Scan ix1_lineitem_partkey 204 kali pada sisi luar. K29 tidak memakai ix1_lineitem_*; hanya ix1_supplier_nationkey.
Execution Time berkas plan (timing menyala) vs median pengukuran (TIMING OFF), ms: K14 2010,261 vs 1767,748; K26 845,112 vs 847,410; K17 4688,223 vs 4432,686; K29 2008,65 vs 1956,249; K16 5919,604 vs 5885,379; K28 2272,968 vs 2197,664.
Batas: struktur plan saja; waktu per node tidak diukur (TIMING OFF). Berlaku pada SF1 dan konfigurasi yang diuji.
Penyimpangan protokol: tidak ada.

## 2026-12-03 22:49:20 | pemeriksaan lingkungan dan pembuatan indeks I2 pada tpch_sf1 (pilot SF1) | SELESAI
Pemeriksaan (Get-Date 22:49:20): Defender RealTimeProtectionEnabled False, AntivirusEnabled True; powercfg /qh PERFBOOSTMODE AC = 0x00000000; SHA-256 script\runner.py = 3F5CDD90D62C294E1942F6B5532A52625A81B7E94C9BF66EEC41320368ACFCE2; runner.py baris 421 menjalankan VACUUM (ANALYZE) pada persiapan blok.
Berkas: sql\indexes\create_indexes_I2.sql (Lampiran B.3)
Perintah: psql -U postgres -d tpch_sf1 -c "\timing on" -f sql\indexes\create_indexes_I2.sql
Hasil (psql \timing, satu pengukuran; urutan sesuai berkas ⟦dikonfirmasi 2026-12-07 dengan create_indexes_I2.sql; semula ⚠ konfirmasi dengan DDL⟧): ix2_lineitem_ps_cover 8857,505 ms; ix2_part_brand_container 727,224 ms; ix2_part_size 261,636 ms; ix2_partsupp_cover 891,436 ms; total 10737,801 ms. Jumlah indeks skema public = 17 (I0 8 + I1 5 + I2 4).
Ukuran indeks (byte): ix2_lineitem_ps_cover 288260096; ix2_part_brand_container 9969664; ix2_part_size 15949824; ix2_partsupp_cover 32448512; total I2 346628096; kumulatif I1 + I2 439943168.
Penyimpangan protokol: tidak ada.

## 2026-12-03 22:56:05 | pilot SF1 blok I2 (lingkungan baru) | SELESAI; tanpa kegagalan teknis
Versi runner: commit 2050454 (SHA-256 3F5CDD90...FCE2, diperiksa 22:49:20)
Lingkungan: skema daya High performance (6fecc5ae-f350-48a5-b669-b472cb895ccf); PERFBOOSTMODE AC = 0x00000000; Defender RealTimeProtectionEnabled False (diperiksa 22:49:20); HWiNFO ke logs\g3_lingkungan2\hwinfo_SF1_I2.csv
Indeks: I2 (17 indeks) dibuat pada entri 22:49:20; urutan eksekusi K15, K30, K06, K03, K27, K18 (urutan runner)
Perintah: python script\runner.py run-block --phase pilot --db tpch_sf1 --sf SF1 --level I2 --out logs\g3_lingkungan2 --user postgres --hwinfo-csv logs\g3_lingkungan2\hwinfo_SF1_I2.csv --restart-cmd "net stop $svc && net start $svc"
Hasil (median ms; rho): K15 Q17-O 87,343; 0,021. K30 Q20-R 1950,993; 0,013. K06 Q2-R 295,399; 0,362 (satu lonjakan run2 385,225). K03 Q2-O 286,514; 0,018. K27 Q20-O 93,386; 0,036. K18 Q17-R 4098,441; 0,104 (satu lonjakan run2 4517,357). Seluruh kondisi selesai.
HWiNFO (jendela runs.jsonl ±1 s; 143 baris; beban>5%: 81): Core Clocks saat beban 2492,1-2495,7 MHz; suhu inti puncak 51 °C; throttling Yes 0; power-limit exceeded 0.
Catatan: δ_SF1 = 0,40 dari K06 (rho 0,3624) sesuai script\delta_count.py ⟦semula: 'script\hitung_delta.py ⚠ konfirmasi dengan keluaran skrip'; berkas yang ada bernama delta_count.py. Dikonfirmasi 2026-12-07 dengan keluaran skrip yang dicatat pada entri ~23:15 (rho tertinggi 0,3624, K06; delta_SF1 = 0,40) dan aturan pembulatan: 0,3624/0,05 = 7,25, naik ke 8, 8 x 0,05 = 0,40⟧; aturan 19b berlaku. Tiga kondisi Q2-R (K04, K05, K06) masing-masing punya satu lonjakan (posisi run1, run4, run2); tiga kondisi Q2-O tidak (rho ≤ 0,044).
Penyimpangan protokol: tidak ada.

## 2026-12-03 ⟦waktu tulis tidak tercatat; skrip dan analisisnya sudah ada pada commit c8904817 pukul 23:12:08 (pesan commit menyebut delta_SF1 = 0,40, analisis plan dan buffer), sehingga ~23:15 kemungkinan terlalu lambat; urutan berkas: sesudah blok 22:56:05, sebelum 23:22:36; semula ~23:15 ⚠⟧ | analisis lonjakan: buffer dan penutupan 19b SF1 (tanpa eksekusi baru) | SELESAI
Sumber: logs\g3_lingkungan2\raw\K03, K05, K06, K14 *_run*.json; script\run_summarize.py (versi commit c8904817, 2026-12-03 23:12:08; SHA-256 versi itu tidak dihitung; berkas kini ber-SHA-256 3472EF7A0B22F54971A801392C6B05F5FDAF0B2A1D5FB43EDC265EA971C262B9, yaitu versi commit 3d0bb4fa sesudah penambahan berkas wup, BUKAN versi yang dipakai di sini) ⟦diisi 2026-12-07 dari git log --follow; semula ⚠⟧; script\delta_count.py (versi commit c8904817, satu-satunya commit pada riwayatnya sebelum 7 Des; SHA-256 EB4E0C3EAD6EE91563D9F6F39C14F521C919C1241DC68EC17F6888678CDEA3AA, dihitung dari berkas sebelum perubahan docstring 2026-12-07; git diff 2026-12-07 terhadap commit itu hanya memuat docstring; berkas kini BE768739… sesudah perubahan docstring) ⟦diisi 2026-12-07; semula ⚠⟧; script\plan_summarize.py (SHA-256 51ED74B0...5D69).
Dugaan paralelisme untuk Q2-R: ditolak (K03 dan K06 tanpa Gather; K06 tanpa Workers Launched pada seluruh eksekusi; K05 memakai 2 dari 2 worker).
Profil buffer: K06 run1-run5 identik (shared hit 168702, read 0, temp 0, Peak Memory Usage 16401); run2 (385,225 ms) tidak berbeda. K05 run1-run5 identik (hit 173299, read 0); run4 (394,811 ms) tidak berbeda. K14 shared read 63536 (run0), 59589, 59301, 59013, 58725, 58437: turun 288 per eksekusi; run3 (2058,131 ms) mengikuti deret. K03 tanpa lonjakan; run0 shared read 149, run1-run5 read 0. Warm-up (run0) K05 dan K06 membaca 16405 dan 18630 blok, run1 membaca 0.
Kesimpulan: lonjakan tidak berasosiasi dengan perbedaan buffer, memori, temp, atau worker; penyebab tidak teridentifikasi (resolusi HWiNFO 1 detik). Tidak ada kegagalan teknis menurut kriteria 19e. Jalur 19b: delta_s ditetapkan apa adanya.
delta_count.py (16 kondisi layak; kelayakan terpenuhi): rho tertinggi 0,3624 (K06, Q2-R, I2); delta_SF1 = 0,40; theta = 1,40. rho terurut: K06 0,362; K04 0,262; K05 0,238; K14 0,168; K16 0,109; K18 0,104; K29 0,056; K02 0,044; K27 0,036; K15 0,021; K01 0,019; K03 0,018; K17 0,014; K30 0,013; K28 0,013; K26 0,008.
Jumlah warm-up: tetap 1 untuk SF1 (⚠ final pada G3 setelah pilot SF10; lonjakan tidak berposisi tetap). ⟦DIGANTI 2026-12-04: aturan 'tetap 1 warm-up' digantikan warm-up diulang sampai stabil; lihat entri perubahan runner⟧
Penyimpangan protokol: tidak ada.

## 2026-12-03 23:22:36 | pemeriksaan lingkungan dan pembuatan indeks I1 lalu I2 pada tpch_sf10 (pilot SF10) | SELESAI
Pemeriksaan (23:22:36): Defender RealTimeProtectionEnabled False, AntivirusEnabled True; PERFBOOSTMODE AC = 0x00000000 (powercfg /qh); skema High performance (6fecc5ae-f350-48a5-b669-b472cb895ccf); SHA-256 script\runner.py = 3F5CDD90D62C294E1942F6B5532A52625A81B7E94C9BF66EEC41320368ACFCE2; ruang disk bebas 110302740480 B; ukuran tpch_sf10 14 GB; jumlah indeks 8; berkas protocol\order\order_SF10_I0.csv, order_SF10_I1.csv, order_SF10_I2.csv ada.
Pembuatan indeks (psql \timing; 23:24:41-23:30:23; satu pengukuran; urutan sesuai berkas ⟦dikonfirmasi 2026-12-07 dengan create_indexes_I1.sql dan create_indexes_I2.sql; semula ⚠ konfirmasi dengan DDL⟧):
I1 (create_indexes_I1.sql, Lampiran B.2): ix1_nation_regionkey 23,500 ms; ix1_supplier_nationkey 112,072 ms; ix1_partsupp_suppkey 5461,106 ms; ix1_lineitem_partkey 68033,481 ms; ix1_lineitem_suppkey 69167,763 ms; total 142797,922 ms; jumlah indeks 13.
I2 (create_indexes_I2.sql, Lampiran B.3): ix2_lineitem_ps_cover 165166,413 ms; ix2_part_brand_container 16060,219 ms; ix2_part_size 6451,100 ms; ix2_partsupp_cover 10257,218 ms; total 197934,950 ms; jumlah indeks 17.
Ukuran indeks (byte): ix1_lineitem_partkey 450371584; ix1_lineitem_suppkey 426090496; ix1_nation_regionkey 16384; ix1_partsupp_suppkey 54829056; ix1_supplier_nationkey 720896 (total I1 932028416); ix2_lineitem_ps_cover 2880831488; ix2_part_brand_container 99491840; ix2_part_size 159277056; ix2_partsupp_cover 324329472 (total I2 3463929856); kumulatif 4395958272.
Urutan pilot SF10 menurut Subbab 3.6.6: blok I2, lalu B.4 dan B.2 (blok I1); I0 hanya bila kriteria kelayakan belum terpenuhi.
Penyimpangan protokol: tidak ada.

## 2026-12-03 23:34:38 | pilot SF10 blok I2 (lingkungan baru) | SELESAI; tanpa kegagalan teknis; K33 tidak stabil
Versi runner: commit 2050454 (SHA-256 3F5CDD90...FCE2, diperiksa 23:22:36)
Lingkungan: skema daya High performance; PERFBOOSTMODE AC = 0x00000000; Defender RealTimeProtectionEnabled False (diperiksa 23:22:36); HWiNFO ke logs\g3_lingkungan2\hwinfo_SF10_I2.csv; kolom suhu tercatat; ringkasan gagal membaca karena ° tertulis sebagai U+FFFD pada log ini; skrip diperbaiki (SHA-256 87F926019216473C4795BDA1A70B634669BCB6F2E560D80E6D50C2CD66737F4B), ringkasan diulang
Indeks: I2 (17 indeks), dibuat pada entri 23:22:36; urutan K09, K24, K12, K21, K33, K36
Perintah: python script\runner.py run-block --phase pilot --db tpch_sf10 --sf SF10 --level I2 --out logs\g3_lingkungan2 --user postgres --hwinfo-csv logs\g3_lingkungan2\hwinfo_SF10_I2.csv --restart-cmd "net stop $svc && net start $svc"
Hasil (median ms; rho): K09 Q2-O 4529,344; 0,092. K24 Q17-R 34482,166; 0,038. K12 Q2-R 3090,211; 0,056. K21 Q17-O 1005,910; 0,068. K33 Q20-O 10301,376; 2,527 (deret terukur 34297,364; 13222,165; 10301,376; 9666,159; 8263,785: menurun monoton). K36 Q20-R 37748,612; 0,038. Seluruh kondisi selesai, tidak ada yang tersensor.
HWiNFO (jendela runs.jsonl ±1 s; 850 baris; beban>5%: 848): Core Clocks saat beban 2491,4-2496,3 MHz; throttling Yes 0; power-limit exceeded 0.
Catatan: delta_SF10 sementara = 2,55 (K33), jauh di atas 0,20, sehingga aturan 19b berlaku. Deret K33 menunjukkan keadaan cache yang belum hangat setelah satu warm-up; K09 dan K21 stabil setelah satu warm-up (shared read 0 sejak eksekusi terukur pertama); K33 shared read tetap ≈ 300.000 halaman pada semua eksekusi sementara waktunya turun 66,2 s (warm-up) → 8,3 s; K33 berjalan setelah K21 dalam urutan blok (K09, K24, K12, K21, K33, K36) ⟦semula: "mengikuti K24 yang memindai lineitem penuh"; salah: K24 adalah kondisi kedua⟧.
Penyimpangan protokol: tidak ada.

## 2026-12-04 00:20 | koreksi ringkasan HWiNFO SF10 I2 dan tinjauan kondisi lain | SELESAI
Penyebab suhu=0: pada hwinfo_SF10_I2.csv simbol ° tertulis sebagai U+FFFD; skrip mencari "[°C]" persis. Perbaikan: pola \[[^\]]{0,3}C\] pada hwinfo_summarize.py (SHA-256 87F926019216473C4795BDA1A70B634669BCB6F2E560D80E6D50C2CD66737F4B). Ringkasan diulang: suhu=8, puncak 54,0 C, throttling Yes 0.
Tinjauan run_summarize K24/K12/K36: K12 stabil setelah satu warm-up; K24 dan K36 turun ±4% sepanjang lima eksekusi (rho 0,038), shared read > 0 tetapi waktu terikat pemindaian berurutan; hanya K33 tidak stasioner. Tanpa K33, delta_SF10 sementara ≈ 0,10.
Penyimpangan protokol: tidak ada (skrip ringkasan bukan bagian runner).

## 2026-12-04 21:14:26 | diagnostik K33 sendirian (SF10, I2), tanpa restart | SELESAI; bukan data pilot
Versi runner: commit 2050454 (SHA-256 3F5CDD90...FCE2)
Tujuan: menentukan berapa eksekusi K33 (Q20-O) sampai stasioner. Tidak masuk penentuan delta_SF10.
Lingkungan: Firefox dan aplikasi lain ditutup selama blok (konfirmasi pengguna). Defender dan PERFBOOSTMODE: tidak diperiksa ⟦diisi 2026-12-07 atas keterangan pengguna⟧. Pemeriksaan memori 21:23:27 dilakukan sesudah blok dan sesudah Firefox dibuka kembali: Available MBytes 2154; Memory Compression 1019 MB; Firefox 4 proses (694, 431, 400, 165 MB); angka ini bukan keadaan selama blok. LastBootUpTime 2026-11-24 23:17:53 (tidak ada reboot sejak pilot SF10 I2 23:34:38; sejak blok itu selesai 23:48:54 berlalu ±21 jam).
Perintah: python script\runner.py run-block --phase pilot --db tpch_sf10 --sf SF10 --level I2 --out logs\g3_diag_K33 --only K33 --user postgres --hwinfo-csv logs\g3_diag_K33\hwinfo_diag_K33.csv
Pengaturan server (runs.jsonl): shared_buffers 262144 blok (2 GB); work_mem 65536 kB; random_page_cost 4; jit off; autovacuum off; track_io_timing off; max_parallel_workers_per_gather 2.
Hasil (ms): warm-up 120223,070; terukur 68948,249; 30761,148; 39062,180; 18440,971; 20430,700 (median 30761,148; rho 1,642). Shared read 294516-361141 halaman; shared hit 1,84-1,90 juta.
HWiNFO (jendela 21:14:25.296-21:19:56.214; 328 baris; beban>5%: 283): Core Clocks saat beban 2491,4-2496,3 MHz; throttling Yes 0; suhu inti puncak 52,0 C; power-limit exceeded 0.
Perbandingan dengan blok pilot 23:34:38 (kondisi, indeks, dan pengaturan sama): warm-up 66246,382; terukur 34297,364; 13222,165; 10301,376; 9666,159; 8263,785. Waktu eksekusi kelima berbeda 2,5x.
Kesimpulan sementara: enam eksekusi tidak cukup untuk stasioner; deret tidak monoton; penyebab belum ditetapkan. Keadaan awal cache tidak dikendalikan dan tidak dicatat.
Penyimpangan protokol: tidak ada.

## 2026-12-04 21:27:49 | diagnostik K33 sendirian, ulang (SF10, I2), tanpa restart | SELESAI; bukan data pilot
Waktu mulai: 21:27:49 ambil dari baris pertama logs\g3_diag_K33_b\pilot_SF10_I2_runs.jsonl (kolom start).
Versi runner: commit 2050454 (SHA-256 3F5CDD90...FCE2)
Tujuan: mengulang diagnostik 21:14:26 dalam lingkungan yang sama (Firefox dan aplikasi lain ditutup), langsung setelahnya, untuk melihat apakah deretnya berulang. Diagnostik ini tidak dirancang sebagai uji kontensi memori.
Perintah: python script\runner.py run-block --phase pilot --db tpch_sf10 --sf SF10 --level I2 --out logs\g3_diag_K33_b --only K33 --user postgres --hwinfo-csv logs\g3_diag_K33_b\hwinfo_diag_K33_b.csv
Hasil (ms): warm-up 96077,500; terukur 19491,518; 9963,698; 9667,770; 9384,049; 8920,571 (median 9667,770; rho 1,093). Shared read 291805-312796 halaman.
Defender dan PERFBOOSTMODE: tidak diperiksa ⟦diisi 2026-12-07 atas keterangan pengguna⟧. Memori: tidak dicatat sebelum blok. Sesudah blok: Available MBytes 3351 (21:30:48) dan 3864 (21:31:02); Memory Compression 921 MB; proses terbesar: postgres 184, explorer 135, powershell 86 MB.
HWiNFO (jendela 21:27:48.883-21:30:46.333; 176 baris; beban>5%: 142): Core Clocks saat beban 2492,1-2496,3 MHz; throttling Yes 0; suhu inti puncak 54,0 C; power-limit exceeded 0.
Catatan: deret mendatar mulai eksekusi ketiga (run2-run5 turun ±10%); run1 19491 ms, dua kali nilai stabil, sehingga satu warm-up tidak cukup. Pekerjaan PostgreSQL sama pada diag ini dan diag 21:14:26 (shared read dan shared hit setara), tetapi eksekusi kelima berbeda 2,3x (20431 vs 8921 ms) dalam lingkungan yang dinyatakan sama. Penyebab selisih tidak ditetapkan. Hipotesis (belum diuji): keadaan cache awal bergantung riwayat (diag ini langsung mengikuti diag sebelumnya; blok pilot 23:34:38 didahului pembuatan indeks I2 23:24-23:30). Kontensi memori akibat peramban tidak terbukti (peramban mati pada kedua diagnostik).
Penyimpangan protokol: tidak ada.

## 2026-12-04 21:53:59 ⟦waktu commit 3d0bb4fa; semula ⚠HH:MM; waktu penyuntingan berkas lebih awal (sesudah ±21:31) dan tidak tercatat⟧ | perubahan runner: warm-up diulang sampai stabil | PENYIMPANGAN PROTOKOL TERENCANA (sebelum G3)
Commit: 3d0bb4fa8a939a38a2251b1db88a7ee206d43ee2 (2026-12-04 21:53:59 +0700, 'log: Diagnosis K33'; commit yang sama memuat run_summarize.py) ⟦diisi 2026-12-07 dari git log; semula ⚠⟧; SHA-256 script\runner.py: 42C6A8E60EAB2959D936254A6AAF14AA22F9C4F7D53A6DAB7ACE22C80C95C7DE (nilai dari berkas yang diuji; berkas runner.py yang diunggah 2026-12-07, sebelum perubahan docstring, ber-SHA-256 sama; kesamaan isi: git diff 3d0bb4fa c6686b60 -- script\runner.py (2026-12-07) hanya memuat baris docstring, dan versi c6686b60 ber-SHA-256 8E7BCCB2…, sehingga isi kode commit 3d0bb4fa sama dengan berkas ber-SHA-256 ini; hash commit 3d0bb4fa tidak dihitung langsung) ⟦diisi 2026-12-07; semula ⚠⟧; versi sebelumnya commit 2050454 (3F5CDD90...FCE2). script\run_summarize.py ikut berubah (menyertakan K##_wup#.json), SHA-256 3472EF7A0B22F54971A801392C6B05F5FDAF0B2A1D5FB43EDC265EA971C262B9 ⟦diisi 2026-12-07 dari Get-FileHash pengguna; semula ⚠⟧.
Perubahan: setelah run0, warm-up diulang (K##_wup1.json, wup2, ...) sampai rho tiga eksekusi terakhir <= RHO_STABLE 0,20; batas WARMUP_MAX 10 eksekusi (termasuk run0) dan WARMUP_BUDGET_S 1800 detik; bila batas tercapai tanpa stabil, status "tidak_stasioner" (eksekusi terukur dan plan tetap dijalankan; tidak ikut delta); warm-up pertama > 600 detik tidak diulang. conditions.jsonl menambah warmup_ms, warmup_n, stationary. Nilai ambang, batas, dan anggaran waktu adalah nilai awal, divalidasi pilot.
Alasan: K33 (Q20-O, SF10, I2) tidak stasioner setelah satu warm-up: blok 23:34:38 rho 2,527; diag 21:14:26 rho 1,642; diag ulang rho 1,093. Dengan satu warm-up delta_SF10 >= 1,1 tidak dapat dipakai (aturan 19b). Uji logika dengan psql tiruan (lima skenario) lulus; belum diuji dengan PostgreSQL dan HWiNFO.
Dampak: pilot SF1 (lingkungan baru, runner 2050454, satu warm-up) dan blok pilot SF10 I2 23:34:38 dijalankan dengan prosedur lama dan diarsipkan sebagai pilot versi pertama; pilot diulang di bawah runner baru sebelum G3. Aturan "tetap 1 warm-up untuk SF1" pada entri ~23:15 digantikan.
Penyimpangan protokol: perubahan versi runner ini (dicatat di sini).

## 2026-12-04 21:59:40 | pilot SF10 blok I2 (runner baru: warm-up diulang sampai stabil) | SELESAI sebagian; K33 dan K36 gagal_teknis (hwinfo_tanpa_sampel)
Versi runner: commit 3d0bb4fa (2026-12-04 21:53:59), SHA-256 yang diharapkan 42C6A8E60EAB2959D936254A6AAF14AA22F9C4F7D53A6DAB7ACE22C80C95C7DE ⟦diisi 2026-12-07 dari git log dan entri perubahan runner; semula ⚠ commit dan SHA-256; Get-FileHash pada saat blok tidak dijalankan⟧; jalur keluaran sebenarnya: logs\g3_lingkungan3 (bukan g3_runner2)
Pemeriksaan pra-blok: tidak dicatat ⟦diisi 2026-12-07 atas keterangan pengguna; semula ⚠ tempel keluaran⟧; Defender dan PERFBOOSTMODE: tidak diperiksa ⟦diisi 2026-12-07 atas keterangan pengguna⟧
Perintah: python script\runner.py run-block --phase pilot --db tpch_sf10 --sf SF10 --level I2 --out logs\g3_lingkungan3 --user postgres --hwinfo-csv logs\g3_lingkungan3\hwinfo_SF10_I2.csv --restart-cmd "net stop $svc && net start $svc"
Urutan: K09, K24, K12, K21, K33, K36
Hasil (median ms; rho; jumlah warm-up): K09 4520,121; 0,077; 4. K24 42734,709; 0,213; 3. K12 3331,500; 0,019; 8 (lonjakan pada wup1 dan wup4). K21 986,238; 0,009; 4. K33 gagal_teknis: warm-up 82720,873; 79437,613; 104823,761; 94647,014 (tidak konvergen); wup4 gagal tiga percobaan. K36 gagal_teknis pada run0 (tiga percobaan).
Penyebab gagal_teknis: technical_flags = hwinfo_tanpa_sampel pada keenam percobaan (K33 wup4 percobaan 1-3: 101,778; 95,199; 47,787 s; K36 run0 percobaan 1-3: 41,262; 43,291; 39,278 s); status PostgreSQL ok, tanpa galat; bukan throttling. hwinfo_per_run.py: K33 wup3 hanya 43 sampel untuk jendela ±96 s; wup4 dan K36 nol sampel. Penyebab hilangnya sampel: HWiNFO menambahkan kolom GPU Effective Clock pukul 22:16:01.650 sehingga baris sesudahnya berjumlah 340 kolom (header 339) dan dibuang runner ⟦diisi 2026-12-07 dari hasil hwinfo_gaps.py pada entri 22:45; semula ⚠⟧.
HWiNFO (jendela 21:59:39.919-22:23:15.669; 1477 baris total; 1406 dalam jendela menurut hwinfo_summarize.py; beban>5%: 1189): Core Clocks saat beban 2491,4-2496,3 MHz; throttling Yes 0; suhu inti puncak 58,0 C; suhu drive 45-59 C.
Catatan: run0 jauh lebih lambat daripada blok 23:34:38 (K09 55825 vs 8777 ms; K12 60017 vs 31328 ms). K24 median 24% lebih tinggi, rho 0,213 setelah warm-up lolos kriteria (jendela rho 0,083). Kondisi yang muat di memori (K09, K21) berulang antar sesi dalam 0,2% dan 2%. K33 membaca ±2,4 GB dari disk pada setiap eksekusi (25-29 MB/s) pada sesi ini; pada blok 23:34:38 laju baca disk setelah warm-up 0,2-3,9 MB/s; memori tersedia 2,4-2,7 GB vs 3,0-3,1 GB; memori terpakai pada K21 ≈ 4,5 GB vs 3,7-4,2 GB. Dugaan: himpunan kerja K33 berada pada kapasitas cache sistem operasi. Dugaan SSD kepanasan tidak didukung (suhu drive 52-59 C pada kondisi yang stabil). delta_SF10 belum ditetapkan.
Penyimpangan protokol: tidak ada di blok ini (versi runner berubah, lihat entri perubahan runner).

## 2026-12-04 22:45 | pemeriksaan kontinuitas log HWiNFO dan memori per eksekusi (tanpa eksekusi baru) | SELESAI
Sumber: script\hwinfo_gaps.py (SHA-256 C5083C8898C9C6F76D492B52C728ED8D4B521D7E0DEF56A18AD77F7F3C29F2D0), script\hwinfo_per_run.py (SHA-256 98F135F0D98DC8975BC2E33F98F5C8C517F65F27BCA562651179960A9178071C) ⟦hash diisi 2026-12-07 dari berkas yang diunggah; semula ⚠⟧.
Log: hanya logs\g3_lingkungan3\hwinfo_SF10_I2.CSV tidak utuh: 454 dari 1477 baris berjumlah kolom 340 (header 339) sejak 22:16:01.650; kolom tambahan: GPU Effective Clock [MHz] (indeks 338, ujung). Pemicu: GPU diskrit menjadi aktif; aplikasi pemicunya tidak diketahui ⟦dikonfirmasi 2026-12-07 atas keterangan pengguna; semula ⚠⟧. Log lain (14 berkas): 0 baris tidak sama panjang, 0 celah waktu > 3 s. Jumlah kolom header 338-340 antar sesi.
Memori dan disk per eksekusi (HWiNFO; total 8028 MB): K33 dilayani dari cache OS bila memori terpakai <= 5,1 GB (blok 23:34:38 run3-run5 4,96-5,00 GB, baca disk 0,2-3,9 MB/s, 8,4-10,4 s; diag ulang run2-run5 5,06-5,11 GB, 0,1-1,2 MB/s, 9,0-10,1 s) dan terus dibaca dari disk bila >= 5,25 GB (diag pertama run1-run5 5,25-5,41 GB, 12,4-23,5 MB/s, 18,5-69 s; blok 21:59:40 run0-wup3 5,24-5,60 GB, 24,6-28,5 MB/s, 80-105 s). Pola konsisten pada empat sesi; belum cukup untuk menetapkan ambang. Dugaan SSD kepanasan tidak didukung (suhu drive 52-59 C pada sesi cepat maupun lambat).
Tindak lanjut: diagnostik K33 pada shared_buffers 2 GB dan 1 GB (fase smoke); aturan keputusan ditetapkan sebelum eksekusi.
Penyimpangan protokol: tidak ada.

## 2026-12-07 21:20:21 ⟦waktu commit c6686b60⟧ | perubahan docstring runner.py (perilaku kode tidak berubah) | DITERAPKAN
Commit: c6686b60d1fec8ad203734488e026dae0bd9a7ed ('Revisi Comment runner.py'; HEAD -> master, origin/master saat dicatat). Versi sebelumnya commit 3d0bb4fa, SHA-256 42C6A8E60EAB2959D936254A6AAF14AA22F9C4F7D53A6DAB7ACE22C80C95C7DE.
Alasan: docstring memuat 'Status: kerangka 20a. Pemeriksaan throttling (20b) masih berupa kait ... belum final', tidak sesuai kondisi sejak pemeriksaan HWiNFO diimplementasikan dan warm-up diulang sampai stabil.
Perubahan: baris 10-11 docstring (2 baris diganti 3 baris); menurut diff atas berkas yang diunggah, selebihnya identik. SHA-256 versi baru 8E7BCCB247862452853FB9DC8C1215ADEFA3CAEBC12F3DFD82043FA87D834CFF (Get-FileHash pengguna 2026-12-07, cocok dengan nilai yang dihitung sebelum commit).
git diff 3d0bb4fa c6686b60 -- script\runner.py dijalankan 2026-12-07: hanya baris docstring berubah (2 baris diganti 3 baris) ⟦semula ⚠ belum dijalankan⟧.
Dari entri ini eksekusi memakai runner dengan SHA-256 8E7BCCB247862452853FB9DC8C1215ADEFA3CAEBC12F3DFD82043FA87D834CFF.
Penyimpangan protokol: perubahan versi runner tanpa perubahan perilaku (dicatat di sini).

## 2026-12-07 ~21:40 | koreksi RUN_LOG (entri lama diubah di tempat dengan penanda ⟦...⟧) | CATATAN
Sumber: berkas script dan RUN_LOG yang diunggah 2026-12-07, keluaran git log dan Get-FileHash dari pengguna, create_indexes_I1.sql dan create_indexes_I2.sql.
Perubahan isi: (1) SHA-256 plan_summarize.py pada entri ~22:40 diisi; (2) konfirmasi delta_SF1 pada entri 22:56:05 ditutup; (3) versi run_summarize.py dan delta_count.py pada entri ~23:15 diisi dengan commit c8904817 dan hash berkas kini; (4) aturan 'tetap 1 warm-up' pada entri ~23:15 diberi penanda diganti; (5) entri perubahan runner: waktu dan commit 3d0bb4fa, SHA-256 run_summarize.py; (6) entri blok 21:59:40: commit dan SHA-256 runner, pemeriksaan pra-blok dinyatakan tidak dicatat; (7) penyebab hilangnya sampel HWiNFO diisi dari entri 22:45; (8) SHA-256 hwinfo_gaps.py dan hwinfo_per_run.py diisi; (9) urutan pembuatan indeks pada entri 22:49:20 dan 23:22:36 dikonfirmasi dengan DDL (I1: nation_regionkey, supplier_nationkey, partsupp_suppkey, lineitem_partkey, lineitem_suppkey; I2: lineitem_ps_cover, part_brand_container, part_size, partsupp_cover).
Catatan DDL: komentar pada create_indexes_I2.sql masih tertulis 'Hasil yang diharapkan: 18 indeks', sisa keputusan 1 Nov; jumlah sebenarnya 17 (13 + 4), sesuai runner (EXPECTED_INDEXES) dan jumlah yang tercatat pada entri 22:49:20 dan 23:22:36. Berkas tidak diubah karena terkunci pada G2 (hash di INDEX_SHA256.csv).
Perubahan lanjutan (keterangan pengguna 21:32): (10) aplikasi pemicu GPU diskrit pukul 22:16:01 dinyatakan tidak diketahui (tidak lagi ⚠); (11) waktu tulis entri ~22:50 dan ~23:15 diganti batas yang dapat ditunjukkan dari urutan berkas dan commit c8904817, tanpa mengarang jam; (12) Defender dan PERFBOOSTMODE dinyatakan tidak diperiksa pada diagnostik K33 a dan b dan blok 21:59:40; keadaan lingkungan pada sesi 4 Des karena itu tidak terbukti sama dengan 3 Des (tidak ada reboot sejak 24 Nov, bukti tidak langsung).
Ditutup 2026-12-07 ~21:45: (a) git diff runner antara commit 3d0bb4fa dan c6686b60 hanya memuat docstring; (b) selisih hash delta_count.py dijelaskan: berkas yang diunggah berisi docstring lama ('hitung_delta.py'); mengganti nama itu menghasilkan SHA-256 BE768739…, sama dengan Get-FileHash pengguna, dan git diff terhadap HEAD hanya satu hunk docstring; versi 3 Des ber-SHA-256 EB4E0C3E…; hal yang sama berlaku untuk hwinfo_summarize.py (87F92601… menjadi BC497076…); (c) commit perubahan docstring skrip pendukung f2856a26 dicatat di entri terakhir.
Ditutup 2026-12-07 21:42: Get-FileHash dan git diff plan_summarize.py (cocok dengan nilai yang diharapkan).
Penyimpangan protokol: tidak ada.

## 2026-12-07 21:39:31 ⟦waktu commit f2856a26; semula ⚠HH:MM⟧ | perubahan docstring skrip pendukung (delta_count.py, hwinfo_summarize.py, plan_summarize.py) | DITERAPKAN
Commit: f2856a2696f8f807972bd7dab256dacf50d6a770 ('Perubahan pada comment delta_count, hwinfo_summarize, plan_summarize'; HEAD -> master, origin/master saat dicatat).
Perubahan: hanya docstring. git diff 2026-12-07 untuk delta_count.py dan hwinfo_summarize.py: contoh pemakaian hitung_delta.py menjadi delta_count.py dan hwinfo_ringkas.py menjadi hwinfo_summarize.py. plan_summarize.py (plan_ringkas.py menjadi plan_summarize.py): git diff dari commit f2856a26 hanya satu baris docstring ⟦diisi 2026-12-07; semula ⚠⟧.
SHA-256 sebelum dan sesudah: delta_count.py EB4E0C3EAD6EE91563D9F6F39C14F521C919C1241DC68EC17F6888678CDEA3AA menjadi BE768739788EE93FD583D0F2DAB81EFB6F33219B68FC51ED51E71C510756154E (Get-FileHash pengguna sebelum commit); hwinfo_summarize.py 87F926019216473C4795BDA1A70B634669BCB6F2E560D80E6D50C2CD66737F4B menjadi BC497076F8C2A8A990B205D3887F00F499BEA0EA8279E2D6EA4DEEA1DFDDC997 (idem); plan_summarize.py 51ED74B05F044DCAD64BAC25F6AC5D0F9285BB01D9E0DE8CCC8D65EFEA525D69 menjadi FDC5260BD755B7EFE0E02911E823365621295FA1D3BD989BEC95FE3197219299 (Get-FileHash pengguna 2026-12-07 21:42, sama dengan nilai yang diharapkan dari penggantian nama pada berkas yang diunggah) ⟦diisi 2026-12-07; semula ⚠⟧.
Verifikasi: delta_count.py dijalankan ulang 2026-12-07 ~21:40 pada tiga berkas conditions SF1 (g3_lingkungan2): 16 kondisi layak; rho tertinggi 0,3624 (K06, Q2-R, I2); delta_SF1 = 0,40; theta = 1,40; kolom 'cocok' ya pada semua baris; K13 dan K25 tersensor pada I0; median dan urutan rho sama dengan entri 22:56:05 dan ~23:15. Hasil tidak berubah.
Nilai hash lama pada entri 3 dan 4 Des tetap berlaku untuk eksekusi sebelum entri ini.
Penyimpangan protokol: tidak ada (skrip ringkasan bukan bagian runner).

## 2026-12-07 ⟦waktu tulis tidak tercatat; rencana disusun di percakapan sekitar 21:45-21:50, sebelum B1 (±22:14); commit pertama yang memuat entri ini ⚠ belum dikonfirmasi, HEAD pada pemeriksaan pra-blok B1 (22:13:55) adalah ce52cef pukul 21:44:04; semula ⚠HH:MM⟧ | rencana diagnostik shared_buffers 2 GB vs 1 GB (K33, SF10, I2); aturan keputusan ditetapkan sebelum eksekusi | RENCANA (usulan sampai dicommit), belum dijalankan
Tujuan: menguji apakah shared_buffers 1 GB (12,5% RAM) membuat K33 stasioner secara berulang sementara 2 GB (25% RAM; nilai awal yang disarankan dokumentasi PostgreSQL untuk server khusus) tidak. Bukan data pilot dan tidak masuk penentuan delta_SF10.
Versi runner: commit c6686b60, SHA-256 8E7BCCB247862452853FB9DC8C1215ADEFA3CAEBC12F3DFD82043FA87D834CFF (diperiksa sebelum tiap blok).
Rancangan: empat blok urutan ABBA: B1 2 GB, B2 1 GB, B3 1 GB, B4 2 GB. Tiap blok: ALTER SYSTEM bila pengaturan berbeda dari blok sebelumnya; reboot Windows; aplikasi lain ditutup; HWiNFO baru ke berkas baru dengan sensor GPU disembunyikan; jeda 5 menit sejak login ⚠ nilai awal; pemeriksaan pra-blok dicatat (waktu, hash runner, Defender, PERFBOOSTMODE, shared_buffers, memori tersedia dan terkompresi, delapan proses terbesar); lalu python script\runner.py run-block --phase smoke --db tpch_sf10 --sf SF10 --level I2 --only K33 --timeout-min 10 dengan --restart-cmd dan --out baru (logs\g3_diag_sb_B1 sampai B4); sesudah blok: hwinfo_gaps.py, hwinfo_per_run.py, run_summarize.py.
Alasan reboot: keadaan cache OS tidak terkendali pada diagnostik 21:14:26 dan 21:27:49 (konfigurasi sama, eksekusi kelima berbeda 2,3x). Alasan fase smoke: check_settings pada fase pilot menolak shared_buffers selain 262144.
Satuan keputusan S (sukses) per blok, dari conditions.jsonl dan hwinfo_per_run.py: status 'selesai' (stasioner), warmup_n <= 5, dan median laju baca disk pada lima eksekusi terukur < 5 MB/s.
Aturan: 1 GB diadopsi hanya bila S benar pada B2 dan B3 dan salah pada B1 dan B4. Selain itu 2 GB dipertahankan: (i) S benar pada >= 1 blok 2 GB: ketidakstabilan dianggap variasi antar-sesi; (ii) S benar pada <= 1 blok 1 GB: manfaat 1 GB tidak terbukti; (iii) dua blok berpengaturan sama berbeda S: tidak dapat disimpulkan untuk pengaturan itu. Beban pembuktian ada pada perubahan, karena 2 GB sudah tercatat pada Tabel 3.11.
Konsekuensi bila 1 GB diadopsi: EXPECTED_SETTINGS runner ('262144' menjadi '131072', versi runner baru dan entri baru), Tabel 3.11 dan Subbab 3.4, ancaman validitas di Subbab 3.8 (pengaturan dipilih setelah melihat satu kondisi), pilot SF1 dan SF10 diulang dengan nilai itu.
Batas: dua blok per pengaturan hanya cukup untuk aturan penyaringan, bukan inferensi; keputusan bertumpu pada satu kondisi (K33); pengaruh 1 GB pada kondisi SF10 lain tidak diuji di sini, melainkan pada pilot yang diulang; keadaan awal pasca-reboot tidak mewakili keadaan awal blok G4 (PostgreSQL di-restart, OS tidak).
Hasil: lihat entri 'hasil diagnostik shared_buffers' di bawah.
Penyimpangan protokol: tidak ada (fase smoke; parameter server masih nilai awal sampai G3).

## 2026-12-07 ⚠HH:MM (B1 mulai ±22:14; baris terakhir log HWiNFO B1 22:21:48, B2 22:31:28, B3 22:44:38, B4 23:01:42) | hasil diagnostik shared_buffers 2 GB vs 1 GB (K33, SF10, I2; blok B1 sampai B4) | SELESAI; bukan data pilot
Versi runner: commit c6686b60, SHA-256 8E7BCCB247862452853FB9DC8C1215ADEFA3CAEBC12F3DFD82043FA87D834CFF (diperiksa sebelum B1 pukul 22:13:55). Perintah per blok: python script\runner.py run-block --phase smoke --db tpch_sf10 --sf SF10 --level I2 --only K33 --timeout-min 10 --out logs\g3_diag_sb_B<n> --user postgres --hwinfo-csv logs\g3_diag_sb_B<n>\hwinfo.csv --restart-cmd "net stop $svc && net start $svc"; keluaran di logs\g3_diag_sb_B1 sampai B4.
Pemeriksaan pra-blok B1 (22:13:55): Defender RealTimeProtectionEnabled False, AntivirusEnabled True; PERFBOOSTMODE AC 0x00000000 (High performance); shared_buffers 262144, work_mem 65536, jit off, autovacuum off; memori tersedia 4645 MB; tabel proses terbesar kosong pada keluaran yang ditempel ⚠. Pemeriksaan pra-blok B2 sampai B4: dilaksanakan dan dinyatakan sesuai oleh pengguna (23:12), keluarannya tidak dilampirkan ⚠.
Reboot sebelum tiap blok: dinyatakan dijalankan oleh pengguna (23:12); log boot Windows belum diperiksa ⚠. Jeda 5 menit sesudah login: tidak terkonfirmasi. Selisih dari baris terakhir log HWiNFO blok sebelumnya ke baris pertama log blok berikutnya (log berinterval 1 detik, jumlah baris dipakai sebagai perkiraan): B1 ke B2 ±4 menit 50 detik, B2 ke B3 ±8 menit 25 detik, B3 ke B4 ±7 menit 28 detik; selisih B1 ke B2 terlalu pendek untuk reboot ditambah jeda 5 menit, sehingga jeda kemungkinan lebih singkat dari rencana (penyimpangan dari rencana, ⚠ dikonfirmasi pengguna).
Hasil per blok (warm-up ms: run0, wup1...; terukur ms: run1 sampai run5; median, rho; laju baca disk HWiNFO rata-rata per eksekusi terukur, MB/s; memori terpakai rata-rata per eksekusi terukur, MB):
B1 (2 GB): warm-up 5 (96539,928; 27405,505; 16017,742; 18932,957; 16495,092); terukur 15984,014; 15276,914; 17057,744; 39630,216; 42757,100; median 17057,744; rho 1,611; baca 10,5; 9,3; 17,5; 22,1; 20,4 (median 17,5); memori terpakai 5190-5374; status selesai. Kriteria warm-up lolos (rho tiga warm-up terakhir 0,177), tetapi run4 dan run5 melonjak 2,5x bersamaan dengan memori terpakai 5373 dan 5374 MB.
B2 (1 GB): warm-up 4 (101633,781; 11487,589; 11316,547; 10560,274); terukur 11310,053; 10277,326; 10269,434; 10362,684; 10754,538; median 10362,684; rho 0,1004; baca 0,5; 0,3; 0,2; 0,0; 0,1 (median 0,2); memori terpakai 4372-4409; status selesai.
B3 (1 GB): warm-up 4 (90397,089; 11155,415; 11068,824; 10627,975); terukur 10167,735; 11026,951; 10528,041; 10148,187; 10715,100; median 10528,041; rho 0,0835; baca 0,3; 0,1; 0,2; 0,0; 0,0 (median 0,1); memori terpakai 4143-4187; status selesai.
B4 (2 GB): warm-up 8 (97166,102; 94962,276; 70526,995; 20405,089; 23493,255; 16096,766; 15955,340; 15968,640); terukur 23482,826; 15919,307; 20687,660; 21706,331; 17555,959; median 20687,660; rho 0,3656; baca 15,7; 10,2; 13,6; 15,1; 11,6 (median 13,6); memori terpakai 5288-5335; status selesai (stabil pada warm-up ke-8).
Profil buffer: B1 dan B4 identik pada shared read (±303 ribu halaman per eksekusi; run0 383711 pada keduanya); B2 dan B3 identik satu sama lain (±509 ribu); tanpa temp blocks pada semua blok; worker 1 dari 1.
HWiNFO: header 340 kolom; 0 baris tidak sama panjang dan 0 celah waktu > 3 detik pada keempat log; semua percobaan lolos pada percobaan pertama (tanpa gagal teknis); suhu drive maks per blok 58, 54, 52, 57 C.
Penerapan aturan yang ditetapkan sebelum eksekusi (satuan S: status selesai, warm-up <= 5, median laju baca < 5 MB/s): S B1 salah (laju baca 17,5); S B2 benar; S B3 benar; S B4 salah (warm-up 8 dan laju baca 13,6). Pola B2 dan B3 benar, B1 dan B4 salah memenuhi syarat adopsi 1 GB. Keputusan adopsi: ⚠ menunggu keputusan pengguna.
Catatan: pola konsisten dengan hipotesis tebing memori (blok cepat di bawah ±5,1 GB terpakai, blok membaca disk di atas ±5,25 GB; selisih memori terpakai antara 1 GB dan 2 GB ±1 GB), belum hukum. Dua blok per pengaturan hanya cukup untuk aturan penyaringan, bukan inferensi. Efek 1 GB pada SF1 dan pada kondisi SF10 lain belum diuji. Keadaan awal pasca-reboot tidak mewakili keadaan awal blok G4.
Penyimpangan protokol: tidak ada pada protokol utama (fase smoke); penyimpangan dari rencana diagnostik: jeda sesudah login (lihat di atas).

## 2026-12-07 ⚠HH:MM (pesan pengguna 23:27) | keputusan shared_buffers dan bukti pelengkap diagnostik | KEPUTUSAN; perubahan runner belum diterapkan ⟦diterapkan 2026-12-08, lihat entri 22:39⟧
Keputusan pengguna: shared_buffers = 131072 (1 GB) dipakai, berstatus usulan sampai G3 dikunci. Dasar: aturan pra-registrasi terpenuhi (B2 dan B3 S benar; B1 dan B4 S salah), dengan batasan yang tercatat pada entri hasil di atas.
Bukti commit: git log --oneline -- protocol/RUN_LOG.md menunjukkan commit terakhir yang menyentuh RUN_LOG adalah ce52cef (21:44:04, 10 penambahan dan 8 penghapusan, pesan "Update RUN_LOG.md"). Entri rencana disusun sekitar 21:45-21:50 (lebih lambat dari commit itu), dan belum ada commit lain sesudahnya. Jadi entri rencana tidak ter-commit sebelum B1; pra-registrasi aturan S tidak terbukti oleh riwayat git, hanya oleh percakapan dan keterangan pengguna. ⚠ isi ce52cef belum diperiksa untuk memastikan.
Log boot: Get-WinEvent System Id 6005,6006 sejak 2026-12-07 22:00 tidak menemukan kejadian. Reboot tidak terbukti dari log itu; kemungkinan penyebab belum ditelusuri (Id lain, atau Fast Startup) ⚠. Pengguna menyatakan reboot dilakukan sebelum tiap blok; dicatat sebagai keterangan pengguna, tidak terverifikasi.
Keluaran pra-blok B2 sampai B4: sudah terhapus (keterangan pengguna), tidak dapat dilampirkan; pengguna menyatakan pemeriksaan dilakukan dan sesuai.
Perubahan runner (usulan, belum di-commit): EXPECTED_SETTINGS shared_buffers "262144" menjadi "131072" (satu baris, baris 395). SHA-256 berkas setelah perubahan, dihitung pada salinan kerja asisten: 1ACDB9A2681C7AE6A688564D11992A7D8308BB79A49751D11C199C507CD8DC1B; ⚠ hash dan commit pada mesin pengguna menunggu Get-FileHash dan git log -1.
Langkah berikutnya: terapkan perubahan, ALTER SYSTEM SET shared_buffers = '1GB', restart, verifikasi SHOW shared_buffers, ulang pilot SF1 dan SF10 di bawah protokol final; perbarui Tabel 3.11, Subbab 3.4, 3.6, 3.8.

## 2026-12-07 ⚠HH:MM (hasil pemeriksaan pengguna sekitar 23:36-23:42) | verifikasi keadaan server sesudah perubahan shared_buffers | TERVERIFIKASI SEBAGIAN
Temuan: sesudah ALTER SYSTEM, server di-restart dengan pg_ctl restart (waktu start postmaster 2026-12-07 23:23:08 +07), lalu layanan dijalankan manual. Pada pemeriksaan sekitar 23:36 Get-Service postgresql-x64-18 berstatus Stopped sementara psql tersambung (shared_buffers 1GB); artinya server berjalan di luar layanan Windows. Penyimpangan ini diperbaiki sebelum pilot: server dihentikan lalu layanan dijalankan; pemeriksaan ulang (pesan pengguna 23:42): layanan postgresql-x64-18 Running, SHOW shared_buffers = 1GB, pg_postmaster_start_time() = 2026-12-07 23:41:16.544012+07. Cara menghentikan proses pg_ctl tidak dilaporkan pengguna ⚠.
Tabel proses (Get-CimInstance Win32_Process postgres.exe) kosong pada kedua pemeriksaan; penyebab tidak ditelusuri (kemungkinan hak akses sesi) ⚠.
Restart layanan oleh runner pada B1 sampai B4: tidak ada baris restart di berkas log B1-B4 (pencarian rekursif), dan kejadian Service Control Manager Id 7036 untuk postgres pada 22:00-23:15 tidak ditemukan; kejadian System Id 6005/6006 sejak 22:00 juga tidak ditemukan. Runner memanggil perintah restart dengan check=True (runner.py baris 435), sehingga kegagalan akan menghentikan blok; keempat blok selesai. Belum diketahui apakah log System kosong secara keseluruhan pada rentang itu ⚠ (uji: Get-WinEvent tanpa filter Id, -MaxEvents 5). Restart layanan tercatat sebagai dijalankan menurut perintah; tidak terverifikasi oleh log.
Belum selesai: Get-FileHash runner.py (usulan 1ACDB9A2...DC1B) dan git log -1 untuk commit perubahan EXPECTED_SETTINGS ⚠; restart dengan net stop/net start dan SHOW ulang sebelum pilot.

## 2026-12-07 ⚠HH:MM (hasil pengguna 23:45) | hash runner.py setelah perubahan EXPECTED_SETTINGS dan uji log System | TERVERIFIKASI SEBAGIAN
runner.py (shared_buffers "131072"): SHA-256 di mesin pengguna 1ACDB9A2681C7AE6A688564D11992A7D8308BB79A49751D11C199C507CD8DC1B, sama dengan salinan kerja asisten. Commit: ⚠ git log -1 belum dilaporkan; berkas belum terbukti ter-commit. ⟦2026-12-08: versi 1ACDB9A2... tidak pernah ter-commit tersendiri; ia dipakai R1 dan R2 sebagai salinan kerja, lalu digantikan versi pada commit dc7d254 (lihat entri 22:39)⟧
Uji log System 22:00-23:15 tanpa filter Id: log merekam kejadian (contoh: DistributedCOM Id 10016 pukul 23:04:14, Intel-SST-OED Id 19 pukul 22:51:24). Jadi log berfungsi pada rentang itu. Konsekuensi: kejadian boot (6005/6006) sejak 22:00 dan perubahan status layanan postgres (7036) pada 22:00-23:15 tidak ditemukan pada log yang aktif. Ini tidak mendukung pernyataan pengguna bahwa reboot dan restart layanan terjadi sebelum tiap blok. Belum dapat disimpulkan bahwa keduanya tidak terjadi; pemeriksaan LastBootUpTime dan kueri Id 12/13/41/1074 ⚠ belum dijalankan. Sampai terselesaikan, reboot per blok tidak boleh dilaporkan di tesis sebagai fakta.

## 2026-12-08 21:53:23.826 (R1) dan 22:17:03.127 (R2) ⟦jam mulai dari kolom start pertama pada runs.jsonl⟧ | pengulangan diagnostik shared_buffers R1 (1 GB) dan R2 (2 GB), K33 SF10 I2 | GAGAL teknis (hwinfo_tanpa_sampel); tanpa data
Versi runner: salinan kerja SHA-256 1ACDB9A2681C7AE6A688564D11992A7D8308BB79A49751D11C199C507CD8DC1B (nilai Get-FileHash 2026-12-07 23:45; tidak diperiksa ulang pada 8 Des ⚠; tidak ter-commit).
Rencana: prosedur diberikan di percakapan; entri rencana R1-R4 tidak pernah ditulis atau di-commit sebelum eksekusi. Pengulangan dimaksudkan untuk memperkuat keputusan 1 GB, bukan untuk pilot.
Perintah (fase smoke, K33): python script\runner.py run-block --phase smoke --db tpch_sf10 --sf SF10 --level I2 --only K33 --timeout-min 10 --out logs\g3_diag_sb_R<n> --user postgres --hwinfo-csv logs\g3_diag_sb_R<n>\hwinfo.csv --restart-cmd "net stop $svc && net start $svc"
Hasil: run0 K33 dijalankan tiga kali pada tiap blok, ketiganya status PostgreSQL ok dan ditolak oleh pemeriksaan teknis dengan technical_flags = hwinfo_tanpa_sampel (R1: 21:53:23-21:55:10, 21:55:12-21:56:51, 21:56:53-21:58:34; R2: 22:17:03-22:18:49, 22:18:51-22:20:38, 22:20:40-22:22:20); kondisi K33 gagal_teknis, times_ms kosong pada kedua blok.
Penyebab (dari log HWiNFO): header 338 kolom, baris data 339 kolom, sehingga runner membuang baris yang panjangnya tidak sama dengan header (runner.py baris 305 versi lama). R1: 405 baris termasuk header; 8 baris pertama 338 kolom (21:52:54.346-21:53:01.356), 396 baris 339 kolom dari 21:53:02.471. R2: 374 baris data semuanya 339 kolom (mulai 22:16:30.426). Kolom tambahan diperkirakan di ujung baris, setelah 'Total Errors []' dan sebelum field kosong penutup (dasar: tiga nilai terakhir baris berubah dari 0.0|0| menjadi 0|0.955|); nama kolom tidak diidentifikasi ⚠. Header pada B1-B4 340 kolom, sekarang 338; sebab perubahan (konfigurasi sensor HWiNFO atau perangkat aktif) tidak diketahui ⚠. Pola sama dengan 4 Des (kolom GPU Effective Clock).
Tidak dilaporkan pengguna: keluaran pemeriksaan pra-blok R1 dan R2, LastBootUpTime, shared_buffers saat R2 ⚠.
Status data: logs\g3_diag_sb_R1 dan R2 dipertahankan sebagai catatan kegagalan; bukan data pilot dan tidak dipakai untuk keputusan apa pun.
Penyimpangan protokol: tidak ada (fase smoke).

## 2026-12-08 22:39:09 ⟦waktu commit dc7d254⟧ | perubahan runner: pemeriksaan jumlah kolom log HWiNFO | DITERAPKAN (sebelum G3)
Commit: dc7d25488ce0f66722579a676df97f3bbebdbce6 ('Update runner.py'; HEAD -> master, origin/master saat dicatat). Isi commit belum diperiksa dengan git show ⚠.
Perubahan di runner.py terhadap commit c6686b60: (1) hw_rows_between baris sekitar 305: if len(r) != len(header) menjadi if len(r) < len(header) (baris lebih pendek dari header dibuang, kolom tambahan di ujung diabaikan karena HWiNFO menambah sensor baru di ujung dan indeks kolom thermal tidak bergeser); (2) komentar tiga baris di tempat itu; (3) kalimat docstring 'jumlah kolom berbeda' menjadi 'kolom lebih sedikit dari header'; (4) EXPECTED_SETTINGS shared_buffers "262144" menjadi "131072".
SHA-256 yang diharapkan: 9D60426F0390A4F0A6F7E98AB608D8C5A5350B400CBB4624A8D0759716D20A17 (dihitung pada salinan asisten); ⚠ Get-FileHash pengguna belum dilaporkan.
Alasan: R1 dan R2 gagal teknis (lihat entri di atas). Perubahan tidak menyentuh daftar indeks, bentuk R, parameter pengukuran, atau perilaku warm-up.
Belum diubah: script\hwinfo_per_run.py (baris 63, if len(r) != len(head)) dan hwinfo_gaps.py (hitungan 'baris tidak sama panjang') masih memakai kriteria panjang sama; pada log dengan kolom tambahan keduanya membuang semua baris atau melaporkan angka menyesatkan ⚠.
Penyimpangan protokol: perubahan versi runner (dicatat di sini).

## 2026-12-08 ⚠HH:MM (usulan; menunggu keputusan pengguna) | keputusan sesudah R1 dan R2 | USULAN
Usulan: pengulangan R3 dan R4 tidak dijalankan. B1-B4 dilaporkan sebagai kalibrasi eksploratif dengan batasannya (aturan ditetapkan sebelum eksekusi tetapi baru ter-commit sesudahnya, terbukti dari git diff 2026-12-08: entri rencana seluruhnya baru pada commit berikutnya; dua blok per pengaturan; reboot dan jeda per blok tidak terverifikasi; keluaran pra-blok B2-B4 tidak tersimpan). shared_buffers = 131072 (1 GB) dipakai sebagai usulan sampai G3. Langkah berikutnya: pilot SF10 blok I2 di bawah runner dc7d254 dengan server 1 GB sebagai layanan; pilot SF1 diulang atau tidak diputuskan sesudahnya ⚠.

## 2026-12-09 ⚠HH:MM | rencana pilot versi kedua (pilot v2) di bawah runner dc7d254 dan shared_buffers 1 GB; aturan ditetapkan sebelum eksekusi | RENCANA (usulan sampai di-commit), belum dijalankan
Dasar: Subbab 3.6.6 (urutan perluasan I2, I1, I0 ditetapkan sebelum pilot; kelayakan: >= 3 kondisi dengan lima eksekusi terukur valid, >= 2 query, bentuk O dan R, >= 2 level). Pilot v1 (runner 2050454, satu warm-up) dan blok SF10 I2 21:59:40 (gagal teknis HWiNFO) diarsipkan dan tidak dicampur dengan pilot v2.
Versi: runner.py SHA-256 yang diharapkan 9D60426F0390A4F0A6F7E98AB608D8C5A5350B400CBB4624A8D0759716D20A17 (commit dc7d254; ⚠ belum dikonfirmasi dengan Get-FileHash); shared_buffers 131072 (layanan Windows Running; EXPECTED_SETTINGS lain tetap); fase pilot, timeout 10 menit (nilai bawaan runner).
Urutan blok: (1) SF10 I2, enam kondisi; (2) SF10 I1 (skrip B.4 lalu B.2, jumlah indeks 8 lalu 13); (3) verifikasi SF1 I2 (usulan, lihat di bawah). SF10 I0 hanya bila kelayakan SF10 belum terpenuhi sesudah (1) dan (2).
Keadaan awal tiap blok: tanpa reboot (mengikuti keadaan awal G4: PostgreSQL di-restart oleh runner, cache sistem operasi tidak dikosongkan); aplikasi lain ditutup; restart layanan hanya oleh runner (--restart-cmd), tidak ada pg_ctl; pemeriksaan pra-blok disimpan ke logs\precheck\<nama>.txt (waktu, LastBootUpTime, memori tersedia, Defender, PERFBOOSTMODE, status layanan, shared_buffers, hash runner, commit, delapan proses terbesar).
Aturan keputusan (ditetapkan sebelum eksekusi): (a) runner, himpunan indeks, bentuk R, dan pengaturan server tidak diubah selama pilot v2; (b) kondisi yang tersensor, tidak_stasioner, atau gagal_teknis sesudah tiga percobaan dilaporkan apa adanya, tidak masuk perhitungan delta, dan tidak diulang kecuali kriteria gagal teknis Subbab 3.6.4 terpenuhi dan penyebab teknis teridentifikasi; (c) bila K33 tidak stasioner pada 1 GB, shared_buffers tidak diubah lagi; hasil dilaporkan dan dampaknya pada kelayakan SF10 dinilai menurut Subbab 3.6.6; (d) tidak ada pemilihan kondisi berdasarkan hasil.
Verifikasi SF1 (usulan, menunggu keputusan pengguna): blok I2 SF1 dijalankan ulang dengan runner final. delta_SF1 = 0,40 dari pilot v1 dipertahankan kecuali ada kondisi tidak_stasioner, rho melebihi 0,40, atau gagal teknis yang tidak teratasi; bila salah satu terjadi, pilot SF1 diulang penuh (I0, I1, I2). Dasar: lonjakan Q2-R pada v1 tidak berkaitan dengan jumlah warm-up; risiko: v2 penuh pada SF1 tidak dijalankan.
Analisis sesudah tiap blok (tanpa eksekusi baru): hwinfo_gaps.py, hwinfo_per_run.py (setelah baris 63 diubah menjadi len(r) < len(head); perubahan dicatat dengan hash baru ⚠), hwinfo_summarize.py, run_summarize.py untuk kondisi yang tidak stasioner; delta_count.py pada conditions.jsonl semua blok SF10.
Konsekuensi untuk tesis: Subbab 3.6.4 dan 3.6.6 masih menyebut satu warm-up dan perlu direvisi menjadi warm-up diulang sampai stabil; Tabel 3.11 (shared_buffers 1 GB); Subbab 3.8 (pengaturan dipilih setelah melihat satu kondisi; batas B1-B4; reboot per blok tidak terverifikasi); estimasi waktu eksperimen utama (kriteria pilot 5) dari durasi blok pilot v2.
Hasil: ⚠ belum ada.
Penyimpangan protokol: tidak ada.