
id_counter = 1  # auto increment ID


# ====================== CREATE ======================
def create(data):
    global id_counter
    print("========== TAMBAH PESANAN BARU ==========\n")
    
    nama = input("Nama Pelanggan    : ").strip()
    if nama == "": nama = "Tanpa Nama"
    
    meja = input("Nomor Meja        : ").strip().upper()
    if meja == "": meja = "-"
    
    menu = input("Daftar Menu (pisah dengan koma) : ").strip()
    if menu == "": menu = "Tidak ada menu"
    
    while True:
        try:
            harga = int(input("Total Harga (Rp)  : "))
            if harga < 0:
                print("Harga tidak boleh negatif!")
                continue
            break
        except ValueError:
            print("Harus angka! Coba lagi.")
    
    status = input("Status Bayar (Lunas/Belum) [Enter = Lunas] : ").strip().lower()
    if status == "" or status == "lunas":
        status = "Lunas"
    else:
        status = "Belum Bayar"
    
    # tambah ke list
    data.append([id_counter, nama, meja, menu, harga, status])
    print(f"\nPesanan berhasil ditambahkan dengan ID = {id_counter}")
    id_counter += 1
    input("\nTekan ENTER untuk kembali ke menu...")
    return data

# ====================== BUBBLE SORT ======================
def bubble_sort(data, kolom=4):     # default urutkan berdasar total harga (index 4)
    n = len(data)
    for i in range(n-1):
        for j in range(n-i-1):
            if data[j][kolom] > data[j+1][kolom]:
                data[j], data[j+1] = data[j+1], data[j]
    return data

# ====================== LINEAR SEARCH ======================
def cari_nama(data, kata):
    hasil = []
    for p in data:
        if kata.lower() in p[1].lower():
            hasil.append(p)
    return hasil

# ====================== READ ======================
def read(data):
    if not data:
        print("Belum ada pesanan tersimpan.\n")
        input("Tekan ENTER untuk kembali...")
        return
    
    while True:
        print("================= LIHAT PESANAN =================")
        print("1. Tampilkan Semua (Terurut Total Harga)")
        print("2. Cari berdasarkan Nama Pelanggan")
        print("3. Kembali ke Menu Utama")
        try:
            pil = int(input("\nPilih [1-3]: "))
        except:
            pil = 0
        
        if pil == 1:
            temp = bubble_sort(data[:], 4)  # sort tanpa ubah data asli
            print(f"{'ID':<4} {'Nama':<18} {'Meja':<6} {'Menu':<30} {'Total':<10} {'Status':<12}")
            print("-" * 80)
            for p in temp:
                print(f"{p[0]:<4} {p[1]:<18} {p[2]:<6} {p[3]:<30} {p[4]:<10} {p[5]:<12}")
            print()
            input("Tekan ENTER untuk kembali...")
        
        elif pil == 2:
            kata = input("Masukkan nama yang dicari: ").strip()
            hasil = cari_nama(data, kata)
            if not hasil:
                print("Tidak ditemukan!")
            else:
                print(f"\nHasil pencarian untuk '{kata}':\n")
                print(f"{'ID':<4} {'Nama':<18} {'Meja':<6} {'Menu':<30} {'Total':<10} {'Status':<12}")
                print("-" * 80)
                for p in hasil:
                    print(f"{p[0]:<4} {p[1]:<18} {p[2]:<6} {p[3]:<30} {p[4]:<10} {p[5]:<12}")
            input("\nTekan ENTER untuk kembali...")
        
        elif pil == 3:
            break

# ====================== UPDATE ======================
def update(data):
    if not data:
        print("Belum ada data untuk diedit.\n")
        input("Tekan ENTER...")
        return data
    
    read(data)  # tampilkan dulu biar tahu ID yang mau diedit
    try:
        id_edit = int(input("\nMasukkan ID pesanan yang ingin diedit: "))
    except:
        print("ID harus angka!")
        input("Tekan ENTER...")
        return data
    
    for i in range(len(data)):
        if data[i][0] == id_edit:
            print(f"\nData lama: {data[i]}")
            print("Kosongkan jika tidak ingin mengubah field tertentu.\n")
            
            nama = input(f"Nama Pelanggan [{data[i][1]}] : ").strip()
            meja = input(f"No Meja        [{data[i][2]}] : ").strip().upper()
            menu = input(f"Daftar Menu    [{data[i][3]}] : ").strip()
            
            if input("Ubah total harga? (y/n): ").lower() == "y":
                while True:
                    try:
                        harga = int(input("Total Harga baru: "))
                        if harga >= 0:
                            data[i][4] = harga
                            break
                    except:
                        print("Harus angka!")
            
            if input("Ubah status bayar? (y/n): ").lower() == "y":
                st = input("Status baru (Lunas/Belum): ").strip().lower()
                data[i][5] = st.title() if st else data[i][5]
            
            # ganti yang tidak kosong
            if nama: data[i][1] = nama
            if meja: data[i][2] = meja
            if menu: data[i][3] = menu
            
            print("\nPesanan berhasil diperbarui!")
            input("Tekan ENTER...")
            return data
    
    print("ID tidak ditemukan!")
    input("Tekan ENTER...")
    return data

# ====================== DELETE ======================
def delete(data):
    if not data:
        print("Belum ada data untuk dihapus.\n")
        input("Tekan ENTER...")
        return data
    
    read(data)
    try:
        id_hapus = int(input("\nMasukkan ID pesanan yang ingin dihapus: "))
    except:
        print("ID harus angka!")
        input("Tekan ENTER...")
        return data
    
    for i in range(len(data)):
        if data[i][0] == id_hapus:
            hapus = input(f"Yakin hapus pesanan ID {id_hapus} atas nama {data[i][1]}? (y/n): ")
            if hapus.lower() == "y":
                data.pop(i)
                print("Pesanan berhasil dihapus!")
            input("Tekan ENTER...")
            return data
    
    print("ID tidak ditemukan!")
    input("Tekan ENTER...")
    return data

# ====================== MENU UTAMA ======================
def menuUtama():
    print("="*45)
    print("===  KASIR WARUNG MAKAN BU RT  ===")
    print("===   Sistem Pemesanan Sederhana    ===")
    print("="*45)
    print("1. Tambah Pesanan")
    print("2. Lihat Pesanan")
    print("3. Edit Pesanan")
    print("4. Hapus Pesanan")
    print("5. Keluar")
    print("-"*45)
    
    while True:
        try:
            pilihan = int(input("Masukkan pilihan [1-5]: "))
            if 1 <= pilihan <= 5:
                return pilihan
            else:
                print("Pilihan hanya 1 sampai 5!")
        except ValueError:
            print("Input harus angka!")

# ====================== PROGRAM UTAMA ======================
data = []
pilihan = 0

while pilihan != 5:
    pilihan = menuUtama()
    
    if pilihan == 1:
        data = create(data)
    elif pilihan == 2:
        read(data)
    elif pilihan == 3:
        data = update(data)
    elif pilihan == 4:
        data = delete(data)

print("Terima kasih telah menggunakan Kasir Warung Makan Bu RT!")
print("Sampai jumpa lagi~")