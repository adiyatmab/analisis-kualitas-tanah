import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# -----------------------------------------------------------------------------
# LANGKAH 1: MEMBACA DATA
# -----------------------------------------------------------------------------
# Membaca data dari file CSV yang sudah kita siapkan
try:
    df = pd.read_csv('data_kualitas_tanah.csv')
except FileNotFoundError:
    print("Error: File 'data_kualitas_tanah.csv' tidak ditemukan.")
    print("Pastikan file tersebut berada di folder yang sama dengan script ini.")
    exit()

# -----------------------------------------------------------------------------
# LANGKAH 2: FUNGSI UNTUK MENGHITUNG SKOR (NORMALISASI)
# Berdasarkan fungsi penilaian di skripsi Anda (Lampiran 4)
# -----------------------------------------------------------------------------

def score_linear_naik(nilai, batas_bawah, batas_atas):
    """Fungsi untuk parameter di mana nilai lebih tinggi lebih baik."""
    if nilai <= batas_bawah:
        return 0.0
    if nilai >= batas_atas:
        return 1.0
    return (nilai - batas_bawah) / (batas_atas - batas_bawah)

def score_linear_turun(nilai, batas_bawah, batas_atas):
    """Fungsi untuk parameter di mana nilai lebih rendah lebih baik."""
    if nilai <= batas_bawah:
        return 1.0
    if nilai >= batas_atas:
        return 0.0
    return (batas_atas - nilai) / (batas_atas - batas_bawah)

def score_optimum(nilai, batas_bawah, optimum, batas_atas):
    """Fungsi untuk parameter dengan nilai optimum di tengah."""
    if nilai <= batas_bawah or nilai >= batas_atas:
        return 0.0
    if nilai < optimum:
        return (nilai - batas_bawah) / (optimum - batas_bawah)
    else: # nilai >= optimum
        return (batas_atas - nilai) / (batas_atas - optimum)

# -----------------------------------------------------------------------------
# LANGKAH 3: MENGAPLIKASIKAN FUNGSI SKOR KE SETIAP PARAMETER
# Batas nilai diambil dari Tabel 3.4 di skripsi Anda
# -----------------------------------------------------------------------------

# Sifat Fisik
df['skor_jeluk_perakaran'] = df['Jeluk_Perakaran'].apply(lambda x: score_linear_naik(x, 10, 30))
df['skor_berat_volume'] = df['Berat_Volume'].apply(lambda x: score_linear_turun(x, 1.1, 2.1))
# Porositas menggunakan fungsi optimum, dengan nilai ideal di 50-80%
df['skor_porositas'] = df['Porositas'].apply(lambda x: score_optimum(x, 20, 50, 80)) 
df['skor_kemantapan_agregat'] = df['Kemantapan_Agregat'].apply(lambda x: score_linear_naik(x, 30, 60))

# Sifat Kimia
df['skor_ph'] = df['pH'].apply(lambda x: score_optimum(x, 4.5, 6.5, 8.5))
df['skor_c_organik'] = df['C_Organik'].apply(lambda x: score_linear_naik(x, 0.8, 1.9))
df['skor_n_total'] = df['N_Total'].apply(lambda x: score_linear_naik(x, 0.1, 0.2))
df['skor_p_tersedia'] = df['P_Tersedia'].apply(lambda x: score_optimum(x, 1.4, 1.65, 1.9))
df['skor_nitrat'] = df['Nitrat'].apply(lambda x: score_optimum(x, 0.006, 0.007, 0.008))
df['skor_k_tertukar'] = df['K_Tertukar'].apply(lambda x: score_optimum(x, 0.040, 0.045, 0.050))

# Toksisitas
df['skor_timbal'] = df['Timbal'].apply(lambda x: score_linear_turun(x, 20, 30))
df['skor_kadmium'] = df['Kadmium'].apply(lambda x: score_linear_turun(x, 0, 5))

# -----------------------------------------------------------------------------
# LANGKAH 4: MENGHITUNG INDEKS KUALITAS TANAH (IKT)
# Bobot diambil dari Tabel 5.3 Perhitungan Indeks Kualitas Tanah
# -----------------------------------------------------------------------------

