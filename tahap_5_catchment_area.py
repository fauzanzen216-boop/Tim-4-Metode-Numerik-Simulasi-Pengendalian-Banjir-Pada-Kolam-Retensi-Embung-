
# ============================================================
# PROJECT METODE NUMERIK
# SIMULASI PENGENDALIAN BANJIR PADA KOLAM RETENSI/EMBUNG
# KELOMPOK 4 - UNIVERSITAS ESA UNGGUL
#
# TAHAP KELIMA: MENGHITUNG CATCHMENT AREA
# METODE RASIONAL
# ============================================================

# ------------------------------------------------------------
# 1. DATA LUAS CATCHMENT AREA
# Berdasarkan Tabel 5 Jurnal SOSTECH
# ------------------------------------------------------------

data_lahan = [
    ("A", 23.85),
    ("B", 16.78),
    ("TC", 26.83),
    ("D", 11.91),
    ("E", 25.31),
    ("F", 2.38),
    ("G", 3.58),
    ("H", 2.43),
    ("I", 3.23),
    ("J", 12.46),
    ("K", 13.34),
    ("L", 11.81),
    ("M", 10.75),
    ("N", 1.67),
    ("O", 6.52),
    ("P", 22.85),
    ("Q", 8.22),
    ("Q", 8.88),
    ("R", 27.13),
    ("R", 15.30),
    ("S", 15.74),
    ("T", 21.83),
    ("Z", 6.52),
    ("H", 1.64),
    ("b1", 2.08),
    ("aa1", 1.02),
    ("h2", 4.06),
    ("H", 5.04),
    ("H3", 0.30),
    ("H", 0.66),
    ("LP", 2.24),
    ("D1", 0.98),
    ("B", 3.61),
    ("A3", 1.87),
    ("D2", 0.83),
    ("B4", 1.88),
    ("C2", 1.22),
    ("C1", 1.47),
    ("A4", 0.99),
    ("A1", 1.64),
    ("B3", 2.91),
    ("B2", 1.94),
    ("A2", 2.38),
    ("AB1", 1.01),
    ("Polres Serang", 2.31),
    ("AA2", 0.93),
    ("E4", 0.45),
    ("AA3", 1.34),
    ("AB2", 0.55),
    ("E7", 0.40),
    ("E6", 0.42),
    ("E5", 0.43),
    ("AB3", 0.64),
    ("E8", 0.50),
    ("Polres Serang", 0.60)
]

# Menghitung total luas Catchment Area
total_CA = sum(luas for titik, luas in data_lahan)

# Konversi hektar menjadi meter persegi
A = total_CA * 10000

# ------------------------------------------------------------
# 2. PARAMETER PERENCANAAN
# ------------------------------------------------------------

C = 0.75
kedalaman = 3.0
faktor_keamanan = 0.30

# Intensitas hujan periode ulang 25 tahun
# Berdasarkan Tabel 4 Jurnal SOSTECH

durasi = [1, 2, 3, 4, 5]

intensitas = [
    62.72,
    25.09,
    8.36,
    3.14,
    1.25
]

# ------------------------------------------------------------
# 3. MENAMPILKAN HASIL CATCHMENT AREA
# ------------------------------------------------------------

print("=" * 65)
print("PERHITUNGAN CATCHMENT AREA")
print("KOLAM RETENSI KABUPATEN SERANG")
print("=" * 65)

print("\nDATA LUAS DAERAH TANGKAPAN AIR")
print("-" * 40)

for titik, luas in data_lahan:
    print(f"Titik {titik:15} : {luas:8.2f} Ha")

print("-" * 40)

print(f"Jumlah titik lahan : {len(data_lahan)}")
print(f"Total CA           : {total_CA:.2f} Ha")
print(f"Luas CA            : {A:,.0f} m2")

# ------------------------------------------------------------
# 4. PERHITUNGAN VOLUME AIR
# Rumus V = C x I x A x t
# Intensitas dikonversi dari mm/jam ke m/jam
# ------------------------------------------------------------

print("\nHASIL PERHITUNGAN VOLUME AIR")
print("=" * 95)

print(
    f"{'Durasi':<10}"
    f"{'Intensitas':<15}"
    f"{'Volume Air':<18}"
    f"{'Volume +30%':<18}"
    f"{'Luas Kolam':<15}"
)

print(
    f"{'Jam':<10}"
    f"{'mm/jam':<15}"
    f"{'m3':<18}"
    f"{'m3':<18}"
    f"{'m2':<15}"
)

print("-" * 95)

hasil = []

for i in range(len(durasi)):

    t = durasi[i]
    I = intensitas[i]

    # Konversi intensitas hujan
    I_meter = I / 1000

    # Menghitung volume limpasan
    V = C * I_meter * A * t

    # Menambahkan faktor keamanan 30%
    V_total = V * (1 + faktor_keamanan)

    # Menghitung luas kolam retensi
    luas_kolam = V_total / kedalaman

    # Menghitung luas dalam hektar
    luas_ha = luas_kolam / 10000

    hasil.append(
        (t, I, V, V_total, luas_kolam, luas_ha)
    )

    print(
        f"{t:<10}"
        f"{I:<15.2f}"
        f"{V:<18,.2f}"
        f"{V_total:<18,.2f}"
        f"{luas_kolam:<15,.2f}"
    )

print("=" * 95)

# ------------------------------------------------------------
# 5. MENENTUKAN KEBUTUHAN KOLAM TERBESAR
# ------------------------------------------------------------

hasil_maksimum = max(hasil, key=lambda x: x[3])

print("\nKESIMPULAN PERHITUNGAN")
print("-" * 50)

print(f"Total Catchment Area : {total_CA:.2f} Ha")
print(f"Koefisien Limpasan   : {C}")
print(f"Kedalaman Kolam      : {kedalaman} m")
print(f"Durasi Hujan         : {hasil_maksimum[0]} jam")
print(f"Volume Limpasan      : {hasil_maksimum[2]:,.2f} m3")
print(f"Volume +30%          : {hasil_maksimum[3]:,.2f} m3")
print(f"Luas Kolam           : {hasil_maksimum[4]:,.2f} m2")
print(f"Luas Kolam           : {hasil_maksimum[5]:.2f} Ha")

print("\nPerhitungan Tahap Kelima Selesai.")
print("=" * 50)

# ------------------------------------------------------------
# 6. MENYIMPAN HASIL PERHITUNGAN KE CSV
# ------------------------------------------------------------

import csv

with open("hasil_tahap_5.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Durasi (Jam)",
        "Intensitas (mm/jam)",
        "Volume Air (m3)",
        "Volume +30% (m3)",
        "Luas Kolam (m2)",
        "Luas Kolam (Ha)"
    ])

    for data in hasil:
        writer.writerow(data)

print("Data berhasil disimpan ke hasil_tahap_5.csv")
