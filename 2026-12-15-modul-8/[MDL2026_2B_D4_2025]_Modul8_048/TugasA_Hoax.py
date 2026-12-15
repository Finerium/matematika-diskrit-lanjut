# Nama  : Ghaisan Khoirul Badruzaman
# NIM   : 251524048
# Kelas : 2B-D4
# Modul 8 - Tugas A: menguji validitas argumen kebijakan hoax dengan rantai inferensi 3 langkah

import os

from pyswip import Prolog

prolog = Prolog()
KB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kb_hoax.pl")
list(prolog.query(f"load_files('{KB}', [expand(false)])"))  # nama folder memuat kurung siku

hasil = list(prolog.query("sulit_diberantas(akun1)"))
print(f"?- sulit_diberantas(akun1).  ->  {bool(hasil)}")

print("\nRantai yang dilewati (dicek satu per satu):")
for goal in ["menyebarkan_hoax(akun1)", "anonim(akun1)", "sulit_dilacak(akun1)", "sulit_diberantas(akun1)"]:
    print(f"  {goal:25} {bool(list(prolog.query(goal)))}")

print(f"\n?- sulit_diberantas(X).  ->  {[d['X'] for d in prolog.query('sulit_diberantas(X)')]}")
print(f"?- sulit_diberantas(akun2).  ->  {bool(list(prolog.query('sulit_diberantas(akun2)')))}")
