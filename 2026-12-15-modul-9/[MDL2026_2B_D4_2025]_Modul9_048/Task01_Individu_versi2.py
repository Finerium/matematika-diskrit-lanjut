# Nama  : Ghaisan Khoirul Badruzaman
# NIM   : 251524048
# Kelas : 2B-D4
# Modul 9 - Task01: Tutorial01 versi kedua (predikat, argumen ganda, occurs check)
# Kode disalin dari tabel tutorial di docx modul (zip Modul 9 tidak berisi berkas .py).

# Modul Praktikum Minggu 12: Mengamati Unifikasi di Python
# Tujuan: Memahami ATURAN Unifikasi (MGU) secara manual.
# Term direpresentasikan sebagai string (Konstanta: huruf kecil, Variabel: huruf kapital tunggal).

def unifikasi(term1, term2, substitusi=None):
    """
    Simulasi sederhana proses Unifikasi.
    Mengembalikan dictionary MGU jika berhasil, atau string error jika gagal.
    """
    if substitusi is None:
        substitusi = {}

    # Kasus 1: Konstanta Identik
    if term1 == term2:
        return substitusi

    # Kasus 2: Term sudah disubstitusi sebelumnya (Pencegahan rekursi tak terbatas)
    if term1 in substitusi:
        return unifikasi(substitusi[term1], term2, substitusi)
    if term2 in substitusi:
        return unifikasi(term1, substitusi[term2], substitusi)

    # Kasus 3: Variabel vs Term
    # Variabel diidentifikasi sebagai string yang diawali huruf kapital (1 karakter)
    if term1.isupper() and len(term1) == 1:
        # Occurs check sederhana (mencegah X = f(X))
        if term1 in term2: 
            return "Gagal Unifikasi: Occurs Check (Variabel muncul dalam term yang disubstitusikan)."
        if term1 != term2: 
            substitusi[term1] = term2
        return substitusi
    
    if term2.isupper() and len(term2) == 1:
        if term2 in term1:
            return "Gagal Unifikasi: Occurs Check (Variabel muncul dalam term yang disubstitusikan)."
        if term1 != term2:
            substitusi[term2] = term1
        return substitusi

    # Kasus 4: Konstanta Berbeda
    if not term1.isupper() and not term2.isupper() and term1 != term2:
        # Pengecualian untuk struktur fungsi/predikat
        if not ('(' in term1 and '(' in term2): 
            return "Gagal Unifikasi: Konstanta dasar berbeda."

    # Kasus 5: Unifikasi Predikat/Fungsi (P(a, b) vs P(X, Y))
    if '(' in term1 and '(' in term2:
        nama1, args1_str = term1.split('(', 1)
        nama2, args2_str = term2.split('(', 1)
        
        # Nama Predikat/Fungsi harus sama
        if nama1 != nama2:
            return f"Gagal Unifikasi: Nama predikat/fungsi berbeda ({nama1} vs {nama2})."

        # Memisahkan argumen
        try:
            args1 = [a.strip() for a in args1_str.rstrip(')').split(',')]
            args2 = [a.strip() for a in args2_str.rstrip(')').split(',')]
        except:
             return "Gagal Unifikasi: Kesalahan parsing argumen."

        # Jumlah argumen harus sama
        if len(args1) != len(args2):
            return "Gagal Unifikasi: Jumlah argumen berbeda."

        # Unifikasi Argumen satu per satu
        for a1, a2 in zip(args1, args2):
            result = unifikasi(a1, a2, substitusi)
            if isinstance(result, str): # Jika unifikasi argumen gagal
                return result
            substitusi = result # Perbarui substitusi
        
        return substitusi

    return "Gagal Unifikasi: Struktur tidak cocok."


# --- DEMO KASUS UNIFIKASI ---

def uji_unifikasi(t1, t2):
    """Fungsi pembantu untuk menampilkan hasil."""
    mgu = unifikasi(t1, t2)
    print(f"Mengunifikasi: {t1} dengan {t2}")
    print("-" * 40)
    if isinstance(mgu, str):
        print(f"Hasil: GAGAL")
        print(f"Alasan: {mgu}")
    else:
        print(f"Hasil: BERHASIL. Ditemukan Substitusi Paling Umum (MGU).")
        print(f"Substitusi: {mgu}")
    print("-" * 40)
    print("")

# =======================================================
# EXECUTION
# =======================================================

print("--- DEMO UNIFIKASI DASAR (Variabel dan Konstanta) ---")
uji_unifikasi('ali', 'ali')
uji_unifikasi('ali', 'budi')
uji_unifikasi('X', 'budi')
uji_unifikasi('X', 'Y')

print("\n--- DEMO UNIFIKASI PREDIKAT/FUNGSI ---")
uji_unifikasi('suka(ali, apel)', 'suka(ali, X)')
uji_unifikasi('ayah(X, budi)', 'ayah(toni, Y)')
uji_unifikasi('teman(ali, X)', 'tetangga(ali, budi)') # Gagal: Nama predikat berbeda
uji_unifikasi('p(a, Y, f(Z))', 'p(a, b, f(c))') # Berhasil: Unifikasi Argumen Ganda

print("\n--- DEMO UNIFIKASI RUMIT (Chain Substitution & Occurs Check) ---")
uji_unifikasi('p(X, Y)', 'p(a, Z)') # Chain: X/a, Y/Z
uji_unifikasi('ayah(X, f(X))', 'ayah(Y, budi)') # Gagal: Occurs check / struktur tidak cocok
uji_unifikasi('p(X, f(X))', 'p(Y, f(g(Y)))') # Gagal: Occurs check kompleks
