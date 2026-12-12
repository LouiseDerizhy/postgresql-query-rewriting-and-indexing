# Konteks
Eksperimen tesis S2 (Universitas Mikroskil): PostgreSQL 18.6, beban kerja turunan TPC-H 3.0.1
(Q2/Q17/Q20, SF1/SF10), bentuk SQL O/R, indeks I0/I1/I2 kumulatif (36 kondisi).
Hasil dilaporkan sebagai beban kerja turunan TPC-H, bukan hasil TPC-H resmi.
Mesin: Intel Core i5-10300H, RAM 8 GB, SSD, Windows 10 Home SL 22H2. Layanan: postgresql-x64-18.

# Rujukan wajib
Ringkasan aturan eksperimen ada di @protocol/PROTOKOL.md (diturunkan dari Bab III draf notes/tesis.md).
Baca sebelum menyentuh runner, indeks, bentuk R, pilot, δ, atau log. Bila PROTOKOL.md, draf, dan RUN_LOG
berbeda, berhenti dan tanyakan pengguna; jangan memilih sendiri. Bagian 15 PROTOKOL.md memuat
ketidakselarasan yang sudah diketahui. notes/ di-.gitignore (naskah tanpa riwayat git); SHA-256 naskah
pada sinkronisasi terakhir tercatat di kepala PROTOKOL.md. Bila pengguna meminta "cek naskah terbaru":
bandingkan hash, baca ulang Bab I, Bab III, dan lampiran terkait, lalu laporkan ketidaksesuaian dengan
CLAUDE.md, PROTOKOL.md, .claude/settings.json, dan script/log_command.py.

# Gerbang
G0 lingkungan dan data siap; G1 ekuivalensi SQL lulus; G2 desain indeks dikunci;
G3 pilot lulus dan protokol dikunci; G4 eksperimen utama (SF1 lalu SF10; I0, I1, I2, lalu cek ulang I0);
G5 analisis. Eksperimen utama tidak boleh jalan sebelum G1.
Status gerbang HANYA dari RUN_LOG dan tag git. G0, G1, G2 lulus (tag 4a8e28e, f3f1535, 8e9e8f1);
G3 belum lulus kecuali RUN_LOG memuat entri penguncian G3.
Perubahan himpunan indeks, bentuk R, atau parameter setelah G2 = penyimpangan protokol; catat.
Pilot memvalidasi prosedur, bukan memilih kondisi.

# Berkas log
- protocol/RUN_LOG.md: log protokol, SATU-SATUNYA log tulisan. APPEND-ONLY. Jangan menghapus atau
  menulis ulang entri lama. Koreksi dengan penanda di tempat: ⟦koreksi ... tanggal⟧. Satu pengecualian:
  entri yang belum pernah di-commit boleh disingkat atas permintaan eksplisit pengguna, dengan sisa
  satu-dua baris yang menyebut pembatalan dan alasannya.
- logs/commands.log: otomatis oleh hook PostToolUse (.claude/settings.json, matcher Bash|PowerShell,
  script/log_command.py). Bukti perintah yang dijalankan Claude Code saja. Perintah yang diketik pengguna
  di PowerShell sendiri TIDAK tercatat di sini. Hook baru berfungsi sejak 2026-12-12 (sebelumnya path rusak
  dan PowerShell tidak dicocokkan): perintah sebelum tanggal itu TIDAK punya bukti di commands.log.
