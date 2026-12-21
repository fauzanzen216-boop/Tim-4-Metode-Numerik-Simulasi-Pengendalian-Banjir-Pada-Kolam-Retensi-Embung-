# PERHITUNGAN VOLUME AIR PADA KOLAM RETENSI

## 1. Deskripsi

Perhitungan ini dilakukan untuk mengetahui volume total air limpasan yang masuk ke kolam retensi berdasarkan perubahan debit terhadap waktu. Perhitungan volume air diperlukan untuk mengetahui jumlah air yang harus ditampung sehingga dapat membantu dalam perencanaan kapasitas kolam retensi.

Berdasarkan jurnal *Perencanaan Penambahan Kolam Retensi untuk Pencegahan Banjir di Kawasan Pemerintahan Kabupaten Serang*, volume limpasan dipengaruhi oleh koefisien limpasan, intensitas hujan, luas Catchment Area, dan durasi hujan.

## 2. Data Perencanaan

Data yang digunakan dalam perhitungan adalah sebagai berikut:

| Parameter | Nilai | Satuan |
|---|---:|---|
| Catchment Area | 347,66 | Ha |
| Luas Catchment Area | 3.476.600 | m² |
| Koefisien limpasan (C) | 0,75 | - |
| Periode ulang hujan | 25 | Tahun |
| Durasi simulasi | 6 | Jam |
| Interval waktu | 1 | Jam |

Data debit masuk:

| Waktu (jam) | Debit Masuk (m³/s) |
|---:|---:|
| 0 | 0 |
| 1 | 45,43 |
| 2 | 36,34 |
| 3 | 18,17 |
| 4 | 9,09 |
| 5 | 4,54 |
| 6 | 0 |

## 3. Rumus Perhitungan

### A. Volume Air

V = ∫ Q(t) dt

Keterangan:
- V = Volume air (m³).
- Q(t) = Debit air terhadap waktu (m³/s).
- t = Waktu (detik).

### B. Perhitungan Luas Pendekatan

V = Δt/2 × [Q₀ + 2(Q₁ + Q₂ + ... + Qₙ₋₁) + Qₙ]

### C. Perhitungan dengan Pendekatan Polinomial

V = Δt/3 × [Q₀ + Qₙ + 4(Q₁ + Q₃ + ...) + 2(Q₂ + Q₄ + ...)]

Keterangan:
- Δt = Interval waktu (detik).
- Q₀ = Debit awal.
- Qₙ = Debit akhir.
- Q ganjil = Debit pada indeks ganjil.
- Q genap = Debit pada indeks genap.

## 4. Contoh Perhitungan Manual

Diketahui:
- Interval waktu = 1 jam = 3.600 detik.
- Jumlah interval = 6.
- Data debit masuk = 0; 45,43; 36,34; 18,17; 9,09; 4,54; 0 m³/s.

### A. Perhitungan Pertama

V = 3.600/2 × [0 + 2(45,43 + 36,34 + 18,17 + 9,09 + 4,54) + 0]

V = 1.800 × 227,14

**V = 408.852 m³**

### B. Perhitungan Kedua

V = 3.600/3 × [0 + 0 + 4(45,43 + 18,17 + 4,54) + 2(36,34 + 9,09)]

V = 1.200 × [272,56 + 90,86]

V = 1.200 × 363,42

**V = 436.104 m³**

## 5. Hasil Perhitungan

| Perhitungan | Volume Air (m³) |
|---|---:|
| Perhitungan pertama | 408.852 |
| Perhitungan kedua | 436.104 |

## 6. Perbandingan Hasil

Selisih hasil perhitungan:

Selisih = |436.104 - 408.852|

**Selisih = 27.252 m³**

Persentase perbedaan:

Persentase = (27.252 / 408.852) × 100%

**Persentase = 6,67%**

## 7. Analisis

Berdasarkan hasil perhitungan, volume total air yang masuk ke kolam retensi memiliki nilai yang berbeda pada kedua pendekatan perhitungan. Perhitungan pertama menghasilkan volume sebesar 408.852 m³, sedangkan perhitungan kedua menghasilkan volume sebesar 436.104 m³.

Perbedaan hasil terjadi karena penggunaan pendekatan matematis yang berbeda dalam memperkirakan luas daerah di bawah kurva debit terhadap waktu.

Debit air mengalami perubahan selama periode simulasi. Debit tertinggi terjadi pada jam pertama sebesar 45,43 m³/s, kemudian mengalami penurunan hingga mencapai 0 m³/s pada jam keenam.

## 8. Kesimpulan

Berdasarkan hasil perhitungan, diperoleh volume air sebesar 408.852 m³ pada perhitungan pertama dan 436.104 m³ pada perhitungan kedua. Perhitungan volume air berdasarkan perubahan debit terhadap waktu dapat membantu mengetahui kebutuhan kapasitas tampungan kolam retensi. Hasil tersebut dapat digunakan sebagai bahan pertimbangan dalam perencanaan dan evaluasi sistem pengendalian banjir.
