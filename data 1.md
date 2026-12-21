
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

**B = b + 2 × m × h**

### B. Luas Penampang Trapesium

**Luas = ½ × (a + b) × t**

### C. Volume Tampungan

**V = A × L**

Sehingga:

**V = L × (b·h + m·h²)**

### D. Kapasitas Maksimum Kolam

**V<sub>maks</sub> = L × (b·H + m·H²)**

## 5. Contoh Perhitungan Manual

Diketahui:

- L = 100 m
- b = 30 m
- m = 1,5
- h = 1,5 m

**Langkah 1. Menghitung lebar permukaan air**

B = 30 + 2 × 1,5 × 1,5

**B = 34,5 m**

**Langkah 2. Menghitung luas penampang**

**A = (30 + 34,5) / 2 × 1,5 = 48,375 m²**

**A = 48,375 m²**

**Langkah 3. Menghitung volume tampungan**

# **Simulasi Pengendalian Banjir pada Kolam Retensi/Embung**

## Project Information
* **Project Title:** - Simulasi Pengendalian Banjir pada Kolam Retensi/Embung.
* **Course:**        -  Metode Numerik, Universitas Esa Unggul, Semester Ganjil 2026/2027.
* **Group Number:**  - 4.

Project Description: Simulasi numerik kolam retensi untuk satu kejadian hujan 25 tahunan. Program menghitung hujan rencana, volume limpasan, ukuran kolam, lalu menelusuri tinggi muka air dan debit keluar terhadap waktu untuk mengetahui berapa persen debit puncak banjir berkurang. Data dan angka acuan diambil dari jurnal kasus Kawasan Pemerintahan Kabupaten Serang.
<p align="center"><b>METODE PENELITIAN</b></p>

<p align="justify">
&emsp;&emsp;&emsp;&emsp;Lokasi Penelitian ini berada di wilayah Kawasan Puspemkab Kabupaten Serang Kecamatan Ciruas dan Kragilan Tahun <b>2025.</b> Pada Kajian ini, data yang dibutuhkan adalah data curah hujan (mm) dan luasan area dilokasi Kawasan Puspemkab Serang. Menurut Chow, Maidment, dan Mays (1988), curah hujan merupakan parameter utama dalam analisis hidrologi yang berpengaruh langsung terhadap pembentukan aliran permukaan, debit banjir, dan ketersediaan sumber daya air. Besarnya curah hujan dipengaruhi oleh intensitas, durasi, frekuensi, dan distribusi spasial hujan. Data curah hujan di ambil dari data curah hujan stasiun curah hujan terdekat, yang dimiliki BMKG dan dilakukan beberapa tahap perhitungan.
</p>

<p align="left"><b>Tahap pertama :</b></p>

<p align="justify">
&emsp;&emsp;&emsp;&emsp;Mengumpulkan data curah hujan di Stasiun Pipitan. Dan menghitung parameter statistik. Dasar, yaitu rata – rata dan standar deviasi, dari data curah hujan maksimum tahunan, parameter ini digunakan untuk mengetahui nilai pusat data serta tingkat penyebaran data curah hujan terhadap nilai rata – ratanya.
</p>

<p align="left">Rata – rata curah hujan maksimum tahunan dihitung menggunakan persamaan :</p>

<p align="center">
X = ΣX<sub>i</sub> / n &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; (1)
</p>

<p align="left">
Dimana :<br>
X &emsp;&emsp;&emsp;&emsp;= Rata – Rata Curah hujan maksimum tahunan (mm)<br>
X<sub>i</sub> &emsp;&emsp;&emsp;= Curah hujan Maksimum tahuna ke-I (mm)<br>
n &emsp;&emsp;&emsp;&emsp;= Jumlah Tahun data pengamatan
</p>

<br>

<p align="left">selanjutnya, standar deviasi dihitung menggunakan persamaan :</p>

