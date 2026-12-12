# Todo penelitian (diperbarui 1 Des 2026, mengacu draf 29 Nov)

Legenda: ✓ selesai, ◐ sebagian, ✗ belum.
Aturan penomoran: judul dan tabel berurutan per bab atau lampiran, bukan per subbab. Rujuk tabel dengan nomor tabel, bukan nomor lampiran.
Tanda ⚠ = keputusan atau usulan yang harus masuk naskah sebelum dikunci.

| No | Langkah | Deskripsi | Keluaran / bukti | Status |
|---|---|---|---|---|
| | **G0: LINGKUNGAN DAN DATA SIAP** | | | |
| 1 | Pembangkitan dan pemuatan data | dbgen untuk SF1 dan SF10, muat data, PK dulu, FK sesudah muat, `VACUUM (ANALYZE)`. | A.4–A.6, A.8 | ✓ |
| 2 | Verifikasi constraint dan jumlah baris | 8 PK, 10 FK, jumlah baris sesuai Tabel 2.3. | Laporan A.5 | ✓ |
| 3 | Terapkan konfigurasi Tabel 3.11 | `ALTER SYSTEM`, restart, `pg_settings` berhash. | Tabel A.6 | ✓ |
| 4 | Verifikasi UTF8 dan kolasi | Kueri `pg_database`. Hasil: sf01/sf1/sf10 = English_Indonesia.1252, mini = C. | Tabel A.7 | ✓ |
| 5 | Verifikasi I0 = 8 indeks | B.5 di SF1, SF10, SF0.1. | Tabel B.2 | ✓ |
| 6 | *Hash* berkas data dan uji determinisme | `.tbl` SF0.1, SF1, SF1_regen, SF10. | Tabel A.11 | ✓ (delapan berkas SF1 dan SF1_regen identik; naskah tinggal kalimat kesimpulan, lihat daftar cacat) |
| 7 | Verifikasi SF0.1 | Jumlah baris, constraint (8 PK, 10 FK). | Lampiran A.10, Tabel A.8–A.9 | ✓ |
| 8 | Versi alat dan ruang disk | X ≈ 52 GiB, ruang kosong 98,2 GiB. | `environment.txt`, Tabel A.10 | ✓ |
| 9 | Nyatakan G0 lulus | Tag Git `G0`, commit 4a8e28e. | Tabel A.12–A.13 | ✓ (naskah Tabel A.12 masih perlu dirapikan, lihat daftar cacat) |
| | **G1: EKUIVALENSI SQL** | | | |
| 10 | Bekukan 6 berkas SQL | O dan R tabel turunan, ekspresi tanggal Q20 sama, hash dihitung. | `sql\queries\`, `SQL_SHA256.csv` | ✓ |
| 11 | Lapis 1: DB mini | 6 uji PASS; hasil O cocok dengan nilai harapan manual. | `logs\g1\mini` | ✓ |
| 12 | Lapis 2 di SF0.1 | 9 uji PASS (3 *query* × 3 set parameter). | `logs\g1\sf01` | ✓ |
| 13 | Lapis 2 di SF1 | Q2 pada I0 (100 baris); Q17 dan Q20 (1 dan 186 baris) pada `tpch_sf1_eq`. Semua PASS. | `logs\g1\sf1` | ✓ |
| 14 | Lapis 3 | Dicocokkan dengan keluaran contoh klausa 2.4.2.5, 2.4.17.5, 2.4.20.5. Cocok. Keterbatasan: Appendix C spesifikasi hanya *machine-readable*. | Tabel C.5 | ✓ (sudah di naskah) |
| 15 | SF10 | *Fallback* Subbab 3.6.3 (data mini, SF0.1, SF1). Opsional: cek di I1. | Catatan keterbatasan | ◐ |
| 16 | Nyatakan G1 lulus | `tpch_sf1_eq` dihapus; tag `G1` pada commit f3f1535 (26 Nov 2026 01:03 WIB). Naskah: Tabel C.4 (18 baris), C.5 (lapis 3), C.6 (hash SQL), C.7 (identitas penguncian), Lampiran C.4 (`validate.py`), Subbab 3.6.3 sudah ✓. Bila R berubah, seluruh G1 diulang. | Tabel C.4–C.7, tag G1 | ✓ |
| | **G2: DESAIN INDEKS DIKUNCI** | | | |
| 17 | Uji skrip indeks di SF1 | `script\index_test.py` pada `tpch_sf1`: I0 (8) → I1 (13) → I2 (17) → reset (8), selisih daftar nol baris, `VACUUM (ANALYZE)` sesudahnya. Nama PK sebenarnya `pk_*`. Naskah: Tabel B.2, B.3 (Lampiran B.7). | Tabel B.2, B.3 terisi | ✓ |
| 18 | Konfirmasi jumlah indeks I2 | **17 final** (I0 = 8, I1 = 13, I2 = 17). Konsisten di Subbab 3.5.3, Tabel 3.14, Tabel 3.17, Tabel B.1, B.2. Subbab 2.5.1 tidak menyebut angka. | Keputusan tercatat | ✓ |
| 19 | Bekukan desain | Tag `G2` pada commit 8e9e8f1 (28 Nov 2026 02:31 WIB); `sql\indexes\INDEX_SHA256.csv`; naskah Lampiran B.8 (Tabel B.4). Teks R tidak berubah sejak G1 (diff kosong). Hash Tabel B.4 sudah dicocokkan; `index_test.py` dan path skrip `.sql` (`sql\indexes\`) sudah diperbaiki sebelum pembekuan; tag G0, G1, G2 sudah di-push. | B.8, tag G2 | ✓ |
| | **PRA-G3: KEPUTUSAN YANG HARUS MASUK NASKAH SEBELUM PILOT (diputuskan 1 Des 2026)** | | | |
| 19a | Kirim pertanyaan ke dosen | (1) Apakah pilot dan G4 boleh dimulai sebelum proposal disetujui? (2) Apakah masukan peninjau soal SF1 vs SF10 dan pilot vs eksperimen utama menuntut perubahan desain? Perubahan matriks, n, atau τ harus datang sebelum tag G3. Pilot SF1 boleh jalan sambil menunggu; tag G3 jangan dipasang sebelum ada jawaban. Sekalian tanyakan tenggat proposal/seminar/sidang untuk mengisi jadwal. | Pesan terkirim, balasan dicatat | ✗ |
| 19b | Aturan bila variasi pilot lebar ⚠ | Subbab 3.6.6: bila δ pada suatu skala > 0,20, telusuri sumber variasi (log termal dan lingkungan); tindakan hanya (i) perbaiki penyebab teknis lalu ulang seluruh kondisi pilot yang terdampak, atau (ii) tetapkan δ apa adanya; kondisi tidak dibuang berdasarkan ρ; n tidak ditambah; δ lebar dilaporkan sebagai keterbatasan. Hapus klausa "penambahan pengulangan ... diputuskan sebelum G3" di paragraf *Kecukupan data* Subbab 3.3. | Teks Subbab 3.6.6 dan 3.3 | ✗ |
| 19c | Cakupan pilot SF10 ⚠ | Subbab 3.6.6: sekurang-kurangnya 12 kondisi (6 I2 + 6 I1), karena kriteria kelayakan mensyaratkan ≥ 2 level; I0 hanya bila kriteria belum terpenuhi. Transisi: B.2 lalu B.3 (uji I2); B.4 lalu B.2 (uji I1); B.4 (I0 bila perlu); tiap transisi diikuti B.5 dan `VACUUM (ANALYZE)`. Ganti semua kalimat "cakupan awal enam kondisi". Tabel 3.17 baris G3: rujuk "(Subbab 3.6.6)" pada kriteria δ. | Teks Subbab 3.6.6, Tabel 3.17 | ✗ |
| 19d | Format keluaran `FORMAT JSON` ⚠ | Opsi untuk *warm-up* dan semua eksekusi terukur: `EXPLAIN (ANALYZE, BUFFERS, TIMING OFF, FORMAT JSON)`. Ubah Tabel 3.12 (baris *Execution time*), Tabel 3.18 langkah 2 (opsi) dan langkah 3 ("opsi yang sama seperti langkah 2 (termasuk FORMAT JSON) ... dari keluaran JSON"). Cari "TIMING OFF" di seluruh naskah, lampiran, dan skrip; samakan semuanya. | Tabel 3.12, 3.18, skrip | ✗ |
| 19e | Kriteria *throttling* ⚠ | Subbab 3.6.4 butir 2: gagal teknis bila pada interval eksekusi (cap waktu mulai-selesai dari skrip) log HWiNFO memuat ≥ 1 sampel dengan *thermal throttling* aktif pada inti atau paket CPU. *Power limit exceeded* hanya dicatat, tidak menggagalkan. Frekuensi dan suhu = informasi pendukung. Cek nama kolom aktual di CSV HWiNFO. | Teks Subbab 3.6.4 | ✗ |
| 19f | *Seed* urutan ⚠ | Tetapkan *seed* utama (angka bebas) dan commit beserta tanggal sebelum run pertama. Urutan per blok dibangkitkan dengan *seed* turunan (seed utama, skala, level); berkas urutan pilot dan G4 dibangkitkan sebelum eksekusi dan di-*hash* ke manifest; cek ulang I0 memakai urutan blok I0 awal. Ubah Subbab 3.6.5 dan kolom *Yang dikunci* Tabel 3.17 baris G3 menjadi "Tabel 3.18, δ<sub>s</sub>, konfigurasi server, *seed* dan berkas urutan eksekusi". | Teks Subbab 3.6.5, Tabel 3.17, commit seed | ✗ |
| | **G3: PILOT DAN PENGUNCIAN PROTOKOL** | | | |
| 20a | Skrip pelaksana dan parser JSON | Restart per blok (Windows: shell admin, uji dulu), verifikasi level (B.5), `VACUUM (ANALYZE)`, 1 *warm-up*, n eksekusi (Tabel 3.18 langkah 1–7), satu eksekusi *plan* JSON, perbandingan struktur *plan* terukur vs *plan*, ulangan teknis maks. 3, penamaan `K##_run_n`. `statement_timeout` sebagai parameter (pilot 10 menit, G4 60 menit); catat hasil `SHOW statement_timeout` di setiap run. | Skrip di repositori | ✗ |
| 20b | Pencatat suhu/frekuensi dan cap waktu | HWiNFO CSV interval 1 detik; skrip menulis cap waktu mulai-selesai tiap tahap (zona waktu sama dengan HWiNFO); deteksi *thermal throttling* sesuai 19e. | Skrip dan log lingkungan | ✗ |
| 20c | Manifest *hash* | SHA-256 semua berkas mentah, berkas urutan, SQL, konfigurasi; commit ke repositori. | Manifest | ✗ |
| 20d | Uji asap di SF0.1 | Jalankan seluruh pelaksana end-to-end di `tpch_sf01` (bukan kondisi eksperimen, data tidak dipakai); catat di log repositori sebagai uji skrip. **Wajib lulus sebelum no. 22.** | Log uji asap | ✗ |
| 20e | Keputusan Lampiran D | Draf 29 Nov hanya memuat Lampiran A–C dan skrip disimpan di repositori. Pilih: Lampiran D benar-benar dibuat, atau no. 20 dan 39 diubah menjadi "skrip di repositori". Tidak memblokir G3, tetapi akan jadi temuan audit. ⚠ | Keputusan tercatat | ✗ |
| 21 | Siapkan lingkungan pengukuran | Adaptor AC, daya performa tinggi, Windows Update ditunda, aplikasi lain ditutup, `autovacuum` off, ruang disk dicek; HWiNFO merekam; pengecualian antivirus dicatat sebagai perlakuan (konfigurasi sama di G4); sleep/hibernasi nonaktif; laptop di permukaan datar berventilasi baik. | Checklist lingkungan | ✗ |
| 22 | Pilot SF1 | 18 kondisi, *timeout* 10 menit, 1 *warm-up* + 5 eksekusi. Uji juga bahwa kolom *throttling* (19e) terbaca. | `logs\g3` | ✗ |
| 23 | Pilot SF10 bertahap | Minimal 12 kondisi (6 I2 + 6 I1); I0 bila kriteria belum terpenuhi (lihat 19c). Pembuatan indeks SF10 diuji pertama kali di sini; catat waktunya, bukan sebagai data. | `logs\g3` | ✗ |
| 24 | Hitung δ per skala | ρ tertinggi, dibulatkan ke atas ke kelipatan 0,05; terapkan aturan 19b bila δ > 0,20. | δ<sub>SF1</sub>, δ<sub>SF10</sub> | ✗ |
| 25 | Evaluasi enam kriteria pilot | Termasuk estimasi waktu G4 dan disk. Isi Subbab 3.9.2. | Keputusan n dan τ | ✗ |
| 26 | Kunci protokol | Konfigurasi, n, τ, urutan, δ, *seed* dan berkas urutan. Kembalikan DB ke I0 (`VACUUM (ANALYZE)`). Tag `G3` **hanya setelah** dosen menjawab (19a). | Tabel 3.18 final | ✗ |
| | **G4: EKSPERIMEN UTAMA** | | | |
| 27 | SF1, blok I0 | 6 kondisi, urutan acak *seed* tetap. | `logs\g4\raw` | ✗ |
| 28 | SF1, blok I1 | Buat I1, catat waktu dan ukuran, `VACUUM (ANALYZE)`. | Data mentah | ✗ |
| 29 | SF1, blok I2 | Buat I2, catat waktu dan ukuran. | Data mentah | ✗ |
| 30 | SF1, reset dan cek ulang I0 | B.4, ulang enam kondisi I0 kecuali yang tersensor. | Penanda "pergeseran kondisi" | ✗ |
| 31 | SF10 | Ulangi 27–30. Q17 dan Q20 O–I0 hampir pasti tersensor; *plan* tanpa ANALYZE. | Data mentah SF10 | ✗ |
| 32 | Pemantauan dan penyimpangan | Gagal teknis diulang maks. 3 kali; penyimpangan dicatat. | Log penyimpangan | ✗ |
| 33 | Tutup G4 | 36 kondisi berstatus akhir, hash, tag `G4`. | Tag G4 | ✗ |
| | **G5: ANALISIS** | | | |
| 34 | Ringkasan per kondisi | n, median T, min, max, ρ, median *planning time*, status. | Tabel K01–K36 | ✗ |
| 35 | Indikator turunan dan klasifikasi | R<sub>rw</sub>, R<sub>ix</sub>, R<sub>base</sub>, C<sub>int</sub>, C<sub>sf</sub>; log₂, θ, 4 kelas, aturan data tersensor. | Tabel 3.20 | ✗ |
| 36 | Analisis *plan* dan *buffer* | Fitur Tabel 2.7 pada semua pasangan Tabel 3.6. | Tabel perbandingan *plan* | ✗ |
| 37 | Manfaat dan biaya indeks | Ukuran, selisih terhadap I0, waktu pembuatan, tanpa skor gabungan. | Tabel 3.22 | ✗ |
| 38 | Regenerasi tabel | Semua tabel dari data mentah dengan skrip. | Skrip analisis | ✗ |
| | **PASCA-EKSPERIMEN** | | | |
| 39 | Tulis Bab IV dan V | Hasil dan pembahasan per blok *query*, tidak dirata-ratakan lintas *query*. Lengkapi lampiran sesuai keputusan 20e. | Naskah | ✗ |
| 40 | Finalisasi dan diseminasi | Jadwal Subbab 3.9, finalisasi repositori, sidang, revisi. | Naskah akhir | ✗ |

