# PROTOKOL EKSPERIMEN (ringkasan aturan; rujukan: Bab III draf `notes/tesis.md`)
Fungsi: mencegah penyimpangan. Ini RINGKASAN, bukan pengganti naskah. Bila naskah dan berkas ini berbeda,
berhenti dan tanyakan pengguna; jangan memilih sendiri. Tanda ⚠ = belum final atau perlu dicek.
Setiap butir menyebut Subbab sumbernya di draf; cek ke sana sebelum bertindak.
Sinkron terakhir dengan naskah: 2026-12-12; notes/tesis.md SHA-256 72F2797113B37F425EE070F71BC280A149A5E780E57D80121DA0C6D5517C85AB
(mtime 2026-12-12 20:54:29). notes/ di-.gitignore: hash ini satu-satunya penanda versi naskah yang dicek.

## 1. Desain (3.2)
- Faktorial penuh terblok: F (O, R) × L (I0, I1, I2) × S (SF1, SF10) × Q (Q2, Q17, Q20 sebagai BLOK) = 36 kondisi.
- Kode kondisi K = 12(q-1) + 6(s-1) + 3(f-1) + j (q: Q2=1,Q17=2,Q20=3; s: SF1=1,SF10=2; f: O=1,R=2; j = level+1).
  Contoh: K09 = Q2 SF10 O I2; K33 = Q20 SF10 O I2; K23 = Q17 SF10 R I1.
- Baseline = O-I0 pada tiap blok query dan skala. Level indeks KUMULATIF (I0 ⊂ I1 ⊂ I2).
- Query adalah blok: tidak dirata-ratakan lintas query, tidak ada klaim populasi query TPC-H. Tanpa skor gabungan.
- Analisis deskriptif dan komparatif, bukan inferensial. Median sebagai nilai wakil. Rasio median, log₂, rentang rasio konservatif.
- Hasil = beban kerja turunan TPC-H, BUKAN hasil TPC-H resmi (I2 dan R di luar batas spesifikasi). Berlaku untuk SELURUH hasil.

## 2. Yang dikunci
- G2 (tag 8e9e8f1): himpunan indeks (Tabel 3.14), teks R (Tabel 3.15), parameter query. Perubahan sesudahnya = penyimpangan protokol.
- G3 (belum lulus kecuali RUN_LOG memuat penguncian): konfigurasi server (Tabel 3.11), versi DBMS, nilai protokol (n, τ, urutan;
  ambang warm-up 0,20, maks 10 eksekusi, 1800 s), δ_SF1, δ_SF10, seed dan berkas urutan eksekusi. Perubahan sesudahnya = penyimpangan protokol (3.6.4, 3.6.7).
- PERUBAHAN TIDAK BOLEH DIDASARKAN PADA HASIL PENGUKURAN (3.6.7).

## 3. Indeks (3.5.3). Semua B-tree.
- I0 = 8 (PK). I1 = 13 (+5 kolom tunggal: nation(n_regionkey), supplier(s_nationkey), partsupp(ps_suppkey), lineitem(l_partkey), lineitem(l_suppkey)).
- I2 = 17 (+4 komposit/covering: lineitem(l_partkey,l_suppkey,l_shipdate) INCLUDE(l_quantity,l_extendedprice); part(p_brand,p_container) INCLUDE(p_partkey);
  part(p_size) INCLUDE(p_partkey,p_type,p_mfgr); partsupp(ps_partkey) INCLUDE(ps_suppkey,ps_supplycost,ps_availqty)).
- Jumlah diverifikasi tiap pergantian level: 8, 13, 17, 8 (skrip B.5). I0/I1/I2 tidak boleh dicampur dengan indeks sementara (mis. ix1_lineitem_partkey milik tpch_sf1_eq).

## 4. Bentuk R (3.5.4, 3.5.5)
- Decorrelation mekanis dengan tabel turunan (BUKAN CTE). Predikat asli subquery dipertahankan; predikat query luar tidak didorong masuk.
- Q20 menjaga semantik semi-join (SELECT DISTINCT ps_suppkey). Perbaikan performa TIDAK diasumsikan.
- R sah hanya bila: jumlah baris sama; EXCEPT ALL nol di dua arah; nama dan tipe kolom sama; urutan sama (Q2, Q20); NUMERIC eksak; cocok dengan keluaran validasi spesifikasi (klausa 2.1.3.5).
- Gagal satu kriteria = R dibatalkan sampai direvisi, seluruh validasi diulang. Perubahan R setelah G2 = penyimpangan.

