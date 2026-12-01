"""
Tugas Praktikum Week 11
Topik: String Manipulation, Text Processing, Dictionary, Set, Function, & Error Handling
Program CLI untuk membersihkan dan menganalisis ulasan pengguna aplikasi.
"""

# ====== VARIABEL GLOBAL ======
kata_positif = {"keren", "bagus", "suka", "cepat", "membantu"}
kata_negatif = {"lambat", "jelek", "error", "rusak", "membosankan"}

database_ulasan = []  # List penyimpan ulasan yang sudah bersih


# ====== FUNGSI BANTU ======
def bersihkan_teks(teks):
    """Membersihkan teks: strip, lower, dan hapus tanda baca !, ?, ., ,"""
    teks = teks.strip()
    teks = teks.lower()
    for tanda in ["!", "?", ".", ","]:
        teks = teks.replace(tanda, "")
    return teks


def ambil_semua_kata():
    """Gabungkan semua ulasan menjadi satu string, lalu pecah menjadi daftar kata."""
    teks_gabungan = " ".join(database_ulasan)
    return teks_gabungan.split()


def cek_database_kosong():
    """Mengembalikan True jika belum ada ulasan, sekaligus menampilkan pesan error."""
    if len(database_ulasan) == 0:
        print("[ERROR] Belum ada ulasan tersimpan. Silakan pilih Menu 1 terlebih dahulu.")
        return True
    return False


# ====== FITUR 1: INPUT & VALIDASI ULASAN ======
def input_ulasan():
    print("\n=== FITUR 1: INPUT & VALIDASI ULASAN ===")
    ulasan_mentah = input("Masukkan kalimat ulasan: ")

    ulasan_bersih = bersihkan_teks(ulasan_mentah)

    # Validasi: tidak boleh kosong setelah dibersihkan
    if ulasan_bersih == "":
        print("[ERROR] Ulasan kosong setelah dibersihkan. Data tidak disimpan.")
        return

    database_ulasan.append(ulasan_bersih)
    print(f"[SUKSES] Ulasan tersimpan: '{ulasan_bersih}'")
    print(f"Total ulasan di database: {len(database_ulasan)}")


# ====== FITUR 2: ANALISIS SENTIMEN SEDERHANA ======
def analisis_sentimen():
    print("\n=== FITUR 2: ANALISIS SENTIMEN ===")
    if cek_database_kosong():
        return

    skor_positif = 0
    skor_negatif = 0

    for ulasan in database_ulasan:
        for kata in ulasan.split():
            if kata in kata_positif:
                skor_positif += 1
            if kata in kata_negatif:
                skor_negatif += 1

    print(f"Skor Positif : {skor_positif}")
    print(f"Skor Negatif : {skor_negatif}")

    if skor_positif > skor_negatif:
        print("Ulasan cenderung POSITIF")
    elif skor_negatif > skor_positif:
        print("Ulasan cenderung NEGATIF")
    else:
        print("Ulasan cenderung NETRAL (skor positif dan negatif sama)")


# ====== FITUR 3: KATA PALING SERING MUNCUL ======
def kata_terpopuler():
    print("\n=== FITUR 3: TOP 3 KATA TERPOPULER ===")
    if cek_database_kosong():
        return

    frekuensi = {}
    for kata in ambil_semua_kata():
        frekuensi[kata] = frekuensi.get(kata, 0) + 1

    # Urutkan dari yang paling sering muncul
    terurut = sorted(frekuensi.items(), key=lambda x: x[1], reverse=True)

    for peringkat, (kata, jumlah) in enumerate(terurut[:3], start=1):
        print(f"{peringkat}. '{kata}' muncul {jumlah} kali")


# ====== FITUR 4: CEK KEUNIKAN KATA ======
def cek_keunikan():
    print("\n=== FITUR 4: CEK KEUNIKAN KATA ===")
    if cek_database_kosong():
        return

    daftar_kata = ambil_semua_kata()
    print(f"Total jumlah kata      : {len(daftar_kata)}")
    print(f"Total jumlah kata unik : {len(set(daftar_kata))}")


# ====== MENU UTAMA ======
def tampilkan_menu():
    print("\n" + "=" * 40)
    print("   ANALISIS ULASAN APLIKASI (NLP PREP)")
    print("=" * 40)
    print("1. Input & Validasi Ulasan")
    print("2. Analisis Sentimen Sederhana")
    print("3. Kata Paling Sering Muncul (Top 3)")
    print("4. Cek Keunikan Kata")
    print("5. Keluar")


def main():
    while True:
        tampilkan_menu()
        try:
            pilihan = input("Pilih menu (1-5): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nProgram dihentikan. Sampai jumpa!")
            break

        if pilihan == "1":
            input_ulasan()
        elif pilihan == "2":
            analisis_sentimen()
        elif pilihan == "3":
            kata_terpopuler()
        elif pilihan == "4":
            cek_keunikan()
        elif pilihan == "5":
            print("\nTerima kasih telah menggunakan program ini. Sampai jumpa!")
            break
        else:
            print("[ERROR] Pilihan tidak valid. Masukkan angka 1-5.")


if __name__ == "__main__":
    main()