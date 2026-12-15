% Nama  : Ghaisan Khoirul Badruzaman
% NIM   : 251524048
% Kelas : 2B-D4
% Modul 9 - Task01: unifikasi asli SWI-Prolog (dengan occurs check) sebagai pembanding simulasi Python

% mgu(+Teks1, +Teks2, -Hasil): Hasil berisi daftar substitusi atau gagal
mgu(S1, S2, Hasil) :-
    atomic_list_concat(['pasangan(', S1, ', ', S2, ')'], S),
    term_string(pasangan(A, B), S, [variable_names(Vs)]),
    (   unify_with_occurs_check(A, B)
    ->  beri_nama(Vs),
        exclude(tetap, Vs, Sub),
        format(atom(Hasil), '~W', [Sub, [numbervars(true)]])
    ;   Hasil = gagal
    ).

beri_nama([]).
beri_nama([N = V | T]) :- ( var(V) -> V = '$VAR'(N) ; true ), beri_nama(T).

tetap(N = '$VAR'(N)).