## 5. Validasi SQL (3.6.3), selesai SEBELUM pilot
- Tiga lapis: (1) kasus batas pada tpch_mini (nilai harapan O ditetapkan manual SEBELUM validasi); (2) O vs R, EXCEPT ALL dua arah pada berkas SQL beku, CSV berheader di-hash;
  (3) pencocokan dengan keluaran validasi spesifikasi pada SF1.
- Kesetaraan tidak dinyatakan hanya dari kesamaan jumlah baris.

## 6. Konfigurasi server (3.4.3, Tabel 3.11)
- Satu konfigurasi untuk 36 kondisi, tanpa tuning per kondisi. Planner dibiarkan bawaan kecuali memori, jit off, autovacuum off.
- work_mem 64 MB; maintenance_work_mem 1 GB; effective_cache_size 4 GB; jit off; autovacuum off; statement_timeout 60 mnt pada sesi pengukuran, server 0; track_io_timing off kecuali satu eksekusi plan.
- shared_buffers 1 GB: naskah Tabel 3.11 sudah 1 GB; rencana pilot v2 dengan 1 GB disetujui pengguna (RUN_LOG 2026-12-09).
  ⚠ Penjelasan di 3.8 BELUM ada di naskah (dipilih setelah melihat satu kondisi, di bawah panduan 25% RAM, B1-B4 eksploratif, reboot tidak terverifikasi).
- Nilai efektif dicatat dengan SHOW ALL dan EXPLAIN (SETTINGS). Runner memeriksa EXPECTED_SETTINGS pada fase pilot/main.

## 7. Kontrol lingkungan (3.4.5, Tabel 3.13) — pelanggaran = gagal teknis
- AC terpasang; High performance; Turbo Boost OFF (PERFBOOSTMODE 0); frekuensi ≈ 2,5 GHz, diverifikasi pada log HWiNFO; tidur dan hibernasi mati; pembaruan Windows ditunda selama G4.
- Defender real-time MATI (cek Get-MpComputerStatus tiap sesi, catat di RUN_LOG); OneDrive dan aplikasi lain ditutup; satu sesi, tanpa koneksi lain.
- Warm cache; cache OS tidak dikosongkan (keterbatasan). Restart layanan di awal tiap blok skala/level (net stop/net start $svc, bukan pg_ctl).
- Statistik: VACUUM (ANALYZE) setelah pemuatan dan tiap pergantian level. Ruang disk kosong ≥ perkiraan kebutuhan (G0: 98,2 GiB ≥ ≈52 GiB).
- Dasar Turbo OFF: throttling 97 °C pada Q17-R saat Turbo aktif (waktu absolut lebih lambat; dibahas 3.8.3).

## 8. Protokol per kondisi (3.6.4, Tabel 3.18)
- Warm-up → n eksekusi terukur → satu eksekusi plan → pencatatan lingkungan 1 detik → pemeriksaan → simpan mentah + SHA-256.
- Waktu utama: EXPLAIN (ANALYZE, BUFFERS, TIMING OFF, FORMAT JSON). Plan: EXPLAIN (ANALYZE, BUFFERS, SETTINGS, FORMAT JSON) timing menyala + track_io_timing, SETELAH semua eksekusi terukur.
- Warm-up diulang sampai stabil: ρ tiga warm-up terakhir ≤ 0,20 (jadi minimal 3). Berhenti pada 10 eksekusi atau 1800 s waktu dinding → status TIDAK STASIONER.
  Warm-up PERTAMA > 10 mnt tidak diulang dan kestabilannya tidak dinilai. Nilai warm-up tidak masuk median.
- n ditentukan durasi warm-up PERTAMA: n = 5 bila ≤ 10 mnt; n = 3 bila > 10 mnt tetapi < τ (hanya eksperimen utama); warm-up mencapai τ = TERSENSOR (T ≥ τ, satu-satunya observasi). Tersensor tidak punya median atau ρ.
- Tidak stasioner (3.7.2): tetap diringkas (median, ρ), diberi penanda "warm-up tidak stabil", TIDAK dipakai untuk δ, tidak diulang.
- Status akhir kondisi G4: selesai, tidak stasioner, atau tersensor (Tabel 3.17).
- Gagal teknis: galat DBMS selain timeout; thermal throttling pada interval eksekusi (±1 s) di log HWiNFO; pelanggaran kontrol lingkungan. Maks 3 percobaan; SEMUA percobaan disimpan.
  Power limit exceeded hanya informasi. Nilai ekstrem tanpa gangguan teknis TIDAK dibuang.
- Timeout kedua setelah warm-up selesai = tersensor; eksekusi lanjutan dihentikan.

