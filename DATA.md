# **Simulasi Pengendalian Banjir pada Kolam Retensi/Embung**

## Project Information
* **Project Title:** - Simulasi Pengendalian Banjir pada Kolam Retensi/Embung.
* **Course:**        -  Metode Numerik, Universitas Esa Unggul, Semester Ganjil 2026/2027.
* **Group Number:**  - 4.

Project Description: Simulasi numerik kolam retensi untuk satu kejadian hujan 25 tahunan. Program menghitung hujan rencana, volume limpasan, ukuran kolam, lalu menelusuri tinggi muka air dan debit keluar terhadap waktu untuk mengetahui berapa persen debit puncak banjir berkurang. Data dan angka acuan diambil dari jurnal kasus Kawasan Pemerintahan Kabupaten Serang.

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
