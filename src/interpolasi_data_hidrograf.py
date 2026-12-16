"""
METODE 1 - INTERPOLASI data hidrograf

Tujuan : debit masuk dari jurnal hanya ada per jam (di tengah jam). Interpolasi dipakai
         untuk mendapat Qin(t) di waktu lain, agar ODE bisa dihitung per 30 detik.
Metode : (a) Linier  (b) Lagrange  (c) Spline kubik (hanya jika scipy terpasang)
Hasil  : memilih linier, karena puncak tidak melonjak dan volume paling dekat dengan jurnal.

Jalankan:  python metode1_interpolasi.py
Butuh   : numpy, matplotlib  (data_jurnal.py harus satu folder)
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import data_jurnal as dj


def interp_linier(x, y, xq):
    """y = y_i + (y_i+1 - y_i) * (xq - x_i) / (x_i+1 - x_i). Di luar titik data: ditahan datar."""
    if xq <= x[0]:
        return y[0]
    if xq >= x[-1]:
        return y[-1]
    i = np.searchsorted(x, xq) - 1
    return y[i] + (y[i + 1] - y[i]) * (xq - x[i]) / (x[i + 1] - x[i])


def interp_lagrange(x, y, xq):
    """P(xq) = jumlah y_i * L_i(xq), L_i = hasil kali (xq-x_j)/(x_i-x_j)."""
    hasil = 0.0
    for i in range(len(x)):
        Li = 1.0
        for j in range(len(x)):
            if j != i:
                Li *= (xq - x[j]) / (x[i] - x[j])
        hasil += y[i] * Li
    return hasil


def interp_spline(x, y, xq):
    from scipy.interpolate import CubicSpline
    return float(CubicSpline(x, y)(xq))


def buat_qin(metode=interp_linier):
    """Mengembalikan fungsi Qin(t) (t dalam detik). Setelah hujan 5 jam selesai, Qin = 0."""
    def qin(t):
        if t < 0 or t >= dj.DUR_HUJAN:
            return 0.0
        return float(metode(dj.T_MID, dj.Q_JAM, min(max(t, dj.T_MID[0]), dj.T_MID[-1])))
    return qin


def main():
    print("=== METODE 1: INTERPOLASI ===")
    print("Data titik (tengah jam):")
    for tm, q in zip(dj.T_MID / 3600, dj.Q_JAM):
        print(f"  t = {tm:.1f} jam   Q = {q:6.2f} m3/s")

    daftar = [("linier", interp_linier), ("lagrange", interp_lagrange)]
    try:
        import scipy  # noqa: F401
        daftar.append(("spline", interp_spline))
    except ImportError:
        print("(scipy tidak ada, spline dilewati)")

    t = np.linspace(0, dj.DUR_HUJAN, 1801)
    print(f"\n{'Metode':10s} {'Q maks':>8s} {'Volume (m3)':>13s} {'Selisih':>9s}")
    plt.figure(figsize=(8, 4.5))
    plt.plot(dj.T_MID / 3600, dj.Q_JAM, "ko", label="data per jam")
    for nama, fn in daftar:
        qin = buat_qin(fn)
        q = np.array([qin(v) for v in t])
        V = float(np.sum(0.5 * (q[1:] + q[:-1]) * np.diff(t)))
        print(f"{nama:10s} {q.max():8.2f} {V:13,.0f} {abs(V - dj.V_TOTAL) / dj.V_TOTAL * 100:8.2f}%")
        plt.plot(t / 3600, q, label=nama)
    print(f"{'acuan':10s} {'':8s} {dj.V_TOTAL:13,.0f}")
    plt.xlabel("Waktu (jam)"); plt.ylabel("Debit masuk (m3/s)")
    plt.title("Metode 1: Interpolasi hidrograf masuk"); plt.grid(alpha=.3); plt.legend()
    plt.tight_layout(); plt.savefig(f"{dj.DIR_HASIL}/metode1_interpolasi.png", dpi=150)
    print(f"\nGambar: {dj.DIR_HASIL}/metode1_interpolasi.png")


if __name__ == "__main__":
    main()