# Definisikan bobot untuk setiap parameter berdasarkan fungsinya
bobot = {
    # Fungsi: Pelestarian Aktivitas Biologi (Total Bobot 0.4)
    'jeluk_perakaran': 0.060,
    'berat_volume_bio': 0.040,
    'porositas_bio': 0.020,
    'c_organik_kelengasan': 0.040,
    'kemantapan_agregat_bio': 0.040,
    'ph': 0.010,
    'p_tersedia': 0.020,
    'k_tertukar': 0.020,
    'c_organik_keharaan': 0.030,
    'nitrat': 0.020,
    'timbal': 0.050,
    'kadmium': 0.050,
    
    # Fungsi: Pengatur dan Penyimpan Air (Total Bobot 0.3)
    'kemantapan_agregat_air': 0.180,
    'porositas_air': 0.060,
    'berat_volume_air': 0.060,
    
    # Fungsi: Filter dan Buffering (Total Bobot 0.3)
    'kemantapan_agregat_filter': 0.180,
    'porositas_filter': 0.030,
    'c_organik_filter': 0.045,
    'n_total_filter': 0.045
}

# Hitung IKT dengan mengalikan setiap skor dengan bobotnya yang sesuai
df['IKT'] = (
    df['skor_jeluk_perakaran'] * bobot['jeluk_perakaran'] +
    df['skor_berat_volume'] * bobot['berat_volume_bio'] +
    df['skor_porositas'] * bobot['porositas_bio'] +
    df['skor_c_organik'] * bobot['c_organik_kelengasan'] +
    df['skor_kemantapan_agregat'] * bobot['kemantapan_agregat_bio'] +
    df['skor_ph'] * bobot['ph'] +
    df['skor_p_tersedia'] * bobot['p_tersedia'] +
    df['skor_k_tertukar'] * bobot['k_tertukar'] +
    df['skor_c_organik'] * bobot['c_organik_keharaan'] +
    df['skor_nitrat'] * bobot['nitrat'] +
    df['skor_timbal'] * bobot['timbal'] +
    df['skor_kadmium'] * bobot['kadmium'] +
    df['skor_kemantapan_agregat'] * bobot['kemantapan_agregat_air'] +
    df['skor_porositas'] * bobot['porositas_air'] +
    df['skor_berat_volume'] * bobot['berat_volume_air'] +
    df['skor_kemantapan_agregat'] * bobot['kemantapan_agregat_filter'] +
    df['skor_porositas'] * bobot['porositas_filter'] +
    df['skor_c_organik'] * bobot['c_organik_filter'] +
    df['skor_n_total'] * bobot['n_total_filter']
)

# -----------------------------------------------------------------------------
# LANGKAH 5: MENAMPILKAN DAN MEMVISUALISASIKAN HASIL
# -----------------------------------------------------------------------------

# Tampilkan hasil perhitungan dalam format tabel
print("=====================================================")
print("     HASIL ANALISIS INDEKS KUALITAS TANAH (IKT)      ")
print("=====================================================")
print(df[['Jarak', 'IKT']].round(3))
print("\n")

# Buat visualisasi perbandingan IKT
plt.style.use('seaborn-v0_8-whitegrid')
fig, ax = plt.subplots(figsize=(10, 6))

bars = ax.bar(df['Jarak'].astype(str) + ' m', df['IKT'], color=['#d9534f', '#f0ad4e', '#5cb85c'])

ax.set_title('Perbandingan Indeks Kualitas Tanah (IKT) Berdasarkan Jarak dari TPST', fontsize=16)
ax.set_xlabel('Jarak dari TPST', fontsize=12)
ax.set_ylabel('Nilai IKT (Skor 0-1)', fontsize=12)
ax.set_ylim(0, 1)
ax.grid(axis='y', linestyle='--', alpha=0.7)

# Tambahkan label nilai di atas bar
for bar in bars:
    yval = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2.0, yval + 0.02, f'{yval:.3f}', ha='center', va='bottom')

# Simpan visualisasi sebagai file gambar
plt.savefig('grafik_ikt.png', dpi=300)

print("Grafik perbandingan IKT telah disimpan sebagai 'grafik_ikt.png'")

# Tampilkan plot
plt.show()