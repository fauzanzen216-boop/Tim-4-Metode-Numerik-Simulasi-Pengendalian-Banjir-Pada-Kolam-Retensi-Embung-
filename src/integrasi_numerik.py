"""
METODE 2 - INTEGRASI NUMERIK (volume dari debit)

Volume = integral debit terhadap waktu:  V = integral Q(t) dt
Dipakai untuk (a) volume banjir masuk, (b) volume air keluar, (c) cek neraca volume.
Metode : Trapesium dan Simpson 1/3 (ditulis manual). Pembanding: C x P x A dari jurnal.

Jalankan:  python metode2_integrasi.py
Butuh   : numpy, matplotlib  (data_jurnal.py, metode1_interpolasi.py, metode3_ode.py satu folder)
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import data_jurnal as dj
import metode1_interpolasi as m1
import metode3_ode as m3


def trapesium(y, x):
    """V = jumlah 0,5 * (y_i + y_i+1) * dx"""
    return float(np.sum(0.5 * (y[1:] + y[:-1]) * np.diff(x)))


def simpson(y, x):
    """Simpson 1/3, langkah seragam. Jika pias ganjil, pias terakhir memakai trapesium."""
    n = len(y) - 1
    if n % 2 == 1:
        return simpson(y[:-1], x[:-1]) + trapesium(y[-2:], x[-2:])
    dx = x[1] - x[0]
    return float(dx / 3 * (y[0] + y[-1] + 4 * np.sum(y[1:-1:2]) + 2 * np.sum(y[2:-1:2])))


def main():
    qin = m1.buat_qin(m1.interp_linier)
    print("=== METODE 2: INTEGRASI NUMERIK ===")

    # (a) volume masuk, pengaruh langkah dt
    print("\n(a) Volume banjir masuk (acuan jurnal C x P x A = %s m3)" % f"{dj.V_TOTAL:,.0f}")
    print(f"{'dt (s)':>7s} {'pias':>6s} {'Trapesium':>12s} {'galat %':>9s} {'Simpson':>12s} {'galat %':>9s}")
    dts, gt, gs = [], [], []
    for dt in (3600, 1800, 900, 600, 300, 60, 10):
        t = np.arange(0, dj.DUR_HUJAN + dt / 2, dt)
        q = np.array([qin(v) for v in t])
        vt, vs = trapesium(q, t), simpson(q, t)
        et, es = abs(vt - dj.V_TOTAL) / dj.V_TOTAL * 100, abs(vs - dj.V_TOTAL) / dj.V_TOTAL * 100
        dts.append(dt); gt.append(et); gs.append(es)
        print(f"{dt:7d} {len(t) - 1:6d} {vt:12,.0f} {et:9.4f} {vs:12,.0f} {es:9.4f}")
    print("Galat turun sebanding dengan dt (orde 1) karena Qin loncat ke 0 di akhir hujan.")

    # (b) volume keluar dari hasil ODE (RK4)
    t, h = m3.simulasi(m3.rk4, m3.DT, qin)
    qo = np.array([dj.q_keluar(v) for v in h])
    v_keluar = trapesium(qo, t)
    print("\n(b) Volume air keluar 0-24 jam")
    print(f"Trapesium : {v_keluar:12,.0f} m3")
    print(f"Simpson   : {simpson(qo, t):12,.0f} m3")

    # (c) neraca volume
    v_awal, v_sisa = dj.A_KOLAM * dj.H_AWAL, dj.A_KOLAM * h[-1]
    print("\n(c) Neraca volume")
    print(f"masuk {dj.V_TOTAL:,.0f} + air awal {v_awal:,.0f} - keluar {v_keluar:,.0f} - sisa {v_sisa:,.0f} "
          f"= {dj.V_TOTAL + v_awal - v_keluar - v_sisa:,.1f} m3")

    # (d) tampungan maksimum
    print("\n(d) Tampungan maksimum")
    print(f"A x h maks = {dj.A_KOLAM * h.max():,.0f} m3 dari kapasitas {dj.A_KOLAM * dj.H_KOLAM:,.0f} m3 "
          f"({h.max() / dj.H_KOLAM * 100:.1f} %)")

    fig, ax = plt.subplots(1, 2, figsize=(12, 4.3))
    tq = np.linspace(0, 24 * 3600, 2000)
    qq = np.array([qin(v) for v in tq])
    ax[0].plot(tq / 3600, qq, "b", label="Qin"); ax[0].fill_between(tq / 3600, qq, alpha=.25)
    ax[0].plot(t / 3600, qo, "r", label="Qout"); ax[0].fill_between(t / 3600, qo, alpha=.15, color="r")
    ax[0].set(xlim=(0, 24), xlabel="Waktu (jam)", ylabel="Debit (m3/s)", title="Volume = luas di bawah kurva debit")
    ax[0].legend()
    ax[1].loglog(dts, np.maximum(gt, 1e-12), "o-", label="Trapesium")
    ax[1].loglog(dts, np.maximum(gs, 1e-12), "s-", label="Simpson 1/3")
    ax[1].set(xlabel="Langkah dt (detik)", ylabel="Galat volume (%)", title="Galat vs langkah"); ax[1].legend()
    for a in ax:
        a.grid(alpha=.3)
    plt.tight_layout(); plt.savefig(f"{dj.DIR_HASIL}/metode2_integrasi.png", dpi=150)
    print(f"\nGambar: {dj.DIR_HASIL}/metode2_integrasi.png")


if __name__ == "__main__":
    main()