## 9. Urutan dan pergantian level (3.6.5)
- G4: SF1 dulu, lalu SF10. Tiap skala: blok I0 → B.2 → blok I1 → B.3 → blok I2 → B.4 (kembali I0) → CEK ULANG I0. Verifikasi jumlah indeks tiap pergantian.
- Urutan enam kondisi dalam blok diacak dengan SEED TETAP (turunan dari seed utama, skala, level), dicatat dan di-hash SEBELUM G3. Cek ulang I0 memakai urutan blok I0 awal.
- Waktu pembuatan indeks: diukur SEKALI per tahap, tanpa pengulangan, dilaporkan apa adanya.
- Cek ulang I0: 12 kondisi I0 (K01,04,07,10,13,16,19,22,25,28,31,34), rasio T_ulang/T_awal di luar [1/(1+δ_s), 1+δ_s] → catatan "pergeseran kondisi". Penyebab ditelusuri; blok diulang HANYA bila penyebab teknis teridentifikasi dan memenuhi kriteria gagal teknis. Tersensor tidak dicek ulang.

## 10. Pilot (3.6.6) dan δ
- Pilot memvalidasi prosedur dan memberi estimasi variasi; TIDAK memilih bentuk SQL atau indeks. Data pilot disimpan terpisah, tidak masuk analisis utama.
- SF1: seluruh 18 kondisi (draf). ⚠ Pilot v2 yang dijalankan: SF1 penuh I0/I1/I2 di logs\g3_pilot2b (keputusan 2026-12-10). SF10: bertahap I2 dan I1; I0 hanya bila kelayakan belum terpenuhi. Timeout pilot 10 menit (draf), n = 5 selalu; aturan n = 3 hanya untuk eksperimen utama.
- Kelayakan skala: ≥3 kondisi dengan 5 eksekusi valid, ≥2 query, bentuk O dan R, ≥2 level. δ = ρ tertinggi (kondisi layak), dibulatkan ke atas kelipatan 0,05; θ = 1 + δ. Nilai TERTINGGI, bukan rata-rata.
- δ > 0,20 (aturan 19b): telusuri log termal/lingkungan dan plan/buffer. Dua tindakan SAJA: perbaiki penyebab teknis teridentifikasi lalu ulang SEMUA kondisi pilot terdampak dari awal, atau bila tidak ditemukan tetapkan δ apa adanya. Kondisi pilot TIDAK dikeluarkan berdasarkan ρ; eksekusi terukur TIDAK ditambah. δ lebar = keterbatasan.
- δ_SF10 tidak boleh diganti δ_SF1 atau ambang tetap tanpa dasar pengukuran SF10. Bila kelayakan SF10 tidak terpenuhi setelah 18 kondisi, G3 tidak lulus.
- Kriteria G3: semua kriteria pilot terpenuhi; δ_SF1 dan δ_SF10 dapat ditetapkan; skrip, data mentah, log lingkungan, manifest hash tersedia; estimasi waktu dan ruang disk memadai.
- Setelah G3 lulus: kembalikan basis data ke I0 (B.4/reset_index.sql, jumlah 8); hash SQL, parameter, konfigurasi server ke manifest; tag Git G3 SEBELUM eksperimen utama.
- Preseden pengulangan blok: pilot I0 SF1 pertama (Turbo aktif, throttling K16) diulang; hanya pelaksanaan kedua dipakai untuk δ; yang pertama DIARSIPKAN dan dilaporkan di Lampiran E. Pola yang sama berlaku untuk blok yang dibatalkan karena pelanggaran lingkungan.
- ⚠ Status pilot v2 SF10 (I2, I1) dan δ_SF10 = 0,25 (rule 19b berlaku, telusur K23 belum selesai) ada di RUN_LOG, bukan di draf.

## 11. Penyimpangan protokol (3.6.7)
- Dicatat di log dengan tanggal, butir, alasan, kondisi terdampak. Kondisi terdampak diulang dari awal bila hasilnya tidak lagi mengikuti protokol; bila tidak mungkin, beri penanda dan jelaskan di Bab IV.
- Pengulangan karena gagal teknis menurut 3.6.4 BUKAN penyimpangan.

## 12. Data mentah (3.6.8, 3.4.6)
- Tiap percobaan (valid, gagal, tersensor) → berkas K##_run<n>; satu plan dan log lingkungan per kondisi; SHA-256 ke manifest; commit. Berkas mentah TIDAK diubah; tabel hasil dibangkitkan dari berkas oleh skrip.
- Tag Git pada G3 dan G4. Berkas .tbl dbgen tidak disimpan; hash dan perintah pembangkitan dicatat.