## Cacat naskah yang masih perlu dibereskan (per draf 29 Nov)

**Sudah beres:** Tabel A.6; baris `autovacuum` dan `statement_timeout` Tabel 3.11; Lampiran A.10; rujukan ruang disk (Tabel A.10); judul Lampiran A.12; isi Tabel A.11 beserta kalimat kesimpulan determinisme, format hash seragam (dua bagian 32 karakter), dan rujukan berkas hash; baris 6 Tabel A.12 (catatan "cek SF1 dan SF10" hilang); waktu Tabel A.13 (cocok dengan `git log -1 --format=%ci G0`); Subbab 3.6.3; Subbab 3.6.5; Tabel 3.14; kalimat Lampiran B.1; Lampiran C.4 (`validate.py`); judul kolom Tabel C.4 dan C.5 (`****` hilang); Tabel B.1 (nama `pk_*`); Tabel B.2, Lampiran B.7 (Tabel B.3), Lampiran B.8 (Tabel B.4); kalimat G2 di Tabel 3.17; waktu Tabel B.4 (02:31 WIB).

**A. G0 dan G1 (sisa, kecil)**
4. **Set parameter tambahan G1 (set 2 dan 3):** kalimat di bawah Tabel C.5 sudah menyebutnya "parameter tambahan khusus G1", tetapi nilainya masih hanya ada di kode Lampiran C.4. Tambahkan tabel terpisah di Lampiran C.1 (ditandai "khusus G1, bukan untuk pengukuran") dan sebut di baris A1 Tabel 3.2 (sekarang hanya satu set).
5. **Format:** Tabel C.7 (SHA-256 `SQL_SHA256.csv`) masih memuat `<br><br>` di dalam sel hash; ganti dengan format dua bagian 32 karakter seperti Tabel B.4. Sel SQL Q20 di Tabel C.2/C.3 juga memuat `<br><br>` dan `&nbsp;`; periksa tampilannya di dokumen akhir (mungkin hanya artefak ekspor).

