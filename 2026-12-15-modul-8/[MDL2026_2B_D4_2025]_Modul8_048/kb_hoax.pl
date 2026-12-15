% Nama  : Ghaisan Khoirul Badruzaman
% NIM   : 251524048
% Kelas : 2B-D4
% Modul 8 - Tugas A: knowledge base argumen kebijakan pemberantasan hoax pemilu

% Premis 1: setiap akun yang anonim sulit dilacak
sulit_dilacak(X) :- anonim(X).

% Premis 2: setiap akun yang menyebarkan hoax terbukti anonim
anonim(X) :- menyebarkan_hoax(X).

% Premis 3: setiap akun yang sulit dilacak sulit diberantas
sulit_diberantas(X) :- sulit_dilacak(X).

% Fakta spesifik: akun1 teridentifikasi dan menyebarkan hoax
akun(akun1).
menyebarkan_hoax(akun1).
