# Nama  : Ghaisan Khoirul Badruzaman
# NIM   : 251524048
# Kelas : 2B-D4
# Modul 8 - Task01: menjalankan Tutorial01 (aturan inferensi FOL dengan variabel)
# Seluruh baris Tutorial01 asli menjorok 4 spasi sehingga IndentationError, di sini indentasinya dibuang.

# Tutorial: Implementasi Aturan Inferensi FOL dengan Pyswip dan Variabel
from pyswip import Prolog

prolog = Prolog()

# --- 1. Mendefinisikan Facts (Data Dasar) ---
print("--- 1. Facts Dasar ---")
# Fact 1: Menyatakan properti spesifik (Konstanta)
prolog.assertz("manusia(socrates)")
prolog.assertz("manusia(ali)")
prolog.assertz("mahasiswa(ali)")
prolog.assertz("tugas_selesai(ali)")
prolog.assertz("menggunakan_ai(budi)")
prolog.assertz("tidak_menggunakan_ai(cici)")


# --- 2. Mendefinisikan Rules (Aturan Inferensi Umum/Universal) ---
print("--- 2. Rules Inferensi (Implikasi Universal) ---")

# Rule A: Modus Ponens Sederhana (Jika X manusia, maka X fana)
# FOL: ∀x (Manusia(x) → Fana(x))
prolog.assertz("fana(X) :- manusia(X)")

# Rule B: Implikasi dengan Konjungsi (Jika X mahasiswa AND tugas selesai, maka X lulus)
# FOL: ∀x ((Mahasiswa(x) ∧ Tugas_selesai(x)) → Lulus(x))
prolog.assertz("lulus(X) :- mahasiswa(X), tugas_selesai(X)")

# Rule C: Hypothetical Syllogism (Rantai Inferensi 2 Langkah)
# Premis 1: Jika X menggunakan AI, maka X berpotensi mendapatkan nilai A.
prolog.assertz("nilai_potensi_A(X) :- menggunakan_ai(X)")
# Premis 2: Jika X berpotensi mendapatkan nilai A, maka X akan bekerja di startup.
prolog.assertz("kerja_di_startup(X) :- nilai_potensi_A(X)")

# Rantai Kesimpulan: Jika X menggunakan AI, maka X akan kerja di startup.

# --- 3. Menjalankan Query dan Inferensi ---
print("\n--- 3. Query dan Hasil Inferensi ---")

# Query 1: Uji Modus Ponens (Apakah Socrates fana?)
# Prolog akan mencari Fact 'manusia(socrates)' lalu menggunakan Rule A.
query1 = list(prolog.query("fana(socrates)"))
print(f"Q1 (Socrates): {bool(query1)} (Ditarik dari Rule A)")

# Query 2: Uji Universal (Siapa yang Fana?)
# Prolog mencari semua X yang memenuhi Rule A.
query2 = list(prolog.query("fana(X)"))
fana_list = [d['X'] for d in query2]
print(f"Q2 (Siapa Fana): {fana_list} (Hasil Unifikasi: Socrates dan Ali)")

# Query 3: Uji Rule Konjungsi (Siapa yang Lulus?)
# Prolog mencari X yang memenuhi 'mahasiswa(X)' AND 'tugas_selesai(X)'.
query3 = list(prolog.query("lulus(X)"))
lulus_list = [d['X'] for d in query3]
print(f"Q3 (Siapa Lulus): {lulus_list} (Hanya Ali)")

# Query 4: Uji Rantai Inferensi (Apakah Budi kerja di startup?)
# Prolog: kerja_di_startup(budi) -> nilai_potensi_A(budi) -> menggunakan_ai(budi) (True)
query4 = list(prolog.query("kerja_di_startup(budi)"))
print(f"Q4 (Budi Kerja Startup): {bool(query4)} (Ditarik dari Rantai Inferensi)")

# Clean up (penting untuk sesi interaktif)
prolog.retractall("manusia(_)")
prolog.retractall("fana(_)")
prolog.retractall("mahasiswa(_)")
prolog.retractall("tugas_selesai(_)")
prolog.retractall("lulus(_)")
prolog.retractall("nilai_potensi_A(_)")
prolog.retractall("menggunakan_ai(_)")
prolog.retractall("kerja_di_startup(_)")