<table align="center">
<tr>
<td>S =</td>
<td>√</td>
<td align="center"><u>Σ(X<sub>i</sub> − X)<sup>2</sup></u><br>n − 1</td>
<td>&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;(2)</td>
</tr>
</table>

<p align="justify">
&emsp;&emsp;&emsp;&emsp;Dimana S adalah standar Deviasi (mm) (X<sub>i</sub>-X) adalah selisih antara setiap data curah hujan maksimum tahunan dengan nilai rata- rata , dan n adalah jumlah data. Standar deviasi menunjukan tingkat variasi atau penyebaran data terhadap nilai rata – rata.
</p>

<p align="left"><b>Tahap kedua :</b></p>

<p align="justify">
&emsp;&emsp;Mengitung besaran curah hujan kejadian ekstrim, menggunakan Metode Gumbel Type I. Chow, Maidment, dan Mays (1988) menyatakan bahwa metode Gumbel Tipe I banyak digunakan dalam analisis frekuensi hidrologi karena kesederhanaannya dan kemampuannya dalam memperkirakan besaran hujan rencana berdasarkan periode ulang tertentu. Metode ini sangat sesuai diterapkan pada data hujan maksimum tahunan dengan jumlah data yang terbatas namun konsisten.Metode Gumbel adalah metode analisis frekuensi untuk memperkirakan besarnya suatu kejadian ekstrem berdasarkan data historis. dengan rumus sebagai berikut :
</p>

<p align="center">
Y<sub>T</sub> = −ln [ −ln ( 1 − 1/T ) ] &emsp;&emsp;&emsp; (3)
</p>

<p align="left">
Dimana :<br>
Yt &emsp;&emsp;&emsp;&emsp;= Kejadian ekstrem (mm);<br>
ln &emsp;&emsp;&emsp;&emsp;&nbsp;= Logaritma natural<br>
T &emsp;&emsp;&emsp;&emsp;&nbsp;= Periode ulang (tahun)
</p>
  
  Perencanaan Penambahan Kolam Retensi Untuk Pencegahan Banjir di Kawasan Pemerintahan Kabupaten Serang


**Tahap ketiga :**

Menghitung hujan rencana. Menurut Chow, Maidment, dan Mays (1988), curah hujan
rencana merupakan nilai hujan yang ditetapkan berdasarkan probabilitas kejadian hujan
ekstrem dengan periode ulang tertentu, yang digunakan untuk menjamin tingkat keamanan dan
keandalan suatu perencanaan hidrologi. Nilai ini mencerminkan peluang terjadinya hujan
ekstrem dalam kurun waktu tertentu. Hujan rencana adalah besarnya curah hujan maksimum
yang diperkiran akan terjadi pada suatu periode ulang tertentu (tahun), yang digunakan dasar
perencanaan bangunan dan sistem drainase. Untuk rumus Hujan Rencana Berikut :

𝑋𝑇 = X + 𝐾 x 𝑆 ……,,……………………………………………………...………. (4)

Dimana :

Xt = Hujan rencana (mm)

X = Rata – rata data hujan maksimum tahunan

S = Simpangan baku (standar deviasi)

K = Faktor frekunsi gumbel

T = Periode ulang (tahun)

**Tahap keempat :**

Menghitung curah hujan menggunakan Pola Curah Hujan (PCH) sesuai dengan SNI
Nomor 03-3424-1994. Metode ini mengubah curah hujan harian kedalam jam. Kejadian hujan
yang terjadi di lapangan diasumsikan terjadi banjir selama 5 jam. Untuk menghitung intensitas
hujan, PCH (Pola Curah Hujan) yang digunakan adalah PCH (Pola Curah Hujan) SNI Nomor
03-3424-1994 Tentang pola hujan selama 5 jam, dengan data sebagai berikut:

a. 1 jam = 0,4

b. 2 jam = 0,32

c. 3 jam = 0,16

