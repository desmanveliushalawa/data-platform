# Data Platform

Repositori ini merupakan proyek portofolio Data Engineering yang dikembangkan untuk mempelajari dan menerapkan konsep rekayasa data, pengelolaan basis data, serta praktik pengembangan perangkat lunak berbasis Python.

Proyek ini dikembangkan secara bertahap dengan fokus pada pembangunan fondasi keterampilan yang dibutuhkan untuk menjadi Junior Data Engineer.

## 1. Tujuan Proyek

Tujuan utama pengembangan proyek ini adalah:

1. Mempelajari struktur proyek Python yang profesional, terorganisasi, dan mudah dipelihara.
2. Mengembangkan proses ekstraksi dan pengambilan data dari API maupun sumber eksternal lainnya.
3. Mengolah dan mentransformasi dataset secara efisien.
4. Menerapkan validasi dan pengujian kualitas data.
5. Membangun alur pemrosesan data (data pipeline) yang terstruktur, otomatis, dan dapat dijalankan ulang.
6. Mengembangkan keterampilan SQL menggunakan PostgreSQL.
7. Menerapkan pengelolaan lingkungan pengembangan menggunakan Docker.
8. Memahami penggunaan Git dan GitHub untuk pengelolaan versi serta dokumentasi proyek.
9. Membangun pipeline data yang idempoten untuk mencegah duplikasi data.
10. Mengembangkan proyek portofolio yang dapat direproduksi dan dikembangkan secara berkelanjutan.

## 2. Teknologi

Teknologi yang digunakan dan direncanakan dalam proyek ini meliputi:

| Teknologi | Fungsi | Status |
|---|---|---|
| Python | Pengolahan data dan pengembangan pipeline | Digunakan |
| uv | Pengelolaan lingkungan dan dependensi Python | Digunakan |
| Git | Pengelolaan versi kode | Digunakan |
| GitHub | Penyimpanan dan pengelolaan repositori | Digunakan |
| WSL2 Ubuntu | Lingkungan pengembangan berbasis Linux | Digunakan |
| Docker | Pengelolaan container | Digunakan |
| PostgreSQL 17 | Basis data relasional dan pembelajaran SQL | Digunakan |
| Pytest | Pengujian otomatis | Direncanakan |
| Google Cloud Platform | Infrastruktur cloud | Ditunda ke Fase 2 |

Status teknologi akan diperbarui sesuai perkembangan implementasi proyek.

## 3. Status Proyek

Proyek saat ini berada pada:

**Fase 1.1: Pembelajaran SQL menggunakan PostgreSQL di Docker.**

### 3.1 Persiapan Lingkungan Lokal

Lingkungan pengembangan lokal telah disiapkan menggunakan:

- WSL2 Ubuntu
- Python
- uv
- Git dan GitHub
- Docker
- PostgreSQL 17

Repositori `data-platform` telah dibuat dan terhubung dengan GitHub.

PostgreSQL dijalankan menggunakan container Docker bernama `postgres-local`.

### 3.2 Pekerjaan yang Belum Diselesaikan

Meskipun lingkungan pengembangan lokal telah siap, beberapa pekerjaan masih tertunda:

1. Aktivasi Google Cloud Platform (GCP) ditunda ke Fase 2.
2. Konfigurasi budget alert GCP belum dilakukan.
3. Evaluasi kemampuan awal belum diselesaikan secara menyeluruh.
4. Penguasaan SQL menengah hingga lanjutan masih memerlukan latihan dan evaluasi.

Dengan demikian, persiapan lingkungan lokal telah selesai, tetapi tidak seluruh target Fase 0 dinyatakan selesai.

### 3.3 Fokus Pengembangan Saat Ini

Fokus pembelajaran dan pengembangan pada Fase 1.1 meliputi:

1. Pengelolaan dataset Olist E-Commerce.
2. Penggunaan PostgreSQL melalui Docker.
3. Pembelajaran SQL menengah hingga lanjutan.
4. Pemahaman relasi antartabel.
5. Persiapan proses pengambilan dan pemuatan data.
6. Pengembangan fondasi pipeline Data Engineering.

## 4. Dataset yang Digunakan

Proyek ini menggunakan:

**Brazilian E-Commerce Public Dataset by Olist**

Dataset Olist merupakan kumpulan data transaksi perdagangan elektronik di Brasil yang mencakup sekitar 100.000 pesanan selama periode 2016 hingga 2018.

Dataset menyediakan informasi mengenai:

- Pelanggan
- Pesanan
- Produk
- Penjual
- Pembayaran
- Pengiriman
- Ulasan pelanggan
- Lokasi geografis

