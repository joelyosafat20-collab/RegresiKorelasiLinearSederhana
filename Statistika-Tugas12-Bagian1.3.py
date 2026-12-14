p = print
p("""Nama : I Made Joel Yosafat
NIM  : 262502006
Prodi: S1 Informatika
Tugas 12 — Korelasi dan Regresi Linear Sederhana""")
p()
p("="*50)
p()

p(end="\t\t"
  "Bagian 1""\n"
 "Jawaban 3")
p("\n")

import warnings 
import numpy 
import textwrap
from scipy.stats import linregress

x = numpy.array([2, 4, 6, 8, 10, 12])  
y = numpy.array([210, 230, 250, 265, 290, 300])  

min_pengguna = 100
max_pengguna = 1000
n_pengguna = 500000

hasilregresi = linregress(x, y)
slope = hasilregresi.slope
intercept = hasilregresi.intercept

p(f"Slope                       = {slope:.4f}")
p(f"Intersep                    = {intercept:.4f}")
p("\n")

def prediksi_beban(n_pengguna):

    if n_pengguna < min_pengguna or n_pengguna > max_pengguna:
        warnings.warn(
            f"Jumlah pengguna berada di luar rentang data asli ({min_pengguna}-{max_pengguna}). Hasil prediksi mungkin tidak akurat karena terjadi ekstrapolasi."
        )
    hasilregresi = intercept + slope * n_pengguna

    return hasilregresi

p("Prediksi:", prediksi_beban(n_pengguna)),p("\t")
jwb = f"Pengecekan ini penting karena kesalahan ini memaksa model untuk memprediksi nilai yang jauh di luar rentang data asli."
p(textwrap.fill(jwb,50))

