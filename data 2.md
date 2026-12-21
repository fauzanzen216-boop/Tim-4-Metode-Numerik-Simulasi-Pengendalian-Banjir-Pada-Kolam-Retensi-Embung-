# TAHAP KELIMA: PERHITUNGAN VOLUME KOLAM RETENSI MENGGUNAKAN METODE INTEGRASI NUMERIK

## 1. Deskripsi

Tahap kelima merupakan proses menghitung volume air limpasan yang masuk ke kolam retensi menggunakan metode integrasi numerik. Integrasi numerik digunakan untuk menentukan volume total air berdasarkan perubahan debit terhadap waktu.

Menurut jurnal *Perencanaan Penambahan Kolam Retensi untuk Pencegahan Banjir di Kawasan Pemerintahan Kabupaten Serang*, perhitungan volume limpasan dipengaruhi oleh koefisien limpasan, intensitas hujan, luas Catchment Area, dan durasi hujan.

Pada tahap ini, perhitungan volume air dilakukan menggunakan dua metode integrasi numerik, yaitu Metode Trapesium dan Metode Simpson 1/3. Kedua metode digunakan untuk memperkirakan luas daerah di bawah kurva debit terhadap waktu sehingga diperoleh volume total air yang masuk ke kolam retensi.

## 2. Data Perencanaan

Data debit masuk yang digunakan dalam simulasi kolam retensi adalah sebagai berikut:

| Parameter | Nilai | Satuan |
|---|---:|---|
| Catchment Area | 347,66 | Ha |
| Luas Catchment Area | 3.476.600 | m² |
| Koefisien limpasan (C) | 0,75 | - |
| Periode ulang hujan | 25 | Tahun |
| Durasi simulasi | 6 | Jam |
| Interval waktu | 1 | Jam |

Data debit masuk berdasarkan simulasi:

| Waktu (jam) | Debit Masuk (m³/s) |
|---:|---:|
| 0 | 0 |
| 1 | 45,43 |
| 2 | 36,34 |
| 3 | 18,17 |
| 4 | 9,09 |
| 5 | 4,54 |
| 6 | 0 |

*Catatan: Data debit masuk merupakan data hidrograf pada laporan tugas besar Kelompok 4, sedangkan luas Catchment Area dan koefisien limpasan mengacu pada jurnal SOSTECH.*

## 3. Rumus Perhitungan

### A. Integral Volume Air

Volume air diperoleh dari integrasi debit terhadap waktu.

**V = ∫ Q(t) dt**

Keterangan:

- V = Volume air (m³).
- Q(t) = Debit air terhadap waktu (m³/s).
- t = Waktu (detik).

### B. Metode Trapesium

Metode Trapesium digunakan untuk menghitung luas pendekatan di bawah kurva debit terhadap waktu.

**V = Δt/2 × [Q₀ + 2(Q₁ + Q₂ + ... + Qₙ₋₁) + Qₙ]**

### C. Metode Simpson 1/3

Metode Simpson 1/3 digunakan untuk menghitung luas di bawah kurva dengan pendekatan polinomial.

**V = Δt/3 × [Q₀ + Qₙ + 4(Q₁ + Q₃ + ...) + 2(Q₂ + Q₄ + ...)]**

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

### A. Perhitungan Metode Trapesium

Rumus:

V = Δt/2 × [Q₀ + 2(Q₁ + Q₂ + Q₃ + Q₄ + Q₅) + Q₆]

Memasukkan nilai debit:

V = 3.600/2 × [0 + 2(45,43 + 36,34 + 18,17 + 9,09 + 4,54) + 0]

V = 1.800 × [2(113,57)]

V = 1.800 × 227,14

**V = 408.852 m³**

### B. Perhitungan Metode Simpson 1/3

Rumus:

V = Δt/3 × [Q₀ + Q₆ + 4(Q₁ + Q₃ + Q₅) + 2(Q₂ + Q₄)]

Memasukkan nilai debit:

V = 3.600/3 × [0 + 0 + 4(45,43 + 18,17 + 4,54) + 2(36,34 + 9,09)]

V = 1.200 × [4(68,14) + 2(45,43)]

V = 1.200 × [272,56 + 90,86]

V = 1.200 × 363,42

**V = 436.104 m³**

## 5. Hasil Perhitungan

Berdasarkan hasil perhitungan menggunakan metode integrasi numerik, diperoleh hasil sebagai berikut:

| Metode Integrasi | Volume Air (m³) |
|---|---:|
| Metode Trapesium | 408.852 |
| Metode Simpson 1/3 | 436.104 |

## 6. Perbandingan Hasil

Selisih hasil kedua metode dihitung dengan rumus:

**Selisih = |V Simpson - V Trapesium|**

Selisih = |436.104 - 408.852|

**Selisih = 27.252 m³**

Persentase perbedaan:

**Persentase = (27.252 / 408.852) × 100%**

**Persentase = 6,67%**

## 7. Analisis

Berdasarkan hasil perhitungan, metode integrasi numerik dapat digunakan untuk menentukan volume total air yang masuk ke kolam retensi berdasarkan perubahan debit terhadap waktu.

Metode Trapesium menghasilkan volume air sebesar 408.852 m³, sedangkan Metode Simpson 1/3 menghasilkan volume sebesar 436.104 m³. Perbedaan hasil kedua metode terjadi karena masing-masing metode menggunakan pendekatan matematis yang berbeda dalam menghitung luas di bawah kurva debit.

Hasil integrasi menunjukkan bahwa debit air yang masuk ke kolam retensi berubah sesuai waktu. Pada awal simulasi debit meningkat hingga mencapai debit maksimum sebesar 45,43 m³/s pada jam pertama, kemudian mengalami penurunan hingga mencapai 0 m³/s pada jam keenam.

Dengan demikian, metode integrasi numerik dapat membantu memperkirakan total volume limpasan yang harus ditampung oleh kolam retensi.

## 8. Kesimpulan

Berdasarkan perhitungan menggunakan metode integrasi numerik, diperoleh volume total air masuk sebesar 408.852 m³ menggunakan Metode Trapesium dan 436.104 m³ menggunakan Metode Simpson 1/3.

Kedua metode dapat digunakan untuk memperkirakan volume limpasan berdasarkan data debit terhadap waktu. Hasil perhitungan ini dapat dijadikan dasar untuk mengevaluasi kapasitas tampungan kolam retensi dalam upaya mengurangi risiko banjir.