## 13. Analisis (3.7)
- Indikator turunan R_rw, R_ix, R_base, C_int, C_sf dari median; rasio dan log₂; sumbu log. Rasio TIDAK dirata-ratakan lintas query, level, atau skala.
- Klasifikasi 4 kelas terhadap θ: lebih cepat (r > θ), lebih lambat (r < 1/θ), dalam ambang variasi pilot (TIDAK ditafsirkan sebagai ketiadaan efek), tak dapat ditentukan (tersensor).
- θ: R_rw/R_ix/R_base = 1+δ_s; C_int = (1+δ_s)²; C_sf atas R = (1+δ_SF1)(1+δ_SF10); C_sf atas C_int = kuadratnya.
- Lima penanda: kurang tegas; variasi melebihi pita pilot (ρ > δ_s); pergeseran kondisi; variasi kurang terjamin (n = 3); warm-up tidak stabil (kondisi penyusun tidak stasioner).
- Tersensor: batas T ≥ τ, bukan angka. Pembilang tersensor → r ≥ τ/T_b; penyebut tersensor → r ≤ T_a/τ; keduanya tersensor → tak dilaporkan. Kelas hanya bila batas melewati θ.
- Plan, planning time, buffer = PENJELAS, bukan uji; asosiasi, bukan bukti kausal. Bandingkan plan eksekusi waktu vs eksekusi plan; tandai bila beda.

## 14. Larangan
- Tidak boleh klaim rewriting atau indexing pasti meningkatkan performa. Hasil negatif, tidak konsisten, trade-off, tersensor = temuan sah.
- Tidak menambah eksekusi, membuang kondisi, atau mengganti nilai protokol berdasarkan hasil. Tidak memperluas ruang lingkup tanpa alasan akademik dan persetujuan.
- Tidak menulis angka eksperimen ke naskah tanpa berkas keluaran.
- Eksperimen utama (G4) tidak boleh jalan sebelum G1; secara praktik tidak sebelum G3 lulus (3.6.2).

## 15. Ketidakselarasan draf dan praktik yang terdeteksi (harus diselesaikan, jangan diam-diam diabaikan)
Status per cek naskah 2026-12-12 (✔ = sudah selesai di naskah; butir tidak dihapus agar jejaknya tetap ada).
1. ✔ Tabel 3.11 shared_buffers sekarang 1 GB. Sisa: penjelasan di 3.8 belum ada (lihat butir 8); kolom "Dasar" kurang satu kurung tutup.
2. ✔ 3.6.4, 3.6.6, 3.3.2, 3.2.2, dan Tabel 3.18 sudah memakai warm-up berulang. Sisa: Tabel 3.24 baris "Kondisi cache" masih "satu warm-up" (butir 9).
3. ✔ Tabel 3.13 "Kondisi cache" sudah warm-up berulang dan restart per blok. Sisa kecil: Tabel 3.13 merujuk restart ke 3.6.5, padahal restart hanya ada di Tabel 3.18 langkah 1.
4. Sebagian. ✔ SF1 18 kondisi dan pengulangan SF1 sebagai v2 sudah ditulis di 3.6.6. ⚠ Naskah belum menyebut pilot SF10 I2/I1 juga dijalankan di bawah v2 (shared_buffers 1 GB, runner dc7d254; RUN_LOG 2026-12-09), dan belum memuat δ_SF10.
5. ✔ RM4 sudah ada di Bab I (1.2, Tujuan 4) dan Tabel 3.3.
6. ⚠ Masih terbuka: 3.7.4 menulis "Pada SF1, persyaratan tersebut dipenuhi melalui cakupan seluruh 18 kondisi" (mendahului hasil); tulis kondisional / apa adanya.
7. ✔ 3.6.6 sudah menjelaskan δ_SF1 v2 menggantikan v1 ke arah mana pun, v1 diarsipkan di Lampiran E. δ_SF1 di naskah masih ⚠ (menunggu delta_count.py).
8. ⚠ 3.8 belum menjelaskan pemilihan shared_buffers 1 GB (dipilih setelah melihat satu kondisi SF10, di bawah panduan 25% RAM, B1-B4 eksploratif, reboot tidak terverifikasi).
9. ⚠ Tabel 3.24 baris "Kondisi cache": "Restart layanan per blok dan satu warm-up (Subbab 3.6.4)" → warm-up berulang.
10. ⚠ 3.6.6 (paragraf δ > 0,20) memakai "statistik _buffer_"; istilah baku "_buffer statistics_".
11. Kecil: 3.9.2 menulis w "3 sampai 10" (bisa 1 bila warm-up pertama > 10 mnt); penanda ke-5 di 3.7.4 kehilangan tanda kutip pembuka;
    Lampiran F belum menyebut protocol/, logs/, script/.