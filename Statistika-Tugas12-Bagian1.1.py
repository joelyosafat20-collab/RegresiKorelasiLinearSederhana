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
 "Jawaban 1")
p("\n")

import numpy 
import matplotlib.pyplot as mpl 
import textwrap
from scipy.stats import linregress

x = numpy.array([2, 4, 6, 8, 10, 12])  
y = numpy.array([210, 230, 250, 265, 290, 300])  

hasilregresi = linregress(x, y)
koefisien_korelasi_r = hasilregresi.rvalue
slope = hasilregresi.slope
intercept = hasilregresi.intercept
R_pangkat_2 = koefisien_korelasi_r ** 2

p(f"Koefisien Korelasi (r)      = {koefisien_korelasi_r:.4f}")
p(f"Slope                       = {slope:.4f}")
p(f"Intersep                    = {intercept:.4f}")
p(f"Koefisien Determinasi (R^2) = {R_pangkat_2:.4f}")
p("\n")

jwb = f"Arti slope yang dihasilkan dalam konteks \"tambahan waktu respons per 100 pengguna aktif baru\" yaitu peningkatan laju perubahan rata-rata waktu respon ({slope:.2f} ms) setiap bertambah 100 pengguna aktif."
p(textwrap.fill(jwb,50))

