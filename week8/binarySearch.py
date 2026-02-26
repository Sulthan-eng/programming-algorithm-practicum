def binary_search(data_terurut, target):
    """
    Mencari 'target' di dalam 'data_terurut' menggunakan binary search.
    
    Args:
    data_terurut (list): Daftar elemen yang SUDAH diurutkan.
    target (any): Nilai yang ingin dicari.
    
    Returns:
    int: Indeks dari target jika ditemukan, selain itu -1.
    """
    low = 0                     # Penanda batas bawah (indeks pertama)
    high = len(data_terurut) - 1  # Penanda batas atas (indeks terakhir)

    # Loop berlanjut selama batas bawah tidak melewati batas atas
    while low <= high:
        # Cari titik tlowengah (gunakan // untuk pembagian integer)
        mid = (low + high) // 2
        tebakan = data_terurut[mid]
        
        # Bandingkan tebakan dengan target
        if tebakan == target:
            return mid  # Target ditemukan, kembalikan indeksnya
        
        # Jika tebakan lebih kecil dari target
        elif tebakan < target:
            # Target pasti ada di sebelah kanan
            # Geser batas bawah ke setelah 'mid'
            low = mid + 1
            
        # Jika tebakan lebih besar dari target
        else:
            # Target pasti ada di sebelah kiri
            # Geser batas atas ke sebelum 'mid'
            high = mid - 1
            
    # Jika loop selesai (low > high) dan target tidak ditemukan
    return -1

# --- Contoh Penggunaan ---

# Data WAJIB terurut (ascending/menaik)
data_urut = [6, 9, 11, 23, 42, 54, 87, 100, 123, 145, 150]
target_cari = 14

# Panggil fungsi binary search
hasil = binary_search(data_urut, target_cari)

if hasil != -1:
    print(f"[Binary Search] Nilai {target_cari} ditemukan di indeks: {hasil}")
else:
    print(f"[Binary Search] Nilai {target_cari} tidak ditemukan.")

# # Contoh mencari elemen yang tidak ada
# hasil_gagal = binary_search(data_urut, 55)
# if hasil_gagal != -1:
#     print(f"[Binary Search] Elemen 55 ditemukan di indeks: {hasil_gagal}")
# else:
#     print(f"[Binary Search] Elemen 55 tidak ditemukan.")