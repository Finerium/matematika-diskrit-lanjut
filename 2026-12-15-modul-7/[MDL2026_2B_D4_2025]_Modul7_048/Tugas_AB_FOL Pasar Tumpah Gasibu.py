# Nama  : Ghaisan Khoirul Badruzaman
# NIM   : 251524048
# Kelas : 2B-D4
# Modul 7 - Tugas A dan B: memuat prolog_kb.pl lalu menguji facts dan rules dengan query bervariabel

import os

from pyswip import Prolog

prolog = Prolog()
KB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "prolog_kb.pl")
# consult() membaca kurung siku di nama folder pengumpulan sebagai wildcard sehingga KB diam-diam tidak termuat,
# jadi KB dimuat dengan load_files tanpa ekspansi nama berkas
list(prolog.query(f"load_files('{KB_FILE}', [expand(false)])"))
print("KB Prolog 'prolog_kb.pl' berhasil dimuat.")

print("\n--- Tugas A: facts berbasis variabel ---")
for q in ["pengunjung_padat(X)", "lapak_di_badan_jalan(X)", "pengendara_berhenti(X)",
          "penyeberangan(X, Status)", "penertiban(X, Status)"]:
    print(f"?- {q}.  ->  {list(prolog.query(q))}")

print("\n--- Tugas A: facts dengan struktur ---")
for d in prolog.query("ruas_jalan(Nama, arah(Dari, Ke), kapasitas(K), penurunan_saat_pasar(P))"):
    arah = f"{d['Dari']} -> {d['Ke']}"
    print(f"{d['Nama']:18} {arah:37} {d['K']:7} skr/jam, turun {d['P']}%")

# variabel anonim _ dipakai untuk mengabaikan argumen yang tidak ditanyakan
besar = [d["Nama"] for d in prolog.query("ruas_jalan(Nama, _, kapasitas(K), _), K > 1300")]
print(f"Ruas berkapasitas > 1300 skr/jam: {besar}")

print("\n--- Tugas B: rules relasional ---")
print("Rule 1 jalan_lanjut(X, Y):")
for d in prolog.query("jalan_lanjut(X, Y)"):
    print(f"  {d['X']} -> {d['Y']}")

print("Rule 2 kapasitas_saat_pasar(X, Y):")
for d in prolog.query("kapasitas_saat_pasar(X, Y)"):
    print(f"  {d['X']:18} {round(d['Y'], 1)} skr/jam")

print("Rule 3 menyempit_saat_pasar(X, Y):")
for d in prolog.query("menyempit_saat_pasar(X, Y)"):
    print(f"  {d['X']} menyempit jadi {round(d['Y'], 1)} skr/jam")

# gabungan rule 1 dan rule 2: ruas lanjutan yang tertutup total saat pasar
tertutup = [(d["X"], d["Y"]) for d in prolog.query("jalan_lanjut(X, Y), kapasitas_saat_pasar(Y, K), K =:= 0")]
print(f"Ruas yang lanjutannya tertutup saat pasar: {tertutup}")