Data disediakan dalam beberapa file CSV yang memiliki hubungan antartabel.

### 4.1 Alasan Pemilihan Dataset

Pada perencanaan awal, proyek mempertimbangkan penggunaan data AIS (Automatic Identification System).

Namun, dataset utama kemudian diganti menjadi Olist E-Commerce.

Keputusan ini dibuat karena Olist memiliki struktur data relasional yang lebih sesuai dengan fokus pembelajaran SQL pada Fase 1.

Dataset Olist memungkinkan penerapan:

1. Pengelolaan basis data relasional.
2. Penggabungan data antartabel menggunakan JOIN.
3. Pengolahan data menggunakan Common Table Expression (CTE).
4. Analisis menggunakan window functions.
5. Agregasi dan transformasi data.
6. Identifikasi dan penanganan duplikasi.
7. Analisis hubungan antartabel.
8. Pengembangan proses data ingestion.
9. Pembangunan pipeline Extract, Transform, Load (ETL).

Penggunaan Olist juga mendukung pembelajaran Python, PostgreSQL, dan Docker dalam satu proyek yang terintegrasi.

### 4.2 Struktur Dataset

Dataset Olist terdiri atas beberapa file utama:

| File | Deskripsi |
|---|---|
| `olist_customers_dataset.csv` | Informasi pelanggan |
| `olist_orders_dataset.csv` | Informasi pesanan |
| `olist_order_items_dataset.csv` | Detail item pesanan |
| `olist_products_dataset.csv` | Informasi produk |
| `olist_sellers_dataset.csv` | Informasi penjual |
| `olist_order_payments_dataset.csv` | Informasi pembayaran |
| `olist_order_reviews_dataset.csv` | Ulasan pelanggan |
| `olist_geolocation_dataset.csv` | Informasi geografis |
| `product_category_name_translation.csv` | Terjemahan kategori produk |

File-file tersebut digunakan sebagai sumber data untuk pembelajaran SQL dan pengembangan pipeline.

## 5. Sumber dan Atribusi Dataset

Informasi sumber dataset:

- **Nama dataset:** Brazilian E-Commerce Public Dataset by Olist
- **Penyedia:** Olist
- **Sumber:** https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
- **Lisensi:** Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)
- **Teks lisensi resmi:** https://creativecommons.org/licenses/by-nc-sa/4.0/

### 5.1 Ketentuan Penggunaan

Dataset digunakan untuk tujuan pembelajaran, penelitian, dan pengembangan portofolio nonkomersial.

Penggunaan dataset mengikuti ketentuan lisensi CC BY-NC-SA 4.0:

1. **Atribusi (BY):** Memberikan atribusi yang sesuai kepada penyedia dataset.
2. **Nonkomersial (NC):** Tidak menggunakan materi untuk tujuan komersial.
3. **Berbagi Serupa (SA):** Materi adaptasi yang dibagikan harus menggunakan lisensi yang sama atau kompatibel.

Penggunaan dataset tidak menyiratkan dukungan atau afiliasi resmi dari Olist terhadap proyek ini.

### 5.2 Kebijakan Penyimpanan Dataset

File dataset mentah tidak disertakan dalam repositori publik.

Dataset disimpan secara lokal pada direktori:

`data/raw/`

Direktori tersebut dikecualikan dari pelacakan Git melalui `.gitignore`.

Pengguna yang ingin mereproduksi proyek dapat mengunduh dataset dari sumber aslinya.

## 6. Struktur Proyek

Struktur proyek yang digunakan saat ini:

```text
data-platform/
├── .gitignore
├── README.md
├── LICENSE
├── data/
│   └── raw/
├── docs/
│   └── baseline.md
└── scripts/
    └── download_olist.py
```

Keterangan:

| Direktori atau File | Fungsi |
|---|---|
| `data/` | Menyimpan data proyek secara lokal |
| `data/raw/` | Menyimpan dataset mentah |
| `docs/` | Menyimpan dokumentasi proyek |
| `docs/baseline.md` | Mencatat kondisi awal dan perkembangan pembelajaran |
| `scripts/` | Menyimpan script Python |
| `scripts/download_olist.py` | Mengunduh dataset Olist |
| `.gitignore` | Mengecualikan file tertentu dari pelacakan Git |
| `README.md` | Dokumentasi utama proyek |
| `LICENSE` | Lisensi kode repositori |

Virtual environment `.venv/` dibuat secara lokal dan tidak dimasukkan ke dalam repositori Git.

Struktur proyek akan berkembang sesuai kebutuhan implementasi.

