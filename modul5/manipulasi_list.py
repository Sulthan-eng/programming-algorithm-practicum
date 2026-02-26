#operasi

data = ["ayam", "ikan", "kucing"]
#index  0(-3)       1(-2)    2(-1)      dari depan dan belakang

data_0 = data[0]
print(f"data index nol = {data_0}\n" )

data_ikan = data[-2]
print(f"data ikan = {data_ikan}\n")


#ambil info jumllah data dalam list 
panjangData = len(data)
print(f"panjang data = {panjangData}")


#manipulasi data list
print("\n1. tambah item sesuai posisi")
print(f"data sebelum di add = {data}")

                        # posisi, item
data.insert(1, "anjing")
print(f"Data sesudah ditambah = {data}")

#nambah di akhir
data.append("buaya")
print(f"Data ditambah di akhir = {data}")


#tambah list dengan list
data_baru = ["ujang", "josep", "bubu"]
data.extend(data_baru)
print(f"Data gabungan = {data}\n")


print("2. Ubah data")
data[2] = "lop kimia"
print(f"Ubah data = {data}\n")


print("3. Hapus data")
print(f"Data sebelum di hapus = {data}")
data.remove("lop kimia")
print(f"Data udah dihapus = {data}\n")

#data paling blkg hps
data.pop()
print(f"Data setelah pop : {data}\n")