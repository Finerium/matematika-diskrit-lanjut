# Nama  : Ghaisan Khoirul Badruzaman
# NIM   : 251524048
# Kelas : 2B-D4
# Modul 9 - Task01: Tutorial01 versi pertama (unifikasi sederhana)
# Kode disalin dari tabel tutorial di docx modul (zip Modul 9 tidak berisi berkas .py).

# Modul Praktikum Minggu 12: Mengamati Unifikasi di Python
# Catatan: Unifikasi adalah proses internal Prolog. Kode ini menggunakan logika Python 
# untuk menjelaskan ATURAN Unifikasi, bukan fungsi pyswip yang sebenarnya.

def unifikasi(term1, term2, substitusi=None):
    """
    Simulasi sederhana proses Unifikasi dan menghasilkan MGU (Most General Unifier).
    Term direpresentasikan sebagai string.
    Variabel dianggap huruf kapital (cth: 'X', 'Y').
    """
    if substitusi is None:
        substitusi = {}

    # Kasus 1: Konstanta Identik
    if term1 == term2:
        return substitusi

    # Kasus 2: Term sudah disubstitusi sebelumnya
    if term1 in substitusi:
        return unifikasi(substitusi[term1], term2, substitusi)
    if term2 in substitusi:
        return unifikasi(term1, substitusi[term2], substitusi)

    # Kasus 3: Variabel vs Term
    # Variabel diidentifikasi sebagai string yang diawali huruf kapital
    if term1.isupper() and len(term1) == 1:
        if term1 != term2: # Mencegah X = X
            substitusi[term1] = term2
        return substitusi
    
    if term2.isupper() and len(term2) == 1:
        if term1 != term2: # Mencegah Y = Y
            substitusi[term2] = term1
        return substitusi

    # Kasus 4: Gagal (Konstanta berbeda, atau struktur fungsi berbeda)
    if not (term1.startswith("f(") and term2.startswith("f(")):
        return "Gagal Unifikasi: Konstanta berbeda atau struktur tidak sama."

    # Kasus 5: Unifikasi Fungsi (Sederhana: hanya memeriksa argumen pertama)
    if term1.startswith("f(") and term2.startswith("f("):
        arg1_t1 = term1.split('(')[1].split(',')[0].strip(')')
        arg1_t2 = term2.split('(')[1].split(',')[0].strip(')')
        
        return unifikasi(arg1_t1, arg1_t2, substitusi)

    return "Gagal Unifikasi: Struktur tidak cocok."


# --- DEMO KASUS UNIFIKASI ---

def uji_unifikasi(t1, t2):
    """Fungsi pembantu untuk menampilkan hasil."""
    mgu = unifikasi(t1, t2)
    print(f"Mengunifikasi: {t1} dengan {t2}")
    if isinstance(mgu, str):
        print(f"Hasil: {mgu}")
    else:
        print(f"Hasil: BERHASIL. MGU (Substitusi Paling Umum): {mgu}")
    print("-" * 30)

print("--- Uji Kasus Sederhana ---")
uji_unifikasi('ali', 'ali')            # Kasus 1: Konstanta vs Konstanta
uji_unifikasi('ali', 'budi')           # Kasus 1: Konstanta berbeda (Gagal)
uji_unifikasi('X', 'budi')             # Kasus 3: Variabel vs Konstanta
uji_unifikasi('X', 'Y')                # Kasus 3: Variabel vs Variabel

print("\n--- Uji Kasus Kompleks (Fungsi) ---")
uji_unifikasi('f(a)', 'f(b)')          # Fungsi gagal karena argumen berbeda
uji_unifikasi('f(X)', 'f(b)')          # Fungsi berhasil (X disubstitusi b)
uji_unifikasi('f(a)', 'f(Y)')          # Fungsi berhasil (Y disubstitusi a)
uji_unifikasi('g(X)', 'f(a)')          # Gagal karena nama fungsi berbeda
