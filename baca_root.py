import uproot
import numpy as np

# 1. Membuat data histogram contoh dan menyimpannya ke file .root
data_massa = np.random.normal(loc=145.4, scale=0.6, size=2000)
histogram = np.histogram(data_massa, bins=50, range=(140.0, 150.0))

with uproot.recreate("AnalysisResults.root") as file_baru:
    file_baru["hDeltaM_Dstar"] = histogram

print("File 'AnalysisResults.root' berhasil dibuat!\n")

# 2. Membuka dan memeriksa isi file .root (alur kerja saat riset)
with uproot.open("AnalysisResults.root") as file_riset:
    print("Daftar isi folder/objek di dalam file .root:", file_riset.keys())

    objek_hist = file_riset["hDeltaM_Dstar"]
    nilai_bin, tepi_bin = objek_hist.to_numpy()

    print("Total kandidat partikel terdeteksi:", int(np.sum(nilai_bin)))
    print("Nilai 5 bin pertama:", nilai_bin[:5])
