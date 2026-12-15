# Nama  : Ghaisan Khoirul Badruzaman
# NIM   : 251524048
# Kelas : 2B-D4
# Modul 9 - Tugas A: MGU tiap langkah unifikasi untuk goal kapasitas_turun(gasibu_atas)
# prolog_kb.pl disalin dari Tugas B Modul 8 (KB minggu sebelumnya).

import os

from pyswip import Prolog

DIR = os.path.dirname(os.path.abspath(__file__))
prolog = Prolog()
# nama folder memuat kurung siku, jadi dimuat dengan load_files tanpa ekspansi wildcard
for kb in ("prolog_kb.pl", "banding_swi.pl"):
    list(prolog.query(f"load_files('{os.path.join(DIR, kb)}', [expand(false)])"))

print(f"?- kapasitas_turun(gasibu_atas).  ->  {bool(list(prolog.query('kapasitas_turun(gasibu_atas)')))}\n")

# variabel rule diberi nama baru tiap kali rule dipakai (X1, X2), variabel anonim _ ditulis A dan K
LANGKAH = [
    ("1  goal vs head Rule 2", "kapasitas_turun(gasibu_atas)", "kapasitas_turun(X1)"),
    ("2a body Rule 2 vs head Rule 1", "hambatan_samping_tinggi(gasibu_atas)", "hambatan_samping_tinggi(X2)"),
    ("2b body Rule 1 vs fakta", "lapak_di_badan_jalan(gasibu_atas)", "lapak_di_badan_jalan(gasibu_atas)"),
    ("2c body Rule 1 vs fakta", "pengunjung_padat(gasibu_atas)", "pengunjung_padat(gasibu_atas)"),
]
for d in prolog.query("ruas_jalan(N, Arah, Kap)"):
    LANGKAH.append(("2d body Rule 2 vs fakta", "ruas_jalan(gasibu_atas, A, K)",
                    f"ruas_jalan({d['N']}, {d['Arah']}, {d['Kap']})"))

for nama, t1, t2 in LANGKAH:
    mgu = list(prolog.query(f"mgu('{t1}', '{t2}', H)"))[0]["H"]
    print(f"[{nama}]\n  {t1}\n  {t2}\n  MGU: {mgu}")