d. 4 jam = 0,08

e. 5 Jam = 0,04.

Menghitung intensitas curah hujan menggunakan Metode intensitas curah hujan dengan PCH
SNI, dengan rumus sebagai berikut:

𝐾𝑡⁡
×𝑃
𝐼𝑡 =
𝑡 …..…………………………………………...…………………..……...… (5)
Dimana :

I = Intensitas hujan (mm/Jam)

Kt = Koefisien PCH jam ke-t

P = Hujan rencana 24 jam(mm)

t = Durasi hujan (jam)

### Tahap kelima:

Menghitung Catchment Area (CA). Menurut Suripin (2004), dalam konteks drainase perkotaan, Catchment Area merupakan wilayah yang memberikan kontribusi limpasan air hujan dan menjadi dasar dalam perhitungan debit banjir rencana. Penentuan luas Catchment Area sangat penting dalam perencanaan sistem drainase, kolam retensi, dan bangunan pengendali banjir lainnya.

Pada penelitian ini, luas Catchment Area diperoleh dari hasil pengukuran wilayah kawasan pemerintahan Kabupaten Serang dengan total luas sebesar 347,66 Ha atau 3.476.600 m². Untuk menghitung volume air limpasan yang masuk ke kolam retensi digunakan Metode Rasional, dengan rumus sebagai berikut:

**V = C × I × A × t** .................................................... (6)

Dimana:

V = Volume air (m³)

C = Koefisien limpasan (menggunakan 0,75 untuk kawasan perkantoran)

I = Intensitas hujan (m/jam)

A = Luas Catchment Area (m²)

t = Durasi hujan (jam)

Untuk mempertimbangkan faktor keamanan dalam perencanaan kolam retensi, volume air hasil perhitungan ditambahkan sebesar 30%. Penambahan faktor keamanan ini bertujuan untuk mengantisipasi ketidakpastian hidrologi dan peningkatan volume limpasan air hujan.

Rumus perhitungan volume air setelah penambahan faktor keamanan adalah:

**V total = V × 1,30** ................................................ (7)

Selanjutnya, untuk menentukan luas kolam retensi digunakan kedalaman kolam sebesar 3 meter dengan rumus:

**Luas Kolam = V total / Kedalaman Kolam** ............ (8)

Perhitungan dilakukan berdasarkan intensitas hujan periode ulang 25 tahun dengan durasi hujan selama 1 sampai 5 jam. Hasil perhitungan volume air dan luas kolam retensi digunakan sebagai dasar dalam menentukan kapasitas tampungan kolam untuk mengurangi risiko banjir di kawasan penelitian.

### Tabel 1. Curah Hujan Maximal PCH Pipitan

| No. | Tahunan | Hujan Maximal (mm) | No. | Tahunan | Hujan Maximal (mm) |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | 2006 | 100 | 9 | 2014 | 57 |
| 2 | 2007 | 135 | 10 | 2015 | 65 |
| 3 | 2008 | 48 | 11 | 2016 | 81.5 |
| 4 | 2009 | 105 | 12 | 2017 | 91 |
| 5 | 2010 | 67 | 13 | 2018 | 90 |
| 6 | 2011 | 52 | 14 | 2019 | 87 |
| 7 | 2012 | 55 | 15 | 2020 | 136 |
| 8 | 2013 | 77 | 16 | 2021 | 112 |

**Sumber:** Pos Curah Hujan BBWS C3, 2022.

### Tabel 2. Rata-Rata Curah Hujan

