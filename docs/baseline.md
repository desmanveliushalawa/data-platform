# Baseline Awal Pembelajaran Data Engineering

## 1. Tanggal dan Posisi

- Tanggal baseline awal: 18 Desember 2026
- Pembaruan terakhir: 24 Desember 2026
- Fase saat ini: Fase 1.1 - SQL (PostgreSQL di Docker)
- Status: Persiapan lingkungan lokal selesai dan pembelajaran SQL sedang berlangsung.

Dokumen ini mencatat kondisi awal kemampuan, lingkungan
pengembangan, serta keputusan teknis yang menjadi dasar
pelaksanaan proyek Data Engineering.

Baseline awal dibuat pada 18 Desember 2026 dan diperbarui
sesuai perkembangan proyek.

## 2. Lingkungan Lokal

Lingkungan pengembangan yang sudah disiapkan:

- WSL2 Ubuntu
- Docker
- Git dan GitHub
- uv
- Python
- PostgreSQL 17

Repositori portofolio `data-platform` telah dibuat dan
terhubung dengan GitHub.

Google Cloud Platform (GCP) ditunda ke Fase 2 karena
aktivasi Free Trial memerlukan pembayaran awal.

Untuk sementara, pengembangan dilakukan secara lokal
menggunakan WSL2, Docker, dan PostgreSQL.

## 3. Keputusan Sumber Data

### 3.1 Dataset yang Dipilih

Dataset utama:

**Brazilian E-Commerce Public Dataset by Olist**

Penyedia: Olist

Sumber:
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

Dataset ini berisi sekitar 100.000 pesanan e-commerce
di Brasil pada periode 2016–2018.

Data mencakup informasi mengenai:

- Pelanggan
- Pesanan
- Produk
- Penjual
- Pembayaran
- Pengiriman
- Ulasan pelanggan

### 3.2 Riwayat Perubahan Dataset

Dataset yang sebelumnya direncanakan adalah
AIS (Automatic Identification System).

Pada 24 Desember 2026, keputusan sumber data
diperbarui dari AIS menjadi Olist E-Commerce.

AIS tidak lagi menjadi dataset utama pada Fase 1.

### 3.3 Alasan Pemilihan Olist

Olist dipilih karena menyediakan beberapa tabel
relasional yang saling berhubungan.

Struktur dataset tersebut memungkinkan pembelajaran:

1. Penggabungan data menggunakan JOIN.
2. Pengolahan data menggunakan CTE.
3. Analisis menggunakan window functions.
4. Agregasi dan transformasi data.
5. Identifikasi duplikasi data.
6. Pengembangan proses pengambilan data.
7. Pembangunan pipeline ETL.

Dataset Olist juga memungkinkan penerapan konsep
Data Engineering menggunakan Python, PostgreSQL,
dan Docker.

### 3.4 Lisensi dan Ketentuan Penggunaan

Lisensi dataset:

**Creative Commons Attribution-NonCommercial-ShareAlike
4.0 International (CC BY-NC-SA 4.0)**

Ketentuan penggunaan:

- Dataset digunakan untuk pembelajaran dan portofolio nonkomersial.
- Sumber dan penyedia dataset dicantumkan dalam dokumentasi.
- Penggunaan dan distribusi data mengikuti ketentuan lisensi.
- Dataset mentah tidak dimasukkan ke repositori Git.
- Pengguna dapat mengunduh dataset dari sumber aslinya.

## 4. Baseline SQL

### 4.1 SQL Dasar

Topik:

- SELECT
- WHERE
- JOIN
- GROUP BY
- HAVING

Status:

Sudah memiliki pemahaman dasar, tetapi masih memerlukan
latihan dan evaluasi untuk memastikan kemampuan saat ini.

### 4.2 SQL Menengah-Lanjut

Topik yang akan dipelajari:

1. Deduplication
2. Running Total
3. Join Fan-out
4. Sessionization
5. Membaca EXPLAIN

Status: **0/5**

Kelima topik belum dipraktikkan secara khusus
dan belum dinyatakan lulus evaluasi.

Kemampuan akan dievaluasi kembali pada Gerbang Fase 1.

## 5. Baseline Python dan Pipeline

### 5.1 Python

Materi:

- Function
- Requests dan REST API
- Pengolahan CSV dan JSON
- Pytest

Status:

Sudah pernah mempelajari beberapa konsep tersebut,
tetapi masih memerlukan latihan ulang untuk
memperkuat pemahaman sintaks dan penerapannya.

### 5.2 Ekstraktor API

Target:

Membangun ekstraktor API dengan mekanisme:

- Retry
- Penanganan error
- Pengujian otomatis

Status: Belum dikerjakan.

Catatan:

Pengunduhan dataset Olist menggunakan KaggleHub
merupakan tahap awal pengambilan data, tetapi belum
memenuhi seluruh persyaratan ekstraktor API.

### 5.3 Pipeline Data Idempoten

Target:

Membangun pipeline sederhana yang dapat dijalankan
berulang kali tanpa menghasilkan duplikasi data.

Status: Belum dikerjakan.

## 6. Posisi dan Target Pembelajaran

### Posisi Saat Ini

- Fase 0: Tidak selesai sepenuhnya (Aktivasi Google Cloud Platform (GCP) ditunda ke Fase 2).
- Fase 1.1: Sedang berlangsung.
- PostgreSQL 17: Berjalan menggunakan Docker.
- Dataset Olist: Dipilih dan diunduh.
- SQL menengah-lanjut: 0/5.
- Pipeline idempoten: Belum dikerjakan.

### Target Sesi 24 Desember 2026

1. Memastikan struktur repositori tertata dengan baik.
2. Memperbarui dokumentasi keputusan dataset Olist.
3. Memastikan atribusi dan lisensi dataset terdokumentasi.
4. Memastikan dataset mentah dan virtual environment
   tidak masuk ke repositori Git.
5. Membuat commit perubahan pada branch khusus.
6. Memastikan working tree Git bersih.

## 7. Kesimpulan Baseline

Lingkungan pengembangan lokal telah siap digunakan.

Dataset utama yang digunakan pada Fase 1 adalah
Brazilian E-Commerce Public Dataset by Olist.

Keputusan tersebut menggantikan rencana awal
penggunaan dataset AIS.

Fokus pembelajaran berikutnya adalah memperkuat
kemampuan SQL, Python, pengujian otomatis,
serta pembangunan pipeline data yang terstruktur
dan idempoten.

Dokumen baseline ini digunakan sebagai acuan
untuk mengevaluasi perkembangan kemampuan
selama Fase 1.