% =================================================================
% FILE: prolog_kb.pl
% Knowledge Base FOL Tugas B Modul 8
% Nama  : Ghaisan Khoirul Badruzaman / 251524048 / 2B-D4
% =================================================================

% --- TEMA: Pasar Tumpah Gasibu dan Arus Maksimum Kendaraan (Tubes Kasus 4) ---
% Predikat: ruas_jalan, lapak_di_badan_jalan, pengunjung_padat, ditutup_saat_pasar,
%           hambatan_samping_tinggi, kapasitas_turun, perlu_penataan_lapak,
%           jalur_terputus, jalur_pengganti
% Kapasitas dalam skr/jam (PKJI 2023), nama simpang sama dengan node di graf tubes.

% -----------------------------------------------------------------
% 1. FACTS (8)
% -----------------------------------------------------------------
ruas_jalan(dipatiukur_tengah, arah(s2, v_hasanuddin), kapasitas(1372.6)).
ruas_jalan(dipatiukur_utara, arah(v_hasanuddin, v_singaperbangsa), kapasitas(1372.6)).
ruas_jalan(hasanuddin, arah(v_hasanuddin, v_djuanda_hasanuddin), kapasitas(1047.5)).
ruas_jalan(singaperbangsa, arah(v_singaperbangsa, v_titiran), kapasitas(674.2)).
ruas_jalan(gasibu_atas, arah(v_gasibu_barat, v_gasibu_timur), kapasitas(4826.6)).
lapak_di_badan_jalan(gasibu_atas).
pengunjung_padat(gasibu_atas).
ditutup_saat_pasar(singaperbangsa).

% -----------------------------------------------------------------
% 2. RULES (5)
% -----------------------------------------------------------------

% Rule 1: lapak di badan jalan dan pengunjung padat membuat hambatan samping tinggi
hambatan_samping_tinggi(X) :- lapak_di_badan_jalan(X), pengunjung_padat(X).

% Rule 2: ruas dengan hambatan samping tinggi kapasitasnya turun (faktor FCHS PKJI)
kapasitas_turun(X) :- hambatan_samping_tinggi(X), ruas_jalan(X, _, _).

% Rule 3: ruas yang kapasitasnya turun karena lapak perlu penataan lapak
perlu_penataan_lapak(X) :- kapasitas_turun(X), lapak_di_badan_jalan(X).

% Rule 4: arus di ruas X terputus kalau ruas lanjutannya Y ditutup saat pasar
jalur_terputus(X, Y) :-
    ruas_jalan(X, arah(_, Z), _),
    ruas_jalan(Y, arah(Z, _), _),
    ditutup_saat_pasar(Y).

% Rule 5: Y jadi jalur pengganti X kalau berangkat dari simpang yang sama dan tidak ditutup
jalur_pengganti(X, Y) :-
    jalur_terputus(X, _),
    ruas_jalan(X, arah(Z, _), _),
    ruas_jalan(Y, arah(Z, _), _),
    X \= Y,
    \+ ditutup_saat_pasar(Y).