| TAHUN (n) | CURAH HUJAN MAXIMAL (mm) | Xi (mm) | Xa (rata-rata) | Xi-Xa (mm) | (Xi-Xa)² (mm) |
|:---:|---:|---:|---:|---:|---:|
| 2020 | 136,00 | 136,00 | 84,91 | 51,09 | 2610,57 |
| 2007 | 135,00 | 135,00 | 84,91 | 50,09 | 2509,38 |
| 2021 | 112,00 | 112,00 | 84,91 | 27,09 | 734,07 |
| 2009 | 105,00 | 105,00 | 84,91 | 20,09 | 403,76 |
| 2006 | 100,00 | 100,00 | 84,91 | 15,09 | 227,82 |
| 2017 | 91,00 | 91,00 | 84,91 | 6,09 | 37,13 |
| 2018 | 90,00 | 90,00 | 84,91 | 5,09 | 25,95 |
| 2019 | 87,00 | 87,00 | 84,91 | 2,09 | 4,38 |
| 2016 | 81,50 | 81,50 | 84,91 | -3,41 | 11,60 |
| 2013 | 77,00 | 77,00 | 84,91 | -7,91 | 62,51 |
| 2010 | 67,00 | 67,00 | 84,91 | -17,91 | 320,63 |
| 2015 | 65,00 | 65,00 | 84,91 | -19,91 | 396,26 |
| 2014 | 57,00 | 57,00 | 84,91 | -27,91 | 778,76 |
| 2012 | 55,00 | 55,00 | 84,91 | -29,91 | 894,38 |
| 2011 | 52,00 | 52,00 | 84,91 | -32,91 | 1082,82 |
| 2008 | 48,00 | 48,00 | 84,91 | -36,91 | 1362,07 |
| **Jumlah** | | **1.358,50** | | | **11.462,11** |

| Keterangan | Nilai |
|:---------------------|-------------------------:|
| Xa Rata Rata         |        84,91             |
| Standar Deviasi | 27,64 |

**Tabel 3. Periode Ulang Metode Gumbel**

| No. | Periode Ulang (tahun) | Yt (mm) | Xt (mm) |
| :-: | --: | --: | --: |
| 1 | 2 | 0,3665 | 80,9100 |
| 2 | 5 | 1,4999 | 111,2800 |
| 3 | 10 | 2,2504 | 131,3900 |
| 4 | 25 | 3,1985 | 156,8000 |
| 5 | 50 | 3,9019 | 175,6500 |
| 6 | 100 | 4,6001 | 194,3500 |
| 7 | 200 | 5,2958 | 213,0000 |
| 8 | 1000 | 6,9073 | 256,1800 |

### Tabel 4. Intensitas Hujan 1-5 Jam

| No. | Periode Ulang (tahun) | Hujan Rencana Analisa Frekuensi (mm) | Intensitas 1 Jam (mm/Jam) | Intensitas 2 Jam (mm/Jam) | Intensitas 3 Jam (mm/Jam) | Intensitas 4 Jam (mm/Jam) | Intensitas 5 Jam (mm/Jam) |
| :-: | :-: | --: | --: | --: | --: | --: | --: |
| 1 | 2 | 80,91 | 32,36 | 12,95 | 4,32 | 1,62 | 0,65 |
| 2 | 5 | 111,28 | 44,51 | 17,80 | 5,93 | 2,23 | 0,89 |
| 3 | 10 | 131,39 | 52,56 | 21,02 | 7,01 | 2,63 | 1,05 |
| 4 | 25 | 156,80 | 62,72 | 25,09 | 8,36 | 3,14 | 1,25 |
| 5 | 50 | 175,65 | 70,26 | 28,10 | 9,37 | 3,51 | 1,41 |
| 6 | 100 | 194,35 | 77,74 | 31,10 | 10,37 | 3,89 | 1,55 |
| 7 | 200 | 213,00 | 85,20 | 34,08 | 11,36 | 4,26 | 1,71 |
| 8 | 1000 | 256,18 | 102,47 | 40,99 | 13,66 | 5,12 | 2,05 |

## Tabel 5. Catchment Area

