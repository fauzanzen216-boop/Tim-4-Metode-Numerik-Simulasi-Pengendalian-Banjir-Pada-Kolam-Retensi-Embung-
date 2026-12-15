
# SIMULASI KOLAM RETENSI BERBENTUK TRAPESIUM

## 1. Deskripsi
Simulasi ini digunakan untuk mengetahui hubungan antara volume air, tinggi muka air, dan kapasitas tampungan pada kolam retensi berbentuk trapesium.

Parameter kolam dapat disesuaikan untuk melihat perubahan volume tampungan berdasarkan dimensi kolam.

## 2. Bentuk Penampang Kolam

Kolam retensi menggunakan penampang berbentuk trapesium dengan keterangan:

- L = Panjang kolam
- b = Lebar dasar kolam
- m = Kemiringan sisi kolam
- h = Tinggi muka air
- H = Kedalaman total kolam

## 3. Data Perencanaan

| Parameter | Nilai | Satuan |
|---|---:|---|
| Panjang kolam (L) | 100 | m |
| Lebar dasar (b) | 30 | m |
| Kemiringan sisi (m) | 1,5 | H : V |
| Kedalaman kolam (H) | 3 | m |
| Tinggi awal air (h) | 1,5 | m |

*Catatan: Data dimensi di atas merupakan asumsi contoh simulasi dan bukan data hasil pengukuran lapangan.*

## 4. Rumus Perhitungan

### A. Lebar Permukaan Air

\[
B=b+2mh
\]

### B. Luas Penampang Trapesium

\[
A=\frac{(b+B)}{2}\times h
\]

### C. Volume Tampungan

\[
V=A\times L
\]

Sehingga:

\[
V=L\left(bh+mh^2\right)
\]

### D. Kapasitas Maksimum Kolam

\[
V_{maks}=L(bH+mH^2)
\]

## 5. Contoh Perhitungan Manual

Diketahui:

- L = 100 m
- b = 30 m
- m = 1,5
- h = 1,5 m

**Langkah 1. Menghitung lebar permukaan air**

\[
B=30+2(1,5)(1,5)
\]

\[
B=34,5\ m
\]

**Langkah 2. Menghitung luas penampang**

\[
A=\frac{30+34,5}{2}\times1,5
\]

\[
A=48,375\ m^2
\]

**Langkah 3. Menghitung volume tampungan**

\[
V=48,375\times100
\]

\[
\boxed{V=4.837,5\ m^3}
\]

## 6. Hasil Perhitungan

| Ketinggian Air (m) | Volume Tampungan (m³) |
|---:|---:|
| 0,5 | 1.537,5 |
| 1,0 | 3.150 |
| 1,5 | 4.837,5 |
| 2,0 | 6.600 |
| 2,5 | 8.437,5 |
| 3,0 | 10.350 |

## 7. Analisis

Berdasarkan hasil perhitungan, semakin tinggi muka air di dalam kolam retensi, semakin besar volume air yang tertampung.

Pada tinggi muka air 1,5 meter, volume tampungan mencapai 4.837,5 m³. Sementara itu, pada kedalaman maksimum 3 meter, kapasitas tampungan kolam mencapai 10.350 m³.

Dengan demikian, bentuk kolam trapesium dapat digunakan sebagai model sederhana untuk menganalisis kapasitas tampungan air.

## 8. Kesimpulan

Simulasi kolam retensi berbentuk trapesium menunjukkan bahwa perubahan tinggi muka air berpengaruh terhadap volume tampungan. Perhitungan menggunakan rumus luas penampang trapesium dan volume kolam dapat membantu dalam perencanaan kapasitas tampungan air.

---
**Catatan:** Simulasi ini merupakan model matematis sederhana. Untuk analisis banjir yang sebenarnya, diperlukan data debit masuk, debit keluar, dan kondisi hidrologi lokasi.
