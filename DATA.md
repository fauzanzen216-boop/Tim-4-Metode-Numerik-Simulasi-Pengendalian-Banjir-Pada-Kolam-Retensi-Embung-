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
