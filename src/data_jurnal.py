"""
data_jurnal.py  -  Data dan hitungan dasar dari jurnal (dipakai ketiga metode)

Jurnal: Rochdian dkk. (2026), Perencanaan Penambahan Kolam Retensi ... Kabupaten Serang.
File ini hanya berisi data, hujan rencana (Gumbel), ukuran kolam (Metode Rasional),
dan fungsi debit keluar. Metode numerik ada di file metode1/2/3.
Butuh: numpy.  Jalankan sendiri untuk melihat data:  python data_jurnal.py
"""
import os
import numpy as np

# ---------- DATA JURNAL ----------
HUJAN_MAKS = [100, 135, 48, 105, 67, 52, 55, 77, 57, 65, 81.5, 91, 90, 87, 136, 112]  # mm, 2006-2021 (Tabel 1)
LUAS_LAHAN_HA = [   # Tabel 5, 55 titik lahan (ha)
    23.85, 16.78, 26.83, 11.91, 25.31, 2.38, 3.58, 2.43, 3.23, 12.46, 13.34, 11.81,
    10.75, 1.67, 6.52, 22.85, 8.22, 8.88, 27.13, 15.3, 15.74, 21.83, 6.52, 1.64, 2.08,
    1.02, 4.06, 5.04, 0.3, 0.66, 2.24, 0.98, 3.61, 1.87, 0.83, 1.88, 1.22, 1.47, 0.99,
    1.64, 2.91, 1.94, 2.38, 1.01, 2.31, 0.93, 0.45, 1.34, 0.55, 0.4, 0.42, 0.43, 0.64,
    0.5, 0.6
]
T_RENCANA = 25                         # tahun
YN, SN = 0.5157, 1.0316                # Gumbel n = 16 (dilengkapi tim, cocok dengan jurnal)
PCH = [0.40, 0.32, 0.16, 0.08, 0.04]   # pola hujan 5 jam (SNI 03-3424-1994)
C = 0.75                               # koefisien limpasan
FAKTOR_AMAN = 0.30                     # volume + 30 persen
H_KOLAM = 3.0                          # kedalaman kolam (m)

# ---------- ASUMSI TIM (jurnal tidak menghitung bangunan keluar) ----------
G = 9.81
CD, A_ORIFIS = 0.6, 4.0                # lubang keluar 2 x 2 m
CW, L_PELIMPAH, H_MERCU = 1.7, 10.0, 2.7   # pelimpah darurat
H_AWAL = 0.1                           # muka air awal (m)
T_AKHIR_JAM = 24                       # lama simulasi (jam)

# ---------- HITUNGAN ----------
A_DAS_HA = round(sum(LUAS_LAHAN_HA), 2)
A_DAS = A_DAS_HA * 1e4                 # m2
DUR_HUJAN = len(PCH) * 3600.0          # detik

_x = np.array(HUJAN_MAKS)
XA = _x.mean()
S = np.sqrt(np.sum((_x - XA) ** 2) / (len(_x) - 1))
YT = -np.log(-np.log(1 - 1 / T_RENCANA))
K = (YT - YN) / SN
P = round(XA + K * S, 2)               # hujan rencana (mm)

D_JAM = np.array([kt * P for kt in PCH])         # hujan tiap jam (mm)
V_JAM = C * D_JAM / 1000 * A_DAS                 # volume limpasan tiap jam (m3)
Q_JAM = V_JAM / 3600                             # debit rata-rata tiap jam (m3/s)
T_MID = (np.arange(len(PCH)) + 0.5) * 3600.0     # debit diletakkan di tengah jam (detik)
V_TOTAL = float(V_JAM.sum())                     # volume banjir masuk, acuan jurnal (m3)

V_DESAIN = max(C * (kt * P / t) / 1000 * A_DAS * t * (1 + FAKTOR_AMAN) for t, kt in enumerate(PCH, 1))
A_KOLAM = V_DESAIN / H_KOLAM                     # luas kolam (m2)

DIR_HASIL = "hasil"
os.makedirs(DIR_HASIL, exist_ok=True)


def q_keluar(h):
    """Debit keluar (m3/s) = lubang keluar + pelimpah darurat."""
    h = max(h, 0.0)
    return CD * A_ORIFIS * np.sqrt(2 * G * h) + CW * L_PELIMPAH * max(h - H_MERCU, 0.0) ** 1.5


if __name__ == "__main__":
    print(f"n = {len(_x)} | Xa = {XA:.2f} mm | S = {S:.2f} mm | Yt = {YT:.4f} | K = {K:.4f}")
    print(f"Hujan rencana {T_RENCANA} tahun : {P:.2f} mm")
    print(f"Luas DAS : {A_DAS_HA:.2f} ha | C = {C}")
    print(f"Volume desain (V+30%) : {V_DESAIN:,.0f} m3 | Luas kolam : {A_KOLAM:,.0f} m2 ({A_KOLAM / 1e4:.2f} ha)")
    print("Debit per jam (m3/s):", np.round(Q_JAM, 2), "| Volume total:", f"{V_TOTAL:,.0f} m3")
