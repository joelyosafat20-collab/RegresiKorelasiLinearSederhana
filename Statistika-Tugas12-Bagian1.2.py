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
 "Jawaban 2")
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
nilai_Y = hasilregresi.intercept + hasilregresi.slope * x

mpl.scatter(x, y, label="Data Aktual")
mpl.plot(x, nilai_Y, color="tab:red", linestyle="-", label="Garis Regresi Linear")
mpl.suptitle("Diagram Pencar & Garis Regresi Linear")
mpl.title("Pengguna Aktif vs Waktu Respons")
mpl.xlabel("Jumlah Pengguna Aktif (Ratusan)")
mpl.ylabel("Waktu Respons (ms)")
mpl.grid(True)
mpl.show()

jwb = f"Langkah membuat diagram pencar sebelum menghitung r adalah praktik yang disarankan karena pola sebaran data dapat dilihat dan dipastikan kalau itu linear serta dapat dideteksi pola nonlinear."
p(textwrap.fill(jwb,50))