| No. | Titik Lahan | Luasan (Ha) | No. | Titik Lahan | Luasan (Ha) |
|:---:|:---:|---:|:---:|:---|---:|
| 1 | A | 23,85 | 29 | H3 | 0,30 |
| 2 | B | 16,78 | 30 | H | 0,66 |
| 3 | TC | 26,83 | 31 | LP | 2,24 |
| 4 | D | 11,91 | 32 | D1 | 0,98 |
| 5 | E | 25,31 | 33 | B | 3,61 |
| 6 | F | 2,38 | 34 | A3 | 1,87 |
| 7 | G | 3,58 | 35 | D2 | 0,83 |
| 8 | H | 2,43 | 36 | B4 | 1,88 |
| 9 | I | 3,23 | 37 | C2 | 1,22 |
| 10 | J | 12,46 | 38 | C1 | 1,47 |
| 11 | K | 13,34 | 39 | A4 | 0,99 |
| 12 | L | 11,81 | 40 | A1 | 1,64 |
| 13 | M | 10,75 | 41 | B3 | 2,91 |
| 14 | N | 1,67 | 42 | B2 | 1,94 |
| 15 | O | 6,52 | 43 | A2 | 2,38 |
| 16 | P | 22,85 | 44 | AB1 | 1,01 |
| 17 | Q | 8,22 | 45 | Polres Serang | 2,31 |
| 18 | Q | 8,88 | 46 | AA2 | 0,93 |
| 19 | R | 27,13 | 47 | E4 | 0,45 |
| 20 | R | 15,3 | 48 | AA3 | 1,34 |
| 21 | S | 15,74 | 49 | AB2 | 0,55 |
| 22 | T | 21,83 | 50 | E7 | 0,40 |
| 23 | Z | 6,52 | 51 | E6 | 0,42 |
| 24 | H | 1,64 | 52 | E5 | 0,43 |
| 25 | b1 | 2,08 | 53 | AB3 | 0,64 |
| 26 | aa1 | 1,02 | 54 | E8 | 0,50 |
| 27 | h2 | 4,06 | 55 | Polres Serang | 0,60 |
| 28 | H | 5,04 | | | |
| | **Jumlah** | **313,160** | | **Jumlah** | **34,50** |
| | | | | **Total** | **347,66** |

**Sumber:** Dinas Pekerjaan Umum dan Penataan Ruang 2025.

## Tabel 6. Perhitungan Luasan Kolam Retensi

| No. | C | I (m) | A (m²) | t (Jam) | V (m³) | V+30% (m³) | Kedalaman Kolam Retensi (m) | Luas (m²) | Luas (Ha) |
|:---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1. | 0,75 | 0,0627 | 3.476.600 | 1 | 163.539 | 212.601 | 3,0 | 70,867 | 7,09 |
| 2. | 0,75 | 0,0251 | 3.476.600 | 2 | 130.81 | 170.081 | 3,0 | 56,694 | 5,67 |
| 3. | 0,75 | 0,0084 | 3.476.600 | 3 | 85.040 | 85.040 | 3,0 | 28,347 | 2,83 |
| 4. | 0,75 | 0,0031 | 3.476.600 | 4 | 42.520 | 42.520 | 3,0 | 14,173 | 1,42 |
| 5. | 0,75 | 0,0013 | 3.476.600 | 5 | 21.260 | 21.260 | 3,0 | 7,087 | 0,71 |

**Tabel 7. Luas Rencana Kolam Retensi.**

| Durasi | Volume Limpasan + 30% (m³) | Luas Kolam (m²) | Luas (Ha) |
| :--- | :---: | :---: | :---: |
| 1 Jam | 212,601 | 70,867 | 7,09 |
| 2 Jam | 170,081 | 56,694 | 5,67 |
| 3 Jam | 85,040 | 28,347 | 2,83 |
| 4 Jam | 42,520 | 14,173 | 1,42 |
| 5 Jam | 21,260 | 7,087 | 0,71 |

**V = 4.837,5 m³**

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
