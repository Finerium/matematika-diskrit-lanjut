# Nama  : Ghaisan Khoirul Badruzaman
# NIM   : 251524048
# Kelas : 2B-D4
# Modul 7 - Tugas C: contoh solusi batasan temporal dengan menambah argumen hari dan jam

from pyswip import Prolog

prolog = Prolog()

prolog.assertz("kapasitas(gasibu_atas, 4826.6)")
prolog.assertz("kapasitas(singaperbangsa, 674.2)")

# penurunan(Ruas, Hari, JamMulai, JamSelesai, Persen)
# rentang jam 6 sampai 11 hanya contoh, angka pastinya harus dari pengamatan lapangan
prolog.assertz("penurunan(gasibu_atas, minggu, 6, 11, 11)")
prolog.assertz("penurunan(singaperbangsa, minggu, 6, 11, 100)")

prolog.assertz("gangguan_aktif(R, Hari, Jam, P) :- penurunan(R, Hari, Mulai, Selesai, P), "
               "Jam >= Mulai, Jam < Selesai")
prolog.assertz("kapasitas_pada(R, Hari, Jam, K2) :- kapasitas(R, K), gangguan_aktif(R, Hari, Jam, P), "
               "K2 is K * (100 - P) / 100")
prolog.assertz("kapasitas_pada(R, Hari, Jam, K) :- kapasitas(R, K), \\+ gangguan_aktif(R, Hari, Jam, _)")

for ruas, hari, jam in [("gasibu_atas", "minggu", 8), ("gasibu_atas", "minggu", 13),
                        ("gasibu_atas", "sabtu", 8), ("singaperbangsa", "minggu", 8),
                        ("singaperbangsa", "minggu", 12)]:
    hasil = list(prolog.query(f"kapasitas_pada({ruas}, {hari}, {jam}, K)"))
    print(f"{ruas:15} {hari:7} jam {jam:2}: {round(hasil[0]['K'], 1)} skr/jam")
