# Analisis Kualitas Tanah Pertanian di Sekitar TPST Piyungan

## 📜 Deskripsi Proyek

Proyek ini merupakan implementasi analisis data dari skripsi Sarjana saya di bidang Ilmu Tanah. Tujuannya adalah untuk menganalisis secara kuantitatif dampak Tempat Pengolahan Sampah Terpadu (TPST) Piyungan terhadap kualitas tanah pertanian di sekitarnya.

Analisis ini menggunakan metode **Indeks Kualitas Tanah (IKT)** yang dimodifikasi, dengan menghitung skor berdasarkan **12+ parameter fisik, kimia, dan toksisitas tanah** yang diukur dari sampel pada tiga jarak berbeda (300m, 600m, dan 900m).

**Tools:** Python, Pandas, Matplotlib

## 📊 Temuan Utama

Hasil analisis menunjukkan adanya tren penurunan kualitas tanah seiring dengan semakin dekatnya jarak dari TPST. Titik terdekat (300m) memiliki nilai IKT terendah, sementara titik terjauh (900m) menunjukkan kualitas tanah yang paling baik.

![Grafik Perbandingan IKT](grafik_ikt.png)

## 🚀 Cara Menjalankan Proyek

1.  **Clone repository ini:**
    ```bash
    git clone [https://github.com/adiyatmab/analisis-kualitas-tanah.git](https://github.com/adiyatmab/analisis-kualitas-tanah.git)
    cd NAMA_REPO_ANDA
    ```
2.  **Install library yang dibutuhkan:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Jalankan script analisis:**
    ```bash
    python analisis_kualitas_tanah.py
    ```
Script akan mencetak hasil IKT di terminal dan membuat file visualisasi `grafik_ikt.png`.

## 📁 Sumber Data

Data yang digunakan dalam analisis ini adalah data primer yang dikumpulkan selama penelitian lapangan dan dianalisis di laboratorium. Data tersebut disajikan dalam file `data_kualitas_tanah.csv`.