**B. G2 dan seterusnya**
6. ~~Lampiran B.7, B.8, Tabel B.2~~ selesai (G2, 28 Nov). Tag G0/G1/G2 sudah di-push; hash Tabel B.4 sudah dicocokkan.
7. **Subbab 2.6.3** menyebut penelusuran di empat basis data, tetapi Tabel 2.10 hanya memuat mesin web umum (menunggu penelusuran literatur).
8. **Tabel 3.26 / Subbab 3.9** belum punya kolom waktu dan belum mencakup diseminasi. Butuh tenggat dari dosen (lihat 19a).
9. **Literatur:** verifikasi sumber baru [32]-[37]; lengkapi penelusuran (Scopus, ACM DL, SINTA/Garuda).
10. **Dosen:** dipindah ke 19a (pra-G3).

**C. Terakhir (setelah isi naskah stabil)**
11. **Daftar Tabel dan Daftar Lampiran** belum diperbarui: Tabel A.4 tertulis "SF2" (seharusnya SF10); daftar tabel Lampiran A berhenti di A.6 dan berikutnya dari B.1; entri Lampiran C masih lama. Abaikan dulu sampai akhir.

## Langkah berikutnya

G0, G1, dan G2 selesai. Urutan kerja menuju G3:
1. Malam ini: **19a** (kirim pertanyaan ke dosen) dan **19f** (tetapkan dan commit *seed*).
2. Masukkan **19b–19e** ke naskah (sekali jalan, lokasi sudah tercantum pada tiap baris).
3. **20a–20d**: bangun pelaksana dan pencatat, uji asap di SF0.1.
4. **21** lalu **22** (pilot SF1), **23** (pilot SF10), **24–25**.
5. **26**: tag G3 setelah dosen menjawab.

Paralel: butir 4 dan 5 (penyuntingan naskah kecil).