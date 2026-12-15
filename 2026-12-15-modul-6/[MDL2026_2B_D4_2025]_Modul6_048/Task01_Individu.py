# Nama  : Ghaisan Khoirul Badruzaman
# NIM   : 251524048
# Kelas : 2B-D4
# Modul 6 - Task01: menjalankan Tutorial01 (verifikasi SWI-Prolog dan pyswip)

# Tutorial 1: Verifikasi Instalasi dan Fungsi Dasar Pyswip
from pyswip import Prolog

# Inisialisasi Prolog. Pyswip akan mencari SWI-Prolog di path Anda.
prolog = Prolog()

# --- 1. Mendefinisikan Facts (Logika Proposisi Dasar) ---
# Contoh: Ada 3 mahasiswa
prolog.assertz("mahasiswa(ali)")
prolog.assertz("mahasiswa(budi)")
prolog.assertz("mahasiswa(cici)")

# Contoh: 2 mahasiswa laki-laki
prolog.assertz("laki_laki(ali)")
prolog.assertz("laki_laki(budi)")

# --- 2. Menjalankan Query Dasar ---
print("Query 1: Siapa saja mahasiswa?")
# Query: findall(X, mahasiswa(X), MahasiswaList)
query = list(prolog.query("mahasiswa(X)"))

# Memproses hasil query
mahasiswa_list = [d['X'] for d in query]
print(f"Hasil: {mahasiswa_list}")

# --- 3. Inferensi Sederhana (Konjungsi Implisit) ---
print("\nQuery 2: Siapa mahasiswa laki-laki?")
# Dalam Prolog, koma (,) berarti 'AND' (Konjungsi).
query_ll = list(prolog.query("mahasiswa(X), laki_laki(X)"))
mahasiswa_ll_list = [d['X'] for d in query_ll]
print(f"Hasil: {mahasiswa_ll_list}")
