data_1 = [1,2]
data_2 = [3,4]
data_list_2d = [data_1, data_2]   #bisa dicampur data list biasa, satu string, int
print(data_list_2d)

#utk data berseri 
peserta0 = ["Sulthan", 20, "Laki"]
peserta1 = ["adit", 10, "wanita"]
peserta2 = ["indro",60, "laki"]

list_peserta = [peserta0, peserta1, peserta2]
print(list_peserta)

for peserta in list_peserta:
    #print(f"jenis kelamin : {peserta[2]}")

    print(f"umur\t : {peserta[1]}")
    print(f"jenis kelamin : {peserta[2]}\n")

