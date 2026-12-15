# Nama  : Ghaisan Khoirul Badruzaman
# NIM   : 251524048
# Kelas : 2B-D4
# Modul 6 - Task03 dan Task04: facts, rules, dan query proposisional dari fishbone tubes
# Isu: penurunan arus maksimum kendaraan di kawasan Gasibu akibat pasar tumpah Minggu pagi

from pyswip import Prolog

prolog = Prolog()

# --- Bagian 1: Facts (10 akar masalah dari fishbone) ---
print("Fakta Akar Masalah: Pasar Tumpah Gasibu dan Arus Maksimum Kendaraan")

akar_masalah = [
    "pengunjung_memadati_badan_jalan",    # People
    "pedagang_berjualan_di_badan_jalan",  # People
    "parkir_liar_di_badan_jalan",         # People
    "pengendara_berhenti_mendadak",       # People
    "trotoar_dipakai_lapak",              # Environment
    "lahan_parkir_tidak_cukup",           # Infrastructure
    "akses_parkir_menyatu_jalur_utama",   # Infrastructure
    "penyeberangan_tidak_diatur",         # Methods
    "penertiban_tidak_berkelanjutan",     # Policy & Management
    "lebar_efektif_tidak_tercatat",       # Data
]
for fakta in akar_masalah:
    prolog.assertz(fakta)

for i, fakta in enumerate(akar_masalah, 1):
    print(f"Fact {i:2}: {fakta} -> {bool(list(prolog.query(fakta)))}")

# --- Bagian 2: Rules (3 implikasi awal) ---
print("\nRules Implikasi Awal:")

# Rule 1: lapak, trotoar yang dipakai lapak, dan parkir liar memakan lebar jalan
prolog.assertz("lebar_efektif_berkurang :- pedagang_berjualan_di_badan_jalan, "
               "trotoar_dipakai_lapak, parkir_liar_di_badan_jalan")

# Rule 2: pejalan kaki, kendaraan berhenti, dan keluar masuk parkir = hambatan samping (istilah PKJI)
prolog.assertz("hambatan_samping_tinggi :- pengunjung_memadati_badan_jalan, "
               "pengendara_berhenti_mendadak, akses_parkir_menyatu_jalur_utama")

# Rule 3: lebar efektif dan hambatan samping sama-sama menurunkan kapasitas ruas
prolog.assertz("arus_maksimum_turun :- lebar_efektif_berkurang, hambatan_samping_tinggi")

print("Rule 1: lebar_efektif_berkurang :- pedagang_berjualan_di_badan_jalan, trotoar_dipakai_lapak, "
      "parkir_liar_di_badan_jalan")
print("Rule 2: hambatan_samping_tinggi :- pengunjung_memadati_badan_jalan, pengendara_berhenti_mendadak, "
      "akses_parkir_menyatu_jalur_utama")
print("Rule 3: arus_maksimum_turun :- lebar_efektif_berkurang, hambatan_samping_tinggi")

# --- Bagian 3: Query (3 pertanyaan inferensi) ---
print("\nHasil Inferensi (Query):")

query1 = list(prolog.query("lebar_efektif_berkurang"))
print(f"Query 1 (Lebar efektif jalan berkurang?): {bool(query1)}")

query2 = list(prolog.query("arus_maksimum_turun"))
print(f"Query 2 (Arus maksimum kendaraan turun?): {bool(query2)}")

# Query 3: andaikan lapak berhasil ditata sehingga pedagang tidak lagi berjualan di badan jalan
prolog.retract("pedagang_berjualan_di_badan_jalan")
q3_hambatan = bool(list(prolog.query("hambatan_samping_tinggi")))
q3_lebar = bool(list(prolog.query("lebar_efektif_berkurang")))
q3_arus = bool(list(prolog.query("arus_maksimum_turun")))
print("Query 3 (Kalau pedagang tidak lagi di badan jalan):")
print(f"  hambatan_samping_tinggi : {q3_hambatan}")
print(f"  lebar_efektif_berkurang : {q3_lebar}")
print(f"  arus_maksimum_turun     : {q3_arus}")
prolog.assertz("pedagang_berjualan_di_badan_jalan")
print(f"Fakta dikembalikan, arus_maksimum_turun: {bool(list(prolog.query('arus_maksimum_turun')))}")