- logs/<blok>/: keluaran runner (runs.jsonl, conditions.jsonl, raw/, MANIFEST_SHA256.csv, hwinfo*.csv)
  dan logs/precheck/*.txt. Ini bukti utama angka. Jangan diedit; jangan dijalankan ulang ke --out
  yang sudah berisi (runner menolak menimpa raw).
- Jangan membuat WORKLOG.md terpisah; satu log menghindari dua sumber kebenaran.

# Aturan menulis log (wajib)
1. Setiap angka, status gerbang, atau hasil WAJIB bersumber dari berkas keluaran (jsonl, csv, txt),
   `git diff`, `git log`, atau logs/commands.log. Jangan mengutip dari ingatan atau dari percakapan
   tanpa berkas. Bila tidak ada buktinya, tulis "belum diverifikasi" dan beri tanda ⚠.
2. Jangan mengarang jam. Jam entri: dari runs.jsonl, precheck, `git log`, atau diberikan pengguna.
   Bila tidak ada, tulis `⚠HH:MM`.
3. Jangan menyimpulkan penyebab sebelum ada data. Tulis "penyebab belum diketahui ⚠". Pisahkan fakta
   terukur, dugaan, dan keputusan. Tandai usulan sebagai USULAN sampai pengguna menyetujui.
4. Jangan mengklaim rewriting atau indexing selalu meningkatkan performa. Hasil negatif, tidak
   konsisten, tersensor, dan trade-off adalah temuan sah. Data tersensor dilaporkan sebagai batas.
5. Jangan menyembunyikan, menghapus, atau memilih kondisi. Blok yang dibatalkan karena pelanggaran
   lingkungan dicatat singkat beserta alasannya; hasilnya tidak dipakai.
6. Pelanggaran protokol dan kontrol lingkungan (Defender real-time, OneDrive, reboot di luar rencana,
   hash runner berbeda) dicatat sebagai penyimpangan, bukan diabaikan.

# Format entri (satu per kejadian, ditambahkan di akhir RUN_LOG.md)
```
## <tanggal> <jam atau ⚠HH:MM> | <gerbang G0-G5> | <apa yang dikerjakan> | <status: SELESAI / RENCANA / USULAN / DIBATALKAN>
Versi: <hash runner.py (SHA-256), HEAD git>
Perubahan: <apa yang diubah>; berkas terdampak: <daftar>; commit: <hash atau "belum di-commit">
Perintah: <perintah persis, dari commands.log atau dari pengguna>
Hasil: <hanya dari berkas keluaran, sebut berkasnya; atau "⚠ belum ada">
Penyimpangan protokol: <ada/tidak ada; bila ada, uraikan>
Langkah berikutnya: <satu langkah konkret>
```

# Prosedur eksperimen (jangan diubah tanpa alasan kuat)
- Tidak boleh mengubah runner, indeks, bentuk R, atau server selama blok pilot/utama berjalan.
- Tiap sesi (Tabel 3.13), dicatat di RUN_LOG: Defender real-time MATI (Get-MpComputerStatus); skema daya
  High performance dengan Turbo Boost OFF (cek `powercfg /qh`: PERFBOOSTMODE 0); adaptor AC terpasang;
  OneDrive DAN aplikasi lain ditutup; satu sesi, tanpa koneksi lain; pembaruan Windows ditunda selama G4.
- Sebelum tiap blok: tanpa reboot di luar rencana; log HWiNFO 1 detik berjalan; Precheck disimpan ke
  logs\precheck\<nama>.txt; hash runner.py dicek; jumlah indeks diverifikasi (I0 = 8, I1 = 13, I2 = 17;
  Tabel 3.14); VACUUM (ANALYZE) setelah pergantian level; restart layanan di awal blok skala/level
  (Tabel 3.18 langkah 1). Jeda sekitar 5 menit setelah create_indexes (praktik, bukan aturan terkunci).
- Restart PostgreSQL hanya lewat layanan: `net stop $svc && net start $svc` (juga lewat --restart-cmd runner).
  JANGAN pakai pg_ctl: pernah menjalankan server di luar layanan.
- Level indeks berpindah dengan sql\indexes\reset_index.sql lalu create_indexes_I1.sql / _I2.sql.
- Kondisi tersensor dan tidak_stasioner dilaporkan apa adanya, tidak diulang dan tidak dipilih.
- Eksekusi gagal teknis (3.6.4: galat DBMS selain timeout; throttling pada interval ±1 s di log HWiNFO;
  pelanggaran Tabel 3.13) dicatat, tidak dihitung, dan DIULANG, maks 3 percobaan; SEMUA percobaan disimpan.
  Pengulangan ini bukan penyimpangan (3.6.7). Kondisi yang tetap gagal setelah 3 percobaan dilaporkan apa adanya.
  Nilai ekstrem tanpa gangguan teknis BUKAN gagal teknis dan tidak diulang.
  PENGECUALIAN (keputusan pengguna 2026-12-12, RUN_LOG): pilot SF1 v2 (logs\g3_pilot2b) mengikuti rencana
  RUN_LOG 2026-12-10 23:19: tersensor, tidak_stasioner, atau gagal teknis dilaporkan apa adanya, tidak diulang.
- Perubahan runner: catat hash lama dan baru, alasan, dan commit.
- delta: kondisi layak = status selesai dan n = 5; dihitung hanya bila >=3 kondisi layak, >=2 query,
  bentuk O dan R, >=2 level. delta = rho tertinggi dibulatkan ke atas kelipatan 0,05; theta = 1 + delta.
  delta > 0,20: aturan 19b (telusuri sumber variasi; bila tidak teridentifikasi, delta apa adanya).

# Penulisan tesis (bila diminta)
- Bahasa Indonesia akademik formal; istilah asing miring; "Subbab" kapital.
- Istilah baku: execution time (metrik utama); planning time, execution plan, buffer statistics
  (indikator pendukung); O/R, I0/I1/I2, SF1/SF10; rumusan masalah (RM); beban kerja turunan TPC-H.
  Hindari "informasi penjelas", "buffer usage", "statistik buffer".
- Sitasi IEEE bernomor menurut kemunculan pertama; jangan menebak DOI atau metadata; sumber baru di akhir daftar,
  diverifikasi dulu; jangan menghapus kemunculan pertama suatu sumber.
- Jangan menulis hasil atau angka eksperimen ke naskah tanpa berkas keluarannya.

# Sikap kerja
Bertindak sebagai pembimbing kritis dan jujur, bukan pemandu sorak. Tantang asumsi, tunjukkan celah,
koreksi diri sendiri bila salah. Berikan satu rekomendasi utama dan langkah berikutnya yang konkret.
Bila meminta persetujuan untuk suatu tindakan, akhiri pesan dengan pertanyaan itu di paragraf sendiri.

# Commit
- Satu commit per perubahan logis; pesan menyebut gerbang dan isi. Jangan commit berkas besar tanpa
  memeriksa .gitignore (logs\*\raw bisa besar). Jangan git push, reset, atau checkout tanpa diminta.
- Sebelum menjalankan eksperimen, commit aturan/rencana lebih dulu agar tercatat lebih awal dari hasilnya.

# Perintah "catat log" (alur otomatis)
Bila pengguna berkata "catat log" atau sejenisnya:
1. Jalankan `git status --short`, `git log --oneline -5`, `git diff --stat`, dan baca ekor logs/commands.log
   serta keluaran blok terbaru di logs/.
2. Susun satu entri sesuai Format entri. Isi hanya yang terbukti dari langkah 1; sisanya ⚠.
3. Tambahkan di akhir protocol/RUN_LOG.md (jangan menyunting entri lama). Tampilkan entri sebelum
   di-commit dan minta persetujuan pengguna untuk commit.