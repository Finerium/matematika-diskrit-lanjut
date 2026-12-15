% Nama  : Ghaisan Khoirul Badruzaman
% NIM   : 251524048
% Kelas : 2B-D4
% Modul 7 - Tugas A dan B: KB FOL akar masalah pasar tumpah Gasibu
% Nama ruas dan simpang mengikuti graf tubes, kapasitas dalam skr/jam (PKJI 2023).

% ---------------------------------------------------------------
% Tugas A.1: 5 facts proposisional Modul 6 yang diubah jadi predikat
% Argumennya ruas jalan, yaitu edge di graf max flow.
% ---------------------------------------------------------------
pengunjung_padat(gasibu_atas).                     % pengunjung_memadati_badan_jalan
lapak_di_badan_jalan(gasibu_atas).                 % pedagang_berjualan_di_badan_jalan
pengendara_berhenti(gasibu_atas).                  % pengendara_berhenti_mendadak
penyeberangan(gasibu_atas, tidak_diatur).          % penyeberangan_tidak_diatur
penertiban(gasibu_atas, tidak_berkelanjutan).      % penertiban_tidak_berkelanjutan

% ---------------------------------------------------------------
% Tugas A.2: 5 facts dengan struktur, data bobot graf
% ruas_jalan(Nama, arah(SimpangAsal, SimpangTujuan), kapasitas(SkrPerJam), penurunan_saat_pasar(Persen))
% ---------------------------------------------------------------
ruas_jalan(dipatiukur_tengah, arah(s2, v_hasanuddin), kapasitas(1372.6), penurunan_saat_pasar(0)).
ruas_jalan(dipatiukur_utara, arah(v_hasanuddin, v_singaperbangsa), kapasitas(1372.6), penurunan_saat_pasar(0)).
ruas_jalan(hasanuddin, arah(v_hasanuddin, v_djuanda_hasanuddin), kapasitas(1047.5), penurunan_saat_pasar(0)).
ruas_jalan(singaperbangsa, arah(v_singaperbangsa, v_titiran), kapasitas(674.2), penurunan_saat_pasar(100)).
ruas_jalan(gasibu_atas, arah(v_gasibu_barat, v_gasibu_timur), kapasitas(4826.6), penurunan_saat_pasar(11)).

% ---------------------------------------------------------------
% Tugas B: 3 rules relasional
% ---------------------------------------------------------------

% Rule 1: ruas Y menyambung ruas X kalau simpang akhir X sama dengan simpang awal Y
jalan_lanjut(X, Y) :-
    ruas_jalan(X, arah(_, Simpang), _, _),
    ruas_jalan(Y, arah(Simpang, _), _, _),
    X \= Y.

% Rule 2: kapasitas Y ruas X saat pasar = kapasitas normal dikurangi persen penurunan
kapasitas_saat_pasar(X, Y) :-
    ruas_jalan(X, _, kapasitas(K), penurunan_saat_pasar(P)),
    Y is K * (100 - P) / 100.

% Rule 3: ruas X menyempit jadi Y skr/jam kalau ada lapak dan pengendara berhenti di ruas itu
menyempit_saat_pasar(X, Y) :-
    lapak_di_badan_jalan(X),
    pengendara_berhenti(X),
    kapasitas_saat_pasar(X, Y).
