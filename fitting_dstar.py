import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# 1. Membuat data simulasi acak (Sinyal Gaussian di 145.4 MeV + Latar)
np.random.seed(42)
sinyal = np.random.normal(loc=145.4, scale=0.6, size=1500)
latar = 139.57 + np.random.exponential(scale=4.0, size=10000)
latar = latar[latar < 155.0] # membatasi rentang sumbu X
data_gabungan = np.concatenate([sinyal, latar])

# 2. Membuat histogram dari data gabungan
jumlah_data, batas_bin = np.histogram(data_gabungan, bins=80, range=(139.5, 155.0))
pusat_bin = 0.5 * (batas_bin[1:] + batas_bin[:-1])
error_y = np.sqrt(jumlah_data)

# 3. Mendefinisikan fungsi model (Gaussian + Latar Eksponensial)
def model_dstar(x, tinggi, mean, sigma, a, b):
    gaussian = tinggi * np.exp(-0.5 * ((x - mean) / sigma) ** 2)
    background = a * np.exp(-b * (x - 139.57))
    return gaussian + background

# 4. Melakukan fitting kurva ke data histogram
tebakan_awal = [300, 145.4, 0.6, 200, 0.2]
parameter_fit, _ = curve_fit(model_dstar, pusat_bin, jumlah_data, p0=tebakan_awal)

print(f"Hasil Fitting Puncak Massa (Mean): {parameter_fit[1]:.2f} MeV")
print(f"Lebar Puncak (Sigma): {abs(parameter_fit[2]):.2f} MeV")

# 5. Menggambar dan menyimpan grafik hasil fitting
plt.figure(figsize=(8, 5))
plt.errorbar(pusat_bin, jumlah_data, yerr=error_y, fmt='ko', markersize=4, label='Data Simulasi')
x_halus = np.linspace(139.5, 155.0, 500)
plt.plot(x_halus, model_dstar(x_halus, *parameter_fit), 'r-', linewidth=2, label='Hasil Fitting (Sinyal + Latar)')
plt.title('Simulasi Spektrum Massa $\Delta M$ Meson $D^{*+}$')
plt.xlabel('$\Delta M$ [MeV/$c^2$]')
plt.ylabel('Jumlah Kandidat Partikel')
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig('hasil_fitting_dstar.png', dpi=150)
print("Grafik berhasil disimpan sebagai 'hasil_fitting_dstar.png'!")
