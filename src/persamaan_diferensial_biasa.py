"""
METODE 3 - PERSAMAAN DIFERENSIAL BIASA (neraca tampungan kolam)

    A * dh/dt = Qin(t) - Qout(h)      ->      dh/dt = (Qin - Qout) / A

Metode : Euler, Heun, Runge-Kutta 4 (ditulis manual).
Penyelesaian dua tahap supaya langkah tidak melompati loncatan Qin saat hujan berhenti:
  tahap 1 : 0 - 5 jam (ada Qin)    tahap 2 : 5 - 24 jam (Qin = 0, kolam mengosong)
Hasil  : tinggi air h(t), debit keluar Qout(t), reduksi debit puncak.

Jalankan:  python metode3_ode.py
Butuh   : numpy, matplotlib  (data_jurnal.py dan metode1_interpolasi.py satu folder)
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import data_jurnal as dj
import metode1_interpolasi as m1

DT = 30.0   # langkah waktu (detik), harus membagi habis 18000


def euler(f, h0, t):
    h = np.empty(len(t)); h[0] = h0
    for i in range(len(t) - 1):
        h[i + 1] = h[i] + (t[i + 1] - t[i]) * f(t[i], h[i])
    return h


def heun(f, h0, t):
    h = np.empty(len(t)); h[0] = h0
    for i in range(len(t) - 1):
        dt = t[i + 1] - t[i]
        k1 = f(t[i], h[i]); k2 = f(t[i + 1], h[i] + dt * k1)
        h[i + 1] = h[i] + dt / 2 * (k1 + k2)
    return h


def rk4(f, h0, t):
    h = np.empty(len(t)); h[0] = h0
    for i in range(len(t) - 1):
        dt = t[i + 1] - t[i]; tm = t[i] + dt / 2
        k1 = f(t[i], h[i]); k2 = f(tm, h[i] + dt / 2 * k1)
        k3 = f(tm, h[i] + dt / 2 * k2); k4 = f(t[i + 1], h[i] + dt * k3)
        h[i + 1] = h[i] + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return h


def simulasi(metode, dt, qin):
    """Mengembalikan (t detik, h meter) selama 24 jam."""
    f1 = lambda t, h: (qin(min(t, dj.DUR_HUJAN - 1e-6)) - dj.q_keluar(h)) / dj.A_KOLAM
    f2 = lambda t, h: -dj.q_keluar(h) / dj.A_KOLAM
    t1 = np.arange(int(round(dj.DUR_HUJAN / dt)) + 1) * dt
    h1 = metode(f1, dj.H_AWAL, t1)
    t2 = dj.DUR_HUJAN + np.arange(int(round((dj.T_AKHIR_JAM * 3600 - dj.DUR_HUJAN) / dt)) + 1) * dt
    h2 = metode(f2, h1[-1], t2)
    return np.concatenate([t1, t2[1:]]), np.maximum(np.concatenate([h1, h2[1:]]), 0.0)


def main():
    qin = m1.buat_qin(m1.interp_linier)
    tc = np.linspace(0, dj.DUR_HUJAN, 1801)
    q_puncak = max(qin(v) for v in tc)

    print("=== METODE 3: ODE NERACA TAMPUNGAN (dt = %.0f detik) ===" % DT)
    hasil = {}
    for nama, fn in (("Euler", euler), ("Heun", heun), ("RK4", rk4)):
        t, h = simulasi(fn, DT, qin)
        hasil[nama] = (t, h, np.array([dj.q_keluar(v) for v in h]))
    print(f"{'Metode':8s} {'h maks (m)':>11s} {'Qout maks (m3/s)':>17s}")
    for nama, (_, h, q) in hasil.items():
        print(f"{nama:8s} {h.max():11.4f} {q.max():17.3f}")

    t, h, qo = hasil["RK4"]
    reduksi = (q_puncak - qo.max()) / q_puncak * 100
    print("\nEvaluasi (RK4):")
    print(f"Qin puncak  = {q_puncak:.2f} m3/s")
    print(f"Qout puncak = {qo.max():.2f} m3/s")
    print(f"Reduksi debit puncak = {reduksi:.1f} %")
    print(f"h maks = {h.max():.2f} m pada jam ke-{t[np.argmax(h)] / 3600:.2f} "
          f"(batas {dj.H_KOLAM} m) -> {'AMAN' if h.max() <= dj.H_KOLAM else 'MELUAP'}")

    # uji konvergensi: selisih terhadap dt sangat kecil
    print("\nKonvergensi (h maks terhadap RK4 dt = 5 detik):")
    ref = simulasi(rk4, 5.0, qin)[1].max()
    for dt in (600.0, 300.0, 60.0, 30.0):
        print(f"dt = {dt:5.0f} s | " + " | ".join(
            f"{n}: {abs(simulasi(fn, dt, qin)[1].max() - ref):.2e}" for n, fn in
            (("Euler", euler), ("Heun", heun), ("RK4", rk4))))

    fig, ax = plt.subplots(1, 2, figsize=(12, 4.3))
    tq = np.linspace(0, 24 * 3600, 2000)
    ax[0].plot(tq / 3600, [qin(v) for v in tq], "b", label="Qin")
    ax[0].plot(t / 3600, qo, "r", label="Qout")
    ax[0].set(xlim=(0, 24), xlabel="Waktu (jam)", ylabel="Debit (m3/s)", title=f"Reduksi puncak {reduksi:.1f} %"); ax[0].legend()
    for nama, (tt, hh, _) in hasil.items():
        ax[1].plot(tt / 3600, hh, label=nama)
    ax[1].axhline(dj.H_KOLAM, color="k", ls=":", label="batas kolam")
    ax[1].set(xlim=(0, 24), xlabel="Waktu (jam)", ylabel="Tinggi air (m)", title="Tinggi muka air"); ax[1].legend()
    for a in ax:
        a.grid(alpha=.3)
    plt.tight_layout(); plt.savefig(f"{dj.DIR_HASIL}/metode3_ode.png", dpi=150)

    idx = np.arange(0, len(t), int(600 / DT))
    np.savetxt(f"{dj.DIR_HASIL}/metode3_ode.csv",
               np.column_stack([t[idx] / 3600, [qin(v) for v in t[idx]], qo[idx], h[idx]]),
               delimiter=",", header="waktu_jam,Qin_m3s,Qout_m3s,h_m", comments="", fmt="%.4f")
    print(f"\nGambar dan CSV: {dj.DIR_HASIL}/metode3_ode.png, metode3_ode.csv")


if __name__ == "__main__":
    main()
