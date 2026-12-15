# Nama  : Ghaisan Khoirul Badruzaman
# NIM   : 251524048
# Kelas : 2B-D4
# Modul 9 - Task01: membandingkan hasil simulasi unifikasi Python dengan unifikasi asli SWI-Prolog

import contextlib
import io
import os
import runpy

from pyswip import Prolog

os.chdir(os.path.dirname(os.path.abspath(__file__)))
prolog = Prolog()
# nama folder memuat kurung siku, jadi dimuat dengan load_files tanpa ekspansi wildcard
list(prolog.query(f"load_files('{os.path.abspath('banding_swi.pl')}', [expand(false)])"))

# fungsi unifikasi diambil dari kedua versi tutorial, output demo bawaannya tidak dicetak ulang
with contextlib.redirect_stdout(io.StringIO()):
    v1 = runpy.run_path("Task01_Individu_versi1.py")["unifikasi"]
    v2 = runpy.run_path("Task01_Individu_versi2.py")["unifikasi"]


def ringkas(hasil):
    return "gagal" if isinstance(hasil, str) else str(hasil)


PASANGAN = [
    ("f(a, b)", "f(a, c)"),
    ("g(X)", "g(a)"),
    ("Nama", "ali"),
    ("X", "f(X)"),
    ("p(f(X, Y), c)", "p(f(a, b), c)"),
    ("p(X, Y)", "p(Y, a)"),
    ("ayah(X, f(X))", "ayah(Y, budi)"),
]

for t1, t2 in PASANGAN:
    swi = list(prolog.query(f"mgu('{t1}', '{t2}', H)"))[0]["H"]
    print(f"{t1} dengan {t2}")
    print(f"  versi 1 : {ringkas(v1(t1, t2))}")
    print(f"  versi 2 : {ringkas(v2(t1, t2))}")
    print(f"  SWI     : {swi}")
