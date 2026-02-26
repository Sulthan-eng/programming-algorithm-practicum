def linear_search(data, target):
    """
    Mencari 'target' di dalam list 'data' menggunakan linear search.
    
    Args:
    data (list): Daftar elemen untuk dicari.
    target (any): Nilai yang ingin dicari.
    
    Returns:
    int: Indeks dari target jika ditemukan, selain itu -1.
    """
    # Loop melalui setiap elemen beserta indeksnya
    for i in range(len(data)):
        # Membandingkan elemen saat ini dengan target
        if data[i] == target:
            return i  # Target ditemukan, kembalikan indeksnya
    
    # Jika loop selesai dan target tidak ditemukan
    return -1

# --- Contoh Penggunaan ---

# Data acak (tidak perlu diurutkan)
data_acak = [54, 23, 11, 87, 42, 9, 150, 6]
target_cari = 7

# Panggil fungsi linear search
hasil = linear_search(data_acak, target_cari)

if hasil != -1:
    print(f"[Linear Search] Nilai {target_cari} ditemukan di indeks: {hasil}")
else:
    print(f"[Linear Search] Nilai {target_cari} tidak ditemukan.")







# # Contoh mencari elemen yang tidak ada
# hasil_gagal = linear_search(data_acak, 99)
# if hasil_gagal != -1:
#     print(f"[Linear Search] Elemen 99 ditemukan di indeks: {hasil_gagal}")
# else:
#     print(f"[Linear Search] Elemen 99 tidak ditemukan.")