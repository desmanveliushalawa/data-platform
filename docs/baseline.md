# Baseline Awal Pembelajaran Data Engineering

## 1. Tanggal dan Posisi

- Tanggal: 18 Desember 2026
- Fase: Fase 0 - Persiapan Lingkungan dan Evaluasi Awal
- Status: Persiapan lingkungan lokal selesai, evaluasi kemampuan belum dilakukan.

Dokumen ini mencatat kondisi awal kemampuan dan lingkungan
pengembangan sebelum memasuki Fase 1.

## 2. Lingkungan Lokal

Lingkungan pengembangan yang sudah disiapkan dan berhasil dijalankan:

- WSL2 Ubuntu
- Docker
- Git dan GitHub
- uv
- Python

Repository portofolio `data-platform` sudah dibuat dan
terhubung dengan GitHub.

Google Cloud Platform (GCP) ditunda ke Fase 2 karena
aktivasi Free Trial memerlukan deposit awal Rp500.000.

Untuk sementara, pengembangan dilakukan secara lokal
menggunakan WSL2 dan Docker.

## 3. Sumber Data

Sumber data yang direncanakan adalah data AIS
(Automatic Identification System).

Catatan:

- Izin penggunaan dan publikasi dataset akan diverifikasi.
- Data mentah tidak akan dimasukkan ke repository Git.
- Dataset akan digunakan sesuai ketentuan sumber data.

## 4. Baseline SQL

### SQL Dasar

Topik:

- SELECT
- WHERE
- JOIN
- GROUP BY
- HAVING

Status:
Sudah memiliki pemahaman dasar, tetapi masih perlu
latihan dan evaluasi untuk memastikan kemampuan saat ini.

### SQL Menengah-Lanjut

Topik yang akan dipelajari:

1. Deduplication
2. Running Total
3. Join Fan-out
4. Sessionization
5. Membaca EXPLAIN

Status: 0/5

Kelima topik belum pernah dipraktikkan secara khusus.

Kemampuan akan dievaluasi kembali pada Gerbang Fase 1.

## 5. Baseline Python dan Pipeline

### Python

Materi:

- Function
- Requests dan REST API
- Pengolahan CSV dan JSON
- Pytest

Status:
Sudah pernah mempelajari dan menggunakan beberapa
konsep tersebut, tetapi sebagian sintaks dan penerapannya
mulai terlupakan sehingga perlu latihan ulang.

### Ekstraktor API

Target:
Membangun ekstraktor API dengan mekanisme retry,
penanganan error, dan pengujian otomatis.

Status: Belum dikerjakan.

### Pipeline Data Idempoten

Target:
Membangun pipeline sederhana yang dapat dijalankan
berulang kali tanpa menghasilkan duplikasi data.

Status: Belum dikerjakan.

## 6. Kesimpulan Baseline

Lingkungan pengembangan lokal sudah siap digunakan.

Fokus berikutnya adalah memperkuat kemampuan SQL,
Python produksi, pengujian otomatis, serta pengembangan
pipeline data yang terstruktur dan idempoten.

Baseline ini akan digunakan sebagai pembanding
untuk mengevaluasi perkembangan pada Fase 1.

# Project Baseline

## Dataset Decision

Selected dataset: Brazilian E-Commerce Public Dataset by Olist

Previous dataset: AIS

### Reason

Olist was selected because it provides multiple relational
tables suitable for practicing intermediate and advanced SQL.

The dataset supports:

- JOIN
- CTE
- Window functions
- Aggregations
- Data ingestion
- ETL pipelines

### License

License: CC BY-NC-SA 4.0

Source:
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

The dataset will be used for non-commercial educational
and portfolio purposes.

Raw dataset files will not be committed to GitHub.