## 7. Pengunduhan Dataset

Dataset Olist dapat diunduh menggunakan library Python `kagglehub`.

### 7.1 Persiapan Lingkungan

Buat virtual environment menggunakan uv:

```bash
uv venv .venv
```

Aktifkan virtual environment:

```bash
source .venv/bin/activate
```

Instal KaggleHub:

```bash
uv pip install kagglehub
```

### 7.2 Mengunduh Dataset

Jalankan script pengunduhan dari root proyek:

```bash
python scripts/download_olist.py
```

Script tersebut digunakan untuk mengambil dataset Olist dari Kaggle dan menyalin file CSV ke direktori:

```text
data/raw/
```

Jika Kaggle meminta autentikasi, pengguna perlu mengikuti mekanisme autentikasi yang disediakan Kaggle.

### 7.3 Memeriksa Dataset

Setelah proses pengunduhan selesai, periksa file menggunakan:

```bash
ls -lh data/raw/
```

Dataset mentah tetap disimpan secara lokal dan tidak diunggah ke GitHub.

## 8. Baseline Kemampuan SQL

Pembelajaran SQL dibagi menjadi dua kelompok.

### 8.1 SQL Dasar

Materi:

- SELECT
- WHERE
- JOIN
- GROUP BY
- HAVING

Status:

Telah memiliki pemahaman dasar, tetapi masih memerlukan latihan dan evaluasi untuk memastikan tingkat penguasaan.

### 8.2 SQL Menengah hingga Lanjutan

Materi yang menjadi target pembelajaran:

1. Deduplication
2. Running Total
3. Join Fan-out
4. Sessionization
5. Membaca EXPLAIN

**Status evaluasi: 0/5**

Kelima materi belum dinyatakan lulus evaluasi praktik.

Kemajuan akan dicatat berdasarkan hasil latihan dan evaluasi, bukan hanya berdasarkan penyelesaian materi teori.

## 9. Rencana Pengembangan Pipeline

Pengembangan pipeline dilakukan secara bertahap.

### 9.1 Data Ingestion

Mengembangkan proses pengambilan data dari sumber eksternal.

Target:

- Pengunduhan data
- Penanganan error
- Mekanisme retry
- Pengelolaan lokasi penyimpanan
- Pengujian proses pengambilan data

### 9.2 Data Storage

Menggunakan PostgreSQL sebagai penyimpanan data relasional.

Target:

- Membuat tabel
- Menentukan tipe data
- Memahami primary key dan foreign key
- Memuat data CSV
- Mengelola hubungan antartabel

### 9.3 Data Transformation

Melakukan transformasi data menggunakan SQL dan Python.

Target:

- Pembersihan data
- Penanganan nilai kosong
- Deduplication
- Agregasi
- Transformasi antartabel

### 9.4 Data Quality

Menerapkan pemeriksaan kualitas data.

Target:

- Validasi skema
- Pemeriksaan nilai kosong
- Pemeriksaan duplikasi
- Pengujian otomatis
- Validasi hasil transformasi

### 9.5 Pipeline Idempoten

Membangun pipeline yang dapat dijalankan berulang kali tanpa menghasilkan duplikasi data yang tidak diinginkan.

Status:

Belum diimplementasikan.

## 10. Prinsip Pengembangan

Proyek dikembangkan dengan menerapkan prinsip:

1. **Reproducibility:** Proses dapat dijalankan ulang menggunakan instruksi yang terdokumentasi.
2. **Modularity:** Komponen proyek dipisahkan berdasarkan tanggung jawabnya.
3. **Data Quality:** Kualitas data diperiksa sebelum dan setelah transformasi.
4. **Idempotency:** Proses berulang tidak menghasilkan efek samping yang tidak diinginkan.
5. **Version Control:** Perubahan kode dan dokumentasi dikelola menggunakan Git.
6. **Documentation:** Keputusan teknis dan perkembangan proyek dicatat secara konsisten.
7. **Security:** Kredensial, token API, dan informasi sensitif tidak disimpan dalam repositori publik.

## 11. Dokumentasi Perkembangan

Perkembangan pembelajaran dan keputusan teknis dicatat dalam:

`docs/baseline.md`

Dokumen tersebut digunakan sebagai acuan untuk membandingkan kemampuan awal dengan hasil evaluasi pada fase berikutnya.

Status implementasi akan diperbarui berdasarkan pekerjaan yang benar-benar telah diselesaikan.

## 12. Pengembang

**Desman Velius Halawa**

Proyek portofolio pembelajaran Data Engineering.