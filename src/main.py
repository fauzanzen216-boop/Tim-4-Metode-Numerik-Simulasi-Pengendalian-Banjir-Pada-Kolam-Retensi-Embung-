"""
main.py  -  Menjalankan ketiga metode numerik sekaligus (Kelompok 4, Kolam Retensi)

  Metode 1  INTERPOLASI           -> metode1_interpolasi.py  (hidrograf masuk Qin(t))
  Metode 2  INTEGRASI NUMERIK     -> metode2_integrasi.py    (volume masuk/keluar, neraca)
  Metode 3  ODE                   -> metode3_ode.py          (tinggi air dan debit keluar)
  Data jurnal                     -> data_jurnal.py

Cara jalan (dari folder ini):   python main.py
Butuh: numpy, matplotlib (scipy hanya untuk spline, boleh tidak ada)
Keluaran: layar + folder hasil/ (metode1_interpolasi.png, metode2_integrasi.png,
          metode3_ode.png, metode3_ode.csv, ringkasan.txt)
"""

import numpy as np

import data_jurnal as dj
import metode1_interpolasi as m1
import metode2_integrasi as m2
import metode3_ode as m3


def bagian(judul):
    print("\n" + "=" * 64)
    print(judul)
    print("=" * 64)


def main():
    # ---------- DATA JURNAL ----------
    bagian("DATA DAN HITUNGAN JURNAL")
    print(f"Hujan rencana {dj.T_RENCANA} tahun : {dj.P:.2f} mm")
    print(f"Luas DAS               : {dj.A_DAS_HA:.2f} ha | C = {dj.C}")
    print(f"Volume desain (V+30%)  : {dj.V_DESAIN:,.0f} m3")
    print(f"Luas kolam             : {dj.A_KOLAM:,.0f} m2 ({dj.A_KOLAM / 1e4:.2f} ha), kedalaman {dj.H_KOLAM} m")

    # ---------- 3 METODE ----------
    bagian("METODE 1")
    m1.main()
    bagian("METODE 2")
    m2.main()
    bagian("METODE 3")
    m3.main()

    # ---------- RINGKASAN (dihitung ulang, tanpa mencetak ulang) ----------
    qin = m1.buat_qin(m1.interp_linier)
    q_puncak = max(qin(v) for v in np.linspace(0, dj.DUR_HUJAN, 1801))
    t, h = m3.simulasi(m3.rk4, m3.DT, qin)
    qo = np.array([dj.q_keluar(v) for v in h])
    tc = np.linspace(0, dj.DUR_HUJAN, 1801)
    v_masuk = m2.trapesium(np.array([qin(v) for v in tc]), tc)
    v_keluar = m2.trapesium(qo, t)
    reduksi = (q_puncak - qo.max()) / q_puncak * 100

    ringkas = [
        "RINGKASAN HASIL",
        f"Hujan rencana 25 th      : {dj.P:.2f} mm",
        f"Luas kolam               : {dj.A_KOLAM:,.0f} m2 ({dj.A_KOLAM / 1e4:.2f} ha)",
        f"Volume masuk (integrasi) : {v_masuk:,.0f} m3  (jurnal {dj.V_TOTAL:,.0f} m3)",
        f"Volume keluar            : {v_keluar:,.0f} m3",
        f"Qin puncak               : {q_puncak:.2f} m3/s",
        f"Qout puncak (RK4)        : {qo.max():.2f} m3/s",
        f"Reduksi debit puncak     : {reduksi:.1f} %",
        f"Tinggi air maksimum      : {h.max():.2f} m (batas {dj.H_KOLAM} m) -> "
        f"{'AMAN' if h.max() <= dj.H_KOLAM else 'MELUAP'}",
    ]
    bagian("RINGKASAN")
    print("\n".join(ringkas[1:]))
    with open(f"{dj.DIR_HASIL}/ringkasan.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(ringkas) + "\n")
    print(f"\nSelesai. Semua hasil ada di folder {dj.DIR_HASIL}/")


if __name__ == "__main__":
    main()

