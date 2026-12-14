**EVALUASI EKSPERIMENTAL STRATEGI INDEXING DAN SQL QUERY REWRITING TERHADAP PERFORMA QUERY POSTGRESQL UNTUK MENDUKUNG PENGELOLAAN BASIS DATA**

**TESIS**

**PROGRAM STUDI S-2 TEKNOLOGI INFORMASI**

**FAKULTAS INFORMATIKA**

**UNIVERSITAS MIKROSKIL**

**MEDAN**

**2026**

**DAFTAR ISI**

[DAFTAR GAMBAR 5](#daftar-gambar)

[DAFTAR TABEL 6](#daftar-tabel)

[DAFTAR LAMPIRAN 8](#daftar-lampiran)

[DAFTAR SINGKATAN DAN NOTASI 9](#daftar-singkatan-dan-notasi)

[BAB I PENDAHULUAN 10](#bab-ipendahuluan)

[1.1 Latar Belakang 10](#11-latar-belakang)

[1.2 Rumusan Masalah 11](#12-rumusan-masalah)

[1.3 Tujuan 12](#13-tujuan)

[1.4 Manfaat 12](#14-manfaat)

[1.5 Ruang Lingkup 13](#15-ruang-lingkup)

[BAB II KAJIAN LITERATUR 15](#bab-iikajian-literatur)

[2.1 State of the Art 15](#21-state-of-the-art)

[2.1.1 Penelitian tentang Optimasi Query dan Pemilihan Execution Plan 15](#211-penelitian-tentang-optimasi-query-dan-pemilihan-execution-plan)

[2.1.2 Penelitian tentang SQL Query Rewriting dan Query Decorrelation 16](#212-penelitian-tentang-sql-query-rewriting-dan-query-decorrelation)

[2.1.3 Penelitian tentang Indexing dan Strategi Akses Data 18](#213-penelitian-tentang-indexing-dan-strategi-akses-data)

[2.1.4 Penelitian tentang Evaluasi Performa dan Eksperimen Optimasi Query 19](#214-penelitian-tentang-evaluasi-performa-dan-eksperimen-optimasi-query)

[2.2 Sintesis Kritis dan Kesenjangan Penelitian 20](#22-sintesis-kritis-dan-kesenjangan-penelitian)

[2.2.1 Perbandingan Temuan dan Metode Penelitian Terdahulu 20](#221-perbandingan-temuan-dan-metode-penelitian-terdahulu)

[2.2.2 Keterbatasan yang Didukung Sumber 22](#222-keterbatasan-yang-didukung-sumber)

[2.2.3 Celah Penelitian dan Dasar Penelitian 23](#223-celah-penelitian-dan-dasar-penelitian)

[2.3 Tinjauan Objek, Konteks, dan Arsitektur Penelitian 23](#23-tinjauan-objek-konteks-dan-arsitektur-penelitian)

[2.3.1 PostgreSQL 18.6 23](#231-postgresql-186)

[2.3.2 Benchmark TPC-H 25](#232-benchmark-tpc-h)

[2.3.3 Query TPC-H Q2, Q17, dan Q20 25](#233-query-tpc-h-q2-q17-dan-q20)

[2.3.4 Skala Dataset SF1 dan SF10 26](#234-skala-dataset-sf1-dan-sf10)

[2.3.5 Arsitektur dan Lingkungan Teknis Penelitian 27](#235-arsitektur-dan-lingkungan-teknis-penelitian)

[2.4 Landasan Teoretis dan Kerangka Konseptual 28](#24-landasan-teoretis-dan-kerangka-konseptual)

[2.4.1 Pemrosesan dan Optimasi Query sebagai Dasar Pengamatan Kinerja 28](#241-pemrosesan-dan-optimasi-query-sebagai-dasar-pengamatan-kinerja)

[2.4.2 SQL Query Rewriting dan Decorrelation 28](#242-sql-query-rewriting-dan-decorrelation)

[2.4.3 Indexing dan Strategi Data Akses 30](#243-indexing-dan-strategi-data-akses)

[2.4.4 Hubungan antara Rewriting, Indexing, Execution Plan, dan Performa 30](#244-hubungan-antara-rewriting-indexing-execution-plan-dan-performa)

[2.4.5 Kerangka Konseptual Penelitian 31](#245-kerangka-konseptual-penelitian)

[2.5 Operasionalisasi Konstruk dan Parameter Penelitian 32](#25-operasionalisasi-konstruk-dan-parameter-penelitian)

[2.5.1 Faktor Eksperimen dan Kondisi Penelitian 32](#251-faktor-eksperimen-dan-kondisi-penelitian)

[2.5.2 Indikator Performa dan Sumber Pengukuran 34](#252-indikator-performa-dan-sumber-pengukuran)

[2.5.3 Indikator Turunan 36](#253-indikator-turunan)

[2.5.4 Variabel Kontrol dan Batas Operasional 37](#254-variabel-kontrol-dan-batas-operasional)

[2.6 Posisi Penelitian dan Pernyataan Kebaruan 37](#26-posisi-penelitian-dan-pernyataan-kebaruan)

[2.6.1 Posisi Penelitian di antara Studi Terdahulu 37](#261-posisi-penelitian-di-antara-studi-terdahulu)

[2.6.2 Kontribusi Empiris yang Dituju 38](#262-kontribusi-empiris-yang-dituju)

[2.6.3 Pernyataan Kebaruan dan Batasnya 39](#263-pernyataan-kebaruan-dan-batasnya)

[2.6.4 Batas Generalisasi Hasil 40](#264-batas-generalisasi-hasil)

[BAB III METODOLOGI PENELITIAN 42](#bab-iiimetodologi-penelitian)

[3.1 Analisis Masalah dan Formulasi 42](#31-analisis-masalah-dan-formulasi)

[3.1.1 Alur Input-Proses-Output 42](#311-alur-input-proses-output)

[3.1.2 Ringkasan Kesenjangan 43](#312-ringkasan-kesenjangan)

[3.1.3 Asumsi 43](#313-asumsi)

[3.1.4 Skenario dan Struktur Kondisi Eksperimen 44](#314-skenario-dan-struktur-kondisi-eksperimen)

[3.1.5 Unit Analisis 44](#315-unit-analisis)

[3.1.6 Pemetaan Rumusan Masalah ke Keluaran 44](#316-pemetaan-rumusan-masalah-ke-keluaran)

[3.2 Research Design 45](#32-desain-penelitian)

[3.2.1 Pendekatan Eksperimen 45](#321-pendekatan-eksperimen)

[3.2.2 Desain Faktorial Penuh Terblok 45](#322-desain-faktorial-penuh-terblok)

[3.2.3 Variabel Penelitian 47](#323-variabel-penelitian)

[3.2.4 Batas Inferensi 49](#324-batas-inferensi)

[3.3 Data, Sampling, dan Partisipan 49](#33-data-sampling-dan-partisipan)

[3.3.1 Partisipan dan Sumber Data 49](#331-partisipan-dan-sumber-data)

[3.3.2 Populasi, Sampel, dan Justifikasi 49](#332-populasi-sampel-dan-justifikasi)

[3.3.3 Pembangkitan, Pemuatan, dan Verifikasi Data 50](#333-pembangkitan-pemuatan-dan-verifikasi-data)

[3.3.4 Parameter _Query_ serta Inklusi dan Eksklusi 51](#334-parameter-query-serta-inklusi-dan-eksklusi)

[3.4 Instrumentasi dan Lingkungan Penelitian 52](#34-instrumentasi-dan-lingkungan-penelitian)

[3.4.1 Perangkat Keras dan Sistem Operasi 52](#341-perangkat-keras-dan-sistem-operasi)

[3.4.2 Perangkat Lunak 53](#342-perangkat-lunak)

[3.4.3 Konfigurasi Server 54](#343-konfigurasi-server)

[3.4.4 Instrumen Ukur 56](#344-instrumen-ukur)

[3.4.5 Kontrol Lingkungan 56](#345-kontrol-lingkungan)

[3.4.6 Struktur Repositori 57](#346-struktur-repositori)

[3.5 Kerangka dan Arsitektur Eksperimen 58](#35-kerangka-dan-arsitektur-eksperimen)

[3.5.1 Arsitektur Kerangka 58](#351-arsitektur-kerangka)

[3.5.2 Rasional Teoritis 59](#352-rasional-teoritis)

[3.5.3 Rancangan Level Indeks 60](#353-rancangan-level-indeks)

[3.5.4 Rancangan Bentuk R 61](#354-rancangan-bentuk-r)

[3.5.5 Kriteria Kesetaraan Hasil 63](#355-kriteria-kesetaraan-hasil)

[3.6 Prosedur Eksperimen dan Validasi 63](#36-prosedur-eksperimen-dan-validasi)

[3.6.1 Baseline, Perlakuan, dan Pembanding 63](#361-baseline-perlakuan-dan-pembanding)

[3.6.2 Gerbang Prosedur 64](#362-gerbang-prosedur)

[3.6.3 Validasi Ekuivalensi SQL 66](#363-validasi-ekuivalensi-sql)

[3.6.4 Protokol per Kondisi 67](#364-protokol-per-kondisi)

[3.6.5 Urutan dan Pergantian Level 69](#365-urutan-dan-pergantian-level)

[3.6.6 Pilot 70](#366-pilot)

[3.6.7 Penyimpangan Protokol 71](#367-penyimpangan-protokol)

[3.6.8 Penyimpanan Data Mentah 72](#368-penyimpanan-data-mentah)

[3.7 Analisis dan Evaluasi Data 72](#37-analisis-dan-evaluasi-data)

[3.7.1 Pendekatan Analisis 72](#371-pendekatan-analisis)

[3.7.2 Ringkasan per Kondisi 72](#372-ringkasan-per-kondisi)

[3.7.3 Indikator Turunan dan Skala Logaritmik 73](#373-indikator-turunan-dan-skala-logaritmik)

[3.7.4 Pita Variasi dan Klasifikasi Perubahan 73](#374-pita-variasi-dan-klasifikasi-perubahan)

[3.7.5 Data Tersensor 77](#375-data-tersensor)

[3.7.6 Plan dan Buffer 77](#376-plan-dan-buffer)

[3.7.7 Analisis Manfaat dan Biaya Indeks 78](#377-analisis-manfaat-dan-biaya-indeks)

[3.8 Validitas, Reliabilitas, dan Ancaman terhadap Validitas 79](#38-validitas-reliabilitas-dan-ancaman-terhadap-validitas)

[3.8.1 Validitas Konstruk 79](#381-validitas-konstruk)

[3.8.2 Validitas Internal dan Bias 80](#382-validitas-internal-dan-bias)

[3.8.3 Validitas Eksternal 81](#383-validitas-eksternal)

[3.8.4 Reliabilitas dan Reproduktibilitas 82](#384-reliabilitas-dan-reproduktibilitas)

[3.8.5 Keterbatasan 82](#385-keterbatasan)

[3.9 Tahapan Penelitian 82](#39-tahapan-penelitian)

[3.9.1 Tahapan 82](#391-tahapan)

[3.9.2 Estimasi Waktu Eksperimen Utama 83](#392-estimasi-waktu-eksperimen-utama)

[DAFTAR PUSTAKA 84](#daftar-pustaka)

# DAFTAR GAMBAR

Gambar 2.1 Alur Komponen Penelitian Secara Konseptual 27

Gambar 2.2 Kerangka Konseptual Penelitian 32

Gambar 3.1 Alur input–proses–output penelitian 43

Gambar 3.2 Diagram Matriks 36 Kondisi Eksperimen 47

Gambar 3.3 Alur Pembangkitan, Pemuatan, dan Verifikasi Data 50

Gambar 3.4 Lapisan Lingkungan Eksperimen 54

Gambar 3.5 Struktur Repositori 58

Gambar 3.6 Arsitektur Kerangka Eksperimen 59

Gambar 3.7 Alur Gerbang Prosedur Eksperimen 64

Gambar 3.8 Aturan Klasifikasi Perubahan Execution Time 76

# DAFTAR TABEL

Tabel 2.1 Perbandingan Penelitian Terdahulu 20

Tabel 2.2 Karakteristik Query yang Dievaluasi \[17\] 25

Tabel 2.3 Kardinalitas Tabel TPC-H pada SF1 dan SF10 \[17\] 26

Tabel 2.4 Titik Rawan Kesetaraan Semantik Per Query 29

Tabel 2.5 Relasi Konseptual 31

Tabel 2.6 Definisi Operasional Faktor dan Kondisi Pengujian 33

Tabel 2.7 Indikator Performa dan Sumber Pengukuran 34

Tabel 2.8 Indikator Turunan 36

Tabel 2.9 Posisi Penelitian Terdahulu 37

Tabel 2.10 Ringkasan Penelusuran Literatur untuk Verifikasi Kesenjangan 40

Tabel 3.1 Ringkasan input–proses–output 42

Tabel 3.2 Asumsi Penelitian 43

Tabel 3.3 Pemetaan Rumusan Masalah ke Keluaran 44

Tabel 3.4 Matriks 36 Kondisi Eksperimen 46

Tabel 3.5 Faktor, Level, dan Variabel Respons 47

Tabel 3.6 Struktur Perbandingan Indikator Turunan 48

Tabel 3.7 Nilai Parameter Validasi TPC-H 3.0.1 \[17\] 51

Tabel 3.8 Kriteria Inklusi dan Eksklusi 52

Tabel 3.9 Spesifikasi Perangkat Keras dan Sistem Operasi 52

Tabel 3.10 Perangkat Lunak 53

Tabel 3.11 Parameter Server 54

Tabel 3.12 Instrumen dan Indikator yang Diukur 56

Tabel 3.13 Variabel Kontrol dan Cara Pengendaliannya 56

Tabel 3.14 Indeks Tambahan per Level 60

Tabel 3.15 Rancangan Bentuk R per Query 62

Tabel 3.16 Peran Kondisi Eksperimen 63

Tabel 3.17 Kriteria Lulus per Gerbang 64

Tabel 3.18 Protokol per Kondisi 67

Tabel 3.19 Ambang θ per Indikator 74

Tabel 3.20 Kerangka Tabel Hasil Rasio dan Klasifikasi 76

Tabel 3.21 Penanganan Data Tersensor Pada Rasio r = T<sub>a</sub> / T<sub>b</sub> 77

Tabel 3.22 Kerangka Tabel Manfaat dan Biaya Indeks 78

Tabel 3.23 Ancaman Validitas Konstruk 79

Tabel 3.24 Ancaman Validitas Internal dan Bias 80

Tabel 3.25 Ancaman Validitas Eksternal 81

Tabel 3.26 Tahapan Penelitian 83

Tabel A.1 Informasi dan Versi Perangkat 87

Tabel A.2 Skrip Verifikasi Database 91

Tabel A.3 Hasil Verifikasi Jumlah Record SF1 92

Tabel A.4 Hasil Verifikasi Jumlah Record SF10 93

Tabel A.5 Laporan Verifikasi 93

Tabel A.6 Konfigurasi PostgreSQL pada G0 97

Tabel A.7 Hasil Verifikasi Encoding dan Kolasi 98

Tabel A.8 Hasil Verifikasi Jumlah Record SF0.1 98

Tabel A.9 Ringkasan Verifikasi Constraint SF0.1 98

Tabel A.10 Ringkasan Ukuran Basis Data dan Ruang Disk 99

Tabel A.11 Hash SHA-256 Berkas .tbl 99

Tabel A.12 Ringkasan Pernyataan G0 101

Tabel A.13 Identitas Penguncian G0 102

Tabel B.1 Inventaris Indeks I0, I1, dan I2 103

Tabel B.2 Hasil Verifikasi Jumlah Indeks per Tahap 105

Tabel B.3 Ukuran dan Waktu Pembuatan Indeks pada Uji Skrip SF1 106

Tabel B.4 Identitas Penguncian G2 107

Tabel C.1 Parameter Validasi Query 108

Tabel C.2 SQL Original 108

Tabel C.3 SQL Rewriting 110

Tabel C.4 Ringkasan Laporan Validasi Ekuivalensi SQL Original dan SQL Rewritten 115

Tabel C.5 Hasil Pencocokan Keluaran dengan Keluaran Contoh Spesifikasi TPC-H 116

Tabel C.6 Hash SHA-256 Berkas SQL Beku (G1) 117

Tabel C.7 Identitas Penguncian G1 118

# DAFTAR LAMPIRAN

Lampiran A Persiapan Dataset, DDL, dan Konfigurasi Database 83

Lampiran B Rancangan dan Implementasi Indeks I0, I1, dan I2 94

Lampiran C SQL Original, SQL Rewriting, dan Validasi Ekuivalensi 98

Lampiran D Protokol Eksperimen dan Bukti Eksekusi Skrip 110

Lampiran E Bukti Pilot, Perhitungan, Klasifikasi, dan Pengendalian Validitas 111

Lampiran F Repositori Penelitian 112

# DAFTAR SINGKATAN DAN NOTASI

| **Simbol**                                                                        | **Arti**                                                            |
| --------------------------------------------------------------------------------- | ------------------------------------------------------------------- |
| DBMS, SQL, SF, PK, FK, DDL, CTE, LLM, JOB                                         | Sesuai pada kemunculan pertama                                      |
| TPC-H                                                                             | Benchmark decision support dari TPC                                 |
| RM                                                                                | Rumusan masalah                                                     |
| O, R                                                                              | Bentuk SQL asli dan hasil rewriting                                 |
| I0, I1, I2                                                                        | Level indeks (kumulatif)                                            |
| G0–G5                                                                             | Gerbang prosedur (Subbab 3.6.2)                                     |
| K01–K36                                                                           | Kode kondisi eksperimen                                             |
| q, f, ℓ, s                                                                        | Query (Q2, Q17, Q20), bentuk SQL, level indeks (ℓ ∈ {0,1,2}), skala |
| T(q, f, ℓ, s)                                                                     | Median execution time suatu kondisi                                 |
| n, τ                                                                              | Jumlah eksekusi terukur; nilai statement_timeout                    |
| ρ, δ<sub>s</sub>, θ                                                               | Rentang relatif; pita variasi skala s; ambang klasifikasi           |
| r                                                                                 | Rasio generik dua median T                                          |
| R<sub>rw</sub>, R<sub>ix</sub>, R<sub>base</sub>, C<sub>int</sub>, C<sub>sf</sub> | Indikator turunan (Tabel 2.8)                                       |

# BAB I

PENDAHULUAN

# 1.1 Latar Belakang

Pemrosesan _query_ yang efisien merupakan fungsi inti sistem manajemen basis data \[1\]. Pada _database management system_ (DBMS) relasional, _query optimizer_ memilih _execution plan_ untuk _query_ SQL yang bersifat deklaratif berdasarkan _plan enumeration_, _cost model_, dan statistik data, sehingga kualitas _plan_ bergantung pada kualitas estimasi yang digunakan \[2\]. Oleh karena itu, pengaruh perubahan bentuk _query_ atau indeks yang tersedia terhadap _execution plan_ dan _execution time_ tidak dapat diasumsikan dan perlu diamati melalui pengukuran \[2\], \[3\].

Dua mekanisme yang dapat dikendalikan pengelola basis data adalah _query rewriting_ dan _indexing_. _Query rewriting_ mengubah representasi _query_ menjadi bentuk lain yang mempertahankan hasil yang disyaratkan, dan masih menjadi bidang penelitian aktif dengan manfaat pada sebagian, bukan seluruh, _query_ \[4\]. _Indexing_ memengaruhi metode akses data yang tersedia bagi _optimizer_, dan studi pada PostgreSQL melaporkan bahwa efektivitasnya berbeda menurut karakteristik _query_ dan skala data \[3\] serta jenis operasi \[5\].

Salah satu bentuk _query_ yang berkaitan erat dengan _rewriting_ adalah _correlated subquery_, yaitu _subquery_ yang merujuk nilai dari _query_ luar sehingga evaluasinya bergantung pada baris _query_ luar. Bila korelasi dipertahankan melalui _dependent join_, biaya eksekusi dapat meningkat tajam, sehingga _optimizer_ berupaya melakukan _unnesting_ atau _decorrelation_ \[6\]. Transformasi ini umumnya mengubah eksekusi tuple-at-a-time menjadi eksekusi yang lebih bersifat set-oriented \[7\]. Namun, bukti yang ada dilaporkan pada sistem, workload, dan skala yang berbeda dari PostgreSQL, sehingga hasilnya tidak dapat dipindahkan begitu saja \[6\], \[7\].

Bukti yang ada berasal dari konteks yang berbeda. Neumann melaporkan bahwa sebuah _query_ bersarang pada skema dan data TPC-H pada _scale factor_ 1 (SF1) memerlukan lebih dari 25 menit pada PostgreSQL 16 dan 1,3 detik setelah di-_unnest_, tetapi algoritmanya diimplementasikan pada sistem Umbra dan contoh pada PostgreSQL hanya satu _query_ buatan, bukan _query_ standar TPC-H \[6\]. Bruno et al. mengevaluasi _decorrelation_ pada Microsoft Fabric Data Warehouse dengan beban kerja berbasis TPC-DS \[7\]. Studi _indexing_ pada PostgreSQL memvariasikan indeks atau konfigurasinya, tetapi memperlakukan bentuk _query_ sebagai masukan tetap \[3\], \[5\]. Perbedaan DBMS, _workload_, dan skala tersebut menunjukkan bahwa hasil suatu teknik tidak dapat dipindahkan begitu saja ke PostgreSQL.

Telaah literatur (Subbab 2.2.3) menunjukkan tiga kesenjangan. Pertama, _rewriting_ dan _indexing_ pada umumnya diteliti secara terpisah, sehingga bukti interaksi keduanya pada _query_ yang sama di PostgreSQL masih terbatas. Kedua, belum ditemukan perbandingan terkontrol bentuk asli dan bentuk hasil _rewriting_ pada TPC-H Q2, Q17, dan Q20 di PostgreSQL 18.6 dengan variasi SF1 dan SF10. Ketiga, perubahan _execution time_ pada kombinasi tersebut belum dijelaskan melalui _execution plan_, _planning time_, dan _buffer statistics_. Pernyataan ini dibatasi pada literatur yang ditelaah dan tidak mengklaim bahwa tidak ada studi serupa.

Penelitian ini karenanya menguji pengaruh _rewriting_, _indexing_, dan interaksinya. Interaksi diuji secara eksplisit karena eksekusi _tuple-at-a-time_ pada _correlated subquery_ umumnya lambat kecuali tersedia strategi indeks yang mendukungnya \[7\], sehingga manfaat _rewriting_ dapat bergantung pada indeks, dan nilai suatu indeks dapat bergantung pada bentuk _query_. Setiap _query_ dijalankan dalam bentuk asli (O) dan bentuk hasil _rewriting_ (R) pada tiga level _indexing_ (I0, I1, I2) dan dua skala (SF1 dan SF10). Alasan pemilihan PostgreSQL 18.6 dan TPC-H diuraikan pada Subbab 2.3. Keluaran penelitian berupa informasi empiris pendukung keputusan optimasi dan pengelolaan basis data PostgreSQL, bukan kerangka keputusan formal.

# 1.2 Rumusan Masalah

Permasalahan utama penelitian ini adalah belum tersedianya bukti empiris terkontrol mengenai bagaimana perubahan bentuk _correlated subquery_ menjadi JOIN dan penerapan strategi _indexing_, baik secara terpisah maupun bersama-sama, memengaruhi performa _query_ PostgreSQL pada _query_ dan skala data yang berbeda. Tanpa bukti tersebut, keputusan optimasi, yaitu apakah _query_ ditulis ulang, indeks ditambahkan, atau keduanya, cenderung diambil berdasarkan asumsi, padahal manfaat transformasi _query_ dan indeks bergantung pada karakteristik _query_, data, dan sistem. Berdasarkan permasalahan tersebut, rumusan masalah penelitian ini adalah:

1. Bagaimana pengaruh SQL _query rewriting_ dari _correlated subquery_ menjadi JOIN terhadap _execution time query_ PostgreSQL 18.6 pada TPC-H Query 2, Query 17, dan Query 20 pada berbagai strategi _indexing_ dan pada skala _dataset_ SF1 dan SF10?
2. Bagaimana pengaruh strategi _indexing_ terhadap _execution time_ _query_ PostgreSQL 18.6 pada _query_ dan skala _dataset_ tersebut, serta bagaimana interaksinya dengan SQL _query rewriting_?
3. Pada kondisi apa (kombinasi _query_, level indeks, dan skala data) penerapan SQL _query rewriting_ dan strategi _indexing_, baik secara terpisah maupun bersama, mengubah _execution time_ secara melampaui variasi pengukuran, baik sebagai perbaikan maupun penurunan, dibandingkan _baseline_ (bentuk asli, O, pada level indeks hanya _primary key_, I0)?
4. Berapa biaya ruang penyimpanan dan waktu pembuatan indeks pada level I1 dan I2 di kedua skala, dan bagaimana biaya tersebut dibaca berdampingan dengan perubahan _execution time_ pada RM3?

# 1.3 Tujuan

Tujuan penelitian ini adalah:

1. Mengevaluasi pengaruh SQL _query rewriting_ dari _correlated subquery_ menjadi JOIN terhadap _execution time_ _query_ PostgreSQL 18.6 pada TPC-H Query 2, Query 17, dan Query 20 pada berbagai strategi _indexing_ dan skala _dataset_ SF1 dan SF10, yang dinyatakan sebagai rasio _execution time_ bentuk O terhadap bentuk R pada setiap kondisi.
2. Menganalisis pengaruh strategi _indexing_ terhadap _execution time_ pada _query_ dan skala _dataset_ yang sama serta interaksinya dengan SQL _query rewriting_, dengan _planning time_, _execution plan_, dan _buffer statistics_ sebagai indikator pendukung. Pengaruh _indexing_ dinyatakan sebagai rasio _execution time_ terhadap level I0, dan interaksi dinyatakan sebagai perbedaan efek _rewriting_ antarlevel indeks (kontras interaksi).
3. Mengidentifikasi kondisi (kombinasi _query_, level indeks, dan skala data) ketika SQL _query rewriting_ dan strategi _indexing_, secara terpisah maupun bersama, mengubah _execution time_ melampaui variasi pengukuran dibandingkan _baseline_ (bentuk O dengan I0), baik sebagai perbaikan maupun penurunan.
4. Menentukan biaya ruang penyimpanan dan waktu pembuatan indeks pada level I1 dan I2 di kedua skala, serta menyandingkannya dengan perubahan _execution time_ pada Tujuan 3 sebagai informasi pendukung pengambilan keputusan optimasi dan pengelolaan basis data PostgreSQL pada konfigurasi yang diuji. Ukuran indeks diukur dari katalog PostgreSQL dan waktu pembuatan indeks dicatat dari durasi pembuatannya di sisi klien.

# 1.4 Manfaat

Penelitian ini diharapkan memberikan manfaat sebagai berikut:

1. Bagi pengembangan ilmu pengetahuan, penelitian ini memberikan bukti empiris terkontrol mengenai pengaruh SQL _query rewriting_, strategi _indexing_, dan interaksinya terhadap performa _query_ PostgreSQL 18.6, beserta penjelasannya melalui _execution plan_, _planning time_, dan _buffer statistics_.
2. Bagi praktisi dan pengembang sistem basis data, hasil penelitian memberikan informasi mengenai kondisi ketika _rewriting_ dan _indexing_ mengubah _execution time_ melampaui variasi pengukuran, baik sebagai perbaikan maupun penurunan, beserta biaya ruang penyimpanan dan waktu pembuatan indeks yang menyertainya, pada konfigurasi yang diuji, sebagai bahan pertimbangan dan bukan rekomendasi yang berlaku umum.
3. Bagi penelitian selanjutnya, rancangan eksperimen dan hasil evaluasi dapat menjadi dasar untuk penelitian dengan _query_, DBMS, strategi _indexing_, atau skala _dataset_ yang berbeda. Skrip, DDL, pasangan SQL O dan R, data mentah beserta _hash_, dan log penyimpangan disimpan pada repositori penelitian dengan _tag_ Git per gerbang (Subbab 3.4.6), sehingga prosedur dan tabel hasil dapat direplikasi.

# 1.5 Ruang Lingkup

Ruang lingkup penelitian ini dibatasi pada evaluasi performa _query_ pada PostgreSQL 18.6 menggunakan skema dan _query_ acuan TPC-H dengan _dataset_ pada _scale factor_ SF1 dan SF10. _Query_ yang dievaluasi adalah TPC-H Query 2, Query 17, dan Query 20 karena memiliki karakteristik _correlated subquery_ yang relevan untuk evaluasi transformasi _decorrelation_, dan digunakan sebagai bagian dari beban kerja turunan TPC-H sesuai kebutuhan penelitian. Penelitian membandingkan bentuk SQL asli dengan bentuk hasil _query rewriting_ yang menulis ulang _correlated subquery_ menjadi JOIN dengan _derived table_ teragregasi pada atribut korelasi, dirancang mempertahankan semantik, dan dinyatakan sah hanya bila hasilnya terbukti ekuivalen dengan bentuk asli (Subbab 3.6.3). Penelitian juga mengevaluasi pengaruh strategi _indexing_ dan interaksinya dengan _query rewriting_. Kolom indeks ditetapkan a priori berdasarkan atribut korelasi, filter, dan _foreign key_ pada _query_ serta kajian literatur, dan dikunci sebelum pilot (Subbab 3.5.3). Performa dievaluasi terutama berdasarkan _execution time_, sedangkan _execution plan_, _planning time_, dan _buffer statistics_ digunakan sebagai indikator pendukung.

Bentuk asli (O) adalah teks _query_ spesifikasi TPC-H dengan parameter validasi bawaan, tanpa perubahan struktur. Strategi _indexing_ dioperasionalkan dalam tiga level kumulatif B-tree di tingkat basis data: I0 berisi indeks _primary key_ saja; I1 adalah I0 ditambah indeks kolom tunggal pada kolom _foreign key_ dan kolom korelasi; I2 adalah I1 ditambah indeks komposit atau _covering_ yang ditargetkan pada pola _subquery_ (Subbab 2.5.1 dan 3.5.3). Setiap _query_ dijalankan dalam bentuk O dan R pada ketiga level dan kedua skala, sehingga terdapat 36 kondisi dengan O pada I0 sebagai _baseline_. Protokol pengukuran dan kriteria perubahan dijabarkan pada Subbab 3.6 dan 3.7. Ini kriteria praktis, bukan uji signifikansi statistik.

Penelitian dilakukan dalam lingkungan eksperimen yang dikendalikan. Hasil dilaporkan sebagai beban kerja turunan TPC-H, bukan hasil TPC-H resmi, karena bentuk R dan level I2 melampaui aturan spesifikasi (Subbab 2.3.2). Hasil dibatasi pada konfigurasi PostgreSQL 18.6, _query_, skala _dataset_, strategi indeks, serta lingkungan perangkat keras dan perangkat lunak yang diuji, sehingga tidak dimaksudkan untuk digeneralisasikan secara langsung pada DBMS, _workload_, atau konfigurasi sistem yang berbeda. Penelitian menghasilkan informasi empiris pendukung keputusan optimasi dan pengelolaan basis data PostgreSQL, tanpa merumuskan kerangka keputusan formal.

# BAB II

KAJIAN LITERATUR

# 2.1 State of the Art

Penelitian mengenai optimasi _query_ basis data berkembang dari pendekatan yang berfokus pada pemilihan _execution plan_ menuju kajian yang juga mempertimbangkan ketepatan estimasi biaya, transformasi struktur SQL, strategi akses data, serta karakteristik beban kerja. Meskipun sistem manajemen basis data relasional telah memiliki _query optimizer_ untuk memilih _execution plan_, rencana yang dipilih tidak selalu menghasilkan kinerja terbaik. Salah satu penyebabnya adalah ketidakakuratan estimasi kardinalitas, yaitu perkiraan jumlah baris yang dihasilkan oleh suatu operasi dalam _execution plan_ \[2\], \[8\]. Perkembangan penelitian juga menunjukkan bahwa kinerja _query_ tidak hanya dipengaruhi oleh kemampuan _optimizer_, tetapi dapat dipengaruhi oleh bentuk _query_ yang diberikan serta indeks yang tersedia bagi sistem \[3\], \[5\], \[7\].

Dalam konteks tersebut, perkembangan penelitian yang relevan dengan penelitian ini dibahas melalui empat tema, yaitu optimasi _query_ dan pemilihan _execution plan_, SQL _query_ _rewriting_ dan _query decorrelation_, strategi _indexing_ dan akses data, serta evaluasi eksperimental kinerja _query_. Pembahasan difokuskan pada pendekatan yang telah diteliti, temuan utamanya, dan relevansinya terhadap evaluasi eksperimental pada PostgreSQL.

# 2.1.1 Penelitian tentang Optimasi Query dan Pemilihan Execution Plan

_Query optimizer_ merupakan komponen DBMS yang menentukan strategi eksekusi untuk menjalankan _query_ SQL. Strategi tersebut dapat melibatkan pemilihan metode pemindaian tabel, urutan penggabungan tabel, dan algoritma _join_. PostgreSQL menyediakan perintah EXPLAIN untuk menampilkan _execution plan_ yang dipilih oleh _planner_, termasuk perkiraan biaya dan metode akses data yang digunakan \[9\].

Salah satu penelitian penting dalam evaluasi kualitas _optimizer_ dilakukan oleh Leis et al. yang memperkenalkan Join Order Benchmark (JOB) untuk menguji kualitas _optimizer_ menggunakan _query_ dengan banyak operasi _join_. Hasilnya menunjukkan bahwa kesalahan estimasi kardinalitas dapat menjadi penyebab utama pemilihan _execution plan_ yang buruk. Dengan demikian, pemilihan _execution plan_ tidak hanya bergantung pada kemampuan sistem mengevaluasi berbagai alternatif, tetapi juga pada kualitas estimasi yang digunakan selama proses optimasi \[2\].

Satu dekade kemudian, Leis et al. menulis tinjauan retrospektif atas penelitian tersebut dalam _Still Asking: How Good Are Query Optimizers, Really_?. Kajian ini menunjukkan bahwa persoalan estimasi kardinalitas masih relevan meskipun penelitian optimasi _query_ telah berkembang, termasuk melalui pendekatan _learned_ dan berbasis kecerdasan buatan. Temuan tersebut menegaskan bahwa peningkatan kemampuan _optimizer_ merupakan persoalan yang berkelanjutan dan bahwa kualitas _execution plan_ tetap perlu dinilai melalui pengujian empiris \[8\].

Pendekatan lain ditunjukkan oleh Woltmann et al. melalui FASTgres, yaitu pendekatan berbasis pembelajaran mesin untuk memprediksi kombinasi _optimizer hints_ yang sesuai dengan konteks _query_. Penelitian tersebut mengevaluasi pendekatannya pada beberapa _benchmark_ dan dua versi PostgreSQL. Hasil evaluasi menunjukkan bahwa pengarahan _optimizer_ melalui _hints_ dapat mengurangi _execution time_ _benchmark_ secara nyata dalam konfigurasi yang diuji, dengan penurunan hingga faktor 3,25 kali pada evaluasi _end-to-end_ mereka \[10\]. Namun, FASTgres tidak melakukan transformasi struktur SQL sebagai fokus utamanya. Oleh karena itu, penelitian ini lebih tepat ditempatkan sebagai bukti bahwa _execution plan_ yang dipilih _optimizer_ dapat dipengaruhi oleh strategi optimasi tambahan, bukan sebagai bukti langsung efektivitas _query rewriting_.

# 2.1.2 Penelitian tentang SQL Query Rewriting dan Query Decorrelation

SQL _query rewriting_ merupakan pendekatan optimasi yang mengubah representasi atau struktur _query_ dengan tetap mempertahankan hasil yang disyaratkan secara semantik. Tujuannya adalah memperoleh bentuk _query_ yang memberi peluang bagi DBMS untuk menghasilkan _execution plan_ yang lebih efisien. Namun, perubahan sintaks SQL tidak secara otomatis menjamin penurunan _execution time_ karena manfaat _rewriting_ manual bergantung pada kemampuan _optimizer_, karena _optimizer_ yang matang dapat menghasilkan _plan_ sama untuk bentuk yang berbeda \[11\].

Salah satu fokus penelitian _query rewriting_ adalah penanganan _correlated subquery_. _Subquery_ berkorelasi merujuk pada nilai atau kolom dari _query_ luar sehingga evaluasinya memiliki ketergantungan terhadap baris pada tingkat luar. Dalam strategi eksekusi tertentu, kondisi tersebut dapat menyebabkan operasi pada bagian dalam dijalankan berulang kali untuk baris-baris dari _query_ luar. Bruno et al. menjelaskan bahwa pola eksekusi _tuple-at-a-time_ untuk _subquery_ berkorelasi umumnya dapat menjadi lambat, kecuali ketika tersedia strategi indeks khusus yang mendukung evaluasinya. _Query decorrelation_ menghilangkan ketergantungan tersebut sehingga membuka peluang untuk menggunakan pemrosesan berbasis himpunan (_set-oriented execution_) \[7\].

Penelitian mengenai transformasi _subquery_ telah berkembang dari aturan transformasi tertentu menuju mekanisme _decorrelation_ yang menangani bentuk _query_ yang lebih kompleks. Galindo-Legaria dan Joshi membahas optimasi _subquery_ dan agregasi melalui sejumlah teknik yang saling melengkapi, termasuk penghilangan korelasi dan pemrosesan _outer join_ serta GROUP BY \[11\]. Penelitian tersebut memperlihatkan bahwa transformasi _subquery_ bukan sekadar penggantian sintaks, melainkan bagian dari proses pencarian strategi eksekusi yang lebih beragam.

Neumann kemudian membahas peningkatan proses _unnesting_ untuk _query_ kompleks, termasuk struktur bersarang yang dalam dan konstruksi SQL yang lebih rumit. Penelitian ini mengangkat keterbatasan teknik _decorrelation_ yang telah ada, yang dalam situasi tertentu dapat menghasilkan rencana yang kurang optimal atau kesulitan menangani bentuk _query_ tertentu \[6\]. Sementara itu, Bruno et al. mengembangkan kerangka _decorrelation_ untuk Microsoft Fabric Data Warehouse dan mengevaluasinya menggunakan _benchmark_ analitis berbasis TPC-DS \[7\]. Kedua penelitian ini memperlihatkan pentingnya kemampuan transformasi menangani beragam struktur _query_, tetapi hasil implementasi pada sistem lain tidak dapat langsung dianggap berlaku dengan besaran yang sama pada PostgreSQL.

Arah lain terlihat pada penelitian Dharwada et al. melalui LITHE, sebuah pendekatan _query rewriting_ yang memanfaatkan _large language models_ (LLM). Penelitian ini menggabungkan strategi _prompting_, aturan yang mempertimbangkan konteks basis data, serta pemeriksaan statistik dan logika untuk mengurangi kesalahan transformasi. Pada evaluasi yang dilaporkan, LITHE menghasilkan _rewrite_ dengan estimasi biaya lebih baik pada 46 dari 88 _query_ TPC-DS yang tergolong lambat, dengan 26 di antaranya melampaui ambang 1,5 kali menurut estimasi biaya _optimizer_. Rata-rata geometrik _speedup_ waktu eksekusi mencapai 13,2 kali pada PostgreSQL 16 \[4\]. Temuan tersebut menunjukkan potensi pendekatan _rewriting_ untuk meningkatkan kinerja, tetapi juga memperlihatkan bahwa keberhasilannya tidak dapat diasumsikan untuk seluruh _query_. Selain itu, pendekatan berbasis LLM berbeda dari eksperimen penelitian ini yang berfokus pada transformasi SQL yang dirancang dan diuji secara eksplisit.

# 2.1.3 Penelitian tentang Indexing dan Strategi Akses Data

Indeks merupakan struktur tambahan yang membantu DBMS menemukan baris yang memenuhi kondisi _query_ tanpa harus selalu memindai seluruh tabel. Meskipun demikian, indeks juga membutuhkan ruang penyimpanan dan menambah pekerjaan pemeliharaan ketika data berubah. Oleh karena itu, manfaat indeks perlu dinilai berdasarkan pola _query_, karakteristik data, dan biaya yang menyertainya, bukan semata-mata berdasarkan keberadaan indeks \[12\].

Dokumentasi PostgreSQL menjelaskan beberapa strategi indeks, termasuk B-tree, Hash, GiST, SP-GiST, GIN, dan BRIN. Setiap jenis memiliki karakteristik serta kondisi penggunaan yang berbeda \[12\]. Untuk indeks multikolom, efektivitasnya juga dipengaruhi oleh susunan kolom. Sebagai contoh, indeks B-tree multikolom umumnya paling efektif ketika kondisi _query_ membatasi kolom-kolom yang berada di bagian paling kiri indeks \[13\]. Artinya, indeks yang secara struktural sesuai dengan satu pola _query_ belum tentu sama efektifnya untuk pola _query_ lain.

PostgreSQL juga dapat menggabungkan beberapa indeks melalui pemindaian berbasis _bitmap_. Strategi tersebut memungkinkan kondisi tertentu dipenuhi dengan mengombinasikan hasil dari indeks yang berbeda, tetapi tidak selalu lebih efisien dibandingkan penggunaan satu indeks yang sesuai atau pemindaian tabel secara langsung \[14\]. Selain itu, _index-only scan_ dapat mengurangi kebutuhan akses ke tabel apabila semua kolom yang diperlukan tersedia dalam indeks dan kondisi visibilitas baris mendukung pemanfaatannya. Namun, kemungkinan menggunakan strategi tersebut tidak selalu berarti strategi itu akan memberikan keuntungan kinerja pada setiap eksekusi \[15\].

Penelitian Schlosser et al. memperluas pembahasan indeks dari manfaat indeks tunggal ke persoalan pemilihan konfigurasi indeks untuk beragam skenario _workload_. Penelitian tersebut mempertimbangkan bahwa keuntungan suatu indeks dipengaruhi oleh indeks lain yang dipasang, kebutuhan memori, perubahan komposisi beban kerja, dan biaya konfigurasi ulang. Evaluasinya mencakup _workload_ sintetis serta _benchmark_ TPC-H dan TPC-DS \[16\]. Pendekatan ini memperkuat pandangan bahwa pemilihan indeks merupakan persoalan optimasi yang bergantung pada konteks, bukan sekadar mencari indeks yang paling cepat pada satu _query_.

Penelitian Ramdhani dan Widodo secara khusus membandingkan indeks B-tree dan Hash pada PostgreSQL dengan menggunakan _dataset benchmark_ TPC-H pada beberapa _scale factor_, yaitu SF0.1, SF1, dan SF10. Penelitian tersebut mengevaluasi kinerja _query_ serta pengaruh indeks terhadap keputusan _query planner_ \[3\]. Penelitian tersebut memakai PostgreSQL 16.13 dan tiga jenis _query_ (_exact-match_, _range_, dan _join_) dengan lima kali pengulangan per skenario. Hasilnya menunjukkan bahwa indeks menurunkan _execution time_ pada ketiganya, bahwa _hash_ unggul pada _query_ berbasis kesamaan, dan bahwa B-tree unggul pada _query range \[3\]_. Bentuk _query_ tidak divariasikan dan versi PostgreSQL berbeda dari 18.6, sehingga penelitian ini dipakai sebagai bukti relevansi eksperimen indeks pada PostgreSQL, bukan sebagai dasar generalisasi.

Hamadou et al. juga melaporkan eksperimen perbandingan indeks sederhana, komposit, dan teks pada PostgreSQL menggunakan _dataset_ sintetis berisi 500.000 catatan. Pengujian mencakup operasi pengambilan data, pembaruan, dan penghapusan, dengan _execution time_ dan beberapa ukuran sumber daya sebagai metrik evaluasi \[5\]. Penelitian ini memperluas cakupan evaluasi indeks ke lebih dari satu jenis operasi. Namun, karakteristik _dataset_ sintetis, jenis _query_, konfigurasi perangkat keras, serta prosedur eksperimen perlu dipertimbangkan sebelum hasilnya dibandingkan atau digeneralisasikan ke _workload_ analitis seperti TPC-H.

# 2.1.4 Penelitian tentang Evaluasi Performa dan Eksperimen Optimasi Query

Evaluasi kinerja _query_ membutuhkan metode pengujian yang memungkinkan hasil dari beberapa konfigurasi dibandingkan secara terukur. Dalam penelitian basis data, _benchmark_ digunakan untuk menyediakan struktur data dan pola _query_ yang relatif terstandar sehingga pendekatan optimasi dapat diuji pada beban kerja yang telah ditentukan. Tiga benchmark yang banyak digunakan dalam penelitian analitis adalah Join Order Benchmark (JOB), TPC-H, dan TPC-DS, meskipun tujuan dan karakteristik masing-masing berbeda \[2\], \[7\], \[16\], \[17\].

JOB digunakan oleh Leis et al. untuk mengevaluasi kualitas pemilihan _execution plan_ pada _query_ dengan banyak operasi join \[2\]. _Benchmark_ tersebut membantu menguji kemampuan _optimizer_ dalam menghadapi kompleksitas estimasi dan pemilihan urutan _join_. Sementara itu, penelitian Schlosser et al. menggunakan TPC-H dan TPC-DS sebagai bagian dari evaluasi pemilihan indeks pada berbagai skenario _workload_ \[16\]. Penggunaan _benchmark_ dalam kedua penelitian tersebut memperlihatkan bahwa pengujian optimasi perlu mempertimbangkan karakteristik beban kerja dan tidak cukup hanya menggunakan satu _query_ sederhana.

TPC-H merupakan _benchmark_ untuk mengevaluasi kinerja sistem dalam menjalankan _query_ analitis dan mendukung pengambilan keputusan. Spesifikasi resmi TPC mencantumkan TPC-H versi 3.0.1 sebagai versi spesifikasi yang tersedia \[17\]. Penggunaan _scale factor_ memungkinkan ukuran _dataset_ dibedakan untuk mempelajari bagaimana perubahan volume data berkaitan dengan kinerja _query_. Akan tetapi, hasil pengujian pada satu _scale factor_ tidak otomatis dapat digeneralisasikan ke ukuran _dataset_ yang lain, sehingga pengujian pada lebih dari satu skala dapat memberikan gambaran yang lebih lengkap mengenai perilaku sistem.

Penelitian mengenai indeks juga menunjukkan pentingnya mengevaluasi lebih dari satu aspek kinerja. Hamadou et al., misalnya, mengukur _execution time_ dan sejumlah indikator sumber daya saat menguji strategi indeks pada operasi pengambilan, pembaruan, dan penghapusan data \[5\]. Schlosser et al. menekankan bahwa pemilihan indeks juga perlu mempertimbangkan konsumsi memori dan perilaku indeks dalam beragam skenario _workload_ \[16\]. Temuan tersebut menunjukkan bahwa pemilihan metrik harus disesuaikan dengan tujuan penelitian. Untuk eksperimen yang fokus pada kinerja _query_ analitis, _execution time_ dapat menjadi metrik utama, sedangkan informasi _execution plan_ dan penggunaan _buffer statistics_ dapat membantu menjelaskan hasil yang diperoleh.

Perbandingan eksperimental juga memerlukan pengendalian kondisi pengujian. Perbedaan hasil dapat dipengaruhi oleh ukuran _dataset_, konfigurasi indeks, bentuk _query_, keadaan _cache_, statistik tabel, dan kondisi sistem ketika pengujian dilakukan. Oleh sebab itu, perbandingan yang valid perlu menjaga faktor-faktor yang tidak sedang diuji tetap konsisten sejauh memungkinkan. Dokumentasi PostgreSQL juga mengingatkan bahwa EXPLAIN ANALYZE memiliki _overhead_ pengukuran, sehingga hasil waktunya perlu ditafsirkan dengan mempertimbangkan metode pengukuran yang digunakan \[9\].

# 2.2 Sintesis Kritis dan Kesenjangan Penelitian

Penelitian yang telah ditinjau sebelumnya dibandingkan menggunakan lima dimensi: faktor yang dimanipulasi, DBMS atau sistem yang digunakan, _benchmark_ dan skala data, bentuk pelaporan hasil, serta batas generalisasi. Pembandingan ini dipakai untuk menentukan apa yang sudah dapat dipertanggungjawabkan oleh literatur dan apa yang masih terbuka bagi penelitian ini.

# 2.2.1 Perbandingan Temuan dan Metode Penelitian Terdahulu

Hasil perbandingan penelitian terdahulu pada kelima dimensi tersebut disajikan pada Tabel 2.1.

Tabel 2.1 Perbandingan Penelitian Terdahulu

| **Sumber**              | **Objek dan metode rewriting / indeks**                        | **DBMS**                                     | **Benchmark dan skala**                      | **Metrik dan pelaporan**                                                                                  | **Keterbatasan terhadap penelitian ini**                                                |
| ----------------------- | -------------------------------------------------------------- | -------------------------------------------- | -------------------------------------------- | --------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| Neumann \[6\]           | Algoritma unnesting di optimizer; indeks bukan faktor          | Umbra; PostgreSQL 16 untuk satu query contoh | TPC-H SF1 (contoh buatan)                    | Waktu eksekusi (>25 menit vs 1,3 detik pada contoh)                                                       | Mekanisme di dalam engine; contoh PostgreSQL bukan query standar                        |
| Bruno et al. \[7\]      | Decorrelation terintegrasi di optimizer                        | Fabric DW                                    | TPC-DS                                       | _Query latency, compilation time_                                                                         | DBMS dan workload berbeda                                                               |
| Dharwada et al. \[4\]   | Rewriting oleh LLM                                             | PostgreSQL                                   | TPC-DS                                       | 46 dari 88 _query_ lambat membaik pada estimasi biaya; 26 melampaui 1,5x; _speedup_ waktu geometrik 13,2x | Keputusan oleh model; keberhasilan tidak seragam                                        |
| Li et al. \[18\]        | LLM merekomendasikan aturan rewrite                            | Tidak disebutkan secara eksplisit            | TPC-H, IMDB, DSB                             | _Query execution time, rewrite latency_                                                                   | Ekuivalensi dijamin aturan, bukan diverifikasi manual                                   |
| Ramdhani & Widodo \[3\] | Jenis indeks B-tree vs Hash; bentuk query tetap                | PostgreSQL                                   | TPC-H SF0.1, SF1, SF10                       | Kinerja query, keputusan planner                                                                          | _Query_ khusus (_exact-match_, _range_, _join_), PostgreSQL 16.13; bentuk _query_ tetap |
| Hamadou et al. \[5\]    | Indeks sederhana, komposit, teks                               | PostgreSQL                                   | Sintetis 500.000 catatan                     | Waktu eksekusi, ukuran sumber daya                                                                        | Dataset sintetis; baca, ubah, hapus                                                     |
| Schlosser et al. \[16\] | Pemilihan konfigurasi indeks                                   | PostgreSQL                                   | Sintetis, TPC-H, TPC-DS                      | Memori, biaya konfigurasi ulang                                                                           | Bentuk SQL tetap                                                                        |
| Zhou et al. \[19\]      | 17 index advisor                                               | Beberapa sistem                              | 11 dataset                                   | Durasi, _query latency_, biaya _workload_                                                                 | Workload tetap; bentuk SQL tetap                                                        |
| Agrawal et al. \[20\]   | Indeks dan bentuk query (3 formulasi) pada eksperimen terpisah | PostgreSQL 13.20, MySQL, MariaDB, DuckDB     | TPC-H dan skema sintetis (10⁵ dan 10⁷ baris) | Waktu performa                                                                                            | Preprint; bukan Q2/Q17/Q20; snapshot                                                    |

Secara lintas dimensi, studi _rewriting_ menguji mekanisme (di dalam _engine_ atau oleh model), sedangkan studi indeks menguji jenis atau konfigurasi, dan keduanya memperlakukan faktor lain sebagai tetap \[3\], \[5\], \[16\], \[19\]. Pada PostgreSQL, bukti berasal dari \[3\], \[5\], \[20\] dan satu contoh \[6\], pada versi yang berbeda dari 18.6. _Benchmark_ TPC-H dipakai oleh \[3\], \[16\], \[18\], \[20\], tetapi pada sumber yang ditelaah tidak ditemukan yang membandingkan pasangan O dan R untuk Q2, Q17, dan Q20 dengan indeks sebagai faktor. Metrik utama bervariasi dan tidak ada yang menjelaskan perubahan waktu melalui _plan_ dan _buffer statistics_ pada kombinasi tersebut.

# 2.2.2 Keterbatasan yang Didukung Sumber

Berdasarkan perbandingan di atas, terdapat empat keterbatasan yang didukung sumber.

1. Lingkungan evaluasi yang beragam

Bukti _rewriting_ dan _decorrelation_ berasal dari lingkungan dan _workload_ yang berbeda, seperti Fabric Data Warehouse dengan TPC-DS dan TPC-DS pada pendekatan LLM \[4\], \[7\]. Hasilnya tidak dapat dipindahkan begitu saja ke PostgreSQL \[6\], \[7\].

2. Indexing diteliti dengan bentuk query tetap

Studi indeks pada \[3\], \[5\], \[16\], dan \[19\] memvariasikan indeks atau konfigurasinya tanpa memperlakukan bentuk SQL sebagai faktor. Studi \[5\] juga memakai data sintetis, sehingga hasilnya perlu ditafsirkan hati-hati untuk _workload_ analitis seperti TPC-H.

3. Bukti pembanding terdekat bersifat terbatas

Studi \[20\] adalah _preprint_, memakai PostgreSQL 13.20, dan menguji _correlated_ _subquery_ pada skema sintetis, bukan pada _query_ TPC-H. Pengujian indeks dan pengujian bentuk _query_ dilaporkan pada bagian terpisah, dan penulisnya menyebut hasilnya sebagai _snapshot_ pada versi, data, dan perangkat keras tertentu \[20\].

4. Keterkaitan dengan execution plan belum menjadi sorotan.

Pada sumber yang ditelaah, penulis tidak menemukan analisis yang menghubungkan perubahan execution time dengan perubahan _execution_ plan dan aktivitas _buffer_ pada kombinasi _rewriting_ dan _indexing_. Dokumentasi PostgreSQL menyediakan EXPLAIN ANALYZE dengan opsi BUFFERS untuk analisis seperti itu \[9\].

# 2.2.3 Celah Penelitian dan Dasar Penelitian

Dari sintesis tersebut diidentifikasi tiga celah yang dibatasi pada sumber yang ditelaah:

1. Celah 1 (faktor kombinasi)

_Rewriting_ dan _indexing_ diteliti secara terpisah \[3\], \[4\], \[5\], \[6\], \[7\], \[16\], \[18\], \[19\], atau pada eksperimen yang tidak dirancang sebagai interaksi \[20\]. Bukti empiris tentang interaksi keduanya pada _query_ yang sama, pada PostgreSQL dan pada tingkat penulisan SQL, masih terbatas. Celah ini mendasari RM1 dan RM2.

2. Celah 2 (kondisi PostgreSQL, TPC-H, dan skala)

Pada sumber yang ditelaah belum ditemukan perbandingan terkontrol bentuk asli dan bentuk hasil _rewriting_ untuk TPC-H Q2, Q17, dan Q20 pada PostgreSQL 18.6 dengan variasi skala SF1 dan SF10. Celah ini mendasari RM1.

3. Celah 3 (penjelasan mekanisme)

Perubahan _execution time_ belum dijelaskan melalui _execution plan_, _planning_ _time_, dan _buffer_ pada kombinasi tersebut pada PostgreSQL. Celah ini mendasari seluruh rumusan masalah melalui indikator pendukung yang menjelaskan perubahan _execution time_, dan secara khusus mendukung RM3.

Pernyataan celah ini dibatasi pada literatur yang ditelaah dan tidak mengklaim bahwa tidak ada studi lain. Penelitian ini tidak menawarkan teknik _rewriting_ atau _indexing_ baru. Kontribusinya berupa bukti empiris terkontrol, dan kolom indeks eksperimen ditetapkan a priori pada Bab III. Penelusuran lanjutan pada Subbab 2.6 tidak mengubah ketiga celah tersebut.

# 2.3 Tinjauan Objek, Konteks, dan Arsitektur Penelitian

Subbab ini menguraikan objek penelitian dan konteks teknis tempat eksperimen dilakukan, yaitu PostgreSQL 18.6, _benchmark_ TPC-H, tiga _query_ yang dipilih, dan dua skala _dataset_. Uraiannya bersifat deskriptif. Prosedur, parameter, dan konfigurasi eksperimen dijabarkan pada Bab III.

# 2.3.1 PostgreSQL 18.6

PostgreSQL 18 dirilis pada 25 September 2025 \[21\]. Penelitian ini memakai versi perawatan 18.6 yang dirilis pada 13 Agustus 2026 \[22\]. Satu versi minor dipatok dan tidak diperbarui selama eksperimen karena catatan rilis perawatan memuat perbaikan yang menyentuh _planner_ dan eksekusi _join_, antara lain pemeriksaan _nullability_ pada ekspresi IN berisi _array_ dan masalah kinerja _hash join_ pada banyak kunci dengan nilai NULL \[22\], sehingga perilaku _plan_ dapat berbeda antarversi minor. Studi pembanding juga memakai versi lain, misalnya PostgreSQL 13.20 pada penelitian Agrawal et al. \[20\].

Tiga aspek PostgreSQL yang relevan dengan penelitian ini sebagai berikut.

1. Perencanaan Query

_Planner_ membangkitkan rencana pemindaian untuk setiap relasi, dengan rencana yang mungkin ditentukan oleh indeks yang tersedia. _Planner_ kemudian mempertimbangkan strategi dan urutan _join_ serta memilih rencana yang diperkirakan paling cepat \[23\]. Dalam rumusan ini, indeks dan susunan _query_ sama-sama memengaruhi ruang pilihan _planner_. Hubungan itu dikembangkan pada Subbab 2.4.

2. Penanganan Subquery

Pada kode sumber _planner_, _subquery_ dalam ekspresi diubah menjadi SubPlan atau InitPlan. _Subquery_ tanpa parameter dari _query_ luar dapat dihitung sekali sebagai InitPlan, sedangkan yang menerima parameter dari _query_ luar tetap menjadi SubPlan \[24\]. _Subquery_ berbentuk ANY atau EXISTS dapat dinaikkan menjadi _semi-join_ atau _anti-join_ \[25\]. Dokumentasi sistem turunan PostgreSQL menyatakan bahwa subquery skalar berkorelasi dengan agregat tetap berupa SubPlan atau InitPlan pada PostgreSQL asli \[26\]. Sumber \[24\] adalah kode cabang pengembangan utama, bukan cabang 18.6 dan \[25\], \[26\] adalah dokumentasi vendor, bukan dokumentasi resmi PostgreSQL 18.6. Penjelasan ini bersumber dari kode dan dokumentasi, sehingga bentuk plan aktual Q2, Q17, dan Q20 pada versi 18.6 harus dikonfirmasi melalui EXPLAIN pada tahap eksperimen, bukan diasumsikan.

3. Pengamatan Eksekusi

EXPLAIN ANALYZE menjalankan _query_ dan menampilkan informasi aktual, sedangkan opsi BUFFERS menampilkan aktivitas _buffer_ \[9\]. Sejak PostgreSQL 18, EXPLAIN ANALYZE menampilkan jumlah _buffer_ secara otomatis serta jumlah _index_ _lookup_ pada _index scan_ \[21\].

Versi 18 juga membawa _subsistem asynchronous_ I/O dan _skip_ _scan_ pada indeks B-tree multikolom, yang mempercepat _query_ yang tidak memiliki kondisi "=" pada kolom awal indeks \[21\]. Panduan susunan kolom indeks multikolom perlu dibaca bersama kemampuan _skip_ _scan_ ini \[13\]. Fitur-fitur tersebut mengikat generalisasi hasil pada versi 18. Apakah fitur itu berpengaruh pada Q2, Q17, dan Q20 harus diamati dari plan, tidak diasumsikan.

# 2.3.2 Benchmark TPC-H

TPC-H adalah _benchmark decision support_ yang terdiri atas _query_ bisnis ad hoc dan modifikasi data bersamaan, dirancang untuk memeriksa volume data besar dan _query_ berkompleksitas tinggi \[17\]. Skemanya terdiri atas delapan tabel (PART, SUPPLIER, PARTSUPP, CUSTOMER, ORDERS, LINEITEM, NATION, REGION) dengan relasi _one-to-many_ \[17\]. Versi 3.0.1 (revisi 28 April 2022) tercatat sebagai versi berlaku pada halaman spesifikasi TPC per 5 November 2026 \[17\].

Spesifikasi membuat _constraint primary key_ (PK) dan _foreign key_ (FK) bersifat opsional \[17\]. Penelitian ini mendefinisikan _constraint primary key_ dan _foreign key_ pada skema dasar serta _foreign key_ ditambahkan setelah pemuatan data. Indeks yang terbentuk dari _constraint_ diverifikasi melalui katalog sistem.

Ada dua batas kepatuhan yang memengaruhi status hasil penelitian ini:

1\. Struktur bantu seperti indeks hanya boleh dibuat pada kolom _primary_ _key_, _foreign key_, atau bertipe _date_, dan modifikasi _query_ dibatasi pada modifikasi minor atau varian yang disetujui \[17\].

2\. Penelitian ini menulis ulang _query_ dan dapat memakai indeks di luar kolom-kolom itu, sehingga hasilnya dilaporkan sebagai evaluasi pada beban kerja turunan TPC-H, bukan sebagai hasil TPC-H resmi.

Spesifikasi juga menyatakan bahwa perbandingan hasil antar ukuran basis data dapat menyesatkan dan ekstrapolasi ke lingkungan lain tidak dianjurkan \[17\].

# 2.3.3 Query TPC-H Q2, Q17, dan Q20

Karakteristik ketiga _query_ yang dievaluasi dirangkum pada Tabel 2.2.

Tabel 2.2 Karakteristik Query yang Dievaluasi \[17\]

| **Query** | **Nama pada Spesifikasi**      | **Tabel pada Query Luar**                                  | **Subquery berkorelasi**                                                   | **Atribut Korelasi**      |
| --------- | ------------------------------ | ---------------------------------------------------------- | -------------------------------------------------------------------------- | ------------------------- |
| Q2        | _Minimum Cost Supplier_        | part, supplier, partsupp, nation, region                   | Skalar, min(ps_supplycost) pada partsupp, supplier, nation, region         | p_partkey                 |
| Q17       | _Small Quantity Order Revenue_ | lineitem, part                                             | Skalar, 0,2 × avg(l_quantity) pada lineitem                                | l_partkey = p_partkey     |
| Q20       | _Potential Part Promotion_     | supplier, nation, dengan IN bersarang ke partsupp dan part | Skalar, 0,5 × sum(l_quantity) pada lineitem, rentang l_shipdate satu tahun | ps_partkey dan ps_suppkey |

Ketiga query dipilih secara purposif berdasarkan tiga kriteria teknis: (1) memuat correlated subquery skalar dengan fungsi agregat, bentuk yang dibahas pada literatur decorrelation dan penghilangan korelasi dengan agregasi \[6\], \[7\], \[11\]; (2) mewakili variasi struktur korelasi, yaitu satu atribut dengan agregat min pada gabungan beberapa tabel (Q2), satu atribut dengan agregat avg pada tabel terbesar (Q17), dan dua atribut dengan agregat sum, rentang tanggal, serta IN bersarang (Q20); dan (3) mengakses kombinasi tabel yang berbeda sehingga indeks dapat dirancang pada kolom korelasi, filter, dan foreign key. Q17 dan Q20 menjalankan subquery pada lineitem, tabel terbesar, sehingga relevan untuk mengamati pengaruh skala. TPC-H memuat bentuk berkorelasi lain, misalnya EXISTS pada Q4, yang tidak dipilih karena diduga dapat dinaikkan menjadi semi-join oleh planner \[25\]. Pemilihan ini bersifat kasus uji, bukan sampel acak populasi query, sehingga hasil tidak mewakili seluruh query berkorelasi.

# 2.3.4 Skala Dataset SF1 dan SF10

Kardinalitas tabel TPC-H pada SF1 dan SF10 ditunjukkan pada Tabel 2.3.

Tabel 2.3 Kardinalitas Tabel TPC-H pada SF1 dan SF10 \[17\]

| **Tabel** | **Kardinalitas**             | **SF1**   | **SF10**   |
| --------- | ---------------------------- | --------- | ---------- |
| PART      | SF × 200.000                 | 200.000   | 2.000.000  |
| SUPPLIER  | SF × 10.000                  | 10.000    | 100.000    |
| PARTSUPP  | SF × 800.000                 | 800.000   | 8.000.000  |
| CUSTOMER  | SF × 150.000                 | 150.000   | 1.500.000  |
| ORDERS    | SF × 1.500.000               | 1.500.000 | 15.000.000 |
| LINEITEM  | Mengacu pada TPC-H _Table_ 4 | 6.001.215 | 59.986.052 |
| NATION    | tetap                        | 25        | 25         |
| REGION    | tetap                        | 5         | 5          |

Kardinalitas LINEITEM tidak merupakan kelipatan tepat dari _scale factor_ karena jumlah lineitem dalam setiap pesanan dibangkitkan secara acak dengan rata-rata empat. Oleh karena itu, jumlah baris LINEITEM mengacu pada angka spesifik yang ditetapkan dalam TPC-H klausa 4.2.5.2 \[17\].

Spesifikasi menyebut basis data minimum berisi hampir sepuluh juta baris dengan kapasitas mentah sekitar 1 _gigabyte_ \[17\]. SF10 memperbesar sebagian besar tabel sepuluh kali lipat, kecuali NATION dan REGION. Dua skala dipakai untuk mengamati apakah arah dan besar pengaruh _rewriting_ dan _indexing_ bertahan saat volume data naik. Perbandingan antar-SF dilakukan pada pasangan _query_, bentuk SQL, dan konfigurasi yang sama, bukan sebagai peringkat kinerja, sejalan dengan peringatan spesifikasi \[17\]. Ukuran fisik basis data di PostgreSQL, termasuk indeks, diukur dan dilaporkan prosedurnya di Bab III dan hasilnya di Bab IV.

# 2.3.5 Arsitektur dan Lingkungan Teknis Penelitian

Gambar 2.1 Alur Komponen Penelitian Secara Konseptual

Rincian perangkat keras, sistem operasi, dan parameter server ditetapkan sebagai faktor dan variabel penelitian pada Subbab 3.4. Sementara itu, jumlah pengulangan, penanganan _cache_, kondisi indeks eksperimen, serta metode pengukuran waktu dan prosedur pelaksanaannya dijelaskan pada Bab III.

# 2.4 Landasan Teoretis dan Kerangka Konseptual

# 2.4.1 Pemrosesan dan Optimasi Query sebagai Dasar Pengamatan Kinerja

_Query_ SQL bersifat deklaratif. DBMS menerjemahkannya menjadi _execution plan_ melalui tahapan transformasi dan perencanaan sebelum dieksekusi, dan teknik optimasi dapat dikelompokkan menurut tahapan tersebut \[1\]. Pada PostgreSQL, _planner_ memilih rencana yang diperkirakan paling cepat dari rencana-rencana yang mungkin \[23\]. Keputusan itu bergantung pada estimasi, terutama estimasi kardinalitas, sehingga kualitas estimasi memengaruhi kualitas rencana \[2\], \[8\].

Perintah EXPLAIN menampilkan biaya dan jumlah baris estimasi untuk setiap node plan. Dengan ANALYZE, ditampilkan pula waktu dan jumlah baris aktual serta jumlah eksekusi _node_ (_loops_) \[9\], \[27\]. Nilai aktual pada _node_ yang berjalan berulang, seperti sisi dalam suatu _loop_ atau _subquery_ berkorelasi, dilaporkan per eksekusi dan perlu dikalikan jumlah loops untuk memperoleh kontribusi totalnya \[27\].

Implikasinya bagi penelitian ini ada dua:

1. _Execution time_ adalah keluaran dari rencana yang dipilih dan data yang diproses. Karena itu perubahan waktu dibaca bersama perubahan plan dan aktivitas _buffer_.
2. Selisih antara estimasi dan aktual menjadi indikator kapan keputusan _planner_ perlu ditelaah lebih lanjut \[2\], \[8\], \[9\].

# 2.4.2 SQL Query Rewriting dan Decorrelation

Tiga konsep perlu dibedakan. _Correlated subquery_ adalah bentuk _query_, yaitu _subquery_ yang merujuk kolom dari _query_ luar. _Query rewriting_ adalah tindakan mengubah teks atau representasi _query_ menjadi bentuk lain yang hasilnya setara; dapat dilakukan pengguna pada teks SQL atau sistem pada representasi internal. _Decorrelation_ (_unnesting_) adalah jenis _rewriting_ yang menghilangkan korelasi sehingga sisi dalam tidak lagi bergantung pada baris _query_ luar; dapat dilakukan _optimizer_ secara otomatis \[6\], \[7\] atau ditulis eksplisit oleh pengguna. Penelitian ini menguji kasus terakhir: R adalah _decorrelation_ yang ditulis eksplisit pada tingkat SQL, bukan algoritma di dalam _optimizer_ PostgreSQL, dan penelitian ini tidak mengusulkan atau memodifikasi algoritma _decorrelation_.

Pada _subquery_ berkorelasi, evaluasi sisi dalam bergantung pada nilai dari _query_ luar. Evaluasi dapat berbentuk _tuple-at-a-time_, sedangkan _decorrelation_ menghilangkan ketergantungan itu dan membuka eksekusi yang berorientasi himpunan \[6\], \[7\]. Penelitian ini menelaah _rewriting_ yang ditulis eksplisit pada tingkat SQL. Yang diuji adalah apakah bentuk SQL yang berbeda mengarahkan _planner_ ke rencana yang berbeda, bukan kualitas algoritma _decorrelation_ di dalam _optimizer_ \[6\], \[7\].

Satu pola umum untuk _subquery_ skalar berkorelasi dengan agregat adalah menyatakannya sebagai _join_ dengan _subquery_ teragregasi yang dikelompokkan menurut atribut korelasi. Pembahasan penghilangan korelasi dengan GROUP BY dan _outer join_ tersedia pada penelitian \[11\], dan bentuk _correlated subquery_, tabel sementara, serta klausa WITH pernah dibandingkan pada penelitian \[20\]. Bila bentuk berbasis _common table expression_ (CTE) dipakai, kode sumber _planner_ menunjukkan bahwa CTE dapat di-_inline_ atau dimaterialisasi tergantung jumlah rujukan dan opsi yang diberikan \[24\]. Untuk menghindari variasi tersebut, bentuk R pada penelitian ini memakai tabel turunan (_derived table_), bukan CTE (Subbab 3.5.4)

Kesetaraan semantik tidak cukup diandalkan pada intuisi. Neumann menyajikan formalisasi ketepatan algoritma _unnesting_ yang diperkenalkan pada \[6\] dengan mendefinisikan semantik operator secara formal \[28\]. Untuk penelitian ini, kesetaraan dipahami pada dua tingkat:

1. Kesetaraan rancangan, yaitu analisis semantik SQL atas bentuk hasil _rewriting_.
2. Kesetaraan hasil, yaitu pembandingan keluaran bentuk asli dan bentuk hasil _rewriting_. Spesifikasi TPC-H menyediakan keluaran validasi untuk parameter bawaan pada basis data kualifikasi beserta aturan presisi perbandingan \[17\].

Titik rawan kesetaraan semantik pada setiap _query_ dirangkum pada Tabel 2.4.

Tabel 2.4 Titik Rawan Kesetaraan Semantik Per Query

| **Query** | **Titik yang perlu diperiksa**                                                                                                                                                                                                                                                                          |
| --------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Q2        | Agregat min pada himpunan kosong menghasilkan NULL sehingga perbandingan menolak baris. Pasangan dengan biaya minimum yang seri harus tetap seluruhnya terbawa. Cakupan region pada _subquery_ dan pembatasan 100 baris harus tetap sama.                                                               |
| Q17       | Agregat _avg_ pada himpunan kosong menghasilkan NULL sehingga perbandingan menolak baris. Pengelompokan menurut atribut korelasi harus menghasilkan satu baris per kunci agar tidak terjadi penggandaan.                                                                                                |
| Q20       | Agregat sum pada himpunan kosong menghasilkan NULL sehingga perbandingan menolak baris. IN bersarang yang diubah menjadi _join_ biasa dapat menggandakan baris pemasok bila satu pemasok memenuhi syarat melalui lebih dari satu baris partsupp, sehingga diperlukan semi-join atau eliminasi duplikat. |

Pada kasus umum, agregat tanpa GROUP BY menuntut keluaran satu baris pada input kosong sehingga _unnesting_ memerlukan _outer join_ atau _group join_, dan aturan transformasi awal pernah memuat kesalahan _count bug_ \[6\]. Pada Q2, Q17, dan Q20, perbandingan terhadap hasil agregat menolak NULL, tetapi perilaku NULL saja tidak cukup untuk menyimpulkan kesetaraan. Q20 memuat IN bersarang yang dapat menggandakan baris bila diubah menjadi _join_ biasa (Tabel 2.4), dan Q2 memuat pembatasan 100 baris dengan pasangan biaya seri.

Setiap titik rawan pada Tabel 2.4 dijadikan kasus uji pada data mini, dan keluaran O dan R dibandingkan menurut kriteria pada Subbab 3.5.5 (jumlah baris, selisih EXCEPT ALL nol pada dua arah, urutan baris, dan nilai NUMERIC eksak). Bentuk R memakai nilai parameter validasi bawaan yang sama dengan O (Tabel 3.7). Yang berubah hanya struktur SQL, bukan nilai parameter, dan kesetaraan dinyatakan terpenuhi hanya setelah seluruh pemeriksaan lulus. Sampai G1 lulus (Subbab 3.6.3), R berstatus sementara.

# 2.4.3 Indexing dan Strategi Data Akses

Indeks memengaruhi rencana karena _planner_ mempertimbangkan rencana pemindaian untuk setiap relasi sesuai indeks yang tersedia \[23\]. Pilihan akses mencakup jenis indeks, efektivitas indeks multikolom yang bergantung pada susunan kolom, penggabungan indeks melalui _bitmap_, dan _index-only_ scan \[12\], \[13\], \[14\], \[15\]. PostgreSQL 18 menambah _skip scan_ pada indeks B-tree multikolom \[21\]. Manfaat indeks bergantung pada pola _query_ dan indeks lain yang terpasang, serta membawa biaya ruang dan pemeliharaan \[12\], \[16\], \[19\].

Bagi _subquery_ berkorelasi, relevansinya terletak pada evaluasi berulang. Bruno et al. menyatakan bahwa eksekusi _tuple-at-a-time_ umumnya lambat kecuali tersedia strategi indeks yang mendukung evaluasinya \[7\]. Ini menimbulkan pertanyaan konseptual yang diuji penelitian ini. Pertama, apakah indeks mengubah biaya evaluasi berulang pada bentuk asli. Kedua, apakah peran indeks pada bentuk hasil _rewriting_ berbeda karena akses terjadi pada himpunan, bukan per baris. Kedua pertanyaan itu tidak diasumsikan jawabannya.

Jenis indeks dibatasi pada B-tree. Kolom indeks ditetapkan a priori berdasarkan atribut korelasi, filter, dan _foreign key_ pada Tabel 2.2 serta aturan pada Subbab 2.5.1, dan dikunci sebelum pilot. Ketentuan TPC-H tentang kolom yang boleh diindeks menjadi pertimbangan status hasil.

# 2.4.4 Hubungan antara Rewriting, Indexing, Execution Plan, dan Performa

Bentuk SQL memengaruhi struktur plan, yaitu apakah _subquery_ tetap berupa _subplan_ atau menjadi _join_ serta algoritma _join_ yang dipakai. Indeks memengaruhi metode akses data pada plan. Plan bersama data yang diproses kemudian menentukan _execution time_, waktu perencanaan, dan aktivitas _buffer_. Skala data dapat memoderasi seluruh rantai itu. Arah pengaruh tidak diasumsikan, karena studi terdahulu menunjukkan bahwa manfaat _rewriting_ tidak dapat diandaikan untuk semua _query_ dan manfaat indeks bergantung pada konteks \[4\], \[16\], \[20\].

Pemilihan _plan_ bergantung pada estimasi jumlah baris dan selektivitas. PostgreSQL menyimpan jumlah baris dan halaman setiap tabel dan indeks pada pg_class (reltuples, relpages), serta statistik per kolom pada pg_statistic yang dapat dibaca melalui pg_stats. Keduanya diperbarui oleh VACUUM dan ANALYZE, dan reltuples serta relpages juga oleh beberapa perintah DDL seperti CREATE INDEX \[29\]. Statistik kolom tunggal tidak menangkap korelasi antarkolom, sehingga estimasi untuk kondisi multikolom dapat meleset \[29\]. _Planner_ memakai estimasi tersebut bersama konstanta biaya (seq_page_cost, random_page_cost, cpu_tuple_cost, dan lainnya) yang diukur pada skala sembarang dan hanya bernilai relatif \[30\]. Perubahan _plan_ antarkondisi karenanya dapat berasal dari bentuk SQL atau indeks, tetapi juga dari keadaan statistik dan parameter biaya. Alasan itulah protokol memperbarui statistik dengan VACUUM (ANALYZE) setelah pemuatan dan setiap pergantian level indeks serta mempertahankan parameter biaya bawaan (Subbab 3.6; Tabel 3.11). Mekanisme internal estimasi dan struktur B-tree tidak ditelaah lebih jauh dari tingkat dokumentasi resmi. Relasi konseptual antarvariabel tersebut dirangkum pada Tabel 2.5.

Tabel 2.5 Relasi Konseptual

| **Relasi** | **Rumusan Konseptual**                                        | **Dasar**                              | **Terkait**       |
| ---------- | ------------------------------------------------------------- | -------------------------------------- | ----------------- |
| R1         | Bentuk SQL → struktur _plan_                                  | \[6\], \[7\], \[24\]                   | RM1               |
| R2         | Strategi _indexing_ → metode akses pada _plan_                | \[12\], \[13\], \[14\], \[15\], \[23\] | RM2               |
| R3         | _Plan_ dan data → _execution time_, _planning time_, _buffer_ | \[2\], \[8\], \[9\]                    | RM1, RM2, dan RM3 |
| R4         | Interaksi bentuk SQL × strategi _indexing_                    | \[7\], \[16\]; Celah pada Subbab 2.2   | RM2               |
| R5         | Skala data memoderasi R1–R4                                   | Bab I; \[17\]                          | RM1, RM2, dan RM3 |

# 2.4.5 Kerangka Konseptual Penelitian

Kerangka konseptual pada Gambar 2.2 memetakan peran setiap variabel.

Gambar 2.2 Kerangka Konseptual Penelitian

Kerangka ini menjawab rumusan masalah sebagai berikut:

1. RM1 ditelaah melalui R1 dan R3 pada setiap kondisi indeks dan skala.
2. RM2 ditelaah melalui R2 dan R4.
3. RM3 ditelaah dengan mengidentifikasi kondisi yang perubahan _execution time_\-nya melampaui variasi pengukuran terhadap _baseline_ (O–I0), berdasarkan R1–R5.
4. RM4 ditelaah melalui ukuran indeks dan waktu pembuatan indeks per level dan skala (Subbab 2.5.2), disandingkan dengan R<sub>ix</sub> dan R<sub>base</sub> pada RM3.

_Planning time_, _execution plan_, dan _buffer statistics_ berperan sebagai indikator pendukung yang diamati, bukan variabel yang dimanipulasi. Definisi operasional, satuan, dan sumber pengukuran dijabarkan pada Subbab 2.5.

# 2.5 Operasionalisasi Konstruk dan Parameter Penelitian

Subbab ini memuat definisi faktor dan indikator. Protokol pelaksanaan dijabarkan pada Bab III.

# 2.5.1 Faktor Eksperimen dan Kondisi Penelitian

Penelitian memiliki tiga faktor eksperimen (bentuk SQL, strategi _indexing_, dan skala _dataset_) dan satu blok (_query_). Seluruh kombinasi level faktor pada setiap _query_ membentuk matriks eksperimen yang dirinci pada Subbab 3.2. Definisi operasional faktor dan kondisi pengujian disajikan pada Tabel 2.6.

Tabel 2.6 Definisi Operasional Faktor dan Kondisi Pengujian

| **Konstruk**        | **Peran**          | **Definisi Operasional**                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | **Level**    | **Sumber Verifikasi**                         | **Skala** |
| ------------------- | ------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ | --------------------------------------------- | --------- |
| Bentuk SQL          | Faktor             | O: teks _query_ spesifikasi TPC-H dengan parameter validasi bawaan \[17\], tanpa perubahan struktur; R: bentuk SQL hasil transformasi eksplisit _correlated subquery_ menjadi JOIN dengan _subquery_ teragregasi pada atribut korelasi; bentuk final per _query_ ditetapkan pada Bab III dan sah hanya bila hasilnya setara dengan O. Pada Q20, predikat IN bersarang diubah menjadi JOIN dengan eliminasi duplikat (DISTINCT) agar semantik _semijoin_ dipertahankan tanpa menggandakan baris. | O, R         | Berkas SQL tersimpan; status kesetaraan hasil | Nominal   |
| Strategi _Indexing_ | Faktor             | I0: hanya indeks _primary key_ (_foreign key_ didefinisikan tanpa indeks tambahan). I1: I0 + indeks B-tree kolom tunggal pada kolom FK dan kolom korelasi (Tabel 2.2). I2: I1 + indeks B-tree komposit atau _covering_ yang ditargetkan pada pola _subquery_ \[13\], \[15\]. Level berlaku di tingkat basis data.                                                                                                                                                                               | I0, I1, I2   | Katalog sistem; log pembuatan indeks          | Nominal   |
| Skala _Dataset_     | Faktor / Moderator | Faktor skala dbgen                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | SF1, SF10    | Jumlah baris vs Tabel 2.3 \[17\]              | Nominal   |
| Query               | Blok               | Q2, Q17, Q20 dengan satu set parameter validasi bawaan \[17\]                                                                                                                                                                                                                                                                                                                                                                                                                                   | Q2, Q17, Q20 | Spesifikasi \[17\]                            | Nominal   |

Level bersifat kumulatif (I0 ⊂ I1 ⊂ I2) dan berlaku di tingkat basis data: himpunan indeks yang sama tersedia bagi ketiga _query_ pada level yang sama, sehingga perbedaan antarlevel hanya berasal dari indeks yang ditambahkan. Himpunan indeks dibentuk dengan aturan mekanis berikut, tanpa melihat hasil pengukuran: (1) hanya tabel yang diakses Q2, Q17, dan Q20 yang diberi indeks tambahan; (2) I1 hanya memuat indeks kolom tunggal pada kolom _foreign key_ atau kolom korelasi (Tabel 2.2) yang bukan kolom awal indeks I0, sehingga, misalnya, ps_partkey tidak diindeks ulang karena sudah menjadi kolom awal _primary key_ partsupp; (3) I2 hanya memuat indeks komposit atau _covering_ yang kunci kolomnya tidak identik dengan indeks pada level sebelumnya, dan tumpang tindih awalan kolom, bila ada, disengaja dan dilaporkan. Inventaris berjumlah 8 indeks pada I0, 13 pada I1, dan 17 pada I2 (dikunci pada G2), dengan rincian per indeks pada Tabel 3.14 dan Lampiran B.

Level I0 menegaskan bahwa "tanpa indeks eksperimen" tidak sama dengan "tanpa indeks sama sekali". Level I2 melampaui batas indeks yang dibolehkan spesifikasi \[17\], sehingga hasilnya dilaporkan sebagai beban kerja turunan TPC-H.

# 2.5.2 Indikator Performa dan Sumber Pengukuran

_Execution time_, _planning time_, dan _buffer statistics_ diperoleh dari keluaran EXPLAIN ANALYZE, dan fitur _execution plan_ dari keluaran EXPLAIN berformat JSON \[9\]. Opsi, urutan, dan prosedur pengukuran dijabarkan pada Subbab 3.6. Indikator performa beserta sumber pengukurannya disajikan pada Tabel 2.7.

Tabel 2.7 Indikator Performa dan Sumber Pengukuran

| **Indikator**          | **Interpretasi**                                                                                                                                                                           | **Peran**      | **Definisi Operasional**                                                                                                                                                                                                                                                                                                            | **Sumber**                                   | **Satuan dan Skala**                  |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------- | ------------------------------------- |
| Execution time         | Lebih kecil berarti lebih cepat. Dibandingkan hanya sebagai rasio median. Tidak termasuk waktu pengiriman hasil ke klien \[9\].                                                            | Keluaran utama | Total waktu eksekusi _statement_ (_execution time_); median dari eksekusi terukur, dengan rentang minimum–maksimum                                                                                                                                                                                                                  | Field "Execution Time" \[9\]                 | ms, rasio                             |
| Planning time          | Waktu perencanaan satu eksekusi. Dibaca terpisah dari execution time karena komponennya berbeda.                                                                                           | Pendukung      | Waktu perencanaan satu eksekusi; median                                                                                                                                                                                                                                                                                             | _Field_ "_Planning Time_" \[9\]              | ms, rasio                             |
| Execution plan         | Menunjukkan struktur eksekusi, bukan pengukuran waktu. Dibaca sebagai asosiasi. Rasio estimasi/aktual (dikalikan loops) jauh dari 1 menandai estimasi planner meleset \[2\], \[8\], \[9\]. | Pendukung      | Fitur dari eksekusi terpisah (_timing_ menyala, FORMAT JSON): jenis _node scan_ \[12\], \[13\], \[14\], \[15\], jenis _join_, keberadaan _SubPlan_ dan _loops_, _node_ paralel, indeks yang dipakai, jumlah _index_ _searches_ (PG18) \[21\], serta rasio baris estimasi terhadap aktual dengan memperhitungkan loops \[9\], \[27\] | EXPLAIN \[9\]                                | Nominal, rasio (estimasi / aktual)    |
| Buffer statistics      | Shared hit tinggi berarti data dilayani buffer PostgreSQL. Blok "read" bukan I/O fisik karena cache OS \[9\]. Blok temp > 0 mengindikasikan spill.                                         | Pendukung      | Blok _shared hit_, _read, dirtied_, _written;_ blok temp read/written (indikasi _spill_); waktu I/O hanya bila track_io_timing aktif \[9\]                                                                                                                                                                                          | Opsi BUFFERS \[9\]                           | Blok (rasio)                          |
| Ukuran indeks          | Lebih besar berarti biaya ruang lebih tinggi. Dilaporkan sebagai selisih terhadap I0 per level dan skala, bukan per query.                                                                 | Tambahan       | Total dan selisih terhadap I0, diukur setelah indeks dibuat                                                                                                                                                                                                                                                                         | pg_indexes_size \[31\]                       | MB (rasio)                            |
| Waktu pembuatan indeks | Pengukuran tunggal, dilaporkan apa adanya, tidak dibandingkan dengan δ<sub>s</sub>.                                                                                                        | Tambahan       | Durasi CREATE INDEX, diukur sisi klien dan dicatat apa adanya                                                                                                                                                                                                                                                                       | Pencatatan sisi klien                        | Detik (rasio)                         |
| Kesetaraan hasil       | R tidak setara berarti kondisi dengan R tidak dijalankan (A4).                                                                                                                             | Verifikasi     | Hasil bentuk O dan R dibandingkan pada setiap kondisi menurut kriteria pada Subbab 3.5.5                                                                                                                                                                                                                                            | Pembandingan keluaran; nilai validasi \[17\] | Setara / Tidak Setara                 |
| Status penyelesaian    | Tersensor berarti batas T ≥ τ, bukan nilai terukur.                                                                                                                                        | Status         | Eksekusi selesai atau dihentikan batas waktu (statement_timeout, nilai awal 60 menit)                                                                                                                                                                                                                                               | Log Eksekusi                                 | Selesai / Tidak Stasioner / Tersensor |

Alasan memasukkan ukuran dan waktu pembuatan indeks: manfaat indeks perlu dinilai bersama biaya ruang penyimpanan dan pemeliharaannya, dan pemilihan indeks mempertimbangkan konsumsi memori \[12\], \[16\]. Penelitian ini mengukur biaya ruang dan waktu pembuatan indeks (RM4), biaya pemeliharaan pada beban tulis tidak diukur (Subbab 3.8.5). Satu catatan untuk _buffer_: blok "_read_" berarti tidak ditemukan di _cache buffer_ PostgreSQL, tetapi pada sistem dengan cache sistem operasi hal itu tidak dapat langsung dibaca sebagai pembacaan fisik dari disk \[9\].

# 2.5.3 Indikator Turunan

Waktu antar-_query_ berbeda orde besaran, sehingga perbandingan dinyatakan sebagai rasio terhadap median _execution time_ (T). Rasio dipilih karena mengungkap efek relatif tanpa mengasumsikan arah, dan analisis statistik pada skala logaritmik diputuskan di Bab III. Notasi: q ∈ {Q2, Q17, Q20}; f ∈ {O, R}; ℓ ∈ {0, 1, 2} untuk level Iℓ; s ∈ {SF1, SF10}; T(q, f, ℓ, s) adalah median _execution time_ kondisi tersebut. Indikator turunan disajikan pada Tabel 2.8.

Tabel 2.8 Indikator Turunan

| **Indikator**                | **Rumus**                                     | **Domain**                | **Interpretasi (rasio dan log₂)**                                                                                                                         |
| ---------------------------- | --------------------------------------------- | ------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| R<sub>rw</sub>(q, ℓ, s)      | T(q,O,ℓ,s) / T(q,R,ℓ,s)                       | ℓ ∈ {0,1,2} (18 nilai)    | log₂ > 0: R lebih cepat; = 0: sama; < 0: R lebih lambat; ±1 berarti dua kali lebih cepat atau lebih lambat                                                |
| R<sub>ix</sub>(q, f, ℓ, s)   | T(q,f,0,s) / T(q,f,ℓ,s)                       | ℓ ∈ {1,2} (24 nilai)      | log₂ > 0: Iℓ lebih cepat dari I0                                                                                                                          |
| R<sub>base</sub>(q, f, ℓ, s) | T(q,O,0,s) / T(q,f,ℓ,s)                       | (f,ℓ) ≠ (O,0) (30 nilai)  | log₂ > 0: kondisi lebih cepat dari baseline                                                                                                               |
| C<sub>int</sub>(q, ℓ, s)     | R<sub>rw</sub>(q,ℓ,s) / R<sub>rw</sub>(q,0,s) | ℓ ∈ {1,2} saja (12 nilai) | log₂ = 0: efek rewriting sama dengan di I0; > 0: efek rewriting bergeser ke arah R lebih cepat pada Iℓ dibanding I0; < 0: bergeser ke arah R lebih lambat |
| C<sub>sf</sub>(X)            | X(·, SF10) / X(·, SF1)                        | argumen lain identik      | log₂ = 0: efek relatif sama pada SF10 dan SF1                                                                                                             |

C<sub>sf</sub><sup>rw</sup>(q, ℓ) = R<sub>rw</sub>(q, ℓ, SF10) / R<sub>rw</sub>(q, ℓ, SF1) (9 nilai); C<sub>sf</sub><sup>ix</sup>(q, f, ℓ) = R<sub>ix</sub>(q, f, ℓ, SF10) / R<sub>ix</sub>(q, f, ℓ, SF1) (12 nilai); C<sub>sf</sub><sup>int</sup>(q, ℓ) = C<sub>int</sub>(q, ℓ, SF10) / C<sub>int</sub>(q, ℓ, SF1) (6 nilai).

Skala analisis dan penanganan data tersensor dijabarkan pada Subbab 3.7. Manfaat (RM3) dan biaya (RM4) dilaporkan dengan menyandingkan R<sub>ix</sub> dengan ukuran dan waktu pembuatan indeks, tanpa skor gabungan, agar tidak menimbulkan bobot yang arbitrer.

# 2.5.4 Variabel Kontrol dan Batas Operasional

Variabel yang dikendalikan agar perbedaan hasil hanya berasal dari faktor eksperimen meliputi versi DBMS (PostgreSQL 18.6 \[22\] ), lingkungan perangkat keras dan sistem operasi, data dan parameter query, statistik tabel, konfigurasi server, kondisi _cache_, dan konkurensi. Nilai dan prosedur pengendaliannya dijabarkan pada Subbab 3.4 dan 3.6, sedangkan keterbatasan yang menyertainya dirangkum pada Subbab 2.6.4.

# 2.6 Posisi Penelitian dan Pernyataan Kebaruan

# 2.6.1 Posisi Penelitian di antara Studi Terdahulu

Posisi penelitian ini ditentukan pada dua sumbu. Sumbu pertama adalah tingkat intervensi, yaitu apakah perbaikan dilakukan di dalam _engine_ atau _optimizer_, atau pada penulisan SQL oleh pengguna. Sumbu kedua adalah faktor yang dimanipulasi dalam eksperimen. Selain studi pada Tabel 2.1, penelusuran lanjutan menemukan dua studi yang menyentuh query TPC-H berkorelasi: Fent et al. \[32\] dan Dreseler et al. \[33\].

Fent et al. mengembangkan perencanaan dan eksekusi _groupjoin_ dan agregat bersarang pada sistem riset Umbra. Pada TPC-H, _unnesting_ Q2 dan Q20 melalui _groupjoin_ menghasilkan percepatan masing-masing 67% dan 35%, dan rencana Q2 memakai _index_ _join_ sehingga pemindaian penuh partsupp dapat dihindari \[32\]. Studi tersebut juga melaporkan percepatan 6 kali pada Q17 di SF10 saat indeks dipakai dalam _groupjoin_ \[32\]. Dreseler et al. mengkuantifikasi dampak optimasi untuk sebelas _choke point_ TPC-H pada sistem riset Hyrise dan menemukan bahwa pemipihan _subquery_ dan penempatan predikat berdampak terbesar, dengan Q2, Q17, dan Q21 sangat dipengaruhi pemilihan _plan_ \[33\]. Posisi penelitian terdahulu pada kedua sumbu tersebut dirangkum pada Tabel 2.9.

Tabel 2.9 Posisi Penelitian Terdahulu

| **Sumber**                                                                                 | **Tingkat Intervensi**                                         | **Faktor yang Dimanipulasi**                         | **Sistem dan Data**                                                           | **Perbedaan dengan Penelitian Ini**                                     |
| ------------------------------------------------------------------------------------------ | -------------------------------------------------------------- | ---------------------------------------------------- | ----------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| Neumann \[6\]; Bruno et al. \[7\]                                                          | Mekanisme _decorrelation_ di _optimizer_                       | Algoritma _unnesting_                                | Umbra, dengan satu _query_ contoh pada PostgreSQL 16; Fabric DW dengan TPC-DS | Penelitian ini menguji penulisan ulang SQL, bukan mekanisme _optimizer_ |
| Dharwada et al. \[4\]; Li et al. \[18\]                                                    | _Rewriting_ otomatis (LLM atau aturan)                         | Bentuk _query_ hasil model                           | TPC-DS; TPC-H, IMDB, DSB                                                      | Bentuk _rewriting_ dirancang dan diverifikasi eksplisit                 |
| Fent et al. \[32\]                                                                         | Di dalam _engine_ (_groupjoin_, estimasi, _index_ _groupjoin_) | Teknik perencanaan dan eksekusi                      | Umbra; TPC-H dan TPC-DS                                                       | PostgreSQL 18.6; tingkat SQL; indeks sebagai faktor tiga level          |
| Dreseler et al. \[33\]                                                                     | _Optimasi plan_ pada sistem riset                              | Optimasi _choke_ _point_                             | Hyrise; TPC-H                                                                 | PostgreSQL; fokus tiga query; indeks dan interaksi diukur               |
| Ramdhani & Widodo \[3\]; Hamadou et al. \[5\]; Schlosser et al. \[16\]; Zhou et al. \[19\] | Konfigurasi indeks                                             | Jenis atau konfigurasi indeks                        | PostgreSQL dan openGauss; TPC-H, TPC-DS, JOB, dan _benchmark_ lain            | Bentuk SQL ikut dimanipulasi                                            |
| Agrawal et al. \[20\]                                                                      | Tuning multi-lapis                                             | Indeks dan bentuk _query_ (eksperimen terpisah)      | PostgreSQL 13.20 dan tiga DBMS lain; skema sintetis                           | Q2, Q17, Q20 pada TPC-H; interaksi diukur eksplisit                     |
| Penelitian ini                                                                             | Penulisan SQL oleh pengguna dan strategi indeks                | Bentuk SQL (2) × strategi _indexing_ (3) × skala (2) | PostgreSQL 18.6; TPC-H Q2, Q17, Q20                                           |                                                                         |

Posisi penelitian ini adalah evaluasi empiris tingkat pengguna. Fokusnya adalah apa yang dapat dilakukan pengelola basis data PostgreSQL dengan menulis ulang _query_ dan menambah indeks, bukan teknik baru di dalam _optimizer_.

# 2.6.2 Kontribusi Empiris yang Dituju

Penelitian ini bertujuan memberikan empat kontribusi empiris:

1. Perbandingan terkontrol bentuk asli dan bentuk hasil _rewriting_ TPC-H Q2, Q17, dan Q20 pada PostgreSQL 18.6, pada skala SF1 dan SF10.
2. Pengaruh tiga level strategi _indexing_ terhadap _execution time_, serta interaksinya dengan _rewriting_ yang diukur melalui kontras interaksi.
3. Penjelasan perubahan kinerja melalui indikator pendukung (_execution plan_, _planning_ _time_, dan _buffer statistics_), sehingga hasil tidak hanya berupa angka waktu.
4. Informasi _trade-off_, yaitu manfaat performa bersama ukuran dan waktu pembuatan indeks, sebagai informasi pendukung keputusan optimasi.

# 2.6.3 Pernyataan Kebaruan dan Batasnya

Kebaruan penelitian ini adalah kebaruan kombinasi, yaitu pembeda yang muncul ketika elemen yang sudah mapan diuji bersama dalam satu rancangan terkontrol. Penilaiannya mengikuti empat langkah berikut.

Kebaruan dinilai pada lima dimensi: (a) DBMS dan versi, yaitu PostgreSQL 18.6; (b) perbandingan bentuk SQL asli (O) dan hasil _rewriting_ (R) pada TPC-H Q2, Q17, dan Q20; (c) strategi _indexing_ tiga level (I0, I1, I2) sebagai faktor yang dimanipulasi bersama bentuk SQL sehingga interaksinya dapat diukur; (d) dua skala data, SF1 dan SF10; dan (e) penjelasan perubahan _execution time_ melalui _execution plan_, _planning time_, dan _buffer statistics_.

Konsep**.** Elemen yang diuji, yaitu _decorrelation_, strategi _indexing_, dan TPC-H, sudah mapan \[6\], \[7\], \[12\], \[17\]. Yang dinilai kebaruannya adalah kombinasi dimensi (a) sampai (e) di atas.

Dasar teori. Menurut kerangka konseptual (Subbab 2.4.4), bentuk SQL memengaruhi struktur _plan_ (R1), strategi _indexing_ memengaruhi metode akses pada _plan_ (R2), dan keduanya dapat saling memengaruhi (R4). Bruno et al. menyatakan bahwa eksekusi _tuple-at-a-time_ pada _correlated subquery_ umumnya lambat kecuali tersedia strategi indeks yang mendukungnya \[7\]. Karena itu efek _rewriting_ dan efek _indexing_ tidak dapat dinilai terpisah, dan interaksinya hanya dapat diamati bila kedua faktor dimanipulasi bersama pada _query_ yang sama.

Prinsip penilaian. Studi terdekat dibandingkan pada dimensi (a) sampai (e) (Tabel 2.9). Studi yang hanya memanipulasi bentuk _query_ atau mekanisme _decorrelation_ \[4\], \[6\], \[7\], \[18\] atau hanya memanipulasi indeks \[3\], \[5\], \[16\], \[19\] tidak memenuhi (c). Studi terdekat bekerja pada sistem berbeda (Umbra \[32\], Hyrise \[33\], PostgreSQL 13.20 \[20\]), dan hanya \[20\] membandingkan formulasi SQL pada PostgreSQL, tetapi pada skema sintetis dan dengan indeks diuji pada eksperimen terpisah. Kebaruan dinyatakan bila pada sumber yang ditelaah tidak ada studi yang memenuhi seluruh dimensi secara bersamaan. Pernyataan ini dibatasi pada sumber yang ditelaah dan prosedur penelusuran pada Tabel 2.10.

Relevansi. Dimensi (b) menjawab RM1, dimensi (c) menjawab RM2, dan dimensi (d) memungkinkan konsistensi efek lintas skala dinilai pada RM1 sampai RM3. Dimensi (e) menjelaskan perubahan _execution time_ melalui _execution plan_, _planning time_, dan _buffer statistics_ (Celah 3, Subbab 2.2.3), dan secara khusus mendukung RM3. Dimensi (a) menetapkan batas generalisasi (Subbab 2.6.4). Penelusuran literatur yang dirangkum pada Tabel 2.10 dilakukan untuk memeriksa apakah ada studi yang memenuhi kombinasi (a) sampai (e) secara bersamaan. Penelusuran dilakukan pada IEEE Xplore, ACM Digital Library, Scopus, dan Google Scholar dengan rentang publikasi 2022–2026, dilengkapi mesin pencari web umum untuk menemukan \[30\], \[31\], Kueri, tanggal, dan jumlah hasil setiap penelusuran dicatat pada Tabel 2.10 dan Lampiran G. Ketiadaan temuan tidak dibaca sebagai bukti bahwa studi demikian tidak ada, karena cakupan basis data, kata kunci, dan rentang waktu terbatas. Sumber non-ilmiah seperti blog tidak dipakai sebagai dasar klaim.

Tabel 2.10 Ringkasan Penelusuran Literatur untuk Verifikasi Kesenjangan

| **No** | **Sumber Penelusuran**    | **Kueri (Ringkas)**                                                        | **Temuan Relevan**                                           | **Tindak Lanjut**                   |
| ------ | ------------------------- | -------------------------------------------------------------------------- | ------------------------------------------------------------ | ----------------------------------- |
| 1      | Mesin web umum (Okt 2026) | correlated subquery rewriting + index interaction, PostgreSQL, TPC-H       | \[20\] (eksperimen _preprint_ terpisah)                      | Dipakai sebagai pembanding terdekat |
| 2      | Mesin web umum (Okt 2026) | PostgreSQL TPC-H Q17 Q20 correlated subquery rewrite JOIN index evaluation | \[32\], \[33\]; selebihnya GitHub dan blog (tidak bersitasi) | Ditelaah, tidak mengubah celah      |
| 3      | Mesin web umum (Okt 2026) | indexing + SQL query rewriting combined, PostgreSQL, subquery to join      | Tidak ada studi bersitasi; hanya blog praktisi               | Tidak ada                           |
| 4      | Mesin web umum (Okt 2026) | optimasi query PostgreSQL subquery vs JOIN indeks (bahasa Indonesia)       | Tidak ditemukan artikel ilmiah                               | Tidak ada                           |

Klaim di atas bukan klaim "pertama" yang mutlak. Ia berlaku pada sumber yang ditelaah hingga Oktober 2026, dan dapat berubah bila studi yang memenuhi kombinasi tersebut ditemukan kemudian.

# 2.6.4 Batas Generalisasi Hasil

Hasil penelitian ini tidak digeneralisasi di luar batas berikut:

1. DBMS dan versi: hanya PostgreSQL 18.6. Fitur seri 18 seperti _skip scan_ dan _asynchronous_ I/O dapat memengaruhi hasil \[21\].
2. _Workload_: hanya beban kerja turunan TPC-H yang terdiri atas Q2, Q17, dan Q20 dengan satu set nilai parameter validasi TPC-H 3.0.1 untuk setiap _query_. Hasil tidak mewakili seluruh _query_ berkorelasi maupun variasi parameter lainnya.
3. Lingkungan: satu mesin dengan RAM 8 GB. Pada SF10 data melebihi memori, sehingga perbedaan SF1 dan SF10 mencerminkan perubahan volume sekaligus tekanan memori.
4. Indeks: hanya B-tree. Level I2 berada di luar batas indeks spesifikasi TPC-H, sehingga hasilnya merupakan beban kerja turunan TPC-H \[17\].
5. Tingkat intervensi: hasil _rewriting_ di tingkat SQL tidak dapat dibaca sebagai efektivitas algoritma _decorrelation_ di dalam _optimizer_ \[6\], \[7\], \[32\].
6. Sistem lain: besaran percepatan pada Umbra atau Hyrise tidak dapat dipindahkan ke PostgreSQL. Fent et al. melaporkan Umbra sekitar 101 kali lebih cepat daripada PostgreSQL pada TPC-H, dan lingkungan ujinya jauh berbeda dengan mesin penelitian ini \[32\].

# BAB III

METODOLOGI PENELITIAN

# 3.1 Analisis Masalah dan Formulasi

# 3.1.1 Alur Input-Proses-Output

Penelitian ini memperlakukan eksekusi _query_ sebagai proses yang diamati di bawah kondisi terkontrol. _Input_ terdiri atas tiga faktor dan satu blok (_query_): bentuk SQL (O dan R), level indeks (I0, I1, I2), skala data (SF1 dan SF10), dan query (Q2, Q17, Q20). Seluruhnya dijalankan pada basis data turunan TPC-H \[17\] di PostgreSQL 18.6 \[21\], \[22\] dengan konfigurasi lingkungan yang sama. Proses adalah eksekusi tiap kondisi menurut protokol yang diuraikan pada Subbab 3.6, setelah ekuivalensi bentuk R terbukti. _Output_ berupa _execution time_ sebagai metrik utama; _planning time,_ _execution plan_, dan _buffer_ _statistics_ sebagai indikator pendukung; ukuran indeks dan waktu pembuatan indeks sebagai ukuran biaya; serta indikator turunan R<sub>rw</sub>, R<sub>ix</sub>, R<sub>base</sub>, C<sub>int</sub>, dan C<sub>sf</sub> yang didefinisikan pada Subbab 2.5. Tidak ada skor gabungan. Ringkasannya disajikan pada Gambar 3.1 dan Tabel 3.1.

Tabel 3.1 Ringkasan input–proses–output

| **Komponen**        | **Isi**                                                                                                                                                                                |
| ------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| _Input_ (faktor)    | Bentuk SQL {O, R}; level indeks {I0, I1, I2}; skala {SF1, SF10}; query {Q2, Q17, Q20}                                                                                                  |
| _Input_ (dikontrol) | Versi DBMS, data dan _seed_, parameter _query_, konfigurasi server, perangkat keras, status _cache_                                                                                    |
| Proses              | Validasi ekuivalen O/R → penguncian desain indeks → eksekusi 36 kondisi → pengumpulan data mentah                                                                                      |
| _Output_            | Execution time; planning time; execution plan; buffer statistics; ukuran dan waktu pembuatan indeks; R<sub>rw</sub>, R<sub>ix</sub>, R<sub>base</sub>, C<sub>int</sub>, C<sub>sf</sub> |

Gambar 3.1 Alur input–proses–output penelitian

# 3.1.2 Ringkasan Kesenjangan

Berdasarkan penelusuran literatur yang dilakukan (Subbab 2.2), pengaruh _rewriting_ dan pengaruh strategi _indexing_ umumnya ditinjau secara terpisah, sedangkan interaksi keduanya pada _query_ berkorelasi di PostgreSQL 18.6 belum diuji secara terkontrol pada konfigurasi yang terdokumentasi dapat direproduksi. Pernyataan ini terbatas pada sumber yang ditelusuri dan tidak dimaksudkan sebagai klaim bahwa tidak ada studi lain. Dari kesenjangan tersebut, masalah yang dirumuskan adalah pada kondisi apa _rewriting_, _indexing_, atau keduanya mengubah _execution time_ melampaui variasi pengukuran, dan berapa biaya yang menyertainya, tanpa mengasumsikan bahwa salah satunya selalu menguntungkan.

# 3.1.3 Asumsi

Asumsi yang menjadi batas berlakunya kesimpulan disajikan pada Tabel 3.2. Dampaknya terhadap validitas dibahas pada Subbab 3.8.

Tabel 3.2 Asumsi Penelitian

| **Kode** | **Asumsi**                                                                                               | **Konsekuensi**                                                |
| -------- | -------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------- |
| A1       | Satu set nilai parameter validasi TPC-H 3.0.1 cukup sebagai titik pengamatan untuk setiap _query_ \[17\] | Kesimpulan tidak diperluas ke parameter lain                   |
| A2       | Kondisi _warm cache_ dengan satu sesi tanpa konkurensi                                                   | Tidak mewakili beban multipengguna atau _cold start_           |
| A3       | Statistik _planner_ dimutakhirkan setelah pemuatan data dan setiap perubahan level indeks                | Prosedur pembaruan ditetapkan pada Subbab 3.6                  |
| A4       | R sah hanya bila hasilnya ekuivalen dengan O                                                             | Kondisi dengan R yang belum lulus validasi tidak dijalankan    |
| A5       | Lingkungan satu mesin cukup stabil selama pengukuran                                                     | Variasi diperiksa pada pilot                                   |
| A6       | Perbedaan SF1 dan SF10 mencampur pengaruh volume dan tekanan memori (SF10 melebihi RAM)                  | C<sub>sf</sub> tidak ditafsirkan sebagai pengaruh volume murni |

# 3.1.4 Skenario dan Struktur Kondisi Eksperimen

Skenario penelitian adalah situasi seorang pengelola basis data yang menghadapi query berkorelasi lambat dan dapat memilih menulis ulang _query_, menambah indeks, atau keduanya. Setiap skenario dioperasionalkan sebagai satu kombinasi bentuk SQL, level indeks, skala, dan _query_, sehingga terdapat 2 × 3 × 2 × 3 = 36 kondisi. Level indeks bersifat kumulatif (I0 ⊂ I1 ⊂ I2), sehingga perbedaan antar level hanya berasal dari indeks yang ditambahkan. Rincian matriks dan desainnya ada pada Subbab 3.2.

# 3.1.5 Unit Analisis

Unit analisis adalah kondisi eksperimen, yaitu satu kombinasi (_query_, bentuk SQL, level indeks, skala). Unit observasi adalah satu eksekusi terukur; nilai wakil suatu kondisi diringkas dari pengulangannya menurut Subbab 3.7. Indikator turunan dihitung pada pasangan kondisi yang hanya berbeda pada satu faktor (misalnya O dan R pada _query_, level indeks, dan skala yang sama untuk R<sub>rw</sub>), sedangkan C<sub>int</sub> membandingkan efek _rewriting_ antar level indeks.

# 3.1.6 Pemetaan Rumusan Masalah ke Keluaran

Pemetaan setiap rumusan masalah ke keluarannya disajikan pada Tabel 3.3.

Tabel 3.3 Pemetaan Rumusan Masalah ke Keluaran

| **Rumusan Masalah**                          | **Tujuan** | **Keluaran**                                                                                                     | **Dibahas pada** |
| -------------------------------------------- | ---------- | ---------------------------------------------------------------------------------------------------------------- | ---------------- |
| RM1 (Pengaruh _Rewriting_)                   | Tujuan 1   | R<sub>rw</sub> per _query_, level indeks, dan skala; C<sub>sf</sub> atas R<sub>rw</sub>                          | 3.6, 3.7         |
| RM2 (pengaruh _indexing_ dan interaksi)      | Tujuan 2   | R<sub>ix</sub> dan C<sub>int</sub> per _query_ dan skala; C<sub>sf</sub> atas R<sub>ix</sub> dan C<sub>int</sub> | 3.6, 3.7         |
| RM3 (perubahan melampaui variasi pengukuran) | Tujuan 3   | R<sub>base</sub> per kondisi                                                                                     | 3.7              |
| RM4 (biaya indeks)                           | Tujuan 4   | Ukuran dan waktu pembuatan indeks per level dan skala; tabel manfaat dan biaya                                   | 3.7              |

Batas variasi pengukuran ditetapkan dari pilot sebelum eksperimen utama menurut prosedur pada Subbab 3.6, dan aturan klasifikasinya diuraikan pada Subbab 3.7.

# 3.2 Desain Penelitian

# 3.2.1 Pendekatan Eksperimen

Penelitian ini menggunakan pendekatan eksperimen terkontrol kuantitatif. RM1–RM3 menanyakan perubahan _execution time_ akibat manipulasi bentuk SQL dan level indeks. RM4 menanyakan biaya indeks pada level dan skala yang sama. Pertanyaan seperti ini hanya dapat dijawab bila faktor dimanipulasi secara sengaja sementara variabel lain ditahan tetap \[34\]. Objek eksperimen adalah PostgreSQL 18.6 \[21\], \[22\] dengan beban kerja turunan TPC-H \[17\]. Eksperimen dijalankan pada satu lingkungan tanpa partisipan manusia.

Rancangan ini juga memperhitungkan jebakan umum pengujian performa basis data. Studi \[35\] menguraikan jebakan yang dapat menimbulkan perbedaan performa semu, antara lain pada konfigurasi sistem dan pemeriksaan kebenaran hasil. Tinjauan sistematis \[36\] menyimpulkan bahwa pengujian performa DBMS umumnya dilaporkan dengan rincian yang tidak memadai untuk replikasi. Rancangan ini karena itu memuat pemeriksaan ekuivalensi hasil sebelum pengukuran (Subbab 3.6), konfigurasi dan _data definition language_ (DDL) yang terdokumentasi (Subbab 3.4, Lampiran A dan B), serta pelaporan data mentah dan _hash_ pada repositori penelitian (Subbab 3.4.6).

# 3.2.2 Desain Faktorial Penuh Terblok

Rancangan penelitian adalah faktorial penuh atas tiga faktor, yaitu bentuk SQL (F, 2 level), (L, 3 level), dan skala data (S, 2 level), dengan _query_ (Q, 3 blok) sebagai blok. Jumlah kondisi eksperimen adalah N = |F| × |L| × |S| × |Q| = 2 × 3 × 2 × 3 = 36.

Faktorial penuh dipilih agar seluruh pengaruh utama dan interaksi, termasuk interaksi _rewriting_–indeks (C<sub>int</sub>) dan konsistensi antar skala (C<sub>sf</sub>), dapat diperoleh tanpa tercampur dengan pengaruh lain. Jumlah kondisi yang kecil membuat rancangan faktorial fraksional tidak diperlukan \[34\].

_Query_ diperlakukan sebagai blok, bukan faktor. Q2, Q17, dan Q20 dipilih karena memuat _correlated subquery_ dengan bentuk berbeda (Subbab 2.3), bukan sebagai sampel acak dari populasi _query_. Pengaruh faktor karenanya dianalisis di dalam setiap blok _query_ dan tidak dirata-ratakan lintas _query_. Perbedaan antar-_query_ dilaporkan secara deskriptif.

Level indeks bersifat kumulatif (I0 ⊂ I1 ⊂ I2; Subbab 2.5.1), sehingga perbedaan antarlevel menggambarkan penambahan indeks, bukan pergantian himpunan indeks. SF1 dan SF10 adalah dua basis data terpisah. Perbedaan keduanya mencampur pengaruh volume dan tekanan memori (A6, Tabel 3.2), sehingga C<sub>sf</sub> tidak ditafsirkan sebagai pengaruh volume murni.

Setiap kondisi diberi kode K01–K36 dengan aturan K = 12(q − 1) + 6(s − 1) + 3(f − 1) + j; q, s, f, dan j berturut-turut menyatakan nomor urut (mulai dari 1) _query_ (Q2, Q17, Q20), skala (SF1, SF10), bentuk SQL (O, R), dan level indeks (I0, I1, I2; j = ℓ + 1). Kondisi _baseline_ pada setiap blok _query_ dan skala adalah O–I0. Matriks lengkap disajikan pada Tabel 3.4 dan Gambar 3.2.

Tabel 3.4 Matriks 36 Kondisi Eksperimen

| **Bentuk-Level** | **Q2 SF1** | **Q2 SF10** | **Q17 SF1** | **Q17 SF10** | **Q20 SF1** | **Q20 SF10** |
| ---------------- | ---------- | ----------- | ----------- | ------------ | ----------- | ------------ |
| O–I0             | K01        | K07         | K13         | K19          | K25         | K31          |
| O–I1             | K02        | K08         | K14         | K20          | K26         | K32          |
| O–I2             | K03        | K09         | K15         | K21          | K27         | K33          |
| R–I0             | K04        | K10         | K16         | K22          | K28         | K34          |
| R–I1             | K05        | K11         | K17         | K23          | K29         | K35          |
| R–I2             | K06        | K12         | K18         | K24          | K30         | K36          |

Gambar 3.2 Diagram Matriks 36 Kondisi Eksperimen

Setiap kondisi diukur berulang agar variasi pengukuran dapat diperkirakan. Dengan nilai awal protokol (_warm-up_ diulang sampai stabil dan 5 eksekusi terukur), total pengamatan terukur paling banyak 36 × 5 = 180, dan lebih sedikit bila kondisi yang lambat memakai 3 atau 1 eksekusi. Nilai final ditetapkan pada G3 (Subbab 3.6). Eksekusi _warm-up_ tidak dihitung sebagai pengamatan terukur.

Prinsip randomisasi \[34\] tidak dapat diterapkan penuh, karena pergantian level indeks berarti membuat indeks pada basis data yang sama dan skala dijalankan berurutan. Eksekusi karenanya diblokir menurut skala dan level (SF1 lalu SF10; I0, I1, I2), dengan pemeriksaan ulang I0 di akhir untuk mendeteksi pergeseran kondisi lingkungan. Urutan bentuk SQL dan _query_ di dalam satu level ditetapkan pada Subbab 3.6. Keterbatasan randomisasi dibahas pada Subbab 3.8.

Konsekuensi desain ini ada tiga. Pertama, setiap blok _query_ memuat 2 × 3 × 2 = 12 kondisi yang dianalisis sendiri-sendiri, sehingga R<sub>rw</sub>, R<sub>ix</sub>, R<sub>base</sub>, C<sub>int</sub>, dan C<sub>sf</sub> dihitung di dalam blok dan tidak digabung lintas _query_. Kedua, tidak ada rata-rata atau pengujian lintas _query_, sehingga tidak ada klaim tentang populasi _query_ TPC-H. Ketiga, perbedaan antar-_query_ hanya dilaporkan deskriptif, bukan sebagai efek faktor.

# 3.2.3 Variabel Penelitian

Faktor, level, dan variabel respons penelitian disajikan pada Tabel 3.5.

Tabel 3.5 Faktor, Level, dan Variabel Respons

| **Kelompok**          | **Variabel**                                                                                                          | **Level / nilai**                      | **Definisi** |
| --------------------- | --------------------------------------------------------------------------------------------------------------------- | -------------------------------------- | ------------ |
| Faktor                | Bentuk SQL                                                                                                            | O, R                                   | Tabel 2.6    |
| Faktor                | Level indeks                                                                                                          | I0, I1, I2                             | Tabel 2.6    |
| Faktor                | Skala data                                                                                                            | SF1, SF10                              | Tabel 2.6    |
| Blok                  | Query                                                                                                                 | Q2, Q17, Q20                           | Tabel 2.6    |
| Respons utama         | Execution time                                                                                                        | Median dan rentang eksekusi terukur    | Tabel 2.7    |
| Respons pendukung     | Planning time, execution plan, buffer statistics                                                                      | Per kondisi                            | Tabel 2.7    |
| Respons tambahan      | Ukuran indeks, waktu pembuatan indeks                                                                                 | Per level indeks dan skala             | Tabel 2.7    |
| Respons turunan       | R<sub>rw</sub>, R<sub>ix</sub>, R<sub>base</sub>, C<sub>int</sub>, C<sub>sf</sub>                                     | Rasio antar-kondisi                    | Tabel 2.8    |
| Verifikasi dan status | Kesetaraan hasil; status penyelesaian                                                                                 | Setara/tidak setara; selesai/tersensor | Tabel 2.7    |
| Variabel kontrol      | Versi DBMS, data dan parameter query, statistik tabel, konfigurasi server, kondisi cache, konkurensi, perangkat keras | Nilai pada Subbab 3.4                  | Subbab 2.5.4 |

Biaya indeks adalah atribut level indeks dan skala, bukan atribut kondisi, karena himpunan indeks dibuat pada tingkat basis data dan dipakai bersama oleh ketiga _query_. Biaya itu dilaporkan per level dan skala, dan tidak dialokasikan ke satu _query_ tertentu.

Indikator turunan dihitung pada pasangan kondisi yang hanya berbeda pada satu faktor (Tabel 3.6). Pasangan R<sub>base</sub> membandingkan setiap kondisi dengan _baseline_ O–I0 pada _query_ dan skala yang sama.

Tabel 3.6 Struktur Perbandingan Indikator Turunan

| **Indikator**    | **Pasangan yang dibandingkan**                                                      | **Jumlah pasangan** |
| ---------------- | ----------------------------------------------------------------------------------- | ------------------- |
| R<sub>rw</sub>   | O vs R pada query, level, dan skala yang sama                                       | 18                  |
| R<sub>ix</sub>   | I0 vs Iℓ (ℓ ∈ {1, 2}) pada query, bentuk, dan skala yang sama                       | 24                  |
| R<sub>base</sub> | O–I0 vs setiap kondisi lain pada query dan skala yang sama                          | 30                  |
| C<sub>int</sub>  | R<sub>rw</sub> pada Ik (I1, I2) vs R<sub>rw</sub> pada I0                           | 12                  |
| C<sub>sf</sub>   | Indikator pada SF10 vs SF1 (9 R<sub>rw</sub>, 12 R<sub>ix</sub>, 6 C<sub>int</sub>) | 27                  |

# 3.2.4 Batas Inferensi

Kesimpulan penelitian hanya berlaku pada konfigurasi yang diuji, yaitu PostgreSQL 18.6, satu mesin, beban kerja turunan TPC-H, tiga _query_ (Q2, Q17, dan Q20), satu set parameter validasi TPC-H 3.0.1 untuk setiap _query_, kondisi _warm cache_, dan satu sesi tanpa konkurensi (A1, A2, A5 pada Tabel 3.2). Hasil tidak digeneralisasi ke _query_, DBMS, atau beban kerja lain. Bentuk R menulis ulang _query_ melampaui modifikasi minor dan level I2 melampaui batas indeks spesifikasi TPC-H \[17\], sehingga hasilnya dilaporkan sebagai beban kerja turunan TPC-H, bukan hasil TPC-H resmi. Penelitian ini tidak merumuskan hipotesis statistik. Klasifikasi perubahan _execution time_ sebagai melampaui atau tidak melampaui variasi pengukuran memakai pita variasi dari pilot (Subbab 3.6 dan 3.7). Hasil negatif, tidak konsisten, atau berupa _trade-off_ diperlakukan sebagai temuan yang sah.

# 3.3 Data, Sampling, dan Partisipan

# 3.3.1 Partisipan dan Sumber Data

Penelitian ini tidak melibatkan partisipan manusia dan tidak memakai data pribadi maupun data operasional. Seluruh data bersifat sintetis dan dibangkitkan oleh dbgen dari paket TPC-H _Tools_ 3.0.1 \[17\] tanpa modifikasi kode sumber. Nomor versi internal dbgen tercatat 3.0.0 _build_ 0 dan alat dibangun dalam konfigurasi _Debug_. Kesesuaian data diperiksa melalui jumlah baris (Tabel 2.3) dan pencocokan keluaran validasi spesifikasi. Hasil dilaporkan sebagai beban kerja turunan TPC-H, bukan hasil TPC-H resmi, karena bentuk R menulis ulang _query_ melampaui modifikasi minor yang dibolehkan spesifikasi, level indeks I2 melampaui batas pembuatan indeks pada spesifikasi (klausa 1.5.7), dan pengujian lain pada spesifikasi, seperti fungsi _refresh_, tidak dijalankan \[17\].

# 3.3.2 Populasi, Sampel, dan Justifikasi

Populasi penelitian adalah ruang beban kerja turunan TPC-H, yaitu 22 _query_ pada skema delapan tabel di berbagai skala \[17\]. Sampelnya adalah tiga _query_ (Q2, Q17, Q20) dan dua skala (SF1, SF10) yang dipilih secara purposif menurut kriteria pada Subbab 2.3, bukan secara acak. Dengan jumlah kondisi yang tetap (36; Tabel 3.4), penelitian ini tidak mengestimasi parameter populasi, sehingga ukuran sampel dan _power analysis_ tidak dihitung. Dasar lainnya adalah bahwa penelitian ini tidak merumuskan hipotesis statistik (Subbab 3.2.4).

Kecukupan data ditentukan oleh jumlah pengulangan per kondisi, karena replikasi diperlukan untuk memperkirakan variasi pengukuran \[32\]. Nilai awalnya adalah _warm-up_ yang diulang sampai stabil (Subbab 3.6.4) dan 5 eksekusi terukur, dengan 3 eksekusi bila waktu _warm-up_ pertama melebihi 10 menit dan 1 bila tersensor. Pilot memvalidasi nilai ini pada G3. Bila pilot menunjukkan variasi yang terlalu lebar untuk menetapkan batas variasi pengukuran, sumber variasi ditelusuri dan δ ditetapkan menurut aturan Subbab 3.6.6. Setelah G3, perubahan dicatat sebagai penyimpangan protokol (Subbab 3.6).

# 3.3.3 Pembangkitan, Pemuatan, dan Verifikasi Data

Data dibangkitkan sekali untuk setiap skala dan dipakai oleh seluruh kondisi pada skala tersebut. Basis data tidak dibangkitkan ulang antarkondisi. Yang berubah hanya himpunan indeks (Subbab 3.2.2). Dataset SF0.1 dibangkitkan dan diverifikasi dengan prosedur yang sama, tetapi hanya dipakai pada validasi ekuivalensi (G1), bukan pada pilot atau pengukuran. Prosedurnya sebagai berikut (Gambar 3.3).

Gambar 3.3 Alur Pembangkitan, Pemuatan, dan Verifikasi Data

1. dbgen dijalankan untuk SF1 dan SF10 dengan perintah dan parameter yang dicatat pada berkas log bersama versi alat, menghasilkan berkas _.tbl_ untuk delapan tabel. Determinisme pembangkitan diperiksa dengan membangkitkan ulang SF1 dan membandingkan hash SHA-256 kedua keluaran.
2. _Hash_ setiap berkas keluaran dicatat dengan SHA-256 pada _manifest repository_ (Subbab 3.4.6).
3. Skema dan _primary key_ dibuat (Lampiran A.2).
4. Data dimuat ke basis data terpisah per skala (skrip pemuatan pada repositori, Subbab 3.4.6).
5. _Foreign key_ ditambahkan setelah pemuatan. Karena spesifikasi mensyaratkan bahwa bila satu FK didefinisikan maka seluruh FK yang tercantum harus didefinisikan \[17\], jumlahnya sepuluh (klausa 1.4.2.3; Lampiran A.3).
6. Statistik _planner_ diperbarui dengan VACUUM (ANALYZE) (Lampiran A, berkas A.6). Prosedur final pada Subbab 3.6.
7. Verifikasi dan bukti: (a) jumlah baris setiap tabel (SELECT count(\*)) dibandingkan Tabel 2.3 dan disimpan sebagai log; (b) sepuluh FK diperiksa melalui katalog pg_constraint dan dicatat; (c) I0 diperiksa melalui pg_indexes dengan hasil tepat 8 indeks dan daftarnya disimpan; (d) hash berkas data tercatat pada _manifest_; (e) parameter _query_ tersimpan pada berkas parameter yang berhash.

Kriteria lulus verifikasi adalah jumlah baris yang tepat sesuai skala, mengikuti klausa 1.5.3 \[17\] (Tabel 2.3). Jumlah baris LINEITEM bukan kelipatan tepat dari SF sehingga nilai tepatnya diambil dari spesifikasi dan hasil pembangkitan. Basis data baru dipakai setelah lulus verifikasi (G0).

# 3.3.4 Parameter _Query_ serta Inklusi dan Eksklusi

Setiap _query_ dijalankan menggunakan satu set nilai parameter validasi yang ditetapkan dalam spesifikasi TPC-H 3.0.1 (Tabel 3.7). Nilai tersebut dipilih agar hasil eksekusi bentuk SQL asli dapat dicocokkan dengan keluaran validasi yang disediakan spesifikasi pada basis data kualifikasi. Penggunaan satu set parameter yang tetap juga menghindari pemilihan parameter berdasarkan hasil performa eksperimen. Nilai parameter yang sama diterapkan pada bentuk SQL asli (O) dan bentuk hasil _rewriting_ (R), serta dipertahankan pada skala SF1 dan SF10. Parameter yang dibangkitkan secara acak oleh QGEN tidak digunakan dalam eksperimen utama. Untuk validasi ekuivalensi (G1), selain set parameter validasi dipakai dua set parameter tambahan pada SF0.1. Kedua set ditetapkan sebelum G1 dijalankan, tidak dipakai pada pilot maupun eksperimen utama, dan dicatat pada Lampiran C.1. Dengan demikian, parameter _query_ diperlakukan sebagai variabel kontrol yang nilainya ditetapkan sebelum validasi dan tidak diubah selama eksperimen.

Tabel 3.7 Nilai Parameter Validasi TPC-H 3.0.1 \[17\]

| **Query** | **Parameter**       | **Nilai**                  | **Klausa** |
| --------- | ------------------- | -------------------------- | ---------- |
| Q2        | SIZE; TYPE; REGION  | 15; BRASS; EUROPE          | 2.4.2.4    |
| Q17       | BRAND; CONTAINER    | Brand#23; MED BOX          | 2.4.17.4   |
| Q20       | COLOR; DATE; NATION | forest; 1994-01-01; CANADA | 2.4.20.4   |

Definisi fungsional Q2, Q17, dan Q20 pada spesifikasi TPC-H 3.0.1 digunakan sebagai acuan penyusunan bentuk SQL asli (O). Definisi tersebut diimplementasikan dalam sintaks yang dapat dieksekusi oleh PostgreSQL 18.6 tanpa mengubah fungsi dan hasil yang disyaratkan. Bentuk SQL hasil _rewriting_ (R) kemudian disusun melalui transformasi terhadap bentuk O dengan mempertahankan kesetaraan semantik. Setiap _query_ memiliki sepasang berkas SQL, yaitu bentuk O dan R, sehingga keseluruhan terdapat enam berkas SQL yang disimpan dalam repositori penelitian. Nilai parameter disediakan secara konsisten melalui konfigurasi yang sama untuk kedua bentuk _query_. Seluruh berkas SQL dan konfigurasi parameter dibekukan sebelum pelaksanaan pilot dan eksperimen utama. Rincian validasi kesetaraan kedua bentuk _query_ dijelaskan pada Subbab 3.6.3. Bentuk O mengikuti teks spesifikasi dengan dua penyesuaian sintaks minor untuk PostgreSQL: pembatasan 100 baris pada Q2 ditulis dengan LIMIT 100, dan ekspresi tanggal pada Q20 ditulis DATE '1994-01-01' + INTERVAL '1 year'. Keduanya termasuk modifikasi minor yang dibolehkan spesifikasi (klausa 2.2.3.3) \[17\].

Kriteria inklusi dan eksklusi disajikan pada Tabel 3.8. Nilai ekstrem tanpa gangguan teknis tidak dibuang, dan kondisi yang buruk tidak dikeluarkan dari analisis.

Tabel 3.8 Kriteria Inklusi dan Eksklusi

| **Kategori**                        | **Kriteria**                                   | **Perlakuan**                                       |
| ----------------------------------- | ---------------------------------------------- | --------------------------------------------------- |
| Eksekusi terukur normal             | Selesai sebelum timeout; hasil O/R lulus G1    | Dipakai dalam analisis                              |
| Eksekusi tersensor                  | Mencapai timeout (nilai awal 60 menit)         | Dilaporkan sebagai batas bawah, bukan angka         |
| Eksekusi gagal teknis               | Galat DBMS atau gangguan lingkungan terdeteksi | Dicatat, tidak dihitung, dan diulang                |
| Nilai ekstrem tanpa gangguan teknis | Tidak ada indikasi gangguan                    | Tetap dipakai; ringkasan memakai median dan rentang |

# 3.4 Instrumentasi dan Lingkungan Penelitian

# 3.4.1 Perangkat Keras dan Sistem Operasi

Seluruh eksperimen dijalankan pada satu laptop tanpa mesin lain. Spesifikasi perangkat keras dan sistem operasinya disajikan pada Tabel 3.9.

Tabel 3.9 Spesifikasi Perangkat Keras dan Sistem Operasi

| **Komponen**   | **Spesifikasi**                                                                              |
| -------------- | -------------------------------------------------------------------------------------------- |
| Prosesor       | Intel Core i5-10300H; 4 inti, 8 thread; frekuensi dasar 2,5 GHz, turbo hingga 4,5 GHz \[37\] |
| Memori         | 8 GB (7,84 GB dapat digunakan)                                                               |
| Penyimpanan    | SSD 477 GB KINGSTON OM8PCP3512F-AB; antarmuka NVMe                                           |
| Sistem operasi | Windows 10 Home Single Language, versi 22H2                                                  |

Spesifikasi turbo 4,5 GHz adalah spesifikasi perangkat; selama eksperimen _Turbo Boost_ dinonaktifkan (Tabel 3.13).

# 3.4.2 Perangkat Lunak

Perangkat lunak yang digunakan beserta versi dan fungsinya disajikan pada Tabel 3.10.

Tabel 3.10 Perangkat Lunak

| **Perangkat lunak**                  | **Versi**                                                                                                                      | **Fungsi**                                  |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------- |
| PostgreSQL                           | 18.6 \[21\], \[22\]; versi terpasang diverifikasi dengan SELECT version() dan SHOW server_version pada G0 dan dicatat pada log | DBMS objek penelitian                       |
| psql                                 | Bawaan paket PostgreSQL 18.6; keluaran psql --version dicatat                                                                  | Klien eksekusi query dan DDL                |
| dbgen dan qgen                       | Paket TPC-H _Tools_ 3.0.1 \[17\]; versi internal dbgen 3.0.0 _build_ 0 (Tabel A.1)                                             | Pembangkit data dan teks query (Subbab 3.3) |
| Bahasa skrip                         | Python 3.10.1                                                                                                                  | Orkestrasi eksekusi dan pengumpulan data    |
| Git                                  | 2.34.1.windows.1                                                                                                               | Pengendali versi skrip dan data mentah      |
| Alat pemantau suhu dan frekuensi CPU | HWiNFO V8.60-6120 dengan log CSV interval 1 detik                                                                              | Deteksi thermal throttling                  |

Lapisan lingkungan eksperimen ditunjukkan pada Gambar 3.4.

Gambar 3.4 Lapisan Lingkungan Eksperimen

# 3.4.3 Konfigurasi Server

Prinsip konfigurasi:

1. Satu konfigurasi dipakai untuk seluruh 36 kondisi, tanpa _tuning_ per kondisi
2. Parameter yang memengaruhi pemilihan _plan_ dipertahankan bawaan, kecuali ukuran memori yang menyesuaikan perangkat keras serta jit dan autovacuum yang dinonaktifkan untuk pengendalian pengukuran.
3. Konfigurasi dikunci pada G3, dan perubahan sesudahnya dicatat sebagai penyimpangan protokol (Subbab 3.6).

Nilai efektif seluruh parameter dicatat melalui SHOW ALL dan opsi SETTINGS pada EXPLAIN. Basis data memakai _encoding_ UTF8 dan kolasi bawaan instalasi Windows, English_Indonesia.1252. Parameter server yang dipakai pada seluruh eksperimen disajikan pada Tabel 3.11.

Tabel 3.11 Parameter Server

| **Parameter**                   | **Nilai**                                           | **Dasar**                                                                                                                                                                                                                                        |
| ------------------------------- | --------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| shared_buffers                  | 1 GB                                                | Semula 2 GB (sekitar 25% memori, panduan dokumentasi; bawaan 128 MB \[38\]. Diturunkan menjadi 1 GB, di bawah panduan tersebut, setelah uji diagnostik pada satu kondisi SF10 menunjukkan _warm-up_ tidak stabil pada 2 GB dan stabil pada 1 GB. |
| work_mem                        | 64 MB                                               | Bawaan 4 MB; penggunaan total dapat beberapa kali nilai ini karena dipakai per operasi dan per proses \[38\]                                                                                                                                     |
| hash_mem_multiplier             | Bawaan (2,0)                                        | Operasi hash memakai work_mem dikali pengali ini \[38\]                                                                                                                                                                                          |
| maintenance_work_mem            | 1 GB                                                | Dipakai CREATE INDEX, VACUUM, dan ADD FOREIGN KEY \[38\]; sama untuk semua level agar waktu pembuatan indeks sebanding                                                                                                                           |
| effective_cache_size            | 4 GB                                                | Estimasi cache yang tersedia bagi planner, sekitar setengah memori                                                                                                                                                                               |
| max_parallel_workers_per_gather | Bawaan (2)                                          | Dipertahankan bawaan agar eksekusi paralel tidak diubah; nilai efektif dikonfirmasi dengan SHOW pada G0, dan perubahan sesudah G3 dicatat sebagai penyimpangan protokol (Subbab 3.6).                                                            |
| random_page_cost                | Bawaan (4,0)                                        | Parameter planner; sensitivitasnya dibahas sebagai keterbatasan (Subbab 3.8)                                                                                                                                                                     |
| jit                             | off                                                 | Menghindari diskontinuitas akibat kompilasi yang dipicu oleh ambang biaya yang berubah antarlevel indeks                                                                                                                                         |
| io_method, io_workers           | Bawaan PostgreSQL 18: worker, 3 \[38\]              | io_uring bergantung pada Linux sehingga tidak tersedia di Windows                                                                                                                                                                                |
| effective_io_concurrency        | Bawaan PostgreSQL 18                                | Nilai diverifikasi dengan SHOW pada G0                                                                                                                                                                                                           |
| autovacuum                      | off sejak pilot                                     | Beban kerja hanya-baca; statistik diperbarui manual                                                                                                                                                                                              |
| statement_timeout               | 60 menit pada sesi pengukuran; server 0             | Server tetap 0 agar CREATE INDEX, VACUUM, dan validasi tidak terpotong; pembatalan dicatat sebagai data tersensor                                                                                                                                |
| track_io_timing                 | off pada eksekusi waktu; on pada satu eksekusi plan | Pengukuran waktu I/O hanya tersedia bila diaktifkan \[9\]                                                                                                                                                                                        |

# 3.4.4 Instrumen Ukur

Instrumen dan indikator yang diukur disajikan pada Tabel 3.12.

Tabel 3.12 Instrumen dan Indikator yang Diukur

| **Indikator**               | **Instrumen**                                                                                       | **Keterangan**                                                                                                                                                |
| --------------------------- | --------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Execution time              | EXPLAIN (ANALYZE, BUFFERS, TIMING OFF, FORMAT JSON)                                                 | Waktu seluruh pernyataan tetap diukur walau pengukuran per simpul dimatikan \[9\]; hasil tidak dikirim ke klien sehingga waktu transmisi tidak termasuk \[9\] |
| Planning time               | Bidang Planning Time pada keluaran yang sama                                                        | Ringkasan disertakan secara bawaan bersama ANALYZE \[9\]                                                                                                      |
| Execution plan              | EXPLAIN (ANALYZE, BUFFERS, SETTINGS, FORMAT JSON) pada satu eksekusi terpisah dengan timing menyala | Pengukuran waktu per simpul dapat menambah beban pembacaan jam sistem \[9\], \[27\], sehingga tidak dipakai untuk waktu utama                                 |
| Buffer statistics           | Opsi BUFFERS                                                                                        | PostgreSQL 18 menyertakannya bersama ANALYZE secara bawaan \[9\]; tetap ditulis eksplisit pada skrip                                                          |
| Ukuran indeks               | pg_relation_size, pg_indexes_size \[31\]                                                            | Dilaporkan per level dan skala (Lampiran B)                                                                                                                   |
| Waktu pembuatan indeks      | timing pada psql                                                                                    | Per berkas B.2 dan B.3 untuk setiap skala                                                                                                                     |
| Integritas dan kardinalitas | Lampiran A.7                                                                                        | Subbab 3.3                                                                                                                                                    |
| Kesetaraan hasil            | EXCEPT ALL dua arah                                                                                 | Lampiran C                                                                                                                                                    |
| Kondisi termal              | Alat pemantau suhu dan frekuensi                                                                    | Subbab 3.4.5                                                                                                                                                  |

# 3.4.5 Kontrol Lingkungan

Variabel kontrol lingkungan dan cara pengendaliannya disajikan pada Tabel 3.13.

Tabel 3.13 Variabel Kontrol dan Cara Pengendaliannya

| **Variabel**                       | **Nilai dan cara kontrol**                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| ---------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Versi DBMS                         | PostgreSQL 18.6, tidak diperbarui selama eksperimen                                                                                                                                                                                                                                                                                                                                                                                                         |
| Data dan parameter query           | Hash berkas data dan satu set parameter validasi (Subbab 3.3)                                                                                                                                                                                                                                                                                                                                                                                               |
| Statistik tabel                    | VACUUM (ANALYZE) setelah pemuatan dan setiap pergantian level indeks (Subbab 3.6)                                                                                                                                                                                                                                                                                                                                                                           |
| Konfigurasi server                 | Tabel 3.11, dikunci pada G3                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| Kondisi cache                      | Warm cache dengan warm-up berulang sampai stabil (Subbab 3.6.4); layanan di-restart pada awal setiap blok skala dan level (Subbab 3.6.5)                                                                                                                                                                                                                                                                                                                    |
| Konkurensi                         | Satu sesi; tidak ada koneksi lain                                                                                                                                                                                                                                                                                                                                                                                                                           |
| Daya dan OS                        | Adaptor AC terpasang selama seluruh sesi; skema daya _High performance_ dengan _Turbo Boost_ dinonaktifkan pada sumber AC (PERFBOOSTMODE 0), kondisi prosesor maksimum 100%, kebijakan pendinginan sistem aktif; nilai skema diperiksa dengan powercfg /qh pada awal setiap sesi dan dicatat pada RUN_LOG; frekuensi inti tetap ≈ 2,5 GHz, diverifikasi pada log HWiNFO setiap blok; mode tidur dan hibernasi nonaktif; pembaruan Windows ditunda selama G4 |
| Proses latar                       | Aplikasi lain ditutup; perlindungan waktu nyata Microsoft Defender dinonaktifkan selama sesi pengukuran dan statusnya diperiksa dengan Get-MpComputerStatus pada awal setiap sesi serta dicatat pada RUN_LOG; mesin antivirus tetap aktif sehingga pemindaian terjadwal tidak dapat dikesampingkan; beban CPU tak dikenal yang teramati pada log HWiNFO dicatat sebagai pengamatan                                                                          |
| Pemeriksaan pra-blok dan _restart_ | _Precheck_ (waktu, _boot_ terakhir, memori, Defender, PERFBOOSTMODE, layanan, parameter server, _hash runner_, _commit_, proses terbesar) dijalankan dan disimpan per blok; layanan di-_restart_ hanya oleh _runner_; _restart_ di luar _runner_ dicatat dan blok yang terkena dinilai melanggar kontrol lingkungan (Subbab 3.6.4 kriteria 3).                                                                                                              |
| Termal                             | Laptop pada permukaan datar dengan ventilasi baik; suhu dan frekuensi CPU dipantau; eksekusi dengan indikasi _throttling_ diulang (kriteria pada Subbab 3.6.4); frekuensi tetap tanpa _turbo_ adalah kontrol utama termal                                                                                                                                                                                                                                   |
| Ruang disk                         | Ruang kosong minimum ditetapkan sebelum G0, karena SF10 melebihi memori dan menambah ukuran indeks                                                                                                                                                                                                                                                                                                                                                          |

_Turbo Boost_ dinonaktifkan karena pada pilot beban paralel pada frekuensi turbo (≈ 4,2 GHz) menaikkan suhu inti hingga 97 °C dan memicu _thermal throttling_ pada eksekusi Q17 bentuk R; pembatasan kondisi prosesor maksimum 99% tidak mengubah frekuensi. Konsekuensinya, waktu absolut lebih lambat dibanding konfigurasi normal (Subbab 3.8.3).

# 3.4.6 Struktur Repositori

Struktur direktori repositori penelitian ditunjukkan pada Gambar 3.5.

Gambar 3.5 Struktur Repositori

Repositori memuat skrip, berkas SQL beku, DDL, _manifest_ _hash_, dan data mentah hasil pengukuran. Berkas data dbgen (.tbl) tidak disimpan di repositori karena ukurannya (_lineitem_ SF10 sekitar 7,8 GB; Tabel A.5). Berkas itu dapat dibangkitkan ulang dengan perintah dan parameter yang dicatat, dan diverifikasi dengan _hash_ SHA-256 pada _manifest_. Biner dan kode sumber dbgen tidak disertakan (ketentuan lisensi alat TPC perlu dicek); sumber unduhan dan _hash_ biner dicatat. Tautan repositori dicantumkan pada naskah akhir. Platform penyimpanan adalah GitHub.

# 3.5 Kerangka dan Arsitektur Eksperimen

Subbab ini menguraikan kerangka eksperimen yang diusulkan beserta rasionalnya. Kerangka ini bukan algoritma optimasi, sistem rekomendasi, atau kerangka keputusan baru. Kontribusinya berupa rancangan perlakuan dan arsitektur eksekusi yang terkontrol, sehingga pengaruh _rewriting_, _indexing_, dan interaksinya dapat diamati secara terpisah dan direplikasi.

# 3.5.1 Arsitektur Kerangka

Kerangka terdiri atas enam komponen yang dihubungkan secara berurutan (Gambar 3.6). Tiap komponen diikat oleh gerbang prosedur (Subbab 3.6).

1. Data: dbgen 3.0.1 menghasilkan data sintetis, dimuat ke satu basis data per skala (SF1 dan SF10); Subbab 3.3, G0.
2. Pembentuk level indeks: membuat himpunan indeks secara kumulatif I0 → I1 → I2 pada basis data yang sama (Lampiran B), dan mengukur ukuran serta waktu pembuatan indeks.
3. Bentuk SQL: pasangan O dan R untuk Q2, Q17, dan Q20 (Lampiran C).
4. Pemeriksa ekuivalensi: membandingkan hasil O dan R sebelum R diizinkan masuk ke eksperimen (G1).
5. Pelaksana: menjalankan setiap kondisi menurut protokol dan lingkungan terkunci (Subbab 3.4 dan 3.6; G3 dan G4).
6. Penyimpan data mentah: menyimpan keluaran EXPLAIN, ukuran indeks, waktu pembuatan indeks, dan _hash_ (repositori; Subbab 3.4.6), yang kemudian dianalisis (Subbab 3.7; G5).

Pemisahan ini disengaja. Level indeks dibentuk di tingkat basis data, bentuk SQL dibekukan sebagai berkas, dan pelaksana hanya mengeksekusi pasangan (bentuk, level) tanpa mengubah keduanya, sehingga setiap perbedaan hasil dapat ditelusuri ke satu faktor.

Gambar 3.6 Arsitektur Kerangka Eksperimen

# 3.5.2 Rasional Teoritis

Rasional kerangka mengikuti relasi konseptual pada Subbab 2.4.4 yaitu bentuk SQL memengaruhi struktur _plan_, strategi _indexing_ memengaruhi metode akses pada _plan_, dan _plan_ bersama data menentukan _execution time_, _planning time_, dan _buffer statistics_. Arah pengaruh tidak diasumsikan. Kerangka dirancang agar tiap faktor dimanipulasi sendiri-sendiri. R mengubah apa yang diminta kepada _planner_, level indeks mengubah akses yang tersedia baginya, dan skala mengubah volume data. Rancangan faktorial penuh (Subbab 3.2.2) memungkinkan interaksi antar-faktor diperoleh.

Tiga prinsip menjaga kerangka tetap objektif:

1. A priori dan mekanis. Himpunan indeks dan bentuk R ditetapkan dengan aturan eksplisit dan dikunci sebelum pilot, sehingga kondisi tidak dipilih karena hasilnya.
2. Representatif tetapi minimal. Indeks hanya menyasar atribut korelasi, filter, dan _foreign_ _key_ pada Tabel 2.2, dan R hanya mengubah bentuk tanpa penalaan manual.
3. Isolasi. Setiap perbandingan indikator turunan hanya berbeda pada satu faktor (Tabel 3.6).

# 3.5.3 Rancangan Level Indeks

Level I0 hanya berisi indeks _primary key_ (8 indeks). Level I1 dan I2 dibentuk menurut aturan berikut: hanya tabel yang diakses ketiga _query_; kolom FK atau korelasi untuk I1; kolom yang sudah menjadi kolom awal indeks I0 tidak diindeks lagi; dan I2 berupa indeks komposit atau _covering_ yang kunci kolomnya tidak identik dengan indeks yang sudah ada. Seluruh indeks bertipe B-tree.

I1 hanya memuat indeks B-tree pada kolom foreign key tunggal sehingga memenuhi batas pembuatan struktur bantu dalam Klausa 1.5.7 spesifikasi TPC-H. Sebaliknya, indeks tambahan pada I2 berada di luar batas tersebut. Pelanggaran terjadi karena beberapa indeks menggunakan kolom yang bukan _primary key_, _foreign key_, atau bertipe tanggal sebagai kolom kunci, menggabungkan kelompok kolom yang berbeda dalam satu instruksi pembuatan indeks, serta menyertakan kolom tambahan melalui INCLUDE yang tidak termasuk kolom yang diizinkan untuk dimaterialisasi. Oleh karena itu, I2 diperlakukan sebagai konfigurasi indeks eksperimental di luar batas indeks TPC-H. Hasil pengujian pada konfigurasi tersebut dilaporkan sebagai evaluasi beban kerja turunan TPC-H, bukan sebagai hasil TPC-H resmi. Status beban kerja turunan TPC-H berlaku bagi seluruh hasil penelitian, bukan hanya pada I2, karena bentuk R juga melampaui modifikasi minor _query_. Indeks yang ditambahkan pada setiap level beserta dasar pemilihannya disajikan pada Tabel 3.14.

Tabel 3.14 Indeks Tambahan per Level

| **Level** | **Penambahan**                                                                                                                                                                                                                                                                                 | **Jumlah kumulatif** | **Dasar pemilihan**                                                                                                                                                                                                   |
| --------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| I0        | Delapan indeks PK: region, nation, part, supplier, partsupp, customer, orders, lineitem                                                                                                                                                                                                        | 8                    | Skema dasar TPC-H; baseline                                                                                                                                                                                           |
| I1        | Lima indeks B-tree satu kolom: nation(n_regionkey), supplier(s_nationkey), partsupp(ps_suppkey), lineitem(l_partkey), lineitem(l_suppkey)                                                                                                                                                      | 13                   | Kolom FK atau korelasi pada tabel yang diakses Q2, Q17, dan Q20 yang belum menjadi kolom awal indeks I0; l_partkey dan l_suppkey adalah kolom korelasi pada subquery Q17 dan Q20                                      |
| I2        | Empat indeks komposit atau covering: lineitem(l_partkey, l_suppkey, l_shipdate) INCLUDE (l_quantity, l_extendedprice); part(p_brand, p_container) INCLUDE (p_partkey); part(p_size) INCLUDE (p_partkey, p_type, p_mfgr); partsupp(ps_partkey) INCLUDE (ps_suppkey, ps_supplycost, ps_availqty) | 17                   | Mendukung predikat filter, korelasi, dan agregasi pada Q17 (lineitem, part), Q2 (part, partsupp), dan Q20 (lineitem, partsupp), sehingga index-only scan mungkin dipilih planner; manfaatnya diuji, bukan diasumsikan |

Tabel customer dan orders tidak mendapat indeks tambahan karena tidak diakses oleh ketiga _query._ Total indeks: I0 = 8, I1 = 13, I2 = 17. Tumpang tindih awalan antara ix1_lineitem_partkey dan ix2_lineitem_ps_cover, serta antara PK partsupp dan ix2_partsupp_cover, merupakan konsekuensi level kumulatif. Keduanya disengaja dan dilaporkan, bersama ukuran seluruh indeks.

# 3.5.4 Rancangan Bentuk R

R adalah _decorrelation_ mekanis: subquery skalar berkorelasi dengan agregat diganti dengan tabel turunan (_derived table_) yang dikelompokkan menurut atribut korelasi, lalu di-JOIN-kan ke _query_ luar. Pola ini dibahas pada penelitian tentang penghilangan korelasi dengan GROUP BY dan JOIN \[11\] dan pada mekanisme _decorrelation_ di dalam _optimizer_ \[6\], \[32\]. Penelitian ini menguji penulisan eksplisit pada tingkat SQL, bukan mekanisme _optimizer_ itu. Karena menulis ulang struktur _query_, R melampaui modifikasi minor yang dibolehkan spesifikasi \[17\].

Beberapa keputusan rancangan R:

1. Tabel turunan, bukan CTE. Tabel turunan digunakan sebagai representasi agregasi yang telah dikelompokkan menurut atribut korelasi. CTE tidak digunakan untuk menghindari variasi perilaku _inline_ dan materialisasi akibat jumlah rujukan serta opsi yang diberikan.
2. **Pemeliharaan predikat asli.** Seluruh predikat yang merupakan bagian dari _subquery_ asli tetap dipertahankan pada tabel turunan yang bersangkutan. Sebagai contoh, batas rentang tanggal pada _subquery_ Q20 tetap diterapkan sebelum agregasi lineitem. Predikat milik _query_ luar tidak diduplikasi atau didorong ke dalam tabel turunan sebagai optimasi tambahan. Dengan demikian, transformasi hanya mengubah struktur korelasi tanpa memperluas atau mempersempit cakupan data yang dihitung.
3. **Pemeliharaan semantik _semi-join_.** Khusus Q20, transformasi diterapkan pada _subquery_ skalar berkorelasi yang menghitung 0,5 × SUM(l_quantity). Predikat IN pada partsupp–part dan supplier–partsupp diubah menjadi JOIN dengan eliminasi duplikat (SELECT DISTINCT ps_suppkey) pada tabel turunan, sehingga pemasok yang memenuhi syarat melalui lebih dari satu baris partsupp tetap muncul satu kali sesuai semantik IN (Tabel 2.4). Kesetaraan ini diuji pada kasus data mini (Subbab 3.6.3).
4. **Perbaikan tidak diasumsikan.** Penggunaan tabel turunan pada bentuk R dapat menyebabkan agregasi terhadap data dalam cakupan yang lebih luas sebelum proses JOIN. Dampaknya terhadap _execution time_, execution plan, dan _buffer statistics_ diukur secara empiris, bukan diasumsikan memberikan peningkatan performa.

Rancangan bentuk R untuk setiap _query_ disajikan pada Tabel 3.15.

Tabel 3.15 Rancangan Bentuk R per Query

| **Query** | **Subquery berkorelasi**                                           | **Transformasi pada R**                                                                                                                                                                                                                                                                            | **Titik rawan (Tabel 2.4)**                                                                                                 |
| --------- | ------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| Q2        | MIN(ps_supplycost) berkorelasi pada p_partkey                      | Tabel turunan MIN per ps_partkey (wilayah target), di-JOIN pada kunci dan biaya                                                                                                                                                                                                                    | Biaya minimum seri tetap terbawa; pembatasan 100 baris sama                                                                 |
| Q17       | AVG(l_quantity) berkorelasi pada l_partkey                         | Tabel turunan 0,2 × AVG per l_partkey, di-JOIN pada p_partkey                                                                                                                                                                                                                                      | Satu baris per kunci agar tidak menggandakan                                                                                |
| Q20       | SUM(l_quantity) berkorelasi pada pasangan (ps_partkey, ps_suppkey) | Agregasi lineitem pada rentang tanggal asli menjadi tabel turunan yang dikelompokkan menurut (l_partkey, l_suppkey), di-JOIN ke partsupp dan part pada kedua atribut korelasi. Predikat IN diubah menjadi JOIN dengan SELECT DISTINCT ps_suppkey pada tabel turunan agar pemasok tidak digandakan. | Hasil agregasi harus satu baris per pasangan kunci; semantik IN harus dipertahankan agar tidak menggandakan baris supplier. |

# 3.5.5 Kriteria Kesetaraan Hasil

R sah hanya bila memenuhi seluruh kriteria berikut pada setiap set parameter yang diuji:

1. Jumlah baris O dan R sama.
2. Selisih EXCEPT ALL bernilai nol pada kedua arah.
3. Nama dan tipe kolom sama.
4. Urutan baris sama pada Q2 dan Q20, yang memiliki ORDER BY.
5. Nilai NUMERIC dibandingkan secara eksak.
6. Keluaran O dan R pada parameter validasi cocok dengan keluaran validasi spesifikasi menurut aturan presisi klausa 2.1.3.5 \[17\].

Kegagalan pada satu kriteria membatalkan R untuk _query_ tersebut sampai direvisi, dan revisi mengulang seluruh pemeriksaan. Prosedur tiga lapisnya diuraikan pada Subbab 3.6, dan perubahan bentuk R sesudah G2 dicatat sebagai penyimpangan protokol.

# 3.6 Prosedur Eksperimen dan Validasi

# 3.6.1 Baseline, Perlakuan, dan Pembanding

_Baseline_ penelitian adalah bentuk O pada level I0. Perlakuan terdiri atas _rewriting_ (R), _indexing_ (I1 dan I2), dan gabungan keduanya. Setiap perlakuan dibandingkan dengan _baseline_ pada _query_ dan skala yang sama (R<sub>base</sub>) serta dengan kondisi yang hanya berbeda pada satu faktor (Tabel 3.6). Peran setiap kondisi eksperimen sebagai _baseline_, perlakuan, atau pembanding disajikan pada Tabel 3.16.

Tabel 3.16 Peran Kondisi Eksperimen

| **Peran**                | **Kondisi (bentuk–level)** | **Indikator utama**               |
| ------------------------ | -------------------------- | --------------------------------- |
| Baseline                 | O–I0                       | Pembanding semua kondisi lain     |
| Perlakuan rewriting saja | R–I0                       | R<sub>rw</sub>                    |
| Perlakuan indexing saja  | O–I1, O–I2                 | R<sub>ix</sub>                    |
| Perlakuan gabungan       | R–I1, R–I2                 | R<sub>base</sub>, C<sub>int</sub> |

# 3.6.2 Gerbang Prosedur

Prosedur dibagi menjadi enam gerbang berurutan. Eksperimen utama (G4) hanya dapat dilaksanakan setelah seluruh gerbang sebelumnya, yaitu G0 sampai G3, dinyatakan lulus. Perubahan terhadap himpunan indeks, bentuk R, atau parameter _query_ setelah G2 dinyatakan lulus dicatat sebagai penyimpangan protokol. Perubahan terhadap konfigurasi server dan parameter prosedural setelah G3 dinyatakan lulus juga dicatat sebagai penyimpangan protokol (Subbab 3.6.7). Alur gerbang prosedur ditunjukkan pada Gambar 3.7, dan kriteria lulus setiap gerbang disajikan pada Tabel 3.17.

Gambar 3.7 Alur Gerbang Prosedur Eksperimen

Tabel 3.17 Kriteria Lulus per Gerbang

| **Gerbang**                      | **Kriteria lulus**                                                                                                                                                                                                                                                                                                                      | **Yang dikunci**                                                                 |
| -------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| G0 Lingkungan dan data siap      | PostgreSQL 18.6 berjalan (diverifikasi SELECT version()) dengan konfigurasi Tabel 3.11 dan hasil SHOW ALL tersimpan; _encoding_ dan kolasi basis data tercatat; jumlah baris sesuai Tabel 2.3; 10 FK; I0 = 8 indeks (Lampiran B, B.5); hash berkas data tersimpan; versi alat tercatat; ruang kosong 98,2 GiB ≥ X ≈ 52 GiB (Tabel A.10) | –                                                                                |
| G1 Ekuivalensi SQL lulus         | Tiga lapis validasi lulus untuk Q2, Q17, dan Q20 (Subbab 3.6.3)                                                                                                                                                                                                                                                                         | R sementara                                                                      |
| G2 Desain indeks dikunci         | Lampiran B diuji pada SF1: jumlah indeks 13 dan 17, selisih daftar indeks terhadap Tabel B.1 nol baris pada kedua arah, dan skrip B.4 mengembalikan 8 indeks yang identik dengan keadaan awal; himpunan indeks (Tabel 3.14) dan teks R dibekukan                                                                                        | Himpunan indeks, bentuk R, parameter query                                       |
| G3 Pilot lulus, protokol dikunci | Seluruh kriteria pilot terpenuhi; δ<sub>SF1</sub> dan δ<sub>SF10</sub> dapat ditetapkan dari kondisi pilot yang memenuhi persyaratan jumlah dan cakupan (Subbab 3.6.6); skrip, data mentah, log lingkungan, dan _manifest_ _hash_ tersedia; serta estimasi waktu dan kebutuhan ruang disk dinilai memadai.                              | Tabel 3.18, δ<sub>s</sub>, konfigurasi server, _seed_ dan berkas urutan eksekusi |
| G4 Eksperimen utama              | Seluruh 36 kondisi eksperimen utama memiliki status akhir (selesai, tidak stasioner, atau tersensor); data mentah dan log lingkungan tersimpan serta memiliki hash; pemeriksaan ulang I0 telah dilaksanakan sesuai protokol; dan seluruh penyimpangan protokol tercatat.                                                                | Data mentah                                                                      |
| G5 Analisis                      | Tabel hasil dibangkitkan ulang dari data mentah dengan skrip; klasifikasi dan analisis _execution plan_, _planning time_, dan _buffer statistics_ selesai (Subbab 3.7)                                                                                                                                                                  | –                                                                                |

# 3.6.3 Validasi Ekuivalensi SQL

Validasi memakai tiga lapis dan selesai sebelum pilot. Kriteria kesetaraan mengikuti Subbab 3.5.5.

Lapis 1, kasus batas pada data mini. Satu basis data kecil terpisah (tpch_mini) memuat data buatan yang wajib mencakup: biaya minimum yang seri (Q2); _part_ tanpa pemasok di wilayah target (Q2); part tanpa lineitem (Q17); pasangan partsupp tanpa lineitem pada rentang tanggal (Q20); pemasok yang lolos melalui lebih dari satu pasangan partsupp (Q20); dan hasil kosong. Nilai harapan keluaran O ditetapkan secara manual sebelum validasi dijalankan. Basis data dan skrip pembentuknya tersimpan pada repositori. Kasus hasil kosong diuji dengan menghapus baris lineitem dan partsupp di dalam transaksi yang kemudian dibatalkan (ROLLBACK).

Lapis 2, pembandingan O dan R. Keluaran O dan R dibandingkan dengan EXCEPT ALL dua arah (Lampiran C, C.4) untuk memastikan kedua bentuk menghasilkan _multiset_ yang sama, termasuk jumlah kemunculan setiap baris. Pembandingan memakai berkas SQL yang dibekukan, bukan salinan teks, dan dilengkapi perbandingan keluaran CSV berheader (nama dan tipe kolom, urutan baris, serta nilai eksak) yang _hash_\-nya dicatat. Pembandingan dilakukan pada tiga basis data: (a) SF1 untuk Q2 pada I0; (b) SF1 untuk Q17 dan Q20 pada salinan basis data (tpch_sf1_eq) yang diberi satu indeks sementara, ix1_lineitem_partkey (definisi pada Lampiran B), karena bentuk O kedua _query_ tidak diharapkan selesai pada I0 di SF1: _plan_\-nya memuat _SubPlan_ yang memindai lineitem tanpa indeks untuk setiap baris luar, dan percobaan awal pada I0 dihentikan setelah sekitar tiga jam; dan (c) SF0.1 untuk ketiga _query_, dengan parameter validasi dan dua set parameter tambahan khusus G1 (Lampiran C.1), dengan verifikasi datanya pada Lampiran A.10. Hasil _query_ tidak bergantung pada indeks, sehingga kesetaraan yang diperoleh pada salinan berlaku pada seluruh level. Salinan dibuat dari tpch_sf1 dengan CREATE DATABASE … TEMPLATE, tidak dipakai untuk pengukuran, dan dihapus setelah G1. Pada SF10, pembandingan dilakukan bila kedua bentuk selesai dieksekusi. Bila salah satu tersensor, kesetaraan didukung hasil data mini, SF0.1, dan SF1 dengan asumsi bahwa kesetaraan semantik tidak bergantung pada skala, dan dicatat sebagai keterbatasan validasi.

Lapis 3, pencocokan dengan keluaran validasi. Keluaran O dan R pada parameter validasi dicocokkan dengan keluaran contoh pada klausa 2.4.2.5, 2.4.17.5, dan 2.4.20.5 \[17\] menggunakan aturan presisi klausa 2.1.3.5 \[17\], karena _Appendix_ C spesifikasi hanya tersedia dalam format _machine-readable_ dari TPC. Pencocokan dilakukan pada SF1, skala _qualification database_ spesifikasi (klausa 4.1.2.2): Q2 pada tpch_sf1 serta Q17 dan Q20 pada salinan yang sama dengan Lapis 2. Yang dapat dicocokkan hanya baris pertama Q2 dan Q20 serta nilai Q17; kesetaraan seluruh baris dijamin oleh pembandingan EXCEPT ALL pada Lapis 2, yang tetap dilakukan secara eksak. _Dataset_ SF0.1 tidak dipakai pada Lapis 3.

Bila satu lapis gagal, R untuk _query_ itu direvisi dan seluruh lapis diulang sebelum G2. Khusus Q20, validasi juga memeriksa kemungkinan penggandaan baris akibat perubahan bentuk _subquery_. Pemeriksaan dilakukan dengan membandingkan jumlah kemunculan setiap baris pada keluaran O dan R melalui EXCEPT ALL dua arah. Kondisi data mini mencakup pemasok yang memenuhi syarat melalui lebih dari satu pasangan partsupp, sehingga dapat diketahui apakah transformasi mempertahankan semantik _semi-join_. Kesetaraan tidak dinyatakan terpenuhi hanya berdasarkan kesamaan jumlah baris keseluruhan, tetapi harus dibuktikan melalui tidak adanya perbedaan _multiset_ hasil pada kedua arah perbandingan.

# 3.6.4 Protokol per Kondisi

Setiap kondisi dijalankan menurut Tabel 3.18. _Warm-up_ diulang sampai stabil, yaitu bila rentang relatif ρ (Subbab 3.7.2) pada tiga eksekusi _warm-up_ terakhir ≤ 0,20, sehingga _warm-up_ paling sedikit tiga eksekusi. Pengulangan berhenti bila telah mencapai 10 eksekusi atau total waktu dinding 1800 detik; kondisi itu berstatus tidak stasioner. _Warm-up_ pertama yang melebihi 10 menit tidak diulang dan kestabilannya tidak dinilai. Jumlah eksekusi terukur n bergantung pada durasi _warm-up_ pertama: n = 5 bila ≤ 10 menit, dan n = 3 bila lebih dari 10 menit tetapi di bawah τ (hanya pada eksperimen utama). Bila suatu eksekusi _warm-up_ mencapai τ (nilai _statement_timeout_; nilai awal 60 menit), kondisi dinyatakan tersensor dengan eksekusi itu sebagai satu-satunya observasi (T ≥ τ). Eksekusi _plan_ dilakukan sesudah semua eksekusi terukur agar tidak memengaruhi kondisi _cache_ pengukuran. Ambang 0,20, batas 10 eksekusi, dan batas 1800 detik adalah nilai awal yang dikunci pada G3.

Tabel 3.18 Protokol per Kondisi

| **Langkah**               | **Tindakan**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | **Nilai**        |
| ------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------- |
| 1\. Persiapan blok        | Verifikasi level indeks (Lampiran B, B.5); VACUUM (ANALYZE); restart layanan PostgreSQL pada awal setiap blok skala dan level                                                                                                                                                                                                                                                                                                                                                                             | Per blok         |
| 2\. Warm-up               | EXPLAIN (ANALYZE, BUFFERS, TIMING OFF, FORMAT JSON) dijalankan berulang sebagai _warm-up_ sampai ρ tiga eksekusi terakhir ≤ 0,20, dengan batas 10 eksekusi atau 1800 detik. Nilai _execution time_ dari tahap ini tidak digunakan dalam perhitungan median. Durasi _warm-up_ pertama menentukan jumlah eksekusi terukur, dan _warm-up_ yang mencapai τ menentukan status tersensor. Kegagalan mencapai stabil dalam batas itu dicatat sebagai tidak stasioner.                                            | 1 sampai 10 kali |
| 3\. Eksekusi terukur      | n eksekusi berurutan dengan opsi yang sama seperti langkah 2 (termasuk FORMAT JSON); statement_timeout = τ aktif sejak _warm-up_ hingga pengukuran yang relevan; catat _Execution Time_, _Planning Time_, dan _buffer statistics_ dari keluaran JSON                                                                                                                                                                                                                                                      | n = 5 atau 3     |
| 4\. Eksekusi plan         | Untuk kondisi yang selesai: satu eksekusi EXPLAIN (ANALYZE, BUFFERS, SETTINGS, FORMAT JSON) dengan pengukuran waktu per simpul dan track_io_timing aktif, dengan statement_timeout = τ. Bila eksekusi ini mencapai τ, struktur _plan_ diambil dengan EXPLAIN (SETTINGS, FORMAT JSON) tanpa ANALYZE dan kondisi diberi penanda "_plan_ tanpa ANALYZE"; status penyelesaian kondisi tidak berubah. Untuk kondisi tersensor: struktur _plan_ diperoleh dengan EXPLAIN (SETTINGS, FORMAT JSON) tanpa ANALYZE. | 1 kali           |
| 5\. Pencatatan lingkungan | Suhu dan frekuensi CPU dicatat selama tahap warm-up, eksekusi terukur, dan pengambilan plan. Waktu mulai dan selesai setiap tahap juga dicatat.                                                                                                                                                                                                                                                                                                                                                           | Interval 1 detik |
| 6\. Pemeriksaan           | Periksa kriteria gagal teknis; bandingkan struktur plan eksekusi terukur dengan eksekusi plan dan tandai bila berbeda                                                                                                                                                                                                                                                                                                                                                                                     | Maks. 3 ulangan  |
| 7\. Penyimpanan           | Simpan keluaran mentah, hash SHA-256, dan status                                                                                                                                                                                                                                                                                                                                                                                                                                                          | Subbab 3.6.8     |

Kriteria gagal teknis:

1. Galat DBMS selain pembatalan oleh statement_timeout.
2. Eksekusi gagal teknis bila pada interval waktu eksekusi (cap waktu mulai dan selesai dari skrip), yang diperluas satu detik di kedua sisi, log HWiNFO memuat sekurang-kurangnya satu sampel dengan indikator _thermal throttling_ aktif pada inti atau paket CPU. Indikator _power limit exceeded_ dicatat sebagai informasi lingkungan, tetapi tidak menyebabkan eksekusi gagal. Frekuensi dan suhu dicatat sebagai informasi pendukung.
3. Pelanggaran kontrol lingkungan pada Tabel 3.13 (adaptor AC terlepas, pembaruan atau pemindaian berjalan, atau proses lain aktif).

Eksekusi yang gagal secara teknis tidak dimasukkan dalam perhitungan statistik dan dapat diulang sesuai batas pengulangan teknis yang ditetapkan. Seluruh percobaan, termasuk yang gagal, tetap disimpan dalam data mentah. Nilai ekstrem tanpa gangguan teknis tidak termasuk gagal teknis dan tetap dipakai.

Bila suatu eksekusi terukur mencapai τ setelah _warm-up_ selesai, kondisi dinyatakan tersensor dengan batas T ≥ τ, eksekusi berikutnya pada kondisi itu dihentikan, dan eksekusi yang sudah selesai tetap disimpan pada data mentah.

# 3.6.5 Urutan dan Pergantian Level

Skenario eksekusi pada G4 berurutan: SF1 lalu SF10. Pada setiap skala, urutannya adalah blok I0; skrip B.2 (Lampiran B) lalu blok I1; skrip B.3 lalu blok I2; skrip B.4 untuk kembali ke I0, lalu cek ulang I0. Setiap perubahan level diverifikasi dengan skrip B.5 (jumlah indeks 8, 13, 17, dan 8). Setiap blok terdiri atas enam kondisi (tiga query × dua bentuk). Urutan keenam kondisi di dalam blok diacak dengan seed tetap yang dicatat sebelum G3, sebagai pelaksanaan terbatas prinsip randomisasi \[34\] (Subbab 3.2.2). Cek ulang I0 memakai urutan yang sama dengan blok I0 awal. Waktu pembuatan indeks diukur satu kali pada setiap tahap penambahan indeks dan skala, tanpa pengulangan, dan dilaporkan apa adanya sebagai pengukuran tunggal. Setelah setiap pergantian level dijalankan VACUUM (ANALYZE) (Asumsi A3). Cache sistem operasi tidak dikosongkan; hal ini dicatat sebagai keterbatasan.

Pada cek ulang I0, enam kondisi I0 per skala dijalankan kembali dengan protokol yang sama. Kondisi yang tersensor pada eksekusi pertama tidak dicek ulang. Bila rasio T<sub>ulang</sub>/T<sub>awal</sub> berada di luar pita variasi yang ditetapkan untuk skala terkait (Subbab 3.7.4), hasil pada skala tersebut diberi catatan "pergeseran kondisi". Pemeriksaan ini digunakan untuk mendeteksi perubahan kondisi eksperimen selama pelaksanaan, bukan untuk mengoreksi nilai pengukuran awal. Penyebabnya ditelusuri melalui log termal dan lingkungan. Blok diulang hanya bila penyebab teknis teridentifikasi dan memenuhi kriteria gagal teknis. Bila tidak ada penyebab, pergeseran dilaporkan dan blok tidak diulang, agar keputusan ulang tidak bergantung pada hasil.

_Seed_ utama ditetapkan sebelum pilot dan dicatat beserta tanggalnya di repositori. Urutan keenam kondisi di setiap blok dibangkitkan dengan pembangkit acak ber-_seed_ turunan dari _seed_ utama, skala, dan level. Berkas urutan untuk pilot dan G4 dibangkitkan sebelum eksekusi dan di-_hash_ ke manifest. Cek ulang I0 memakai urutan blok I0 awal.

# 3.6.6 Pilot

Pilot dilakukan untuk memvalidasi kelayakan prosedur eksperimen, kestabilan lingkungan pengukuran, kelengkapan instrumen, serta memperoleh estimasi variasi pengukuran. Pilot bukan digunakan untuk memilih bentuk SQL atau konfigurasi indeks berdasarkan hasil performanya. Seluruh data pilot disimpan secara terpisah dan tidak dimasukkan ke dalam analisis eksperimen utama.

Pilot pada SF1 mencakup seluruh 18 kondisi, yaitu tiga _query_, dua bentuk SQL, dan tiga level indeks I0, I1, serta I2. Pada SF10, pilot dilakukan secara bertahap pada level I2 dan I1 (Q2, Q17, dan Q20 dalam bentuk O dan R pada tiap level), dengan perluasan ke I0 hanya bila kriteria kelayakan belum terpenuhi.

Pilot menggunakan batas waktu (_timeout_) sebesar 10 menit untuk setiap eksekusi _query_. Setiap kondisi diawali dengan _warm-up_ berulang sampai stabil (Subbab 3.6.4). Apabila _warm-up_ selesai sebelum _timeout_, kondisi dilanjutkan dengan lima eksekusi terukur. Apabila eksekusi mencapai _timeout_, kondisi dinyatakan tersensor dan tidak digunakan dalam perhitungan rentang relatif. Dengan demikian, hanya kondisi yang berstatus selesai dan memiliki lima eksekusi terukur valid yang digunakan untuk menetapkan pita variasi pengukuran; kondisi tidak stasioner dilaporkan tetapi tidak dipakai. Aturan pengulangan n = 3 pada Subbab 3.6.4 berlaku untuk eksperimen utama, bukan untuk pilot.

Pilot SF10 mencakup sekurang-kurangnya 12 kondisi, yaitu enam kondisi I2 dan enam kondisi I1, karena kriteria kelayakan mensyaratkan minimal dua level indeks. Enam kondisi I0 ditambahkan hanya bila kriteria kelayakan belum terpenuhi. Urutan transisi adalah skrip B.2 lalu B.3 (uji I2), skrip B.4 lalu B.2 (uji I1), dan skrip B.4 (uji I0 bila diperlukan). Setiap transisi diikuti verifikasi B.5 dan VACUUM (ANALYZE).

Suatu skala dinyatakan memenuhi kelayakan penetapan pita variasi apabila sekurang-kurangnya tiga kondisi pilot memiliki lima eksekusi terukur valid, mencakup minimal dua jenis _query_, kedua bentuk SQL (O dan R), serta minimal dua level indeks. Seluruh kondisi pilot yang memenuhi kriteria tersebut digunakan dalam perhitungan δ pada skala terkait.

Kriteria lulus pilot adalah sebagai berikut:

1. Skrip eksperimen dapat dijalankan dari awal hingga akhir tanpa intervensi manual yang tidak ditetapkan dalam prosedur.
2. Keluaran data mentah tersimpan lengkap dan memiliki _hash_ SHA-256 yang sesuai dengan _manifest_.
3. _Execution plan_ berformat JSON dapat dibaca untuk seluruh kondisi yang tidak tersensor, sedangkan mekanisme penanganan timeout telah diuji.
4. Pencatatan temperatur dan frekuensi CPU berjalan selama pengujian.
5. Estimasi waktu eksperimen utama dan kebutuhan ruang penyimpanan dinilai memadai.
6. Pita variasi δ<sub>SF1</sub> dan δ<sub>SF10</sub> dapat ditetapkan berdasarkan kondisi pilot yang memenuhi kriteria kelayakan, dengan jumlah minimal tiga kondisi untuk setiap skala.

Apabila seluruh 18 kondisi pada SF10 telah diuji tetapi jumlah atau cakupan kondisi yang memenuhi kriteria kelayakan masih belum terpenuhi, G3 belum dinyatakan lulus dan δ<sub>SF10</sub> tidak ditetapkan. Prosedur pilot harus ditinjau kembali sebelum eksperimen utama dilaksanakan. Nilai δ<sub>SF10</sub> tidak digantikan dengan nilai δ<sub>SF1</sub> maupun ambang tetap tanpa dasar pengukuran pada SF10.

Nilai δ<sub>SF1</sub> dan δ<sub>SF10</sub> dihitung dari nilai tertinggi rentang relatif ρ pada masing-masing skala yang memenuhi kriteria kelayakan, kemudian dibulatkan ke atas ke kelipatan 0,05. Seluruh hasil pilot, termasuk kondisi tersensor, disimpan sebagai bukti penetapan atau ketidaklayakan pita variasi.

Bila δ pada suatu skala melebihi 0,20, sumber variasi ditelusuri melalui log termal dan lingkungan (Subbab 3.4.5) serta _plan_ dan statistik _buffer_ eksekusi yang menyimpang (Subbab 3.7.6). Tindakan yang diizinkan hanya dua, yaitu memperbaiki penyebab teknis yang teridentifikasi lalu mengulang seluruh kondisi pilot yang terdampak dari awal, atau, bila penyebab teknis tidak ditemukan, menetapkan δ apa adanya. Kondisi pilot tidak dikeluarkan dari perhitungan berdasarkan nilai ρ, dan jumlah eksekusi terukur tidak ditambah. δ yang lebar dilaporkan sebagai keterbatasan, dan konsekuensinya adalah lebih banyak hasil berkelas "dalam ambang variasi pilot".

Setelah pilot selesai dan G3 dinyatakan lulus, basis data dikembalikan ke kondisi I0 melalui prosedur penghapusan indeks eksperimen. _Hash_ seluruh berkas SQL, konfigurasi parameter _query_, dan konfigurasi server dicatat dalam _manifest_ repositori. Penguncian protokol ditandai dengan Git tag G3 sebelum eksperimen utama dimulai.

Pilot blok I0 pada SF1 dijalankan dua kali. Pelaksanaan pertama (_Turbo Boost_ aktif) menghasilkan kegagalan teknis berulang pada K16 akibat _thermal throttling_. Setelah kontrol lingkungan pada Tabel 3.13 diterapkan, blok diulang dari awal, dan hanya pelaksanaan kedua yang dipakai untuk menetapkan δ. Pelaksanaan pertama diarsipkan dan dilaporkan pada Lampiran E. Pilot SF1 kemudian diulang seluruhnya (pilot v2) karena dua perubahan prosedur sebelum G3: shared_buffers diturunkan dari 2 GB menjadi 1 GB (Subbab 3.4.3) dan _warm-up_ diulang sampai stabil (Subbab 3.6.4). δ<sub>SF1</sub> ditetapkan dari pilot v2 dengan aturan yang sama (nilai ρ tertinggi, dibulatkan ke atas kelipatan 0,05) dan menggantikan nilai pilot v1, ke arah mana pun. Pilot v1 diarsipkan dan dilaporkan pada Lampiran E; kedua pilot tidak dicampur. δ<sub>SF1</sub> = 0,35 (ρ tertinggi 0,3096 pada K05, Q2-R, I1; 16 dari 18 kondisi layak, K13 dan K25 tersensor pada τ = 10 menit) dan δ<sub>SF10</sub> = 0,25 (ρ tertinggi 0,2260 pada K23, Q17-R, I1; 12 kondisi layak). Keduanya melebihi 0,20; sumber variasi tidak teridentifikasi sehingga δ ditetapkan apa adanya dan dilaporkan sebagai keterbatasan (Subbab 3.8.5). Rincian pada Lampiran E.

# 3.6.7 Penyimpangan Protokol

Penyimpangan protokol adalah perubahan sesudah penguncian pada: himpunan indeks, bentuk R, atau parameter _query_ (G2); serta konfigurasi server, versi DBMS, nilai protokol (n, τ, urutan), atau δ<sub>s</sub> (G3). Setiap penyimpangan dicatat pada log repositori dengan tanggal, butir yang diubah, alasan, dan kondisi yang terdampak. Kondisi yang terdampak diulang dari awal apabila penyimpangan menyebabkan hasil pengukuran tidak lagi mengikuti protokol yang telah ditetapkan. Apabila pengulangan tidak memungkinkan, kondisi tersebut diberi penanda dan dampaknya dijelaskan pada Bab IV. Perubahan tidak boleh didasarkan pada hasil pengukuran. Eksekusi gagal teknis yang diulang menurut Subbab 3.6.4 bukan penyimpangan.

# 3.6.8 Penyimpanan Data Mentah

Setiap percobaan eksekusi, termasuk eksekusi valid, gagal secara teknis, atau tersensor, menghasilkan berkas keluaran mentah yang diberi nama berdasarkan kode kondisi dan nomor percobaan (K##\_run_n). Setiap kondisi juga memiliki satu berkas plan serta log lingkungan yang terkait. Seluruh berkas dihitung _hash_ SHA-256-nya ke manifest, lalu di-_commit_ ke repositori (Subbab 3.4.6). Penguncian ditandai dengan _tag_ Git pada G3 dan G4. Berkas mentah tidak diubah, dan seluruh tabel hasil dibangkitkan dari berkas tersebut oleh skrip.

# 3.7 Analisis dan Evaluasi Data

# 3.7.1 Pendekatan Analisis

Analisis bersifat deskriptif dan komparatif, bukan inferensial. Keputusan ini didasarkan pada tujuan RM1–RM3 yang berfokus pada identifikasi kondisi ketika perubahan performa terjadi, pemilihan _query_ secara purposif (Subbab 3.3.2), serta jumlah pengulangan yang terbatas pada satu mesin dalam satu sesi. Dengan rancangan tersebut, hasil tidak dimaksudkan untuk mengestimasi karakteristik populasi _query_ atau konfigurasi perangkat yang lebih luas.

_Effect size_ dinyatakan sebagai rasio _execution time_ antar-kondisi, yaitu ukuran efek relatif yang lazim dalam evaluasi performa \[39\]. Ketidakpastiannya dinyatakan sebagai rentang rasio konservatif (Subbab 3.7.3), bukan interval kepercayaan, \[39\]. Pemilihan ini mengikuti pendekatan deskriptif penelitian dan menghindari interpretasi inferensial dari jumlah pengulangan yang terbatas. Nilai wakil kondisi adalah median, bukan rata-rata, karena jumlah pengulangan kecil dan distribusi waktu tidak diasumsikan simetris. Rasio yang dihasilkan karenanya adalah rasio median. Rasio tidak dirata-ratakan lintas _query_, level, atau skala, dan tidak ada skor gabungan. Seluruh perhitungan dilakukan dengan skrip pada repositori dari data mentah (Subbab 3.4.6), sehingga tabel hasil dapat dibangkitkan ulang. Dasar penetapan pita variasi diuraikan pada Subbab 3.7.4.

# 3.7.2 Ringkasan per Kondisi

Setiap kondisi (K01–K36) diringkas berdasarkan jumlah eksekusi terukur yang valid (n), median execution time (T), nilai minimum dan maksimum (T<sub>min</sub> dan T<sub>max</sub>), rentang relatif ρ **=** (T<sub>max -</sub> T<sub>min</sub>)/T, median _planning time_, serta status akhir (selesai, tidak stasioner, atau tersensor). Kondisi berstatus tidak stasioner tetap diringkas median dan ρ-nya, diberi penanda '_warm-up_ tidak stabil' pada Subbab 3.7.4, dan tidak dipakai menetapkan δ. Untuk kondisi yang tersensor, nilai median dan rentang relatif tidak dihitung. Rentang relatif tidak terdefinisi untuk kondisi tersensor karena hanya memiliki satu eksekusi.

# 3.7.3 Indikator Turunan dan Skala Logaritmik

R<sub>rw</sub>, R<sub>ix</sub>, R<sub>base</sub>, C<sub>int</sub>, dan C<sub>sf</sub> dihitung dari median T menurut Tabel 2.8, pada pasangan kondisi pada Tabel 3.6. Rasio bersifat multiplikatif: rasio 2 dan 0,5 sama besar tetapi berlawanan arah. Hasil karenanya ditabulasikan sebagai rasio dan log₂ rasio, dan digambarkan pada sumbu logaritmik. Interpretasi tanda dan besarnya log<sub>2</sub> r mengikuti orientasi pembilang dan penyebut pada definisi masing-masing indikator dalam Tabel 2.8. Nilai nol menunjukkan _execution time_ kedua kondisi sama, sedangkan nilai positif dan negatif menunjukkan arah perubahan sesuai orientasi rasio yang digunakan.

Untuk rasio r = T<sub>a</sub> / T<sub>b</sub>, rentang rasio konservatif adalah \[T<sub>a,min</sub> / T<sub>b,max</sub>; T<sub>a,max</sub> / T<sub>b,min</sub>\]. Rentang ini memuat nilai terkecil dan terbesar yang mungkin dari eksekusi terukur kedua kondisi tanpa asumsi distribusi. Untuk rasio atas rasio (C<sub>int</sub> dan C<sub>sf</sub>), rentang dihitung dengan aritmetika interval pada rentang rasio penyusunnya.

# 3.7.4 Pita Variasi dan Klasifikasi Perubahan

1. Pita variasi

Untuk setiap skala s, δ<sub>s</sub> ditetapkan sebagai nilai tertinggi rentang relatif ρ dari seluruh kondisi pilot yang tidak tersensor dan memiliki lima eksekusi terukur valid (n = 5), setelah persyaratan cakupan pilot pada Subbab 3.6.6 terpenuhi. Pada SF1, persyaratan tersebut dipenuhi melalui cakupan seluruh 18 kondisi. Pada SF10, persyaratan dipenuhi melalui pengujian bertahap pada level I2 dan I1, serta I0 apabila diperlukan. Jumlah kondisi yang digunakan untuk menetapkan δ<sub>s</sub> sekurang-kurangnya tiga, mencakup minimal dua _query_, kedua bentuk SQL O dan R, serta minimal dua level indeks. Nilai tertinggi dipilih, bukan rata-rata, agar klasifikasi menggunakan batas variasi yang konservatif terhadap kondisi pilot yang diamati. Nilai δ<sub>s</sub> dibulatkan ke atas ke kelipatan 0,05 dan dikunci pada G3 sebelum eksperimen utama dimulai. Karena pilot SF10 tidak selalu mencakup seluruh 18 kondisi, δ<sub>SF10</sub> diperlakukan sebagai estimasi variasi dari cakupan pilot yang diuji, bukan sebagai batas variasi universal untuk seluruh kombinasi eksperimen.

Kondisi eksperimen utama yang memiliki rentang relatif ρ lebih besar daripada δ pada skala terkait diberi penanda "variasi melebihi pita pilot", sehingga hasil klasifikasinya ditafsirkan dengan mempertimbangkan keterbatasan cakupan pilot.

2. Ambang.

Perubahan dinyatakan melampaui variasi pengukuran bila rasio median R memenuhi r > θ atau r < 1/θ. Klasifikasi ini merupakan aturan operasional untuk membandingkan hasil eksperimen dengan variasi yang diamati selama pilot, bukan pengujian signifikansi statistik. Ambang θ untuk setiap indikator adalah hasil kali (1 + δ<sub>s</sub>) dari setiap rasio median penyusunnya (Tabel 3.19).

Tabel 3.19 Ambang θ per Indikator

| **Indikator**                                                             | **Rasio median penyusun**              | **θ**                                            |
| ------------------------------------------------------------------------- | -------------------------------------- | ------------------------------------------------ |
| R<sub>rw</sub>, R<sub>ix</sub>, R<sub>base</sub>                          | Satu rasio pada skala s                | 1 + δ<sub>s</sub>                                |
| C<sub>int</sub>                                                           | Dua rasio pada skala s                 | (1 + δ<sub>s</sub>)²                             |
| C<sub>sf</sub> atas R<sub>rw</sub>, R<sub>ix</sub>, atau R<sub>base</sub> | Satu rasio pada SF1 dan satu pada SF10 | (1 + δ<sub>SF1</sub>)(1 + δ<sub>SF10</sub>)      |
| C<sub>sf</sub> atas C<sub>int</sub>                                       | Dua rasio pada SF1 dan dua pada SF10   | \[(1 + δ<sub>SF1</sub>)(1 + δ<sub>SF10</sub>)\]² |

Dasar penetapan pita variasi adalah sebagai berikut. Pelaporan median dari beberapa eksekusi berulang, disertai ukuran variasinya, sejalan dengan praktik pengujian kinerja basis data yang dianjurkan \[35\], yang menyarankan median dan interval nonparametrik, bukan rata-rata, karena variasi pengukuran hampir selalu ada. Untuk n = 5 eksekusi terukur, rentang \[T<sub>min</sub>, T<sub>max</sub>\] merupakan interval kepercayaan nonparametrik untuk median dengan cakupan 1 − 2·(½)⁵ = 93,75% (n = 5) dan 75% (n = 3), yang hanya berlaku bila eksekusi saling bebas. Rentang relatif ρ dibaca sebagai ukuran variasi antar-eksekusi berulang pada satu kondisi, yang mencerminkan variabilitas sistem pengukuran dan server, bukan _experimental error_ penuh karena eksekusi berulang pada satu kondisi bukan replikasi sejati \[34\]. Eksekusi berurutan pada satu kondisi dalam satu sesi tidak terjamin independen, dan pengacakan urutan hanya dilakukan terbatas di dalam blok (Subbab 3.6.5; Subbab 3.8.4).

Pemilihan nilai terbesar bersifat konservatif. Pita sengaja dibuat cukup lebar agar perbedaan yang lebih kecil dari variasi antar-eksekusi tidak dilaporkan sebagai efek. Perubahan dinyatakan sebagai rasio waktu eksekusi, dan rasio dibandingkan dengan ambang θ = 1 + δ<sub>s</sub>, mengikuti gagasan bahwa perubahan kinerja dinyatakan sebagai rasio dan dinilai terhadap ambang yang dianggap bermakna \[39\]. n = 5 sebagai nilai normal dipakai pada pilot dan eksperimen utama, agar ρ kedua tahap sebanding. Kasus n < 5 ditangani di bawah.

Pita ini merupakan ambang operasional, bukan uji signifikansi dan bukan interval kepercayaan atas rasio. Kerangka interval kepercayaan rasio dengan model bertingkat \[39\] tidak dipakai karena penelitian ini bersifat deskriptif dan jumlah eksekusi per kondisi kecil. Dua asumsi mendasarinya: variasi eksperimen utama sebanding dengan variasi pilot, dan ketergantungan antar-eksekusi pada satu kondisi cukup kecil sehingga tidak mengubah ρ secara berarti. Asumsi pertama diperiksa lewat pengukuran ulang I0 (Subbab 3.6) dan penanda pada kondisi yang ρ-nya melampaui δ<sub>s</sub>; kondisi yang melanggar dilaporkan sebagai batas keandalan, tidak dikoreksi diam-diam.

Pada kondisi dengan eksekusi terukur kurang dari lima, nilai δ<sub>s</sub> dari pilot (n = 5) dipakai apa adanya dan tidak dihitung ulang. Untuk n = 3 (Subbab 3.6), ρ hanya bersumber dari tiga eksekusi dengan cakupan nominal 75%, sehingga perbandingan dengan θ diberi penanda "variasi kurang terjamin". Kondisi tersensor tidak memiliki ρ (Subbab 3.7.2) dan diperlakukan menurut Subbab 3.7.5.

Setiap indikator diklasifikasikan ke salah satu dari empat kelas:

1. Melampaui, lebih cepat (perbaikan): r > θ.
2. Melampaui, lebih lambat (penurunan): r < 1/θ.
3. Dalam ambang variasi pilot: 1/θ ≤ r ≤ θ. Kelas ini dilaporkan sebagai 'tidak melampaui ambang variasi pilot' dan tidak ditafsirkan sebagai bukti bahwa tidak terdapat efek.
4. Tak dapat ditentukan: data tersensor yang batasnya tidak menentukan kelas (Subbab 3.7.5).

Untuk C<sub>int</sub> dan C<sub>sf</sub>, kelas 1 dan 2 dibaca sebagai efek relatif yang berubah (arah menurut Tabel 2.8). Lima penanda kehati-hatian dicatat pada hasil:

1. "Kurang tegas" bila rentang rasio konservatif memuat 1 walau R melampaui θ.
2. "Variasi melebihi pita pilot" bila ρ kondisi penyusun lebih besar daripada δ<sub>s</sub>.
3. "Pergeseran kondisi" bila pemeriksaan pergeseran di bawah gagal.
4. "Variasi kurang terjamin" bila salah satu kondisi penyusun memiliki n = 3.
5. _"Warm-up_ tidak stabil" bila salah satu kondisi penyusun berstatus tidak stasioner.

Pemeriksaan pergeseran memakai cek ulang I0 pada akhir G4: untuk 12 kondisi I0 (K01, K04, K07, K10, K13, K16, K19, K22, K25, K28, K31, K34) yang tidak tersensor pada eksekusi pertama dihitung T<sub>ulang</sub> / T<sub>awal</sub>. Bila rasio berada di luar \[1/(1 + δ<sub>s</sub>), 1 + δ<sub>s</sub>\], hasil pada skala tersebut diberi catatan, penyebabnya ditelusuri melalui log termal dan lingkungan (Subbab 3.4.5), dan pengulangan diputuskan menurut Subbab 3.6. Kerangka tabel hasil rasio dan klasifikasi disajikan pada Tabel 3.20 dan aturan klasifikasi perubahan _execution time_ diringkas pada Gambar 3.8.

Gambar 3.8 Aturan Klasifikasi Perubahan Execution Time

Tabel 3.20 Kerangka Tabel Hasil Rasio dan Klasifikasi

| **Indikator**                        | **Pembilang / penyebut**                   | **R** | **log₂ R** | **Rentang rasio konservatif** | **θ** | **Kelas** |
| ------------------------------------ | ------------------------------------------ | ----- | ---------- | ----------------------------- | ----- | --------- |
| R<sub>rw</sub> (Q2, I0, SF1)         | K01 / K04                                  | \-    | \-         | \-                            | \-    | \-        |
| R<sub>ix</sub> (Q2, O, I1, SF1)      | K01 / K02                                  | \-    | \-         | \-                            | \-    | \-        |
| R<sub>base</sub> (Q2, R, I1, SF1)    | K01 / K05                                  | \-    | \-         | \-                            | \-    | \-        |
| C<sub>int</sub> (Q2, I1, SF1)        | (K01/K04)·(K05/K02)⁻¹                      | \-    | \-         | \-                            | \-    | \-        |
| C<sub>sf</sub><sup>rw</sup> (Q2, I0) | R<sub>rw</sub>(SF10) / R<sub>rw</sub>(SF1) | \-    | \-         | \-                            | \-    | \-        |

Contoh perhitungan (angka ilustratif). Misalkan δ<sub>SF1</sub> = 0,10 sehingga θ = 1,10 dan 1/θ ≈ 0,909. Kondisi A: T_O = 100 detik (rentang 95–105), T_R = 40 detik (rentang 38–43). R<sub>rw</sub> = 2,5; log₂ R<sub>rw</sub> ≈ 1,32; rentang rasio konservatif = \[95/43; 105/38\] ≈ \[2,21; 2,76\]. Karena R<sub>rw</sub> > θ dan rentang tidak memuat 1, kelasnya "melampaui, lebih cepat". Kondisi B: T_O = 100 (95–105), T_R = 95 (80–110). R<sub>rw</sub> = 1,05 dan 1/θ ≤ 1,05 ≤ θ sehingga kelasnya "dalam ambang variasi pilot", tidak ditafsirkan sebagai ketiadaan efek. Contoh C<sub>int</sub>: bila R<sub>rw</sub>(I0) = 2,5 dan R<sub>rw</sub>(I1) = 1,25 maka C<sub>int</sub> = 0,5 (log₂ = −1); karena θ = (1,10)² = 1,21 dan 1/θ ≈ 0,826, kelasnya "melampaui, bergeser ke arah R lebih lambat". θ = 1 + δ<sub>s</sub> adalah pilihan operasional yang dikalibrasi dari variasi pilot, bukan hasil penurunan statistik.

# 3.7.5 Data Tersensor

Kondisi yang mencapai statement_timeout sebesar τ dilaporkan sebagai data tersensor dengan batas waktu T ≥ τ bukan sebagai nilai _execution_ _time_ yang terukur. Nilai τ digunakan sebagai batas bawah untuk membentuk rasio yang melibatkan kondisi tersebut. Rasio yang melibatkannya dilaporkan sebagai batas (Tabel 3.21). Klasifikasi dari sebuah batas hanya diberikan bila batas itu sendiri menentukan kelas: batas bawah R yang melebihi θ dilaporkan sebagai perbaikan (batas bawah), dan batas atas R di bawah 1/θ sebagai penurunan (batas atas). Selebihnya masuk kelas "tak dapat ditentukan". Rasio atas rasio dihitung menggunakan aritmetika interval berdasarkan batas yang tersedia. Apabila batas yang dihasilkan tidak cukup untuk menentukan rentang rasio yang terbatas, nilai rasio tersebut tidak dilaporkan dan diklasifikasikan sebagai tak dapat ditentukan. _Plan_ kondisi tersensor dicatat tanpa ANALYZE (Subbab 3.6) sehingga hanya menjelaskan struktur, bukan waktu.

Tabel 3.21 Penanganan Data Tersensor Pada Rasio r = T<sub>a</sub> / T<sub>b</sub>

| **Kasus**                                                     | **Hasil**                                                                                                         |
| ------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| Pembilang tersensor, penyebut terukur                         | r ≥ τ / T<sub>b</sub> (batas bawah)                                                                               |
| Penyebut tersensor, pembilang terukur                         | r ≤ T<sub>a</sub> / τ (batas atas)                                                                                |
| Keduanya tersensor                                            | r tidak dilaporkan; tak terbandingkan                                                                             |
| C<sub>int</sub> atau C<sub>sf</sub> dengan komponen tersensor | Selang \[τ, ∞) pada komponen tersensor; rentang rasio dari aritmetika interval; kelas hanya bila batas melewati θ |

Untuk C<sub>int</sub> dan C<sub>sf</sub> yang melibatkan kondisi tersensor, kondisi tersensor dinyatakan sebagai selang \[τ, ∞) dan rentang rasio dihitung dengan aritmetika interval. Bila hasilnya hanya berbatas satu sisi, kelas diberikan hanya jika batas itu melewati θ (batas bawah > θ: perbaikan; batas atas < 1/θ: penurunan atau pergeseran ke arah berlawanan). Selain itu kelasnya tak dapat ditentukan.

# 3.7.6 Plan dan Buffer

_Execution plan_, _planning time_, dan _buffer statistics_ dipakai untuk menjelaskan, bukan menguji, perubahan _execution time_. Untuk setiap pasangan pada Tabel 3.6, _plan_ kedua kondisi dibandingkan menurut fitur pada Tabel 2.7: struktur _subquery_ (SubPlan atau InitPlan menjadi _join_), metode akses (_Seq Scan_, _Index Scan_, _Index Only Scan_, _Bitmap Scan_; jumlah _index searches_), jenis _join_, keberadaan _node_ paralel, dan rasio estimasi terhadap aktual dengan memperhitungkan _loops_ \[9\], \[27\]. Untuk RM1, pada bentuk O di setiap level indeks dibaca apakah _subquery_ tetap berupa SubPlan atau InitPlan atau telah menjadi _join_ pada _plan_ yang dipilih _planner_ PostgreSQL 18.6, yaitu apakah _planner_ sudah melakukan transformasi setara sendiri. Pembacaan ini memakai _plan_ yang sudah diambil pada setiap kondisi dan dilaporkan secara deskriptif per _query_ dan level, tanpa kondisi eksperimen tambahan.

Aktivitas _buffer_ (_shared hit_ dan _read_, serta blok _temp_) dibandingkan sebagai rasio antar-pasangan. Perbandingan dilakukan pada semua pasangan, termasuk yang berada dalam variasi, agar perubahan _plan_ tanpa perubahan waktu juga terlihat. Bentuk _plan_ pada eksekusi waktu dibandingkan dengan eksekusi _plan_ dan ditandai bila berbeda (Subbab 3.6). Hubungan yang ditemukan dibaca sebagai asosiasi pada kondisi yang diuji, bukan bukti kausal, dan batasnya dibahas pada Subbab 3.8.

# 3.7.7 Analisis Manfaat dan Biaya Indeks

Biaya indeks dalam penelitian ini dibatasi pada ukuran total himpunan indeks, selisih ukuran terhadap I0, dan waktu pembuatan indeks, tidak termasuk biaya pemeliharaan pada beban tulis (Subbab 3.8.5). Biaya penulisan R tidak diukur, karena RM4 hanya mencakup biaya indeks. Ketiga ukuran tersebut dilaporkan per level dan skala. Selisih ukuran dan waktu pembuatan antar-level digunakan untuk menunjukkan biaya inkremental penambahan indeks. Manfaat dibaca dari kelas R<sub>ix</sub> dan R<sub>base</sub> pada level yang sama. Keduanya disandingkan pada satu tabel (Tabel 3.22) tanpa bobot dan tanpa penjumlahan. Pola yang dilaporkan: perbaikan beserta biayanya; penurunan; _trade-off_ lintas _query_ (perbaikan pada satu _query_ dan penurunan pada _query_ lain pada level dan skala yang sama); dan biaya tanpa perubahan melampaui variasi pada _query_ yang diuji. Hasil negatif, tidak konsisten, dan berupa _trade-off_ diperlakukan sebagai temuan yang sah.

Tabel 3.22 Kerangka Tabel Manfaat dan Biaya Indeks

| **Level** | **Skala** | **Ukuran total (MB)** | **Selisih thd I0 (MB)** | **Waktu pembuatan (detik)** | **R<sub>ix</sub> Q2** | **R<sub>ix</sub> Q17** | **R<sub>ix</sub> Q20** | **R<sub>base</sub> Q2** | **R<sub>base</sub> Q17** | **R<sub>base</sub> Q20** |
| --------- | --------- | --------------------- | ----------------------- | --------------------------- | --------------------- | ---------------------- | ---------------------- | ----------------------- | ------------------------ | ------------------------ |
| I1        | SF1       | —                     | —                       | —                           | — / —                 | — / —                  | — / —                  | — / —                   | — / —                    | — / —                    |
| I1        | SF10      | —                     | —                       | —                           | — / —                 | — / —                  | — / —                  | — / —                   | — / —                    | — / —                    |
| I2        | SF1       | —                     | —                       | —                           | — / —                 | — / —                  | — / —                  | — / —                   | — / —                    | — / —                    |
| I2        | SF10      | —                     | —                       | —                           | — / —                 | — / —                  | — / —                  | — / —                   | — / —                    | — / —                    |

# 3.8 Validitas, Reliabilitas, dan Ancaman terhadap Validitas

Subbab ini mengidentifikasi ancaman terhadap validitas hasil penelitian, menjelaskan dampaknya terhadap interpretasi temuan, dan menguraikan penanganan yang diterapkan dalam rancangan eksperimen.

# 3.8.1 Validitas Konstruk

Validitas konstruk menyangkut apakah indikator mengukur hal yang dimaksud. Ancaman validitas konstruk dan penanganannya disajikan pada Tabel 3.23.

Tabel 3.23 Ancaman Validitas Konstruk

| **Ancaman**                                                                                                                      | **Dampak**                                                   | **Penanganan**                                                                                                                                     |
| -------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| Execution time dari EXPLAIN ANALYZE tidak mencakup pengiriman hasil ke klien \[9\]                                               | Bukan waktu end-to-end aplikasi                              | Dinyatakan sebagai batas; jumlah baris hasil Q2 dibatasi 100 dan Q17 satu baris, dan jumlah baris Q20 dicatat                                      |
| Overhead pembacaan jam sistem pada pengukuran per simpul \[9\], \[27\]                                                           | Waktu terlalu besar atau terdistorsi                         | Waktu utama memakai TIMING OFF; plan diambil pada eksekusi terpisah (Subbab 3.4.4)                                                                 |
| Blok "read" belum tentu pembacaan fisik karena cache sistem operasi \[9\]                                                        | Salah baca I/O                                               | Buffer statistics ditafsirkan sebagai aktivitas buffer PostgreSQL, bukan I/O fisik                                                                 |
| R hanyalah satu dari banyak kemungkinan penulisan ulang                                                                          | Kesimpulan tentang rewriting hanya untuk bentuk R ini        | R dinyatakan eksplisit dan dikunci (Lampiran C, Subbab 3.5.4); varian lain tidak diuji                                                             |
| Definisi "melampaui variasi pengukuran" bergantung pada pita δ<sub>s</sub> dari pilot (Subbab 3.7.4)                             | Ambang terlalu longgar atau ketat                            | δ<sub>s</sub> memakai nilai tertinggi per skala dan dikunci pada G3; R mentah dilaporkan bersama kelasnya                                          |
| Rasio median, bukan rasio rata-rata seperti pada metode rujukan \[39\]                                                           | Ukuran efek tidak sebanding langsung dengan studi lain       | Dinyatakan eksplisit pada Subbab 3.7.1; angka tidak dibandingkan lintas studi                                                                      |
| Biaya indeks hanya ruang dan waktu pembuatan; beban tulis tidak dijalankan (fungsi refresh TPC-H tidak dipakai)                  | Biaya pemeliharaan indeks tidak terukur                      | RM4 dibatasi pada biaya ruang dan waktu pembuatan                                                                                                  |
| Waktu pembuatan indeks diukur satu kali per level dan skala                                                                      | Variasinya tidak diketahui                                   | Dilaporkan apa adanya, tidak dibandingkan dengan δ<sub>s</sub>, dan dilengkapi catatan lingkungan                                                  |
| _Planning time_ tiap eksekusi mencakup pemuatan katalog oleh proses klien baru, karena satu proses psql dijalankan per eksekusi. | Nilainya lebih tinggi daripada pada sesi yang berjalan terus | Eksekusi _warm-up_ dikeluarkan dari ringkasan, dan nilai dipakai untuk perbandingan relatif antarkondisi, bukan sebagai waktu perencanaan absolut. |

# 3.8.2 Validitas Internal dan Bias

Validitas internal menyangkut apakah perbedaan hasil benar-benar berasal dari faktor yang dimanipulasi. Ancaman validitas internal dan bias beserta penanganannya disajikan pada Tabel 3.24.

Tabel 3.24 Ancaman Validitas Internal dan Bias

| **Ancaman**                                                                                                                                                 | **Dampak**                                                                                                                                       | **Penanganan**                                                                                                                                                                                                                                                                                                                                   |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Urutan tidak diacak penuh; eksekusi diblokir menurut skala dan level (Subbab 3.2.2)                                                                         | Pergeseran lingkungan bercampur dengan level indeks                                                                                              | Pengacakan terbatas di dalam blok dengan seed tetap \[34\]; cek ulang I0 dan penanda "pergeseran kondisi" (Subbab 3.7.4)                                                                                                                                                                                                                         |
| Efek bawaan antarlevel: indeks dibuat kumulatif pada basis data yang sama                                                                                   | Keadaan fisik setelah B3 mungkin berbeda dari I0 awal                                                                                            | Cek ulang I0 sebagai uji ulang; VACUUM (ANALYZE) setiap pergantian level                                                                                                                                                                                                                                                                         |
| Kondisi cache: warm cache, cache sistem operasi tidak dikosongkan, SF10 melebihi memori                                                                     | Hasil SF10 dipengaruhi tekanan memori                                                                                                            | _Restart_ layanan per blok dan _warm-up_ berulang sampai stabil (Subbab 3.6.4); C<sub>sf</sub> tidak dibaca sebagai pengaruh volume murni (A6)                                                                                                                                                                                                   |
| Thermal throttling dan proses latar Windows                                                                                                                 | Bias dan variasi waktu                                                                                                                           | Kontrol pada Tabel 3.13, termasuk _Turbo Boost_ dinonaktifkan agar frekuensi inti tetap (≈ 2,5 GHz) dan suhu tetap di bawah ambang _throttling_; kriteria gagal teknis, log termal, dan ulangan maksimal tiga kali                                                                                                                               |
| Statistik planner dan autovacuum                                                                                                                            | Plan berubah antar-eksekusi                                                                                                                      | VACUUM (ANALYZE) manual dan autovacuum mati; struktur plan eksekusi waktu dibandingkan dengan eksekusi plan. VACUUM (ANALYZE) mengambil sampel acak, sehingga estimasi baris dan biaya berubah antar-blok walau struktur plan sama. Penanganan: struktur plan dibandingkan per kondisi (Tabel 3.18 langkah 6) dan perbedaan struktur dilaporkan. |
| Cakupan pilot SF10 lebih terbatas daripada seluruh 18 kondisi, serta menggunakan _timeout_ 10 menit sementara eksperimen utama menggunakan 60 menit         | δ<sub>SF10</sub> mungkin belum sepenuhnya menggambarkan variasi pada seluruh kondisi eksperimen, khususnya _query_ lambat                        | Perluasan pilot SF10 secara bertahap pada I2, I1, dan I0 dengan kriteria kelayakan yang ditetapkan sebelumnya; pelaporan kondisi yang memiliki ρ lebih besar daripada δ<sub>SF10</sub> sebagai "variasi melebihi pita pilot"                                                                                                                     |
| Bias seleksi: himpunan indeks atau bentuk R dipilih karena hasilnya                                                                                         | Kondisi menguntungkan                                                                                                                            | Aturan a priori (Subbab 3.5.3, 3.5.4), dikunci pada G2 sebelum pilot; penyimpangan dicatat (Subbab 3.6.7)                                                                                                                                                                                                                                        |
| Bias konfirmasi pada klasifikasi dan penjelasan                                                                                                             | Penafsiran selektif                                                                                                                              | Aturan klasifikasi ditetapkan sebelum data (Subbab 3.7.4); seluruh pasangan dianalisis, termasuk yang dalam variasi; hasil negatif sah                                                                                                                                                                                                           |
| Kesetaraan SF10 bersandar pada SF1 bila O tersensor (Subbab 3.6.3)                                                                                          | R belum terbukti setara pada SF10                                                                                                                | Asumsi bahwa kesetaraan semantik tidak bergantung skala dicatat; kesetaraan diperiksa pada kondisi SF10 yang selesai                                                                                                                                                                                                                             |
| Eksekusi berulang pada satu kondisi adalah pengukuran berulang, bukan replikasi sejati \[34\], dan variasi eksperimen utama bisa berbeda dari variasi pilot | Pita θ = 1 + δ<sub>s</sub> bisa terlalu sempit atau terlalu lebar, sehingga perbedaan kecil terbaca sebagai efek atau efek nyata tidak terlihat. | Pengacakan terbatas di dalam blok (Subbab 3.6.5); cek ulang I0; penanda "variasi melebihi pita pilot" (Subbab 3.7.4); pita diperlakukan sebagai ambang operasional, bukan uji signifikansi                                                                                                                                                       |
| shared_buffers dipilih setelah melihat satu kondisi (K33, SF10)                                                                                             | Pengaturan mungkin menguntungkan stabilitas pada kondisi itu                                                                                     | Aturan keputusan ditetapkan sebelum eksekusi tetapi baru ter-_commit_ sesudahnya; dua blok per pengaturan; _reboot_ per blok tidak terverifikasi; dilaporkan sebagai kalibrasi eksploratif, bukan bukti kausal; pilot diulang di bawah 1 GB                                                                                                      |

# 3.8.3 Validitas Eksternal

Validitas eksternal menyangkut sejauh mana hasil berlaku di luar konfigurasi yang diuji. Ancaman validitas eksternal dan batas generalisasinya disajikan pada Tabel 3.25.

Tabel 3.25 Ancaman Validitas Eksternal

| **Ancaman**                                                                                              | **Batas generalisasi**                                                                                                                                                                                                   |
| -------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Satu DBMS dan versi (PostgreSQL 18.6) dengan fitur seri 18 seperti skip scan dan asynchronous I/O \[21\] | Tidak berlaku pada versi lain                                                                                                                                                                                            |
| Satu mesin: RAM 8 GB, Windows 10, metode I/O worker karena io_uring tidak tersedia \[38\]                | Waktu absolut tidak dipindahkan karena diperoleh pada frekuensi tetap tanpa _turbo_ dan lebih lambat daripada konfigurasi normal; rasio dapat berbeda pada perangkat keras atau OS lain, tetapi lebih dapat dipindahkan. |
| Data sintetis TPC-H, tiga query, satu set parameter, dua skala (Subbab 3.3.2)                            | Tidak mewakili beban kerja lain                                                                                                                                                                                          |
| Parameter planner bawaan (misalnya random_page_cost 4,0 pada SSD) dan jit nonaktif                       | Pemilihan indeks oleh planner dapat berbeda pada konfigurasi lain; sensitivitas tidak diuji                                                                                                                              |
| Hanya B-tree; I2 berada di luar batas indeks TPC-H \[17\]                                                | Hasil berlaku untuk himpunan indeks ini sebagai beban kerja turunan TPC-H                                                                                                                                                |
| Beban baca, satu sesi, warm cache (A2)                                                                   | Tidak mewakili multipengguna, cold start, atau beban tulis                                                                                                                                                               |
| Kolasi English_Indonesia.1252 (bukan C) pada basis data SF0.1, SF1, dan SF10                             | Urutan _string_ dan penggunaan indeks pada pola LIKE dapat berbeda pada kolasi lain. Indeks eksperimen hanya pada kolom bilangan bulat dan kolom CHAR dengan predikat kesamaan, dan pengaruh kolasi tidak diuji.         |

# 3.8.4 Reliabilitas dan Reproduktibilitas

Reliabilitas pengukuran dijaga melalui pengulangan terukur per kondisi (n = 5 atau 3), median dan rentang sebagai ringkasan (Subbab 3.7.2), dan cek ulang I0 sebagai uji ulang terhadap kondisi I0 yang tidak tersensor (paling banyak 12). Keterbatasannya: eksekusi dalam satu sesi tidak independen dan jumlah pengulangan kecil, sehingga tidak ada klaim statistik inferensial (Subbab 3.7.1).

Reproduktibilitas dijaga melalui: versi tetap (PostgreSQL 18.6, dbgen 3.0.1); _hash_ berkas data dan _seed_; DDL dan SQL pada Lampiran A, B, dan C; konfigurasi pada Tabel 3.11 beserta keluaran SHOW ALL; spesifikasi lingkungan pada Tabel 3.9 dan 3.10; skrip, data mentah, dan log penyimpangan pada repositori dengan _tag_ Git pada G3 dan G4 (Subbab 3.4.6 dan 3.6.8); dan tabel hasil yang dibangkitkan ulang dari data mentah. Rancangan ini menjawab dua kelemahan yang dilaporkan literatur, yaitu konfigurasi yang tidak terdokumentasi serta hasil yang tidak diperiksa kebenarannya \[35\], dan pelaporan yang tidak cukup rinci untuk replikasi \[36\]. Yang direplikasi adalah prosedur dan struktur hasil (rasio dan kelas), bukan waktu absolut, karena waktu absolut bergantung pada perangkat keras.

# 3.8.5 Keterbatasan

Selain ancaman di atas, empat keterbatasan menentukan cara hasil dibaca. Pertama, analisis _plan_ dan _buffer_ menunjukkan asosiasi pada kondisi yang diuji, bukan bukti kausal. Kedua, biaya penulisan R dan biaya pemeliharaan indeks pada beban tulis tidak diukur, sehingga RM4 dijawab hanya untuk biaya ruang dan waktu pembuatan indeks. Ketiga, seluruh kesimpulan berlaku pada konfigurasi yang diuji dan tidak melampaui variasi sistem pengukuran pada konfigurasi tersebut. Keempat, δ<sub>SF1</sub> = 0,35 dan δ<sub>SF10</sub> = 0,25 ditentukan oleh satu atau tiga lonjakan tunggal pada eksekusi pendek yang penyebabnya tidak teridentifikasi, sehingga θ longgar untuk kondisi dengan ρ jauh lebih kecil dan klasifikasi 'dalam ambang variasi pilot' dapat lebih sering terjadi.

# 3.9 Tahapan Penelitian

# 3.9.1 Tahapan

Tahapan penelitian dari penelusuran literatur sampai diseminasi disajikan pada Tabel 3.26.

Tabel 3.26 Tahapan Penelitian

| **Tahap** | **Kegiatan**                             | **Keluaran**                               |
| --------- | ---------------------------------------- | ------------------------------------------ |
| 1         | Penelusuran literatur dan sintesis       | Tabel 2.10 terisi; Bab I–II final          |
| 2         | Penyusunan dan bimbingan Bab I–III       | Proposal tesis disetujui                   |
| 3         | G0 Lingkungan dan data siap              | Log G0, manifest hash                      |
| 4         | G1 Validasi ekuivalensi SQL              | Log validasi tiga lapis; status R          |
| 5         | G2 Penguncian desain indeks              | Himpunan indeks beku; tag Git G2           |
| 6         | G3 Pilot dan penguncian protokol         | δ<sub>s</sub> per skala; tag Git G3        |
| 7         | G4 Eksperimen utama (SF1 lalu SF10)      | Data mentah dan log lingkungan; tag Git G4 |
| 8         | G5 Analisis                              | Tabel rasio, kelas, dan penjelasan plan    |
| 9         | Penulisan Bab IV–V dan finalisasi naskah | Naskah tesis                               |
| 10        | Sidang dan revisi                        | Naskah revisi                              |

# 3.9.2 Estimasi Waktu Eksperimen Utama

Waktu G4 diperkirakan dari hasil pilot. Untuk satu kondisi tidak tersensor, waktu pengukuran adalah (w + n) kali median _execution time_ ditambah satu eksekusi _plan_, dengan w jumlah eksekusi _warm-up_ (3 sampai 10) dan n = 5 atau 3 menurut Subbab 3.6.4. Kondisi tersensor memerlukan paling lama τ untuk _warm-up_ ditambah pengambilan _plan_ tanpa ANALYZE. Waktu pembuatan indeks, VACUUM (ANALYZE), dan _restart_ layanan ditambahkan pada setiap pergantian level (Subbab 3.6.5). Pemeriksaan ulang I0 menambah paling banyak 12 kondisi; kondisi yang tersensor pada eksekusi pertama tidak dicek ulang (Subbab 3.6.5).

Estimasi dari durasi blok pilot v2 (start eksekusi pertama sampai akhir terakhir): SF1 I1 3 menit 29 detik, SF1 I2 3 menit 7 detik, SF10 I2 19 menit 51 detik, SF10 I1 96 menit 47 detik; SF1 I0 22 menit 41 detik dengan dua kondisi tersensor pada τ = 10 menit. Pada G4 (τ = 60 menit) tiap kondisi tersensor memerlukan paling lama 60 menit, sehingga blok I0 pada tiap skala memerlukan ±2 jam bila dua kondisi O tersensor. Bila suatu kondisi O pada I0 selesai antara 10 dan 60 menit, kondisi itu memerlukan satu warm-up, tiga eksekusi terukur, dan satu eksekusi plan, hingga ±5 jam. Total pengukuran diperkirakan ±7 jam (di luar persiapan blok) bila kondisi O pada I0 tersensor, dan dapat mencapai ±25 jam bila tidak ⚠ nilai SF10 I0 adalah ekstrapolasi.

# DAFTAR PUSTAKA

\[1\] J. Kossmann, T. Papenbrock, dan F. Naumann, "Data Dependencies For Query Optimization: A Survey," _The VLDB Journal_, vol. 31, no. 1, hlm. 1–22, Jun 2021, doi: 10.1007/s00778-021-00676-3.

\[2\] V. Leis, A. Gubichev, A. Mirchev, P. Boncz, A. Kemper, dan T. Neumann, "How Good Are Query Optimizers, Really?," _Proceedings of the VLDB Endowment_, vol. 9, no. 3, hlm. 204–215, Nov 2015, doi: 10.14778/2850583.2850594.

\[3\] A. Ramdhani dan S. Widodo, "Comparative Analysis Of B-Tree and Hash Indexes for Postgresql Query Optimization," _JURTEKSI (jurnal Teknologi dan Sistem Informasi)_, vol. 12, no. 3, hlm. 461–468, Jun 2026, doi: 10.33330/jurteksi.v12i3.4653.

\[4\] S. Dharwada, H. Devrani, J. Haritsa, dan H. Doraiswamy, "Query Rewriting via LLMs," Sep 2025, Diakses: 8 Oktober 2026. \[Daring\]. Tersedia pada: <http://arxiv.org/abs/2502.12918>

\[5\] A. Hamadou, A. Aziz Issaka Hassane, H. Naroua, A. Nasser Abdou Hama, A. Salame Salissou, dan I. Mouazamou Laoualy Chaharou, "A Comparative Study Of Indexing Strategies For Boosting PostgreSQL Query Performance," _Int. J. Adv. Res. (Indore)._, vol. 14, no. 05, hlm. 844–853, Mei 2026, doi: 10.21474/IJAR01/23486.

\[6\] T. Neumann, "Improving Unnesting of Complex Queries," dalam _Lecture Notes in Informatics (LNI), Proceedings - Series of the Gesellschaft fur Informatik (GI)_, Gesellschaft fur Informatik (GI), 2025, hlm. 25–47. doi: 10.18420/BTW2025-01.

\[7\] N. Bruno, C. Galindo-Legaria, dan M. Joshi, "Query Decorrelation in the Fabric Data Warehouse," dalam _Companion of the 2025 International Conference on Management of Data_, New York, NY, USA: ACM, Jun 2025, hlm. 297–309. doi: 10.1145/3722212.3724448.

\[8\] V. Leis, A. Gubichev, A. Mirchev, P. Boncz, A. Kemper, dan T. Neumann, "Still Asking: How Good Are Query Optimizers, Really?," _Proceedings of the VLDB Endowment_, vol. 18, no. 12, hlm. 5531–5536, Agu 2025, doi: 10.14778/3750601.3760521.

\[9\] PostgreSQL, "EXPLAIN." Diakses: 9 Oktober 2026. \[Daring\]. Tersedia pada: <https://www.postgresql.org/docs/18/sql-explain.html>

\[10\] L. Woltmann, K. Thiessat, C. Hartmann, D. Habich, dan W. Lehner, "FASTgres: Making Learned Query Optimizer Hinting Effective," _Proceedings of the VLDB Endowment_, vol. 16, no. 11, hlm. 3310–3322, Jul 2023, doi: 10.14778/3611479.3611528.

\[11\] C. Galindo-Legaria dan M. Joshi, "Orthogonal Optimization of Subqueries and Aggregation," dalam _Proceedings of the 2001 ACM SIGMOD international conference on Management of data_, New York, NY, USA: ACM, Mei 2001, hlm. 571–581. doi: 10.1145/375663.375748.

\[12\] PostgreSQL, "Indexes." Diakses: 8 Oktober 2026. \[Daring\]. Tersedia pada: <https://www.postgresql.org/docs/18/indexes.html>

\[13\] PostgreSQL, "Multicolumn Indexes." Diakses: 8 Oktober 2026. \[Daring\]. Tersedia pada: <https://www.postgresql.org/docs/18/indexes-multicolumn.html>

\[14\] PostgreSQL, "Combining Multiple Indexes." Diakses: 8 Oktober 2026. \[Daring\]. Tersedia pada: <https://www.postgresql.org/docs/18/indexes-bitmap-scans.html>

\[15\] PostgreSQL, "Index-Only Scans and Covering Indexes." Diakses: 8 Oktober 2026. \[Daring\]. Tersedia pada: <https://www.postgresql.org/docs/18/indexes-index-only-scans.html>

\[16\] R. Schlosser, M. Weisgut, L. Hübscher, dan O. Nordemann, "Robust Index Selection for Stochastic Dynamic Workloads," _SN Comput. Sci._, vol. 4, no. 1, hlm. 59, Nov 2022, doi: 10.1007/s42979-022-01473-7.

\[17\] Transaction Processing Performance Council (TPC), "TPC-H Benchmark Specification, Version 3.0.1." Diakses: 5 November 2026. \[Daring\]. Tersedia pada: <https://www.tpc.org/TPC_Documents_Current_Versions/pdf/TPC-H_v3.0.1.pdf>

\[18\] Z. Li, H. Yuan, H. Wang, G. Cong, dan L. Bing, "LLM-R2 : A Large Language Model Enhanced Rule-Based Rewrite System for Boosting Query Efficiency," _Proceedings of the VLDB Endowment_, vol. 18, no. 1, hlm. 53–65, Sep 2024, doi: 10.14778/3696435.3696440.

\[19\] W. Zhou, C. Lin, X. Zhou, dan G. Li, "Breaking It Down: An In-Depth Study of Index Advisors," _Proceedings of the VLDB Endowment_, vol. 17, no. 10, hlm. 2405–2418, Jun 2024, doi: 10.14778/3675034.3675035.

\[20\] A. Agrawal, T. Wang, dan D. Shasha, "DBTuneSuite: An Extendible Experimental Suite to Test the Time Performance of Multi-layer Tuning Options on Database Management Systems," Jan 2026, \[Daring\]. Tersedia pada: <http://arxiv.org/abs/2601.20015>

\[21\] PostgreSQL, "PostgreSQL 18 Released!" Diakses: 16 Oktober 2026. \[Daring\]. Tersedia pada: <https://www.postgresql.org/about/news/postgresql-18-3142/>

\[22\] PostgreSQL, "Release 18.6." Diakses: 17 Oktober 2026. \[Daring\]. Tersedia pada: <https://www.postgresql.org/docs/18/release-18-6.html>

\[23\] PostgreSQL, "Planner/Optimizer." Diakses: 16 Oktober 2026. \[Daring\]. Tersedia pada: <https://www.postgresql.org/docs/18/planner-optimizer.html>

\[24\] PostgreSQL Source Code git master, "subselect.c." Diakses: 17 Oktober 2026. \[Daring\]. Tersedia pada: <https://doxygen.postgresql.org/subselect_8c_source.html>

\[25\] Alibaba Cloud, "Correlated subquery pull-up." Diakses: 16 Oktober 2026. \[Daring\]. Tersedia pada: <https://help.aliyun.com/en/polardb/polardb-for-postgresql/associated-subquery-pull-up>

\[26\] Tencent Cloud, "子查询上拉优化 (Subquery pull-up optimization)." Diakses: 16 Oktober 2026. \[Daring\]. Tersedia pada: <https://cloud.tencent.com/document/product/409/134631>

\[27\] PostgreSQL, "Using EXPLAIN." Diakses: 8 Oktober 2026. \[Daring\]. Tersedia pada: <https://www.postgresql.org/docs/18/using-explain.html>

\[28\] T. Neumann, "A Formalization of Top-Down Unnesting," Jul 2026, \[Daring\]. Tersedia pada: <http://arxiv.org/abs/2412.04294>

\[29\] PostgreSQL, "Statistics Used by the Planner." Diakses: 29 November 2026. \[Daring\]. Tersedia pada: <https://www.postgresql.org/docs/18/planner-stats.html>

\[30\] PostgreSQL, "Query Planning." Diakses: 29 November 2026. \[Daring\]. Tersedia pada: <https://www.postgresql.org/docs/18/runtime-config-query.html>

\[31\] PostgreSQL, "Functions and Operators." Diakses: 17 Oktober 2026. \[Daring\]. Tersedia pada: <https://www.postgresql.org/docs/18/functions-admin.html>

\[32\] P. Fent, A. Birler, dan T. Neumann, "Practical planning and execution of groupjoin and nested aggregates," _The VLDB Journal_, vol. 32, no. 6, hlm. 1165–1190, Nov 2023, doi: 10.1007/s00778-022-00765-x.

\[33\] M. Dreseler, M. Boissier, T. Rabl, dan M. Uflacker, "Quantifying TPC-H Choke Points and Their Optimizations," _Proceedings of the VLDB Endowment_, vol. 13, no. 8, hlm. 1206–1220, Apr 2020, doi: 10.14778/3389133.3389138.

\[34\] D. C. Montgomery, _Design and Analysis of Experiments_, 10 ed. Wiley, 2020.

\[35\] M. Raasveldt, P. Holanda, T. Gubner, dan H. Mühleisen, "Fair Benchmarking Considered Difficult," dalam _Proceedings of the Workshop on Testing Database Systems_, New York, NY, USA: ACM, Jun 2018, hlm. 1–6. doi: 10.1145/3209950.3209955.

\[36\] T. Taipalus, "Database Management System Performance Comparisons: A Systematic Literature Review," _Journal of Systems and Software_, vol. 208, hlm. 111872, Feb 2024, doi: 10.1016/j.jss.2023.111872.

\[37\] Intel Corporation, "Intel Core i5-10300H Processor (8M Cache, up to 4.50 GHz)." Diakses: 1 November 2026. \[Daring\]. Tersedia pada: <https://www.intel.com/content/www/us/en/products/sku/201839/intel-core-i510300h-processor-8m-cache-up-to-4-50-ghz/specifications.html>

\[38\] PostgreSQL, "Resource Consumption." Diakses: 1 November 2026. \[Daring\]. Tersedia pada: <https://www.postgresql.org/docs/18/runtime-config-resource.html>

\[39\] T. Kalibera dan R. Jones, "Quantifying Performance Changes with Effect Size Confidence Intervals," Jul 2020, \[Daring\]. Tersedia pada: <http://arxiv.org/abs/2007.10899>

&nbsp;

Lampiran A  
Persiapan Dataset, DDL, dan Konfigurasi Database

**Lampiran A.1 Informasi dan Versi Perangkat**

Informasi dan versi perangkat yang digunakan disajikan pada Tabel A.1.

Tabel A.1 Informasi dan Versi Perangkat

| **Komponen**   | **Spesifikasi**                         | **Versi**                                                                     |
| -------------- | --------------------------------------- | ----------------------------------------------------------------------------- |
| DBMS           | PostgreSQL                              | PostgreSQL 18.6 on x86_64-windows, compiled by msvc-19.44.35229, 64-bit       |
| _Benchmark_    | TPC-H                                   | 3.0.1                                                                         |
| Data Generator | dbgen (paket TPC-H _Tools_ 3.0.1)       | Version 3.0.0 build 0; dibangun dengan Visual Studio, konfigurasi _Debug_ x64 |
| Sistem Operasi | Edition Windows 10 Home Single Language | 22H2                                                                          |
| Prosesor       | Intel Core i5-10300H                    | 4 Core, 8 Logical Processors                                                  |
| Memori         | RAM 8 GB                                | 7,84 GB usable                                                                |
| Penyimpanan    | SSD                                     | 477 GB                                                                        |

**Lampiran A.2 Skrip Pembentukan Schema dan PK**

Skrip berikut digunakan untuk membentuk delapan tabel berdasarkan skema TPC-H dan mendefinisikan _primary key_ pada masing-masing tabel.

```
CREATE TABLE region (
    r_regionkey  INTEGER NOT NULL,
    r_name       CHAR(25) NOT NULL,
    r_comment    VARCHAR(152)
);
CREATE TABLE nation (
    n_nationkey  INTEGER NOT NULL,
    n_name       CHAR(25) NOT NULL,
    n_regionkey  INTEGER NOT NULL,
    n_comment    VARCHAR(152)
);
CREATE TABLE part (
    p_partkey     INTEGER NOT NULL,
    p_name        VARCHAR(55) NOT NULL,
    p_mfgr        CHAR(25) NOT NULL,
    p_brand       CHAR(10) NOT NULL,
    p_type        VARCHAR(25) NOT NULL,
    p_size        INTEGER NOT NULL,
    p_container   CHAR(10) NOT NULL,
    p_retailprice NUMERIC(15,2) NOT NULL,
    p_comment     VARCHAR(23) NOT NULL
);
CREATE TABLE supplier (
    s_suppkey   INTEGER NOT NULL,
    s_name      CHAR(25) NOT NULL,
    s_address   VARCHAR(40) NOT NULL,
    s_nationkey INTEGER NOT NULL,
    s_phone     CHAR(15) NOT NULL,
    s_acctbal   NUMERIC(15,2) NOT NULL,
    s_comment   VARCHAR(101) NOT NULL
);
CREATE TABLE partsupp (
    ps_partkey    INTEGER NOT NULL,
    ps_suppkey    INTEGER NOT NULL,
    ps_availqty   INTEGER NOT NULL,
    ps_supplycost NUMERIC(15,2) NOT NULL,
    ps_comment    VARCHAR(199) NOT NULL
);
CREATE TABLE customer (
    c_custkey    INTEGER NOT NULL,
    c_name       VARCHAR(25) NOT NULL,
    c_address    VARCHAR(40) NOT NULL,
    c_nationkey  INTEGER NOT NULL,
    c_phone      CHAR(15) NOT NULL,
    c_acctbal    NUMERIC(15,2) NOT NULL,
    c_mktsegment CHAR(10) NOT NULL,
    c_comment    VARCHAR(117) NOT NULL
);
CREATE TABLE orders (
    o_orderkey      INTEGER NOT NULL,
    o_custkey       INTEGER NOT NULL,
    o_orderstatus   CHAR(1) NOT NULL,
    o_totalprice    NUMERIC(15,2) NOT NULL,
    o_orderdate     DATE NOT NULL,
    o_orderpriority CHAR(15) NOT NULL,
    o_clerk         CHAR(15) NOT NULL,
    o_shippriority  INTEGER NOT NULL,
    o_comment       VARCHAR(79) NOT NULL
);
CREATE TABLE lineitem (
    l_orderkey      INTEGER NOT NULL,
    l_partkey       INTEGER NOT NULL,
    l_suppkey       INTEGER NOT NULL,
    l_linenumber    INTEGER NOT NULL,
    l_quantity      NUMERIC(15,2) NOT NULL,
    l_extendedprice NUMERIC(15,2) NOT NULL,
    l_discount      NUMERIC(15,2) NOT NULL,
    l_tax           NUMERIC(15,2) NOT NULL,
    l_returnflag    CHAR(1) NOT NULL,
    l_linestatus    CHAR(1) NOT NULL,
    l_shipdate      DATE NOT NULL,
    l_commitdate    DATE NOT NULL,
    l_receiptdate   DATE NOT NULL,
    l_shipinstruct  CHAR(25) NOT NULL,
    l_shipmode      CHAR(10) NOT NULL,
    l_comment       VARCHAR(44) NOT NULL
);
ALTER TABLE region
    ADD CONSTRAINT pk_region
    PRIMARY KEY (r_regionkey);
ALTER TABLE nation
    ADD CONSTRAINT pk_nation
    PRIMARY KEY (n_nationkey);
ALTER TABLE part
    ADD CONSTRAINT pk_part
    PRIMARY KEY (p_partkey);
ALTER TABLE supplier
    ADD CONSTRAINT pk_supplier
    PRIMARY KEY (s_suppkey);
ALTER TABLE partsupp
    ADD CONSTRAINT pk_partsupp
    PRIMARY KEY (ps_partkey, ps_suppkey);
ALTER TABLE customer
    ADD CONSTRAINT pk_customer
    PRIMARY KEY (c_custkey);
ALTER TABLE orders
    ADD CONSTRAINT pk_orders
    PRIMARY KEY (o_orderkey);
ALTER TABLE lineitem
    ADD CONSTRAINT pk_lineitem
    PRIMARY KEY (l_orderkey, l_linenumber);
```

**Lampiran A.3 Skrip Pembentukan FK**

Skrip berikut digunakan untuk mendefinisikan _foreign key_ pada masing-masing tabel.

```
ALTER TABLE nation
    ADD CONSTRAINT fk_nation_region
    FOREIGN KEY (n_regionkey)
    REFERENCES region (r_regionkey);
ALTER TABLE supplier
    ADD CONSTRAINT fk_supplier_nation
    FOREIGN KEY (s_nationkey)
    REFERENCES nation (n_nationkey);
ALTER TABLE partsupp
    ADD CONSTRAINT fk_partsupp_part
    FOREIGN KEY (ps_partkey)
    REFERENCES part (p_partkey);
ALTER TABLE partsupp
    ADD CONSTRAINT fk_partsupp_supplier
    FOREIGN KEY (ps_suppkey)
    REFERENCES supplier (s_suppkey);
ALTER TABLE customer
    ADD CONSTRAINT fk_customer_nation
    FOREIGN KEY (c_nationkey)
    REFERENCES nation (n_nationkey);
ALTER TABLE orders
    ADD CONSTRAINT fk_orders_customer
    FOREIGN KEY (o_custkey)
    REFERENCES customer (c_custkey);
ALTER TABLE lineitem
    ADD CONSTRAINT fk_lineitem_orders
    FOREIGN KEY (l_orderkey)
    REFERENCES orders (o_orderkey);
ALTER TABLE lineitem
    ADD CONSTRAINT fk_lineitem_partsupp
    FOREIGN KEY (l_partkey, l_suppkey)
    REFERENCES partsupp (ps_partkey, ps_suppkey);
ALTER TABLE lineitem
    ADD CONSTRAINT fk_lineitem_part
    FOREIGN KEY (l_partkey)
    REFERENCES part (p_partkey);
ALTER TABLE lineitem
    ADD CONSTRAINT fk_lineitem_supplier
    FOREIGN KEY (l_suppkey)
    REFERENCES supplier (s_suppkey);
```

**Lampiran A.4 Skrip Pembangkitan Dataset**

```
Set-Location "C:\Coding\thesis\tools\TPC-H V3.0.1\dbgen"
.\Debug\dbgen.exe -s 1 -f
Set-Location "C:\Coding\thesis\tools\TPC-H V3.0.1\dbgen"
.\Debug\dbgen.exe -s 10 -f
```

**Lampiran A.5 Skrip Pemuatan Dataset**

```
-- SF1
\set ON_ERROR_STOP on
BEGIN;
ALTER TABLE region ADD COLUMN dbgen_extra TEXT;
ALTER TABLE nation ADD COLUMN dbgen_extra TEXT;
ALTER TABLE part ADD COLUMN dbgen_extra TEXT;
ALTER TABLE supplier ADD COLUMN dbgen_extra TEXT;
ALTER TABLE partsupp ADD COLUMN dbgen_extra TEXT;
ALTER TABLE customer ADD COLUMN dbgen_extra TEXT;
ALTER TABLE orders ADD COLUMN dbgen_extra TEXT;
ALTER TABLE lineitem ADD COLUMN dbgen_extra TEXT;
\copy region FROM 'C:/Coding/thesis/dataset/SF1/region.tbl' WITH (FORMAT text, DELIMITER '|')
\copy nation FROM 'C:/Coding/thesis/dataset/SF1/nation.tbl' WITH (FORMAT text, DELIMITER '|')
\copy part FROM 'C:/Coding/thesis/dataset/SF1/part.tbl' WITH (FORMAT text, DELIMITER '|')
\copy supplier FROM 'C:/Coding/thesis/dataset/SF1/supplier.tbl' WITH (FORMAT text, DELIMITER '|')
\copy partsupp FROM 'C:/Coding/thesis/dataset/SF1/partsupp.tbl' WITH (FORMAT text, DELIMITER '|')
\copy customer FROM 'C:/Coding/thesis/dataset/SF1/customer.tbl' WITH (FORMAT text, DELIMITER '|')
\copy orders FROM 'C:/Coding/thesis/dataset/SF1/orders.tbl' WITH (FORMAT text, DELIMITER '|')
\copy lineitem FROM 'C:/Coding/thesis/dataset/SF1/lineitem.tbl' WITH (FORMAT text, DELIMITER '|')
ALTER TABLE region DROP COLUMN dbgen_extra;
ALTER TABLE nation DROP COLUMN dbgen_extra;
ALTER TABLE part DROP COLUMN dbgen_extra;
ALTER TABLE supplier DROP COLUMN dbgen_extra;
ALTER TABLE partsupp DROP COLUMN dbgen_extra;
ALTER TABLE customer DROP COLUMN dbgen_extra;
ALTER TABLE orders DROP COLUMN dbgen_extra;
ALTER TABLE lineitem DROP COLUMN dbgen_extra;
COMMIT;
-- SF10
\set ON_ERROR_STOP on
BEGIN;
ALTER TABLE region ADD COLUMN dbgen_extra TEXT;
ALTER TABLE nation ADD COLUMN dbgen_extra TEXT;
ALTER TABLE part ADD COLUMN dbgen_extra TEXT;
ALTER TABLE supplier ADD COLUMN dbgen_extra TEXT;
ALTER TABLE partsupp ADD COLUMN dbgen_extra TEXT;
ALTER TABLE customer ADD COLUMN dbgen_extra TEXT;
ALTER TABLE orders ADD COLUMN dbgen_extra TEXT;
ALTER TABLE lineitem ADD COLUMN dbgen_extra TEXT;
\copy region FROM 'C:/Coding/thesis/dataset/SF10/region.tbl' WITH (FORMAT text, DELIMITER '|')
\copy nation FROM 'C:/Coding/thesis/dataset/SF10/nation.tbl' WITH (FORMAT text, DELIMITER '|')
\copy part FROM 'C:/Coding/thesis/dataset/SF10/part.tbl' WITH (FORMAT text, DELIMITER '|')
\copy supplier FROM 'C:/Coding/thesis/dataset/SF10/supplier.tbl' WITH (FORMAT text, DELIMITER '|')
\copy partsupp FROM 'C:/Coding/thesis/dataset/SF10/partsupp.tbl' WITH (FORMAT text, DELIMITER '|')
\copy customer FROM 'C:/Coding/thesis/dataset/SF10/customer.tbl' WITH (FORMAT text, DELIMITER '|')
\copy orders FROM 'C:/Coding/thesis/dataset/SF10/orders.tbl' WITH (FORMAT text, DELIMITER '|')
\copy lineitem FROM 'C:/Coding/thesis/dataset/SF10/lineitem.tbl' WITH (FORMAT text, DELIMITER '|')
ALTER TABLE region DROP COLUMN dbgen_extra;
ALTER TABLE nation DROP COLUMN dbgen_extra;
ALTER TABLE part DROP COLUMN dbgen_extra;
ALTER TABLE supplier DROP COLUMN dbgen_extra;
ALTER TABLE partsupp DROP COLUMN dbgen_extra;
ALTER TABLE customer DROP COLUMN dbgen_extra;
ALTER TABLE orders DROP COLUMN dbgen_extra;
ALTER TABLE lineitem DROP COLUMN dbgen_extra;
COMMIT;
```

**Lampiran A.6 Skrip VACUUM dan ANALYZE**

```
VACUUM (ANALYZE, VERBOSE);
ANALYZE VERBOSE;
```

**Lampiran A.7 Skrip Verifikasi Database**

Skrip yang digunakan untuk memverifikasi basis data disajikan pada Tabel A.2.

Tabel A.2 Skrip Verifikasi Database

| **Verifikasi** | **Skrip**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| -------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Konstrain      | `SELECT`<br>`CASE contype`<br>`WHEN 'p' THEN 'PRIMARY KEY'`<br>`WHEN 'f' THEN 'FOREIGN KEY'`<br>`END AS constraint_type,`<br>`COUNT(*) AS total_constraints`<br>`FROM pg_constraint`<br>`WHERE connamespace = 'public'::regnamespace`<br>`AND contype IN ('p', 'f')`<br>`GROUP BY contype`<br>`ORDER BY contype;`<br>`SELECT`<br>`conname AS constraint_name,`<br>`CASE contype`<br>`WHEN 'p' THEN 'PRIMARY KEY'`<br>`WHEN 'f' THEN 'FOREIGN KEY'`<br>`END AS constraint_type,`<br>`pg_get_constraintdef(oid) AS definition`<br>`FROM pg_constraint`<br>`WHERE connamespace = 'public'::regnamespace`<br>`AND contype IN ('p', 'f')`<br>`ORDER BY contype, conname;`<br>`SELECT`<br>`conname AS constraint_name,`<br>`convalidated AS is_validated`<br>`FROM pg_constraint`<br>`WHERE connamespace = 'public'::regnamespace`<br>`AND contype IN ('p', 'f')`<br>`ORDER BY conname;` |
| Jumlah Dataset | `SELECT 'region' AS table_name, COUNT(*) AS row_count FROM region`<br>`UNION ALL`<br>`SELECT 'nation', COUNT(*) FROM nation`<br>`UNION ALL`<br>`SELECT 'part', COUNT(*) FROM part`<br>`UNION ALL`<br>`SELECT 'supplier', COUNT(*) FROM supplier`<br>`UNION ALL`<br>`SELECT 'partsupp', COUNT(*) FROM partsupp`<br>`UNION ALL`<br>`SELECT 'customer', COUNT(*) FROM customer`<br>`UNION ALL`<br>`SELECT 'orders', COUNT(*) FROM orders`<br>`UNION ALL`<br>`SELECT 'lineitem', COUNT(*) FROM lineitem`<br>`ORDER BY table_name;`                                                                                                                                                                                                                                                                                                                                                     |

**Lampiran A.8 Bukti Hasil Verifikasi**

Hasil verifikasi jumlah _record_ SF1 disajikan pada Tabel A.3 dan hasil untuk SF10 pada Tabel A.4. Laporan verifikasi _constraint_ SF1 dan SF10 disajikan pada Tabel A.5.

Tabel A.3 Hasil Verifikasi Jumlah Record SF1

| **Tabel** | **Jumlah Record** |
| --------- | ----------------- |
| customer  | 150.000           |
| lineitem  | 6.001.215         |
| nation    | 25                |
| orders    | 1.500.000         |
| part      | 200.000           |
| partsupp  | 800.000           |
| region    | 5                 |
| supplier  | 10.000            |
| Total     | 8.661.245         |

Tabel A.4 Hasil Verifikasi Jumlah Record SF10

| **Tabel** | **Jumlah Record** |
| --------- | ----------------- |
| customer  | 1.500.000         |
| lineitem  | 59.986.052        |
| nation    | 25                |
| orders    | 15.000.000        |
| part      | 2.000.000         |
| partsupp  | 8.000.000         |
| region    | 5                 |
| supplier  | 100.000           |
| Total     | 86.586.082        |

Tabel A.5 Laporan Verifikasi

| **Laporan**                        | **Isi**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| ---------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Laporan Validasi SF1               | `TPC-H DATASET VALIDATION`<br>`=======================`<br>`Scale Factor: SF1`<br>`DBGEN Version: 3.0.0 build 0`<br>`Generation Status: SUCCESS`<br>`Generated files: 8`<br>`Empty files: 0`<br>`Generation Command:`<br>`dbgen.exe -v -f -s 1`<br>`Validation Method:`<br>`PowerShell line-by-line file reading`<br>`Table Row Counts:`<br>`Table RowCount SizeBytes`<br>`----- -------- ---------`<br>`customer 150000 24496144`<br>`lineitem 6001215 765864502`<br>`nation 25 2249`<br>`orders 1500000 173452161`<br>`part 200000 24335125`<br>`partsupp 800000 119784616`<br>`region 5 394`<br>`supplier 10000 1419184`<br>`Validation Result:`<br>`All eight tables match the expected SF1 row counts.`<br>`All generated files are non-empty.`<br>`Validation Date:`<br>`2026-11-11`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| Laporan Validasi SF10              | `TPC-H DATASET VALIDATION`<br>`=======================`<br>`Scale Factor: SF10`<br>`DBGEN Version: 3.0.0 build 0`<br>`Generation Status: SUCCESS`<br>`Generated files: 8`<br>`Empty files: 0`<br>`Generation Command:`<br>`dbgen.exe -v -f -s 10`<br>`Validation Method:`<br>`PowerShell line-by-line file reading`<br>`Table Row Counts:`<br>`Table RowCount SizeBytes`<br>`----- -------- ---------`<br>`customer 1500000 246347642`<br>`lineitem 59986052 7835713740`<br>`nation 25 2249`<br>`orders 15000000 1764195031`<br>`part 2000000 245336157`<br>`partsupp 8000000 1212850769`<br>`region 5 394`<br>`supplier 100000 14276368`<br>`Validation Result:`<br>`All eight tables match the expected SF10 row counts.`<br>`All generated files are non-empty.`<br>`Validation Date:`<br>`2026-11-11`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| Manifest SHA-256                   | `TPC-H DBGEN TOOL MANIFEST`<br>`========================`<br>`Tool:`<br>`TPC-H Database Population Generator (DBGEN)`<br>`Source directory:`<br>`C:\Coding\thesis\tools\TPC-H V3.0.1\dbgen`<br>`Executable:`<br>`dbgen.exe`<br>`Executable path:`<br>`C:\Coding\thesis\tools\TPC-H V3.0.1\dbgen\Debug\dbgen.exe`<br>`DBGEN version:`<br>`3.0.0`<br>`DBGEN release:`<br>`3.0.0 build 0`<br>`Source release.h:`<br>`VERSION = 3`<br>`RELEASE = 0`<br>`PATCH = 0`<br>`BUILD = 0`<br>`Random seed configuration:`<br>`Defined internally in rnd.h.`<br>`No custom seed modification.`<br>`Scale factors:`<br>`SF1`<br>`SF10`<br>`Generation parameters:`<br>`-v -f -s 1`<br>`-v -f -s 10`<br>`Compiler:`<br>`Microsoft Visual Studio v18.12.0`<br>`Build configuration:`<br>`Debug`<br>`X64`<br>`Executable SHA256:`<br>`03C02EEED4B2FE469BC456D8A8E5D0328CD74229DA8628476E2A299209F3CBBB`<br>`release.h SHA256:`<br>`C44582A90A77B0818D313174F9F0763021F14DD0E2EAA83A6F2A926E28DA6519`<br>`rnd.h SHA256:`<br>`DBBB31D88F218A1B7F99D87A26E6D64B3A2A22090275A453F9D8D0F0040091A6`<br>`dists.dss SHA256:`<br>`4DC56300DE1E5AC5E1900519794538E2B5D1B6CAF5CD55703BF53000DD748876`<br>`Generation date:`<br>`2026-11-11`<br>`Notes:`<br>`The original DBGEN source files and random seed definitions`<br>`were not modified for dataset generation.`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| Bukti Jumlah FK dan Indeks PK SF1  | `TPC-H CONSTRAINT VALIDATION REPORT`<br>`==================================`<br>`A. GENERAL INFORMATION`<br>`----------------------`<br>`Benchmark : TPC-H 3.0.1`<br>`DBMS : PostgreSQL 18.6`<br>`Database Name : tpch_sf1`<br>`Scale Factor : SF1`<br>`Execution Date : 2026-11-12 00:12`<br>`Validation Status: SUCCESS`<br>`B. PRIMARY KEY VALIDATION`<br>`-------------------------`<br>`Expected PK Constraints : 8`<br>`Actual PK Constraints : 8`<br>`PK Validation Status : SUCCESS`<br>`Constraint Name Table Columns`<br>`--------------- ----- -------`<br>`pk_customer customer c_custkey`<br>`pk_lineitem lineitem l_orderkey, l_linenumber`<br>`pk_nation nation n_nationkey`<br>`pk_orders orders o_orderkey`<br>`pk_part part p_partkey`<br>`pk_partsupp partsupp ps_partkey, ps_suppkey`<br>`pk_region region r_regionkey`<br>`pk_supplier supplier s_suppkey`<br>`C. FOREIGN KEY VALIDATION`<br>`-------------------------`<br>`Expected FK Constraints : 10`<br>`Actual FK Constraints : 10`<br>`FK Validation Status : SUCCESS`<br>`Constraint Name Table Referenced Table`<br>`--------------- ----- ----------------`<br>`fk_nation_region nation region`<br>`fk_supplier_nation supplier nation`<br>`fk_partsupp_part partsupp part`<br>`fk_partsupp_supplier partsupp supplier`<br>`fk_customer_nation customer nation`<br>`fk_orders_customer orders customer`<br>`fk_lineitem_orders lineitem orders`<br>`fk_lineitem_partsupp lineitem partsupp`<br>`fk_lineitem_part lineitem part`<br>`fk_lineitem_supplier lineitem supplier`<br>`D. VALIDATION SUMMARY`<br>`---------------------`<br>`Constraint Type Expected Actual Status`<br>`--------------- -------- ------ ------`<br>`Primary Key 8 8 SUCCESS`<br>`Foreign Key 10 10 SUCCESS`<br>`Total 18 18 SUCCESS`<br>`Overall Validation Status : SUCCESS`<br>`E. NOTES`<br>`--------`<br>`1. Constraints were applied after dataset loading.`<br>`2. Primary keys are defined according to the TPC-H schema.`<br>`3. Foreign keys are defined according to the TPC-H relationships.`<br>`4. Primary key constraints automatically create supporting indexes.`<br>`5. No additional experimental indexes (I1/I2) have been created.`<br>`6. No query performance measurements have been conducted.`<br>`END OF REPORT`   |
| Bukti Jumlah FK dan Indeks PK SF10 | `TPC-H CONSTRAINT VALIDATION REPORT`<br>`==================================`<br>`A. GENERAL INFORMATION`<br>`----------------------`<br>`Benchmark : TPC-H 3.0.1`<br>`DBMS : PostgreSQL 18.6`<br>`Database Name : tpch_sf10`<br>`Scale Factor : SF10`<br>`Execution Date : 2026-11-12 00:30`<br>`Validation Status: SUCCESS`<br>`B. PRIMARY KEY VALIDATION`<br>`-------------------------`<br>`Expected PK Constraints : 8`<br>`Actual PK Constraints : 8`<br>`PK Validation Status : SUCCESS`<br>`Constraint Name Table Columns`<br>`--------------- ----- -------`<br>`pk_customer customer c_custkey`<br>`pk_lineitem lineitem l_orderkey, l_linenumber`<br>`pk_nation nation n_nationkey`<br>`pk_orders orders o_orderkey`<br>`pk_part part p_partkey`<br>`pk_partsupp partsupp ps_partkey, ps_suppkey`<br>`pk_region region r_regionkey`<br>`pk_supplier supplier s_suppkey`<br>`C. FOREIGN KEY VALIDATION`<br>`-------------------------`<br>`Expected FK Constraints : 10`<br>`Actual FK Constraints : 10`<br>`FK Validation Status : SUCCESS`<br>`Constraint Name Table Referenced Table`<br>`--------------- ----- ----------------`<br>`fk_nation_region nation region`<br>`fk_supplier_nation supplier nation`<br>`fk_partsupp_part partsupp part`<br>`fk_partsupp_supplier partsupp supplier`<br>`fk_customer_nation customer nation`<br>`fk_orders_customer orders customer`<br>`fk_lineitem_orders lineitem orders`<br>`fk_lineitem_partsupp lineitem partsupp`<br>`fk_lineitem_part lineitem part`<br>`fk_lineitem_supplier lineitem supplier`<br>`D. VALIDATION SUMMARY`<br>`---------------------`<br>`Constraint Type Expected Actual Status`<br>`--------------- -------- ------ ------`<br>`Primary Key 8 8 SUCCESS`<br>`Foreign Key 10 10 SUCCESS`<br>`Total 18 18 SUCCESS`<br>`Overall Validation Status : SUCCESS`<br>`E. NOTES`<br>`--------`<br>`1. Constraints were applied after dataset loading.`<br>`2. Primary keys are defined according to the TPC-H schema.`<br>`3. Foreign keys are defined according to the TPC-H relationships.`<br>`4. Primary key constraints automatically create supporting indexes.`<br>`5. No additional experimental indexes (I1/I2) have been created.`<br>`6. No query performance measurements have been conducted.`<br>`END OF REPORT` |

**Lampiran A.9 Konfigurasi PostgreSQL**

Konfigurasi PostgreSQL yang berlaku pada G0 disajikan pada Tabel A.6.

Tabel A.6 Konfigurasi PostgreSQL pada G0

| **Parameter**                                                                                      | **Nilai**                                                                                                                                                      |
| -------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| shared_buffers                                                                                     | 1GB (semula 2 GB pada G0; diubah sebelum G3, Subbab 3.4.3)                                                                                                     |
| work_mem                                                                                           | 64MB                                                                                                                                                           |
| maintenance_work_mem                                                                               | 1GB                                                                                                                                                            |
| effective_cache_size                                                                               | 4GB                                                                                                                                                            |
| jit                                                                                                | off                                                                                                                                                            |
| statement_timeout                                                                                  | 0 pada server; 60 menit pada sesi pengukuran                                                                                                                   |
| autovacuum                                                                                         | on pada G0 dan G1; off sejak pilot                                                                                                                             |
| max_parallel_workers_per_gather, random_page_cost, io_method, io_workers, effective_io_concurrency | effective_io_concurrency 16, hash_mem_multiplier 2, io_method worker, io_workers 3, max_parallel_workers_per_gather 2, random_page_cost 4, track_io_timing off |

Pemuatan data dilakukan pada konfigurasi bawaan (shared_buffers 128 MB, work_mem 4 MB). Konfigurasi tersebut tidak dipakai untuk pengukuran. Hasil verifikasi _encoding_ dan kolasi disajikan pada Tabel A.7.

Tabel A.7 Hasil Verifikasi Encoding dan Kolasi

| **datname** | **encoding** | **datcollate**         | **datctype**           | **datlocprovider** |
| ----------- | ------------ | ---------------------- | ---------------------- | ------------------ |
| tpch_mini   | UTF8         | C                      | C                      | c                  |
| tpch_sf01   | UTF8         | English_Indonesia.1252 | English_Indonesia.1252 | c                  |
| tpch_sf1    | UTF8         | English_Indonesia.1252 | English_Indonesia.1252 | c                  |
| tpch_sf10   | UTF8         | English_Indonesia.1252 | English_Indonesia.1252 | c                  |

tpch_mini hanya untuk validasi ekuivalensi.

**Lampiran A.10 Verifikasi SF0.1**

_Dataset_ SF0.1 dibangkitkan dengan dbgen dan prosedur yang sama seperti SF1 dan SF10 (Lampiran A.4). _Dataset_ ini hanya dipakai pada validasi ekuivalensi (G1), bukan pada pilot maupun pengukuran (Subbab 3.3.3). Hasil verifikasi jumlah _record_ SF0.1 disajikan pada Tabel A.8, dan ringkasan verifikasi _constraint_\-nya pada Tabel A.9.

Tabel A.8 Hasil Verifikasi Jumlah Record SF0.1

| **Tabel** | **Jumlah di basis data** | **Jumlah baris berkas .tbl** | **Kardinalitas acuan**   | **Status** |
| --------- | ------------------------ | ---------------------------- | ------------------------ | ---------- |
| customer  | 15.000                   | 15.000                       | SF × 150.000 = 15.000    | Sesuai     |
| lineitem  | 600.572                  | 600.572                      | Mengikuti hasil dbgen    | Sesuai     |
| nation    | 25                       | 25                           | 25                       | Sesuai     |
| orders    | 150.000                  | 150.000                      | SF × 1.500.000 = 150.000 | Sesuai     |
| part      | 20.000                   | 20.000                       | SF × 200.000 = 20.000    | Sesuai     |
| partsupp  | 80.000                   | 80.000                       | SF × 800.000 = 80.000    | Sesuai     |
| region    | 5                        | 5                            | 5                        | Sesuai     |
| supplier  | 1.000                    | 1.000                        | SF × 10.000 = 1.000      | Sesuai     |
| Total     | 866.602                  | 866.602                      |                          |            |

Tabel A.9 Ringkasan Verifikasi Constraint SF0.1

| **Pemeriksaan** | **Diharapkan** | **Aktual** | **Status** |
| --------------- | -------------- | ---------- | ---------- |
| _Primary key_   | 8              | 8          | Sesuai     |
| _Foreign key_   | 10             | 10         | Sesuai     |

**Lampiran A.11 Ukuran Basis Data dan Perhitungan Ruang Disk**

Ringkasan ukuran basis data dan ruang disk disajikan pada Tabel A.10.

Tabel A.10 Ringkasan Ukuran Basis Data dan Ruang Disk

| **Komponen**                                      | **GiB**  | **Dasar**                                                                                                                                |
| ------------------------------------------------- | -------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| tpch_sf10 (I0)                                    | 14       | Terukur                                                                                                                                  |
| tpch_sf1                                          | 1,5      | Terukur                                                                                                                                  |
| tpch_sf01 + tpch_mini                             | 0,16     | Terukur                                                                                                                                  |
| Salinan sementara tpch_sf1_eq                     | ≈ 1,7    | Estimasi: tpch_sf1 ditambah satu indeks l_partkey; dihapus setelah G1                                                                    |
| Tambahan I1 + I2 di SF10                          | ≤ 14     | Batas atas konservatif: diasumsikan tidak melebihi ukuran tpch_sf10 itu sendiri. Hasil ukur dari index_cost.sql hampir pasti lebih kecil |
| Berkas .tbl (SF0.1, SF1, SF1_regen, SF10)         | 11,68    | Terukur                                                                                                                                  |
| Subtotal                                          | 43,0     |                                                                                                                                          |
| Margin 20% (sortir ke berkas sementara, WAL, log) | 8,6      |                                                                                                                                          |
| **X**                                             | **≈ 52** |                                                                                                                                          |

**Lampiran A.12 Hash Berkas Data dan Uji Determinisme**

Hash SHA-256 berkas .tbl disajikan pada Tabel A.11.

Tabel A.11 Hash SHA-256 Berkas .tbl

| **SF**    | **File**     | **Hash**                                                          |
| --------- | ------------ | ----------------------------------------------------------------- |
| SF0.1     | customer.tbl | D47A436E075AC63161F7430B5FDBFFDC 26EAE03D7AF63B34645E1BABFA1B2CD2 |
|           | lineitem.tbl | C4C3D8F882955C9EAA32844DBC7071C3 11E6B9132633471DDEF7F6B56C60BA3F |
|           | nation.tbl   | 44C72856538EA7F4AEE55C1B164CF144 41E64C40081DB53005B530A7358F029B |
|           | orders.tbl   | C79389DF4EF118926DCCAD2F8CF5B767 9D74694121BFB7F5FF09697FFCB8D8F0 |
|           | part.tbl     | C2AA105ECE1ABECAE5424E5C352B2966 70CFEC6000A14B7E57A46204F7D4417E |
|           | partsupp.tbl | AF2FD6029208719276D8F59E246728DB E4CB80E3B1957DE17B80D46B685B4A2E |
|           | region.tbl   | F03079AA338C83C784CA11957A1325F2 62D255ED6FB1E1775A9C2F1645265E9F |
|           | supplier.tbl | B475D6E9BAFCE3F95B2E96EDD76700C1 B5F72B401DEE56C8185746267E4C689E |
| SF1       | customer.tbl | 8B244137E21A823C4CBA52A58C02B153 CC500F37FC4156ADF6C8797C50F8B33A |
|           | lineitem.tbl | 685FD14B69342CE76881C005BE32E090 63C88301C21E39B7F6D3981E606E048F |
|           | nation.tbl   | 44C72856538EA7F4AEE55C1B164CF144 41E64C40081DB53005B530A7358F029B |
|           | orders.tbl   | E369B185C564A8122C4290F49253C043 D139ABA18CA2279B683D21323887B09F |
|           | part.tbl     | 0BED48DA7C1560A0D991AB892AAB5D62 FEC48C9F87BE213ED6C89265A428E484 |
|           | partsupp.tbl | 53E03BFD62B0340A14DC867BF2A5A046 4FA8AEECED038B3C52A08F20570BCCD2 |
|           | region.tbl   | F03079AA338C83C784CA11957A1325F2 62D255ED6FB1E1775A9C2F1645265E9F |
|           | supplier.tbl | CD27F50384BE5300307FE69E5FA239A8 6A6A1D7DB76256FA6AB11A31B0E7151E |
| SF10      | customer.tbl | B8C9F496939909AD6D379322D2725A9B B981064DE7756CCC46E9A623902CD74B |
|           | lineitem.tbl | 111EE64971DB026E4C13FF37B927B221 D8AA8C885049755990C14E003B069E21 |
|           | nation.tbl   | 44C72856538EA7F4AEE55C1B164CF144 41E64C40081DB53005B530A7358F029B |
|           | orders.tbl   | FC97BD47FEC995AE9CF6F73E079CDCF7 EC82A91D30229748598B9F077C8DE4D4 |
|           | part.tbl     | F2B3090BCBDBAA13C95166732B0E18A1 CA24AC0A4DCB43F741FC005BB3BA5187 |
|           | partsupp.tbl | 306D101858DAF4CAAAEEA18DD9DFD423 12D20380563A568FD1EF30D32EA055C2 |
|           | region.tbl   | F03079AA338C83C784CA11957A1325F2 62D255ED6FB1E1775A9C2F1645265E9F |
|           | supplier.tbl | FD8949A1C607D046C4C10FA075586BCC 64D4AC0B027C883BBE2BD8BCC8170C4F |
| SF1_regen | customer.tbl | 8B244137E21A823C4CBA52A58C02B153 CC500F37FC4156ADF6C8797C50F8B33A |
|           | lineitem.tbl | 685FD14B69342CE76881C005BE32E090 63C88301C21E39B7F6D3981E606E048F |
|           | nation.tbl   | 44C72856538EA7F4AEE55C1B164CF144 41E64C40081DB53005B530A7358F029B |
|           | orders.tbl   | E369B185C564A8122C4290F49253C043 D139ABA18CA2279B683D21323887B09F |
|           | part.tbl     | 0BED48DA7C1560A0D991AB892AAB5D62 FEC48C9F87BE213ED6C89265A428E484 |
|           | partsupp.tbl | 53E03BFD62B0340A14DC867BF2A5A046 4FA8AEECED038B3C52A08F20570BCCD2 |
|           | region.tbl   | F03079AA338C83C784CA11957A1325F2 62D255ED6FB1E1775A9C2F1645265E9F |
|           | supplier.tbl | CD27F50384BE5300307FE69E5FA239A8 6A6A1D7DB76256FA6AB11A31B0E7151E |

Setiap nilai pada Tabel A.11 adalah SHA-256 lengkap (64 karakter) yang ditampilkan dalam dua bagian 32 karakter dan dibaca berurutan. Nilai yang sama tercatat pada documentation\\data-generation\\manifest\\tbl_sha256_SF\*.csv. Berkas CSV tersebut, bersama seluruh berkas bukti pada documentation\\, tercakup dalam MANIFEST_sha256.csv yang _hash_\-nya dicatat pada Tabel A.13.

Kedelapan berkas hasil pembangkitan ulang SF1 (SF1_regen) memiliki _hash_ yang identik dengan berkas SF1 asli. Dengan biner dbgen 3.0.1 yang sama dan _seed_ bawaan yang tetap, pembangkitan data SF1 pada lingkungan penelitian ini bersifat deterministik, sehingga data eksperimen dapat dibangkitkan ulang. Uji determinisme dilakukan pada SF1; SF0.1 dan SF10 tidak dibangkitkan ulang, dan keterbatasan ini dicatat. _Hash_ nation.tbl dan region.tbl sama pada seluruh skala karena kedua tabel itu berukuran tetap (25 dan 5 baris).

**Lampiran A.13 Pernyataan G0**

Ringkasan Pernyataan G0 disajikan pada Tabel A.12 dan identitas penguncian G0 pada Tabel A.13.

Tabel A.12 Ringkasan Pernyataan G0

| **No** | **Kriteria**                                                                                                                                                                                          | **Bukti**                                       | **Hasil** |
| ------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------- | --------- |
| 1      | PostgreSQL 18.6 terpasang                                                                                                                                                                             | version_G0.txt (Tabel A.1)                      | Lulus     |
| 2      | Parameter server sesuai konfigurasi G0 (shared_buffers 2 GB diubah menjadi 1GB sebelum G3, work_mem 64 MB, maintenance_work_mem 1 GB, effective_cache_size 4 GB, jit off; statement_timeout server 0) | pg_settings_G0.csv (Tabel A.6)                  | Lulus     |
| 3      | Encoding dan kolasi tercatat (tpch_sf01, tpch_sf1, tpch_sf10: UTF8, English_Indonesia.1252; tpch_mini: UTF8, C)                                                                                       | db_encoding_G0.csv (Tabel A.7)                  | Lulus     |
| 4      | Data dibangkitkan dengan dbgen 3.0.1, seed tetap; hash berkas .tbl tercatat                                                                                                                           | tbl_sha256_SF\*.csv, hashes_G0.txt (Tabel A.11) | Lulus     |
| 5      | Determinisme: SF1 dan SF1_regen identik                                                                                                                                                               | Tabel A.11                                      | Lulus     |
| 6      | Jumlah baris 8 tabel sesuai spesifikasi pada SF0.1, SF1, SF10                                                                                                                                         | Tabel A.3, Tabel A.4, Tabel A.8                 | Lulus     |
| 7      | Constraint lengkap: 8 PK dan 10 FK (total 18), FK ditambahkan setelah pemuatan data                                                                                                                   | Tabel A.5 dan Tabel A.9                         | Lulus     |
| 8      | Kondisi I0: 8 indeks (PK saja) pada setiap basis data                                                                                                                                                 | Tabel B.2                                       | Lulus     |
| 9      | Statistik planner diperbarui (ANALYZE) setelah pemuatan                                                                                                                                               | analyze.sql, log G0                             | Lulus     |
| 10     | Versi alat dan spesifikasi lingkungan tercatat                                                                                                                                                        | environment.txt                                 | Lulus     |
| 11     | Ruang disk: kosong 98,2 GiB ≥ X ≈ 52 GiB (I1 + I2 SF10 = batas atas, nilai aktual dicatat setelah G4)                                                                                                 | Tabel A.10                                      | Lulus     |

Tabel A.13 Identitas Penguncian G0

| **Butir**                   | **Nilai**                                                        |
| --------------------------- | ---------------------------------------------------------------- |
| Tanggal dan jam pernyataan  | 25 November 2026 00:45 WIB                                       |
| Tag Git                     | G0                                                               |
| Commit (7 karakter pertama) | 4a8e28e                                                          |
| SHA-256 MANIFEST_sha256.csv | 3D2DFC5996DCDAAC07CC20EEC79F608CE8A009C6932D0F892A5E53D5C6156803 |

Lampiran B  
Rancangan dan Implementasi Indeks I0, I1, dan I2

**Lampiran B.1 Inventaris Indeks I0, I1, dan I2**

Konfigurasi indeks dalam penelitian ini disusun secara kumulatif, yaitu I0 ⊂ I1 ⊂ I2. Konfigurasi I0 terdiri atas indeks yang terbentuk dari delapan _primary key_ pada skema TPC-H. Konfigurasi I1 menambahkan lima indeks B-tree satu kolom pada atribut _foreign key_ yang tidak tercakup sebagai kolom awal indeks I0. Konfigurasi I2 menambahkan empat indeks komposit atau _covering index_ untuk mendukung pola filter, korelasi, dan agregasi pada query Q2, Q17, dan Q20.

Seluruh indeks menggunakan metode B-tree. Indeks yang terbentuk dari _primary key_ bersifat unik (_unique_), sedangkan indeks tambahan I1 dan I2 bersifat tidak unik (_non-unique_). Kolom kunci dan kolom INCLUDE dibedakan secara eksplisit karena kolom INCLUDE hanya menyimpan atribut tambahan pada leaf page dan tidak menjadi bagian dari urutan pencarian kunci indeks.

Tabel B.1 menunjukkan nama indeks, tabel dan definisi indeks (urutan kolom kunci dan kolom INCLUDE, serta sifat keunikan), dan _query_ yang menjadi dasar pemilihan. Alasan pemilihan setiap level dirangkum pada Tabel 3.14.

Tabel B.1 Inventaris Indeks I0, I1, dan I2

| **No.** | **Level** | **Nama indeks**          | **Tabel dan definisi indeks**                                                    | **Query**    |
| ------- | --------- | ------------------------ | -------------------------------------------------------------------------------- | ------------ |
| 1       | I0        | pk_region                | region(r_regionkey) UNIQUE                                                       | Q2           |
| 2       | I0        | pk_nation                | nation(n_nationkey) UNIQUE                                                       | Q2           |
| 3       | I0        | pk_part                  | part(p_partkey) UNIQUE                                                           | Q2, Q17, Q20 |
| 4       | I0        | pk_supplier              | supplier(s_suppkey) UNIQUE                                                       | Q2, Q20      |
| 5       | I0        | pk_partsupp              | partsupp(ps_partkey, ps_suppkey) UNIQUE                                          | Q2, Q20      |
| 6       | I0        | pk_customer              | customer(c_custkey) UNIQUE                                                       | \-           |
| 7       | I0        | pk_orders                | orders(o_orderkey) UNIQUE                                                        | \-           |
| 8       | I0        | pk_lineitem              | lineitem(l_orderkey, l_linenumber) UNIQUE                                        | Q17, Q20     |
| 9       | I1        | ix1_nation_regionkey     | nation(n_regionkey)                                                              | Q2, Q20      |
| 10      | I1        | ix1_supplier_nationkey   | supplier(s_nationkey)                                                            | Q2, Q20      |
| 11      | I1        | ix1_partsupp_suppkey     | partsupp(ps_suppkey)                                                             | Q2, Q20      |
| 12      | I1        | ix1_lineitem_partkey     | lineitem(l_partkey)                                                              | Q17, Q20     |
| 13      | I1        | ix1_lineitem_suppkey     | lineitem(l_suppkey)                                                              | Q20          |
| 14      | I2        | ix2_lineitem_ps_cover    | lineitem(l_partkey, l_suppkey, l_shipdate) INCLUDE (l_quantity, l_extendedprice) | Q17, Q20     |
| 15      | I2        | ix2_part_brand_container | part(p_brand, p_container) INCLUDE (p_partkey)                                   | Q17          |
| 16      | I2        | ix2_part_size            | part(p_size) INCLUDE (p_partkey, p_type, p_mfgr)                                 | Q2           |
| 17      | I2        | ix2_partsupp_cover       | partsupp(ps_partkey) INCLUDE (ps_suppkey, ps_supplycost, ps_availqty)            | Q2, Q20      |

**Lampiran B.2 Skrip Pembuatan Indeks I1**

```
CREATE INDEX ix1_nation_regionkey
ON public.nation USING btree (n_regionkey);
CREATE INDEX ix1_supplier_nationkey
ON public.supplier USING btree (s_nationkey);
CREATE INDEX ix1_partsupp_suppkey
ON public.partsupp USING btree (ps_suppkey);
CREATE INDEX ix1_lineitem_partkey
ON public.lineitem USING btree (l_partkey);
CREATE INDEX ix1_lineitem_suppkey
ON public.lineitem USING btree (l_suppkey);
```

**Lampiran B.3 Skrip Pembuatan Indeks I2**

```
CREATE INDEX ix2_lineitem_ps_cover
ON public.lineitem USING btree
    (l_partkey, l_suppkey, l_shipdate)
INCLUDE (l_quantity, l_extendedprice);
CREATE INDEX ix2_part_brand_container
ON public.part USING btree
    (p_brand, p_container)
INCLUDE (p_partkey);
CREATE INDEX ix2_part_size
ON public.part USING btree
    (p_size)
INCLUDE (p_partkey, p_type, p_mfgr);
CREATE INDEX ix2_partsupp_cover
ON public.partsupp USING btree
    (ps_partkey)
INCLUDE (ps_suppkey, ps_supplycost, ps_availqty);
```

**Lampiran B.4 Skrip Pengembalian Konfigurasi ke I0**

```
DROP INDEX IF EXISTS public.ix2_lineitem_ps_cover;
DROP INDEX IF EXISTS public.ix2_part_brand_container;
DROP INDEX IF EXISTS public.ix2_part_size;
DROP INDEX IF EXISTS public.ix2_partsupp_cover;
DROP INDEX IF EXISTS public.ix1_nation_regionkey;
DROP INDEX IF EXISTS public.ix1_supplier_nationkey;
DROP INDEX IF EXISTS public.ix1_partsupp_suppkey;
DROP INDEX IF EXISTS public.ix1_lineitem_partkey;
DROP INDEX IF EXISTS public.ix1_lineitem_suppkey;
```

**Lampiran B.5 Skrip Verifikasi Definisi Indeks**

```
SELECT
    tbl.relname AS table_name,
    idx.relname AS index_name,
    am.amname AS index_method,
    pi.indisprimary AS is_primary,
    pi.indisunique AS is_unique,
    pg_get_indexdef(idx.oid) AS index_definition
FROM
    pg_class idx
JOIN
    pg_index pi
    ON pi.indexrelid = idx.oid
JOIN
    pg_class tbl
    ON tbl.oid = pi.indrelid
JOIN
    pg_namespace ns
    ON ns.oid = tbl.relnamespace
JOIN
    pg_am am
    ON am.oid = idx.relam
WHERE
    ns.nspname = 'public'
    AND tbl.relname IN (
        'region',
        'nation',
        'part',
        'supplier',
        'partsupp',
        'customer',
        'orders',
        'lineitem'
    )
ORDER BY
    tbl.relname,
    idx.relname;
```

**Lampiran B.6 Bukti Hasil Verifikasi Indeks**

Hasil verifikasi jumlah indeks pada setiap tahap disajikan pada Tabel B.2.

Tabel B.2 Hasil Verifikasi Jumlah Indeks per Tahap

| **Basis data** | **Tahap**   | **Diharapkan** | **Aktual** | **Selisih daftar (baris)** | **Status**          |
| -------------- | ----------- | -------------- | ---------- | -------------------------- | ------------------- |
| SF0.1          | I0          | 8              | 8          | 0                          | Lulus (24 Nov 2026) |
| SF1            | I0          | 8              | 8          | 0                          | Lulus (24 Nov 2026) |
| SF10           | I0          | 8              | 8          | 0                          | Lulus (24 Nov 2026) |
| SF1            | I1          | 13             | 13         | 0                          | Lulus (28 Nov 2026) |
| SF1            | I2          | 17             | 17         | 0                          | Lulus (28 Nov 2026) |
| SF1            | Reset ke I0 | 8              | 8          | 0                          | Lulus (28 Nov 2026) |

Verifikasi I1, I2, dan reset dilakukan pada SF1 dengan membandingkan daftar indeks dari pg_indexes terhadap Tabel B.1 secara dua arah. Selisih nol baris berarti nama dan definisi identik.

**Lampiran B.7 Bukti Biaya Indeks**

Lampiran ini mencatat ukuran dan waktu pembuatan indeks yang diperoleh saat uji skrip G2 pada basis data SF1 (Lampiran B.6). Angka-angka ini hanya digunakan untuk memastikan skrip berjalan sampai selesai dan untuk memperkirakan kebutuhan ruang pada SF10. Angka ini bukan data pengukuran. Nilai ukuran indeks dan waktu pembuatan indeks yang dilaporkan sebagai indikator tambahan diambil pada G4 dengan protokol yang dikunci pada G3. Ukuran dan waktu pembuatan indeks pada uji skrip disajikan pada Tabel B.3.

Tabel B.3 Ukuran dan Waktu Pembuatan Indeks pada Uji Skrip SF1

| **Tahap** | **Skrip** | **Perubahan indeks** | **Waktu eksekusi skrip (detik)** | **Ukuran seluruh indeks tambahan (MB)** |
| --------- | --------- | -------------------- | -------------------------------- | --------------------------------------- |
| I0 → I1   | B.2       | +5                   | 12,51                            | 89,0                                    |
| I1 → I2   | B.3       | +4                   | 10,47                            | 419,6 (selisih terhadap I1: 330,6)      |
| I2 → I0   | B.4       | −9                   | 2,65                             | 0                                       |

Ukuran pada baris I2 bersifat kumulatif, yaitu mencakup lima indeks I1 dan empat indeks I2. Ukuran dihitung dengan pg_relation_size pada indeks berawalan ix. Uji dijalankan satu kali, tanpa protokol _warm-up_ dan pengulangan, dengan pembuatan I2 dilakukan sesudah I1 pada sesi yang sama. Karena itu waktu pada Tabel B.3 tidak dibandingkan antarlevel dan tidak ditafsirkan sebagai biaya pembuatan indeks. Ukuran dan waktu untuk SF10 tidak diuji pada tahap ini dan baru diukur pada G4.

**Lampiran B.8 Bukti Penguncian Rancangan Indeks**

Rancangan indeks dikunci pada G2 setelah uji skrip pada SF1 lulus (Lampiran B.6). Yang dikunci adalah himpunan indeks (Tabel 3.14 dan Tabel B.1), skrip B.2 sampai B.4, teks R (Lampiran C), dan parameter _query_ (Tabel C.1). Perubahan pada salah satunya setelah titik ini dicatat sebagai penyimpangan protokol (Subbab 3.6). Identitas penguncian G2 disajikan pada Tabel B.4.

Tabel B.4 Identitas Penguncian G2

| **Butir**                        | **Nilai**                                                         |
| -------------------------------- | ----------------------------------------------------------------- |
| Tanggal dan jam pernyataan       | 28 November 2026 02:31 WIB                                        |
| Tag Git                          | G2                                                                |
| Commit (7 karakter pertama)      | 8e9e8f1                                                           |
| SHA-256 create_indexes_I1.sql    | 8B4C0932A1EBB4C10EAD9F211D5051B4 C5C02322B6459D7C3822805D2F4E16F2 |
| SHA-256 create_indexes_I2.sql    | DB6699BE67E16DD1A563E297D3AAD0F4 2F54B1BAA949E30CC2599264DB3E691A |
| SHA-256 reset_index.sql          | 7FFC88E671E6563D43F91C39708A1B83 20993106ECC7F6A296AA0070060C93EB |
| SHA-256 SQL_SHA256.csv (R dan O) | E35050A243FC5A81D90C1FF91B191065 F7DD9DF9910DC5B6E43C4383952F3ABA |
| Himpunan indeks                  | I0 = 8, I1 = 13, I2 = 17                                          |
| Basis data pada saat penguncian  | tpch_sf1 pada I0                                                  |

Lampiran C  
SQL Original, SQL Rewriting, dan Validasi Ekuivalensi

**Lampiran C.1 Parameter Validasi TPC-H**

Validasi SQL Original dan SQL Rewriting menggunakan parameter tetap yang sama untuk setiap query. Penetapan parameter bertujuan menjaga konsistensi input selama pemeriksaan ekuivalensi hasil. Parameter yang digunakan ditunjukkan pada Tabel C.1.

Tabel C.1 Parameter Validasi Query

| **Query** | **Parameter** | **Nilai**  |
| --------- | ------------- | ---------- |
| Q2        | SIZE          | 15         |
| Q2        | TYPE          | BRASS      |
| Q2        | REGION        | EUROPE     |
| Q17       | BRAND         | Brand#23   |
| Q17       | CONTAINER     | MED BOX    |
| Q20       | COLOR         | forest     |
| Q20       | DATE          | 1994-01-01 |
| Q20       | NATION        | CANADA     |

Parameter tersebut digunakan secara konsisten pada SQL Original dan SQL _Rewriting_. Dengan demikian, perbedaan hasil yang ditemukan tidak disebabkan oleh perbedaan nilai parameter.

Validasi teknis dan pembandingan tambahan Lapis 2 memakai _dataset_ SF0.1 yang dibangkitkan dengan dbgen dan prosedur verifikasi yang sama seperti SF1 dan SF10 (Lampiran A.10). _Dataset_ SF0.1 hanya dipakai pada G1 dan tidak dipakai untuk pilot maupun pengukuran. _Dataset_ utama penelitian tetap SF1 dan SF10.

**Lampiran C.2 SQL Original**

Teks SQL _original_ yang dibekukan disajikan pada Tabel C.2.

Tabel C.2 SQL Original

| **Query** | **SQL**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| --------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Q2        | `SELECT`<br>`s_acctbal,`<br>`s_name,`<br>`n_name,`<br>`p_partkey,`<br>`p_mfgr,`<br>`s_address,`<br>`s_phone,`<br>`s_comment`<br>`FROM`<br>`part,`<br>`supplier,`<br>`partsupp,`<br>`nation,`<br>`region`<br>`WHERE`<br>`p_partkey = ps_partkey`<br>`AND s_suppkey = ps_suppkey`<br>`AND p_size = 15`<br>`AND p_type LIKE '%BRASS'`<br>`AND s_nationkey = n_nationkey`<br>`AND n_regionkey = r_regionkey`<br>`AND r_name = 'EUROPE'`<br>`AND ps_supplycost = (`<br>`SELECT`<br>`MIN(ps_supplycost)`<br>`FROM`<br>`partsupp,`<br>`supplier,`<br>`nation,`<br>`region`<br>`WHERE`<br>`p_partkey = ps_partkey`<br>`AND s_suppkey = ps_suppkey`<br>`AND s_nationkey = n_nationkey`<br>`AND n_regionkey = r_regionkey`<br>`AND r_name = 'EUROPE'`<br>`)`<br>`ORDER BY`<br>`s_acctbal DESC,`<br>`n_name,`<br>`s_name,`<br>`p_partkey`<br>`LIMIT 100;`                                                                                                                                    |
| Q17       | `SELECT`<br>`SUM(l_extendedprice) / 7.0 AS avg_yearly`<br>`FROM`<br>`lineitem,`<br>`part`<br>`WHERE`<br>`p_partkey = l_partkey`<br>`AND p_brand = 'Brand#23'`<br>`AND p_container = 'MED BOX'`<br>`AND l_quantity < (`<br>`SELECT`<br>`0.2 * AVG(l_quantity)`<br>`FROM`<br>`lineitem`<br>`WHERE`<br>`l_partkey = p_partkey`<br>`);`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| Q20       | SELECT<br><br>&nbsp; s_name,<br><br>&nbsp; s_address<br><br>FROM<br><br>&nbsp; supplier,<br><br>&nbsp; nation<br><br>WHERE<br><br>&nbsp; s_suppkey IN (<br><br>&nbsp; SELECT<br><br>&nbsp; ps_suppkey<br><br>&nbsp; FROM<br><br>&nbsp; partsupp<br><br>&nbsp; WHERE<br><br>&nbsp; ps_partkey IN (<br><br>&nbsp; SELECT<br><br>&nbsp; p_partkey<br><br>&nbsp; FROM<br><br>&nbsp; part<br><br>&nbsp; WHERE<br><br>&nbsp; p_name LIKE 'forest%'<br><br>&nbsp; )<br><br>&nbsp; AND ps_availqty > (<br><br>&nbsp; SELECT<br><br>&nbsp; 0.5 \* SUM(l_quantity)<br><br>&nbsp; FROM<br><br>&nbsp; lineitem<br><br>&nbsp; WHERE<br><br>&nbsp; l_partkey = ps_partkey<br><br>&nbsp; AND l_suppkey = ps_suppkey<br><br>&nbsp; AND l_shipdate >= DATE '1994-01-01'<br><br>&nbsp; AND l_shipdate < DATE '1994-01-01' + INTERVAL '1 year'<br><br>&nbsp; )<br><br>&nbsp; )<br><br>&nbsp; AND s_nationkey = n_nationkey<br><br>&nbsp; AND n_name = 'CANADA'<br><br>ORDER BY<br><br>&nbsp; s_name; |

**Lampiran C.3 SQL Rewriting**

SQL R disusun dengan tabel turunan (_derived table_), bukan CTE (Subbab 3.5.4). Seluruh berkas yang dibekukan sama dengan teks di bawah. Teks SQL _rewriting_ yang dibekukan disajikan pada Tabel C.3.

Tabel C.3 SQL Rewriting

| **Query** | **SQL**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| --------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Q2        | `SELECT s_acctbal, s_name, n_name, p_partkey, p_mfgr, s_address, s_phone, s_comment`<br>`FROM part`<br>`JOIN partsupp ON p_partkey = ps_partkey`<br>`JOIN supplier ON s_suppkey = ps_suppkey`<br>`JOIN nation   ON s_nationkey = n_nationkey`<br>`JOIN region   ON n_regionkey = r_regionkey`<br>`JOIN (`<br>`SELECT ps_partkey AS m_partkey, MIN(ps_supplycost) AS min_supplycost`<br>`FROM partsupp`<br>`JOIN supplier ON s_suppkey = ps_suppkey`<br>`JOIN nation   ON s_nationkey = n_nationkey`<br>`JOIN region   ON n_regionkey = r_regionkey`<br>`WHERE r_name = 'EUROPE'`<br>`GROUP BY ps_partkey`<br>`) AS msc ON msc.m_partkey = p_partkey AND ps_supplycost = msc.min_supplycost`<br>`WHERE p_size = 15 AND p_type LIKE '%BRASS' AND r_name = 'EUROPE'`<br>`ORDER BY s_acctbal DESC, n_name, s_name, p_partkey`<br>`LIMIT 100;`                        |
| Q17       | `SELECT SUM(l.l_extendedprice) / 7.0 AS avg_yearly`<br>`FROM part p`<br>`JOIN lineitem l ON p.p_partkey = l.l_partkey`<br>`JOIN (`<br>`SELECT l_partkey, AVG(l_quantity) AS avg_quantity`<br>`FROM lineitem`<br>`GROUP BY l_partkey`<br>`) aq ON aq.l_partkey = p.p_partkey`<br>`WHERE p.p_brand = 'Brand#23' AND p.p_container = 'MED BOX'`<br>`AND l.l_quantity < 0.2 * aq.avg_quantity;`                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| Q20       | SELECT s.s_name, s.s_address<br><br>FROM supplier s<br><br>JOIN nation n ON s.s_nationkey = n.n_nationkey<br><br>JOIN (<br><br>&nbsp; SELECT DISTINCT ps.ps_suppkey<br><br>&nbsp; FROM partsupp ps<br><br>&nbsp; JOIN part p ON p.p_partkey = ps.ps_partkey<br><br>&nbsp; JOIN (<br><br>&nbsp; SELECT l_partkey, l_suppkey, SUM(l_quantity) AS total_quantity<br><br>&nbsp; FROM lineitem<br><br>&nbsp; WHERE l_shipdate >= DATE '1994-01-01'<br><br>&nbsp; AND l_shipdate < DATE '1994-01-01' + INTERVAL '1 year'<br><br>&nbsp; GROUP BY l_partkey, l_suppkey<br><br>&nbsp; ) lq ON lq.l_partkey = ps.ps_partkey AND lq.l_suppkey = ps.ps_suppkey<br><br>&nbsp; WHERE p.p_name LIKE 'forest%'<br><br>&nbsp; AND ps.ps_availqty > 0.5 \* lq.total_quantity<br><br>) qs ON qs.ps_suppkey = s.s_suppkey<br><br>WHERE n.n_name = 'CANADA'<br><br>ORDER BY s.s_name; |

**Lampiran C.4 Skrip Validasi Ekuivalensi**

Skrip membaca berkas SQL yang dibekukan pada sql/queries/ dan membandingkan keluaran O dan R dengan EXCEPT ALL dua arah dan perbandingan _hash_ keluaran CSV ber-_header_.

```
import argparse
import datetime
import hashlib
import json
import os
import pathlib
import subprocess
import sys
import time
PARAMS = {
    1: {
        "Q2": ("15", "BRASS", "EUROPE"),
        "Q17": ("Brand#23", "MED BOX"),
        "Q20": ("forest", "1994-01-01", "CANADA"),
    },
    2: {
        "Q2": ("10", "STEEL", "ASIA"),
        "Q17": ("Brand#12", "SM CASE"),
        "Q20": ("azure", "1995-01-01", "FRANCE"),
    },
    3: {
        "Q2": ("30", "COPPER", "AMERICA"),
        "Q17": ("Brand#45", "LG PACK"),
        "Q20": ("khaki", "1996-01-01", "JAPAN"),
    },
}
def token_pairs(q, p_from, p_to):
    if q == "Q2":
        (s0, t0, r0), (s1, t1, r1) = p_from, p_to
        return [
            (f"p_size = {s0}", f"p_size = {s1}"),
            (f"'%{t0}'", f"'%{t1}'"),
            (f"'{r0}'", f"'{r1}'"),
        ]
    if q == "Q17":
        (b0, c0), (b1, c1) = p_from, p_to
        return [(f"'{b0}'", f"'{b1}'"), (f"'{c0}'", f"'{c1}'")]
    if q == "Q20":
        (k0, d0, n0), (k1, d1, n1) = p_from, p_to
        return [
            (f"'{k0}%'", f"'{k1}%'"),
            (f"DATE '{d0}'", f"DATE '{d1}'"),
            (f"'{n0}'", f"'{n1}'"),
        ]
    raise ValueError(q)
def apply_set(q, sql, set_id, label):
    if q == "Q20" and "INTERVAL '1 year'" not in sql:
        sys.exit(
            f"[{label}] Q20 harus memakai DATE '1994-01-01' + INTERVAL '1 year' "
            f"(bukan literal tanggal akhir); samakan O dan R."
        )
    if set_id == 1:
        return sql
    for old, new in token_pairs(q, PARAMS[1][q], PARAMS[set_id][q]):
        if old not in sql:
            sys.exit(
                f"[{label}] token '{old}' tidak ditemukan; berkas beku berbeda "
                f"dari format yang diasumsikan. Periksa teks SQL."
            )
        sql = sql.replace(old, new)
    return sql
def find_file(directory, q, kind):
    want = f"{q}_{kind}.sql".lower()
    for f in pathlib.Path(directory).iterdir():
        if f.name.lower() == want:
            return f
    sys.exit(f"Berkas {q}_{kind}.sql tidak ada di {directory}")
def strip_sql(sql):
    return sql.strip().rstrip(";").strip()
def build_script(o_sql, r_sql, o_csv, r_csv, empty, timeout_min):
    L = ["\\set ON_ERROR_STOP on"]
    if timeout_min:
        L.append(f"SET statement_timeout = '{timeout_min}min';")
    L.append("BEGIN;")
    if empty:
        L += ["DELETE FROM lineitem;", "DELETE FROM partsupp;"]
    L.append(f"CREATE TEMP TABLE _o AS (\n{o_sql}\n);")
    L.append(f"CREATE TEMP TABLE _r AS (\n{r_sql}\n);")
    L.append(f"\\copy (SELECT * FROM _o) TO '{o_csv}' WITH (FORMAT csv, HEADER)")
    L.append(f"\\copy (SELECT * FROM _r) TO '{r_csv}' WITH (FORMAT csv, HEADER)")
    cols = (
        "SELECT attname || ':' || format_type(atttypid, atttypmod) FROM pg_attribute "
        "WHERE attrelid = '{t}'::regclass AND attnum > 0 AND NOT attisdropped "
        "ORDER BY attnum;"
    )
    L += [
        "\\echo @@ROWS_O",
        "SELECT count(*) FROM _o;",
        "\\echo @@ROWS_R",
        "SELECT count(*) FROM _r;",
        "\\echo @@DIFF_OR",
        "SELECT count(*) FROM (SELECT * FROM _o EXCEPT ALL SELECT * FROM _r) d;",
        "\\echo @@DIFF_RO",
        "SELECT count(*) FROM (SELECT * FROM _r EXCEPT ALL SELECT * FROM _o) d;",
        "\\echo @@COLS_O",
        cols.format(t="_o"),
        "\\echo @@COLS_R",
        cols.format(t="_r"),
        "\\echo @@END",
        "ROLLBACK;",
    ]
    return "\n".join(L) + "\n"
def parse(out):
    sec, cur = {}, None
    for line in out.splitlines():
        if line.startswith("@@"):
            cur = line[2:].strip()
            sec[cur] = []
            if cur == "END":
                break
        elif cur:
            sec[cur].append(line.strip())
    return sec
def sha(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()
def main():
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("--db", required=True)
    ap.add_argument(
        "--query", nargs="+", default=["Q2", "Q17", "Q20"], choices=["Q2", "Q17", "Q20"]
    )
    ap.add_argument(
        "--set", nargs="+", type=int, default=[1], choices=[1, 2, 3], dest="sets"
    )
    ap.add_argument("--odir", default="./sql/queries/original")
    ap.add_argument("--rdir", default="./sql/queries/rewritten")
    ap.add_argument("--out", default="logs/g1")
    ap.add_argument("--host")
    ap.add_argument("--port")
    ap.add_argument("--user")
    ap.add_argument("--psql", default="psql")
    ap.add_argument(
        "--empty",
        action="store_true",
        help="uji hasil kosong: hapus lineitem dan partsupp di dalam transaksi lalu ROLLBACK",
    )
    ap.add_argument(
        "--timeout-min",
        type=int,
        default=0,
        help="statement_timeout (menit); 0 = tanpa batas",
    )
    ap.add_argument(
        "--note",
        default="",
        help="catatan konfigurasi, mis. 'I0' atau 'I0 + ix1_lineitem_partkey (sementara)'",
    )
    ap.add_argument(
        "--dry-run",
        action="store_true",
        help="hanya tulis skrip psql, tidak dijalankan",
    )
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    (out / "csv").mkdir(parents=True, exist_ok=True)
    log_path = out / "g1_layer2_log.jsonl"
    results = []
    env = dict(os.environ, PGCLIENTENCODING="UTF8")
    for q in a.query:
        of, rf = find_file(a.odir, q, "original"), find_file(a.rdir, q, "rewritten")
        o_raw, r_raw = of.read_text(encoding="utf-8"), rf.read_text(encoding="utf-8")
        for s in a.sets:
            tag = f"{a.db}_{q}_set{s}" + ("_empty" if a.empty else "")
            o_sql = strip_sql(apply_set(q, o_raw, s, f"{q} O set{s}"))
            r_sql = strip_sql(apply_set(q, r_raw, s, f"{q} R set{s}"))
            o_csv = (out / "csv" / f"{tag}_O.csv").resolve().as_posix()
            r_csv = (out / "csv" / f"{tag}_R.csv").resolve().as_posix()
            script = build_script(o_sql, r_sql, o_csv, r_csv, a.empty, a.timeout_min)
            sp = out / f"{tag}.psql"
            sp.write_text(script, encoding="utf-8")
            if a.dry_run:
                print(f"[dry-run] {sp}")
                continue
            cmd = [
                a.psql,
                "-X",
                "-q",
                "-A",
                "-t",
                "-d",
                a.db,
                "-v",
                "ON_ERROR_STOP=1",
                "-f",
                str(sp),
            ]
            for flag, val in (("-h", a.host), ("-p", a.port), ("-U", a.user)):
                if val:
                    cmd += [flag, val]
            t0 = time.time()
            r = subprocess.run(
                cmd, capture_output=True, text=True, encoding="utf-8", env=env
            )
            secs = round(time.time() - t0, 1)
            if r.returncode != 0:
                sys.exit(f"psql gagal untuk {tag}:\n{r.stderr}")
            sec = parse(r.stdout)
            rec = {
                "timestamp": datetime.datetime.now().isoformat(timespec="seconds"),
                "db": a.db,
                "query": q,
                "param_set": s,
                "empty_test": a.empty,
                "note": a.note,
                "rows_O": int(sec["ROWS_O"][0]),
                "rows_R": int(sec["ROWS_R"][0]),
                "O_minus_R": int(sec["DIFF_OR"][0]),
                "R_minus_O": int(sec["DIFF_RO"][0]),
                "columns_equal": sec["COLS_O"] == sec["COLS_R"],
                "columns": sec["COLS_O"],
                "csv_sha256_O": sha(o_csv),
                "csv_sha256_R": sha(r_csv),
                "sql_sha256_O": hashlib.sha256(of.read_bytes()).hexdigest(),
                "sql_sha256_R": hashlib.sha256(rf.read_bytes()).hexdigest(),
                "elapsed_s": secs,
            }
            rec["csv_equal"] = rec["csv_sha256_O"] == rec["csv_sha256_R"]
            rec["status"] = (
                "PASS"
                if (
                    rec["rows_O"] == rec["rows_R"]
                    and rec["O_minus_R"] == 0
                    and rec["R_minus_O"] == 0
                    and rec["columns_equal"]
                    and rec["csv_equal"]
                )
                else "FAIL"
            )
            rec["warning"] = (
                "hasil kosong pada uji non-kosong: uji lemah"
                if (rec["rows_O"] == 0 and not a.empty)
                else ""
            )
            results.append(rec)
            with open(log_path, "a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    if a.dry_run:
        return
    print(
        f"\n{'db':12} {'Q':4} {'set':3} {'rowsO':>6} {'rowsR':>6} {'O-R':>4} {'R-O':>4} {'kolom':>6} {'csv':>5} {'detik':>8}  status"
    )
    for x in results:
        print(
            f"{x['db']:12} {x['query']:4} {x['param_set']:<3} {x['rows_O']:>6} {x['rows_R']:>6} "
            f"{x['O_minus_R']:>4} {x['R_minus_O']:>4} {x['columns_equal']!s:>6} "
            f"{x['csv_equal']!s:>5} {x['elapsed_s']:>8}  {x['status']} {x['warning']}"
        )
    print(f"\nLog: {log_path}")
    sys.exit(0 if all(x["status"] == "PASS" for x in results) else 1)
if __name__ == "__main__":
    main()
```

**Lampiran C.5 Ringkasan Hasil Lapis 1 dan 2**

Ringkasan laporan validasi ekuivalensi SQL _original_ dan SQL _rewritten_ disajikan pada Tabel C.4.

Tabel C.4 Ringkasan Laporan Validasi Ekuivalensi SQL Original dan SQL Rewritten

| No  | Basis data                              | Query | Set parameter | Baris O | Baris R | O − R | R − O | Status |
| --- | --------------------------------------- | ----- | ------------- | ------- | ------- | ----- | ----- | ------ |
| 1   | tpch_mini                               | Q2    | 1             | 3       | 3       | 0     | 0     | PASS   |
| 2   | tpch_mini                               | Q17   | 1             | 1       | 1       | 0     | 0     | PASS   |
| 3   | tpch_mini                               | Q20   | 1             | 2       | 2       | 0     | 0     | PASS   |
| 4   | tpch_mini (hasil kosong)                | Q2    | 1             | 0       | 0       | 0     | 0     | PASS   |
| 5   | tpch_mini (hasil kosong)                | Q17   | 1             | 1       | 1       | 0     | 0     | PASS   |
| 6   | tpch_mini (hasil kosong)                | Q20   | 1             | 0       | 0       | 0     | 0     | PASS   |
| 7   | tpch_sf01                               | Q2    | 1             | 44      | 44      | 0     | 0     | PASS   |
| 8   | tpch_sf01                               | Q2    | 2             | 50      | 50      | 0     | 0     | PASS   |
| 9   | tpch_sf01                               | Q2    | 3             | 41      | 41      | 0     | 0     | PASS   |
| 10  | tpch_sf01                               | Q17   | 1             | 1       | 1       | 0     | 0     | PASS   |
| 11  | tpch_sf01                               | Q17   | 2             | 1       | 1       | 0     | 0     | PASS   |
| 12  | tpch_sf01                               | Q17   | 3             | 1       | 1       | 0     | 0     | PASS   |
| 13  | tpch_sf01                               | Q20   | 1             | 9       | 9       | 0     | 0     | PASS   |
| 14  | tpch_sf01                               | Q20   | 2             | 16      | 16      | 0     | 0     | PASS   |
| 15  | tpch_sf01                               | Q20   | 3             | 23      | 23      | 0     | 0     | PASS   |
| 16  | tpch_sf1 (I0)                           | Q2    | 1             | 100     | 100     | 0     | 0     | PASS   |
| 17  | tpch_sf1_eq (I0 + ix1_lineitem_partkey) | Q17   | 1             | 1       | 1       | 0     | 0     | PASS   |
| 18  | tpch_sf1_eq (I0 + ix1_lineitem_partkey) | Q20   | 1             | 186     | 186     | 0     | 0     | PASS   |

Pembandingan O dan R pada SF10 tidak dilakukan pada G1, karena bentuk O Q17 dan Q20 pada I0 diperkirakan tersensor pada skala tersebut. Kesetaraan pada SF10 didukung oleh hasil data mini, SF0.1, dan SF1 dengan asumsi bahwa kesetaraan semantik tidak bergantung pada skala, dan dicatat sebagai keterbatasan validasi (Subbab 3.6.3).

Pada seluruh baris, nama dan tipe kolom serta keluaran CSV berheader O dan R identik (_hash_ SHA-256 tercatat pada g1_layer2_log.jsonl). Set parameter 1 adalah parameter validasi spesifikasi; set 2 dan 3 adalah parameter tambahan khusus G1.

**Lampiran C.6 Ringkasan Hasil Lapis 3**

Hasil pencocokan keluaran dengan keluaran contoh spesifikasi disajikan pada Tabel C.5.

Tabel C.5 Hasil Pencocokan Keluaran dengan Keluaran Contoh Spesifikasi TPC-H

| Query | Basis data                              | Acuan spesifikasi \[17\]                                                                                                                                                     | Keluaran O dan R                                         | Aturan presisi (klausa 2.1.3.5)            | Hasil             |
| ----- | --------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------- | ------------------------------------------ | ----------------- |
| Q2    | tpch_sf1 (I0)                           | Klausa 2.4.2.5, baris pertama: 9938.53; Supplier#000005359; UNITED KINGDOM; 185358; Manufacturer#4; QKuHYh,vZGiwu2FWEJoLDx04; 33-429-790-6131; uriously regular requests hag | Baris pertama identik pada kedelapan kolom               | Nilai tunggal: harus sama persis (butir a) | Cocok             |
| Q17   | tpch_sf1_eq (I0 + ix1_lineitem_partkey) | Klausa 2.4.17.5: avg_yearly = 348406.05                                                                                                                                      | 348406.054285714286; dibulatkan ke 2 desimal = 348406.05 | Komentar 1: butir b) dan c)                | Cocok (selisih 0) |
| Q20   | tpch_sf1_eq (I0 + ix1_lineitem_partkey) | Klausa 2.4.20.5, baris pertama: Supplier#000000020; iybAE,RmTymrZVYaFZva2SH,j                                                                                                | Baris pertama identik pada kedua kolom                   | Nilai tunggal: harus sama persis (butir a) | Cocok             |

Parameter yang dipakai adalah parameter validasi bawaan spesifikasi (klausa 2.4.2.4, 2.4.17.4, dan 2.4.20.4). Basis data validasi spesifikasi adalah SF1 (klausa 4.1.2.2). _Appendix_ C spesifikasi, yang memuat keluaran validasi lengkap, hanya tersedia dalam format _machine-readable_ dari TPC, sehingga pencocokan dibatasi pada keluaran contoh (_Sample Output_) yang tercetak pada klausa 2.4.x.5. Kesetaraan seluruh baris keluaran O dan R dijamin oleh pembandingan EXCEPT ALL dua arah pada Tabel C.4.

**Lampiran C.7 Hash Berkas SQL Beku**

_Hash_ SHA-256 berkas SQL beku disajikan pada Tabel C.6.

Tabel C.6 Hash SHA-256 Berkas SQL Beku (G1)

| **No** | **Query** | **Bentuk** | **Berkas**                                 | **SHA-256 (16 karakter pertama)** |
| ------ | --------- | ---------- | ------------------------------------------ | --------------------------------- |
| 1      | Q2        | O          | sql\\queries\\original\\Q2_original.sql    | d82ad2f658c148b2                  |
| 2      | Q2        | R          | sql\\queries\\rewritten\\Q2_rewritten.sql  | da6ad9340f8d0b18                  |
| 3      | Q17       | O          | sql\\queries\\original\\Q17_original.sql   | 8d4e2b4407e18f95                  |
| 4      | Q17       | R          | sql\\queries\\rewritten\\Q17_rewritten.sql | a0f65d4efac891e5                  |
| 5      | Q20       | O          | sql\\queries\\original\\Q20_original.sql   | b6b2a64a34635ff3                  |
| 6      | Q20       | R          | sql\\queries\\rewritten\\Q20_rewritten.sql | 663d51fbc7eae789                  |

_Hash_ lengkap 64 karakter ada di sql\\queries\\SQL_SHA256.csv. _Hash_ yang sama tercatat pada setiap baris g1_layer2_log.jsonl (kolom sql_sha256_O dan sql_sha256_R).

**Lampiran C.8 Pernyataan G1**

Identitas penguncian G1 disajikan pada Tabel C.7.

Tabel C.7 Identitas Penguncian G1

| **Butir**                        | **Nilai**                                                                |
| -------------------------------- | ------------------------------------------------------------------------ |
| Tanggal dan jam pernyataan       | 26 November 2026 01:03 WIB                                               |
| Tag Git                          | G1                                                                       |
| Commit (7 karakter pertama)      | f3f1535                                                                  |
| SHA-256 SQL_SHA256.csv           | E35050A243FC5A81D90C1FF91B191065<br><br>F7DD9DF9910DC5B6E43C4383952F3ABA |
| Basis data sementara tpch_sf1_eq | Dihapus                                                                  |
| Yang dikunci                     | R sementara (Tabel 3.17); berubah hanya melalui pengulangan seluruh G1   |

Lampiran D  
Skrip Protokol dan Identitas Penguncian G3

Tabel D.1 Skrip, _Manifest_, dan _Hash_

| **Berkas**                        | **Fungsi**                                                                                                                         | **SHA-256**                                                      |
| --------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| script\\runner.py                 | Pelaksana blok (restart layanan, verifikasi level, VACUUM (ANALYZE), warm-up berulang, eksekusi terukur, plan, pemeriksaan HWiNFO) | 9D60426F0390A4F0A6F7E98AB608D8C5A5350B400CBB4624A8D0759716D20A17 |
| script\\delta_count.py            | Menghitung ρ per kondisi dan δ per skala                                                                                           | BE768739788EE93FD583D0F2DAB81EFB6F33219B68FC51ED51E71C510756154E |
| script\\hwinfo_gaps.py            | Memeriksa kontinuitas log HWiNFO                                                                                                   | C5083C8898C9C6F76D492B52C728ED8D4B521D7E0DEF56A18AD77F7F3C29F2D0 |
| script\\hwinfo_per_run.py         | Ringkasan HWiNFO per eksekusi                                                                                                      | AB47E1ACE609CE0DCF18FF860E372111CAD17DAA86430C2901F606E510EAC3CD |
| script\\hwinfo_summarize.py       | Ringkasan HWiNFO per jendela waktu, termasuk throttling                                                                            | BC497076F8C2A8A990B205D3887F00F499BEA0EA8279E2D6EA4DEEA1DFDDC997 |
| script\\run_summarize.py          | Ringkasan buffer statistics dari berkas mentah                                                                                     | 3472EF7A0B22F54971A801392C6B05F5FDAF0B2A1D5FB43EDC265EA971C262B9 |
| script\\plan_summarize.py         | Ringkasan struktur plan                                                                                                            | FDC5260BD755B7EFE0E02911E823365621295FA1D3BD989BEC95FE3197219299 |
| sql\\indexes\\INDEX_SHA256.csv    | Manifest berkas DDL indeks (G2)                                                                                                    | D1BD0C040490F00C6D94C473866F3D2E1342D783228C4D691DCB46A9541F0F79 |
| sql\\queries\\SQL_SHA256.csv      | Manifest berkas SQL O dan R (G1)                                                                                                   | E35050A243FC5A81D90C1FF91B191065F7DD9DF9910DC5B6E43C4383952F3ABA |
| protocol\\order\\ORDER_SHA256.csv | Manifest enam berkas urutan eksekusi                                                                                               | ADCC2EBB34B6DAC486DB4447DC4DE957185B4FBAFB49E866F457FC3DC7A29396 |
| protocol\\PROTOKOL.md             | Ringkasan protokol kerja                                                                                                           | C19286B892030B1E236973D1B7D2FDBF54FB71280B39EC17CF25F19193336D45 |

Tabel D.2 Konstanta Protokol yang Dikunci Pada G3

| **Butir**                      | **Nilai**                                                                                                                                                          |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Eksekusi terukur               | n = 5; n = 3 hanya pada fase main bila warm-up pertama > 600 detik                                                                                                 |
| Warm-up                        | diulang sampai ρ tiga eksekusi terakhir ≤ 0,20; paling banyak 10 eksekusi (termasuk eksekusi pertama) atau 1800 detik; bila tidak tercapai, status tidak_stasioner |
| Timeout<br><br>(--timeout-min) | smoke 2, pilot 10, main 60 menit (G4: nilai 60 diberikan eksplisit)                                                                                                |
| Urutan eksekusi                | protocol\\order\\order_SF{1,10}\_I{0,1,2}.csv (6 berkas)                                                                                                           |
| shared_buffers                 | 131072 blok (1 GB)                                                                                                                                                 |
| Konfigurasi server lain        | protocol\\pg_settings_G3.csv (SHOW ALL); mis. work_mem 64 MB, jit off, autovacuum off, max_parallel_workers_per_gather 2                                           |
| δ<sub>SF1</sub>                | 0,35 (θ = 1,35)                                                                                                                                                    |
| δ<sub>SF10</sub>               | 0,25 (θ = 1,25)                                                                                                                                                    |

Tabel D.3 Identitas Penguncian G3

| **Butir**                  | **Nilai**                                                         |
| -------------------------- | ----------------------------------------------------------------- |
| Tag Git                    | G3 (beranotasi: "G3: pilot lulus, protokol dikunci")              |
| Tanggal dan jam tag        | 2026-12-13 00:15:56 WIB                                           |
| Commit penguncian          | c2a0a7a (2026-12-13 00:01:49 WIB)                                 |
| Objek tag                  | 797d2e70eec3992346319aee9aa60301df91e7b2                          |
| SHA-256 G3_SHA256.csv      | C798E6688182407BB0D2153FD7FF46DA C28EDBE5447B50DBCAE74ECF6A079FFA |
| SHA-256 pg_settings_G3.csv | 999D1FA58BCBCA3CD16AE75BCF06E963 EA92A867B415CC0150B33DCAEF6CFB4C |
| SHA-256 runner.py          | 9D60426F0390A4F0A6F7E98AB608D8C5 A5350B400CBB4624A8D0759716D20A17 |
| Versi runner               | commit dc7d254                                                    |
| Basis data saat penguncian | tpch_sf1 dan tpch_sf10 pada I0 (8 indeks)                         |

Lampiran E  
Hasil Pilot G3

Pilot memvalidasi prosedur dan menentukan δ per skala (Subbab 3.6.6). Angka di lampiran ini bukan hasil eksperimen utama dan tidak dipakai untuk memilih kondisi. Data mentah, log HWiNFO, dan manifest berada di logs\\g3_pilot2 (SF10 I1, SF10 I2, SF1 I2 yang tidak dipakai) dan logs\\g3_pilot2b (SF1 I0, I1, I2).

Tabel E.1 Pilot Versi Pertama (v1) dan Versi yang Terpakai (v2 untuk SF10, v2 untuk SF1)

| **Butir**          | **Pilot v1 (diarsipkan)**                                                                                     | **Pilot v2 / v2b (dipakai)**                                                                                      |
| ------------------ | ------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| Runner             | commit 2050454; satu warm-up                                                                                  | commit dc7d254; warm-up berulang sampai stabil                                                                    |
| shared_buffers     | 2 GB                                                                                                          | 1 GB                                                                                                              |
| Kondisi layak SF1  | 16 dari 18 (K13 dan K25 tersensor)                                                                            | 16 dari 18 (K13 dan K25 tersensor)                                                                                |
| ρ tertinggi SF1    | 0,3624 (K06, Q2-R, I2)                                                                                        | 0,3096 (K05, Q2-R, I1)                                                                                            |
| δ<sub>SF1</sub>    | 0,40                                                                                                          | 0,35                                                                                                              |
| SF10               | K33 (Q20-O, I2) tidak stasioner, ρ 2,527 setelah satu warm-up; δ<sub>SF10</sub> tidak dapat ditetapkan        | 12 kondisi layak (6 I2 dan 6 I1); ρ tertinggi 0,2260 (K23, Q17-R, I1); δ<sub>SF10</sub> = 0,25                    |
| Alasan penggantian | K33 tidak stasioner dengan satu warm-up; perubahan prosedur dicatat sebagai penyimpangan terencana sebelum G3 | Aturan ditetapkan sebelum eksekusi: δ<sub>SF1</sub> dihitung dari data v2b dan menggantikan 0,40 ke arah mana pun |

δ<sub>SF1</sub> dan δ<sub>SF10</sub> melebihi 0,20. Penyebab teknis lonjakan tidak teridentifikasi (log HWiNFO berinterval 1 detik tidak memadai untuk eksekusi 0,1–0,6 detik; profil _buffer_, memori, _temp_, dan _worker_ tidak berbeda pada eksekusi yang melonjak). Sesuai Subbab 3.6.6, δ ditetapkan apa adanya, tidak ada kondisi dikeluarkan, dan tidak ada eksekusi ditambah. Pada SF1, tiga kondisi (K05, K04, K27) di atas 0,20 dan tiga belas lainnya ≤ 0,148; pada SF10, sebelas kondisi ≤ 0,081 dan δ ditentukan oleh satu kondisi (K23). Tanpa blok I2, ρ tertinggi SF1 tetap K05.

Tabel E.2 Kondisi Pilot SF1 (v2b, 18 Kondisi)

| **Kondisi** | **Query-bentuk** | **Level** | **Median (ms)** | **Warm-up (n)** | **ρ**  | **Status**             |
| ----------- | ---------------- | --------- | --------------- | --------------- | ------ | ---------------------- |
| K01         | Q2-O             | I0        | 361,219         | 4               | 0,0100 | selesai                |
| K02         | Q2-O             | I1        | 301,100         | 3               | 0,0237 | selesai                |
| K03         | Q2-O             | I2        | 281,093         | 3               | 0,0076 | selesai                |
| K04         | Q2-R             | I0        | 368,867         | 4               | 0,2735 | selesai                |
| K05         | Q2-R             | I1        | 324,985         | 4               | 0,3096 | selesai                |
| K06         | Q2-R             | I2        | 278,305         | 5               | 0,0464 | selesai                |
| K13         | Q17-O            | I0        | tersensor       | \-              | \-     | tersensor (τ 10 menit) |
| K14         | Q17-O            | I1        | 1776,080        | 3               | 0,0709 | selesai                |
| K15         | Q17-O            | I2        | 86,831          | 3               | 0,0024 | selesai                |
| K16         | Q17-R            | I0        | 5246,669        | 3               | 0,0239 | selesai                |
| K17         | Q17-R            | I1        | 4458,754        | 3               | 0,0730 | selesai                |
| K18         | Q17-R            | I2        | 4105,904        | 3               | 0,0385 | selesai                |
| K25         | Q20-O            | I0        | tersensor       | \-              | \-     | tersensor (τ 10 menit) |
| K26         | Q20-O            | I1        | 845,035         | 4               | 0,0031 | selesai                |
| K27         | Q20-O            | I2        | 92,804          | 4               | 0,2607 | selesai                |
| K28         | Q20-R            | I0        | 2282,586        | 4               | 0,0706 | selesai                |
| K29         | Q20-R            | I1        | 2052,915        | 3               | 0,1484 | selesai                |
| K30         | Q20-R            | I2        | 1936,944        | 3               | 0,0601 | selesai                |

Tabel E.3 Kondisi Pilot SF10 (v2, 12 Kondisi)

| **Kondisi** | **Query-bentuk** | **Level** | **Median (ms)** | **Warm-up (n)** | **ρ**  | **Status** |
| ----------- | ---------------- | --------- | --------------- | --------------- | ------ | ---------- |
| K08         | Q2-O             | I1        | 10980,844       | 4               | 0,0323 | selesai    |
| K09         | Q2-O             | I2        | 10801,944       | 4               | 0,0305 | selesai    |
| K11         | Q2-R             | I1        | 14487,053       | 4               | 0,0205 | selesai    |
| K12         | Q2-R             | I2        | 10267,984       | 4               | 0,0308 | selesai    |
| K20         | Q17-O            | I1        | 28111,764       | 4               | 0,0127 | selesai    |
| K21         | Q17-O            | I2        | 1004,331        | 4               | 0,0072 | selesai    |
| K23         | Q17-R            | I1        | 47283,360       | 5               | 0,2260 | selesai    |
| K24         | Q17-R            | I2        | 32750,086       | 3               | 0,0805 | selesai    |
| K32         | Q20-O            | I1        | 374261,740      | 3               | 0,0808 | selesai    |
| K33         | Q20-O            | I2        | 10825,387       | 4               | 0,0807 | selesai    |
| K35         | Q20-R            | I1        | 35211,116       | 4               | 0,0111 | selesai    |
| K36         | Q20-R            | I2        | 30385,709       | 3               | 0,0289 | selesai    |

Pada K23 (Q17-R, I1), lima eksekusi terukur 45442,110; 47283,360; 56128,941; 47801,676; 46422,194 ms; hanya run3 yang melonjak. Telusur (profil _buffer_ dan _temp_ identik antar-eksekusi, HWiNFO tanpa _throttling_ dan tanpa _power-limit_) tidak mengidentifikasi penyebab. SF10 I0 tidak dipilot karena kriteria kelayakan terpenuhi tanpa blok itu.

Tabel E.4 Peristiwa yang Tidak Tercatat atau Menyimpang Sebelum G3

| **No** | **Peristiwa**                                                                                                                                                                                                              | **Bukti**                                                        | **Dampak pada data**                                                                                                         |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| 1      | Pilot v1 diarsipkan; δ<sub>SF1</sub> 0,40 digantikan 0,35                                                                                                                                                                  | RUN_LOG                                                          | Tidak dicampur dengan v2/v2b                                                                                                 |
| 2      | Percobaan pertama SF1 I2 (2026-12-10 20:44:34) dibatalkan: Defender aktif; sebagian berkas hilang                                                                                                                          | RUN_LOG; riwayat git                                             | Tidak dipakai; ρ percobaan itu tidak punya berkas.                                                                           |
| 3      | Beberapa blok dimulai lalu dibatalkan dan diulang oleh peneliti                                                                                                                                                            | Keterangan peneliti; jumlah dan jam tidak tercatat               | Tidak ada data dari blok itu yang dipakai                                                                                    |
| 4      | Restart layanan di luar runner pada 2026-12-10/11: log PostgreSQL mencatat restart bersih pukul 23:32:00, 23:59:51, dan 00:05:14 serta pembatalan statement timeout pukul 23:42:30 dan 23:54:03 tanpa blok pada runs.jsonl | Log PostgreSQL                                                   | Tidak ada data dari jendela itu yang dipakai; penyebab dan isi eksekusi.                                                     |
| 5      | Restart layanan di luar runner pada 2026-12-12 pukul 22:27:13 (berhenti bersih), antara blok I1 dan I2 SF1                                                                                                                 | Log PostgreSQL; precheck                                         | Keadaan cache awal blok I2 dapat berbeda (memori tersedia 5170 MB vs 3555 MB); δ<sub>SF1</sub> tidak bergantung pada blok I2 |
| 6      | Precheck pilot2b_SF1_I0 (2026-12-10 23:22:29) dan pilot2b_SF1_I1 (22:07:48) tertimpa oleh precheck bernama sama                                                                                                            | Riwayat git (5b5e7df) untuk versi pertama; versi kedua tidak ada | Tidak berdampak pada data; bukti pra-blok tidak lengkap                                                                      |
| 7      | K13 dan K25 (SF1 I0) tersensor pada τ pilot 10 menit                                                                                                                                                                       | conditions.jsonl                                                 | Dilaporkan sebagai batas; τ G4 = 60 menit                                                                                    |
| 8      | Ruang disk bebas turun dari 98,2 GiB (G0) menjadi 80,6 GiB; penyebab tidak diketahui                                                                                                                                       | Pemeriksaan disk                                                 | Di atas kebutuhan ≈ 52 GiB (Tabel A.10)                                                                                      |
| 9      | Pengaturan shared_buffers diubah dari 2 GB ke 1 GB setelah diagnostik K33 (empat blok eksploratif B1-B4, dua blok ulang gagal teknis)                                                                                      | RUN_LOG                                                          | Pengaturan dipilih setelah melihat satu kondisi; dilaporkan sebagai ancaman validitas (Subbab 3.8)                           |
| 10     | Dua sensor GPU menambah kolom log HWiNFO di tengah log; pemicu tidak diketahui                                                                                                                                             | hwinfo_gaps.py                                                   | Runner diperbaiki (dc7d254); tidak ada kegagalan teknis                                                                      |

Lampiran F  
Repositori Penelitian

Repositori penelitian: PostgreSQL Query Rewriting and Indexing

URL: <https://github.com/LouiseDerizhy/postgresql-query-rewriting-and-indexing>

Repositori ini menyediakan artefak pendukung penelitian yang meliputi:

1. dataset/: hanya _manifest_ _hash_ (SHA-256) dan log pembangkitan; berkas .tbl tidak disertakan.
2. documentation/: dokumentasi pembangkitan dataset, validasi database, dan validasi query.
3. sql/: skrip SQL untuk constraint, indexing, loading, query, schema, dan validation.
4. tools/: skrip pembangkitan dan catatan sumber unduhan TPC-H 3.0.1 beserta _hash_; biner dan kode sumber dbgen tidak disertakan.
5. environment.txt: informasi lingkungan eksperimen.

Repository disediakan sebagai dokumentasi dan artefak pendukung agar tahapan persiapan serta validasi penelitian dapat ditelusuri dan direproduksi.