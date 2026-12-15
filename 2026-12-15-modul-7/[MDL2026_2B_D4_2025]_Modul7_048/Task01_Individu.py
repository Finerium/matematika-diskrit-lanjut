# Nama  : Ghaisan Khoirul Badruzaman
# NIM   : 251524048
# Kelas : 2B-D4
# Modul 7 - Task01: menjalankan Tutorial01 dan Tutorial02 (variabel, multipel solusi, struktur)
# Tutorial02 memakai objek prolog dari Tutorial01, jadi keduanya digabung dalam satu berkas.

# ===== Tutorial01 =====
from pyswip import Prolog

# Inisialisasi Prolog
prolog = Prolog()

# 1. Mendefinisikan Facts dengan Predikat N-ary (Variabel/Konstanta)
prolog.assertz("tinggal(ali, bandung)")
prolog.assertz("tinggal(budi, bandung)")
prolog.assertz("tinggal(cici, jakarta)")
prolog.assertz("suka_makan(ali, nasi)")
prolog.assertz("suka_makan(budi, sate)")

# 2. Mendefinisikan Rules dengan Kuantor Universal (Variabel X dan Y)
# Rule: "Jika X tinggal di Bandung DAN X suka makan Sate, maka X adalah Bandung Sate Lover"
# Titik di akhir string dihapus: pyswip membungkus string jadi assertz((...)). sehingga titik
# tambahan membuat syntax error (lihat hasil/output_Tutorial01_asli.txt)
prolog.assertz("bandung_sate_lover(X) :- tinggal(X, bandung), suka_makan(X, sate)")

# 3. Menjalankan Query Multipel Solusi (Merealisasikan Kuantor Eksistensial)

# Query 1: Siapa saja yang tinggal di Bandung? (mencari semua X)
print("Query 1: Siapa saja yang tinggal di Bandung?")
query_bandung = prolog.query("tinggal(Siapa, bandung)")

# Mengiterasi dan memproses semua solusi
solusi_bandung = []
for solusi in query_bandung:
    solusi_bandung.append(solusi["Siapa"])
print(f"Hasil (Pyswip): {solusi_bandung}")

# Query 2: Siapa saja yang memenuhi Rule Bandung Sate Lover?
print("\nQuery 2: Siapa saja Bandung Sate Lover?")
query_sate = prolog.query("bandung_sate_lover(P)")

solusi_sate = [d["P"] for d in query_sate] # Menggunakan list comprehension
print(f"Hasil (Pyswip): {solusi_sate}")
# Output: budi

# ===== Tutorial02 =====
# Tambahkan Facts dengan Struktur
prolog.assertz("laporan_kemacetan(jalan_A, waktu(pagi), severity(tinggi))")
prolog.assertz("laporan_kemacetan(jalan_B, waktu(sore), severity(rendah))")
prolog.assertz("laporan_kemacetan(jalan_C, waktu(pagi), severity(rendah))")

# Query 3: Cari semua jalan yang kemacetannya tinggi, terlepas dari waktunya.
print("\nQuery 3: Jalan mana yang kemacetannya tinggi?")
# Query menggunakan variabel anonim (_) untuk mengabaikan argumen "waktu"
query_tinggi = prolog.query("laporan_kemacetan(J, _, severity(tinggi))")

solusi_jalan = [d["J"] for d in query_tinggi]
print(f"Jalan dengan severity tinggi: {solusi_jalan}")
# Output: jalan_A
