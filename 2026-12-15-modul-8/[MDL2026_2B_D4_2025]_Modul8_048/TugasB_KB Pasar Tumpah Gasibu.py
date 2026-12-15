# Nama  : Ghaisan Khoirul Badruzaman
# NIM   : 251524048
# Kelas : 2B-D4
# Modul 8 - Tugas B Tahap 2 dan 3: membangun KB (8 facts, 5 rules) dengan pyswip lalu menguji 5 inferensi
# Isi KB sama dengan prolog_kb.pl yang dipakai aplikasi Streamlit.

from pyswip import Prolog

prolog = Prolog()

FACTS = [
    "ruas_jalan(dipatiukur_tengah, arah(s2, v_hasanuddin), kapasitas(1372.6))",
    "ruas_jalan(dipatiukur_utara, arah(v_hasanuddin, v_singaperbangsa), kapasitas(1372.6))",
    "ruas_jalan(hasanuddin, arah(v_hasanuddin, v_djuanda_hasanuddin), kapasitas(1047.5))",
    "ruas_jalan(singaperbangsa, arah(v_singaperbangsa, v_titiran), kapasitas(674.2))",
    "ruas_jalan(gasibu_atas, arah(v_gasibu_barat, v_gasibu_timur), kapasitas(4826.6))",
    "lapak_di_badan_jalan(gasibu_atas)",
    "pengunjung_padat(gasibu_atas)",
    "ditutup_saat_pasar(singaperbangsa)",
]

RULES = [
    "hambatan_samping_tinggi(X) :- lapak_di_badan_jalan(X), pengunjung_padat(X)",
    "kapasitas_turun(X) :- hambatan_samping_tinggi(X), ruas_jalan(X, _, _)",
    "perlu_penataan_lapak(X) :- kapasitas_turun(X), lapak_di_badan_jalan(X)",
    "jalur_terputus(X, Y) :- ruas_jalan(X, arah(_, Z), _), ruas_jalan(Y, arah(Z, _), _), ditutup_saat_pasar(Y)",
    "jalur_pengganti(X, Y) :- jalur_terputus(X, _), ruas_jalan(X, arah(Z, _), _), "
    "ruas_jalan(Y, arah(Z, _), _), X \\= Y, \\+ ditutup_saat_pasar(Y)",
]

for f in FACTS:
    prolog.assertz(f)
for r in RULES:
    prolog.assertz(r)
print(f"KB dibangun: {len(FACTS)} facts, {len(RULES)} rules")

INFERENSI = [
    ("Inferensi 1: Hambatan samping", "hambatan_samping_tinggi(X)"),
    ("Inferensi 2: Kapasitas turun", "kapasitas_turun(X)"),
    ("Inferensi 3: Penataan lapak", "perlu_penataan_lapak(gasibu_atas)"),
    ("Inferensi 4: Jalur pengganti", "jalur_pengganti(X, Y)"),
    ("Inferensi 5: Uji fakta negatif", "perlu_penataan_lapak(hasanuddin)"),
]

for nama, q in INFERENSI:
    hasil = list(prolog.query(q))
    if not hasil:
        teks = "False"
    elif hasil == [{}]:
        teks = "True"
    else:
        teks = "; ".join(", ".join(f"{k} = {v}" for k, v in d.items()) for d in hasil)
    print(f"{nama}\n  ?- {q}.  ->  {teks}")
