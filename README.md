# Tim-4-Metode-Numerik-Simulasi-Pengendalian-Banjir-Pada-Kolam-Retensi-Embung-
Simulasi pengendalian banjir pada kolam retensi/embung menggunakan metode numerik untuk menganalisis debit masuk, debit keluar,volume tampungan, dan perubahan tinggi muka air terhadap waktu. Tujuan nya untuk mengevaluasi efektivitas kolam retensi dalam mereduksi debit puncak banjir melalui interpolasi,integrasi numerik dan persamaan diferensial.
## Anggota Kelompok 4

## 2. TEAM

| No | Nama Lengkap | NIM | GitHub | Tugas / Bagian |
|---|---|---|---|---|
| 1 | FAUZAN ZEN | 20250204082 | [@Fauzanzen216-boop](https://github.com/Fauzanzen216-boop) | Tugas/Bagian Anggota 1 |
| 2 | AYLA SYIFA NUR ARSYA | 20250204083 | [@syifaayla2167-ach](https://github.com/syifaayla2167-ach) | Tugas/Bagian Anggota 2 |
| 3 | DIMAS SENO PRIYANTO | 20250204103 | [@dimasggwp99](https://github.com/dimasggwp99) | Tugas/Bagian Anggota 3 |
| 4 | AZKHA PUTRA ARDIANSYAH | 20250204135 | [@azkhaputraa](https://github.com/azkhaputraa) | Tugas/Bagian Anggota 4 |

## 3. PROJECT PROGRESS

| Week | Deskripsi Pekerjaan | PIC | Status |
|---|---|---|---|
| Week 8 | tentukan atau bangun data debit masuk terhadap waktu (hidrograf banjir) untuk satu kejadian hujan |FAUZAN ZEN  | In Progress |
| Week 9 | Tentukan karakteristik kolam (hubungan luas/tampungan terhadap tinggi muka air, dan persamaan debit keluar) | AYLA SYIFA NUR ARSYA | In Progress  |
| Week 10 | Bangun model neraca air kolam dan selesaikan secara numerik untuk memperoleh tinggi muka air dan debit keluar terhadap waktu. |DIMAS SENO PRIYANTO  |In Progress  |
| Week 11 | Evaluasi seberapa besar kolam tersebut mereduksi debit puncak banjir. | AZKHA PUTRA ARDIANSYAH | In Progress |
## 4.LATAR MASALAH
Kolam retensi atau embung digunakan untuk menampung sementara debit banjir dari suatu kawasan sehingga
debit yang dialirkan ke hilir berkurang. Hubungan antara debit masuk, debit keluar, dan volume tampungan
berubah terhadap waktu.
## 5.METODE YANG DIGUNAKAN
Interpolasi data hidrograf, integrasi numerik (volume), persamaan diferensial biasa (neraca tampungan terhadap
waktu).
## 6. Asumsi dan data
| Data | Nilai | Sumber |
|---|---|---|
| Luas daerah tangkapan | 347,66 ha | Jurnal, Tabel 5 |
| Koefisien limpasan | 0,75 | Jurnal |
| Hujan rencana 25 tahun | 156,80 mm | Jurnal, Tabel 3 |
| Pola hujan 5 jam | 0,40; 0,32; 0,16; 0,08; 0,04 | Jurnal (SNI 03-3424-1994) |
| Luas dan kedalaman kolam | 7,09 ha; 3 m | Jurnal |

Asumsi lain: debit tiap jam diletakkan di akhir jam (nol pada jam 0 dan 6), kolam berdinding tegak dan awalnya kosong, dua kolam digabung, tanpa penguapan dan resapan
| Jam | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Q masuk (m³/s) | 0 | 45,43 | 36,34 | 18,17 | 9,09 | 4,54 | 0 |

## 7.CARA MENJALANKAN CODE
Jalankan dari folder utama, berurutan:
bash
pip install -r requirements.txt
python src/hidrograf.py
python src/interpolasi.py
python src/neraca_air_rk4.py
python src/integrasi.py
python src/neraca_pdb.py
python src/validasi.py
python src/gambar_embung.py
## 8.RINGKASAN HASIL
Debit puncak turun dari *45,43* menjadi *18,20 m³/s* (reduksi *59,9%). Tinggi air maksimum **2,75 m* (batas 3 m). Puncak bergeser dari jam ke-1 ke jam ke-3.

### Perbandingan 3 metode
*Interpolasi*

| Teknik | Galat volume | RMSE leave-one-out (m³/s) |
|---|---|---|
| Linear | 0,00% | 12,57 |
| Lagrange | 6,68% | 2,11 |
| Spline kubik | 4,69% | 8,12 |

Linear dipakai karena menjaga volume.

*Integrasi: volume keluar 0–6 jam, n = 48*

| Teknik | Volume (m³) | Galat |
|---|---|---|
| Trapesium | 308.717 | 0,0204% |
| Simpson 1/3 | 308.779 | 0,00008% |
| Simpson 3/8 | 308.778 | 0,0005% |

*PDB*

| Teknik | h maks, Δt = 3600 s | h maks, Δt = 60 s | Galat h, Δt = 60 s |
|---|---|---|---|
| Euler | 3,31 m | 2,750 m | 1,1e-2 m |
| Heun | 2,89 m | 2,745 m | 1,0e-4 m |
| RK4 | 2,78 m | 2,745 m | 3,6e-6 m |

### Kurva dan debit
![Hidrograf](figures/hidrograf.png)
![Debit masuk dan keluar](figures/debit.png)
![Tinggi muka air](figures/tinggi_muka_air.png)

### Validasi
| Pemeriksaan | Galat |
|---|---|
| RK4 vs SciPy solve_ivp | 3,6e-6 m |
| RK4 vs solusi analitik (resesi) | 1,6e-9 m |
| Interpolasi vs SciPy | < 1e-13 m³/s |
| Neraca massa | < 0,001% |
## 9.DOCUMENTATION

## 10.KNOWN ISSUES
## 11. Model matematis
- Hidrograf: Q_t = C (k_t P) A_d / Δt_h
- Tampungan: S(h) = A_k h
- Debit keluar: Q_out = C_d a √(2 g h)
- Neraca air: A_k dh/dt = Q_in(t) − Q_out(h), h(0) = 0
- Reduksi: R = (1 − Q_out,maks / Q_in,maks) × 100%

## 12. Metode numerik
| Metode | Teknik | Alasan |
|---|---|---|
| Interpolasi | Linear, Lagrange, spline kubik | Debit dibutuhkan di antara data per jam |
| Integrasi numerik | Trapesium, Simpson 1/3, Simpson 3/8 | Menghitung volume air |
| PDB | Euler, Heun, RK4 | Tampungan berubah terhadap waktu |

## 13. Struktur repository dan alur program
text
README.md
requirements.txt
data/     hidrograf.csv, parameter.md
src/      kode program
figures/  keluaran (grafik dan tabel)

mermaid
flowchart TD
  A[Data jurnal] --> B[hidrograf.py]
  B --> C[interpolasi.py]
  C --> D[neraca_air_rk4.py]
  C --> E[integrasi.py]
  C --> F[neraca_pdb.py]
  D --> G[validasi.py]
  D --> H[Reduksi debit puncak]


| Berkas di figures/ | Isi |
|---|---|
| hidrograf.png | Hidrograf masuk |
| interpolasi.png, interpolasi.csv | Perbandingan interpolasi |
| debit.png, tinggi_muka_air.png | Hasil simulasi |
| integrasi.png, integrasi.md | Volume air |
| pdb_debit.png, pdb_tinggi.png, pdb_tampungan.png, pdb_perbandingan.csv | Perbandingan PDB |
| tabel_simulasi.csv, ringkasan_neraca.txt, validasi.txt | Tabel dan validasi |
| gambar_embung.png | Skema embung |

![Embung](figures/gambar_embung.png)
## 14. Daftar simbol
| Simbol | Arti | Nilai / satuan |
|---|---|---|
| C | Koefisien limpasan | 0,75 |
| A_d | Luas daerah tangkapan | 3.476.600 m² |
| P | Hujan rencana | 156,80 mm |
| k_t | Fraksi hujan jam ke-t | tanpa satuan |
| Δt_h | Durasi satu blok hujan | 3600 s |
| Q_t, Q_in | Debit masuk | m³/s |
| Q_out | Debit keluar | m³/s |
| A_k | Luas kolam | 70.900 m² |
| h | Tinggi muka air | m |
| S | Volume tampungan | m³ |
| C_d | Koefisien debit orifice | 0,62 |
| a | Luas bukaan outlet | 4 m² |
| g | Gravitasi | 9,81 m/s² |
| t | Waktu | s atau jam |
| Δt | Langkah waktu numerik | s |
| n, h_i | Jumlah dan lebar segmen integrasi | h_i = (b − a)/n |
| R | Reduksi debit puncak | % 
## 15. REFRENSI
Rochdian, Y.P., Arif, C., & Purwanto, M.Y.J. (2026). Perencanaan Penambahan Kolam Retensi Untuk Pencegahan Banjir di Kawasan Pemerintahan Kabupaten Serang. Jurnal Sosial dan Teknologi (SOSTECH), 6(2), 520-533.
SNI 03-3424-1994, Tata Cara Perencanaan Drainase Permukaan Jalan.
SNI 8456:2017, Tata Cara Perencanaan Teknis Kolam Retensi.
Chapra, S.C. Applied Numerical Methods with MATLAB, 4th ed. (ODE, integrasi, interpolasi, akar persamaan).

